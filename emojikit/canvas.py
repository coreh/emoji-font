"""The drawing surface: closed solids resting on each other, PBR materials, studio light.

Faces and other surface detail are not geometry: they are rasterised into a texture per solid,
projected from the front by its shader nodes."""
from contextlib import contextmanager
import math

import bpy
import numpy as np
import shapely
from mathutils import Vector
from scipy.interpolate import LinearNDInterpolator
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, map_coordinates
from shapely import affinity, contains_xy
from shapely.geometry import Polygon
from shapely.ops import unary_union

from .mesh import inflate, triangulate
from .palette import LINES, RAMPS, TOP_TINT
from .shapes import ell, stroke

N, EXT = 300, 1.2                      # height map of everything placed so far
AX = np.linspace(-EXT, EXT, N)
GX, GY = np.meshgrid(AX, AX)
LIGHT = Vector((-.46, .56, .69)).normalized()   # upper left, like the MSN icons
GLOW = {"white": 0, "paper": 0, "steel": .08, "fur": .05, **{f"skin{i}": .06 for i in range(6)}}   # self-lit share
GLOSS = {"steel": .16, "dark": .12, "water": .06, "gold": .18, "bulb": .06, "coffee": .08}


def linear(hexcol):
    c = [int(hexcol[i:i+2], 16)/255 for i in (1, 3, 5)]
    return [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in c] + [1]


def material(name):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_fake_user = m.use_nodes = True
    t = m.node_tree
    add, link = t.nodes.new, t.links.new
    b = t.nodes["Principled BSDF"]
    b.inputs["Coat Weight"].default_value = .25
    b.inputs["Coat Roughness"].default_value = .1
    b.inputs["Specular IOR Level"].default_value = .3
    b.inputs["Roughness"].default_value = GLOSS.get(name, .36)
    if name not in RAMPS:
        b.inputs["Base Color"].default_value = linear(name)
        return m
    # MSN's hand-painted falloff (light upper left, deeper hue lower right) under the real light.
    shadow, body, light = map(linear, RAMPS[name])
    geo, dot, fit, ramp = (add("ShaderNodeNewGeometry"), add("ShaderNodeVectorMath"),
                           add("ShaderNodeMapRange"), add("ShaderNodeValToRGB"))
    dot.operation = "DOT_PRODUCT"
    dot.inputs[1].default_value = LIGHT
    fit.inputs["From Min"].default_value = -.5
    link(geo.outputs["Normal"], dot.inputs[0])
    link(dot.outputs["Value"], fit.inputs["Value"])
    link(fit.outputs[0], ramp.inputs[0])
    e = ramp.color_ramp.elements
    e[0].position, e[0].color = .05, shadow
    e[1].position, e[1].color = 1, [a + (b_-a)*.35 for a, b_ in zip(body, light)]
    e.new(.6).color = body
    color = ramp.outputs[0]
    lw, rim, mix = add("ShaderNodeLayerWeight"), add("ShaderNodeMapRange"), add("ShaderNodeMix")
    lw.inputs[0].default_value = .5
    rim.interpolation_type = "SMOOTHSTEP"
    rim.inputs["From Min"].default_value, rim.inputs["From Max"].default_value = .62, 1
    rim.inputs["To Max"].default_value = .85
    mix.data_type = "RGBA"
    mix.inputs[7].default_value = linear(LINES[name])
    link(lw.outputs["Facing"], rim.inputs["Value"])
    link(rim.outputs[0], mix.inputs[0])
    link(color, mix.inputs[6])
    color = mix.outputs[2]
    if name in TOP_TINT:
        sep, mr, mix = add("ShaderNodeSeparateXYZ"), add("ShaderNodeMapRange"), add("ShaderNodeMix")
        mr.interpolation_type = "SMOOTHSTEP"
        mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = .1, .75
        mix.data_type = "RGBA"
        mix.inputs[7].default_value = linear(TOP_TINT[name])
        link(geo.outputs["Position"], sep.inputs[0])
        link(sep.outputs["Y"], mr.inputs["Value"])
        link(mr.outputs[0], mix.inputs[0])
        link(color, mix.inputs[6])
        color = mix.outputs[2]
    link(color, b.inputs["Base Color"])
    link(color, b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = GLOW.get(name, .24)
    return m


class Texture:
    """Surface detail for one solid, painted in front projection."""
    PPU, SS = 640, 2

    def __init__(self, bounds):
        self.x0, self.y0, self.x1, self.y1 = bounds
        self.size = [max(4, math.ceil((b-a)*self.PPU)) for a, b in ((self.x0, self.x1), (self.y0, self.y1))]
        self.rgb = np.zeros((self.size[1], self.size[0], 3))
        self.a = np.zeros((self.size[1], self.size[0]))

    def _over(self, color, a):
        c = np.array([int(color[i:i+2], 16)/255 for i in (1, 3, 5)])
        out = a + self.a*(1-a)
        k = np.divide(a, out, out=np.zeros_like(a), where=out > 0)[..., None]
        self.rgb = c*k + self.rgb*(1-k)
        self.a = out

    def fill(self, g, color):
        k = self.PPU*self.SS
        im = Image.new("L", [n*self.SS for n in self.size])
        d = ImageDraw.Draw(im)
        for p in getattr(g, "geoms", [g]):
            if isinstance(p, Polygon) and not p.is_empty:
                for ring, v in ((p.exterior, 255), *((r, 0) for r in p.interiors)):
                    d.polygon([((x-self.x0)*k, (y-self.y0)*k) for x, y in ring.coords], fill=v)
        self._over(color, np.asarray(im.resize(self.size, Image.BOX))/255)

    def glow(self, x, y, rx, ry, color, alpha):
        Y, X = np.mgrid[:self.size[1], :self.size[0]]/self.PPU
        r = np.clip((np.hypot((X+self.x0-x)/rx, (Y+self.y0-y)/ry) - .15)/.85, 0, 1)
        self._over(color, alpha*(1 - r*r*(3-2*r)))

    def apply(self, ob):
        im = bpy.data.images.new("face", *self.size, alpha=True)
        im.alpha_mode = "CHANNEL_PACKED"
        im.pixels.foreach_set(np.dstack([self.rgb, self.a]).astype(np.float32).ravel())
        im.pack()
        m = ob.data.materials[0].copy()
        ob.data.materials[0] = m
        t = m.node_tree
        add, link = t.nodes.new, t.links.new
        geo, mp, tex, mix = (add("ShaderNodeNewGeometry"), add("ShaderNodeMapping"),
                             add("ShaderNodeTexImage"), add("ShaderNodeMix"))
        mp.vector_type = "TEXTURE"
        mp.inputs["Location"].default_value = (self.x0, self.y0, 0)
        mp.inputs["Scale"].default_value = (self.x1-self.x0, self.y1-self.y0, 1)
        tex.image, tex.extension = im, "CLIP"
        mix.data_type = "RGBA"
        base = t.nodes["Principled BSDF"].inputs["Base Color"]
        if base.is_linked:
            link(base.links[0].from_socket, mix.inputs[6])
        else:
            mix.inputs[6].default_value = base.default_value
        link(geo.outputs["Position"], mp.inputs[0])
        link(mp.outputs[0], tex.inputs[0])
        link(tex.outputs["Color"], mix.inputs[7])
        link(tex.outputs["Alpha"], mix.inputs[0])
        link(mix.outputs[2], base)
        link(mix.outputs[2], t.nodes["Principled BSDF"].inputs["Emission Color"])
        t.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = GLOW.get(m.name.split(".")[0], .24)
        # Paint is matte, so reflections never fog the eyes.
        for name in ("Coat Weight", "Specular IOR Level"):
            sock, mr = t.nodes["Principled BSDF"].inputs[name], add("ShaderNodeMapRange")
            mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = sock.default_value, .02
            link(tex.outputs["Alpha"], mr.inputs["Value"])
            link(mr.outputs[0], sock)


def studio(scene):
    def area(loc, size, power, color=(1, 1, 1)):
        d = bpy.data.lights.new("Light", "AREA")
        d.shape, d.size, d.energy, d.color = "DISK", size, power, color
        o = bpy.data.objects.new("Light", d)
        o.location = loc
        o.rotation_euler = (-Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        scene.collection.objects.link(o)
    area((-2.6, 3.4, 4.2), 1.7, 300)                      # key, upper left
    area((3.2, .4, 4.5), 4, 45, (1, .95, .88))            # warm fill
    area((1.8, -3.6, 1.0), 2.2, 42, (1, .84, .62))        # bounce under the chin
    w = bpy.data.worlds.new("World")
    scene.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (.86, .92, 1, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = .4


class Canvas:
    def __init__(self, name="emoji"):
        self.col = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(self.col)
        self.m = [1, 0, 0, 1, 0, 0]
        self.h = np.zeros((N, N))
        self.turn = None
        self.solids = []          # [object, outline, Texture or None]

    @contextmanager
    def at(self, x=0, y=0, s=1.0, rot=0, sx=1, sy=1):
        """Draw a part moved / scaled / rotated / mirrored. Light stays put."""
        old = self.m
        a, b, c, d, e, f = old
        k, l = math.cos(math.radians(rot))*s, math.sin(math.radians(rot))*s
        A, B, C, D = k*sx, -l*sy, l*sx, k*sy
        self.m = [a*A+b*C, a*B+b*D, c*A+d*C, c*B+d*D, a*x+b*y+e, c*x+d*y+f]
        yield self
        self.m = old

    @property
    def _scale(self):
        a, b, c, d, *_ = self.m
        return math.sqrt(abs(a*d - b*c))

    @contextmanager
    def turned(self, yaw=0, pitch=0, r=.88):
        """Draw face features as if the head had turned: yaw > 0 looks right, pitch > 0 up."""
        old, self.turn = self.turn, (math.radians(yaw), math.radians(pitch), r)
        yield self
        self.turn = old

    def _xf(self, g):
        if self.turn:
            ya, pi, r = self.turn

            def rotate(p):
                x, y = p.T/r
                k = np.maximum(np.hypot(x, y), 1e-9)
                m = np.minimum(k, .995)/k
                x, y = x*m, y*m
                z = np.sqrt(1-x*x-y*y)
                y, z = y*math.cos(pi)+z*math.sin(pi), z*math.cos(pi)-y*math.sin(pi)
                x, z = x*math.cos(ya)+z*math.sin(ya), z*math.cos(ya)-x*math.sin(ya)
                return np.c_[x, y]*r
            g = shapely.transform(shapely.segmentize(g, .03), rotate).buffer(0)
        return affinity.affine_transform(g, self.m)

    # ------------------------------------------------------------ surface queries
    def _z(self, x, y, h=None):
        h = self.h if h is None else h
        s = (N-1)/(2*EXT)
        return map_coordinates(h, [(np.asarray(y)+EXT)*s, (np.asarray(x)+EXT)*s], order=1, mode="nearest")

    def _seat(self, g):
        """Base surface for a rigid part: the plane best fitting what lies beneath it."""
        inside = contains_xy(g, GX, GY)
        z = self.h[inside]
        if not len(z) or z.max() < 1e-3:
            return lambda x, y: np.zeros(len(x))
        A = np.c_[GX[inside], GY[inside], np.ones(len(z))]
        on = z > 1e-3
        k = np.linalg.lstsq(A[on], z[on], rcond=None)[0] if on.sum() > 8 else np.array([0, 0, z.max()])
        k[:2] *= min(1, .55/max(np.hypot(*k[:2]), 1e-6))
        k[2] = 0
        k[2] = np.percentile(z[on] - A[on]@k, 80)
        return lambda x, y: np.c_[x, y, np.ones(len(x))]@k

    def _raise(self, g, x, y, z):
        inside = contains_xy(g, GX, GY)
        if inside.sum():
            f = LinearNDInterpolator(np.c_[x, y], z, fill_value=0)
            self.h[inside] = np.maximum(self.h[inside], f(GX[inside], GY[inside]))

    # ------------------------------------------------------------ solids
    def _mesh(self, v, f, zf, zb, mat, normals):
        """Closed solid from matching front and back height fields."""
        n = len(v)
        t = v[f]
        a, b = t[:, 1]-t[:, 0], t[:, 2]-t[:, 0]
        flip = a[:, 0]*b[:, 1] - a[:, 1]*b[:, 0] < 0
        f = f.copy()
        f[flip] = f[flip][:, ::-1]
        rim = np.abs(zf-zb) < 1e-6
        back = np.where(rim, np.arange(n), np.arange(n)+n)
        verts = np.r_[np.c_[v, zf], np.c_[v, zb]].tolist()
        fb = back[f][:, ::-1]
        fb = fb[~rim[f].all(1)]
        me = bpy.data.meshes.new(mat)
        me.from_pydata(verts, [], f.tolist() + fb.tolist())
        me.materials.append(material(mat))
        me.shade_smooth()
        me.normals_split_custom_set_from_vertices(np.r_[normals, normals*(1, 1, -1)])
        ob = bpy.data.objects.new(mat, me)
        self.col.objects.link(ob)
        return ob

    def _parts(self, g):
        g = g.simplify(.0008)
        for p in getattr(g, "geoms", [g]):
            if isinstance(p, Polygon) and p.area > 1e-5:
                yield Polygon(p.exterior, p.interiors)

    def _solid(self, p, mat, height, base, back=.8):
        step = max(.01, min(math.sqrt(p.area)/36, .04))
        v, f = triangulate(p, step)
        h, nrm = inflate(p, v, f, height)
        x, y = v.T
        z0, e = base(x, y), 1e-3
        nrm[:, 0] -= (base(x+e, y) - z0)/e*nrm[:, 2]     # tilt with the supporting surface
        nrm[:, 1] -= (base(x, y+e) - z0)/e*nrm[:, 2]
        nrm /= np.linalg.norm(nrm, axis=1)[:, None]
        ob = self._mesh(v, f, z0 + h, z0 - h*back, mat, nrm)
        self._raise(p, x, y, z0 + h)
        self.solids.append([ob, p, None])

    def puff(self, g, mat, height=1.0):
        for p in self._parts(self._xf(g)):
            seat, sink = self._seat(p), .01 if self.solids else 0
            self._solid(p, mat, height, lambda x, y: seat(x, y) - sink)

    def _paint(self, g, color, height):
        """Paint onto whatever is underneath; detail that sticks out becomes a thin solid."""
        g = self._xf(g)
        under = [s for s in self.solids if s[1].intersects(g)]
        if under and g.difference(unary_union([s[1].buffer(.01) for s in under])).area < .01*g.area:
            for s in under:
                s[2] = s[2] or Texture(s[1].bounds)
                s[2].fill(g, color)
            return
        h = gaussian_filter(self.h, 1.2)
        for p in self._parts(g):
            self._solid(p, color, height, lambda x, y: np.maximum(self._z(x, y, h), 0))

    def flat(self, g, color):
        self._paint(g, color, .3)

    def line(self, pts, color, w=.05, taper=0.0):
        self._paint(stroke(pts, w, taper), color, .75)

    def rim(self, g, color, w=.03):
        self._paint(g.boundary.buffer(w/2), color, .75)

    def hand(self, tone, pose, x=0, y=0, z=0, rot=(0, 0, 0), s=1.0, mirror=False):
        from . import hand
        a, b, c, d, e, f = self.m
        return hand.place(self.col, material(tone), pose, (a*x+b*y+e, c*x+d*y+f, z), rot, s*self._scale, mirror)

    def finish(self):
        for ob, _, tex in self.solids:
            if tex:
                tex.apply(ob)

    def soft(self, x, y, rx, ry, color, alpha=.7):
        if color == "#FFFFFF":            # painted highlights: real lights do this now
            return
        p = self._xf(ell(x, y, .01)).centroid
        s, cx, cy = self._scale, p.x, p.y
        spot = ell(cx, cy, rx*s, ry*s)
        for o in self.solids:
            if o[1].intersects(spot):
                o[2] = o[2] or Texture(o[1].bounds)
                o[2].glow(cx, cy, rx*s, ry*s, color, alpha)
