"""Food, drink and dishware."""
import math
import shapely

import numpy as np

from emojikit.kitchen import *
from emojikit.kitchen import _unit
from emojikit.palette import glass, shiny, tint
from emojikit.props import Model
from emojikit.sculpt import capsule3, ellipsoid, roundbox, smax, smin
from emojikit.shapes import *
from . import emoji

R = math.radians


# ================================================================ fruit

@emoji("🍇")
@placed(0, -0.03, 0.97)
def grapes(c):
    m = Model(c)
    mat = shiny(rich("#93308F"), .5)
    rows = [(-.5, .33, 0), (-.08, .5, -.1), (.3, .52, -.15), (-.72, .02, -.12), (-.3, .12, .16), (.12, .17, .2), (.5, .2, -.05),
            (-.5, -.2, .1), (-.08, -.22, .3), (.34, -.16, .2), (.7, -.14, -.15), (-.24, -.48, .02), (.16, -.52, .22), (.55, -.48, .1),
            (.36, -.76, 0), (.72, -.74, -.05), (.0, .1, -.2), (.4, -.4, -.2)]
    for x, y, z in rows:
        m.ball(x, y, z, .245, mat)
    stem(m, [(-.86, .86, 0), (-.66, .78, 0), (-.42, .6, 0), (-.3, .3, 0)], .05)
    stem(m, [(-.66, .78, .02), (-.3, .74, .02), (-.06, .6, 0)], .035)
    leaf(m, curve((-.6, .78, .05), (-.02, .9, .15), (0, .06, .1)), .16, vein="#3F8F2C")


@emoji("🍈")
def melon(c):
    m = Model(c, .08, -.1, 0, (0, 0, -14))
    ob = m.ball(0, 0, 0, (.8, .8, .8), tint("#A9C060"))
    import shapely
    g = rng(4)
    pts = []
    while len(pts) < 150:                                    # net: cells of evenly scattered points
        p = g.uniform(-1.3, 1.3, 2)
        if np.hypot(*p) < 1.3 and all(np.hypot(*(p-q)) > .15 for q in pts):
            pts.append(p)
    v = shapely.voronoi_polygons(shapely.multipoints(pts), only_edges=True)

    def onto(q):
        r = np.maximum(np.linalg.norm(q, axis=1), 1e-6)
        k = np.sin(np.minimum(r, 1)*np.pi/2)*.8/r
        return q*k[:, None]
    net = shapely.transform(shapely.segmentize(v.intersection(ell(0, 0, .99)), .05), onto).buffer(.011)
    m.print(ob, [(net, "#E9EDB4")])
    stem(m, [(0, .74, 0), (-.02, .9, .02), (-.05, 1.0, .02)], .05, "#A08A4A")
    sweep(m, spline([(-.42, .9, 0), (-.2, 1.0, 0), (-.03, 1.0, .02), (.2, 1.04, 0), (.4, 1.1, 0)]), .045, tint("#A08A4A"))


@emoji("🍉")
def watermelon(c):
    m = Model(c, .02, .32, 0, (-8, 18, -22), 1.0)
    half = lambda r: ell(0, 0, r, r*.98).intersection(poly((-2, 0), (2, 0), (2, -2), (-2, -2)))
    m.slab(half(.97).difference(half(.88).buffer(.0)), .52, tint("#3E9A45"), bevel=.03)
    m.slab(half(.9).difference(half(.8)), .5, tint("#DDF0B0"), bevel=.02)
    m.slab(half(.82), .5, tint("#F2485A"), bevel=.03)
    many(m, [((x, y, .25), (.032, .058, .02), frame((0, 0, 1), math.degrees(math.atan2(y, x))+90)) for x, y in
             ((-.5, -.16), (-.2, -.14), (.12, -.16), (.46, -.14), (-.34, -.4), (.0, -.42), (.3, -.42), (.02, -.65), (-.16, -.62))], "dark")


@emoji("🍊")
def orange_(c):
    m = Model(c, -.02, -.1, 0, (14, 0, -4))
    p = [(.004, .68), (.08, .72), (.34, .74), (.68, .46), (.82, 0), (.7, -.48), (.36, -.76), (.004, -.82)]
    turned(m, p, shiny(rich("#F67A08"), .35), lobes=9, depth=.05, where=lambda y: np.clip((y-.45)/.3, 0, 1))
    g, dots = rng(3), []
    for _ in range(26):
        q, _n = on(p, g.uniform(-70, 70), g.uniform(-.6, .55))
        dots.append((ell(q[0], q[1], .014), "#E8710C"))
    calyx(m, (0, .7, .02), k=5, l=.15, w=.06, mat="#4E9A34", droop=.1, rise=.03)
    leaf(m, curve((0, .72, 0), (.78, .98, .12), (0, .14, .12)), .2, vein="#3F8F2C", sides=3)
    stem(m, [(0, .7, 0), (0, .8, 0)], .05, "#5E8A34")


@emoji("🍋")
def lemon(c):
    m = Model(c, .1, -.06, 0, (0, 0, 40))
    p = [(.004, .93), (.09, .88), (.16, .78), (.46, .6), (.66, .22), (.68, -.14), (.5, -.52), (.24, -.72), (.12, -.84), (.004, -.88)]
    turned(m, p, shiny("#FFD62A", .5))
    m = Model(c, -.44, .56)
    leaf(m, curve((0, 0, 0), (.72, .3, .1), (.0, .14, .3)), .19, DEEP, vein="#23743A", sides=3)
    leaf(m, curve((.0, .02, .05), (-.36, -.9, .1), (-.14, -.02, .2)), .2, DEEP, vein="#23743A", sides=3)
    stem(m, [(0, 0, .1), (-.03, .1, .1)], .06, "#7A5A34")


def half_fruit(m, r, skin, face, depth=.62, rim=.05, bevel=.03):
    """Hollow-free half of an ellipsoid with its cut facing the camera; returns the printed face plate."""
    clay(m, lambda P: smax(ellipsoid(P, (0, 0, 0), (r[0], r[1], depth)), P[..., 2], .03), (-r[0]-.06, -r[1]-.06, -depth-.05),
         (r[0]+.06, r[1]+.06, .06), tint(skin), .025)
    return m.slab(ell(0, 0, r[0]-rim, r[1]-rim), .05, tint(face), z=0.0, bevel=.02)


@emoji("🍋‍🟩")
def lime(c):
    m = Model(c, -.17, .74, .2, (-30, -36, 4), .98)
    a0, a1, L = -118, -34, 1.62

    def sector(r, inset=0.0):
        a = np.radians(np.linspace(a0, a1, 40))
        return Polygon([(0, 0)] + [(r*math.cos(t), r*math.sin(t)*1.0) for t in a]).buffer(-inset)

    def skin(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        d = ellipsoid(P, (0, 0, 0), (L, L, 1.15))
        n0, n1 = np.radians(a0), np.radians(a1)
        d = smax(d, x*np.sin(n0) - y*np.cos(n0), .03)
        d = smax(d, y*np.cos(n1) - x*np.sin(n1), .03)
        d = smax(d, z, .05)
        return smax(d, -z-.62 + .0*x, .03)
    ob = clay(m, skin, (-.95, -1.75, -.7), (1.5, .1, .06), tint("#6FBF2E"), .025, rot=(0, 0, 0))
    f = m.slab(sector(L-.06, .01), .06, tint("#F4F8D8"), z=.0, bevel=.025)
    n = 5
    for i in range(n):
        a = [R(a0 + 3 + (a1-a0-6)*(i+k)/n) for k in np.linspace(0, 1, 8)]
        g = Polygon([(0, 0)] + [((L-.17)*math.cos(t), (L-.17)*math.sin(t)) for t in a]).buffer(-.065).buffer(.035)
        m.slab(g.difference(ell(0, 0, .2)), .07, tint("#C3E35A"), z=.035, bevel=.03)


@emoji("🍌")
def banana(c):
    """Half peeled: a plain curved body, the bare fruit standing out of it, one strip of peel hanging on each side."""
    m = Model(c, .0, -.02, s=.98)
    flesh, skin, inside = tint("#FFF1C4", "#D9A95A"), shiny(tint("#FFCE22"), .45), tint("#FFE58E", "#D0922A")
    sweep(m, spline([(.93, -.6, 0), (.74, -.66, 0), (.3, -.56, 0), (-.06, -.22, 0), (-.2, .16, 0)], n=12),
          lambda u: np.interp(u, [0, .05, .14, .32, .65, 1], [.055, .065, .15, .25, .29, .27]), skin, section=lambda u, a: 1+.05*np.cos(5*a), ends=(1, 0))
    m.ball(.95, -.6, 0, (.06, .07, .07), tint("#7A5226"))
    sweep(m, spline([(-.14, .0, .02), (-.23, .28, .03), (-.29, .62, .03), (-.28, .88, .03)], n=10), lambda u: np.interp(u, [0, .5, .85, 1], [.23, .225, .17, .1]), flesh)
    for pts, w in (([(-.34, .02, .12), (-.5, .26, .16), (-.74, .2, .2), (-.9, -.12, .2), (-.92, -.5, .16)], .2),
                   ([(-.02, .1, .1), (.12, .36, .14), (.38, .38, .18), (.58, .12, .18), (.64, -.22, .14)], .19)):
        a, b = (inside, skin) if pts[0][0] < -.1 else (skin, inside)       # one strip shows its lining, the other its skin
        leaf(m, spline(pts, n=8), w, a, "strap", fold=0, cup=.2, up=(0, .35, 1), thick=.07, back=b)
    leaf(m, spline([(-.18, -.08, .24), (-.2, .16, .36), (-.23, .26, .5), (-.28, .02, .58), (-.32, -.28, .5)], n=8), .17, skin, "strap", fold=0, cup=.2, up=(0, 0, 1), thick=.06, back=inside)


@emoji("🍍")
def pineapple(c):
    m = Model(c, .2, -.3, 0, (0, 0, 24))
    p = [(.004, -.66), (.3, -.62), (.5, -.36), (.56, 0), (.48, .36), (.28, .54), (.004, .58)]
    turned(m, p, tint("#C97A14"))
    out = []
    for i in range(-5, 6):                                  # diamond scales in two crossing spirals
        for j in range(-8, 9):
            y, a = i*.115, (j + (i % 2)*.5)*27
            if abs(a) < 110 and abs(y+.02) < .6:
                q, n = on(p, a, y-.02)
                k = np.interp(np.hypot(q[0], q[2]), [.2, .56], [.55, 1])
                out.append((q, (.125*k, .1, .055), frame(n)))
    many(m, out, tint("#FFC52E"), 14)
    for k, l, w, tilt in ((9, .42, .12, .62), (8, .6, .12, .38), (6, .74, .11, .16)):
        for i in range(k):
            a = 2*math.pi*(i+(k % 2)*.5)/k
            d = np.array([math.cos(a), 0, math.sin(a)])
            b = np.array([0, .5, 0]) + d*.13
            e = b + d*l*tilt*1.5 + np.array([0, l, 0])*(1-tilt*.35)
            leaf(m, curve(b, e, (0, .06, 0) - d*.04), w, ("#4FA83C", "#3E9A45")[k % 2], "blade", fold=.3, up=_unit(d+(0, .2, .4)), thick=.045, nu=22, nv=7)


@emoji("🥭")
def mango(c):
    m = Model(c, 0, -.14, 0, (0, 0, 32), .95)

    def f(P):
        d = smin(ellipsoid(P, (-.04, .14, 0), (.68, .7, .6)), ellipsoid(P, (.06, -.34, 0), (.5, .6, .48)), .3)
        return smax(d, -ellipsoid(P, (.86, -.44, 0), (.3, .42, .8)), .25)
    ob = clay(m, f, (-.9, -1.1, -.75), (.9, 1.0, .75), tint("#FFB428"), .03)
    wash(m, ob, "#A9BE2C", .25, -.8, .9, .8, .95)
    wash(m, ob, "#EE3F33", -.6, .45, .95, 1.05, .95, .25)
    m = Model(c, 0, -.1, 0, s=.95)
    leaf(m, curve((-.44, .72, .3), (.62, .42, .52), (.1, .3, .2)), .24, vein="#3F8F2C", sides=4)
    stem(m, [(-.46, .6, .1), (-.5, .82, .1)], .06, "#7A5226")


APPLE = [(.004, .42), (.1, .47), (.24, .6), (.5, .6), (.76, .36), (.82, .02), (.7, -.42), (.46, -.76), (.24, -.82), (.12, -.76), (.004, -.72)]


def apple(c, mat, light=None):
    m = Model(c, 0, -.1, 0, (12, 0, 0), 1.04)
    ob = turned(m, APPLE, shiny(rich(mat), .5), lobes=5, depth=.1, sharp=1, phase=0, where=lambda y: np.clip((-y-.2)/.5, 0, 1))
    if light:
        wash(m, ob, light, 0, .62, .6, .34, .55)
    stem(m, [(0, .42, 0), (-.02, .7, 0), (-.12, .94, 0)], .05, "#7A4A28", flare=.4)
    leaf(m, curve((0, .62, .02), (.44, .98, .1), (.0, .1, .08)), .17, vein="#3F8F2C", sides=2)


emoji("🍎")(lambda c: apple(c, "#DE1F1C"))
emoji("🍏")(lambda c: apple(c, "#78B81E"))


@emoji("🍐")
def pear(c):
    m = Model(c, .1, -.06, 0, (0, 0, 22), .94)
    turned(m, [(.004, .78), (.12, .77), (.27, .66), (.34, .42), (.44, .14), (.68, -.18), (.74, -.46), (.6, -.76), (.3, -.9), (.004, -.86)], shiny(rich("#B4BE2A"), .5))
    stem(m, [(0, .72, 0), (.0, .92, 0), (.05, 1.06, 0)], .055, "#8A5A30", flare=.4)


@emoji("🍑")
def peach(c):
    m = Model(c, 0, -.1)

    def f(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        a = ellipsoid(P, (-.24, .06, 0), (.6, .68, .62))
        b = ellipsoid(P, (.26, .06, 0), (.6, .68, .62))
        d = smin(a, b, .02)
        tip = ellipsoid(P, (0, -.3, .0), (.44, .56, .42))
        d = smin(d, tip, .25)
        x2 = x - .13 - .12*np.clip(y, -1, 1)**2 + .2*np.clip(-y-.2, 0, 1)
        groove = np.sqrt(x2**2 + (z-.72+.25*y*y)**2) - .075
        return smax(d, -groove, .08)
    ob = clay(m, f, (-.95, -1.0, -.75), (.95, .9, .8), tint("#FF9A5C"), .025)
    wash(m, ob, "#F4574E", .55, -.3, .75, .95, .6)
    leaf(m, curve((-.04, .72, .1), (-.92, .72, .2), (0, .16, .2)), .16, DEEP, vein="#23743A", sides=3)
    leaf(m, curve((.04, .72, .1), (.9, .66, .2), (0, .18, .2)), .16, DEEP, vein="#23743A", sides=3)
    stem(m, [(0, .6, .1), (0, .98, .1)], .06, "#7A5226")


@emoji("🍒")
@placed(0, -0.05, 0.95)
def cherries(c):
    m = Model(c)
    p = [(.004, .34), (.12, .37), (.34, .34), (.47, .06), (.42, -.24), (.2, -.43), (.004, -.44)]
    for x, y, z, t in ((.46, -.38, -.15, 8), (-.38, -.46, .15, -6)):
        turned(m, p, shiny(rich("#CC1734"), .55), loc=(x, y, z), rot=(22, 0, t))
    stem(m, [(-.36, -.16, .24), (-.44, .3, .15), (-.58, .72, .05)], .035, "#5E9A34", flare=.5)
    stem(m, [(.42, -.06, 0), (.16, .4, 0), (-.44, .78, 0)], .035, "#5E9A34", flare=.5)
    leaf(m, curve((-.7, .74, .05), (.6, .62, .25), (.0, .16, .15)), .26, DEEP, vein="#23743A", sides=4)


STRAW = [(.004, -.86), (.12, -.82), (.38, -.52), (.62, -.08), (.68, .28), (.54, .52), (.28, .6), (.004, .58)]


def strawberry(m, s=1.0, at=(0, 0, 0), big=1.0):
    """Upright strawberry with its tip down; seeds and calyx included. Uses its own coordinates scaled by s."""
    from emojikit.props import Model as M
    k = M(m.c, at[0], at[1], at[2], (10, 0, at[3] if len(at) > 3 else 0), s)
    turned(k, STRAW, rich("#DC1F2C"))
    out = []
    for i, y in enumerate((-.62, -.4, -.18, .04, .26)):
        for j in range(-3, 4):
            q, n = on(STRAW, (j + (i % 2)*.5)*(40 if i else 62), y)
            if n[2] > -.1:
                out.append((q, (.03*big, .052*big, .022*big), frame(n)))
    many(k, out, tint("#FFDD7A"))
    calyx(k, (0, .58, 0), k=7, l=.52, w=.12, droop=.22, rise=.12, turn=12)
    stem(k, [(0, .56, 0), (0, .76, 0), (.05, .88, 0)], .05)
    return k


@emoji("🍓")
def strawberry_(c):
    strawberry(Model(c), 1.06, (.06, -.06, 0, 18), 1.1)


@emoji("🫐")
def blueberries(c):
    for x, y, z, a, b in ((.1, .4, -.2, -25, 20), (-.46, -.18, 0, 10, -55), (.36, -.36, .2, 15, 22)):
        m = Model(c, x, y, z, (62, 0, 0), 1)
        m = Model(c, x, y, z, (58 + a*.5, b, 0), 1)
        p = [(.004, .32), (.14, .33), (.19, .38), (.24, .4), (.33, .36), (.47, .12), (.47, -.12), (.32, -.38), (.004, -.48)]
        turned(m, p, shiny(tint("#4C5C9C", "#262E5E", "#93A6D4"), .25))
        for i in range(5):
            t = 2*math.pi*i/5
            d = np.array([math.sin(t), 0, math.cos(t)])
            leaf(m, curve(d*.16+(0, .35, 0), d*.31+(0, .45, 0), (0, .03, 0)), .1, "#3E4C88", "drop", fold=0, up=(0, 1, 0), thick=.04, nu=14, nv=7)
        m.ball(0, .32, 0, (.15, .03, .15), tint("#262F5C"))


def ring_of(k, r, rx, ry, turn=0):
    return union(*[affinity.rotate(ell(0, r, rx, ry), turn+360*i/k, origin=(0, 0)) for i in range(k)])


@emoji("🥝")
def kiwi(c):
    m = Model(c, -.07, .06, .3, (-24, -28, 0), .98)
    ob = half_fruit(m, (.86, .86), "#94622F", "#86BC30", .95, .045)
    m.print(ob, [(ring_of(16, .46, .05, .26), "#B4DC5E"), (ell(0, 0, .3, .27), "#F6F6D4"), (ring_of(16, .28, .02, .1), "#F6F6D4")])
    many(m, [((.45*math.cos(t)*k, .45*math.sin(t)*k, .02), (.024, .045, .02), frame((0, 0, 1), math.degrees(t)-90))
             for i in range(20) for t, k in ((2*math.pi*i/20, 1 + .16*(i % 2)),)], "dark")


@emoji("🍅")
def tomato(c):
    m = Model(c, 0, -.08, 0, (24, 0, 0), 1.05)
    turned(m, [(.004, .44), (.12, .47), (.4, .56), (.74, .36), (.86, -.04), (.74, -.42), (.42, -.64), (.004, -.68)], shiny(rich("#E23314"), .45),
           lobes=7, depth=.07, sharp=.8, where=lambda y: np.clip((y+.1)/.5, 0, 1), phase=12)
    calyx(m, (0, .5, 0), k=6, l=.5, w=.1, droop=.05, rise=.1, turn=20, mat="#3E9A3A")
    stem(m, [(0, .48, 0), (0, .66, 0), (.04, .78, 0)], .055, "#3E9A3A")


@emoji("🫒")
def olive(c):
    m = Model(c, 0, 0, 0, (0, 0, 34))
    p = [(.004, .8), (.24, .82), (.34, .8), (.56, .58), (.68, .1), (.62, -.42), (.36, -.8), (.004, -.92)]
    m = Model(c, 0.02, 0, 0, (16, 0, 30))
    turned(m, p, rich("#788C1C"))
    m.ball(0, .83, 0, (.25, .1, .25), tint("#DE3420"))


@emoji("🥥")
def coconut(c):
    m = Model(c, -.05, .06, .2, (-26, -30, 0), 1.0)
    cut = lambda d, P: smax(d, P[..., 2], .04)
    box = (-.95, -.95, -1.0), (.95, .95, .06)
    clay(m, lambda P: smax(cut(ellipsoid(P, (0, 0, 0), (.88, .88, .95)), P), -ellipsoid(P, (0, 0, .04), (.7, .7, .7)), .03), *box, tint("#85512C"), .026)
    white = tint("#F1F3FB")
    clay(m, lambda P: smax(cut(ellipsoid(P, (0, 0, .03), (.81, .81, .85)), P-(0, 0, .035)), -ellipsoid(P, (0, 0, .04), (.55, .55, .5)), .06),
         (-.9, -.9, -.9), (.9, .9, .12), white, .026)
    g = rng(8)
    hair = []
    for _ in range(46):                                     # husk fibres
        a, b = g.uniform(0, 2*np.pi), g.uniform(.12, 1.2)
        d = np.array([math.cos(a)*math.cos(b), math.sin(a)*math.cos(b), -math.sin(b)])
        p = d*(.86, .86, .95)
        t = _unit(np.cross(d, g.normal(size=3)))
        hair.append((p + d*.01, t, .26, .014))
    rods(m, hair, tint("#B07A44"))


# ================================================================ vegetables

@emoji("🥑")
def avocado(c):
    m = Model(c, -.05, .04, .15, (-22, -22, -32), 1.06)
    g = blob((0, .94), (.24, .8), (.4, .36), (.62, -.2), (.5, -.7), (0, -.94), (-.5, -.7), (-.62, -.2), (-.4, .36), (-.24, .8))

    def f(P):
        d = smin(ellipsoid(P, (0, -.3, 0), (.64, .66, .6)), capsule3(P, (0, .3, -.02), (0, .72, -.02), .32, .22), .3)
        return smax(d, P[..., 2], .03)
    clay(m, f, (-.8, -1.1, -.7), (.8, 1.05, .06), tint("#3F6B2C"), .025)
    face = sculpt_outline(f, -.012)
    m.slab(face.buffer(-.035), .06, tint("#A9CF4A"), z=.0, bevel=.02)
    m.slab(face.buffer(-.13), .07, tint("#F3F2A4"), z=.005, bevel=.03)
    m.ball(0, -.3, .06, (.31, .32, .24), tint("#A4622C"))


def sculpt_outline(f, z, lim=1.1, n=160):
    """Outline (shapely) of a distance field's slice at height z."""
    from skimage.measure import find_contours
    t = np.linspace(-lim, lim, n)
    X, Y = np.meshgrid(t, t, indexing="ij")
    k = max(find_contours(f(np.dstack([X, Y, np.full_like(X, z)])), 0), key=len)
    return Polygon(k*(2*lim/(n-1)) - lim).buffer(0)


@emoji("🍆")
def eggplant(c):
    m = Model(c)
    p = spline([(-.74, .8, 0), (-.5, .3, 0), (-.1, -.2, 0), (.5, -.46, 0), (.84, -.52, 0)], n=12)
    sweep(m, p, [.2, .26, .33, .39, .43, .42], shiny(rich("#6A2E8C"), .5), n=56)
    ax = np.array([-.42, .82, 0.])
    calyx(m, (-.72, .74, 0), ax, k=6, l=.46, w=.14, droop=.95, rise=.16, turn=10, mat="#6DB33C")
    stem(m, [(-.7, .7, 0), (-.8, .86, 0), (-.84, .95, 0)], .085, "#6DB33C")


@emoji("🥔")
def potato(c):
    m = Model(c, 0, 0, 0, (0, 0, -36))

    def f(P):
        d = smin(ellipsoid(P, (-.36, .02, 0), (.56, .54, .46)), ellipsoid(P, (.34, -.02, 0), (.62, .58, .5)), .4)
        for x, y in ((-.5, .24), (.1, .3), (.56, -.1), (-.16, -.22), (.3, -.38), (-.62, -.16), (.42, .24)):
            z = .43 - .4*(x*x*.5+y*y)
            d = smax(d, -ellipsoid(P, (x, y, z+.06), (.07, .035, .07)), .05)
        return d
    clay(m, f, (-1.05, -.75, -.65), (1.1, .75, .65), rich("#C98F48"), .024)


def tuft(m, p, d, k=5, l=.5, w=.13, mat="#3FA03C", spread=60, seed=1, shape="leaf", ruf=.03, **kw):
    """Fan of leaves from p in direction d (degrees from up, clockwise)."""
    p = np.array(p, float)
    for i in range(k):
        a = R(d + spread*((i/(k-1))-.5 if k > 1 else 0))
        ll = l*(1 - .18*abs(i-(k-1)/2)/max(1, (k-1)/2))
        q = p + np.array([math.sin(a)*ll, math.cos(a)*ll, .1*((i % 2)*2-1)])
        leaf(m, curve(p, q, (0, 0, .08)), w, mat, shape, ruffle=ruf, waves=3.5, **kw)


@emoji("🥕")
def carrot(c):
    m = Model(c)
    a, b = np.array([.3, .34, 0]), np.array([-.84, -.86, 0])
    ob = sweep(m, [a, b], [.32, .29, .22, .14, .05], rich("#F5730F"), n=48)
    marks = []
    for t, s, l in ((.12, -1, .2), (.26, 1, .24), (.4, -1, .15), (.52, 1, .13), (.68, -1, .08)):
        p = a + (b-a)*t
        d = np.array([.7, -.7, 0])*s
        r = np.interp(t, np.linspace(0, 1, 5), [.3, .27, .2, .13, .05])
        marks.append((stroke([(p + d*r*.98)[:2], (p + d*(r-l))[:2]], .032, .6), "#D65C08"))
    m.print(ob, marks)
    for d, l in ((4, .5), (45, .62), (86, .5)):
        s = np.array([math.sin(R(d)), math.cos(R(d)), 0])
        q = np.array([.32, .32, 0])
        z = .1 if d == 45 else 0
        stem(m, [q + (0, 0, z), q + s*l*.7 + (0, 0, z)], .045, "#5DB53A")
        for k, o in ((.55, 40), (.55, -40), (.9, 0)):
            e = q + s*l*k*.72 + (0, 0, z)
            t = np.array([math.sin(R(d+o)), math.cos(R(d+o)), 0])
            leaf(m, curve(e - t*.06, e + t*.3 + (0, 0, .05)), .15, "#3FA03C", "round", fold=.25, ruffle=.02, waves=3)


@emoji("🌽")
def corn(c):
    m = Model(c, -.06, .08, 0, (8, 0, 24), .95)
    p = [(.004, -.9), (.3, -.84), (.42, -.4), (.42, .2), (.34, .62), (.2, .82), (.004, .9)]
    turned(m, p, tint("#E8A50C"))
    out = []
    for i in range(12):
        y = -.72 + i*.135
        for j in range(16):
            q, n = on(p, (j+(i % 2)*.5)*22.5, y)
            if n[2] > -.2:
                r = np.hypot(q[0], q[2])
                out.append((q - n*.015, (.205*r, .078, .07), frame(n)))
    many(m, out, tint("#FFD42A"), 14)
    husk = "#7CBF3E"
    leaf(m, spline([(.1, -.98, .1), (.4, -.62, .36), (.5, -.1, .42), (.44, .34, .4), (.66, .74, .3), (.8, .56, .3)], n=8), .27, husk, "blade", fold=.0, cup=-.28,
         up=(.5, 0, .8), vein="#B4DC74")
    leaf(m, spline([(-.05, -.98, .1), (-.34, -.7, .34), (-.54, -.3, .3), (-.6, .06, .2), (-.86, .2, .1)], n=8), .26, "#5FA832", "blade", fold=0, cup=-.28, up=(-.6, 0, .8), vein="#A2D05E")
    leaf(m, spline([(.0, -1.0, .2), (.06, -.72, .46), (-.02, -.46, .5), (-.14, -.24, .5)], n=8), .33, "#8CCB4A", "blade", fold=0, cup=-.25, up=(0, .1, 1), vein="#C2E48A")
    stem(m, [(0, -.9, .05), (.02, -1.04, .05)], .15, "#7CBF3E")


@emoji("🌶️")
def chilli(c):
    m = Model(c)
    p = spline([(.54, .72, 0), (.5, .1, 0), (.18, -.4, 0), (-.3, -.7, 0), (-.9, -.66, 0)], n=12)
    sweep(m, p, [.24, .31, .29, .23, .15, .035], shiny(rich("#DC1C1C"), .4), n=48)
    calyx(m, (.54, .7, 0), (.05, 1, 0), k=6, l=.36, w=.15, droop=.8, rise=.13, mat="#5DB53A")
    stem(m, [(.52, .62, 0), (.5, .8, 0), (.4, .94, 0), (.28, .95, 0)], .07, "#5DB53A", flare=.3)


@emoji("🫑")
def bell_pepper(c):
    m = Model(c, 0, -.07, 0, (20, 0, 0), .95)
    turned(m, [(.004, .48), (.14, .5), (.4, .7), (.72, .64), (.86, .3), (.8, -.24), (.64, -.72), (.36, -.86), (.12, -.78), (.004, -.76)], shiny(rich("#2F9434"), .4),
           lobes=6, depth=.24, sharp=.55, phase=30)
    stem(m, [(0, .5, 0), (0, .72, 0), (.08, .92, .0), (.2, .98, 0)], .085, "#7CC04A", flare=.6)


CUKE = ("#3C9A40", "#D9EE9C")


def cucumber_slice(m, x, y, z, r, rot=(0, 0, 0), thick=.1):
    marks = [(ell(0, 0, .5), "#C4E283")] + [(affinity.rotate(ell(0, .36, .05, .11), a, origin=(0, 0)), "#F4F8D2") for a in range(0, 360, 45)]
    return cut_disc(m, x, y, z, r, *CUKE, thick, rot, marks)


@emoji("🥒")
def cucumber(c):
    m = Model(c)
    a, b = np.array([-.12, .16, -.1]), np.array([.7, .7, -.75])
    d = _unit(b-a)
    sweep(m, [a, b], [.36, .37, .36, .3], tint(CUKE[0]), n=48, ends=(0, 1), section=lambda u, t: 1+.03*np.cos(8*t))
    k = Model(c, a[0], a[1], a[2], (0, math.degrees(-math.asin(d[0])), 0))
    k.root.rotation_mode = "QUATERNION"
    k.root.rotation_quaternion = Vector(-d).to_track_quat("Z", "Y")
    cucumber_slice(k, 0, 0, .0, .355, thick=.06)
    g, out = rng(2), []
    for i in range(16):
        t, s = g.uniform(.15, .95), g.uniform(-1, 1)
        n = _unit(np.cross(d, (.3, .2, 1)))
        w = np.cross(n, d)
        q = R(90*s)
        e = n*math.sin(q) + (w if w[2] > 0 else -w)*math.cos(q)
        out.append((a + (b-a)*t + e*np.interp(t, [0, .7, 1], [.37, .36, .33]), .032, None))
    many(m, out, tint("#7CC45A"))
    for x, y, z, rz in ((-.62, -.18, .0, 0), (-.18, -.3, .22, 30), (.36, -.56, .42, 55)):
        cucumber_slice(Model(c, x, y, z, (-24, 22, rz)), 0, 0, 0, .355, thick=.12)


@emoji("🫝")
def pickle(c):
    m = Model(c)
    p = spline([(-.86, -.6, 0), (-.36, -.46, .05), (.2, -.02, .05), (.6, .5, 0), (.72, .86, 0)], n=10)
    r = lambda u: np.interp(u, [0, .15, .5, .85, 1], [.27, .35, .39, .36, .25])

    def bumps(u, a):
        return 1 + .045*np.sin(3*a+u*9)*np.sin(u*17) + .02*np.cos(8*a)
    ob = sweep(m, p, r, rich("#728F1E"), n=72, section=bumps, k=110)
    g, out = rng(11), []
    L = len(p)
    for i in range(30):
        t = (i+.5)/30*.92+.04
        a = R(-58 + 116*((i*.618) % 1))
        q = p[int(t*(L-1))]
        T = _unit(p[min(L-1, int(t*(L-1))+1)] - p[max(0, int(t*(L-1))-1)])
        S = _unit(np.cross(T, (0, 0, 1)))
        n = S*math.sin(a) + np.array([0, 0, 1])*math.cos(a)
        out.append((q + n*r(t)*.97, (.06, .06, .045), frame(n)))
    many(m, out, rich("#8FAE34"))
    stem(m, [(.71, .8, 0), (.74, .95, 0)], .06, "#6B7F24")


@emoji("🥬")
def greens(c):
    m = Model(c, 0, 0, 0, s=.96)
    base = np.array([-.68, -.8, 0])
    for a, l, w, z, col in ((6, 1.5, .42, -.3, "#23893A"), (78, 1.55, .42, -.25, "#23893A"), (30, 1.86, .5, -.02, "#2F9F3E"), (56, 1.72, .48, .25, "#46B445")):
        d = np.array([math.sin(R(a)), math.cos(R(a)), 0])
        leaf(m, curve(base + (0, 0, z*.4), base + d*l + (0, 0, z-.1), (0, 0, .2)), w, col,
             lambda u: np.interp(u, [0, .2, .3, .5, .7, .9, .97, 1], [.2, .24, .5, .92, 1, .72, .4, .1]), fold=.3, ruffle=.045, waves=5, vein="#E3F4C4", sides=5, thick=.07, nu=70)
    for a in (22, 42, 62):
        d = np.array([math.sin(R(a)), math.cos(R(a)), 0])
        sweep(m, [base + (0, 0, .1), base + d*.6 + (0, 0, .14)], [.13, .1, .05], tint("#EFF8DC"), flat=.7)
    m.ball(*(base + (0, .0, .1)), (.2, .15, .17), tint("#EFF8DC"), (0, 0, -42))


@emoji("🥦")
def broccoli(c):
    m = Model(c, 0, 0, 0)
    pale, head = tint("#9BD05A"), rich("#2F8238")
    for q, r in (((-.5, .3, 0), .13), ((.0, .22, .15), .15), ((.45, -.02, 0), .13), ((-.1, .4, -.1), .15)):
        sweep(m, spline([(-.34, -.86, 0), (-.24, -.4, .02), q]), [.24, .19, r], pale, ends=(0, 1))
    balls = [(-.62, .3, 0, .32), (-.36, .58, -.05, .34), (.06, .66, -.1, .36), (.46, .46, -.05, .36), (.68, .1, 0, .3),
             (-.26, .22, .28, .33), (.2, .24, .34, .36), (.5, -.12, .24, .28)]

    def f(P):
        d = 9.
        for x, y, z, r in balls:
            d = np.minimum(d, np.linalg.norm(P-np.array([x, y, z]), axis=-1)-r)
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        return d + .017*np.sin(27*x)*np.sin(27*y+1)*np.sin(27*z+2)
    clay(m, f, (-1.05, -.55, -.6), (1.08, 1.1, .8), head, .02)


@emoji("🧄")
def garlic(c):
    m = Model(c, 0, -.1, 0, (10, 0, 0))
    p = [(.09, .98), (.11, .8), (.16, .56), (.4, .34), (.76, .02), (.86, -.3), (.7, -.62), (.34, -.76), (.004, -.76)]
    ob = turned(m, p, tint("#F1E6EC", "#B58FAE", "#FFFFFF", "#8A6684"), lobes=9, depth=.13, sharp=.5, phase=0, where=lambda y: np.clip((.6-y)/.5, 0, 1))
    wash(m, ob, "#C98FB8", 0, -.34, .95, .5, .4, .1)
    g = rng(3)
    rods(m, [((.055*i, -.8, .08*math.cos(i)), (i*.12, -1, 0), .22, .03) for i in range(-4, 5)], tint("#C9A97A"))


@emoji("🧅")
def onion(c):
    m = Model(c, 0, -.04, 0, (8, 0, 20))
    p = [(.12, .98), (.1, .84), (.17, .72), (.46, .56), (.76, .2), (.82, -.1), (.68, -.5), (.36, -.74), (.004, -.8)]
    turned(m, p, tint("#E8924A"), lobes=22, depth=.028, sharp=.7, where=lambda y: np.clip((y+.85)/.3, 0, 1))
    m.ball(0, .96, 0, (.12, .04, .12), tint("#B4682C"))
    rods(m, [((.05*i, -.84, .06*math.cos(2*i)), (i*.22, -1, 0), .26, .022) for i in range(-3, 4)], tint("#D9BC86"))


@emoji("🥜")
def peanuts(c):
    for x, y, z, rot, s in ((-.42, -.04, -.35, -18, .86), (.26, 0, .1, -28, 1.02)):
        m = Model(c, x, y, z, (0, 0, rot), s)
        p = [(.004, .86), (.26, .78), (.38, .5), (.3, .1), (.34, -.2), (.45, -.5), (.32, -.84), (.004, -.94)]
        ob = turned(m, p, tint("#E8B45C"), lobes=14, depth=.06, sharp=.7)
        q = spline(p, n=12)[::-1]
        marks = []
        for i, yy in enumerate(np.arange(-.72, .78, .155)):
            r = np.interp(yy, q[:, 1], q[:, 0])
            for a in range(-64, 65, 26):
                a += 13*(i % 2)
                marks.append((ell(r*math.sin(R(a)), yy, .042*math.cos(R(a))+.008, .042), "#C48A34"))
        m.print(ob, marks)


@emoji("🫘")
def beans(c):
    for x, y, rot in ((.12, .56, -24), (-.44, -.1, -14), (.42, -.5, 28)):
        m = Model(c, x, y, 0, (0, 0, rot), 1.0)
        sweep(m, curve((-.5, 0, 0), (.5, 0, 0), (0, -.2 if rot > 0 else .2, 0)),
              lambda u: .25 + .02*np.cos(4*np.pi*u), rich("#8F2A26"), n=40)
        s = -1 if rot < 0 else 1
        m.ball(0, s*.02, .17, (.1, .035, .06), tint("#F3DCC6"))


@emoji("🌰")
def chestnut(c):
    m = Model(c, .0, -.02, 0, (0, 0, 26), .98)

    def f(P):
        d = ellipsoid(P, (0, -.12, 0), (.86, .74, .6))
        return smin(d, capsule3(P, (0, .45, 0), (0, .84, 0), .3, .03), .3)
    ob = clay(m, f, (-1, -1, -.75), (1, 1.05, .75), rich("#8C3A14"), .026)
    base = blob((-.82, -.4), (-.45, -.52), (0, -.46), (.45, -.52), (.82, -.4), (.95, -1.1), (-.95, -1.1))
    lines = [(stroke(curve((x*.12, .6), (x*.8, -.4), (x*.22, .06)) if False else spline([(x*.12, .62), (x*.75, .1), (x*.82, -.42)]), .028, .8), "#5E2008") for x in (-.95, -.6, -.2, .2, .6, .95)]
    m.print(ob, lines + [(base, "#E0B47A")])


@emoji("🫚")
def ginger(c):
    m = Model(c)
    knob = [((-.62, -.72, 0), (-.5, -.3, 0), .2, .19), ((-.66, .02, 0), (-.5, -.24, 0), .2, .18), ((-.5, -.3, 0), (.0, -.12, 0), .2, .24),
            ((.0, -.1, 0), (-.18, .66, 0), .22, .21), ((-.18, .66, 0), (.02, .74, 0), .2, .15), ((0, -.1, 0), (.56, .42, 0), .25, .31), ((.02, -.1, 0), (.36, -.36, 0), .2, .17)]

    def f(P):
        d = 9.
        for a, b, r0, r1 in knob:
            d = smin(d, capsule3(P, a, b, r0, r1), .06)
        e = np.array([.8, .6, 0.])
        d = smax(d, (P-np.array([.62, .46, 0]))@e, .02)
        return d + .012*np.sin(26*(P[..., 0]*.75+P[..., 1]*.65))
    clay(m, f, (-.98, -1.0, -.4), (.95, .98, .4), rich("#D79C58"), .022)
    k = Model(c, .64, .47, 0)
    k.root.rotation_mode = "QUATERNION"
    k.root.rotation_quaternion = Vector((.8, .6, 0)).to_track_quat("Z", "Y")
    k.slab(ell(0, 0, .3), .06, tint("#FFD65A"))
    k = Model(c, -.16, -.02, .2)


@emoji("🫛")
def pea_pod(c):
    m = Model(c, 0, 0, 0, (0, 0, -42))
    L, W = .98, .3

    def f(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        w = W*np.sqrt(np.maximum(1-np.abs(y/L)**2.4, 0.0))+.01
        d = (np.hypot(x/w, z/(w*1.0))-1)*w*.75
        d = smax(d, np.abs(y)-L, .02)
        o = W*.86*np.sqrt(np.maximum(1-np.abs(y/(L*.86))**2.4, 0))
        inner = (np.hypot(x/np.maximum(o, .02), (z-.18)/np.maximum(o*1.05, .02))-1)*np.maximum(o, .02)*.75
        return smax(d, -inner, .05)
    clay(m, f, (-.4, -1.05, -.4), (.4, 1.05, .4), tint("#4FA53C"), .02)
    for y, r in ((-.66, .14), (-.38, .19), (-.04, .215), (.31, .205), (.62, .155)):
        m.ball(0, y, .1, r, tint("#A5DB4A"))
    stem(m, [(0, .9, 0), (0, 1.1, 0), (.06, 1.2, 0)], .05)
    calyx(m, (0, .98, 0), (0, 1, 0), k=5, l=.24, w=.07, droop=.8, rise=.05, mat="#5DB53A")


def toadstool(m, cap, gill, foot, h=1.0, width=.92):
    ob = turned(m, [(.004, .9), (.4, .84), (.74, .6), (width, .2), (width*.98, -.02), (width*.8, -.12), (.4, -.1), (.004, -.06)], tint(cap))
    m.lathe([(width*.78, -.12), (.3, -.06)], tint(gill), bevel=0)
    turned(m, [(.34, 0), (.32, -.3), (.38, -.6), (.44, -.8), (.36, -.92), (.004, -.95)], tint(foot))
    return ob


@emoji("🍄‍🟫")
def brown_mushroom(c):
    m = Model(c, 0, .02, 0, (-4, 0, 0))
    ob = toadstool(m, "#A85A2C", "#F2D8B4", "#F8E3C4")
    wash(m, ob, "#D98F58", -.1, .5, .8, .5, .7)


@emoji("🫜")
@placed(0, 0, 0.95)
def radish(c):
    m = Model(c, .02, .06, 0, s=.94)
    ob = turned(m, [(.004, .42), (.2, .42), (.42, .2), (.46, -.06), (.3, -.36), (.12, -.52), (.045, -.76), (.004, -.92)], rich("#D01F5C"), loc=(-.3, -.34, 0), rot=(0, 0, -24))
    m.print(ob, [(poly((-1, -.42), (-.1, -.47), (.1, -.42), (1, -.47), (1, -1.2), (-1, -1.2)), "#FBE3EA")])
    b = np.array([-.13, .04, 0])
    for a, l, w, z in ((2, .98, .27, -.12), (74, 1.02, .27, -.05), (38, 1.2, .32, .1)):
        d = np.array([math.sin(R(a)), math.cos(R(a)), 0])
        stem(m, [b, b + d*.45 + (0, 0, z)], .055, "#A6D66A")
        leaf(m, curve(b + d*.3 + (0, 0, z), b + d*l + (0, 0, z), (0, 0, .12)), w, "#3AA142", "petal", ruffle=.05, waves=4, fold=.25, vein="#A6D66A", sides=3)


# ================================================================ prepared food

CRUST, CRUMB = "#C97F36", "#FBE3B0"
BREAD = blob((-.62, -.7), (0, -.72), (.62, -.7), (.66, -.3), (.62, .12), (.8, .4), (.62, .7), (0, .8), (-.62, .7), (-.8, .4), (-.62, .12), (-.66, -.3))


@emoji("🍞")
def bread(c):
    m = Model(c, -.04, -.03, 0, (16, -34, 0), .96)
    m.slab(BREAD, 1.05, rich(CRUST), z=-.1, bevel=.09)
    m.slab(BREAD.buffer(-.07), .1, rich("#FBDDA2", .45), z=.42, bevel=.02)


@emoji("🥐")
def croissant(c):
    m = Model(c, -.05, .05, 0, s=.88)
    p = arc(.2, -.26, .58, .56, 8, 262, 60)[::-1]
    p = np.c_[p, np.zeros(len(p))]

    def r(u):
        s = u*2-1
        saw = np.abs(3.5*s) % 1                              # rolled layers, each tucked under the next
        step = np.where(saw < .16, np.sin(np.pi/2*saw/.16)**2*0 + (1-np.cos(np.pi*saw/.16))/2, 1)
        return (.36*np.sqrt(np.maximum(1-np.abs(s)**2.2, 0))+.13)*(1.0 + .14*step - .2*saw**2)
    sweep(m, p, r, rich("#DE8E24"), n=64, k=300, smooth=180, ends=(1, 1))


@emoji("🥖")
def baguette(c):
    m = Model(c)
    a, b = np.array([-.88, -.88, 0]), np.array([.88, .88, 0])
    sweep(m, [a, b], lambda u: .31+.05*np.sin(np.pi*u), rich("#D98A35"), n=56, flat=.9)
    d = _unit(b-a)
    out = []
    for t in (.17, .39, .61, .83):
        n = _unit(np.array([-.3, .3, 1.]))
        x = _unit(np.array([1, .28, 0]) - n*np.dot((1, .28, 0), n))
        out.append((a+(b-a)*t + n*np.array([.31, .31, .285]), (.33, .1, .05), np.c_[x, np.cross(n, x), n]))
    many(m, out, tint("#F9D898"), 20)


@emoji("🫓")
def flatbread(c):
    m = Model(c, 0, 0, 0, (-52, 0, 0), 1)
    g = blob(*[((.93+.02*math.sin(5*t))*math.cos(t), (.9+.025*math.sin(3*t+1))*math.sin(t)) for t in np.linspace(0, 2*np.pi, 24, endpoint=False)])

    def f(P):
        import shapely
        from emojikit.sculpt import slab
        x, y = P[..., 0], P[..., 1]
        return slab(g, .15, .07)(P) - .018*np.sin(5*x+1)*np.sin(6*y)*np.clip(1-x*x-y*y, 0, 1)
    ob = clay(m, f, (-1, -1, -.12), (1, 1, .14), rich("#E2B470"), (.03, .03, .02))
    marks = [(stroke([(x-.3*l, y-.34*l), (x+.3*l, y+.34*l)], .11, .6), "#8E5424") for x, y, l in
             ((-.52, .1, .8), (-.2, .1, 1.2), (.14, .06, 1.25), (.48, .08, .95), (-.32, -.5, .5), (.34, -.55, .5), (.0, .66, .45))]
    spots = [(ell(x, y, r, r*.8), "#C48A48") for x, y, r in ((-.72, -.3, .07), (.72, -.3, .08), (.02, -.72, .07), (-.55, .56, .08), (.6, .55, .06))]
    m.print(ob, spots + marks)


@emoji("🥨")
def pretzel(c):
    m = Model(c, 0, .0, 0, (-6, 0, 0), 1.0)
    h = [(-.68, -.82, .12), (-.5, -.52, .16), (-.2, -.06, .1), (.08, .22, .08), (.22, .52, .0), (.46, .76, 0), (.74, .66, 0), (.85, .22, 0), (.76, -.26, -.02), (.44, -.62, -.06)]
    q = [(-x, y, -z if i in (2, 3) else z) for i, (x, y, z) in enumerate(h)]
    p = spline(h + [(0, -.74, -.08)] + q[::-1], n=10)
    sweep(m, p, .135, rich("#B5682A"), n=32, k=300)
    g, out = rng(6), []
    for i in range(34):
        k = p[int((i+.5)/34*(len(p)-1))]
        T = _unit(p[min(len(p)-1, int((i+.5)/34*(len(p)-1))+1)] - k + 1e-9)
        S = np.array([-T[1], T[0], 0])
        a = R(g.uniform(-45, 45))
        n = _unit(S*math.sin(a) + np.array([0, 0, math.cos(a)]))
        out.append((k + n*.13, (.036, .028, .025), frame(n, g.uniform(0, 90))))
    many(m, out, "white", 8)


def torus(m, R_, r, mat, y=0.0, flat=1.0, half=0, **kw):
    """Doughnut ring about the y axis. half=1 keeps the top part, -1 the bottom."""
    a = {0: np.linspace(-180, 180, 49), 1: np.linspace(0, 180, 25), -1: np.linspace(-180, 0, 25)}[half]
    p = [(R_ + r*math.cos(R(t)), y + r*flat*math.sin(R(t))) for t in a]
    if half:
        p = p + [p[0]]
    ob = m.lathe(p, mat, bevel=0, smooth=50, **kw)
    return ob


def ring_solid(m, R_, r, mat, y=0.0, flat=1.0, top=1.0, **kw):
    """Smooth closed ring via a distance field-free swept circle."""
    t = np.linspace(0, 2*np.pi, 73)
    return m.ring(0, y, 0, R_, r, mat) if flat == 1 else sweep_ring(m, R_, r, mat, y, flat, **kw)


def sweep_ring(m, R_, r, mat, y=0.0, flat=1.0, wob=None, n=96, k=32, **kw):
    """Closed ring about y with an elliptical section; wob(angle, section angle) scales the radius."""
    from emojikit.kitchen import _object
    A, B = np.meshgrid(np.linspace(0, 2*np.pi, n, endpoint=False), np.linspace(0, 2*np.pi, k, endpoint=False), indexing="ij")
    q = r*(1 if wob is None else wob(A, B))
    V = np.dstack([(R_+q*np.cos(B))*np.sin(A), y + q*flat*np.sin(B), (R_+q*np.cos(B))*np.cos(A)])
    F = [(i*k+j, ((i+1) % n)*k+j, ((i+1) % n)*k+(j+1) % k, i*k+(j+1) % k) for i in range(n) for j in range(k)]
    return _object(m, V.reshape(-1, 3), F, mat, 180, **kw)


@emoji("🥯")
def bagel(c):
    dough = rich("#D9913F")
    m = Model(c, .2, -.32, -.1, (34, 0, -8), .98)
    sweep_ring(m, .42, .3, dough, flat=.62)
    sweep_ring(m, .4, .27, tint("#FFF9EC", "#CDBFB0", "#FFFFFF", "#A8968A"), .13, .5, wob=lambda a, b: 1+.07*np.sin(7*a)+.04*np.sin(11*a+2))
    m = Model(c, -.14, .16, .5, (54, 0, 10), 1.02)
    ob = sweep_ring(m, .42, .32, dough, flat=.8)
    g, out = rng(9), []
    for i in range(44):
        a, b = i*2.4, R(g.uniform(10, 150))
        n = np.array([math.cos(b)*math.sin(a), math.sin(b), math.cos(b)*math.cos(a)])
        q = np.array([.42*math.sin(a), 0, .42*math.cos(a)]) + n*(.32, .256, .32)
        out.append((q, (.022, .042, .016), frame(n*(1, 1.2, 1), g.uniform(0, 180))))
    many(m, out, tint("#FFF0C8"))


@emoji("🥞")
def pancakes(c):
    m = Model(c, 0, -.08, 0, (26, 0, 0), 1.0)
    top, side = rich("#DE943A"), tint("#FBE0A6")
    y = -.66
    for i in range(5):
        r = .84 - .02*((i*7) % 3)
        x, z = ((.02, .01), (-.03, 0), (.03, .02), (-.02, 0), (0, 0))[i]
        m.lathe([(.004, y), (r-.06, y), (r-.005, y+.045), (r, y+.09), (r-.005, y+.135), (r-.05, y+.185), (r-.12, y+.2), (.004, y+.2)], [side, top], (x, 0, z), bevel=0, smooth=80,
                band=lambda a, q, y=y: int(q > y+.14 or q < y+.04))
        y += .205
    a = np.linspace(0, 2*np.pi, 48, endpoint=False)
    g = blob(*[((.42+.1*math.sin(3*t)+.05*math.sin(5*t+1))*math.cos(t), (.42+.1*math.sin(3*t)+.05*math.sin(5*t+1))*math.sin(t)) for t in a])
    syrup = tint("#E8860E", light="#FFC24A")
    k = Model(c, 0, -.08, 0, (26, 0, 0), 1.0)
    m.slab(g, .06, syrup, loc=(0, y+.0, .02), rot=(-90, 0, 0), bevel=.028)
    for ang, l in ((12, .52), (-34, .3), (50, .24)):
        s = np.array([math.sin(R(ang)), 0, math.cos(R(ang))])
        sweep(m, spline([s*.4+(0, y, 0), s*.72+(0, y+.005, 0), s*.85+(0, y-.07, 0), s*.87+(0, y-l, 0)]), [.075, .075, .07, .085], syrup, flat=.6)
    m.box(0, y+.12, .0, .42, .17, .42, tint("#FFE57A"), .04, (0, 28, 0))


@emoji("🧇")
def waffle(c):
    m = Model(c, 0, -.02, 0, (-48, 0, 0), 1.0)

    def f(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        r = np.hypot(x, y)
        d = smax(r-.92, np.abs(z)-.17, .08)
        u, v = np.abs((np.abs(x)-.03) % .21 - .105), np.abs((np.abs(y)-.03) % .21 - .105)
        pit = smax(np.maximum(u, v)-.07, .03-z, .02)
        pit = np.maximum(pit, r-.8)
        d = smax(d, -pit, .03)
        gap = smin(np.abs(x), np.abs(y), .02)-.022
        return smax(d, -np.maximum(gap, -.03-z), .04)
    clay(m, f, (-.98, -.98, -.22), (.98, .98, .22), rich("#DE9A3C"), .017)


@emoji("🧀")
def cheese(c):
    m = Model(c, 0, .04, 0, (20, -24, 0), 1.0)
    from emojikit.sculpt import slab
    tri = poly((-.98, -.44), (.78, -.56), (.78, .56), (.5, .62))
    s = slab(poly((-1.05, -.55), (.8, -.55), (.8, .6), (.62, .6)), 1.0, .05)
    holes = [(-.35, -.33, .5, .15), (.1, -.05, .52, .13), (.45, -.36, .5, .17), (.52, .22, .52, .15), (-.66, -.47, .5, .09), (.1, -.44, .54, .08),
             (.8, .28, -.02, .17), (.82, -.2, .2, .13), (.82, -.3, -.28, .14), (-.05, .12, .02, .2), (.36, .45, -.24, .15), (-.55, -.2, -.2, .14)]

    def f(P):
        d = s(P)
        for x, y, z, r in holes:
            d = smax(d, r - np.linalg.norm(P-np.array([x, y, z]), axis=-1), .03)
        return d
    clay(m, f, (-1.1, -.62, -.56), (.86, .68, .56), rich("#FFC928"), .02)


def bone(m, a, b, r=.12, mat="white", ends=(0, 1)):
    """Cartoon bone from a to b with two knobs at the chosen ends."""
    a, b = np.array(a, float), np.array(b, float)
    d = _unit(b-a)
    s = _unit(np.cross(d, (0, 0, 1)))
    knobs = [e + s*k*r*1.0 + o*d*r*.5 for e, o, on_ in ((a, -1, ends[0]), (b, 1, ends[1])) if on_ for k in (-1, 1)]

    def f(P):
        q = capsule3(P, a, b, r)
        for n in knobs:
            q = smin(q, np.linalg.norm(P-n, axis=-1)-r*1.3, r*.6)
        return q
    K = np.array(knobs + [a, b])
    clay(m, f, K.min(0)-r*1.7, K.max(0)+r*1.7, mat, max(.014, r*.13))


@emoji("🍖")
def meat(c):
    m = Model(c, 0, 0, 0, (0, 0, 0), 1)
    bone(m, (-.72, .72, -.2), (-.2, .2, -.1), .11, ends=(1, 0))
    k = Model(c, -.04, .02, 0, (0, 0, 0), 1.0)
    k.root.rotation_mode = "QUATERNION"
    k.root.rotation_quaternion = Vector(_unit(np.array([.62, -.62, .52]))).to_track_quat("Y", "Z")
    turned(k, [(.3, -.62), (.48, -.56), (.62, -.3), (.66, 0), (.6, .34), (.48, .52)], rich("#C4642A"))
    turned(k, [(.004, .44), (.46, .5), (.485, .53), (.46, .555), (.42, .55), (.004, .53)], tint("#FBD9B0"))
    k.lathe([(.4, .54), (.4, .575), (.004, .58)], tint("#F0566A"), bevel=.012)
    bone(k, (0, .5, 0), (0, 1.02, 0), .12, ends=(0, 1))


@emoji("🍗")
def drumstick(c):
    m = Model(c)
    d = _unit(np.array([.62, -.72, 0]))
    bone(m, (-.62, .7, 0), (-.3, .3, 0), .12, ends=(1, 0))
    p = np.array([-.34, .36, 0])
    k = Model(c, .28, -.32, 0, (0, 0, 41))
    turned(k, [(.004, .92), (.13, .93), (.18, .84), (.2, .68), (.3, .38), (.5, .04), (.58, -.24), (.48, -.52), (.24, -.68), (.004, -.7)], rich("#C46A24"))
    turned(k, [(.12, .9), (.19, .9), (.19, .82), (.12, .82)], rich("#A9541A"))


@emoji("🥩")
def steak(c):
    m = Model(c, 0, 0, 0, (-16, 14, 0), 1.0)
    g = blob((-.4, .86), (.1, .8), (.42, .5), (.86, .3), (.88, -.1), (.5, -.44), (-.05, -.7), (-.55, -.9), (-.88, -.7), (-.74, -.2), (-.56, .3))
    m.slab(g, .3, tint("#F9D5CC"), z=-.02, bevel=.08)
    a = blob((-.32, .7), (-.02, .7), (.0, .46), (-.18, .12), (-.42, .0), (-.46, .34))
    b = blob((.16, .56), (.4, .34), (.72, .18), (.74, -.04), (.4, -.34), (-.05, -.56), (-.5, -.76), (-.72, -.62), (-.62, -.2), (-.3, -.06), (-.02, .1))
    red = rich("#D42A2E")
    for q in (a, b):
        ob = m.slab(q, .1, red, z=.13, bevel=.04)
        if q is b:
            m.print(ob, [(stroke(s, .035, .8), "#F7B3AC") for s in ([(-.5, -.3), (-.3, -.42), (-.2, -.36)], [(.2, .2), (.36, .06), (.32, -.08)], [(.5, .08), (.58, -.06)], [(-.1, -.2), (.06, -.34)])])


def lane(P, a, b):
    """Print outline between two long lines of a grid surface (fractions across, 0..1)."""
    n = P.shape[1]-1
    f = lambda t: np.array([np.interp(t*n, range(n+1), row[:, k]) for row in P for k in (0, 1)]).reshape(-1, 2)
    return Polygon(np.r_[f(a), f(b)[::-1]]).buffer(0)


@emoji("🥓")
@placed(0, -0.01, 0.97)
def bacon(c):
    m = Model(c)
    for (x0, y0), (x1, y1), z in (((-.86, -.02), (.72, .84), -.1), ((-.76, -.84), (.86, .06), .1)):
        u, v = np.meshgrid(np.linspace(0, 1, 90), np.linspace(-1, 1, 13), indexing="ij")
        d = _unit(np.array([x1-x0, y1-y0]))
        s = np.array([-d[1], d[0]])
        w = .235 + .012*np.sin(9*u)
        wob = .05*np.sin(2*np.pi*3.2*u+.6)
        X = x0 + (x1-x0)*u + s[0]*(v*w + wob)
        Y = y0 + (y1-y0)*u + s[1]*(v*w + wob)
        Z = z + .1*np.sin(2*np.pi*3.2*u) + .05*v
        P = np.dstack([X, Y, Z])[:, ::-1]
        ob = sheet(m, P, .07, rich("#C2402C"))
        m.print(ob, [(lane(P, .16, .3), "#F8C79A"), (lane(P, .52, .74), "#FBD3A8"), (lane(P, .9, .99), "#F3B083")])


@emoji("🍔")
def burger(c):
    m = Model(c, 0, .02, 0, (10, 0, 0), 1.03)
    bun_top(m, .16, .86, .72, "#E0893A", seeds=26)
    turned(m, [(.004, -.8), (.6, -.8), (.8, -.72), (.85, -.55), (.82, -.42), (.004, -.4)], rich("#E0893A"))
    ruffle(m, .92, -.3, "#7CCB3A", amp=.075, k=12, droop=.06)
    m.lathe([(.8, -.3), (.88, -.24), (.9, -.12), (.86, -.02), (.78, .02), (.004, .02)], rich("#6B3A20"), bevel=.02, smooth=60)
    q = .74
    m.slab(rbox(-q, -q, q, q, .04), .05, rich("#FFC21E"), loc=(0, .045, 0), rot=(-90, 0, 45), bevel=.02)
    for s, w in ((-90, .3), (0, .34), (90, .3), (-24, .16), (28, .14)):
        d = np.array([math.sin(R(s)), 0, math.cos(R(s))])
        t = np.array([d[2], 0, -d[0]])
        u = np.linspace(0, 1, 14)[:, None, None]
        v = np.linspace(-1, 1, 11)[None, :, None]
        P = d*.9 + np.array([0, .055, 0]) - t*v*(1-u)*w*1.1 + np.array([0, -1, 0])*u*w*1.05 + d*(.03*np.sin(np.pi*u))
        sheet(m, P, .045, rich("#FFC21E"))
    m.lathe([(.8, .08), (.88, .1), (.88, .17), (.8, .19)], rich("#E2331F"), bevel=.02)


@emoji("🍟")
def fries(c):
    m = Model(c, 0, 0, 0, (6, -16, 0), 1.0)
    front = poly((-.6, -.92), (.6, -.92), (.76, .1), (.44, -.02), (0, -.06), (-.44, -.02), (-.76, .1), r=.03)
    back = poly((-.6, -.92), (.6, -.92), (.78, .3), (.5, .5), (0, .56), (-.5, .5), (-.78, .3), r=.05)
    red = rich("#E02A26")
    m.slab(back, .08, red, z=-.2, bevel=.03)
    m.slab(front, .08, red, z=.26, bevel=.03)
    for s in (-1, 1):
        m.slab(poly((-.24, -.9), (.24, -.9), (.26, .1), (-.26, .28)), .07, red, loc=(s*.67, 0, .0), rot=(0, 90, -s*8.5), bevel=.03)
    g = rng(12)
    y = tint("#FFD24A", light="#FFEFA8")
    for z, n, hi in ((-.12, 7, .9), (.02, 7, .74), (.15, 6, .56)):
        for i in range(n):
            t = i/(n-1)*2-1
            h = hi - .16*t*t + g.uniform(-.08, .1)
            m.box(t*.52, h-.6, z, .15, 1.2, .13, y, .025, (g.uniform(-4, 4), g.uniform(-30, 30), -t*11 + g.uniform(-5, 5)))
    k = m.slab(ell(0, -.46, .27), .06, "sun", z=.31, bevel=.025)
    m.print(k, [(stroke(arc(0, -.44, .13, .11, 200, 340), .04), "#7E3408"), (ell(-.09, -.37, .03, .045), "#5E2A08"), (ell(.09, -.37, .03, .045), "#5E2A08")])


@emoji("🌭")
def hotdog(c):
    m = Model(c, 0, 0, 0, (0, 0, -42), .97)
    bun = rich("#E2973F")
    for y, z, x in ((-.26, .06, .0), (.24, -.12, .0)):
        sweep(m, curve((-.92, y, z), (.92, y, z), (0, 0, .0)), lambda u: .27+.05*np.sin(np.pi*u), bun, n=48)
    sweep(m, curve((-1.12, .02, .2), (1.12, .02, .2), (0, .0, .02)), .195, rich("#BF4A2A"), n=40)
    x = np.linspace(-.92, .92, 110)
    sweep(m, np.c_[x, .02+.085*np.sin(x*17), np.full(110, .41)], .046, rich("#FFCE1A"), k=160, n=20)


def bread_slice(m, y, mat=CRUST, t=.2, s=1.0):
    """Square sandwich slice lying flat."""
    g = affinity.scale(BREAD, .95*s, .98*s, origin=(0, 0))
    m.slab(g, t, rich(mat), loc=(0, y, 0), rot=(-90, 0, 0), bevel=.05)
    m.slab(g.buffer(-.06), t+.03, rich("#FBDDA2", .45), loc=(0, y, 0), rot=(-90, 0, 0), bevel=.03)


def wavy_square(m, y, r, mat, amp=.04, k=9, thick=.06, droop=.04, seed=0):
    """Slice of something floppy with rounded square outline."""
    a = np.linspace(0, 2*np.pi, 161)
    t = np.linspace(0, 1, 8)
    A, Q = np.meshgrid(a, t, indexing="ij")
    sq = (np.abs(np.cos(A))**5+np.abs(np.sin(A))**5)**(-1/5)
    rr = r*sq*(.5+.5*Q)*(1+.02*Q*np.sin(k*A+1))
    P = np.dstack([rr*np.sin(A), y + Q**2*(amp*np.sin(k*A+seed)-droop), rr*np.cos(A)])
    return sheet(m, P[:, ::-1], thick, mat)


@emoji("🥪")
def sandwich(c):
    m = Model(c, 0, -.02, 0, (30, -36, 0), .92)
    bread_slice(m, -.34)
    wavy_square(m, -.14, .78, rich("#6FC234"), .06, 15, .06, .03)
    wavy_square(m, -.02, .74, rich("#E8604A"), .03, 9, .08, .0, 2)
    wavy_square(m, .07, .77, rich("#FFC526"), .025, 5, .06, .03, 1)
    wavy_square(m, .15, .76, rich("#F59C86"), .035, 11, .07, .0, 4)
    bread_slice(m, .32, t=.22)


@emoji("🌮")
@placed(0.03, 0, 0.97)
def taco(c):
    m = Model(c, .0, .1, 0, (26, -26, -16), .98)
    shell = rich("#F6B42A", .3)
    half = union(ell(0, -.42, .95, 1.12).intersection(poly((-2, -.5), (2, -.5), (2, 2), (-2, 2)))).buffer(-.1).buffer(.1)
    m.slab(half, .1, shell, z=-.34, bevel=.04, rot=(-12, 0, 0))
    front = m.slab(half, .1, shell, z=.42, bevel=.04, loc=(0, -.03, 0), rot=(17, 0, 0))
    m.print(front, [(ell(x, y, q, q*.75), "#D98A1A") for x, y, q in ((-.5, -.1, .05), (.1, .2, .06), (.5, -.2, .05), (-.15, -.35, .05), (.35, .3, .04), (-.35, .3, .045), (.7, .0, .035))])
    sweep(m, [(-.93, -.44, .04), (.93, -.44, .04)], .34, shell, flat=.5, up=(0, 1, 0), ends=(1, 1))
    g = rng(7)
    out = {"#7A3E22": [], "#5DB53A": [], "#E8402A": [], "#FFF6DA": []}
    for i in range(34):
        a = R(8 + 164*((i*.618) % 1))
        q = np.array([.86*math.cos(a), -.42+1.05*math.sin(a), g.uniform(-.2, .2)])
        k = list(out)[(0, 1, 0, 2, 0, 1, 3)[i % 7]]
        r = {"#7A3E22": .12, "#5DB53A": .11, "#E8402A": .1, "#FFF6DA": .07}[k]
        out[k].append((q, (r, r*.75, r), frame(g.normal(size=3))))
    for k, v in out.items():
        many(m, v, rich(k), 12)
    for i in range(7):
        a = R(14 + i*25)
        d = np.array([math.cos(a), math.sin(a), 0])
        q = np.array([0, -.42, 0]) + d*(.72, .88, 0)
        leaf(m, curve(q, q + d*.42 + (0, 0, .24*(-1)**i), (0, 0, .05)), .2, "#6CC23A", "round", ruffle=.05, waves=3, fold=.1)


FILLING = ("#7A3E22", "#5DB53A", "#E8402A", "#FFF6DA", "#E08A2C", "#7A3E22")


def filling(m, r, y, n=26, seed=3, size=.1, colors=FILLING, squash=1.0):
    """Heap of chopped bits inside a round opening about the y axis."""
    g, out = rng(seed), {k: [] for k in colors}
    for i in range(n):
        a, q = i*2.4, r*math.sqrt((i+.5)/n)
        k = colors[i % len(colors)]
        out[k].append(((q*math.cos(a), y + .06*(1-(q/r)**2)+g.uniform(-.02, .03), q*math.sin(a)*squash), (size, size*.6, size*.8), frame((g.normal()*.4, 1, g.normal()*.4), g.uniform(0, 180))))
    for k, v in out.items():
        many(m, v, rich(k), 12)


@emoji("🌯")
def burrito(c):
    m = Model(c, .06, -.06, 0, (0, 0, 0), 1.0)
    m.root.rotation_mode = "QUATERNION"
    m.root.rotation_quaternion = Vector(_unit(np.array([-.62, .66, .5]))).to_track_quat("Y", "Z")
    foil = tint("#CBD5EA", light="#FFFFFF")

    def crinkle(v):
        a = np.arctan2(v[:, 0], v[:, 2])
        k = 1 + .025*np.sin(9*a+6*v[:, 1]) * np.clip((.55-v[:, 1])*2, 0, 1) + .02*np.sin(5*a-9*v[:, 1])
        return v*np.c_[k, np.ones(len(v)), k]
    ob = turned(m, [(.004, -.92), (.36, -.92), (.48, -.84), (.5, -.4), (.51, .1), (.52, .34), (.49, .36), (.4, .34)], foil, lobes=0, smooth=60)
    warp(ob, crinkle)
    vessel(m, [(.42, -.4), (.46, .1), (.47, .62)], .05, tint("#F2CB90"), raw=True)
    m.lathe([(.43, .3), (.43, .5), (.004, .53)], rich("#8A4A26"), bevel=0)
    filling(m, .36, .55, 30, size=.09)


@emoji("🫔")
def tamale(c):
    m = Model(c, .0, -.02, 0)
    m.root.rotation_mode = "QUATERNION"
    m.root.rotation_quaternion = Vector(_unit(np.array([-.72, -.46, .5]))).to_track_quat("Y", "Z")
    husk = tint("#E3BE62", light="#F7E3A0")

    def ribs(v):
        k = 1 + .025*np.sin(26*np.arctan2(v[:, 0], v[:, 2]))
        return v*np.c_[k*1.2, np.ones(len(v)), k*.86]
    vessel(m, [(.24, -1.0), (.36, -.9), (.36, -.62), (.3, -.45), (.4, -.25), (.47, .1), (.48, .66)], .05, husk, n=144, shape=ribs)
    m.lathe([(.4, .2), (.42, .62), (.38, .7), (.004, .72)], tint("#F6D98A"), scale=(1.2, 1, .86), bevel=.02)
    filling(m, .28, .72, 18, size=.09, colors=("#B5522A", "#8A3A1E", "#D9742E", "#5DB53A"), squash=.75)
    sweep_ring(m, .33, .045, rich("#A5712A"), -.45, 1, scale=(1.2, 1, .9))
    for s in (-1, 1):
        leaf(m, curve((0, -.45, .3), (s*.32, -.34, .5), (0, .1, .1)), .09, rich("#A5712A"), "leaf", fold=.2)


@emoji("🥙")
def pita(c):
    m = Model(c, 0, .1, 0, (12, 0, 22), 1.0)
    pit = tint("#EBC081", light="#FBE2B4")
    half = ell(0, 0, .93, .95).intersection(poly((-2, .02), (2, .02), (2, -2), (-2, -2))).buffer(-.06).buffer(.06)
    m.slab(half, .1, pit, z=-.22, bevel=.045, rot=(6, 0, 0))

    def f(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        d = ellipsoid(P, (0, .0, -.02), (.93, .95, .42))
        d = smax(d, y - .0 + .1*x*x, .04)
        d = smax(d, -ellipsoid(P, (0, .08, .0), (.82, .72, .32)), .04)
        return smax(d, -z-.14, .04)
    ob = clay(m, f, (-1, -1, -.25), (1, .12, .5), pit, .022)
    m.print(ob, [(ell(x, y, r, r*.7), "#CF9650") for x, y, r in ((-.45, -.4, .06), (.1, -.62, .07), (.4, -.3, .05), (-.1, -.3, .04), (.56, -.52, .04))])
    for i in range(8):
        a = R(168 - i*22)
        q = np.array([.6*math.cos(a), -.05, .02*(-1)**i])
        d = _unit(np.array([math.cos(a)*.75, .9, 0]))
        leaf(m, curve(q, q + d*(.62 if i % 2 else .52), (0, 0, .06)), .25, ("#6CC23A", "#4FAE38")[i % 2], "round", ruffle=.06, waves=4, fold=.15)
    tomato_slice(m, .3, .16, .14, .27, (-10, 0, 0))
    tomato_slice(m, .62, .06, .06, .22, (-10, 10, 0))
    cucumber_slice(m, -.12, .2, .16, .27, (-8, -6, 0))
    onion_ring(m, -.5, .1, .2, .2)


def tomato_slice(m, x, y, z, r, rot=(0, 0, 0), thick=.09):
    seeds = [(affinity.rotate(ell(0, .47, .13, .22), a, origin=(0, 0)), "#C8221A") for a in range(0, 360, 60)]
    seeds += [(affinity.rotate(ell(k*.05, .5, .03, .06), a, origin=(0, 0)), "#FFD27A") for a in range(0, 360, 60) for k in (-1, 1)]
    return cut_disc(m, x, y, z, r, "#DE3220", "#F4695A", thick, rot, seeds)


def onion_ring(m, x, y, z, r, rot=(90, 0, 0)):
    m.ring(x, y, z, r, r*.17, tint("#D86AA8"), rot)
    m.ring(x, y, z+.02, r*.8, r*.15, tint("#FBE6F2"), rot)


@emoji("🧆")
def falafel(c):
    m = Model(c, 0, -.16, 0, (26, 0, 0), 1.0)
    dish(m, .94, y=-.36)
    ruffle(m, .76, -.27, "#6CC23A", k=13, amp=.05, droop=0)
    mat = rich("#8A5426")

    def lump(x, y, z, r, k):
        clay(m, lambda P: np.linalg.norm(P, axis=-1) - r - .018*np.sin(16*P[..., 0]+k)*np.sin(16*P[..., 1]+k)*np.sin(16*P[..., 2]), (-r-.05,)*3, (r+.05,)*3, mat, .022, loc=(x, y, z))
    r = .235
    for i in range(7):
        a = 2*math.pi*i/7 + .2
        lump(.47*math.sin(a), -.06, .42*math.cos(a), r, i)
    lump(0, -.04, 0, r, 9)
    for i in range(3):
        a = 2*math.pi*i/3 + .5
        lump(.24*math.sin(a), .27, .22*math.cos(a), r, i+3)
    lump(0, .58, 0, r, 5)
    k = Model(c, .1, -.22, .86, (10, 12, 0), 1)
    k.slab(ell(0, 0, .24, .23), .16, mat, bevel=.06)
    ob = k.slab(ell(0, 0, .2, .19), .05, tint("#A9C84A"), z=.075)


@emoji("🥚")
def egg(c):
    m = Model(c, 0, -.06, 0, (10, 0, 0), 1.0)
    turned(m, [(.004, .94), (.24, .88), (.5, .6), (.68, .16), (.73, -.16), (.66, -.52), (.42, -.8), (.004, -.9)], tint("#F6E9DC", "#C9A48E", "#FFFFFF", "#A98570"))


@emoji("🍳")
def fried_egg(c):
    m = Model(c, -.16, .16, 0, (-20, -12, 0), 1.0)
    iron = tint("#3E4152", light="#7C8198")
    m.lathe([(.5, -.1), (.68, -.08), (.78, .1), (.78, .14), (.73, .14), (.64, -.0), (.004, -.02)], iron, rot=(90, 0, 0), bevel=.012)
    g = blob((-.42, .3), (-.1, .48), (.26, .42), (.5, .2), (.42, -.12), (.46, -.4), (.1, -.44), (-.2, -.36), (-.5, -.3), (-.46, .02))
    m.slab(g, .1, "white", z=.04, bevel=.045)
    m.ball(.0, .02, .08, (.24, .24, .16), rich("#FFB70F"))
    d = np.array([.71, -.71, 0])
    sweep(m, [d*.74+(0, 0, .1), d*.95+(0, 0, .16)], .07, "steel", flat=.6)
    sweep(m, [d*.95+(0, 0, .16), d*1.42+(0, 0, .26)], [.085, .11, .12], iron, flat=.6)


@emoji("🥘")
def paella(c):
    m = Model(c, 0, 0, 0, (-26, 0, 0), 1.0)
    iron = tint("#3E4152", light="#7C8198")
    for a in (128, -45):
        d = np.array([math.cos(R(a)), math.sin(R(a)), 0])
        m.ring(*(d*.82 + (0, 0, .1)), .2, .055, "steel", (90, 0, 0))
    m.lathe([(.6, -.16), (.8, -.1), (.87, .12), (.87, .16), (.8, .16), (.72, .02), (.004, .0)], iron, rot=(90, 0, 0), bevel=.012)
    m.slab(ell(0, 0, .74), .1, rich("#F59A1C"), z=.04, bevel=.04)
    g = rng(5)
    many(m, [((q*math.cos(a), q*math.sin(a), .09), (.06, .024, .024), frame((g.normal()*.2, g.normal()*.2, 1), g.uniform(0, 180))) for a, q in
             ((i*2.4, .7*math.sqrt((i+.5)/90)) for i in range(90))], rich("#FFC23A"), 8)
    for x, y, r in ((-.4, .34, 30), (.42, .1, -40), (.1, -.52, 10)):                 # shrimp
        t = arc(0, 0, .17, .15, 20, 290, 30)
        k = Model(c, x, y*.9, .16, (-26, 0, r), 1)
        sweep(k, np.c_[t, np.zeros(30)], lambda u: .085*(1-.55*u)*(1+.06*np.cos(u*40)), rich("#FF8A5C"), k=90)
        leaf(k, curve((.05, -.14, 0), (.24, -.2, .03)), .1, rich("#EE5A3A"), "drop", fold=.1)
    for x, y, r in ((.18, .5, 20), (-.5, -.2, 100)):
        k = Model(c, x, y*.9, .2, (-26, 0, r), 1)
        half = lambda s: ell(0, 0, s).intersection(poly((-1, 0), (1, 0), (1, 1), (-1, 1)))
        k.slab(half(.22), .1, rich("#FFD21E"), bevel=.03)
        k.slab(half(.18), .12, tint("#FFF6B8"), bevel=.02)
    for x, y, r in ((-.1, .06, 20), (.46, -.32, 70), (-.26, -.46, -30), (-.12, .56, -10), (.1, .22, 80)):
        k = Model(c, x, y*.9, .16, (-26, 0, r), 1)
        sweep(k, [(-.11, 0, 0), (.11, 0, 0)], .042, rich("#4FAE38"))
    many(m, [((x, y, .1), .05, None) for x, y in ((.28, -.12), (-.1, -.2), (-.6, .1), (.3, .32), (.62, .2), (-.38, .02), (.2, -.32), (-.24, .22))], rich("#E2331F"))


def chunks(m, y, r, items, seed=3, h=0.0):
    """Coarse stew pieces resting on a liquid: items are (colour, size, count)."""
    g = rng(seed)
    n = sum(k for *_, k in items)
    i = 0
    for col, s, k in items:
        for _ in range(k):
            a, q = i*2.4+.6, r*math.sqrt((i+.5)/n)
            m.box(q*math.sin(a), y+s*.12+h*(1-(q/r)**2), q*math.cos(a), s, s*.7, s*.85, rich(col), s*.2, (g.uniform(-25, 25), g.uniform(0, 90), g.uniform(-25, 25)))
            i += 1


@emoji("🍲")
def stew(c):
    m = Model(c, 0, -.12, 0, (26, 0, 0), 1.0)
    pot = tint("#D8DEEE", light="#FFFFFF")
    m.lathe([(.4, -.6), (.44, -.45)], pot, bevel=.015)
    inner = vessel(m, [(.02, -.52), (.46, -.5), (.72, -.3), (.8, .0), (.82, .16), (.9, .2)], .06, pot)
    for s in (-1, 1):
        sweep(m, spline([(s*.82, .14, -.16), (s*.97, .18, -.1), (s*.97, .18, .1), (s*.82, .14, .16)]), .055, pot)
    liquid(m, inner, 0, .08, rich("#F0A63C"))
    chunks(m, .08, .56, [("#F47A20", .26, 3), ("#FBE6A8", .26, 4), ("#B5602E", .28, 3)], h=.06)
    for x, z, t in ((-.3, .1, 30), (.12, .3, -40), (.28, -.12, 80)):
        leaf(m, curve((x-.14, .22, z), (x+.16, .26, z+.05), (0, .06, 0)), .13, "#4FAE38", up=(0, 1, .2), fold=.2)
    steam(m, (-.24, .08, .36), .42, .56, .045)


@emoji("🫕")
def fondue(c):
    m = Model(c, -.1, -.16, 0, (24, 0, 0), 1.0)
    red = rich("#D42A24")
    m.lathe([(.4, -.6), (.44, -.45)], red, bevel=.015)
    inner = vessel(m, [(.02, -.54), (.5, -.52), (.76, -.3), (.82, -.04), (.78, .2)], .07, red)
    liquid(m, inner, 0, .1, rich("#FFD85A"))
    sweep(m, curve((.7, -.06, .3), (1.06, .0, .52), (0, 0, .02)), [.09, .1, .12], red)
    for x, z, a, col in ((.12, .1, 26, "#F7D9A0"), (.34, -.08, 36, "#F7D9A0")):
        d = np.array([math.sin(R(a)), math.cos(R(a)), 0])
        p = np.array([x, .1, z])
        sweep(m, [p, p + d*.4], .024, "steel")
        sweep(m, [p + d*.38, p + d*.86], [.045, .06], rich("#D9803A"))
    m.box(-.3, .15, .18, .28, .2, .26, tint("#FBE3B0"), .05, (10, 30, 8))


@emoji("🥣")
def bowl_spoon(c):
    m = Model(c, 0, -.12, 0, (20, 0, 0), 1.0)
    bowl(m, .9, .74, "#5B93E6", y=-.5)
    spoon(m, (.0, -.2, .1), (.66, .92, -.25), .13)


def spoon(m, a, b, w=.2, mat=SILVER):
    """Spoon with its bowl at a and the handle's end at b."""
    a, b = np.array(a, float), np.array(b, float)
    d = b-a
    leaf(m, curve(a-d*.08, a+d*.3), w, mat, "round", fold=0, cup=.35, thick=.05)
    sweep(m, [a+d*.24, a+d*.6, b], [w*.28, w*.24, w*.48], mat, flat=.45)


@emoji("🥗")
def salad(c):
    m = Model(c, 0, -.16, 0, (38, 0, 0), 1.0)
    bowl(m, .92, .62, "#B9D4F4", y=-.5)
    g = rng(4)
    for ring_, k, y, l in ((.62, 11, .1, .44), (.38, 8, .24, .42), (.12, 5, .36, .36)):
        for i in range(k):
            a = 2*math.pi*(i+ring_)/k
            d = np.array([math.sin(a), 0, math.cos(a)])
            q = d*ring_*.75 + (0, y, 0)
            leaf(m, curve(q, q + d*l*.75 + (0, l*.4, 0), (0, .12, 0)), .25, ("#6CC23A", "#46A336", "#8AD04A")[(i+k) % 3], "round", up=_unit(np.array([0, 1, 0])-d*.3), ruffle=.06, waves=4, fold=.15)
    f = _unit(np.array([0, .8, .62]))
    for x, y, z, rr, kind in ((-.42, .42, .4, .26, "t"), (.4, .46, .36, .26, "t"), (.04, .34, .68, .25, "c"), (0, .62, .1, .25, "c"), (-.56, .42, -.12, .2, "o"), (.44, .5, -.2, .22, "c")):
        k = Model(c, 0, -.16, 0, (38, 0, 0), 1.0)
        if kind == "o":
            onion_ring(k, x, y+.05, z, rr, (30, 0, 10))
        else:
            (tomato_slice if kind == "t" else cucumber_slice)(k, x, y, z, rr, (-48+g.uniform(-8, 8), g.uniform(-12, 12), g.uniform(-20, 20)))


@emoji("🍿")
def popcorn(c):
    m = Model(c, 0, -.02, 0, (14, -26, 0), .97)
    from emojikit.kitchen import _object
    n = 8                                                    # striped box: vertical panels, flaring upwards
    red, white = rich("#E2332A"), tint("#F4F5FB")
    for side in range(4):
        for i in range(n-1):
            a, b = -1+2*i/(n-1), -1+2*(i+1)/(n-1)
            r0, r1, y0, y1, t = .46, .62, -.88, .26, .05
            z = lambda x, r: (x*r, r)
            top = y1 + .0
            P = [(a*r0, y0, r0), (b*r0, y0, r0), (b*r1, top, r1), ((a+b)/2*r1, top+.07, r1), (a*r1, top, r1)]
            P += [(x*(1-t), y, zz-t) for x, y, zz in P]
            c_, s_ = ((1, 0), (0, 1), (-1, 0), (0, -1))[side]
            V = [(x*c_+zz*s_, y, zz*c_-x*s_) for x, y, zz in P]
            F = [(0, 1, 2, 3, 4), (9, 8, 7, 6, 5)] + [(k, k+5, (k+1) % 5+5, (k+1) % 5) for k in range(5)]
            _object(m, V, F, (red, white)[i % 2], 40)
    m.lathe([(.5, -.8), (.58, .2)], tint("#F8E6B0"), bevel=0, n=4, rot=(0, 45, 0), scale=(1.2, 1, 1.2))
    kernel(m, .56, .28)


def kernel(m, r, y, n=58, seed=5):
    """Heap of popcorn: puffs of three or four lobes."""
    g = rng(seed)
    pale, gold = [], []
    for i in range(n):
        a, q = i*2.4, math.sqrt((i+.5)/n)
        c0 = np.array([r*q*math.cos(a), y + .5*(1-q**2) + g.uniform(-.03, .05), r*q*math.sin(a)])
        for _ in range(4):
            d = _unit(g.normal(size=3))
            pale.append((c0 + d*.07, g.uniform(.07, .1), None))
        gold.append((c0 + _unit(g.normal(size=3))*.1, .05, None))
    many(m, pale, tint("#FFF3C4", "#D9A53C", "#FFFFFF", "#B88428"), 12)
    many(m, gold, rich("#F5B52A"), 10)


@emoji("🧈")
def butter(c):
    m = Model(c, .0, -.02, 0, (28, -34, 0), .92)
    m.slab(rbox(-1.02, -.5, 1.02, .5, .12), .08, tint(CHINA), loc=(0, -.3, 0), rot=(-90, 0, 0), bevel=.035)
    m.slab(rbox(-.94, -.42, .94, .42, .1), .1, tint("#D5DDF0"), loc=(0, -.28, 0), rot=(-90, 0, 0), bevel=.035)
    b = tint("#FFD94A", light="#FFF0A0")
    m.box(.16, -.0, 0, 1.3, .5, .54, b, .045)
    m.box(-.68, -.17, .0, .15, .5, .54, b, .04, (0, 0, 72))


@emoji("🧂")
def salt(c):
    m = Model(c, 0, -.02, 0, (14, 0, 0), 1.0)
    g = glass("#DCE6F6", .02)
    oct_ = dict(n=8, rot=(0, 22.5, 0), smooth=20)
    p = [(.44, -.94), (.5, -.9), (.5, -.86), (.36, .3), (.34, .36)]
    m.lathe(p, g, bevel=.02, **oct_)
    m.lathe([(.42, -.84), (.4, -.62), (.385, -.18), (.004, -.16)], tint("#F6F7FC"), bevel=.01, **oct_)
    m.lathe([(.36, .3), (.38, .34), (.38, .42), (.35, .44)], "steel", bevel=.012)
    m.lathe([(.37, .44), (.4, .48), (.4, .6), (.36, .64), (.33, .82), (.22, .92), (.004, .95)], "steel", bevel=.015)
    for x, z in ((0, .14), (-.13, 0), (.13, 0), (0, -.12)):
        m.ball(x, .945-.0*x, z, (.035, .02, .035), "dark")


@emoji("🥫")
def can(c):
    m = Model(c, 0, 0, 0, (16, 0, 0), 1.0)
    m.lathe([(.58, -.88), (.62, -.86), (.62, -.8), (.59, -.78), (.59, .72), (.62, .74), (.62, .8), (.59, .82), (.55, .8), (.55, .74), (.004, .74)], "steel", bevel=.01)
    for r in (.44, .3):
        m.ring(0, .745, 0, r, .014, "steel")
    ob = m.lathe([(.59, -.7), (.605, -.69), (.605, .65), (.59, .66)], rich("#D92B26"), bevel=0, smooth=30)
    tom = blob((0, .17), (.18, .2), (.31, .04), (.28, -.16), (.12, -.29), (0, -.31), (-.12, -.29), (-.28, -.16), (-.31, .04), (-.18, .2))
    sepals = union(*[affinity.rotate(blob((0, 0), (.045, .06), (0, .19), (-.045, .06)), a, origin=(0, 0)) for a in (-115, -65, 0, 65, 115)])
    m.print(ob, [(union(ell(0, -.02, .44, .42), rbox(-.62, -.16, .62, .12, .01)), "#F6F1E6"), (tom, "#E8402A"), (ell(-.14, .03, .07, .05, 30), "#FF9A84"),
                 (affinity.translate(sepals, 0, .17), "#3E9A3A")])


# ================================================================ Asian food

NORI = tint("#1F3D2A", light="#4F7A5C")
RICE = tint("#F3F4FA", "#BCC4DE", "#FFFFFF", "#B0B8D4")


@emoji("🍱")
def bento(c):
    m = Model(c, 0, .02, 0, (-40, 0, 0), 1.0)
    red, black = rich("#D92A22"), tint("#2C2A36", light="#6A6880")
    m.slab(rbox(-.94, -.9, .94, .9, .08), .5, black, z=-.27, bevel=.05)
    m.slab(rbox(-.94, -.9, .94, .9, .08).difference(rbox(-.84, -.8, .84, .8, .05)), .14, red, z=.06, bevel=.04)
    for g in (rbox(-.03, -.8, .03, .8, .01), rbox(-.84, -.03, .84, .03, .01)):
        m.slab(g, .1, black, z=.03, bevel=.03)
    clay(m, lambda P: smax(roundbox(P, (.44, -.42, .0), (.36, .34, .16), .12), -9*np.ones(P.shape[:-1]), .01), (.02, -.82, -.2), (.86, -.02, .22), RICE, .03)
    grains(m, lambda g: (np.array([g.uniform(.14, .74), g.uniform(-.7, -.14), .15]), np.array([g.normal()*.1, g.normal()*.1, 1.])), 60, RICE)
    m.ball(.44, -.42, .2, .13, rich("#D92A22"))
    for i in range(3):                                       # salmon nigiri
        sweep(m, [(.2+i*.25, .16, .1), (.2+i*.25, .68, .1)], .11, RICE, flat=.7)
        ob = sweep(m, [(.2+i*.25, .1, .2), (.2+i*.25, .74, .2)], .12, rich("#FF7A3A"), flat=.6)
        m.print(ob, [(stroke([(.1+i*.25, y+.06), (.3+i*.25, y)], .03), "#FFC79A") for y in (.22, .36, .5, .64)])
    for i in range(3):                                       # rolled omelette
        m.box(-.64+i*.22, .56, .08, .19, .34, .26, rich("#FFC526"), .05)
    for x in (-.62, -.38, -.14):
        cut_disc(m, x+.0, .2, .12, .115, "#23382C", "#F4F5FB", .2, (0, 0, 0), [(ell(0, 0, .4), "#F0663A")])
    for x, y, r, col in ((-.66, -.24, .16, "#4FAE38"), (-.36, -.22, .17, "#3E9A3A"), (-.62, -.52, .18, "#3E9A3A"), (-.3, -.56, .15, "#4FAE38"), (-.14, -.36, .12, "#4FAE38")):
        clay(m, lambda P, r=r: np.linalg.norm(P, axis=-1) - r - .02*np.sin(24*P[..., 0])*np.sin(24*P[..., 1])*np.sin(24*P[..., 2]), (-r-.04,)*3, (r+.04,)*3, rich(col), .022, loc=(x, y, .08))
    many(m, [((x, y, .22), .085, None) for x, y in ((-.5, -.38), (-.2, -.68), (-.72, -.7))], rich("#E2331F"))


def nori_band(m, x0, y0, x1, y1, z, d=.06):
    m.slab(rbox(x0, y0, x1, y1, .03), d, NORI, z=z, bevel=.02)


@emoji("🍘")
def senbei(c):
    m = Model(c, 0, 0, 0, (-6, 14, 0), 1.0)
    g = blob(*[((.9+.018*math.sin(7*t))*math.cos(t), (.9+.018*math.sin(5*t))*math.sin(t)) for t in np.linspace(0, 2*np.pi, 40, endpoint=False)])
    ob = m.slab(g, .26, rich("#D98A35"), bevel=.1)
    m.print(ob, [(ell(x, y, r, r*.8, a), "#B9681F") for x, y, r, a in ((-.4, .5, .07, 0), (.1, .66, .05, 20), (.5, .42, .08, 40), (-.7, .1, .05, 0), (.72, .02, .05, 0), (-.05, .4, .05, 10), (-.68, -.36, .05, 0), (.7, -.4, .06, 0))])
    m.slab(rbox(-.5, -.95, .5, .02, .03), .36, NORI, bevel=.03)


@emoji("🍙")
def onigiri(c):
    m = Model(c, 0, .0, 0, (-4, 16, 0), 1.0)
    g = poly((0, 1.12), (-1.12, -.84), (1.12, -.84), r=.02).buffer(-.3).buffer(.3)
    g = affinity.translate(g, 0, -.05)
    m.slab(g, .5, RICE, bevel=.2)
    import shapely
    inner = g.buffer(-.1)

    def pick(q):
        while True:
            p = q.uniform(-1, 1, 2)
            if g.buffer(-.03).contains(shapely.Point(p)) and not rbox(-.36, -1, .36, -.2).contains(shapely.Point(p)):
                e = max(0, 1 - shapely.distance(g.boundary, shapely.Point(p))/.2)
                near = shapely.ops.nearest_points(g.boundary, shapely.Point(p))[0]
                d = np.array([near.x-p[0], near.y-p[1]])
                d = d/max(np.hypot(*d), 1e-6)
                a = math.asin(min(e, .98))
                return np.array([*p, .05+.2*math.cos(a)]), np.array([d[0]*math.sin(a), d[1]*math.sin(a), math.cos(a)])
    import shapely.ops
    grains(m, pick, 190, RICE, l=.2, r=.05)
    m.slab(rbox(-.42, -.93, .42, -.1, .03), .68, NORI, bevel=.03)


@emoji("🍚")
def rice(c):
    m = Model(c, 0, -.1, 0, (20, 0, 0), 1.0)
    bowl(m, .88, .82, CHINA, y=-.68)
    rice_mound(m, (0, .1, 0), (.8, .6, .8), 220)


def rice_mound(m, at, r, n, low=0.0, l=.19, th=.048, seed=2):
    m.ball(*at, tuple(k*.98 for k in r), RICE)
    grains(m, mound(at, r, low), n, RICE, l, th, seed)


@emoji("🍛")
def curry(c):
    m = Model(c, 0, .02, 0, (34, 0, 0), 1.0)
    dish(m, .96, y=-.3, lip=.18, well=.74)
    m.lathe([(.004, -.3), (.74, -.27), (.82, -.2), (.78, -.185), (.004, -.17)], rich("#8E4A16"), bevel=0)
    rice_mound(m, (-.3, -.2, -.12), (.46, .42, .42), 90, l=.16)
    g = rng(6)
    for x, z, s, col in ((.34, -.3, .22, "#F5730F"), (.6, .02, .2, "#F5730F"), (.32, .16, .24, "#F2C868"), (.12, .5, .22, "#F5730F"), (.5, .38, .2, "#F2C868"), (.56, -.24, .15, "#E2331F"), (-.2, .52, .2, "#F2C868")):
        m.box(x, -.12, z, s, s*.7, s*.9, rich(col), .045, (g.uniform(-15, 15), g.uniform(0, 90), g.uniform(-15, 15)))
    many(m, [((x, -.12, z), .06, None) for x, z in ((.18, .3), (-.04, .6), (.4, -.06), (.36, .58), (-.44, .44), (.7, .2))], rich("#6CC23A"))


def chopsticks(m, a, b, gap=.12, mat="#C4392C", r=.035, tip=None):
    a, b = np.array(a, float), np.array(b, float)
    d = _unit(b-a)
    s = np.array([-d[1], d[0], 0])
    for k in (-1, 1):
        sweep(m, [a + s*k*gap*.4, b + s*k*gap], [r*.7, r*1.25], rich(mat), n=20)
        if tip:
            sweep(m, [a + s*k*gap*.4 + (b-a)*.7, a + s*k*gap*.4 + (b-a)*.7], r, tint(tip))


def strands(m, r, y, mat, n=26, th=.035, seed=1, dome=.0, squash=1.0):
    """Nest of noodles seen from above."""
    g = rng(seed)
    for i in range(n):
        q = r*math.sqrt(g.uniform(.05, 1))
        a0, da = g.uniform(0, 360), g.uniform(80, 200)
        cx, cz = g.uniform(-.2, .2)*r, g.uniform(-.2, .2)*r
        t = np.radians(np.linspace(a0, a0+da, 26))
        rr = q*(1 + .12*np.sin(3*t+i))
        x, z = cx*(1-q/r)+rr*np.cos(t), cz*(1-q/r)+rr*np.sin(t)
        h = y + dome*np.maximum(0, 1-(x*x+z*z)/r**2) + .03*np.sin(4*t+i*2)
        sweep(m, np.c_[x, h, z*squash], th, mat, n=12, k=34)


@emoji("🍜")
def ramen(c):
    m = Model(c, 0, -.22, 0, (28, 0, 0), 1.0)
    inner = bowl(m, .9, .74, CHINA, y=-.56)
    band = rich("#D92A22")
    p = [(.02, -.56), (.36, -.54), (.65, -.34), (.846, -.057), (.9, .18)]
    q = np.array([(r, y) for r, y in spline(p, n=12) if -.1 < y < .1])
    m.lathe(np.r_[q + (.012, 0), (q - (.03, 0))[::-1]], band, bevel=0, smooth=40)
    out = []
    for i in range(24):
        a = 15*i
        pt, n = on(p, a, .0)
        out.append((pt + n*.014, (.055, .035, .012), frame(n)))
    many(m, out, "white")
    liquid(m, inner, -.1, .08, rich("#F0922A"))
    noodle = rich("#FFD964")
    strands(m, .62, .09, noodle, 26, .036)
    for i, x in enumerate((-.1, -.03, .04, .11, .0)):
        sweep(m, spline([(x*1.6, .1, .08+.03*i), (x*1.2+.1, .5, .05), (x+.2, .92, 0), (x+.23, 1.2, -.04*i)]), .036, noodle, n=12)
    k = Model(c, 0, 0, .55)
    chopsticks(k, (.06, .8, 0), (1.02, .86, .1), .075, r=.034)
    e = Model(c, -.46, -.02, .5, (-50, 14, 0), 1)
    e.slab(ell(0, 0, .24, .2), .12, "white", bevel=.05)
    e.ball(0, 0, .05, (.12, .11, .06), rich("#FF9F1C"))
    n = Model(c, .5, -.02, .45, (-52, -10, 0), 1)
    naruto(n, .2, .1)
    for x, z in ((-.12, .5), (.1, .44), (.3, .56), (.0, .62)):
        m.ring(x, .15, z, .05, .022, rich("#5DB53A"), (10, 0, 12))
    m.slab(rbox(-.2, -.1, .2, .5, .02), .05, NORI, loc=(-.44, .24, -.5), rot=(-10, 20, 6), bevel=.015)


def naruto(m, r, thick):
    t = np.linspace(0, 2*np.pi, 241)
    k = 1 - .07*np.abs(np.sin(t*7))**1.0
    g = Polygon(np.c_[r*(.94+.08*np.abs(np.cos(t*6.5)))*np.cos(t), r*(.94+.08*np.abs(np.cos(t*6.5)))*np.sin(t)]).buffer(0)
    ob = m.slab(g.buffer(-r*.02).buffer(r*.02), thick, tint("#F6F3F2"), bevel=thick*.3)
    a = np.linspace(R(-50), R(560), 90)
    q = np.interp(a, [a[0], a[-1]], [.62, .06])*r
    m.print(ob, [(stroke(np.c_[q*np.cos(a), q*np.sin(a)], .13*r, .45), "#F0587A")])
    return ob


@emoji("🍥")
def narutomaki(c):
    naruto(Model(c, 0, 0, 0, (-10, 16, 0), 1.0), .93, .34)


def fork(m, a, b, w=.2, mat=SILVER, tines=4):
    """Fork with its tines' tips at a, handle end at b."""
    L = float(np.linalg.norm(np.array(b, float)-np.array(a, float)))
    k = Model(m.c)
    k.root.parent = m.root
    k.root.location = a
    d = _unit(np.array(b, float)-np.array(a, float))
    x = _unit(np.cross(d, (0, 0, 1)))
    k.root.rotation_mode = "QUATERNION"
    from mathutils import Matrix
    k.root.rotation_quaternion = Matrix(np.c_[x, d, np.cross(x, d)].tolist()).to_quaternion()
    k.root.scale = (1, 1, 1)
    h = w*2.2
    tw = w*2/(tines*1.9-.9)
    g = [capsule((-w+tw/2+i*(2*w-tw)/(tines-1), tw/2), (-w+tw/2+i*(2*w-tw)/(tines-1), h), tw/2) for i in range(tines)]
    head = blob((-w, h-w*.1), (w, h-w*.1), (w, h+w*.45), (w*.5, h+w*1.1), (w*.2, h+w*1.6), (-w*.2, h+w*1.6), (-w*.5, h+w*1.1), (-w, h+w*.45))
    k.slab(union(*g, head), w*.3, mat, bevel=w*.13)
    sweep(k, [(0, h+w*1.2, 0), (0, L*.6, 0), (0, L, 0)], [w*.22, w*.26, w*.42], mat, flat=.5)
    return k


@emoji("🍝")
def spaghetti(c):
    m = Model(c, 0, -.2, 0, (36, 0, 0), 1.0)
    dish(m, .96, y=-.24, lip=.14, well=.66)
    noodle = rich("#FFD566")
    m.ball(0, -.2, 0, (.62, .24, .6), noodle)
    strands(m, .66, -.12, noodle, 34, .042, dome=.2)
    sauce = rich("#D4260F")

    def f(P):
        a = np.arctan2(P[..., 2], P[..., 0])
        q = P*(1, 1.4, 1)
        return (ellipsoid(P, (0, .08, .02), (.44, .17, .42))) + .05*np.sin(3*a+1)*np.hypot(P[..., 0], P[..., 2]) + .012*np.sin(17*P[..., 0])*np.sin(17*P[..., 2])
    clay(m, f, (-.62, -.12, -.6), (.62, .36, .62), sauce, .02)
    for x, z in ((-.16, .05), (.2, .12), (.02, -.18)):
        m.ball(x, .24, z, .13, rich("#8A4220"))
    leaf(m, curve((.0, .3, .22), (.26, .4, .3), (0, .06, 0)), .1, "#4FAE38", up=(0, 1, .2))
    k = Model(c, 0, 0, .7)
    for i, x in enumerate((-.12, -.04, .04, .12)):
        sweep(k, spline([(x*1.7-.06, .0, -.1), (x*1.1, .3, 0), (x, .62, .04), (x*.9, .74, .0)]), .038, noodle, n=12)
    sweep(k, spline([(-.18, .62, .05), (.0, .52, .1), (.18, .64, .05), (.0, .74, .1), (-.18, .62, .05)]), .05, noodle, n=12)
    fork(k, (-.26, .72, .02), (.98, .82, .1), .13)


@emoji("🍠")
def sweet_potato(c):
    m = Model(c)
    p = spline([(-.38, .52, .1), (-.08, .16, 0), (.3, -.34, 0), (.72, -.8, 0)], n=12)
    ob = sweep(m, p, [.5, .53, .45, .28, .09], rich("#B23A66"), n=64, ends=(0, 1), up=(0, 0, 1), section=lambda u, a: 1+.02*np.sin(3*a+7*u))
    k = Model(c, -.39, .53, .1)
    k.root.rotation_mode = "QUATERNION"
    k.root.rotation_quaternion = Vector(_unit(np.array([-.5, .62, .5]))).to_track_quat("Z", "Y")
    k.slab(ell(0, 0, .53, .5), .16, rich("#B23A66"), z=-.02, bevel=.03)
    k.slab(ell(0, 0, .48, .45), .1, rich("#FFC42E"), z=.05, bevel=.03)
    g = rng(3)
    many(m, [((x, y, z), (.05, .012, .02), frame((0, 0, 1), -40)) for x, y, z in ((-.06, .3, .5), (.22, .0, .47), (.1, -.24, .46), (.42, -.4, .3), (.5, -.62, .2))], rich("#8A2348"))


def skewer(m, a, b, r=.045):
    return sweep(m, [a, b], [r, r*.8], rich("#D9A050"), n=20)


@emoji("🍢")
def oden(c):
    m = Model(c, 0, 0, 0, (0, 0, 45), 1.0)
    skewer(m, (0, .6, 0), (0, -1.28, 0), .06)
    m.slab(poly((0, .28), (-.42, 1.0), (.42, 1.0), r=.05), .3, tint("#8F8CA0"), bevel=.07)
    m.ball(0, .02, 0, .34, rich("#D08A3C"))
    m.lathe([(.2, -.42), (.22, -.4), (.22, .4), (.2, .42)], tint("#F8E8C4"), loc=(0, -.55, 0), rot=(0, 0, 90), bevel=.03)


@emoji("🍡")
def dango(c):
    m = Model(c, 0, 0, 0, (0, 0, 40), 1.0)
    skewer(m, (0, 1.2, 0), (0, -1.28, 0), .055)
    for y, col in ((.68, "#F58CA8"), (.07, "#FBEFD2"), (-.54, "#8CC850")):
        m.ball(0, y, 0, (.345, .325, .345), rich(col))


@emoji("🍣")
def sushi(c):
    for y, col, stripe, z in ((.4, "#FF7A28", "#FFC79A", -.3), (-.34, "#E2324A", "#F9A3AC", .2)):
        m = Model(c, .0, y-.08, z, (24, -20, -8), .98)
        clay(m, lambda P: roundbox(P, (0, -.1, 0), (.72, .19, .3), .16), (-.8, -.36, -.36), (.8, .14, .36), RICE, .03)
        g = rng(3)

        def pick(q):
            a = q.uniform(-1.0, 1.6)
            return np.array([q.uniform(-.66, .66), -.1+.15*math.sin(a) - .0, .15+.15*math.cos(a)]), np.array([0, math.sin(a), math.cos(a)])
        grains(m, pick, 46, RICE, .19, .05)
        x = np.linspace(-.9, .88, 40)
        ob = sweep(m, np.c_[x, .16-.2*(x/.9)**2, 0*x+.02], lambda u: .36+.03*np.sin(np.pi*u), rich(col), flat=.34, up=(0, 1, 0), n=48)
        m.print(ob, [(stroke([(a-.12, .26), (a+.02, .1), (a+.0, -.16)], .035, .3), stripe) for a in np.arange(-.72, .9, .24)])


@emoji("🍤")
def shrimp(c):
    m = Model(c, -.05, 0, 0, s=.95)
    g = rng(5)
    t = arc(.16, .0, .5, .56, 118, -128, 60)
    p = np.c_[t, np.zeros(60)]

    def bumps(u, a):
        return 1 + .05*np.sin(5*a+17*u) + .05*np.sin(3*a-29*u) + .03*np.sin(11*a+40*u)
    sweep(m, p, [.26, .37, .4, .37, .26, .16], rich("#EDA23E"), n=60, k=160, section=bumps)
    crumbs = []
    for i in range(46):
        u = g.uniform(.03, .95)
        q = p[int(u*59)]
        T = _unit(p[min(59, int(u*59)+1)]-p[max(0, int(u*59)-1)])
        a = R(g.uniform(-85, 85))
        n = np.cross(T, (0, 0, 1))*math.sin(a) + np.array([0, 0, math.cos(a)])
        crumbs.append((q + n*np.interp(u, np.linspace(0, 1, 6), [.26, .37, .4, .37, .26, .16]), g.uniform(.03, .055), None))
    many(m, crumbs, rich("#FFC25E"), 8)
    red = rich("#E8442E")
    sweep(m, spline([(-.02, -.5, 0), (-.26, -.44, 0), (-.46, -.24, 0)]), [.17, .15, .1], red)
    for a, l in ((-24, .92), (8, .86)):
        q = np.array([-.42, -.28, 0])
        d = np.array([math.sin(R(a)), math.cos(R(a)), 0])
        leaf(m, curve(q, q+d*l, (-.06, 0, .04)), .16, red, "drop", fold=.25, thick=.08)


@emoji("🥮")
@placed(0, 0.03, 0.97)
def mooncake(c):
    m = Model(c, 0, -.02, 0, (36, 0, 0), 1.0)
    crust = rich("#CC7420")
    n = 12
    g = union(*[ell(.76*math.cos(2*math.pi*i/n), .76*math.sin(2*math.pi*i/n), .2) for i in range(n)], ell(0, 0, .8))
    m.slab(g, .72, crust, rot=(-90, 0, 0), loc=(0, -.26, 0), bevel=.08)
    top = lambda q, h=.06: m.slab(q, h, rich("#DE8C30"), rot=(-90, 0, 0), loc=(0, .11, 0), bevel=.025)
    top(ell(0, 0, .82).difference(ell(0, 0, .74)))
    top(ell(0, 0, .13), .08)
    for i in range(8):
        a = 45*i
        pet = affinity.rotate(blob((0, .19), (.12, .36), (.13, .5), (0, .64), (-.13, .5), (-.12, .36)), a, origin=(0, 0))
        hole = affinity.rotate(ell(0, .44, .05, .1), a, origin=(0, 0))
        top(pet.difference(hole))


@emoji("🥟")
def dumpling(c):
    m = Model(c, -.02, -.02, 0, (0, 0, -34), 1.0)
    dough = rich("#EBC287", .4)

    pleats = []
    for a in np.linspace(14, 166, 7):                        # folds fanning out from the belly to a scalloped edge
        d = np.array([math.cos(R(a)), math.sin(R(a)), 0])
        pleats.append((np.array([0, -.3, .1])+d*.24, np.array([0, -.3, 0])+d*(.74, .86, 0)))

    def f(P):
        Q = P*(1, 1, 1.35)
        d = ellipsoid(P, (0, -.27, 0), (.95, .4, .42))
        fan = 9.
        for p0, p1 in pleats:
            fan = smin(fan, capsule3(Q, p0, p1, .13, .205), .035)
        return smin(d, fan, .16)
    clay(m, f, (-1.05, -.75, -.5), (1.05, .85, .5), dough, .02)


@emoji("🥠")
def fortune(c):
    m = Model(c, .02, .02, 0, (0, 0, 0), 1.0)
    fold = spline([(-.04, .14, 0), (.24, -.02, 0), (.52, .1, 0), (.8, .34, 0)], n=6)

    def f(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        top = ellipsoid(P, (.0, .3, -.06), (.86, .56, .46))
        low = ellipsoid(P, (.02, -.22, .06), (.84, .68, .56))
        d = smin(top, low, .05)
        a = np.arctan2(y-.12, -(x+.0))                       # the mouth between the two folded halves, open to the left
        r_ = np.hypot(x, y-.12)
        mouth = r_*np.sin(np.abs(a-.12)-.36)
        mouth = np.where(np.abs(a-.12) > 1.6, r_, mouth)
        d = smax(d, -mouth, .06)
        crease = 9.
        for p0, p1 in zip(fold, fold[1:]):
            crease = np.minimum(crease, capsule3(P*(1, 1, 0), p0*(1, 1, 0), p1*(1, 1, 0), .012))
        return d + .07*np.exp(-(crease/.055)**2)*np.clip(z*4, 0, 1)
    clay(m, f, (-.95, -.98, -.6), (.95, .92, .7), rich("#D9983F"), .022)
    slip = m.slab(rbox(-.52, -.13, .52, .13, .01), .03, "white", loc=(-.44, .16, -.05), rot=(0, 0, 8), bevel=.01)
    m.print(slip, [(rbox(-.46, .03, .3, .065, .005), "#E8442E"), (rbox(-.46, -.06, .1, -.025, .005), "#E8442E")])


@emoji("🥡")
def takeout(c):
    m = Model(c, -.02, -.09, 0, (20, -28, 0), .96)
    from emojikit.kitchen import _object
    white, inside = tint("#EEF1FA"), tint("#D5DCEE")
    r0, r1, y0, y1 = .46, .66, -.8, .34
    V = [(x*r0, y0, z*r0) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))] + [(x*r1, y1, z*r1) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
    V += [(x*(r1-.05), y1, z*(r1-.05)) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))] + [(x*(r0+.02), y1-.5, z*(r0+.02)) for x, z in ((-1, 1), (1, 1), (1, -1), (-1, -1))]
    F = [(3, 2, 1, 0)] + [(i, (i+1) % 4, (i+1) % 4+4, i+4) for i in range(4)] + [(i+4, (i+1) % 4+4, (i+1) % 4+8, i+8) for i in range(4)] \
        + [(i+8, (i+1) % 4+8, (i+1) % 4+12, i+12) for i in range(4)] + [(12, 13, 14, 15)]
    ob = _object(m, V, F, white, 30, bevel=.02)
    flap = poly((-.64, 0), (.64, 0), (.46, .42), (-.46, .42), r=.05)
    side = poly((-.64, 0), (.64, 0), (.5, .3), (-.5, .3), r=.05)
    for g, loc, rot in ((side, (0, y1, .64), (38, 0, 0)), (flap, (0, y1, -.64), (-26, 0, 0)), (side, (.64, y1, 0), (0, 90, -46)), (side, (-.64, y1, 0), (0, 90, 46))):
        m.slab(g, .04, white, loc=loc, rot=rot, bevel=.015)
    pag = union(*[poly((-w, y), (w, y), (w*.62, y+.1), (-w*.62, y+.1)) for w, y in ((.3, -.34), (.25, -.18), (.2, -.02), (.15, .12))],
                *[rbox(-w, y, w, y+.1, .005) for w, y in ((.16, -.45), (.13, -.26), (.1, -.1), (.07, .05))], rbox(-.24, -.52, .24, -.46, .005), poly((-.03, .2), (.03, .2), (0, .32)))
    m.slab(affinity.scale(pag, 1.05, 1.05, origin=(0, 0)), .03, rich("#D92A3A"), loc=(0, -.12, .572), rot=(10, 0, 0), bevel=.01)


# ================================================================ sweets

CHOC = "#6B3A1E"
SPRINKLES = ("#EE3340", "#FFD21E", "#3D8FE6", "#5DB53A", "#FF8CB4", "#FFFFFF")


def swirl(m, y0, r0, y1, turns=3.0, mat="white", th=.2, tip=.03):
    """Soft-serve: a rope winding up into a point."""
    t = np.linspace(0, 1, 160)
    a = 2*np.pi*turns*t
    rr = (r0*(1-t)**.85)
    p = np.c_[rr*np.sin(a), y0 + (y1-y0)*t**.95, rr*np.cos(a)]
    m.lathe([(r0, y0-.02), (r0*.85, y0+(y1-y0)*.3), (r0*.3, y0+(y1-y0)*.72), (.02, y1-.1)], mat, bevel=0)
    return sweep(m, p, lambda u: th*(1-u)**.6+tip, mat, n=28, k=260, up=(0, 1, 0))


def cone(m, top=-.2, bottom=-1.0, r=.42):
    """Flat-bottomed wafer cone."""
    w = rich("#EBAA4E")

    def f(v):
        a = np.arctan2(v[:, 0], v[:, 2])
        return v
    m.lathe([(r*.5, bottom), (r*.72, top-.24), (r*.95, top-.2), (r, top), (r*.85, top+.01), (.004, top+.01)], w, bevel=.02)
    for i in range(12):
        a = 2*math.pi*i/12
        d = np.array([math.sin(a), 0, math.cos(a)])
        sweep(m, [d*r*.5+(0, bottom+.02, 0), d*r*.71+(0, top-.25, 0)], .022, w, n=8, k=8)
        sweep(m, [d*r*.955+(0, top-.19, 0), d*r+(0, top-.01, 0)], .022, w, n=8, k=8)
    for y in np.linspace(bottom+.02, top-.27, 4):
        m.ring(0, y, 0, r*np.interp(y, [bottom, top-.24], [.5, .72]), .022, w)


@emoji("🍦")
def soft_serve(c):
    m = Model(c, 0, .02, 0, (12, 0, 0), 1.0)
    cone(m)
    swirl(m, -.06, .34, .98, 3.0, tint("#FFF6E0", "#D9B98C", "#FFFFFF", "#B08C5C"), .21)


def coupe(m, mat=CHINA):
    """Footed dessert glass; contents sit at y = .1. Returns the inner profile."""
    mat = tint(mat) if mat.startswith("#") else mat
    m.lathe([(.44, -.98), (.46, -.95), (.4, -.9), (.12, -.84), (.09, -.74), (.12, -.62), (.004, -.6)], mat, bevel=.01, smooth=60)
    return vessel(m, [(.1, -.64), (.36, -.56), (.62, -.34), (.78, -.02), (.84, .12)], .05, mat)


@emoji("🍧")
@placed(0, 0.03, 0.95)
def shaved_ice(c):
    m = Model(c, 0, 0, 0, (16, 0, 0), 1.0)
    coupe(m, "#CFE0F8")

    def f(P):
        return ellipsoid(P, (0, .08, 0), (.72, .72, .72)) + .012*np.sin(23*P[..., 0]+1)*np.sin(23*P[..., 1])*np.sin(23*P[..., 2]+2)
    ob = clay(m, f, (-.8, -.05, -.8), (.8, .88, .8), "white", .024)
    im = picture(lambda X, Y: (.95, .2+.0*X, .36, np.clip((Y-.22+.09*np.sin(9*X)+.05*np.sin(17*X+1))*4, 0, 1)*.88), -.8, -.1, .8, .9)
    m.print(ob, [im])
    sweep(m, [(.3, .3, .3), (.72, .98, .1)], .07, rich("#3D7FE0"), flat=.35)


def scoop(m, p, r, mat, seed=1):
    """Ice-cream ball with its ragged skirt."""
    x, y, z = p

    def f(P):
        a = np.arctan2(P[..., 0], P[..., 2])
        d = np.linalg.norm(P, axis=-1) - r - .012*np.sin(19*P[..., 0]+seed)*np.sin(21*P[..., 1]+seed)*np.sin(18*P[..., 2])
        rr = np.hypot(P[..., 0], P[..., 2])
        k = .06+.018*np.sin(9*a+seed)+.012*np.sin(5*a)
        skirt = np.hypot(rr-r*.93, (P[..., 1]+r*.42))-k
        d = smin(d, skirt, .05)
        return smax(d, -P[..., 1]-r*.6, .02)
    return clay(m, f, (-r*1.25,)*3, (r*1.25,)*3, mat, r*.045, loc=p)


@emoji("🍨")
def ice_cream(c):
    m = Model(c, 0, -.03, 0, (16, 0, 0), .95)
    coupe(m, "#CFE0F8")
    waf = rich("#D98A35")
    for x, t in ((.42, -24), (.56, -32)):
        d = np.array([math.sin(R(-t)), math.cos(R(-t)), 0])
        q = np.array([x-.06, .3, -.2])
        sweep(m, [q, q+d*.62], .075, waf)
    scoop(m, (-.3, .24, .12), .38, rich("#F58CA8"), 2)
    scoop(m, (.32, .24, .16), .38, rich(CHOC), 4)
    scoop(m, (.0, .54, -.05), .4, tint("#FFF0C0"), 1)
    m.ball(0, .98, -.02, .11, rich("#D4162E"))


@emoji("🍩")
def donut(c):
    m = Model(c, 0, .0, 0, (60, 0, -8), 1.0)
    sweep_ring(m, .6, .335, rich("#DE9438"), flat=.8, y=-.05)

    def f(P):
        a = np.arctan2(P[..., 0], P[..., 2])
        rr = np.hypot(P[..., 0], P[..., 2])
        d = np.hypot(rr-.6, (P[..., 1]+.05)/.8) - .36
        edge = .06 + .05*np.sin(7*a) + .035*np.sin(11*a+1)
        edge = np.where(rr < .6, .0+.03*np.sin(6*a), edge)
        return smax(d, edge-P[..., 1], .05)
    clay(m, f, (-1, -.15, -1), (1, .4, 1), rich("#75401F"), .02)
    g, out = rng(3), {k: [] for k in SPRINKLES}
    for i in range(46):
        a, b = i*2.4, R(38 + 110*((i*.755) % 1))
        n = np.array([math.cos(b)*math.sin(a), math.sin(b), math.cos(b)*math.cos(a)])
        q = np.array([.6*math.sin(a), -.05, .6*math.cos(a)]) + n*(.365, .292, .365)
        out[SPRINKLES[i % 6]].append((q, (.065, .024, .024), frame(n, g.uniform(0, 180))))
    for k, v in out.items():
        many(m, v, rich(k), 10)


@emoji("🍪")
def cookie(c):
    m = Model(c, 0, 0, 0, (-14, 14, 0), .97)

    def f(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        a, r = np.arctan2(y, x), np.hypot(x, y)
        rr = .9 + .018*np.sin(5*a) + .014*np.sin(9*a+1)
        d = ellipsoid(P*(.9/rr)[..., None], (0, 0, 0), (.92, .92, .26))
        return smax(d, -z-.1, .05) + .009*np.sin(13*x+1)*np.sin(12*y) + .006*np.sin(25*x)*np.sin(27*y+2)
    clay(m, f, (-1, -1, -.2), (1, 1, .34), rich("#D08A42"), .022)
    choc = rich("#4A2614")
    g = rng(5)
    for x, y, s in ((-.4, .46, .2), (.32, .54, .19), (-.02, .12, .2), (-.58, -.14, .19), (.52, .02, .19), (.22, -.38, .2), (-.24, -.56, .19), (.56, -.5, .13), (-.74, .24, .1), (.02, .78, .1)):
        z = .25*math.sqrt(max(0, 1-(x*x+y*y)/.85))
        m.lathe([(s*.72, 0), (s*.66, s*.25), (s*.32, s*.62), (.01, s*.75)], choc, loc=(x, y, z-.02), rot=(90+g.uniform(-14, 14), g.uniform(-14, 14), 0), bevel=0, smooth=120)


@emoji("🍰")
def shortcake(c):
    m = Model(c, .0, -.1, 0, (26, -20, 0), .96)
    tri = poly((-1.0, .02), (.72, -.62), (.86, .0), (.72, .62), r=.05)
    layer = lambda g, y0, y1, mat, b=.03: m.slab(g, y1-y0, mat, loc=(0, (y0+y1)/2, 0), rot=(-90, 0, 0), bevel=b)
    cream, sponge = tint("#FFF9EE", "#C9B8B0", "#FFFFFF", "#A08C88"), rich("#F7BE48")
    layer(tri.buffer(-.02), -.62, -.3, sponge)
    layer(tri, -.32, -.12, cream)
    layer(tri.buffer(-.02), -.14, .16, sponge)
    layer(tri.buffer(.015), .12, .34, cream, .05)
    back = poly((.62, -.7), (.9, -.7), (.98, 0), (.9, .7), (.62, .7), r=.05).intersection(tri.buffer(.05))
    layer(back, -.62, .3, cream, .05)
    out = []
    for t in np.linspace(.12, .92, 6):                       # strawberry slices in the middle cream
        x, z = -1.0+1.72*t, .02+.6*t
        out.append(((x, -.22, z), (.1, .07, .05), None))
    many(m, out, rich("#E8323E"), 14)
    for x, z in ((.5, -.36), (.62, .0), (.5, .36)):
        m.ball(x, .36, z, (.17, .1, .17), cream)
        m.ball(x, .44, z, (.09, .09, .09), cream)
    k = Model(c, .02, -.1, 0, (26, -20, 0), .96)
    turned(k, [(.004, .36), (.2, .36), (.25, .5), (.18, .7), (.06, .86), (.004, .88)], rich("#DC1F2C"), loc=(.0, 0, 0))
    seeds = []
    for i in range(16):
        q, n = on([(.004, .36), (.2, .36), (.25, .5), (.18, .7), (.06, .86), (.004, .88)], i*137.5, .44+.34*((i*.618) % 1))
        seeds.append((q, (.014, .024, .012), frame(n)))
    many(k, seeds, tint("#FFDD7A"), 8)


@emoji("🧁")
def cupcake(c):
    m = Model(c, 0, 0, 0, (14, 0, 0), 1.0)
    turned(m, [(.42, -.95), (.5, -.6), (.58, -.3), (.64, -.12), (.6, -.1), (.5, -.12)], rich("#FFB92E"), lobes=36, depth=.09, sharp=1, n=288, raw=True, smooth=60)
    m.lathe([(.4, -.94), (.58, -.1), (.62, -.02), (.5, .04), (.004, .06)], rich("#C9853A"), bevel=.02)
    swirl(m, .06, .4, .94, 2.8, tint("#FF9EBE", light="#FFD6E4"), .22, .03)
    g, out = rng(8), {k: [] for k in SPRINKLES}
    for i in range(40):
        a, t = R(-80+160*((i*.618) % 1)), (i+.5)/40
        r = .60*(1-t)**.8+.03
        n = _unit(np.array([math.sin(a), .45, math.cos(a)]))
        out[SPRINKLES[i % 6]].append(((r*math.sin(a), -.02+.9*t, r*math.cos(a)), (.05, .021, .021), frame(n, g.uniform(0, 180))))
    for k, v in out.items():
        many(m, v, rich(k), 10)


@emoji("🥧")
def pie(c):
    m = Model(c, 0, -.12, 0, (28, 0, 0), 1.0)
    m.lathe([(.55, -.62), (.6, -.6), (.84, -.1), (.88, -.08), (.8, -.06)], "steel", bevel=.012)
    crust = rich("#D98A32")

    def f(P):
        a, r = np.arctan2(P[..., 0], P[..., 2]), np.hypot(P[..., 0], P[..., 2])
        d = ellipsoid(P, (0, -.06, 0), (.84, .42, .84))
        d = smax(d, -.06-P[..., 1], .02)
        rim = np.hypot(r-.84, (P[..., 1]+.03)*1.1) - .1 - .022*np.sin(26*a)
        d = smin(d, rim, .06)
        for k in range(5):
            t = 2*np.pi*k/5
            u = P[..., 0]*math.sin(t) + P[..., 2]*math.cos(t)
            v = P[..., 0]*math.cos(t) - P[..., 2]*math.sin(t)
            s = np.hypot(np.maximum(np.abs(u-.36)-.15, 0), v) - .028
            d = smax(d, -np.maximum(s, .26-P[..., 1]), .04)
        return d
    clay(m, f, (-1, -.2, -1), (1, .42, 1), crust, .02)
    steam(m, (-.2, .08, .34), .44, .5, .045)


@emoji("🍫")
def chocolate(c):
    m = Model(c, 0, 0, 0, (-14, 16, 40), .92)
    choc = rich(CHOC)
    m.slab(rbox(-.5, -.3, .5, 1.02, .04), .14, choc, bevel=.03)
    for i in range(2):
        for j in range(3):
            x, y = -.25+i*.49, .8-j*.4
            m.slab(poly((x-.2, y-.16), (x+.2, y-.16), (x+.2, y+.16), (x-.2, y+.16), r=.02), .1, choc, z=.09, bevel=.045)
    m.slab(rbox(-.56, -1.02, .56, -.02, .03), .24, rich("#DE2A2A"), z=.02, bevel=.04)
    m.slab(rbox(-.36, -.82, .36, -.32, .03), .03, rich("#FFC93A"), z=.145, bevel=.012)
    u, v = np.meshgrid(np.linspace(-1, 1, 120), np.linspace(0, 1, 9), indexing="ij")
    P = np.dstack([u*.58, -.06+v*(.18+.06*np.sin(u*23)+.03*np.sin(u*41)), .17+.03*np.sin(u*30+v*3)-.05*v])
    sheet(m, P, .03, "steel", smooth=40)


@emoji("🍬")
def candy(c):
    m = Model(c, 0, 0, 0, (0, 0, -34), .94)
    pink, wrap = rich("#F0468C"), tint("#FF9CC4", light="#FFE0EE")
    ob = m.ball(0, 0, 0, (.5, .46, .46), pink)
    st = []
    for x in np.arange(-.6, .7, .3):
        st.append((stroke([(x-.1, -.5), (x+.05, -.15), (x-.02, .2), (x+.12, .5)], .11), "#FFF1F7"))
    m.print(ob, st)
    for s in (-1, 1):
        u, v = np.meshgrid(np.linspace(0, 1, 26), np.linspace(-1, 1, 61), indexing="ij")
        w = .07 + .36*u**1.1
        X = s*(.44 + .58*u + .05*u*np.cos(v*16))
        P = np.dstack([X, v*w, .13*u*np.sin(v*16+1)])
        sheet(m, P if s > 0 else P[:, ::-1], .035, wrap, smooth=60)
        m.ring(s*.5, 0, 0, .085, .035, pink, (0, 0, 90))


@emoji("🍭")
def lollipop(c):
    m = Model(c)
    sweep(m, [(.28, -.26, -.05), (.88, -.9, -.05)], .065, rich("#F2D6A8"))
    k = Model(c, -.24, .22, .1, (-8, 12, 0), 1.0)
    ob = k.lathe([(.004, -.13), (.5, -.12), (.64, -.05), (.68, 0), (.64, .05), (.5, .12), (.004, .13)], rich("#EE3340"), rot=(90, 0, 0), bevel=.0, smooth=80)
    cols = np.array([[int(h[i:i+2], 16)/255 for i in (1, 3, 5)] for h in ("#EE3344", "#FF9A1E", "#FFE032", "#54BE46", "#3D8FE6", "#9A5CD8")])

    def spiral(X, Y):
        r, a = np.hypot(X, Y), np.arctan2(Y, X)
        t = ((a/(2*np.pi) + 1.35*np.sqrt(r/.68)) % 1)*6
        i = t.astype(int) % 6
        f = np.clip((t % 1)*22, 0, 1)[..., None]
        col = cols[i]*f + cols[(i-1) % 6]*(1-f)
        return col[..., 0], col[..., 1], col[..., 2], 1
    face = k.slab(ell(0, 0, .665), .3, rich("#EE3340"), bevel=.14)
    k.print(face, [picture(spiral, -.7, -.7, .7, .7, 700)])


@emoji("🍮")
def custard(c):
    m = Model(c, 0, .02, 0, (28, 0, 0), 1.0)
    dish(m, .95, y=-.5, lip=.12, well=.66)
    car = rich("#9A3E0E")
    m.lathe([(.004, -.5), (.62, -.49), (.68, -.46), (.6, -.44), (.004, -.44)], car, bevel=0)
    turned(m, [(.6, -.48), (.585, -.3), (.5, .14), (.46, .22), (.38, .24), (.004, .24)], rich("#FFCE5E"), raw=True, smooth=60)

    def f(P):
        a, r = np.arctan2(P[..., 0], P[..., 2]), np.hypot(P[..., 0], P[..., 2])
        wall = np.interp(P[..., 1], [-.48, -.3, .14, .22], [.6, .585, .5, .46])
        d = smax(r-wall-.035, np.abs(P[..., 1]-.1)-.2, .06)
        low = .1 - .1*np.sin(5*a+1) - .06*np.sin(3*a)
        return smax(d, low-P[..., 1], .05)
    clay(m, f, (-.66, -.2, -.66), (.66, .36, .66), car, .02)


@emoji("🍯")
@placed(0, 0.05, 0.95)
def honey(c):
    m = Model(c, 0, -.1, 0, (18, 0, 0), 1.0)
    p = [(.4, -.86), (.62, -.8), (.8, -.42), (.8, -.0), (.66, .4), (.6, .5)]
    pot = rich("#E8960C")
    body = [(.004, -.86)] + p
    inner = vessel(m, p, .07, pot)
    ring_solid(m, .62, .08, pot, .56)
    ob = None

    def f(P):
        a, y, r = np.arctan2(P[..., 0], P[..., 2]), P[..., 1], np.hypot(P[..., 0], P[..., 2])
        q = spline(p, n=12)
        wall = np.interp(y, q[:, 1], q[:, 0])
        d = np.abs(r-wall-.01)-.055
        low = .22 + .0*a
        for c0, w, l in ((-1.05, .13, .42), (-.55, .1, .2), (-.08, .13, .62), (.42, .11, .28), (.9, .13, .5), (1.5, .14, .3), (-1.6, .14, .3)):
            low = low - l*np.exp(-((a-c0)/w)**4)
        return smax(smax(d, low-y, .06), y-.52, .04)
    clay(m, f, (-.95, -.6, -.95), (.95, .6, .95), rich("#FFC61E"), .022)
    liquid(m, inner, .3, .5, rich("#FFC61E"))
    sweep(m, [(.2, .4, -.05), (.56, 1.0, -.1)], .06, rich("#C98246"))
    m.ball(.58, 1.03, -.1, .12, rich("#C98246"))


# ================================================================ drinks

GLASS = glass("#DCE6F6", .01)


@emoji("🍼")
def baby_bottle(c):
    m = Model(c, .0, .0, 0, (0, 0, -42), .9)
    milk = tint("#FFFBEE", "#CDBFB4", "#FFFFFF", "#A89C98")
    turned(m, [(.004, -1.06), (.34, -1.05), (.48, -.94), (.48, -.66), (.42, -.42), (.42, -.24), (.48, 0), (.48, .2), (.36, .36), (.3, .42), (.004, .43)], milk)
    blue = rich("#4F9BE8")
    m.lathe([(.36, .36), (.38, .38), (.38, .6), (.35, .63), (.004, .64)], blue, bevel=.02)
    for i in range(24):
        a = 2*math.pi*i/24
        m.tube([(.38*math.sin(a), .4, .38*math.cos(a)), (.38*math.sin(a), .58, .38*math.cos(a))], .018, blue) if math.cos(a) > -.2 else None
    turned(m, [(.004, 1.06), (.09, 1.04), (.12, .94), (.11, .86), (.2, .78), (.29, .7), (.3, .62), (.004, .61)], rich("#FFB92E"))
    for i in range(5):
        m.slab(rbox(-.0, -.018, .2 if i % 2 else .28, .018, .015), .03, blue, loc=(-.22, -.72+.2*i, .455 if i not in (2,) else .42), bevel=.01)


def tumbler(m, r0, r1, y0, y1, mat=None, wall=.045, base=.1):
    """Straight-sided drinking glass with a heavy bottom."""
    mat = mat or GLASS
    m.lathe([(r0*.92, y0), (r0, y0+.03), (r1, y1-.01), (r1-wall*.5, y1+.012), (r1-wall, y1-.01), (r0+(r1-r0)*base/(y1-y0)-wall, y0+base), (.004, y0+base)], mat, bevel=0, smooth=50)
    f = lambda y: np.interp(y, [y0, y1], [r0, r1])-wall
    return np.array([(.004, y0+base)] + [(f(y), y) for y in np.linspace(y0+base, y1, 30)])


@emoji("🥛")
def milk(c):
    m = Model(c, 0, 0, 0, (16, 0, 0), 1.0)
    q = tumbler(m, .44, .62, -.92, .88)
    liquid(m, q, -.9, .44, tint("#FBFBFF", "#BFC8E4", "#FFFFFF", "#98A2C6"))


@emoji("🫖")
@placed(0.02, 0, 0.96)
def teapot(c):
    m = Model(c, -.04, -.06, 0, (16, 0, 0), 1.0)
    pot = shiny(rich("#5B93E6", .35))
    m.lathe([(.36, -.72), (.4, -.6)], pot, bevel=.02)
    turned(m, [(.004, -.66), (.36, -.64), (.6, -.36), (.66, -.04), (.56, .28), (.36, .44), (.004, .46)], pot)
    turned(m, [(.38, .4), (.4, .45), (.3, .56), (.1, .64), (.004, .65)], pot)
    m.ball(0, .72, 0, .11, pot)
    sweep(m, spline([(-.46, -.22, 0), (-.72, -.08, 0), (-.8, .22, 0), (-.95, .4, 0)]), [.2, .15, .1, .085], pot, ends=(1, 0))
    m.ring(-.955, .405, 0, .07, .025, pot, (0, 0, 40))
    sweep(m, spline([(.5, .3, 0), (.8, .42, 0), (.96, .14, 0), (.84, -.2, 0), (.54, -.34, 0)]), .07, pot)
    p = [(.36, -.64), (.6, -.36), (.66, -.04), (.56, .28), (.36, .44)]
    for a in (-24, 26):                                      # painted flowers
        q, n = on(p, a, -.08)
        k = Model(c, 0, 0, 0)
        F = frame(n)
        many(m, [(q + F@np.array([.11*math.cos(t), .11*math.sin(t), .0]), (.075, .075, .02), F) for t in np.radians(np.arange(5)*72+18)], "white")
        many(m, [(q, (.055, .055, .04), F)], rich("#FFC61E"))


@emoji("🍵")
def green_tea(c):
    m = Model(c, 0, -.08, 0, (26, 0, 0), 1.0)
    m.lathe([(.3, -.76), (.7, -.7), (.78, -.62), (.74, -.6), (.3, -.68)], rich("#A5623A"), bevel=.015)
    inner = vessel(m, [(.02, -.66), (.34, -.64), (.58, -.44), (.74, -.02), (.78, .32)], .06, shiny(tint("#D3DFF4", light="#F2F7FF")))
    liquid(m, inner, -.1, .2, rich("#86BE34"))
    steam(m, (-.2, .1, .34), .4, .56, .045)


@emoji("🍶")
def sake(c):
    m = Model(c, .2, 0, 0, (14, 0, 0), 1.0)
    china, blue = shiny(tint("#DDE3F2")), shiny(rich("#4A6FD8"))
    vessel(m, [(.004, -.92), (.44, -.92), (.52, -.8), (.52, -.4), (.36, .12), (.2, .46), (.22, .66), (.36, .84)], .05, china)
    prof = [(.44, -.92), (.52, -.8), (.52, -.4), (.36, .12)]
    q = np.array([(r, y) for r, y in spline(prof, n=20) if -.76 < y < -.56])
    m.lathe(np.r_[q+(.008, 0), (q-(.03, 0))[::-1]], blue, bevel=0, smooth=40)
    k = Model(c, -.58, -.5, .5, (18, 0, 0), 1.0)
    inner = vessel(k, [(.004, -.34), (.2, -.34), (.29, -.24), (.34, .18)], .05, china)
    k.lathe([(.29, -.22), (.316, -.2), (.33, -.06), (.3, -.05)], blue, bevel=0)
    liquid(k, inner, -.2, .1, tint("#E6EEF8", light="#FFFFFF"))


@emoji("🍾")
def champagne(c):
    m = Model(c, .1, -.1, 0, (0, 0, 40), .94)
    green, foil = rich("#23762E"), rich("#F2B829")
    turned(m, [(.004, -.98), (.32, -.98), (.38, -.9), (.38, -.3), (.36, -.06), (.2, .26), (.15, .44), (.15, .6), (.004, .6)], green)
    turned(m, [(.27, .13), (.205, .27), (.165, .44), (.165, .6), (.2, .62), (.2, .7), (.15, .71), (.004, .7)], foil, raw=True, smooth=60)
    ob = m.lathe([(.35, -.78), (.392, -.77), (.392, -.3), (.35, -.29)], tint("#FBF0D4"), bevel=0, smooth=30)
    m.print(ob, [(rbox(-.5, -.42, .5, -.37, .01), "#F2B829"), (rbox(-.5, -.7, .5, -.65, .01), "#F2B829"), (star(0, -.535, .12, .055), "#D92A3A")])
    foam = tint("#FFF6DC", "#D8BE94", "#FFFFFF", "#B89A68")
    many(m, [((.0, .74, 0), .15, None), ((-.12, .8, .04), .11, None), ((.13, .82, .03), .12, None), ((0, .9, 0), .1, None), ((-.2, .62, .08), .075, None), ((-.19, .5, .1), .055, None),
             ((-.3, .96, 0), .06, None), ((.3, .98, 0), .07, None), ((.38, .78, 0), .045, None), ((-.36, .74, 0), .045, None), ((-.24, 1.14, 0), .04, None), ((.24, 1.2, 0), .045, None)], foam, 16)
    k = Model(c, -.66, .8, 0, (0, 0, 58), 1.0)
    turned(k, [(.004, -.15), (.09, -.15), (.1, -.02), (.15, .03), (.15, .11), (.1, .16), (.004, .17)], rich("#D9A05A"), raw=True, smooth=50)


def stemware(m, bowl_pts, y_foot=-.95, foot=.42, stem_r=.05, mat=None, wall=.035):
    """Glass on a stem. bowl_pts: outer profile from the stem to the rim."""
    mat = mat or GLASS
    y0 = bowl_pts[0][1]
    p = np.maximum(spline(bowl_pts, n=8), (.004, -9))
    t = _unit(np.gradient(p, axis=0))
    q = (p + np.c_[-t[:, 1], t[:, 0]]*wall)
    q = q[(q[:, 0] > .02) & (q[:, 1] > y0+wall)]
    m.lathe(np.r_[[(.004, y_foot), (foot, y_foot), (foot, y_foot+.03), (foot*.5, y_foot+.06), (stem_r*1.6, y_foot+.12), (stem_r, y_foot+.24), (stem_r, y0-.08)], p,
                  [((p[-1, 0]+q[-1, 0])/2, p[-1, 1]+.012)], q[::-1], [(.004, q[0, 1])]], mat, bevel=0, smooth=60)
    return np.r_[[(.004, q[0, 1])], q]


@emoji("🍷")
def wine(c):
    m = Model(c, 0, 0, 0, (14, 0, 0), 1.0)
    q = stemware(m, [(.05, -.36), (.3, -.26), (.54, .06), (.56, .42), (.46, .92)], foot=.46)
    liquid(m, q, -1, .4, rich("#BE0A1E", .12))


@emoji("🍸")
def martini(c):
    m = Model(c, 0, 0, 0, (14, 0, 0), 1.0)
    q = stemware(m, [(.05, -.16), (.42, .3), (.9, .86)], foot=.48)
    liquid(m, q, -1, .58, rich("#A9C43A", .3))
    d = _unit(np.array([.62, .92, 0]))
    a = np.array([-.18, .16, .1])
    sweep(m, [a, a + d*1.0], .026, rich("#C98246"))
    k = Model(c, -.02, .42, .5, (14, 0, -34), 1.0)
    turned(k, [(.004, .2), (.08, .2), (.16, .08), (.16, -.08), (.09, -.19), (.004, -.2)], rich("#7A9420"))
    k.ball(0, .2, 0, (.06, .03, .06), rich("#E2331F"))


@emoji("🍹")
def tropical(c):
    m = Model(c, .02, -.04, 0, (14, 0, 0), .96)
    q = stemware(m, [(.06, -.6), (.34, -.5), (.54, -.2), (.5, .12), (.44, .34), (.52, .62)], foot=.42, stem_r=.075)
    ob = liquid(m, q, -1, .46, rich("#FFA800"))
    im = picture(lambda X, Y: (.89, .2+.25*np.clip((Y+.5)/.6, 0, 1), .14, np.clip(1-(Y+.45)/.6, 0, 1)**1.2*.95), -.6, -.62, .6, .5)
    m.print(ob, [im])
    straw(m, (.02, .1, 0), (.3, .92, -.05), (.76, 1.02, 0), rich("#3D8FE6"), .045)
    k = Model(c, -.42, .46, .42, (0, 16, 16), .95)
    citrus(k, 0, 0, 0, .27, "#F58A1C", "#FFC04A")
    k.ball(.0, .36, .02, .12, rich("#D4162E"))
    stem(k, [(0, .44, 0), (.03, .54, 0), (.09, .6, 0)], .022, "#5E9A34")


def citrus(m, x, y, z, r, skin, flesh, thick=.1, rot=(0, 0, 0)):
    ob = m.slab(ell(0, 0, r), thick, rich(skin), loc=(x, y, z), rot=rot, bevel=thick*.3)
    g = affinity.scale(wedges(8, .06, .78, .09), r, r, origin=(0, 0))
    m.print(ob, [(ell(0, 0, r*.86), "#FFF8DC"), (g, flesh)])
    return ob


def beer_mug(m):
    """Mug of beer with a foam head; about 1.7 tall, handle to the right."""
    g = glass("#DCE6F6", .01)
    q = tumbler(m, .52, .52, -.9, .56, g, .06, .12)
    m.lathe([(.55, -.92), (.56, -.88), (.55, -.8)], g, bevel=.01)
    sweep(m, spline([(.5, .34, 0), (.8, .38, 0), (.9, .16, 0), (.9, -.36, 0), (.78, -.58, 0), (.5, -.56, 0)]), .085, tint("#D5E0F2", light="#FFFFFF"))
    beer = liquid(m, q, -.8, .5, rich("#F08C00", .15))
    m.print(beer, [picture(lambda X, Y: (1, .84, .2, np.clip((Y+.3)/.9, 0, 1)*.55), -.5, -.9, .5, .6)])
    for x in (-.3, 0, .3):                                   # flutes of the glass
        a = math.asin(x/.53)
        m.slab(pill(0, -.24, .1, .4), .03, glass("#FFE9A8", .34), loc=(.525*math.sin(a), 0, .525*math.cos(a)), rot=(0, math.degrees(a), 0), bevel=.014)
    foam = tint("#FFF8E8", "#D9C6A4", "#FFFFFF", "#B8A078")

    def f(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        d = smax(np.hypot(x, z)-.56, np.abs(y-.6)-.12, .1)
        for bx, by, bz, r in ((-.32, .72, .1, .27), (.05, .8, .05, .32), (.36, .72, .05, .25), (.1, .7, .34, .26), (-.2, .7, .34, .24), (0, .72, -.3, .3)):
            d = smin(d, np.linalg.norm(P-np.array([bx, by, bz]), axis=-1)-r, .05)
        for a, l, r in ((-34, .2, .1), (12, .42, .1), (40, .14, .09), (-72, .3, .09), (-10, .1, .1)):
            s = np.array([.52*math.sin(R(a)), 0, .52*math.cos(R(a))])
            d = smin(d, capsule3(P, s+(0, .6, 0), s+(0, .5-l, 0), r*.8, r), .05)
        return d
    clay(m, f, (-.75, .0, -.75), (.75, 1.2, .75), foam, .022)


@emoji("🍺")
def beer(c):
    beer_mug(Model(c, -.15, -.06, 0, (12, -10, 0), .96))


@emoji("🍻")
def beers(c):
    beer_mug(Model(c, .38, .2, -.8, (12, -10, -12), .62))
    k = Model(c, -.36, -.18, .3, (12, 190, 10), .66)
    k.root.rotation_euler = (0, 0, 0)
    from mathutils import Euler
    k.root.rotation_euler = Euler((R(12), R(170), R(12)), "XYZ")
    beer_mug(k)


@emoji("🥂")
def clink(c):
    for s in (-1, 1):
        m = Model(c, s*.44, -.02, .1*s, (12, 0, s*13), 1.0)
        q = stemware(m, [(.045, -.3), (.2, -.16), (.29, .2), (.28, .56), (.23, .9)], foot=.32, stem_r=.035, wall=.03)
        liquid(m, q, -1, .52, rich("#FFBE14", .15))
        g = rng(3+s)
        many(m, [((g.uniform(-.16, .16), g.uniform(0, .45), .24), g.uniform(.014, .026), None) for _ in range(9)], tint("#FFF6C8"), 8)
    m = Model(c, 0, .82, .3)
    for a, l in ((-38, .1), (0, .13), (38, .1)):
        d = np.array([math.sin(R(a)), math.cos(R(a)), 0])
        m.tube([d*.02+(0, -.0, 0), d*(.02+l)], .025, "sun")


@emoji("🥃")
def whisky(c):
    m = Model(c, 0, .0, 0, (18, 0, 0), 1.0)
    q = tumbler(m, .7, .8, -.72, .72, None, .06, .26)
    ice(m, .1, -.04, .12, .52, (18, 30, 9))
    liquid(m, q, -1, -.02, glass("#EE9A1C", .74))            # clear amber, darkest where the glass curves away


@emoji("🫗")
def pour(c):
    m = Model(c, -.22, .42, 0, (0, 0, 0), 1.0)
    m.root.rotation_mode = "QUATERNION"
    m.root.rotation_quaternion = Vector(_unit(np.array([.96, -.2, .2]))).to_track_quat("Y", "Z")
    q = tumbler(m, .34, .48, -.62, .72, None, .045, .12)
    wet = rich("#3D9BE8")
    k = Model(c)
    side = blob((-.52, .22), (-.1, .1), (.3, .0), (.52, -.06), (.5, .02), (.16, .13), (-.2, .24))
    k.slab(side, .3, wet, z=0, bevel=.05)
    sweep(k, spline([(.36, .0, .1), (.56, -.02, .1), (.66, -.2, .1), (.68, -.5, .1), (.68, -.82, .1)]), [.06, .1, .09, .08, .1], wet)
    p = Model(c, .58, -.82, .1, (24, 0, 0), 1.0)
    p.slab(blob((-.5, 0), (-.3, .2), (.1, .22), (.34, .1), (.36, -.1), (.1, -.24), (-.3, -.2)), .1, wet, rot=(-90, 0, 0), bevel=.045)
    for x, y, r in ((.88, -.52, .05), (.46, -.6, .04), (.92, -.3, .035)):
        k.ball(x, y, .1, r, wet)


@emoji("🥤")
@placed(0, 0.05, 0.95)
def soda(c):
    m = Model(c, 0, -.08, 0, (14, 0, 0), .96)
    m.lathe([(.4, -.98), (.42, -.96), (.6, .44), (.004, .45)], tint("#F1F3FB"), bevel=.015)
    q = lambda y: np.interp(y, [-.96, .44], [.42, .6])
    m.lathe([(q(-.5)-.04, -.51), (q(-.5)+.012, -.5), (q(.14)+.012, .14), (q(.14)-.04, .15)], rich("#E02A26"), bevel=0, smooth=40)
    m.lathe([(.62, .4), (.66, .42), (.66, .5), (.6, .52), (.57, .6), (.52, .62), (.004, .62)], tint("#E3E9F6", light="#FFFFFF"), bevel=.015)
    straw(m, (.02, .55, 0), (.1, .95, 0), (.52, 1.1, .1), rich("#E02A26"), .06)


@emoji("🧋")
@placed(0, 0.05, 0.95)
def boba(c):
    m = Model(c, 0, -.1, 0, (14, 0, 0), .96)
    q = tumbler(m, .42, .58, -.98, .48, glass("#F0EAE8", .02), .035, .06)
    tea = liquid(m, q, -1, .34, rich("#C07E44"))
    g, out = rng(5), []
    for i in range(26):
        y = -.84 + .5*(i/26)**1.2 + g.uniform(-.02, .03)
        a = R(-85 + 170*((i*.618) % 1))
        r = np.interp(y, [-.98, .48], [.42, .58]) - .1
        out.append(((r*math.sin(a), y, r*math.cos(a)), .085, None))
    many(m, out, tint("#3A2018", light="#8A5A48"), 14)
    m.lathe([(.6, .44), (.635, .46), (.635, .53), (.6, .55), (.004, .56)], glass("#D5E0F2", .3), bevel=.012)
    sweep(m, [(.02, .3, 0), (.12, 1.12, 0)], .09, rich("#F58A3C"), ends=(0, 0))


@emoji("🧃")
def juice_box(c):
    m = Model(c, -.08, -.16, 0, (18, -30, 0), .93)
    green = rich("#3AA13E")
    m.box(0, -.16, 0, 1.02, 1.4, .62, green, .03)
    m.box(0, .62, 0, 1.02, .16, .3, green, .03)
    for s in (-1, 1):
        m.slab(poly((-.31, 0), (.31, 0), (0, .2)), .03, green, loc=(s*.49, .53, 0), rot=(0, 90, 0), bevel=.01)
    m.box(0, .76, 0, 1.02, .14, .07, green, .02)
    lab = m.slab(rbox(-.4, -.6, .4, .4, .16), .03, "white", z=.315, bevel=.01)
    ap = Model(c)
    k = m
    ob = k.slab(blob((0, .13), (.16, .18), (.29, .02), (.24, -.2), (.1, -.31), (0, -.28), (-.1, -.31), (-.24, -.2), (-.29, .02), (-.16, .18)), .08, rich("#DE1F1C"), loc=(0, -.1, .345), bevel=.035)
    k.slab(affinity.rotate(blob((0, 0), (.06, .09), (0, .22), (-.06, .09)), -50, origin=(0, 0)), .05, rich("#4FAE38"), loc=(.02, .06, .36), bevel=.02)
    straw(m, (.24, .56, .2), (.28, 1.12, .2), (.74, 1.2, .3), rich("#EE3340"), .055)


@emoji("🧉")
def mate(c):
    m = Model(c, -.04, -.13, 0, (20, 0, 0), .95)
    turned(m, [(.004, -.86), (.3, -.84), (.62, -.56), (.74, -.12), (.62, .3), (.44, .52), (.4, .6), (.004, .6)], rich("#94501F"))
    m.lathe([(.44, .46), (.47, .5), (.47, .66), (.42, .68), (.38, .66), (.38, .56), (.004, .56)], "steel", bevel=.015)
    g = rng(4)
    many(m, [((q*math.cos(a), .6, q*math.sin(a)), (.07, .025, .04), frame((g.normal()*.3, 1, g.normal()*.3), g.uniform(0, 180))) for a, q in ((i*2.4, .36*math.sqrt((i+.5)/40)) for i in range(40))], rich("#6F9A2E"))
    sweep(m, spline([(.0, .5, 0), (.22, .86, 0), (.44, 1.12, 0), (.7, 1.24, .05)]), [.05, .045, .045, .055], "steel")
    sweep(m, [(.27, .92, 0), (.35, 1.02, 0)], .085, rich("#F2B829"))


@emoji("🧊")
def ice_cube(c):
    m = Model(c, 0, .02, 0, (28, -36, 0), 1.0)
    from emojikit.sculpt import roundbox as rb
    blue = tint("#9AD6F8", "#4FA0DE", "#E4F8FF", "#3A86C8")

    def f(P):
        d = roundbox(P, (0, 0, 0), (.6, .6, .6), .14)
        return smax(d, .1-np.linalg.norm(P-np.array([.1, .72, .05]), axis=-1)+.0, .2) + .008*np.sin(6*P[..., 0]+2)*np.sin(7*P[..., 1])*np.sin(5*P[..., 2]+1)
    clay(m, f, (-.7,)*3, (.7,)*3, glass("#6FBEF2", .5), .026)
    m.box(0, 0, 0, .84, .84, .84, tint("#D8F2FF", "#7CC0EE", "#FFFFFF", "#6AB2E4"), .2, (8, 14, 6))
    for x, y, z, r in ((.28, .3, .5, .05), (-.3, -.2, .5, .06), (.5, -.1, .2, .05), (-.12, .3, .5, .035)):
        m.ball(x, y, z, r, "white")


# ================================================================ dishware

@emoji("🥢")
def chopsticks_(c):
    m = Model(c)
    for (a, b, z) in (((-.92, -.8), (.66, .86), 0), ((-.7, -.9), (.94, .6), .12)):
        a, b = np.array([*a, z]), np.array([*b, z])
        sweep(m, [a, b], [.045, .085], rich("#D92F26"), n=28)
        sweep(m, [a+(b-a)*.76, b+(b-a)*.004], .1, tint("#2E2C3A", light="#77758C"), n=28)
        for t in (.72, .69):
            sweep(m, [a+(b-a)*t, a+(b-a)*(t+.014)], .088, rich("#F2B829"), n=28, ends=(0, 0))


def knife(m, a, b, w=.12, mat=SILVER, handle=None):
    """Table knife with its tip at a and handle end at b."""
    a, b = np.array(a, float), np.array(b, float)
    d = _unit(b-a)
    k = Model(m.c)
    k.root.parent, k.root.location = m.root, a
    k.root.rotation_euler = (0, 0, math.atan2(d[1], d[0])-math.pi/2)
    L = float(np.linalg.norm(b-a))
    k.slab(blob((-w*.75, .12), (-w*.1, 0), (w*.55, .14), (w*.75, L*.34), (w*.5, L*.56), (-w*.55, L*.56), (-w*.75, L*.4)), w*.35, mat, bevel=w*.14)
    sweep(k, [(0, L*.54, 0), (0, L*.62, 0), (0, L, 0)], [w*.45, w*.6, w*.85], handle or mat, flat=.55)
    return k


@emoji("🍽️")
def place_setting(c):
    m = Model(c)
    china = tint("#D3DCF2", light="#FFFFFF")
    dish(m, .62, china, y=-.05, lip=.12, well=.66, rot=(90, 0, 0))
    m.ring(0, 0, .02, .43, .02, china, (90, 0, 0))
    fork(m, (-.82, .82, 0), (-.82, -.84, 0), .135)
    knife(m, (.82, .84, 0), (.82, -.84, 0), .13)


@emoji("🍴")
def fork_knife(c):
    m = Model(c)
    fork(m, (-.34, .94, 0), (-.34, -.92, 0), .235)
    knife(m, (.36, .95, 0), (.36, -.92, 0), .21)


@emoji("🥄")
def spoon_(c):
    m = Model(c)
    a = np.array([-.5, .5, 0])
    d = _unit(np.array([1, -1, 0.]))
    clay(m, lambda P: _spoon(P, d), (-.5, -.5, -.3), (.5, .5, .2), SILVER, .018, loc=tuple(a))
    sweep(m, spline([a+d*.4+(0, 0, -.04), a+d*.66+(0, 0, .03), a+d*1.2+(0, 0, .05), a+d*1.86+(0, 0, 0)]), [.1, .07, .08, .13, .15], SILVER, flat=.45)


def _spoon(P, d):
    x, y = P[..., 0]*d[0]+P[..., 1]*d[1], -P[..., 0]*d[1]+P[..., 1]*d[0]
    Q = np.stack([x, y, P[..., 2]], -1)
    e = smin(ellipsoid(Q, (0, 0, .06), (.46, .33, .24)), capsule3(Q, (.3, 0, -.02), (.6, 0, .0), .1, .08), .1)
    e = smax(e, P[..., 2]-.06, .03)
    return smax(e, -ellipsoid(Q, (0, 0, .1), (.41, .28, .22)), .03)


@emoji("🔪")
def kitchen_knife(c):
    m = Model(c, 0, .04, 0, (0, 0, -46), .95)
    edge = spline([(.4, .2), (.8, .13), (1.05, -.02), (1.2, -.22), (1.0, -.235), (.5, -.24)], n=8)
    blade = Polygon(np.r_[[(-.28, -.24), (-.28, .2)], edge]).buffer(0)
    ob = m.slab(blade, .07, tint("#BECAE2", light="#EEF3FF"), bevel=.02)
    m.print(ob, [(blade.difference(affinity.translate(blade, -.02, .09)).buffer(.004), "#EAF1FF")])
    m.box(-.31, 0, 0, .12, .36, .13, "steel", .03)
    h = blob((-.36, .17), (-.7, .15), (-1.08, .18), (-1.2, .06), (-1.17, -.16), (-1.06, -.2), (-.8, -.13), (-.36, -.17))
    m.slab(h, .17, tint("#34323E", light="#7C7A90"), bevel=.06)
    for x in (-.54, -.78, -1.02):
        m.ball(x, 0, .075, (.045, .045, .025), "steel")


@emoji("🫙")
def jar(c):
    m = Model(c, 0, 0, 0, (14, 0, 0), 1.0)
    p = [(.44, -.93), (.56, -.9), (.6, -.8), (.6, .34), (.54, .5), (.46, .56), (.46, .66)]
    vessel(m, p, .05, glass("#DCE6F6", .03), raw=True)
    m.lathe([(.49, .58), (.52, .6), (.52, .84), (.49, .87), (.004, .88)], rich("#F2B829"), bevel=.015)
    for y in (.64, .72, .8):
        m.ring(0, y, 0, .52, .018, rich("#F2B829"))
    m.ring(0, -.84, 0, .53, .035, glass("#9DB8E0", .3))


@emoji("🏺")
def amphora(c):
    m = Model(c, 0, 0, 0, (12, 0, 0), 1.0)
    clayc, dark = shiny(rich("#E0762A"), .6), shiny(tint("#33262A", light="#7A5F60"), .5)
    p = [(.2, -.84), (.14, -.76), (.3, -.5), (.54, -.06), (.58, .22), (.44, .44), (.24, .54), (.2, .66), (.22, .78), (.34, .88)]
    m.lathe([(.26, -.97), (.3, -.95), (.28, -.86), (.14, -.8)], dark, bevel=.012)
    vessel(m, p, .05, clayc)
    q = spline(p, n=16)

    def band(y0, y1, mat, out=.008):
        s = np.array([(r, y) for r, y in q if y0 < y < y1])
        return m.lathe(np.r_[s+(out, 0), (s-(.03, 0))[::-1]], mat, bevel=0, smooth=40)
    band(-.12, .34, dark)
    band(-.24, -.18, dark)
    band(.4, .45, dark)
    ob = band(-.06, .28, clayc, .016)
    key = []
    for i in range(-3, 4):                                   # Greek key, squeezed towards the sides
        for pts in ([(0, 0), (0, .2), (.15, .2), (.15, .07), (.075, .07), (.075, .13)], [(0, 0), (.205, 0)]):
            pp = np.array([(i*.205-.1 + x, y) for x, y in pts])
            pp = np.array(shapely_seg(pp))
            key.append((LineString(np.c_[.59*np.sin(pp[:, 0]/.59), pp[:, 1]+.01]).buffer(.019, cap_style=3, join_style=2), "#33262A"))
    m.print(ob, key)
    m.ring(0, .875, 0, .32, .045, dark)
    for s in (-1, 1):
        sweep(m, spline([(s*.2, .7, 0), (s*.42, .8, 0), (s*.6, .62, 0), (s*.5, .34, 0)]), .055, dark)


def shapely_seg(p):
    return LineString(p).segmentize(.03).coords
