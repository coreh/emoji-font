"""Runs a drawing without modelling it: every part leaves its outline, its place and its colour. The camera looks straight on, so that a
sign that stands a little turned in the 3D pictures is exactly the outline it was made from.

record(fn) -> [Layer], bottom first
"""
import math
import re
import sys
from collections import namedtuple

import bpy
import numpy as np
import shapely
from mathutils import Euler, Matrix, Vector
from shapely import affinity
from shapely.geometry import LineString, MultiPoint, Point, Polygon
from shapely.ops import unary_union

from emojikit import palette
from emojikit.canvas import Canvas
from emojikit.gear import Gear
from emojikit.props import Model

Layer = namedtuple("Layer", "shape color kind")             # kind: slab, print, tube, or mesh (a solid that has no outline of its own)
TURN = 46                                                   # a group turned less than this is seen from the front instead
NOTES = {}                                                  # object name -> what was drawn
ORDER = []


def color(name):
    name = re.sub(r"\.\d{3}$", "", name)                    # a copy of a material
    if name in palette.RAMPS:
        return palette.RAMPS[name][1].upper()
    return name.upper() if name.startswith("#") else "#888888"


def clean(g):
    """Only areas."""
    if g.is_empty:
        return g
    g = g.buffer(0) if not g.is_valid else g
    if g.geom_type == "GeometryCollection":
        g = unary_union([p for p in g.geoms if p.area > 0])
    return g


def note(ob, **kw):
    NOTES[ob.name] = kw
    ORDER.append(ob.name)
    return ob


def prism(g, depth):
    """The least of a mesh that has the right size."""
    x0, y0, x1, y1 = g.bounds
    me = bpy.data.meshes.new("slab")
    me.from_pydata([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (-depth/2, depth/2)], [], [(0, 1, 3, 2), (4, 6, 7, 5)])
    return me


def slab(self, g, depth, mat, z=0, bevel=.025, loc=(0, 0, 0), rot=(0, 0, 0)):
    ob = self._link(prism(g, depth), mat, (loc[0], loc[1], loc[2]+z), rot)
    return note(ob, kind="slab", g=g, depth=depth, mat=mat)


def pillow(self, g, mat, height=.5, back=.8, loc=(0, 0, 0), rot=(0, 0, 0), step=None):
    d = .3*height
    return note(self._link(prism(g, d), mat, loc, rot), kind="slab", g=g, depth=d, mat=mat)


def print_(self, ob, marks, bounds=None):
    NOTES.setdefault(ob.name, {}).setdefault("marks", []).extend((g, k) for g, k in marks if isinstance(k, str))
    if any(not isinstance(k, str) for _, k in marks):
        NOTES[ob.name]["picture"] = True
    return ob


def tube(self, pts, r, mat, closed=False):
    P = np.array([tuple(p) for p in pts], float)
    rs = np.ones(len(P))*r if np.isscalar(r) else np.array(r, float)
    me = bpy.data.meshes.new("tube")
    q = np.r_[P-rs[:, None], P+rs[:, None]]
    me.from_pydata(q.tolist(), [], [(0, 1, 2)] if len(q) > 2 else [])
    return note(self._link(me, mat), kind="tube", P=P, r=rs, closed=closed, mat=mat)


def ball(self, x, y, z, r, mat, rot=(0, 0, 0)):
    ob = _ball(self, x, y, z, r, mat, rot)
    return note(ob, kind="ball", mat=mat)


def puff(self, g, mat, height=1.0):
    g = self._xf(g)
    d = .3*height
    ob = bpy.data.objects.new("puff", prism(g, d))
    ob.location = (0, 0, self.depth)
    self.col.objects.link(ob)
    self.solids.append([ob, g, None])
    return note(ob, kind="slab", g=g, depth=d, mat=mat)


def flat(self, g, color):
    if self.solids:
        ob = self.solids[-1][0]
        NOTES.setdefault(ob.name, {}).setdefault("marks", []).append((self._xf(g), color))


def line(self, pts, color, w=.05, taper=0.0):
    from emojikit.shapes import stroke
    self.flat(stroke(pts, w, taper), color)


def folded(m, w, h, mat="paper"):
    """The envelope: a sheet with its folds."""
    from emojikit.shapes import poly, rbox, stroke
    ob = m.slab(rbox(-w/2, -h/2, w/2, h/2, .06), .1, mat)
    a, b = w/2-.05, h/2-.05
    top, low = -.13*h, -.02*h
    flap = stroke([(-a, b), (-w*.07, top), (w*.07, top), (a, b)], .06)
    m.print(ob, [(stroke([(-a, -b), (-w*.13, low)], .06), "#8C9BC8"), (stroke([(a, -b), (w*.13, low)], .06), "#8C9BC8"), (flap, "#8C9BC8")])
    return ob


def drive(c, y=0.0, mat="steel", slot=False):
    """The disk drive from the front."""
    from emojikit.shapes import ell, rbox, stroke, union
    m = Gear(c, 0, y, 0, (0, 0, 0), .96)
    ob = m.slab(rbox(-.92, -.36, .92, .36, .12), .3, mat)
    m.print(ob, [(rbox(-.7, .02, .7, .13, .04), "#484C66"), (rbox(.42, -.2, .7, -.09, .04), "#3F7BDC")] if slot else
            [(union(*[stroke([(-.62+i*.2, -.14), (-.62+i*.2, .14)], .08) for i in range(4)]), "#484C66"), (ell(.62, 0, .1), "#3DA35D")])
    return m


def tray(c, y=-.3):
    """The tray from the front, open at the top."""
    from emojikit.shapes import poly
    m = Gear(c, 0, y+.04, 0, (0, 0, 0), .95)
    m.slab(poly((-.78, .42), (.78, .42), (.92, -.02), (.92, -.5), (-.92, -.5), (-.92, -.02), r=.05), .1, "paper", z=-.3)
    m.slab(poly((-.92, .02), (-.42, .02), (-.3, -.2), (.3, -.2), (.42, .02), (.92, .02), (.92, -.56), (-.92, -.56), r=.05), .1, "#6F8FD6", z=.52)
    return m


def sheet(m, w, h, marks=(), x=0, y=0, z=0, curl=None, mat="white", bend=.0, thick=.02, amount=.42, rot=(0, 0, 0), r=.1):
    """Paper with a corner folded over."""
    from emojikit.shapes import rbox
    g, fold = rbox(-w/2, -h/2, w/2, h/2, .05), None
    if curl in ("tr", "tl", "br", "bl"):
        k = amount*min(w, h)*.62
        sx, sy = 1 if "r" in curl else -1, 1 if "t" in curl else -1
        a, b, c = (sx*(w/2-k), sy*h/2), (sx*w/2, sy*(h/2-k)), (sx*(w/2-k), sy*(h/2-k))
        g = g.difference(Polygon([a, b, (sx*w, sy*h/2), (sx*w, sy*h), (sx*(w/2-k), sy*h)]))
        fold = Polygon([a, b, c]).buffer(-.02).buffer(.02)
    ob = m.slab(g, max(thick, .02), mat, loc=(x, y, z), rot=rot)
    m.print(ob, [(q, k) for q, k in marks if isinstance(k, str)] + ([(fold, "#9DB0E0")] if fold is not None else []))
    return ob


_ball = Model.ball
_nothing = lambda self, *a, **k: None


class Recording:
    """While active, parts leave notes instead of meshes."""
    swaps = [(Model, "slab", slab), (Model, "print", print_), (Model, "tube", tube), (Model, "ball", ball), (Gear, "pillow", pillow),
             (Canvas, "puff", puff), (Canvas, "flat", flat), (Canvas, "line", line), (Canvas, "fade", _nothing), (Canvas, "glint", _nothing), (Canvas, "rim", _nothing), (Canvas, "soft", _nothing)]

    def __enter__(self):
        self.old = [(c, n, c.__dict__[n]) for c, n, _ in self.swaps]
        for c, n, f in self.swaps:
            setattr(c, n, f)
        self.names = []
        for f in (folded, sheet, drive, tray):                               # functions that many modules have imported
            for mod in list(sys.modules.values()):
                if getattr(mod, "__name__", "").split(".")[0] in ("emojikit", "emoji", "icons", "sf") and callable(old := mod.__dict__.get(f.__name__)) \
                        and getattr(old, "__module__", "") in ("emojikit.props", "emojikit.gear", "icons.kit", "emoji.office"):
                    self.names.append((mod, f.__name__, old)); setattr(mod, f.__name__, f)

    def __exit__(self, *_):
        for mod, n, f in self.names:
            setattr(mod, n, f)
        for c, n, f in self.old:
            setattr(c, n, f)


def clear():
    NOTES.clear(); ORDER.clear()
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    for pool in (bpy.data.meshes, bpy.data.curves, bpy.data.collections, bpy.data.images):
        for d in list(pool):
            pool.remove(d)


def straighten():
    """Look at every group from the front: drop its tilt and turn, keep a roll that is meant."""
    for ob in bpy.data.objects:
        if ob.type != "EMPTY":
            continue
        e = ob.rotation_euler
        M = ob.rotation_quaternion.to_matrix() if ob.rotation_mode == "QUATERNION" else e.to_matrix()
        n = M @ Vector((0, 0, 1))
        if n.z > math.cos(math.radians(TURN)):
            x = M @ Vector((1, 0, 0))
            roll = math.atan2(x.y, x.x)
            if ob.rotation_mode in ("ZYX", "YXZ"):
                roll = e.z                                                          # as it was asked for
            if ob.rotation_mode in ("QUATERNION", "AXIS_ANGLE"):
                ob.rotation_mode = "ZYX"
            ob.rotation_euler = Euler((0, 0, roll if abs(math.degrees(roll)) > 7 else 0), ob.rotation_mode)
    bpy.context.view_layer.update()


def on_picture(M, g, z=0.0):
    """Outline at height z of a part, as seen."""
    return affinity.affine_transform(g, [M[0][0], M[0][1], M[1][0], M[1][1], M[0][2]*z+M[0][3], M[1][2]*z+M[1][3]])


def shade(h, side):
    """Top faces lighter, faces to the right darker."""
    if not side:
        return h
    to, k = ("FFFFFF", .3) if side == 1 else ("20264A", .16)
    return "#" + "".join(f"{round(int(h[i:i+2], 16)*(1-k)+int(to[i-1:i+1], 16)*k):02X}" for i in (1, 3, 5))


def silhouette(M, ob, turned=False):
    """Of a mesh, by colour: [(material index, area, highest z)]."""
    me = ob.data
    n = len(me.vertices)
    v = np.empty(n*3, np.float32); me.vertices.foreach_get("co", v)
    A = np.array(M)
    v = v.reshape(-1, 3)@A[:3, :3].T + A[:3, 3]
    low = v[:, 2].min()                                     # in bands of height, so that what lies in a hollow is seen
    step = max(.05, np.ptp(v[:, 2])/6)
    out = {}
    for p in me.polygons:
        q = v[list(p.vertices)]
        nz = np.cross(q[1]-q[0], q[2]-q[0])[2] if len(q) == 3 else sum(a[0]*b[1]-a[1]*b[0] for a, b in zip(q, np.roll(q, -1, 0)))
        if nz > 1e-9:
            side = 0
            if turned:                                      # the faces of a box seen from a corner
                a = np.cross(q[1]-q[0], q[2]-q[0]); a /= max(np.linalg.norm(a), 1e-9)
                side = 1 if a[1] > .55 else 2 if a[0] > .45 else 3 if a[0] < -.45 else 0
            out.setdefault((p.material_index, int((q[:, 2].mean()-low)/step), side), []).append((Polygon(q[:, :2]), q[:, 2].max()))
    return [(i, side, clean(unary_union([g if g.is_valid else g.buffer(0) for g, _ in gs]).buffer(.002).buffer(-.002)), max(z for _, z in gs)) for (i, _, side), gs in out.items()]


def layers():
    out = []
    for i, ob in enumerate(o for o in bpy.data.objects if o.type == "MESH"):
        if ob.hide_render:
            continue
        M, rec = ob.matrix_world, NOTES.get(ob.name, {})
        kind = rec.get("kind", "mesh")
        i = ORDER.index(ob.name) if ob.name in ORDER else len(ORDER)+i
        facing = (M.to_3x3() @ Vector((0, 0, 1))).normalized().z
        body = None
        if kind == "slab":
            d = rec["depth"]/2
            if facing > .999:
                body = on_picture(M, rec["g"])
            else:
                g = rec["g"]
                a, b = on_picture(M, g, d), on_picture(M, g, -d)
                walls = []
                for p in getattr(g, "geoms", [g]):
                    for ring in (p.exterior, *p.interiors):
                        A, B = np.array(on_picture(M, LineString(ring.coords), d).coords), np.array(on_picture(M, LineString(ring.coords), -d).coords)
                        walls += [MultiPoint([A[k], A[k+1], B[k], B[k+1]]).convex_hull for k in range(len(A)-1)]
                body = unary_union([clean(a), clean(b), *[w for w in walls if w.area > 1e-9]])
                kind = "mesh" if facing < .8 else kind
            top = max((M @ Vector(q)).z for q in ob.bound_box)
            out.append((top, i, Layer(clean(body), color(rec["mat"]), kind)))
            face = d
        elif kind == "tube":
            P = np.array([tuple(M @ Vector(p)) for p in rec["P"]])
            k = M.median_scale
            r = rec["r"]*k
            if rec["closed"]:
                P, r = np.r_[P, P[:1]], np.r_[r, r[:1]]
            if np.ptp(r) < 1e-6:
                body = LineString(P[:, :2]).buffer(r[0], 24) if len(P) > 1 and np.ptp(P[:, :2], 0).max() > 1e-6 else Point(P[0, :2]).buffer(r[0], 24)
            else:
                body = unary_union([unary_union([Point(P[j, :2]).buffer(max(r[j], 1e-4), 24), Point(P[j+1, :2]).buffer(max(r[j+1], 1e-4), 24)]).convex_hull for j in range(len(P)-1)])
            out.append(((P[:, 2]+r).max(), i, Layer(clean(body), color(rec["mat"]), "tube")))
        elif kind == "ball":
            E = np.array(M.to_3x3())[:2]
            w, u = np.linalg.eigh(E@E.T)
            g = affinity.scale(Point(0, 0).buffer(1, 32), math.sqrt(w[1]), math.sqrt(max(w[0], 0)), origin=(0, 0))
            g = affinity.rotate(g, math.degrees(math.atan2(u[1, 1], u[0, 1])), origin=(0, 0))
            body = affinity.translate(g, M[0][3], M[1][3])
            m = rec["mat"] if isinstance(rec["mat"], str) else rec["mat"][0]
            big = math.sqrt(sum(M[2][j]**2 for j in range(3)))
            out.append((M[2][3]+(big if big < .3 else 0), i, Layer(body, color(m), "tube")))      # a big one at the height of its middle: what lies on it is in front
        else:
            for mi, side, g, z in silhouette(M, ob, facing < .72 and len(ob.data.polygons) <= 80):
                m = ob.data.materials[mi].name if mi < len(ob.data.materials) else "#888888"
                if ob.name.split(".")[0] == "skin":                                 # clothes fit so closely that the bands of both overlap
                    z -= max(.05, ob.dimensions.z/6)
                out.append((z, i, Layer(g, shade(color(m), side), "box" if len(ob.data.polygons) <= 80 else "mesh")))
                body = g if body is None else body.union(g)
            face = max((q[2] for q in ob.bound_box), default=0)
        if body is not None and rec.get("marks") and facing > .3:
            for j, (g, k) in enumerate(rec["marks"]):
                if not g.is_empty:
                    out.append((out[-1][0] if j else max(o[0] for o in out if o[1] == i), i+(j+1)*1e-3, Layer(clean(on_picture(M, clean(g), face).intersection(body)), k.upper(), "print")))
    out.sort(key=lambda t: (round(t[0], 3), t[1]))
    return [q for *_, q in out if not q.shape.is_empty and q.shape.area > 1e-5]


def record(fn):
    from . import own                                       # noqa: F401  (replaces a few drawings)
    clear()
    with Recording():
        fn(Canvas("flat"))
    straighten()
    return layers()
