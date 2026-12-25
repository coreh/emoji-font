"""Shared kit for objects, activities and clothing: a Model with more ways to build solids, and finished parts.

    m = Gear(c, x, y, z, rot=(tilt, turn, roll), s=1)     # turned about its own axis, then tilted, then rolled in the picture

Primitives  rod pillow clay loft surface band rope coil prism sheet_text painted_ball
Parts       see the sections below (cards, books, paper, screens, handles, locks, ...)
"""
import math

import bpy
import numpy as np
import shapely
from mathutils import Matrix, Vector
from shapely import contains_xy

from . import sculpt
from .lettering import text
from .mesh import inflate, triangulate
from .palette import WHITE, glass, tint
from .props import Model, R
from .sculpt import capsule3, ellipsoid, roundbox, smax, smin
from .shapes import *

T = tint
WOOD, WOODLIGHT, LEATHER = "#A9683A", "#D9A566", "#8A5230"
SILVER, IRON, BLACK = "steel", "#7D88A6", "#33343F"
BRASS = "#E3B23C"


class Gear(Model):
    def __init__(self, c, x=0, y=0, z=0, rot=(0, 0, 0), s=1.0):
        super().__init__(c, x, y, z, rot, s)
        self.root.rotation_mode = "YXZ"

    def pose(self, *turns):
        """Orient the group by successive (axis, degrees) turns, the last one outermost."""
        M = Matrix.Identity(3)
        for axis, deg in turns:
            M = Matrix.Rotation(R(deg), 3, axis)@M
        self.root.rotation_euler = M.to_euler("YXZ")
        return self

    def _link(self, data, mats, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1), bevel=0):
        ob = super()._link(data, mats, loc, rot, scale, bevel)
        ob.rotation_mode = "YXZ"
        return ob

    def _mesh(self, v, f, mat, normals=None, loc=(0, 0, 0), rot=(0, 0, 0), sharp=None):
        me = bpy.data.meshes.new("gear")
        me.from_pydata(np.asarray(v).tolist(), [], np.asarray(f).tolist() if isinstance(f, np.ndarray) else f)
        me.shade_smooth()
        if normals is not None:
            me.normals_split_custom_set_from_vertices(normals)
        if sharp:
            me.set_sharp_from_angle(angle=R(sharp))
        return self._link(me, mat, loc, rot)

    def rod(self, a, b, r, mat, r2=None, bevel=.012, n=48):
        """Straight cylinder or cone from a to b with crisp ends."""
        a, b = Vector(a), Vector(b)
        d = b-a
        ob = self.lathe([(r, 0), (r if r2 is None else r2, d.length)], mat, a, bevel=bevel, n=n)
        ob.rotation_euler = Vector((0, 1, 0)).rotation_difference(d).to_euler("YXZ")
        return ob

    def turned(self, a, b, profile, mats, bevel=.012, band=None, smooth=35):
        """Lathe with its axis running from a to b; profile heights are in units of length from a."""
        a, b = Vector(a), Vector(b)
        ob = self.lathe(profile, mats, a, bevel=bevel, band=band, smooth=smooth)
        ob.rotation_euler = Vector((0, 1, 0)).rotation_difference(b-a).to_euler("YXZ")
        return ob

    def pillow(self, g, mat, height=.5, back=.8, loc=(0, 0, 0), rot=(0, 0, 0), step=None):
        """Inflated outline (a Canvas.puff that can be placed and tilted)."""
        g = g.simplify(.0008)
        for p in getattr(g, "geoms", [g]):
            if p.area < 1e-5:
                continue
            v, f = triangulate(p, step or max(.01, min(math.sqrt(p.area)/36, .04)))
            h, nrm = inflate(p, v, f, height)
            t = v[f]
            a, b = t[:, 1]-t[:, 0], t[:, 2]-t[:, 0]
            flip = a[:, 0]*b[:, 1] - a[:, 1]*b[:, 0] < 0
            f = f.copy()
            f[flip] = f[flip][:, ::-1]
            rim = h < 1e-6
            n = len(v)
            back_i = np.where(rim, np.arange(n), np.arange(n)+n)
            fb = back_i[f][:, ::-1]
            fb = fb[~rim[f].all(1)]
            ob = self._mesh(np.r_[np.c_[v, h], np.c_[v, -h*back]], f.tolist()+fb.tolist(), mat,
                            np.r_[nrm, nrm*(1, 1, -1)], loc, rot)
        return ob

    def clay(self, field, lo, hi, mat, step=.02, loc=(0, 0, 0), rot=(0, 0, 0)):
        """Mesh a distance field (see sculpt.py) as a part."""
        v, f, n = sculpt.mesh(field, lo, hi, step)
        return self._mesh(v, f, mat, n, loc, rot)

    def loft(self, rings, mat, loc=(0, 0, 0), rot=(0, 0, 0), caps=True, sharp=50, bevel=0):
        """Skin over a stack of closed rings, each an (n, 3) array."""
        P = np.asarray(rings, float)
        k, n = P.shape[:2]
        f = [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(k-1) for j in range(n)]
        if caps:
            f += [tuple(range(n))[::-1], tuple(range((k-1)*n, k*n))]
        me = bpy.data.meshes.new("loft")
        me.from_pydata(P.reshape(-1, 3).tolist(), [], f)
        import bmesh
        bm = bmesh.new()
        bm.from_mesh(me)
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bm.to_mesh(me)
        bm.free()
        me.shade_smooth()
        me.set_sharp_from_angle(angle=R(sharp))
        return self._link(me, mat, loc, rot, bevel=bevel)

    def surface(self, P, mat, thick=.03, image=None, loc=(0, 0, 0), rot=(0, 0, 0), sharp=50):
        """Thick skin over a grid of points (rows bottom to top, columns left to right; front faces the viewer).

        image: optional RGBA array stretched over it.
        """
        from .canvas import linear                                                       # noqa: F401
        P = np.asarray(P, float)
        ny, nx = P.shape[:2]
        du, dv = np.gradient(P, axis=1), np.gradient(P, axis=0)
        N = np.cross(du, dv)
        N /= np.maximum(np.linalg.norm(N, axis=-1), 1e-9)[..., None]
        v = np.r_[(P+N*thick/2).reshape(-1, 3), (P-N*thick/2).reshape(-1, 3)]
        n = nx*ny
        q = lambda i, j: j*nx+i
        f = [(q(i, j), q(i+1, j), q(i+1, j+1), q(i, j+1)) for j in range(ny-1) for i in range(nx-1)]
        edge = [q(i, 0) for i in range(nx)] + [q(nx-1, j) for j in range(1, ny)] \
            + [q(i, ny-1) for i in range(nx-2, -1, -1)] + [q(0, j) for j in range(ny-2, 0, -1)]
        side = [(edge[k], edge[k]+n, edge[(k+1) % len(edge)]+n, edge[(k+1) % len(edge)]) for k in range(len(edge))]
        ob = self._mesh(v, f + [tuple(a+n for a in p[::-1]) for p in f] + side, mat, None, loc, rot, sharp)
        if image is not None:
            u, w = np.meshgrid(np.linspace(0, 1, nx), np.linspace(0, 1, ny))
            wrap(ob, np.tile(u.ravel(), 2), np.tile(w.ravel(), 2), image)
        return ob

    def band(self, pts, width, mat, thick=.03, up=(0, 0, 1), image=None):
        """Flat strip whose centre line is pts; `up` is the direction of its width."""
        p = np.asarray(pts, float)
        if p.shape[1] == 2:
            p = np.c_[p, np.zeros(len(p))]
        w = np.broadcast_to(np.asarray(width, float), (len(p),))
        up = np.broadcast_to(np.asarray(up, float), p.shape)
        up = up/np.linalg.norm(up, axis=1)[:, None]
        return self.surface(np.stack([p + up*(w*k)[:, None] for k in np.linspace(-.5, .5, 5)]), mat, thick, image)

    def carve(self, mat, front=None, side=None, top=None, depth=1.0, r=.08, holes=(), step=.02, z=0, loc=(0, 0, 0), rot=(0, 0, 0)):
        """Solid with the given silhouettes: front (x, y), side (z, y), top (x, z); any two or three.

        holes: ellipsoids ((x, y, z), (rx, ry, rz)) scooped out. r rounds the edges where the silhouettes meet.
        """
        views = [(field2(g), a, b, g.bounds) for g, a, b in ((front, 0, 1), (side, 2, 1), (top, 0, 2)) if g is not None]
        lo, hi = np.array([-9., -9, -depth/2]), np.array([9., 9, depth/2])
        if any(b == 2 or a == 2 for _, a, b, _ in views):
            lo[2], hi[2] = -9, 9
        for _, a, b, q in views:
            lo[a], lo[b], hi[a], hi[b] = max(lo[a], q[0]), max(lo[b], q[1]), min(hi[a], q[2]), min(hi[b], q[3])
        flat = len(views) == 1

        def f(P):
            d = None
            for g, a, b, _ in views:
                e = g(P[..., a], P[..., b])
                d = e if d is None else smax(d, e, r)
            if flat:
                d = smax(d, np.abs(P[..., 2])-depth/2, r)
            for at, rad in holes:
                d = smax(d, -ellipsoid(P, at, rad), .03)
            return d
        e = 2*step
        return self.clay(f, lo-e, hi+e, mat, step, (loc[0], loc[1], loc[2]+z), rot)

    def rope(self, pts, r, mat, turns=8, strands=2, closed=False):
        """Twisted strands along a 3D path. mat may be a list, one per strand."""
        p = resample(pts, max(60, int(turns*14)), closed)
        t = np.gradient(p, axis=0)
        t /= np.linalg.norm(t, axis=1)[:, None]
        a = np.cross(t, (0, 0, 1))
        a /= np.maximum(np.linalg.norm(a, axis=1), 1e-6)[:, None]
        b = np.cross(t, a)
        w = np.linspace(0, 2*math.pi*turns, len(p), endpoint=not closed)
        for k in range(strands):
            q = w + 2*math.pi*k/strands
            self.tube(p + (a*np.cos(q)[:, None] + b*np.sin(q)[:, None])*r*.52, r*.58,
                      mat[k % len(mat)] if isinstance(mat, (list, tuple)) else mat, closed)

    def coil(self, a, b, R_, r, mat, turns=5):
        """Helix wound around the axis a-b."""
        a, b = Vector(a), Vector(b)
        e = Vector((0, 1, 0)).rotation_difference(b-a).to_matrix()
        L = (b-a).length
        return self.tube([a + e@Vector((R_*math.cos(t), L*t/(2*math.pi*turns), R_*math.sin(t)))
                          for t in np.linspace(0, 2*math.pi*turns, turns*28)], r, mat)

    def painted_ball(self, x, y, z, r, mat, pattern, turn=(0, 0, 0)):
        """Ball whose visible half is coloured by pattern(P): unit vectors (n, 3) -> RGBA uint8 (n, 4)."""
        ob = self.ball(x, y, z, r, mat)
        k = 420
        X, Y = np.meshgrid(np.linspace(-1, 1, k), np.linspace(1, -1, k))
        q = X*X+Y*Y
        s = np.sqrt(np.maximum(q, 1))                                            # a skirt past the silhouette
        X, Y = X/s*.9995, Y/s*.9995
        P = np.c_[X.ravel(), Y.ravel(), np.sqrt(np.maximum(1-X*X-Y*Y, 0)).ravel()]
        P = P@np.array(turned_matrix(turn))
        # scaling lives on the object, so its own coordinates are those of the unit ball
        self.print(ob, [(pattern(P).reshape(k, k, 4), (-1, -1, 1, 1))])
        return ob


# ---------------------------------------------------------------- helpers

def turned_matrix(rot):
    x, y, z = (R(v) for v in rot)
    return Matrix.Rotation(z, 3, "Z")@Matrix.Rotation(x, 3, "X")@Matrix.Rotation(y, 3, "Y")


def resample(pts, n, closed=False):
    p = np.asarray(pts, float)
    if p.shape[1] == 2:
        p = np.c_[p, np.zeros(len(p))]
    if closed:
        p = np.vstack([p, p[:1]])
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    t = np.linspace(0, d[-1], n, endpoint=not closed)
    return np.stack([np.interp(t, d, p[:, i]) for i in range(3)], 1)


def field2(g, step=.012, pad=.3):
    """Fast signed distance to a 2D outline, tabulated."""
    from scipy.ndimage import map_coordinates
    x0, y0, x1, y1 = g.bounds
    X, Y = np.meshgrid(np.arange(x0-pad, x1+pad, step), np.arange(y0-pad, y1+pad, step))
    shapely.prepare(g)
    p = shapely.points(X, Y)
    D = shapely.distance(g.boundary, p)*np.where(shapely.contains(g, p), -1, 1)
    return lambda a, b: map_coordinates(D, [(b-y0+pad)/step, (a-x0+pad)/step], order=1, mode="nearest")


def rgba(h, a=255):
    return np.array([int(h[i:i+2], 16) for i in (1, 3, 5)] + [a], np.uint8)


def paint(base, *layers):
    """Colour array from a base "#hex" (or None for clear) and (mask, "#hex") layers."""
    n = len(layers[0][0])
    out = np.tile(rgba(base) if base else np.zeros(4, np.uint8), (n, 1)).astype(float)
    for mask, col in layers:
        k = np.asarray(mask, float)[:, None]
        c = rgba(col).astype(float)
        if not base:
            out[:, :3] = np.where(out[:, 3:] == 0, c[:3], out[:, :3])
        out = out*(1-k) + c*k
    return np.clip(out, 0, 255).astype(np.uint8)


def near(P, curve, w, soft=.012):
    """Soft mask of the directions P that lie within w of a curve on the unit sphere."""
    from scipy.spatial import cKDTree
    d, _ = cKDTree(curve).query(P)
    return np.clip((w-d)/soft + .5, 0, 1)


def picture(marks, bounds, ppu=400):
    """Rasterise [(geometry, "#hex"), ...] to an RGBA array covering bounds."""
    from .canvas import Texture
    t = Texture(bounds)
    for g, col in marks:
        t.fill(g, col) if isinstance(col, str) else t.picture(g, *col)
    return (np.dstack([t.rgb, t.a])[::-1]*255+.5).astype(np.uint8)


def wrap(ob, u, v, image, rough=None):
    """Stretch an RGBA array over a mesh with per-vertex texture coordinates."""
    me = ob.data
    uv = me.uv_layers.new(name="UVMap")
    idx = np.empty(len(me.loops), int)
    me.loops.foreach_get("vertex_index", idx)
    uv.data.foreach_set("uv", np.c_[u[idx], v[idx]].astype(np.float32).ravel())
    im = bpy.data.images.new("wrap", image.shape[1], image.shape[0], alpha=True)
    im.alpha_mode = "CHANNEL_PACKED"
    im.pixels.foreach_set((image[::-1]/255).astype(np.float32).ravel())
    im.pack()
    mat = me.materials[0].copy()
    me.materials[0] = mat
    t = mat.node_tree
    tex, uvn, mix, b = t.nodes.new("ShaderNodeTexImage"), t.nodes.new("ShaderNodeUVMap"), t.nodes.new("ShaderNodeMix"), t.nodes["Principled BSDF"]
    tex.image, tex.extension = im, "EXTEND"
    mix.data_type = "RGBA"
    t.links.new(uvn.outputs[0], tex.inputs[0])
    if b.inputs["Base Color"].is_linked:
        t.links.new(b.inputs["Base Color"].links[0].from_socket, mix.inputs[6])
    else:
        mix.inputs[6].default_value = b.inputs["Base Color"].default_value
    t.links.new(tex.outputs[0], mix.inputs[7])
    t.links.new(tex.outputs[1], mix.inputs[0])
    for s in ("Base Color", "Emission Color"):
        t.links.new(mix.outputs[2], b.inputs[s])
    return ob


def stripes(x0, y0, x1, n, gap, h, ragged=(1, .94, 1, .88, .97, .6), color="#8E9AB8"):
    """Lines of print, top line first, as marks for print()."""
    return [(union(*[rbox(x0, y0-i*gap-h/2, x0+(x1-x0)*ragged[i % len(ragged)], y0-i*gap+h/2, h*.45) for i in range(n)]), color)]


def circle3(R_, z=0, n=48, a0=0, a1=360):
    t = np.radians(np.linspace(a0, a1, n))
    return np.c_[R_*np.cos(t), R_*np.sin(t), np.full(n, z)]


# ---------------------------------------------------------------- finished parts

CONFETTI = ("red", "sun", "blue", "green", "purple", "orange", "pink")


def confetti(c, spots, s=.1, z=.3):
    for i, (x, y) in enumerate(spots):
        m = Gear(c, x, y, z, (30*math.sin(i*2.1), 40*math.cos(i*1.7), i*47 % 90), 1)
        m.box(0, 0, 0, s, s*.85, .03, CONFETTI[i % len(CONFETTI)], .008)


def streamer(m, a, b, mat, r=.07, turns=2.5, w=.075, curl=None):
    """Paper streamer curling from a to b."""
    a, b = np.array(a, float), np.array(b, float)
    d = (b-a)/np.linalg.norm(b-a)
    n = np.array([-d[1], d[0], 0])
    t = np.linspace(0, 1, 70)[:, None]
    q = 2*math.pi*turns*t
    p = a + (b-a)*t + n*r*np.sin(q)*(.5+t*.5) + np.array([0, 0, 1])*r*.9*np.cos(q)
    m.band(p, w, mat, .018, up=d + np.array([0, 0, .35]))


def photo(c, marks, frame="white", w=.86, h=.86, edge=.1, tilt=(4, -8, 0), sky=None, s=1.0):
    """Printed picture in a slim frame. Returns the model; its picture surface is at z = .06."""
    m = Gear(c, 0, 0, 0, tilt, s)
    m.slab(rbox(-w, -h, w, h, .06), .12, frame, bevel=.035)
    x, y = w-edge, h-edge
    ob = m.slab(rbox(-x, -y, x, y, .02), .05, T(sky or "#2A2A5A"), z=.05, bevel=.01)
    m.print(ob, marks, (-x, -y, x, y))
    return m


def spark(R_=1.0, r=.3, n=4, rot=90):
    """Twinkle with concave sides."""
    a = [math.radians(rot + i*180/n) for i in range(2*n)]
    pts = []
    for i in range(n):
        p, q = a[2*i], a[(2*i+2) % (2*n)]
        p0, p2 = np.array([math.cos(p), math.sin(p)])*R_, np.array([math.cos(q), math.sin(q)])*R_
        mid = a[2*i+1]
        p1 = np.array([math.cos(mid), math.sin(mid)])*r*.35
        for t in np.linspace(0, 1, 14, endpoint=False):
            pts.append((1-t)**2*p0 + 2*t*(1-t)*p1 + t*t*p2)
    return Polygon(pts).buffer(-.012).buffer(.03)


def burst(m, x, y, z, s=.3, n=9, seed=0):
    """Cartoon spark: layered jagged stars."""
    for i, (k, mat) in enumerate(((1, "red"), (.74, "orange"), (.46, "sun"))):
        g = star(0, 0, s*k, s*k*.55, n, 90+seed+i*8)
        m.slab(affinity.translate(g, x, y), .07, mat, z=z+i*.05, bevel=.02)


def medal(c, mark, metal="gold", mark_mat=None, tail=("#3E66C8", "#FFFFFF", "#EC4632")):
    """Round medal on a V of striped ribbon."""
    m = Gear(c, 0, 0, 0, (0, 0, 0), 1)
    for k in (-1, 1):
        for i, col in enumerate(tail):
            o = (i-1)*.115
            g = poly((k*.42+o-.062, .97), (k*.42+o+.062, .97), (k*.06+o+.062, .2), (k*.06+o-.062, .2))
            m.slab(g, .06, T(col), z=.02+k*.05, bevel=.01)
    m.ring(0, .27, .0, .1, .035, metal, (90, 0, 0))
    g = Gear(c, 0, -.32, .1, (0, -8, 0), 1)
    g.lathe([(.01, .03), (.5, .03), (.51, .075), (.55, .1), (.6, .1), (.635, .06), (.635, -.06), (.6, -.1), (.01, -.1)][::-1], metal, rot=(90, 0, 0), n=96)
    g.slab(mark, .1, mark_mat or metal, z=.07, bevel=.035)
    return g


def flat_box(m, x, y, z, w, h, d, mat, marks=None, r=.05, bevel=.02, rot=(0, 0, 0)):
    """Rounded card or tile lying at (x, y, z), printed on its front in coordinates centred on it."""
    ob = m.slab(rbox(-w/2, -h/2, w/2, h/2, r), d, mat, loc=(x, y, z), bevel=bevel, rot=rot)
    if marks:
        m.print(ob, marks, (-w/2, -h/2, w/2, h/2))
    return ob


# ---------------------------------------------------------------- paper, books, screens

def lines_of_print(w, h, n=7, top=.14, side=.12, color="#98A4C6", weight=.05, title=None):
    """Marks for a page of size w x h centred on the origin."""
    gap = (h*(1-top)-side*h*.6)/n
    y0 = h/2-h*top
    out = stripes(-w/2+w*side, y0-(gap*1.3 if title else 0), w/2-w*side, n-(1 if title else 0), gap, weight, color=color)
    if title:
        out.append((rbox(-w/2+w*side, y0-weight*1.1, w*.12, y0+weight*1.1, weight*.5), title))
    return out


def sheet(m, w, h, marks=(), x=0, y=0, z=0, curl=None, mat="white", bend=.0, thick=.02, amount=.42, rot=(0, 0, 0), r=.1):
    """Printed sheet of paper. curl: corner that lifts and folds over ("tr", "br", "bl", "tl") or edge ("b")."""
    n = 48
    U, V = np.meshgrid(np.linspace(-.5, .5, n)*w, np.linspace(-.5, .5, n)*h)
    P = np.dstack([U, V, bend*(1-(2*U/w)**2)])
    if curl:
        if curl == "b":
            d, at = np.array((0., -1.)), h*(.5-amount*.5)
        else:
            d = np.array(((1. if "r" in curl else -1.)*h, (1. if "t" in curl else -1.)*w))/math.hypot(w, h)
            at = (w*abs(d[0])+h*abs(d[1]))/2 - amount*math.hypot(w, h)*.42
        t = U*d[0]+V*d[1]-at
        a = np.clip(t/r, 0, math.pi*.94)
        over = np.maximum(t-r*math.pi*.94, 0)
        along = np.where(t > 0, r*np.sin(a)-over*math.cos(.06*math.pi), t)
        P[..., 0] += (along-t)*d[0]
        P[..., 1] += (along-t)*d[1]
        P[..., 2] += np.where(t > 0, r*(1-np.cos(a))-over*math.sin(.06*math.pi)*.4, 0)
    image = picture([(rbox(-w/2, -h/2, w/2, h/2, .0005), "#FFFFFF"), *marks], (-w/2, -h/2, w/2, h/2)) if marks else None
    ob = m.surface(P, mat, thick, image, loc=(x, y, z), rot=rot)
    return ob


def book(m, mat, w=1.16, h=1.6, d=.34, marks=(), x=0, y=0, z=0, spine=None, rot=(0, 0, 0)):
    """Closed book standing upright, spine on the left. Marks print on the cover, centred on it."""
    e = turned_matrix(rot)
    at = lambda a, b, q: tuple(Vector((x, y, z)) + e@Vector((a, b, q)))
    put = lambda a, b, q, A, B, C, k, bev: m.box(*at(a, b, q), A, B, C, k, bev, rot)
    put(.02, 0, 0, w-.1, h-.1, d-.02, "white", .02)
    for q in np.linspace(-d*.3, d*.3, 4):
        put(.024, 0, q, w-.1, h-.096, .016, "steel", .004)
    put(0, 0, -d/2, w, h, .06, mat, .025)
    ob = m.slab(rbox(-w/2, -h/2, w/2, h/2, .035), .06, mat, loc=at(0, 0, d/2), rot=rot, bevel=.022)
    s = m.carve(spine or mat, front=rbox(-.09, -h/2, .09, h/2, .02), top=ell(0, 0, .075, d/2+.03), r=.03, loc=at(-w/2+.02, 0, 0), rot=rot)
    if marks:
        m.print(ob, marks, (-w/2, -h/2, w/2, h/2))
    return ob


def spiral(m, xs, y, z, r=.075, mat="steel", w=.018, vertical=False):
    """Binding rings through the top (or left) edge of a pad."""
    for q in xs:
        p = [(q+.02*math.sin(t), y+r*math.cos(t), z+r*1.2*math.sin(t)) for t in np.linspace(0, 2*math.pi, 28, endpoint=False)]
        if vertical:
            p = [(b, a, k) for a, b, k in p]
        m.tube(p, w, mat, True)


def letter(m, w=1.7, h=1.16, mat="paper", seal=None, z=0):
    """Closed envelope."""
    m.box(0, 0, z, w, h, .1, mat, .03)
    for k in (-1, 1):
        m.tube([(k*w*.48, -h*.46, z+.052), (k*w*.1, .0, z+.052)], .012, "steel")
    m.slab(poly((-w*.483, h*.483), (w*.483, h*.483), (w*.055, -h*.1), (-w*.055, -h*.1), r=.05), .05, mat, z=z+.075, bevel=.02)
    if seal:
        m.slab(heart(0, -.06, .19), .1, seal, z=z+.12, bevel=.045)


def coin(m, x, y, z, r, mark=None, mat="gold", rot=(0, 0, 0), depth=.14):
    """Coin facing the viewer with a raised rim and mark."""
    e = turned_matrix(rot)
    m.lathe([(r*.98, -depth/2), (r, -depth/2+.02), (r, depth/2-.02), (r*.96, depth/2), (r*.86, depth/2), (r*.82, depth/2-.03), (.01, depth/2-.03)],
            mat, (x, y, z), (rot[0]+90, rot[1], rot[2]), bevel=.008, n=96)
    if mark is not None:
        m.slab(affinity.scale(mark, r, r, origin=(0, 0)), .05, mat, loc=tuple(Vector((x, y, z))+e@Vector((0, 0, depth/2-.01))), rot=rot, bevel=.02)


def keys(rows, x0, y0, x1, y1, gap=.02):
    """Outlines of a keyboard's keys: rows of relative widths, top row first."""
    out = []
    h = (y1-y0)/len(rows)
    for j, row in enumerate(rows):
        k = (x1-x0)/sum(row)
        x = x0
        for w in row:
            out.append(rbox(x+gap/2, y1-(j+1)*h+gap/2, x+w*k-gap/2, y1-j*h-gap/2, .012))
            x += w*k
    return union(*out)


def padlock(m, x=0, y=0, z=0, s=1.0, mat="gold", open=False, hole=True):
    """Padlock body with its shackle; y is the middle of the body."""
    g = Vector((x, y, z))
    q = lambda a, b, d=0: tuple(g + Vector((a, b, d))*s)
    m.carve(mat, front=rbox(-.62, -.46, .62, .46, .12), side=rbox(-.24, -.46, .24, .46, .1), r=.07) if s == 1 and not (x or y or z) else \
        m.box(*g, 1.24*s, .92*s, .48*s, mat, .1*s)
    up = .16 if open else 0
    arch = [(-.4, .3)] + [(.4*math.cos(t), .66+.4*math.sin(t)) for t in np.linspace(math.pi, 0, 24)] + [(.4, .62 if open else .3)]
    m.tube([q(a, b+up) for a, b in arch], .095*s, "steel")
    if hole:
        m.slab(affinity.scale(union(ell(0, .06, .12), poly((-.05, .04), (.05, .04), (.09, -.22), (-.09, -.22), r=.015)), s, s, origin=(0, 0)), .03, "coffee", loc=q(0, 0, .245), bevel=.008)


def key_(m, x=0, y=0, z=0, s=1.0, mat="gold", rot=0):
    """Flat door key, bow up, bit down."""
    bow_ = ell(0, .5, .42, .42).difference(ell(0, .66, .12))
    blade = union(rbox(-.13, -.92, .13, .2, .02), poly((.1, -.1), (.24, -.16), (.24, -.3), (.12, -.36), (.25, -.44), (.25, -.56), (.12, -.62), (.22, -.7), (.22, -.8), (.0, -.96), (-.13, -.86), (-.1, -.1)))
    g = affinity.scale(union(bow_, blade).buffer(-.012).buffer(.024).buffer(-.012), s, s, origin=(0, 0))
    m.slab(g, .14*s, mat, loc=(x, y, z), rot=(0, 0, rot), bevel=.045*s)
    r = turned_matrix((0, 0, rot))
    m.slab(affinity.scale(rbox(-.025, -.8, .025, .12, .02), s, s, origin=(0, 0)), .03*s, "crust" if mat == "gold" else mat, loc=tuple(Vector((x, y, z+.07*s))), rot=(0, 0, rot), bevel=.01*s)


def arrow_solid(m, x, y, z, s, up=True, mat="red", rot=0):
    g = poly((-.16, .42), (.16, .42), (.16, .02), (.42, .02), (0, -.44), (-.42, .02), (-.16, .02), r=.035)
    m.slab(affinity.scale(g, s, -s if up else s, origin=(0, 0)), .2*s, mat, loc=(x, y, z), rot=(0, 0, rot), bevel=.06*s)


def pencil(m, y0=-1.0, y1=1.0, r=.17):
    """Hexagonal pencil along y, point at y0."""
    a = np.radians(np.arange(0, 360, 60)+30)
    ring = lambda q, y, w=0: np.c_[q*np.sin(a), np.full(6, y), q*np.cos(a)]

    m.loft([ring(r, y0+.42), ring(r, y1-.36)], "sun", sharp=30, bevel=.012)
    m.lathe([(.045, y0+.13), (r*.98, y0+.43)], "cream", bevel=0, smooth=80)
    m.lathe([(.004, y0), (.05, y0+.14)], "dark", bevel=0, smooth=80)
    m.lathe([(r*1.02, y1-.37), (r*1.02, y1-.2)], "steel", bevel=.01)
    for y in (y1-.33, y1-.24):
        m.ring(0, y, 0, r*1.02, .016, "steel")
    m.lathe([(r*.98, y1-.2), (r*.98, y1-.05), (r*.8, y1), (.02, y1)], "pink", bevel=.02)
