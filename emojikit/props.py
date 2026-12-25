"""Modelled props. Each is built from solid primitives inside a posed group:

    with a Canvas c:  party_hat(c, x, y, z, rot=(tilt, turn, roll), s=scale)
"""
import math

import bpy
import numpy as np
from mathutils import Euler, Vector

from . import sculpt
from .palette import GLASSES, LINES, glass, tint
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
    m = Model(c, -.04, -.1, 0, (24, -14, 0), .98)
    m.lathe([(.36, -.62), (.8, -.55), (.86, -.5), (.84, -.48), (.4, -.56)], "steel")
    m.lathe([(.3, -.58), (.34, -.52), (.5, -.36), (.62, -.08), (.66, .22), (.62, .23), (.58, -.02), (.4, -.3)], "steel")
    m.lathe([(.605, .1), (.605, .125)], "coffee", bevel=.004)
    m.tube([(x, y, 0) for x, y in spline([(.6, .1), (.82, .13), (.92, -.04), (.8, -.24), (.52, -.32)])], .06, "steel")
    for x, k in ((-.16, 1), (.14, .85)):
        p = spline([(x, .3), (x-.1, .5*k), (x+.09, .74*k), (x-.03, .98*k)])
        r = .05*np.sin(np.linspace(.12, math.pi-.1, len(p)))+.004
        m.tube([(a, b+.06, 0) for a, b in p], list(r), "white")


def bulb(c):
    m = Model(c, 0, 0, 0, (6, 0, -10))
    g = spline([(.19, -.42), (.24, -.3), (.42, .04), (.56, .36), (.42, .74), (.2, .87), (.01, .9)])
    m.lathe(np.maximum(g, [.004, -9]), "bulb", smooth=180, bevel=0)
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


def envelope(c):
    m = Model(c, 0, 0, 0, (-6, -16, -5), .94)
    m.box(0, 0, 0, 1.84, 1.24, .1, "paper", .03)
    for k in (-1, 1):
        m.tube([(k*.88, -.57, .052), (k*.2, .0, .052)], .014, "steel")
    m.slab(poly((-.89, .6), (.89, .6), (.1, -.12), (-.1, -.12), r=.05), .05, "paper", z=.075, bevel=.02)
    m.slab(heart(0, -.06, .19), .1, "red", z=.12, bevel=.045)


def rose(c):
    m = Model(c, 0, .02, 0, (10, 0, 6), .98)
    p = spline([(.0, .1), (.03, -.4), (-.05, -.96)])
    m.tube([(a, b, 0) for a, b in p], .045, "green")
    for k, y in ((1, -.62), (-1, -.4)):
        leaf = blob((0, 0), (.2, .17), (.56, .24), (.4, -.02), (.18, -.08))
        m.slab(affinity.scale(leaf, k, 1, origin=(0, 0)), .07, "green", loc=(0, y, .04), rot=(-25, k*12, 0), bevel=.034)
    m.ball(0, .4, 0, (.26, .42, .26), "red")
    for i in range(5):                          # overlapping petals around the bud
        t = math.radians(90 + 72*i)
        m.ball(.17*math.cos(t), .4, .17*math.sin(t), (.27, .42, .1), "red", (-12, 90-math.degrees(t), 0))
    for i in range(5):
        t = math.radians(54 + 72*i)
        m.ball(.24*math.cos(t), .3, .24*math.sin(t), (.3, .34, .08), "red", (-20, 90-math.degrees(t), 0))
    m.ball(0, .02, 0, (.22, .09, .22), "green")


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
