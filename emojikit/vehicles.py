"""Wheels, car, van, bus and train bodies, hulls and aircraft. Side views face left (-x), front views face +z."""
import math

import bpy
import numpy as np
import shapely

from .palette import tint
from .places import (CHARCOAL, GREY, PANE, ROOT, SLATE, STONE, WOOD, ellipsoid, melt, pose, roundbox, smax, smin, solid, surface, view)
from .props import Model
from .shapes import *

LAMP = "bulb"
TAIL = "red"
SIDE = view(9, 26)            # usual pose of a side view: a little of the front and the roof shows
FRONT = (9, 0, 0)


def shell(m, g, w, mat, taper=None, bevel=.06, step=.02, loc=(0, 0, 0), rot=(0, 0, 0)):
    """Outline g extruded to width w along z; taper(x, y) scales the width locally (tumblehome, bows, noses)."""
    shapely.prepare(g)
    edge = g.boundary
    bevel = min(bevel, w*.45)

    def plan(X, Y):
        p = shapely.points(X, Y)
        return shapely.distance(edge, p)*np.where(shapely.contains(g, p), -1, 1) + bevel, (taper(X, Y) if taper else np.ones_like(X))

    def f(P):
        if P.ndim == 4:                       # sampling grid: the outline is the same in every layer
            d, k = (a[..., None] for a in plan(P[:, :, 0, 0], P[:, :, 0, 1]))
        else:
            d, k = plan(P[..., 0], P[..., 1])
        k = np.maximum(k, .03)
        z = np.abs(P[..., 2]) - k*w/2 + bevel
        return np.hypot(np.maximum(d, 0), np.maximum(z, 0)) + np.minimum(np.maximum(d, z), 0) - bevel
    x0, y0, x1, y1 = g.bounds
    e = 2*step
    return solid(m, f, (x0-e, y0-e, -w/2-e), (x1+e, y1+e, w/2+e), mat, (step, step, min(step*1.3, w/6)), loc, rot)


def ramp(v, a, b):
    """0 below a, 1 above b, smooth between."""
    t = np.clip((v-a)/(b-a), 0, 1)
    return t*t*(3-2*t)


# ---------------------------------------------------------------- wheels

def wheel(m, x, y, z, r, w=.2, hub="steel", tire=CHARCOAL, rot=(90, 0, 0), rim=.62):
    """Fat tyre with a dished hub, axle along z unless rot says otherwise."""
    q = r*rim
    m.lathe([(q, -w/2), (r*.93, -w/2), (r, -w*.28), (r, w*.28), (r*.93, w/2), (q, w/2), (q*.96, w*.2), (.01, w*.2)][:], tire, (x, y, z), rot, bevel=.015, smooth=50)
    m.lathe([(.01, w*.1), (q*.99, w*.1), (q*.97, w*.44), (q*.78, w*.36), (q*.5, w*.3), (q*.36, w*.5), (.01, w*.52)], hub, (x, y, z), rot, bevel=.008, smooth=50)


def spoked(m, x, y, z, r, w=.045, tire=CHARCOAL, hub="steel", spokes=8, spoke=None):
    """Thin wheel in the picture plane."""
    m.ring(x, y, z, r-w, w, tire, (90, 0, 0))
    for i in range(spokes):
        a = i*2*math.pi/spokes + .2
        m.tube([(x, y, z), (x+(r-w)*math.cos(a), y+(r-w)*math.sin(a), z)], .014, spoke or hub)
    m.lathe([(.01, -.05), (r*.16, -.05), (r*.16, .05), (.01, .05)], hub, (x, y, z), (90, 0, 0))


def lamp(m, x, y, z, r=.08, mat=LAMP, depth=.5):
    m.ball(x, y, z, (r, r, r*depth), mat)


# ---------------------------------------------------------------- road vehicles, side view

def tumble(x, y, w0=.12, amount=.2, nose=.14, tail=.08, L=.94, top=.6):
    """Narrower towards the roof, rounded in plan at both ends."""
    k = 1 - amount*ramp(y, w0, w0+top)
    k = k*(1 - nose*np.clip((-x-(L-.4))/.4, 0, 1)**2)*(1 - tail*np.clip((x-(L-.4))/.4, 0, 1)**2)
    return k


CARS = {
    "hatch": dict(low=[(-.94, -.44), (-.96, -.14), (-.86, .05), (-.5, .17), (.8, .22), (.93, .1), (.95, -.44)],
                  top=[(-.58, .1), (-.24, .62), (.02, .7), (.46, .68), (.68, .56), (.9, .1)], split=.24),
    "suv": dict(low=[(-.94, -.4), (-.96, -.05), (-.88, .16), (-.5, .24), (.9, .26), (.95, .1), (.95, -.4)],
                top=[(-.58, .18), (-.36, .68), (-.2, .76), (.72, .76), (.84, .68), (.92, .18)], split=.18),
    "pickup": dict(low=[(-.94, -.4), (-.96, -.05), (-.88, .13), (-.52, .22), (.92, .24), (.95, .14), (.95, -.4)],
                   top=[(-.6, .14), (-.32, .68), (-.16, .75), (.14, .75), (.22, .68), (.26, .14)], split=None),
}


def car_side(c, color, kind="hatch", roof=None, lower=None, marks=(), hub="steel", W=.94, s=.86, y=.0):
    """A chubby car facing left. marks are printed on its flanks. Returns (model, half width)."""
    m = Model(c, .0, y, 0, SIDE, s)
    k = CARS[kind]
    xs, r, wy = (-.54, .56), .27, -.46
    low, top = poly(*k["low"], r=.1), poly(*k["top"], r=.08)
    arches = union(*[ell(x, wy, r+.055) for x in xs])
    if roof is None and kind != "pickup":
        ob = shell(m, union(low, top).buffer(.05).buffer(-.05).difference(arches), W, color, tumble, .09)
    else:
        ob = shell(m, low.difference(arches), W, color, tumble, .09)
        shell(m, top, W-.03, roof or color, tumble, .07)
    if marks:
        m.print(ob, list(marks))
    if lower:
        shell(m, rbox(-.98, -.46, .98, -.26, .05).difference(arches), W+.03, lower, tumble, .05)
    shell(m, rbox(-.7, -.42, .72, -.2, .02), W-.2, CHARCOAL, None, .03, .03)
    glass = top.buffer(-.095).intersection(rbox(-2, .2 if kind == "hatch" else .28, 2, 2, .001)).buffer(-.02).buffer(.02)
    if k["split"] is not None:
        glass = glass.difference(rbox(k["split"]-.04, -1, k["split"]+.04, 1, .001))
        glass = glass.buffer(-.025).buffer(.025)
    for p in getattr(glass, "geoms", [glass]):
        shell(m, p, W+.012, PANE, tumble, .02)
    (ax, ay), (bx, by) = k["top"][0], k["top"][1]                       # windscreen, laid on the front slope
    at = lambda t: (ax+(bx-ax)*t, ay+(by-ay)*t)
    shell(m, stroke([at(.3), at(.86)], .07), W*.82, PANE, tumble, .03)
    for q in (-1, 1):
        lamp(m, -.9, .0, q*W*.33, .1, LAMP, .9)
        lamp(m, .93, .06, q*W*.4, .075, TAIL, .9)
    shell(m, rbox(-1.0, -.38, -.86, -.26, .05), W*.86, "steel", tumble, .05)
    shell(m, rbox(.86, -.38, 1.0, -.26, .05), W*.86, "steel", tumble, .05)
    m.ball(-.42, .24, W/2+.02, (.06, .055, .06), color)
    for x in xs:
        for q in (-1, 1):
            wheel(m, x, wy, q*(W/2-.1), r, .2, hub, rot=(90 if q > 0 else -90, 0, 0))
    return m, W/2


def beacon(m, x, y, z=0, mat="red", w=.2):
    m.lathe([(w*.62, 0), (w*.62, .05), (.01, .05)], "steel", (x, y, z), bevel=.01)
    m.lathe([(w*.5, .04), (w*.5, .1), (w*.36, .17), (.01, .2)], mat, (x, y, z), bevel=.01, smooth=60)


def box_vehicle(c, g, color, marks=(), wheels=(-.56, .56), r=.24, wy=-.56, W=.86, s=.88, y=0, taper=None, hub="steel", rot=SIDE, bevel=.09):
    """Bus, van or lorry from its side outline. Returns (model, body object, taper)."""
    m = Model(c, 0, y, 0, rot, s)
    tp = taper or (lambda X, Y: tumble(X, Y, .1, .06, .1, .05))
    arches = union(*[ell(x, wy, r+.05) for x in wheels])
    ob = shell(m, g.difference(arches), W, color, tp, bevel)
    if marks:
        m.print(ob, list(marks))
    x0, y0, x1, y1 = g.bounds
    shell(m, rbox(x0+.12, wy, x1-.12, wy+.3, .02), W-.2, CHARCOAL, None, .03, .03)
    for x in wheels:
        for q in (-1, 1):
            wheel(m, x, wy, q*(W/2-.09), r, .18, hub, rot=(90 if q > 0 else -90, 0, 0))
    return m, ob, tp


# ---------------------------------------------------------------- road vehicles, front view

def car_front(c, color, cabin=None, lower=None, grille=CHARCOAL, y=0, s=.95):
    m = Model(c, 0, y, 0, FRONT, s)
    for q in (-1, 1):
        wheel(m, q*.66, -.58, .3, .26, .3, rot=(90, 0, 0), hub=CHARCOAL)
        m.box(q*.66, -.6, .42, .3, .44, .3, CHARCOAL, .06)
    top = poly((-.52, .74), (.52, .74), (.76, .1), (-.76, .1), r=.14)
    m.slab(top, .8, cabin or color, z=-.3, bevel=.12)
    m.slab(top.buffer(-.1).intersection(rbox(-1, .22, 1, 1, .01)).buffer(-.05).buffer(.05), .1, PANE, z=.1, bevel=.03)
    low = poly((-.9, -.46), (-.94, -.05), (-.78, .16), (-.5, .24), (.5, .24), (.78, .16), (.94, -.05), (.9, -.46), r=.12)
    m.slab(low, .9, color, z=.1, bevel=.16)
    if lower:
        m.slab(rbox(-.94, -.5, .94, -.2, .1), .92, lower, z=.13, bevel=.1)
    m.slab(rbox(-.95, -.5, .95, -.33, .08), .2, "steel" if not lower else lower, z=.56, bevel=.07)
    if grille:
        m.slab(poly((-.32, .02), (.32, .02), (.26, -.18), (-.26, -.18), r=.05), .06, grille, z=.57, bevel=.02)
    for q in (-1, 1):
        m.ball(q*.62, -.0, .54, (.15, .15, .09), LAMP)
        m.ball(q*.95, .26, .0, (.11, .09, .08), color)
    return m


def bus_front(c, color, band, sign=None):
    m = Model(c, 0, .02, 0, FRONT, .95)
    for q in (-1, 1):
        m.box(q*.52, -.78, .3, .28, .36, .4, CHARCOAL, .06)
        m.box(q*.88, .32, .3, .14, .34, .1, CHARCOAL, .05)
        m.tube([(q*.7, .55, .2), (q*.88, .5, .3)], .025, CHARCOAL)
    m.slab(rbox(-.76, -.68, .76, .92, .16), .9, color, z=-.1, bevel=.12)
    m.slab(rbox(-.77, -.68, .77, -.2, .1), .92, band, z=-.08, bevel=.1)
    m.slab(rbox(-.8, -.76, .8, -.56, .07), .2, CHARCOAL, z=.36, bevel=.06)
    m.slab(rbox(-.64, -.12, .64, .58, .1), .08, PANE, z=.35, bevel=.03)
    m.slab(rbox(-.42, .66, .42, .84, .05), .06, CHARCOAL, z=.35, bevel=.02)
    if sign:
        m.slab(sign, .03, "sun", z=.385, bevel=.008)
    m.slab(rbox(-.28, -.48, .28, -.3, .04), .06, CHARCOAL, z=.39, bevel=.02)
    for q in (-1, 1):
        m.ball(q*.54, -.4, .39, (.13, .1, .06), LAMP)
    return m


# ---------------------------------------------------------------- rails

def track(m, y0=-.62, y1=-.98, n=3, w0=.34, w1=.8, z=.3):
    """Rails running towards the viewer, foreshortened."""
    for i in range(n):
        t = (i+.6)/n
        w = w0+(w1-w0)*t
        m.slab(rbox(-w*1.12, y0+(y1-y0)*t-.03, w*1.12, y0+(y1-y0)*t+.03, .02), .1, WOOD, z=z-.08, bevel=.02)
    for q in (-1, 1):
        m.tube([(q*w0, y0, z), (q*w1, y1, z)], .035, "steel")


def ground_rail(m, y, x0=-1, x1=1, n=7, z=.25):
    for q in (-1, 1):
        m.box((x0+x1)/2, y, q*z, x1-x0, .05, .05, "steel", .015)
    for i in range(n):
        m.box(x0+(i+.5)*(x1-x0)/n, y-.05, 0, .1, .06, z*2+.24, WOOD, .02)


def pantograph(m, x, y, s=1.0, front=False, mat=SLATE):
    if front:
        m.tube([(-.22*s, y, 0), (-.34*s, y+.12*s, 0), (.34*s, y+.12*s, 0), (.22*s, y, 0)], .022, mat)
        m.tube([(-.42*s, y+.13*s, 0), (.42*s, y+.13*s, 0)], .03, mat)
        return
    p = [(x, y), (x-.2*s, y+.15*s), (x, y+.3*s), (x+.2*s, y+.15*s), (x, y)]
    m.tube([(a, b, 0) for a, b in p], .022, mat)
    m.tube([(x-.16*s, y+.31*s, 0), (x+.16*s, y+.31*s, 0)], .03, mat)


def rail_car(c, body, band, roof, y=0, s=.9, W=.66, x0=-.96, x1=.96, windows=4, rot=SIDE, skirt=None):
    """Classic railway carriage seen from the side."""
    m = Model(c, 0, y, 0, rot, s)
    ob = shell(m, rbox(x0, -.46, x1, .56, .07), W, body, None, .06)
    shell(m, rbox(x0-.01, -.16, x1+.01, -.04, .02), W+.03, band, None, .02)
    shell(m, rbox(x0-.01, -.48, x1+.01, -.36, .02), W+.03, skirt or roof, None, .03)
    shell(m, poly((x0-.03, .5), (x1+.03, .5), (x1-.08, .7), (x0+.08, .7), r=.05), W+.08, roof, None, .06)
    n = windows
    for i in range(n):
        a = x0+.1+(i+.5)*(x1-x0-.2)/n
        shell(m, rbox(a-(x1-x0-.2)/n*.38, .06, a+(x1-x0-.2)/n*.38, .42, .05), W+.03, PANE, None, .02)
    shell(m, rbox(x0-.02, .06, x0+.04, .42, .02), W*.72, PANE, None, .02)
    lamp(m, x0-.0, -.26, W*.32, .06); lamp(m, x0-.0, -.26, -W*.32, .06)
    for a in (x0+.36, x1-.36):
        shell(m, rbox(a-.3, -.62, a+.3, -.5, .04), W*.7, CHARCOAL, None, .03)
        for k in (-.17, .17):
            wheel(m, a+k, -.62, W/2-.1, .13, .1)
    return m


def tram_front(c, body, band, y=0, s=.95, face=None, lights=True):
    """Modern tram or metro front. Returns the model."""
    m = Model(c, 0, y, 0, FRONT, s)
    g = blob((-.6, -.62), (.6, -.62), (.68, -.1), (.58, .5), (.36, .72), (-.36, .72), (-.58, .5), (-.68, -.1))
    m.slab(g, .8, body, z=-.1, bevel=.16)
    m.slab(blob((-.46, -.04), (.46, -.04), (.5, .22), (.4, .5), (0, .56), (-.4, .5), (-.5, .22)), .1, face or PANE, z=.29, bevel=.04)
    m.slab(g.intersection(rbox(-1, -.36, 1, -.16, .001)).buffer(.012), .1, band, z=.3, bevel=.03)
    if lights:
        for q in (-1, 1):
            m.ball(q*.42, -.46, .31, (.1, .07, .05), LAMP)
    return m


# ---------------------------------------------------------------- boats

def bow(L=.95, sharp=.5, flare=.18, y0=-.3, y1=.2, stern=.12):
    """Taper for hulls pointing left: a pointed bow, sides flaring upwards."""
    def f(X, Y):
        t = np.clip((X+L)/(2*L*sharp), 0, 1)
        k = np.sqrt(np.clip(1-(1-t)**2, 0, 1))*.94+.06
        k = k*(1 - flare*(1-ramp(Y, y0, y1)))
        return k*(1 - stern*np.clip((X-L*.5)/(L*.5), 0, 1)**2)
    return f


def waterline(m, y=-.66, x0=-1.0, x1=1.0, z=.0, mat=None):
    """Two rows of rounded wavelets."""
    from .places import SEA
    t = np.linspace(x0, x1, 80)
    for k, (dy, dz) in enumerate(((0, 0), (-.13, .14))):
        m.slab(stroke(np.c_[t*(1-.06*k), y+dy+.035*np.sin(t*11+k*1.6)], .2), .16, mat or SEA, z=z+dz, bevel=.07)


# ---------------------------------------------------------------- aircraft

def fin(m, pts, depth, mat, loc=(0, 0, 0), rot=(0, 0, 0), r=.03):
    return m.slab(poly(*pts, r=r), depth, mat, loc=loc, rot=rot, bevel=depth*.42)


def airliner(m, body="white", wing="blue", tail="blue", stripe=None, jets=2, fat=.17):
    """Plane pointing along +y with its top towards +z; wingspan and length about 1.9."""
    f = fat
    prof = spline([(.012, -.95), (f*.42, -.8), (f*.85, -.5), (f, -.15), (f, .5), (f*.86, .74), (f*.5, .9), (.012, .96)])
    m.lathe(np.maximum(prof, [.01, -9]), body, bevel=0, smooth=180)
    if stripe:
        for q in (-1, 1):
            m.tube([(q*f*.99, .72, .0), (q*f*1.02, .3, 0), (q*f*1.02, -.2, 0), (q*f*.7, -.62, 0)], .028, stripe)
    for q in (-1, 1):
        w = [(0, .34), (q*.92, -.2), (q*.92, -.34), (q*.8, -.36), (0, -.12)]
        fin(m, w, .07, wing, (0, 0, -.05), (0, q*-5, 0))
        fin(m, [(0, -.62), (q*.38, -.84), (q*.38, -.94), (0, -.84)], .05, wing, (0, 0, .03))
        for i in range(jets//2):
            x = q*(.4+.27*i)
            y = .2-.17*i
            m.lathe([(.01, -.12), (.055, -.13), (.08, -.02), (.085, .1), (.06, .12), (.01, .06)], "steel", (x, y, -.13), bevel=.01, smooth=60)
    m.slab(poly((-.48, .08), (-.62, .5), (-.84, .52), (-.9, .08), r=.03), .06, tail, rot=pose(("X", 90), ("Z", 90)), bevel=.025)
    m.slab(blob((-.1, .76), (.1, .76), (.06, .84), (-.06, .84)), .04, CHARCOAL, z=f*.55, rot=(0, 0, 0), bevel=.015)
    return m
