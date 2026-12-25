"""The drawing surface: closed solids resting on each other, PBR materials, studio light.

Faces and other surface detail are not geometry: they are rasterised into a texture per solid,
projected from the front by its shader nodes."""
from contextlib import contextmanager
import math

import bmesh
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
from .palette import GLASSES, LINES, MISTS, RAMPS, SHINY, TOP_TINT, tint
from .shapes import ell, stroke

N, EXT = 300, 1.2                      # height map of everything placed so far
AX = np.linspace(-EXT, EXT, N)
GX, GY = np.meshgrid(AX, AX)
LIGHT = Vector((-.46, .56, .69)).normalized()   # upper left, like the MSN icons
GLOW = {"white": 0, "paper": 0, "steel": .08, "fur": .05, **{f"skin{i}": .06 for i in range(6)}}   # self-lit share
GLOSS = {"steel": .3, "dark": .25, "water": .15, "gold": .32, "bulb": .15, "coffee": .15}


def linear(hexcol):
    c = [int(hexcol[i:i+2], 16)/255 for i in (1, 3, 5)]
    return [v/12.92 if v <= .04045 else ((v+.055)/1.055)**2.4 for v in c] + [1]


def _shell_material(name):
    """Visible from behind only, so an enlarged copy of a solid shows up as its outline."""
    key = "outline:" + name
    if key in bpy.data.materials:
        return bpy.data.materials[key]
    m = bpy.data.materials.new(key)
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    add, link = t.nodes.new, t.links.new
    out, em, tr, mix, geo = (add("ShaderNodeOutputMaterial"), add("ShaderNodeEmission"), add("ShaderNodeBsdfTransparent"),
                             add("ShaderNodeMixShader"), add("ShaderNodeNewGeometry"))
    # Halfway between the line colour and the surface's own shadow, and slightly see-through.
    em.inputs[0].default_value = [(a+b)/2 for a, b in zip(linear(LINES[name]), linear(RAMPS[name][0]))]
    soft = add("ShaderNodeMath")
    soft.operation = "MULTIPLY"
    soft.inputs[1].default_value = .8
    link(geo.outputs["Backfacing"], soft.inputs[0])
    link(soft.outputs[0], mix.inputs[0])
    link(tr.outputs[0], mix.inputs[1])
    link(em.outputs[0], mix.inputs[2])
    link(mix.outputs[0], out.inputs[0])
    return m


def outline(scene, width=.0075):
    """Cel outline: a slightly inflated shell around every shaded solid. Rebuilt on each render."""
    for ob in [o for o in scene.objects if o.name.startswith("outline")]:
        bpy.data.objects.remove(ob)
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    for ob in [o for o in scene.objects if o.type in ("MESH", "CURVE") and o.active_material]:
        name = ob.active_material.name.split(".")[0]
        if name not in LINES or name in GLASSES:      # a shell would be seen through glass, whose rim darkens by itself
            continue
        me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), depsgraph=dg)
        me.transform(ob.matrix_world)
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.normal_update()
        # Inside creases the shell would fold through itself and leave specks, so it shrinks away there.
        grow = []
        for v in bm.verts:
            rays = [e.other_vert(v).co - v.co for e in v.link_edges]
            bend = sum(r.dot(v.normal) for r in rays)/max(sum(r.length for r in rays), 1e-9)
            grow.append(bend)
        bm.verts.index_update()
        near = [[e.other_vert(v).index for e in v.link_edges] for v in bm.verts]
        for _ in range(4):                                      # single triangles are too noisy to judge by
            grow = [(grow[i] + sum(grow[j] for j in n))/(1+len(n)) for i, n in enumerate(near)]
        grow = [min(1, max(0, 1.4 - b/.06)) for b in grow]
        for step in (min, min, min, None, None, None, None):    # widen the crease, then feather it
            grow = [(step((grow[i], *(grow[j] for j in n))) if step else (grow[i] + sum(grow[j] for j in n))/(1+len(n)))
                    for i, n in enumerate(near)]
        normals = [v.normal.copy() for v in bm.verts]
        for v, n, k in zip(bm.verts, normals, grow):
            v.co += n*width*k
        shell = bpy.data.meshes.new("outline")
        bm.to_mesh(shell)
        bm.free()
        bpy.data.meshes.remove(me)
        shell.materials.clear()
        shell.materials.append(_shell_material(name))
        for p in shell.polygons:
            p.material_index = 0
        o = bpy.data.objects.new("outline", shell)
        o.visible_shadow = o.visible_diffuse = o.visible_glossy = o.visible_transmission = False
        scene.collection.objects.link(o)


def _reflections(t, strength, clear, crown=None):
    """Mask (0..1 socket) of the key light, and faintly the bounce light, mirrored in the surface with soft edges.
    Drawn rather than traced: free of noise, and it stays visible on clear glass. crown: only one light, from this direction."""
    add, link = t.nodes.new, t.links.new
    geo, flip, ref = add("ShaderNodeNewGeometry"), add("ShaderNodeVectorMath"), add("ShaderNodeVectorMath")
    flip.operation, ref.operation = "SCALE", "REFLECT"
    flip.inputs["Scale"].default_value = -1
    link(geo.outputs["Incoming"], flip.inputs[0])
    link(flip.outputs[0], ref.inputs[0])
    link(geo.outputs["Normal"], ref.inputs[1])
    total = None
    def spot(direction, lo, hi, k, source):
        nonlocal total
        dot, mr = add("ShaderNodeVectorMath"), add("ShaderNodeMapRange")
        dot.operation, mr.interpolation_type = "DOT_PRODUCT", "SMOOTHSTEP"
        dot.inputs[1].default_value = Vector(direction).normalized()
        for key, v in (("From Min", lo), ("From Max", hi), ("To Max", k*strength)):
            mr.inputs[key].default_value = v
        link(source, dot.inputs[0])
        link(dot.outputs["Value"], mr.inputs["Value"])
        if total is None:
            total = mr.outputs[0]
            return
        m = add("ShaderNodeMath")
        m.operation = "MAXIMUM"
        link(total, m.inputs[0])
        link(mr.outputs[0], m.inputs[1])
        total = m.outputs[0]
    if clear:                                      # glass: small and crisp, plus thin lines of light down upright walls
        spot(LIGHT, .965, .99, .9, ref.outputs[0])
        level, unit = add("ShaderNodeVectorMath"), add("ShaderNodeVectorMath")
        level.operation, unit.operation = "MULTIPLY", "NORMALIZE"
        level.inputs[1].default_value = (1, 0, 1)
        link(ref.outputs[0], level.inputs[0])
        link(level.outputs[0], unit.inputs[0])
        split, away, fade = add("ShaderNodeSeparateXYZ"), add("ShaderNodeMath"), add("ShaderNodeMapRange")
        away.operation = "ABSOLUTE"                                    # they die out where round glass turns up or down
        link(ref.outputs[0], split.inputs[0])
        link(split.outputs[1], away.inputs[0])
        link(away.outputs[0], fade.inputs["Value"])
        for key, v in (("From Min", .5), ("From Max", .8), ("To Min", 1), ("To Max", 0)):
            fade.inputs[key].default_value = v
        dot_, total = total, None
        spot((-.8, 0, .6), .982, .994, .75, unit.outputs[0])
        spot((-.93, 0, .36), .994, .999, .5, unit.outputs[0])
        spot((.95, 0, .3), .99, .998, .5, unit.outputs[0])
        streaks, both_ = add("ShaderNodeMath"), add("ShaderNodeMath")
        streaks.operation, both_.operation = "MULTIPLY", "MAXIMUM"
        link(total, streaks.inputs[0])
        link(fade.outputs[0], streaks.inputs[1])
        link(streaks.outputs[0], both_.inputs[0])
        link(dot_, both_.inputs[1])
        total = both_.outputs[0]
    elif crown:
        spot(crown, .8, 1, 1, ref.outputs[0])
    else:
        spot(LIGHT, .84, 1, 1, ref.outputs[0])
        spot((.72, -.42, .3), .8, 1, .2, ref.outputs[0])
    if not clear:
        return total
    front = add("ShaderNodeMath")                  # the far wall of a glass reflects nothing
    front.operation = "MULTIPLY_ADD"
    front.inputs[1].default_value, front.inputs[2].default_value = -1, 1
    link(geo.outputs["Backfacing"], front.inputs[0])
    m = add("ShaderNodeMath")
    m.operation = "MULTIPLY"
    link(total, m.inputs[0])
    link(front.outputs[0], m.inputs[1])
    return m.outputs[0]


def material(name):
    """Material by palette name; a plain "#RRGGBB" is flat paint without shading ramp or outline."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    m = bpy.data.materials.new(name)
    m.use_fake_user = m.use_nodes = True
    t = m.node_tree
    add, link = t.nodes.new, t.links.new
    b = t.nodes["Principled BSDF"]
    b.inputs["Coat Weight"].default_value = .4 if name in GLOSS else .06
    b.inputs["Coat Roughness"].default_value = .25
    b.inputs["Specular IOR Level"].default_value = .2
    b.inputs["Roughness"].default_value = GLOSS.get(name, .52)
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
    rim.inputs["To Max"].default_value = 1 if name in GLASSES else .85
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
    # Ambient occlusion in the object's own hue: a broad falloff, then a tight crease line.
    # Glass skips it: whatever it holds would darken the whole wall.
    for dist, lo, hi, tint, amount in () if name in GLASSES else ((.38, .35, .95, shadow, .9), (.07, .3, .8, linear(LINES[name]), .6)):
        ao, mr, mix = add("ShaderNodeAmbientOcclusion"), add("ShaderNodeMapRange"), add("ShaderNodeMix")
        ao.samples = 3
        ao.inputs["Distance"].default_value = dist
        mr.interpolation_type = "SMOOTHSTEP"
        mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = lo, hi
        mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = amount, 0
        mix.data_type = "RGBA"
        mix.inputs[7].default_value = [v*.8 for v in tint[:3]] + [1]
        link(ao.outputs["AO"], mr.inputs["Value"])
        link(mr.outputs[0], mix.inputs[0])
        link(color, mix.inputs[6])
        color = mix.outputs[2]
    link(color, b.inputs["Base Color"])
    link(color, b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = GLOW.get(name, .24)
    if name in GLASSES:
        cycles = bpy.context.scene.cycles                  # see-through pixels are sampled at random: smooth them out
        cycles.samples, cycles.use_adaptive_sampling = max(cycles.samples, 160), False
        b.inputs["Coat Weight"].default_value, b.inputs["Coat Roughness"].default_value = .6, .1
        face, mr = add("ShaderNodeLayerWeight"), add("ShaderNodeMapRange")
        mr.interpolation_type = "SMOOTHSTEP"
        mr.inputs["From Min"].default_value, mr.inputs["From Max"].default_value = .62, .97
        mr.inputs["To Min"].default_value, mr.inputs["To Max"].default_value = GLASSES[name], min(.95, GLASSES[name]+.85)
        link(face.outputs["Facing"], mr.inputs["Value"])
        link(mr.outputs[0], b.inputs["Alpha"])
        if name in MISTS:
            for key, v in (("From Min", .1), ("From Max", .95), ("To Min", MISTS[name]), ("To Max", 0)):
                mr.inputs[key].default_value = v
            front = add("ShaderNodeMath")
            front.operation = "MULTIPLY_ADD"
            front.inputs[2].default_value = 0
            veil, side = add("ShaderNodeMath"), add("ShaderNodeNewGeometry")
            veil.operation = "SUBTRACT"
            veil.inputs[0].default_value = 1
            link(side.outputs["Backfacing"], veil.inputs[1])
            link(mr.outputs[0], front.inputs[0])
            link(veil.outputs[0], front.inputs[1])
            link(front.outputs[0], b.inputs["Alpha"])
            b.inputs["Coat Weight"].default_value = 0
    if (name in SHINY or name in GLASSES) and name not in MISTS:
        spot = _reflections(t, SHINY.get(name, .95), name in GLASSES)
        mix, glow = add("ShaderNodeMix"), add("ShaderNodeMapRange")
        mix.data_type = "RGBA"
        mix.inputs[7].default_value = (1, 1, 1, 1)
        link(spot, mix.inputs[0])
        link(color, mix.inputs[6])
        link(mix.outputs[2], b.inputs["Base Color"])
        link(mix.outputs[2], b.inputs["Emission Color"])
        glow.inputs["To Min"].default_value, glow.inputs["To Max"].default_value = GLOW.get(name, .24), .75
        link(spot, glow.inputs["Value"])
        link(glow.outputs[0], b.inputs["Emission Strength"])
        if name in GLASSES:
            solid = add("ShaderNodeMath")
            solid.operation = "MAXIMUM"
            link(b.inputs["Alpha"].links[0].from_socket, solid.inputs[0])
            link(spot, solid.inputs[1])
            link(solid.outputs[0], b.inputs["Alpha"])
    return m


class Texture:
    """Surface detail for one solid, painted in front projection."""
    PPU, SS = 640, 2

    def __init__(self, bounds):
        self.x0, self.y0, self.x1, self.y1 = bounds
        self.size = [max(4, math.ceil((b-a)*self.PPU)) for a, b in ((self.x0, self.x1), (self.y0, self.y1))]
        self.rgb = np.zeros((self.size[1], self.size[0], 3))
        self.a = np.zeros((self.size[1], self.size[0]))

    def picture(self, image, x0, y0, x1, y1):
        """Place an RGBA array (rows top to bottom) over the given rectangle."""
        w, h = (max(1, round((b-a)*self.PPU)) for a, b in ((x0, x1), (y0, y1)))
        im = np.asarray(Image.fromarray(image).convert("RGBA").resize((w, h), Image.LANCZOS))[::-1]/255
        canvas = np.zeros((self.size[1], self.size[0], 4))
        ox, oy = round((x0-self.x0)*self.PPU), round((y0-self.y0)*self.PPU)
        sx, sy = slice(max(ox, 0), min(ox+w, self.size[0])), slice(max(oy, 0), min(oy+h, self.size[1]))
        canvas[sy, sx] = im[sy.start-oy:sy.stop-oy, sx.start-ox:sx.stop-ox]
        a = canvas[..., 3]
        out = a + self.a*(1-a)
        k = np.divide(a, out, out=np.zeros_like(a), where=out > 0)[..., None]
        self.rgb, self.a = canvas[..., :3]*k + self.rgb*(1-k), out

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

    def _mask(self, g):
        keep = self.rgb, self.a
        self.rgb, self.a = np.zeros_like(self.rgb), np.zeros_like(self.a)
        self.fill(g, "#FFFFFF")
        mask, (self.rgb, self.a) = self.a, keep
        return mask

    def fade(self, g, color, top, bottom, power):
        _, y0, _, y1 = g.bounds
        t = np.clip((np.arange(self.size[1])[:, None]/self.PPU + self.y0 - y0)/max(y1-y0, 1e-6), 0, 1)
        self._over(color, self._mask(g)*(bottom*(1-t)**power + top*t**power))

    def glow(self, x, y, rx, ry, color, alpha, inside=None):
        Y, X = np.mgrid[:self.size[1], :self.size[0]]/self.PPU
        r = np.clip((np.hypot((X+self.x0-x)/rx, (Y+self.y0-y)/ry) - .15)/.85, 0, 1)
        self._over(color, alpha*(1 - r*r*(3-2*r))*(1 if inside is None else self._mask(inside)))

    def apply(self, ob, local=False):
        """Project onto ob from the front, in world space or (local) in its own coordinates."""
        im = bpy.data.images.new("face", *self.size, alpha=True)
        im.alpha_mode = "CHANNEL_PACKED"
        im.pixels.foreach_set(np.dstack([self.rgb, self.a]).astype(np.float32).ravel())
        im.pack()
        for slot in range(1 if local else len(ob.data.materials)):
            m = ob.data.materials[slot].copy()
            ob.data.materials[slot] = m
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
            if local:
                geo = add("ShaderNodeTexCoord")
            link(geo.outputs["Object" if local else "Position"], mp.inputs[0])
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


def polish(ob, rough=.24, coat=.3, glow=.75, deepen=.8, start=.7, full=.92, light=(-.3, .94, .16), flush=.24):
    """Make a solid's very top shinier: from `start` to `full` of its height the surface gets less rough, and a soft reflection of the light
    appears. The skin under it turns a little deeper and pinker (flush), or the shine would not show on light tones."""
    old = ob.active_material
    name = old.name.split(".")[0]                       # outlines and glow go by the part before the dot
    key = name + ".polished"
    if key not in bpy.data.materials:
        m = old.copy()
        m.name = key
        t = m.node_tree
        add, link = t.nodes.new, t.links.new
        b = t.nodes["Principled BSDF"]
        where, sep = add("ShaderNodeTexCoord"), add("ShaderNodeSeparateXYZ")
        link(where.outputs["Generated"], sep.inputs[0])

        def rising(lo, hi):
            mr = add("ShaderNodeMapRange")
            mr.interpolation_type = "SMOOTHSTEP"
            for k, v in (("From Min", start), ("From Max", full), ("To Min", lo), ("To Max", hi)):
                mr.inputs[k].default_value = v
            link(sep.outputs["Y"], mr.inputs["Value"])
            return mr.outputs[0]
        for k, top in (("Roughness", rough), ("Coat Weight", coat), ("Coat Roughness", .16)):
            link(rising(b.inputs[k].default_value, top), b.inputs[k])
        spot = add("ShaderNodeMath")
        spot.operation = "MULTIPLY"
        shadow, body = map(linear, RAMPS[name][:2])
        pale = body[1]                                  # the lighter the skin, the more it takes for the shine to show
        link(_reflections(t, glow*(.6+.7*pale), False, light), spot.inputs[0])
        link(rising(0, 1), spot.inputs[1])
        color = b.inputs["Base Color"].links[0].from_socket
        under = [a + (d-a)*.55*pale for a, d in zip(body, shadow)]
        rosy = [v*(.35+.65*max(body[:3])) for v in linear("#FF7F93")[:3]] + [1]         # as bright as the skin allows
        under = [a + (r-a)*flush for a, r in zip(under, rosy)]
        sheen = [1 - (1-v)*flush for v in linear("#FFC4CE")[:3]] + [1]
        for amount, tint_ in ((rising(0, deepen), under), (spot.outputs[0], sheen)):
            mix = add("ShaderNodeMix")
            mix.data_type = "RGBA"
            mix.inputs[7].default_value = tint_
            link(amount, mix.inputs[0])
            link(color, mix.inputs[6])
            color = mix.outputs[2]
        link(color, b.inputs["Base Color"])
        link(color, b.inputs["Emission Color"])
    ob.data.materials[0] = bpy.data.materials[key]


def studio(scene):
    def area(loc, size, power, color=(1, 1, 1)):
        d = bpy.data.lights.new("Light", "AREA")
        d.shape, d.size, d.energy, d.color = "DISK", size, power, color
        o = bpy.data.objects.new("Light", d)
        o.location = loc
        o.rotation_euler = (-Vector(loc)).to_track_quat("-Z", "Y").to_euler()
        scene.collection.objects.link(o)
    area((-2.6, 3.4, 4.2), 1.1, 330)                      # key, upper left
    area((3.2, .4, 4.5), 4, 45, (1, .95, .88))            # warm fill
    area((1.8, -3.6, 1.0), 2.2, 42, (1, .84, .62))        # bounce under the chin
    w = bpy.data.worlds.new("World")
    scene.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (.86, .92, 1, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = .34


class Canvas:
    def __init__(self, name="emoji"):
        self.col = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(self.col)
        self.m = [1, 0, 0, 1, 0, 0]
        self.h = np.zeros((N, N))
        self.turn = None
        self.depth = 0            # pushes everything drawn towards (+) or away from the camera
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
        verts = np.r_[np.c_[v, zf+self.depth], np.c_[v, zb+self.depth]].tolist()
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

    def fade(self, g, color, top=0.0, bottom=0.0, power=1.5):
        """Painted vertical gradient inside g, from alpha `top` to alpha `bottom`."""
        g = self._xf(g)
        for s in self.solids:
            if s[1].intersects(g) and s[2]:
                s[2].fade(g, color, top, bottom, power)

    def glint(self, g, x, y, rx, ry, color, alpha):
        """Soft round glow at (x, y), clipped to g."""
        p, g = self._xf(ell(x, y, .01)).centroid, self._xf(g)
        k = self._scale
        for s in self.solids:
            if s[1].intersects(g) and s[2]:
                s[2].glow(p.x, p.y, rx*k, ry*k, color, alpha, g)

    def line(self, pts, color, w=.05, taper=0.0):
        self._paint(stroke(pts, w, taper), color, .75)

    def rim(self, g, color, w=.03):
        self._paint(g.boundary.buffer(w/2), color, .75)

    def hand(self, tone, pose, x=0, y=0, z=0, rot=(0, 0, 0), s=1.0, mirror=False):
        from . import hand
        a, b, c, d, e, f = self.m
        return hand.place(self.col, material(tone), pose, (a*x+b*y+e, c*x+d*y+f, z*self._scale + self.depth), rot, s*self._scale, mirror)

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
