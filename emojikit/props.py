"""Modelled props. Each is built from solid primitives inside a posed group:

    with a Canvas c:  party_hat(c, x, y, z, rot=(tilt, turn, roll), s=scale)
"""
import math

import bpy
import numpy as np
from mathutils import Euler, Vector

from . import sculpt
from .palette import GLASSES, LINES, glass, shiny, tint
from .shapes import *

R = math.radians


class Model:
    """A posed group of solids. Local axes: x right, y up, z towards the camera."""

    def __init__(self, c, x=0, y=0, z=0, rot=(0, 0, 0), s=1.0):
        a, b, d, e, f, g = c.m
        k = c._scale
        self.c = c
        self.root = bpy.data.objects.new("group", None)
        self.root.location = (a*x+b*y+f, d*x+e*y+g, z*k + c.depth)
        self.root.rotation_euler = Euler([R(v) for v in rot], "ZYX")
        self.root.scale = (s*k,)*3
        c.col.objects.link(self.root)

    def _link(self, data, mats, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1), bevel=0):
        from .canvas import material
        for m in [mats] if isinstance(mats, str) else mats:
            data.materials.append(material(m))
        ob = bpy.data.objects.new("part", data)
        ob.parent, ob.location, ob.scale = self.root, loc, scale
        ob.rotation_euler = Euler([R(v) for v in rot], "ZYX")
        if bevel:
            b = ob.modifiers.new("bevel", "BEVEL")
            b.width, b.segments, b.limit_method, b.angle_limit = bevel, 3, "ANGLE", R(35)
        ob.visible_shadow = not (isinstance(mats, str) and mats in GLASSES)      # glass lets the light in
        self.c.col.objects.link(ob)
        return ob

    def print(self, ob, marks, bounds=None):
        """Print onto a part's front, in the part's own coordinates (they move and tilt with it).

        marks: list of (shapely geometry, "#RRGGBB") or (RGBA array, (x0, y0, x1, y1)), bottom first.
        """
        from .canvas import Texture
        boxes = [g.bounds if isinstance(c, str) else c for g, c in marks]
        t = Texture(bounds or (min(b[0] for b in boxes)-.02, min(b[1] for b in boxes)-.02,
                               max(b[2] for b in boxes)+.02, max(b[3] for b in boxes)+.02))
        for g, c in marks:
            t.fill(g, c) if isinstance(c, str) else t.picture(g, *c)
        t.apply(ob, local=True)
        return ob

    def lathe(self, profile, mats, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1), bevel=.012, band=None, n=72, smooth=35):
        """Revolve (radius, y) points about y. band(angle 0-1, y) picks a material index."""
        p = np.array(profile, float)
        a = np.linspace(0, 2*math.pi, n, endpoint=False)
        v = np.array([(r*math.sin(t), y, r*math.cos(t)) for r, y in p for t in a])
        f = [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(len(p)-1) for j in range(n)]
        f += [tuple(range(n))[::-1], tuple(range((len(p)-1)*n, len(p)*n))]
        me = bpy.data.meshes.new("lathe")
        me.from_pydata(v.tolist(), [], f)
        me.validate()
        me.shade_smooth()
        me.set_sharp_from_angle(angle=R(smooth))
        ob = self._link(me, mats, loc, rot, scale, bevel)
        if band:
            for q in me.polygons:
                x, y, z = q.center
                q.material_index = band((math.atan2(x, z)/(2*math.pi)) % 1, y)
        return ob

    def box(self, x, y, z, w, h, d, mat, bevel=.03, rot=(0, 0, 0)):
        v = [(sx*w/2, sy*h/2, sz*d/2) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
        f = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
        me = bpy.data.meshes.new("box")
        me.from_pydata(v, [], f)
        return self._link(me, mat, (x, y, z), rot, bevel=bevel)

    def ball(self, x, y, z, r, mat, rot=(0, 0, 0)):
        rx, ry, rz = r if isinstance(r, tuple) else (r,)*3
        t = np.linspace(-math.pi/2, math.pi/2, 32)
        return self.lathe(np.c_[np.cos(t)+1e-4, np.sin(t)], mat, (x, y, z), rot, (rx, ry, rz), 0, smooth=180)

    def tube(self, pts, r, mat, closed=False):
        """Round tube; r may be one radius or one per point."""
        cu = bpy.data.curves.new("tube", "CURVE")
        cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.use_fill_caps = "3D", 1, 8, True
        sp = cu.splines.new("POLY")
        sp.points.add(len(pts)-1)
        rs = [r]*len(pts) if np.isscalar(r) else r
        for q, p, w in zip(sp.points, pts, rs):
            q.co, q.radius = (*p, 1), w
        sp.use_cyclic_u, sp.use_smooth = closed, True
        ob = self._link(cu, mat)
        if not closed:
            for p, w in ((pts[0], rs[0]), (pts[-1], rs[-1])):
                self.ball(*p, w, mat)
        return ob

    def ring(self, x, y, z, R_, r, mat, rot=(0, 0, 0)):
        e = Euler([R(v) for v in rot], "ZYX")
        pts = [Vector((x, y, z)) + e.to_matrix()@Vector((R_*math.cos(t), 0, R_*math.sin(t)))
               for t in np.linspace(0, 2*math.pi, 64, endpoint=False)]
        return self.tube(pts, r, mat, True)

    def slab(self, g, depth, mat, z=0, bevel=.025, loc=(0, 0, 0), rot=(0, 0, 0)):
        """Extruded 2D outline with rounded edges. Returns the (last) object."""
        for p in getattr(g, "geoms", [g]):
            x0, y0, x1, y1 = p.bounds
            step = min(.016, max(x1-x0, y1-y0)/40)
            e, bevel = 2*step, min(bevel, depth*.48)
            v, f, n = sculpt.mesh(sculpt.slab(p, depth, bevel), (x0-e, y0-e, -depth/2-e), (x1+e, y1+e, depth/2+e),
                                  (step, step, min(step, depth/7)))
            me = bpy.data.meshes.new("slab")
            me.from_pydata(v.tolist(), [], f.tolist())
            me.shade_smooth()
            me.normals_split_custom_set_from_vertices(n)
            ob = self._link(me, mat, (loc[0], loc[1], loc[2]+z), rot)
        return ob


# ---------------------------------------------------------------- worn on heads

def party_hat(c, x, y, z, rot=(0, 0, 0), s=1.0):
    m = Model(c, x, y, z, rot, s)
    ys = np.linspace(-.5, .55, 90)
    m.lathe([(.42*(.57-t)/1.07+.012, t) for t in ys], ["purple", "sun"], n=120, bevel=0,
            band=lambda a, t: int((t*3.1 + a) % 1 < .32))
    for i in range(16):
        t = i*math.pi/8
        m.ball(.42*math.cos(t), -.5, .42*math.sin(t), .075, "sun")
    golden = math.pi*(3-5**.5)
    for i in range(46):                        # pompom
        k = 1-2*(i+.5)/46
        q = math.sqrt(1-k*k)
        m.ball(.11*q*math.cos(i*golden), .6+.11*k, .11*q*math.sin(i*golden), .055, "red")


def horn_blower(c, x, y, z, rot=(0, 0, 0), s=1.0):
    m = Model(c, x, y, z, rot, s)              # points along +y
    m.lathe([(.05, 0), (.065, .02), (.065, .14), (.05, .16)], "sun")
    m.lathe([(.055, .15), (.2, .8), (.18, .81), (.04, .3)], ["indigo", "lavender"], n=90, bevel=.006,
            band=lambda a, t: int((t*5) % 1 < .35))
    m.ring(0, .8, 0, .19, .025, "sun")


def halo(c, x=0, y=.77, z=0, s=1.0):
    Model(c, x, y, z, (17, 0, 0), s).ring(0, 0, 0, .52, .07, "blue")


def sunglasses(c, yaw=0):
    m = Model(c, rot=(0, yaw, 0))
    for k in (-1, 1):
        g = blob((-.25, .17), (0, .2), (.25, .16), (.25, -.03), (.12, -.2), (-.1, -.21), (-.23, -.06))
        g = affinity.scale(g, k, 1, origin=(0, 0))
        m.slab(g, .1, "dark", loc=(k*.33, .14, .83), rot=(-8, k*17, 0), bevel=.045)
        m.tube(
               [(k*.55, .27, .74), (k*.7, .28, .62), (k*.82, .28, .44), (k*.89, .27, .2), (k*.9, .25, 0)], .032, "dark")
    m.tube([(-.12, .24, .87), (0, .27, .89), (.12, .24, .87)], .036, "dark")


def horns(c, mat="devil"):
    m = Model(c)
    for k in (-1, 1):
        p = spline([(k*.44, .5), (k*.68, .66), (k*.8, .8), (k*.78, .94)], n=10)
        m.tube([(a, b, .15) for a, b in p], list(np.linspace(.2, .02, len(p))), mat)


def zzz(c):
    for x, y, z, s in ((.3, .4, .9, .2), (.52, .6, .8, .26), (.76, .78, .7, .32)):
        Z = stroke([(-.4, .45), (.4, .45), (-.4, -.45), (.4, -.45)], .28)
        Model(c, x, y, z, (0, -18, 8), s).slab(Z, .4, "indigo", bevel=.09)


def tear(c, x, y, z, s=.24, rot=0):
    p = [(math.sin(t)*math.sin(t/2)**1.6*.62+1e-3, math.cos(t)) for t in np.linspace(0.02, math.pi-.02, 40)]
    Model(c, x, y, z, (0, 0, rot), s).lathe(p, "water", bevel=0, smooth=180)


def spike(c, x, y, z, rot, s, mat):
    Model(c, x, y, z, rot, s).lathe([(.42, 0), (.3, .35), (.02, 1)], mat, bevel=.08)


# ---------------------------------------------------------------- objects

def cup(c):
    m, china = Model(c, -.04, -.1, 0, (24, -14, 0), .98), shiny("#D3DDF0")
    m.lathe([(.36, -.62), (.8, -.55), (.86, -.5), (.84, -.48), (.4, -.56)], china)
    m.lathe([(.3, -.58), (.34, -.52), (.5, -.36), (.62, -.08), (.66, .22), (.62, .23), (.58, -.02), (.4, -.3)], china)
    m.lathe([(.605, .1), (.605, .125)], "coffee", bevel=.004)
    m.tube([(x, y, 0) for x, y in spline([(.6, .1), (.82, .13), (.92, -.04), (.8, -.24), (.52, -.32)])], .06, china)
    for x, k in ((-.16, 1), (.14, .85)):
        p = spline([(x, .3), (x-.1, .5*k), (x+.09, .74*k), (x-.03, .98*k)])
        r = .05*np.sin(np.linspace(.12, math.pi-.1, len(p)))+.004
        m.tube([(a, b+.06, 0) for a, b in p], list(r), "white")


def bulb(c):
    m = Model(c, 0, 0, 0, (6, 0, -10))
    g = spline([(.19, -.42), (.24, -.3), (.42, .04), (.56, .36), (.42, .74), (.2, .87), (.01, .9)])
    m.lathe(np.maximum(g, [.004, -9]), shiny("bulb"), smooth=180, bevel=0)
    m.lathe([(.2, -.72), (.2, -.4)], "steel")
    for y in (-.46, -.55, -.64):
        m.ring(0, y, 0, .2, .035, "steel", (0, 0, 6))
    m.lathe([(.05, -.86), (.13, -.8), (.18, -.7)], "dark")


def gift(c):
    m = Model(c, 0, -.08, 0, (24, -32, 0), .86)
    m.box(0, -.32, 0, 1.12, .92, 1.12, "blue")
    m.box(0, .22, 0, 1.24, .24, 1.24, "blue")
    for w, d in ((.22, 1.14), (1.14, .22)):
        m.box(0, -.32, 0, w, .925, d, "red", .012)
    for w, d in ((.24, 1.27), (1.27, .24)):
        m.box(0, .22, 0, w, .27, d, "red", .012)
    loop = blob((.0, .02), (.2, .32), (.5, .38), (.54, .12), (.28, 0))
    for k in (-1, 1):
        g = affinity.scale(loop.difference(affinity.scale(loop, .62, .5)), k, 1, origin=(0, 0))
        m.slab(g, .26, "red", loc=(0, .36, 0), rot=(0, 30, 0), bevel=.03)
    m.ball(0, .42, 0, (.13, .12, .15), "red")


def cake(c):
    m = Model(c, 0, -.14, 0, (24, 0, 0), .98)
    m.lathe([(.4, -.6), (.88, -.56), (.9, -.52), (.4, -.54)], "steel")
    m.lathe([(.72, -.53), (.72, -.02)], ["cream", "red"], bevel=.03, band=lambda a, y: 0)
    m.ring(0, -.3, 0, .715, .035, "pink")
    m.lathe([(.75, -.1), (.77, 0), (.7, .08), (.01, .09)], "white", bevel=.03)
    for i in range(18):
        t, l = i*math.pi/9, (.1, .2, .13)[i % 3]
        x, z = .73*math.cos(t), .73*math.sin(t)
        m.tube([(x, -.03, z), (x, -.06-l, z)], .075, "white")
    for x, z in ((-.4, .1), (0, .2), (.4, .1)):
        m.lathe([(.058, .06), (.058, .5)], ["blue", "white"], (x, 0, z), n=48,
                band=None)
        m.tube([(x, .5, z), (x, .56, z)], .01, "dark")
        m.lathe(np.maximum(spline([(.004, 0), (.06, .06), (.075, .12), (.045, .22), (.004, .32)]), [.003, -9]), "orange", (x, .54, z), smooth=180, bevel=0)


def folded(m, w, h, mat="paper"):
    """A closed envelope of one piece of paper: the flaps begin flush at the edges they are folded over, and rise towards their tips."""
    d, lift = .1, .055
    body = sculpt.slab(rbox(-w/2, -h/2, w/2, h/2, .035), d, .03)

    def flap(y0, tip, rise, base):
        """From the edge at y0 to the tip; base: how far it lies above the body at the edge."""
        k = np.sign(tip-y0)
        g = poly((-w/2, y0), (w/2, y0), (w*.07, tip), (-w*.07, tip), r=.035)
        f, thick = sculpt.slab(g, .07, .02), .07

        def at(P):
            Q = P.copy()
            Q[..., 2] = P[..., 2] - (d/2-thick/2+base) - rise*(P[..., 1]-y0)*k/abs(tip-y0)
            return f(Q)
        return at
    low, top = flap(-h/2, .06*h, .032, 0), flap(h/2, -.13*h, lift, 0)
    solid = lambda P: np.minimum(np.minimum(body(P), low(P)), top(P))
    v, f, n = sculpt.mesh(solid, (-w/2-.03, -h/2-.03, -d/2-.03), (w/2+.03, h/2+.03, d/2+lift+.04), (.012, .012, .008))
    me = bpy.data.meshes.new("envelope")
    me.from_pydata(v.tolist(), [], f.tolist())
    me.shade_smooth()
    me.normals_split_custom_set_from_vertices(n)
    return m._link(me, mat)


def folded_envelope(c):
    m = Model(c, 0, 0, 0, (-6, -16, -5), .94)
    folded(m, 1.84, 1.24)
    m.slab(heart(0, -.09, .19), .1, "red", z=.13, bevel=.045)


def envelope(c):
    m = Model(c, 0, 0, 0, (-6, -16, -5), .94)
    m.box(0, 0, 0, 1.84, 1.24, .1, "paper", .03)
    for k in (-1, 1):
        m.tube([(k*.88, -.57, .052), (k*.2, .0, .052)], .014, "steel")
    m.slab(poly((-.89, .6), (.89, .6), (.1, -.12), (-.1, -.12), r=.05), .05, "paper", z=.075, bevel=.02)
    m.slab(heart(0, -.06, .19), .1, "red", z=.12, bevel=.045)


def rose(c):
    from . import kitchen
    kitchen.rose(c)


def note(c):
    m = Model(c, 0, 0, 0, (0, -18, 0))
    m.ball(-.14, -.6, 0, (.38, .27, .2), "indigo", (0, 0, 18))
    m.tube([(.18, -.56, 0), (.18, .84, 0)], .065, "indigo")
    m.slab(blob((.14, .9), (.3, .66), (.66, .36), (.62, -.08), (.5, .2), (.14, .42)), .13, "indigo", bevel=.05)


def pizza(c):
    m = Model(c, .02, .02, 0, (-26, -14, 4), .98)
    g = poly((-.92, .3), (.6, .84), (.54, -.86), r=.05)
    m.slab(g, .14, "crust", z=-.08, bevel=.06)
    m.slab(g.buffer(-.045), .12, "cheese", z=.05, bevel=.03)
    for x, y in ((-.3, .32), (.24, .5), (.08, -.02), (.34, -.42), (.46, .1)):
        m.lathe([(.16, 0), (.165, .04), (.13, .055), (.01, .05)], "red", (x, y, .1), (90, 0, 0))
    for x, y, r in ((-.56, .3, 20), (.0, .3, 80), (.36, .26, 130), (.2, -.26, 40), (.45, -.66, 100), (.46, .66, 10)):
        m.ball(x, y, .1, (.06, .03, .025), "green", (0, 0, r))
    p = spline([(.62, .88), (.7, .3), (.68, -.3), (.55, -.9)])
    m.tube([(a, b, .02) for a, b in p], .13, "crust")


def sun(c):
    m = Model(c)
    m.ball(0, 0, 0, .54, "sun")
    for i in range(8):
        t = i*45
        m.lathe([(.12, .62), (.012, .94)], "red", rot=(0, 0, t), bevel=.02, smooth=60)


# ---------------------------------------------------------------- worn on a smiley (head radius .88)

def front(x, y, r=.88):
    """Depth of the head's surface at (x, y)."""
    return math.sqrt(max(r*r - x*x - y*y, 0))


def smoke(c, lumps, mat="white", k=.05, step=.02):
    """One billowing solid from soft balls [(x, y, z, radius), ...]: steam, breath, dust, clouds of any shape."""
    from .places import melt, solid
    b = np.array(lumps, float)

    def f(P):
        return melt([np.linalg.norm(P-p[:3], axis=-1) - p[3] for p in b], k)
    m = Model(c)
    solid(m, f, (b[:, :3]-b[:, 3:]).min(0)-.05, (b[:, :3]+b[:, 3:]).max(0)+.05, mat, step)
    return m


def wrapped(c, g, h, mat, yaw=0, pitch=0, r=.88):
    """A flat outline laid around the head like cloth, h thick."""
    from .places import cap
    m = Model(c, rot=(-pitch, yaw, 0))
    cap(m, g, r, h, mat)
    return m


def face_mask(c, mat="blue"):
    m = Model(c)
    for s in (-1, 1):                          # ear loops
        for a, b in (((.42, -.2), (.86, .05)), ((.42, -.56), (.74, -.42))):
            wrapped(c, stroke([(s*a[0], a[1]), (s*b[0], b[1])], .06), .03, "white")
    g = blob((-.5, -.13), (-.2, -.1), (0, -.06), (.2, -.1), (.5, -.13), (.53, -.4), (.42, -.66), (.2, -.74), (0, -.76), (-.2, -.74), (-.42, -.66), (-.53, -.4))
    wrapped(c, g, .09, mat)
    for y, w in ((-.3, .4), (-.44, .4), (-.58, .34)):
        p = [(x, y-.02*math.cos(x*3), front(x, y, .975)) for x in np.linspace(-w, w, 24)]
        m.tube(p, .013, mat)


def thermometer(c, x, y, z, rot=(0, 0, 0), s=1.0, level=.5):
    """Glass tube along +y with its bulb at the origin."""
    m = Model(c, x, y, z, rot, s)
    m.tube([(0, .1, 0), (0, 1.15, 0)], .115, "white")
    m.tube([(0, .1, .08), (0, .15+level, .08)], .055, "red")
    for i in range(5):
        m.tube([(.02, .42+i*.15, .112), (.075, .42+i*.15, .09)], .012, "steel")
    m.ball(0, 0, 0, .15, "red")


def zipper(c, w=.54, y=-.42, sag=.05, n=8, r=.9):
    """Closed zip along the mouth, with the pull hanging at the right."""
    at = lambda x: (x, y - sag*(1-(x/w)**2))
    m = Model(c)
    m.tube([(*at(x), front(*at(x), r)-.01) for x in np.linspace(-w, w, 30)], .03, "dark")
    for i, x in enumerate(np.linspace(-w, w-.08, n)):
        a, b = at(x)
        k = 1 if i % 2 else -1
        m.box(a, b+k*.05, front(a, b, r)+.01, .115, .18, .1, "steel", .025, (0, math.degrees(math.asin(a/r)), 0))
    a, b = at(w)
    z = front(a, b, r)+.04
    m.box(a, b, z, .2, .22, .16, "gold", .05, (0, 34, 0))
    p = Model(c, a+.02, b-.02, z+.1, (0, 24, 26), 1)
    p.slab(rbox(-.09, -.4, .09, .06, .07).difference(rbox(-.04, -.33, .04, -.17, .035)), .06, "gold", bevel=.02)


def spectacles(c, yaw=0, r=.27, mat="dark", x=.35, y=.14, w=.045, lens=None, squarish=False):
    """Round (or squarish) glasses, open unless given a lens colour. Returns the posed Model."""
    m = Model(c, rot=(0, yaw, 0))
    for k in (-1, 1):
        g = rbox(-r*1.08, -r*.86, r*1.08, r*.86, r*.42) if squarish else ell(0, 0, r)
        f = g.buffer(w*.5).difference(g.buffer(-w*1.1))
        m.slab(f, .085, mat, loc=(k*x, y, .86), rot=(0, k*14, 0), bevel=.035)
        if lens:
            m.slab(g, .02, glass(lens, .1), loc=(k*x, y, .85), rot=(0, k*14, 0), bevel=.008)
        e = x + r*(1.04 if squarish else .98)
        m.tube([(k*e, y+.06, .8), (k*(e+.14), y+.08, .6), (k*.86, y+.08, .3), (k*.89, y+.06, 0)], w*.62, mat)
    b = x - r*(1.06 if squarish else .98)
    m.tube([(-b, y+.05, .92), (0, y+.09, .95), (b, y+.05, .92)], w*.75, mat)
    return m


def monocle(c, x=.36, y=.14, r=.29):
    m = Model(c)
    m.slab(ell(0, 0, r+.035).difference(ell(0, 0, r-.035)), .1, "gold", loc=(x, y, .86), rot=(0, 16, 0), bevel=.04)
    p = spline([(x+r, y-.03), (.8, -.2), (.84, -.5), (.7, -.84)], n=10)
    for i, (a, b) in enumerate(p[::2]):
        m.ball(a, b, .7-.5*i/len(p), .036, "gold")


def cowboy_hat(c, x=0, y=.6, z=0, s=1.0, mat="hair", rot=(8, 0, 0)):
    from .places import melt, solid
    from .sculpt import capsule3, ellipsoid, smax, smin
    m = Model(c, x, y, z, rot, s)

    def brim(P):
        lift = .34*np.clip(np.abs(P[..., 0])/.95, 0, 1.2)**2.6
        Q = P - np.stack([0*lift, lift, 0*lift], -1)
        d = np.sqrt((Q[..., 0]/.96)**2 + (Q[..., 2]/.9)**2)
        return smax((d-1)*.9, np.abs(Q[..., 1])-.035, .04)*.8

    def crown(P):
        t = np.clip((P[..., 1])/.5, 0, 1)
        d = np.sqrt((P[..., 0]/(.54-.13*t))**2 + (P[..., 2]/(.52-.12*t))**2)*.45 - .45
        d = smax(d, P[..., 1]-.5, .12)
        d = smax(d, -.04-P[..., 1], .02)
        dent = ellipsoid(P, (0, .62, .06), (.15, .2, .5))
        pinch = np.minimum(ellipsoid(P, (-.36, .52, .36), (.14, .24, .16)), ellipsoid(P, (.36, .52, .36), (.14, .24, .16)))
        return smax(smax(d, -dent, .08), -pinch, .08)
    solid(m, brim, (-1.02, -.1, -.95), (1.02, .5, .95), mat)
    solid(m, crown, (-.6, -.1, -.6), (.6, .56, .6), mat)
    m.lathe([(.53, .0), (.52, .11)], "coffee", scale=(1.03, 1, 1.0))
    return m


def moustache(c, x=0, y=-.3, z=.9, s=1.0, mat="hairdark", curl=.0, yaw=0):
    """Two thick tapering tufts. curl lifts the tips."""
    m = Model(c, x, y, z, (0, yaw, 0), s)
    for k in (-1, 1):
        g = blob((0, .07), (k*.16, .1), (k*.34, .0), (k*.5, -.04+curl), (k*.42, -.17+curl*.5), (k*.2, -.17), (0, -.08))
        m.slab(g, .16, mat, rot=(0, k*20, 0), bevel=.075, loc=(0, 0, -.04))
