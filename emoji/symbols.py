"""Signs, buttons, arrows, pictograms, punctuation, geometric shapes and the non-country flags."""
import math

import numpy as np

from emojikit.lettering import text
from emojikit.palette import glass, tint
from emojikit.props import Model
from emojikit.shapes import *
from emojikit.signs import *
from . import emoji
from .flags import ART

DARK = "#2A2A34"


def button(ch, mark, color="blue", **kw):
    """Register a plate with a white mark; mark may be a function, so nothing is built until it is drawn."""
    emoji(ch)(lambda c: sign(c, mark() if callable(mark) else mark, color, **kw))


def solid(ch, mark, color="indigo", **kw):
    """Register a free-standing glyph."""
    emoji(ch)(lambda c: glyph(c, mark() if callable(mark) else mark, color, **kw))


def arc_line(x, y, r, a0, a1, w):
    return stroke(arc(x, y, r, r, a0, a1), w)


def swoosh(pts, widths, n=10):
    """Smooth stroke whose width runs through the given values."""
    p = spline(pts, n=n)
    t = np.linspace(0, len(pts)-1, len(p))
    r = np.interp(t, np.linspace(0, len(pts)-1, len(widths)), widths)/2
    return union(*[capsule(a, b, ra, rb) for a, b, ra, rb in zip(p, p[1:], r, r[1:])])


# ---------------------------------------------------------------- arrows

STRAIGHT = arrow([(-.62, 0), (.1, 0)], .36, .98, .56)
for _i, _c in enumerate("➡↗⬆↖⬅↙⬇↘"):
    button(_c, rotated(STRAIGHT, _i*45))
button("↔", arrow([(-.17, 0), (.17, 0)], .34, .9, .5, both=True))
button("↕", arrow([(0, -.17), (0, .17)], .34, .9, .5, both=True))

HOOK = arrow([(-.3, .4), *arc(.2, .08, .32, .32, 90, -90), (-.1, -.24)], .24, .72, .46)
button("↩", HOOK)
button("↪", mirrored(HOOK))
CURVE = arrow([(-.6, -.46), *arc(-.28, .02, .48, .48, -90, 0), (.2, .1)], .3, .86, .5)
button("⤴", moved(CURVE, .06, 0))
button("⤵", moved(mirrored(CURVE, 1, -1), .06, 0))


def loop_arrows():
    a = arrow([(-.02, -.5), *arc(-.02, -.22, .3, .28, -100, -180), (-.32, -.1), (-.32, .1)], .2, .58, .42)
    return union(a, rotated(a, 180))


def spin_arrows():
    a = arrow(arc(0, 0, .46, .46, 8, 134), .21, .6, .4)
    return union(a, rotated(a, 180))


button("🔃", loop_arrows)
button("🔄", spin_arrows)

LEFT = rotated(arrow([(-.7, 0), (.32, 0)], .34, .86, .56), 180)
for _c, _t, _g in (("🔙", "BACK", LEFT), ("🔚", "END", LEFT), ("🔛", "ON!", arrow([(-.36, 0), (.36, 0)], .34, .86, .54, both=True)),
                   ("🔜", "SOON", rotated(LEFT, 180)), ("🔝", "TOP", arrow([(0, -.42), (0, .02)], .36, .98, .5))):
    solid(_c, lambda t=_t, g=_g: [(moved(g, 0, .42), "blue"), (text(t, 0, -.5, .72, 1.84 if len(t) > 3 else 1.6), "indigo")], tilt=(-8, 9, 0), bevel=.05)


# ---------------------------------------------------------------- transport signs

@emoji("🏧")
def atm(c):
    m, ob, z = plate(c, "royal")
    m.slab(rbox(-.885, -.4, .885, .4, .03), .28, tint("#1E2C78"), bevel=.03)
    m.slab(text("ATM", 0, 0, .54, 1.5), .07, white_on("royal"), z=z+.05, bevel=.025)


def bin_man():
    return union(man(.26, 0, 1.0).difference(rbox(-.3, -.3, .04, .4)), stroke([(.1, .22), (-.18, -.02)], .13),
                 poly((-.62, -.24), (-.16, -.24), (-.22, -.68), (-.56, -.68), r=.03), rotated(rbox(-.42, -.06, -.27, .09, .01), 25, (-.35, .02)))


button("🚮", bin_man, "slate")
button("🚹", man(0, 0, 1.12), "royal")
button("🚺", woman(0, 0, 1.12), "purple")
button("🚻", union(man(-.39, 0, .84), woman(.4, 0, .82)), "slate")
button("🚾", text("WC", 0, 0, .66, 1.42), "royal")


def tap(c):
    m = Model(c, 0, 0, 0, (16, -22, 0))
    st = "steel"
    p = [(.86, .38, 0), (.05, .38, 0), *[(.05 - .3*math.sin(t), .08 + .3*math.cos(t), 0) for t in np.linspace(0, math.pi/2, 9)][1:], (-.25, -.04, 0)]
    m.tube(p, .15, st)
    m.lathe([(.27, 0), (.27, .1)], st, (.92, .38, 0), (0, 0, 90), bevel=.03)
    m.lathe([(.19, 0), (.19, .12)], st, (-.25, -.12, 0), bevel=.03)
    m.lathe([(.2, 0), (.2, .16), (.09, .2), (.09, .36)], st, (.28, .46, 0), bevel=.02)
    m.tube([(-.04, .86, 0), (.6, .86, 0)], .085, "red")
    m.tube([(.28, .86, -.28), (.28, .86, .28)], .085, "red")
    m.ball(.28, .87, 0, .14, "red")
    # glass of water under the spout
    y = -.94
    m.lathe([(.27, 0), (.35, .62), (.31, .62), (.24, .05)], glass("#E6F0FC", .1), (-.25, y, 0), bevel=.01)
    m.lathe([(.235, .05), (.275, .32), (.01, .32)], "water", (-.25, y, 0), bevel=.01)
    m.ball(-.25, -.27, 0, (.055, .075, .055), "water")


emoji("🚰")(tap)

button("♿", lambda: union(ell(-.12, .55, .155), stroke([(-.12, .3), (-.08, -.06), (.24, -.06), (.38, -.48), (.54, -.44)], .17), stroke([(-.08, .16), (.22, .16)], .13),
                          arc_line(-.06, -.22, .37, 125, 325, .13)), "royal")
button("🚼", lambda: union(ell(-.42, .22, .21), capsule((-.12, .08), (.28, -.04), .19, .22), stroke([(-.14, .04), (-.3, -.34)], .15),
                          stroke([(.34, -.12), (.1, -.36), (.52, -.38)], .16)), "orange")


def officer():
    return union(poly((-.02, .4), (.52, .4), (.62, .58), (.25, .7), (-.12, .58), r=.03),
                 ell(.25, .28, .18).intersection(rbox(0, 0, .5, .33, .001)), poly((-.02, .02), (.52, .02), (.62, -.12), (.62, -.66), (-.02, -.66), r=.05))


def passport():
    book = rotated(rbox(-.62, .06, -.24, .54, .05).difference(ell(-.43, .32, .09)), 12, (-.4, .3))
    return union(officer(), stroke([(.05, -.1), (-.24, -.4), (-.36, .1)], .16), book)


def case(slots=True):
    g = union(rbox(-.58, -.56, .58, .3, .12), rbox(-.27, .1, .27, .58, .1).difference(rbox(-.15, .1, .15, .46, .03)))
    return g.difference(union(rbox(-.39, -.7, -.31, .5, .01), rbox(.31, -.7, .39, .5, .01))) if slots else g


button("🛂", passport, "royal")
button("🛃", lambda: union(officer(), stroke([(.05, -.1), (-.32, -.12)], .16), moved(case(False), -.38, -.45, .42)), "royal")
button("🛄", lambda: moved(case(), 0, 0, 1.05), "royal")
button("🛅", lambda: union(moved(case(False), 0, -.28, .72), ringed(-.32, .48, .13, .1), stroke([(-.2, .48), (.42, .48)], .1), stroke([(.38, .46), (.38, .34)], .1),
                          stroke([(.2, .46), (.2, .36)], .1)), "royal")


# ---------------------------------------------------------------- warnings

def bang(x=0, y=0, h=1.0, w=.36):
    """Exclamation mark of height h."""
    d = w*.52
    return union(union(ell(x-w*.2, y+h/2-w*.3, w*.3), ell(x+w*.2, y+h/2-w*.3, w*.3), ell(x, y-h/2+2.75*d, w*.24)).convex_hull, ell(x, y-h/2+d, d))


def walker(x=0, y=0, s=1.0):
    return moved(union(ell(.06, .54, .15), stroke([(.03, .22), (-.01, -.06)], .27), stroke([(.02, -.1), (.16, -.3), (.22, -.6)], .16),
                       stroke([(-.03, -.1), (-.12, -.34), (-.34, -.56)], .16), stroke([(.08, .26), (.24, .04), (.4, .06)], .11), stroke([(-.02, .26), (-.24, .1), (-.26, -.1)], .11)), x, y, s)


@emoji("⚠")
def warning(c):
    m, ob, z = plate(c, "yellow", poly((0, 1.0), (-1.0, -.8), (1.0, -.8), r=.13), tilt=(-6, 8, 0), s=1)
    m.slab(bang(0, -.14, 1.0, .33), .07, tint(DARK), z=z+.02, bevel=.03)


@emoji("🚸")
def children(c):
    m, ob, z = plate(c, "yellow", rotated(rbox(-.71, -.71, .71, .71, .13), 45), tilt=(-6, 8, 0), s=1)
    m.slab(union(walker(-.24, .06, .78), walker(.27, -.09, .56)), .06, tint(DARK), z=z+.02, bevel=.025)


button("⛔", rbox(-.6, -.17, .6, .17, .05), "red", shape=disc(.87))


def bicycle():
    return union(ringed(-.36, -.14, .2, .08), ringed(.36, -.14, .2, .08),
                 lines(.075, [(-.36, -.14), (-.16, .16), (.2, .16), (.0, -.14), (-.36, -.14)], [(0, -.14), (-.2, .28)], [(.36, -.14), (.18, .3), (.3, .32)], [(-.3, .29), (-.12, .29)]))


def cigarette():
    return union(rbox(-.56, -.2, .3, .0, .02), rbox(.36, -.2, .54, 0, .02), lines(.08, spline([(.45, .1), (.42, .24), (.2, .26), (.16, .42)])))


def litterer():
    return union(moved(man(), .1, 0, .84), *[rbox(x-.05, y-.05, x+.05, y+.05, .01) for x, y in ((-.38, .1), (-.44, -.1), (-.32, -.24), (-.46, -.32))])


def tap_mark():
    return union(stroke([(.5, .14), (-.06, .14), (-.2, .04), (-.2, .0)], .2), stroke([(.14, .14), (.14, .38)], .12), stroke([(-.08, .4), (.36, .4)], .12),
                 poly((-.4, -.2), (0, -.2), (-.07, -.54), (-.33, -.54), r=.02))


for _c, _g in (("🚫", None), ("🚳", bicycle), ("🚭", cigarette), ("🚯", litterer), ("🚱", tap_mark), ("🚷", lambda: walker(0, 0, .92)),
               ("📵", lambda: handset(0, 0, 1.05)), ("🔞", lambda: text("18", 0, 0, .68, .98))):
    emoji(_c)(lambda c, g=_g: prohibited(c, g and g()))


def trefoil():
    s = [Polygon([(0, 0), *arc(0, 0, .68, .68, a-30, a+30)]) for a in (30, 150, 270)]
    return union(union(*s).difference(ell(0, 0, .24)), ell(0, 0, .15))


def biohazard():
    dirs = [(math.cos(math.radians(a)), math.sin(math.radians(a))) for a in (90, 210, 330)]
    g = union(*[ell(x*.32, y*.32 - .04, .37) for x, y in dirs])
    g = g.difference(union(*[ell(x*.43, y*.43 - .04, .275) for x, y in dirs], ell(0, -.04, .06), *[stroke([(x*.6, y*.6-.04), (x*.9, y*.9-.04)], .14) for x, y in dirs]))
    cut = union(*[stroke([(0, -.04), (-x*.2, -y*.2-.04)], .05) for x, y in dirs])
    hoop = ringed(0, -.04, .3, .085).difference(union(*[ell(x*.43, y*.43-.04, .33).difference(ell(x*.43, y*.43-.04, .275)) for x, y in dirs]))
    return union(g.difference(cut), hoop.intersection(union(*[ell(x*.43, y*.43-.04, .24) for x, y in dirs])))


button("☢", trefoil, "orange", shape=disc(.87))
button("☣", lambda: moved(biohazard(), 0, -.03, 1.05), "orange", shape=disc(.87))


# ---------------------------------------------------------------- religion

def kneeling():
    return union(stroke([(-.6, .3), (0, .64), (.6, .3)], .13), ell(.02, .2, .145), stroke([(-.04, -.08), (-.13, -.3)], .26), stroke([(-.1, -.36), (.18, -.36)], .2),
                 stroke([(.18, -.54), (-.3, -.54)], .15), stroke([(.02, -.06), (.2, -.16), (.3, .06)], .1))


def om():
    return union(lines(.165, spline([(-.5, .34), (-.3, .46), (-.1, .32), (-.16, .1), (-.34, .04)]), spline([(-.34, .04), (-.06, .0), (.02, -.26), (-.16, -.52), (-.42, -.48), (-.58, -.24)])),
                 lines(.14, spline([(-.06, .0), (.14, .02), (.26, -.12), (.32, .1), (.48, .16), (.6, -.04), (.5, -.3), (.3, -.36)])),
                 lines(.11, arc(.3, .56, .25, .22, 200, 340)), ell(.3, .6, .085))


def wheel(R_=.5):
    return union(ringed(0, 0, R_, .13), ell(0, 0, .15), *[stroke([(0, 0), (R_*math.cos(a), R_*math.sin(a))], .09) for a in np.arange(8)*math.pi/4],
                 *[ell(.65*math.cos(a), .65*math.sin(a), .075) for a in np.arange(8)*math.pi/4])


def yinyang(r=.6):
    half = Polygon(arc(0, 0, r, r, 90, 270))
    dark = half.difference(ell(0, r/2, r/2)).union(ell(0, -r/2, r/2))
    return union(ell(0, 0, r).difference(dark).difference(ell(0, r/2, .1)), ell(0, -r/2, .1), ringed(0, 0, r, .09))


def cross(*bars):
    """Upright plus horizontal bars given as (half width, height)."""
    return union(rbox(-.1, -.66, .1, .66, .03), *[rbox(-a, y-.095, a, y+.095, .03) for a, y in bars])


def crescent_star():
    return union(ell(-.1, 0, .6).difference(ell(.1, .04, .49)), rotated(star(.3, .03, .28, .125, soft=.012), -14, (.3, .03)))


def peace():
    return union(ringed(0, 0, .55, .15), stroke([(0, .55), (0, -.55)], .14), stroke([(-.38, -.38), (0, 0), (.38, -.38)], .14))


def menorah():
    g = [arc_line(0, .26, r, 180, 360, .085) for r in (.165, .32, .475, .62)]
    g += [stroke([(0, .4), (0, -.5)], .11), poly((-.3, -.66), (.3, -.66), (.14, -.48), (-.14, -.48), r=.02), drop(0, .6, .13)]
    return union(*g, *[drop(k*r, .44, .105) for k in (-1, 1) for r in (.165, .32, .475, .62)])


def khanda():
    """Double-edged khanda inside the round chakkar, between two kirpans whose handles cross below."""
    blade = poly((0, .77), (.15, .52), (.095, .42), (.095, 0), (.12, -.24), (.05, -.35), (-.05, -.35), (-.12, -.24), (-.095, 0), (-.095, .42), (-.15, .52), r=.012)
    hilt = union(stroke([(0, -.3), (0, -.58)], .08), ell(0, -.61, .08))
    kirpan = swoosh([(.1, -.42), (.36, -.27), (.55, .0), (.55, .28), (.34, .5)], [.13, .17, .18, .14, .02])
    grip = union(stroke([(.13, -.4), (-.2, -.6)], .085), ell(-.24, -.61, .075), stroke([(.2, -.42), (.24, -.27)], .06))
    gap = lambda g, *over: g.difference(union(*over).buffer(.032))
    ring = gap(ringed(0, .13, .335, .065), blade)
    swords = union(kirpan, grip)
    return union(blade, ring, gap(union(swords, mirrored(swords)), hilt, blade), hilt)


def atom():
    return union(ell(0, 0, .13), *[rotated(ell(0, 0, .67, .27).difference(ell(0, 0, .58, .18)), a) for a in (0, 60, 120)])


for _c, _g in (("🛐", kneeling), ("⚛", atom), ("🕉", om), ("✡", lambda: sixpoint(.64, .13)), ("☸", wheel), ("☯", lambda: mirrored(yinyang())), ("✝", lambda: cross((.42, .22))),
               ("☦", lambda: union(cross((.24, .42), (.44, .14)), rotated(rbox(-.27, -.4, .27, -.23, .03), -24, (0, -.31)))), ("☪", crescent_star), ("☮", peace), ("🕎", menorah),
               ("🔯", lambda: union(sixpoint(.65, .11), ell(0, 0, .13))), ("🪯", khanda)):
    button(_c, _g, "purple")


# ---------------------------------------------------------------- zodiac

W = .165


def aries():
    h = spline([(-.56, .1), (-.54, .42), (-.3, .52), (-.1, .24), (0, -.2), (0, -.58)])
    return union(stroke(h, W), stroke(h*(-1, 1), W))


def taurus():
    h = spline([(-.52, .6), (-.36, .5), (-.24, .2), (0, .1)])
    return union(ringed(0, -.24, .33, W), stroke(h, W), stroke(h*(-1, 1), W))


def gemini():
    a = spline([(-.52, .58), (-.26, .47), (0, .44), (.26, .47), (.52, .58)])
    return lines(W, a, a*(1, -1), [(-.21, .45), (-.21, -.45)], [(.21, .45), (.21, -.45)])


def cancer():
    a = union(ringed(-.36, .16, .17, .15), stroke(spline([(-.5, .28), (-.24, .5), (.14, .52), (.56, .3)]), .15))
    return union(a, rotated(a, 180))


def leo():
    return union(ringed(-.34, -.16, .16, .14), stroke(spline([(-.24, -.02), (-.4, .3), (-.2, .56), (.12, .52), (.24, .24), (.1, -.14), (.06, -.44), (.24, -.6), (.48, -.46)]), W))


def _m(*tail):
    k = spline([(-.62, .46), (-.5, .42), (-.46, .2), (-.46, -.42)])
    h = [spline([(x, .16), (x+.08, .4), (x+.2, .44), (x+.3, .24), (x+.31, -.42)]) for x in (-.46, -.15)]
    return lines(.145, k, h[0], h[1][:len(h[1]) - (14 if tail else 0)], *tail)


def virgo():
    return _m(spline([(.15, .2), (.16, -.3), (.3, -.58), (.56, -.64)]), spline([(.16, .12), (.34, .3), (.52, .16), (.42, -.16), (.08, -.54)]))


def scorpio():
    return union(_m(spline([(.15, .2), (.16, -.2), (.22, -.46), (.42, -.48)])), poly((.38, -.24), (.38, -.72), (.7, -.48), r=.02))


def libra():
    return lines(W, [(-.58, -.5), (.58, -.5)], [(-.58, -.2), (-.24, -.2), *arc(0, .14, .37, .35, 232, -52), (.24, -.2), (.58, -.2)])


def sagittarius():
    return union(arrow([(-.56, -.56), (.3, .3)], .17, .01, .01), lines(W, [(-.1, .55), (.55, .55), (.55, -.1)], [(.5, .5), (-.54, -.54)], [(-.46, -.02), (.02, -.5)]))


def capricorn():
    return lines(.15, spline([(-.6, .42), (-.46, .46), (-.38, .2), (-.38, -.32)]),
                 spline([(-.38, .14), (-.22, .46), (-.02, .42), (.04, .1), (.04, -.3), (-.06, -.56), (-.26, -.6)]),
                 spline([(.04, -.1), (.2, -.3), (.44, -.3), (.55, -.08), (.42, .12), (.2, .08), (.05, -.16)]))


def aquarius():
    z = np.array([(-.62, .06), (-.36, .34), (-.2, .06), (.08, .34), (.24, .06), (.52, .34), (.62, .12)])
    return union(*[soften(LineString(z + (0, y)).buffer(.08, join_style="mitre"), .02) for y in (.1, -.46)])


def pisces():
    a = spline([(-.52, .58), (-.3, .3), (-.24, 0), (-.3, -.3), (-.52, -.58)])
    return lines(W, a, a*(-1, 1), [(-.52, 0), (.52, 0)])


def ophiuchus():
    return lines(W, [(-.28, .54), (-.28, -.24), *arc(0, -.24, .28, .28, 180, 360), (.28, .54)], spline([(-.64, .06), (-.46, .24), (-.2, .16), (.1, -.0), (.4, -.06), (.62, .16)]))


for _c, _g in zip("♈♉♊♋♌♍♎♏♐♑♒♓⛎", (aries, taurus, gemini, cancer, leo, virgo, libra, scorpio, sagittarius, capricorn, aquarius, pisces, ophiuchus)):
    button(_c, _g, "purple")


# ---------------------------------------------------------------- players, screens, signals

def tri(x, w=.62, h=1.0, r=.05):
    """Play triangle from x to x + w."""
    return poly((x, h/2), (x+w, 0), (x, -h/2), r=r)


def bar(x, w=.2, h=.92):
    return rbox(x, -h/2, x+w, h/2, .04)


PLAY = {"▶": tri(-.4, .96, 1.12, .06), "⏩": union(tri(-.62), tri(-.02, .66)), "⏭": union(tri(-.66, .54, .94), tri(-.14, .54, .94), bar(.44, .17, .9)),
        "⏯": union(tri(-.66, .64, .94), bar(.08), bar(.42))}
for _c, _g in PLAY.items():
    button(_c, _g)
button("◀", mirrored(PLAY["▶"]))
button("⏪", mirrored(PLAY["⏩"]))
button("⏮", mirrored(PLAY["⏭"]))
UP = poly((-.62, -.4), (.62, -.4), (0, .52), r=.06)
UPS = union(poly((-.5, 0), (.5, 0), (0, .64), r=.04), poly((-.5, -.6), (.5, -.6), (0, .04), r=.04))
button("🔼", UP)
button("🔽", mirrored(UP, 1, -1))
button("⏫", UPS)
button("⏬", mirrored(UPS, 1, -1))
button("⏸", union(bar(-.42, .3, 1.02), bar(.12, .3, 1.02)))
button("⏹", rbox(-.46, -.46, .46, .46, .06))
button("⏺", ell(0, 0, .5))
button("⏏", union(poly((-.6, -.14), (.6, -.14), (0, .56), r=.05), rbox(-.55, -.5, .55, -.26, .05)))


def shuffle():
    p = np.r_[[(-.62, -.32)], [(-.4, -.32)], spline([(-.3, -.3), (0, 0), (.16, .3)])[4:-2], [(.2, .32)], [(.3, .32)]]
    s = 1/(1+np.exp(-np.linspace(-4, 4, 24)))
    a = np.c_[np.r_[-.62, np.linspace(-.44, .16, 24), .28], np.r_[-.33, -.33+.66*s, .33]]
    up = arrow(a, .17, .5, .34, r=.015)
    down = arrow(a*(1, -1), .17, .5, .34, r=.015)
    return union(up, down.difference(LineString(a[4:-4]).buffer(.14)))


def repeat(cut=None):
    a = arrow([(-.52, -.08), (-.52, .1), *arc(-.3, .1, .22, .22, 170, 90), (.2, .32)], .19, .56, .4, r=.015)
    b = rotated(a, 180)
    return union(a, b.difference(cut) if cut else b)


button("🔀", shuffle)
button("🔁", repeat)
button("🔂", lambda: union(repeat(ell(-.36, -.34, .36)), ell(-.36, -.34, .28).difference(text("1", -.37, -.34, .36))))
button("🎦", lambda: union(ell(-.06, .38, .25), ell(.42, .42, .2), rbox(-.3, -.56, .62, .16, .1), poly((-.36, -.2), (-.66, .02), (-.66, -.44), r=.03)))
button("📶", lambda: union(*[rbox(-.64+i*.33, -.54, -.4+i*.33, -.28+i*.27, .04) for i in range(4)]))
button("🛜", lambda: union(*[arc_line(0, -.48, r, 48, 132, .17) for r in (.4, .69, .98)], ell(0, -.42, .14)), "royal")
button("📳", lambda: union(handset(0, 0, 1.08), *[mirrored(arc_line(-.02, 0, r, -a, a, .1), k) for k in (-1, 1) for r, a in ((.47, 32), (.66, 34))]), "orange")
button("📴", lambda: union(handset(-.32, 0, 1.2).difference(rbox(-.2, -.24, .8, .24, .02)), text("OFF", .24, 0, .36, .82)), "orange")


def brightness(c, high):
    m = Model(c, 0, 0, 0, (-8, 10, 0))
    m.ring(0, 0, 0, .36 if high else .33, .115, paint("#FFBE08"), rot=(90, 0, 0))
    m.ball(0, 0, -.04, (.32, .32, .06), "bulb")
    for a in np.arange(8)*math.pi/4:
        x, y = math.cos(a), math.sin(a)
        if high:
            m.tube([(x*.68, y*.68, 0), (x*.86, y*.86, 0)], .085, paint("gold"))
        else:
            m.ball(x*.68, y*.68, 0, .1, paint("gold"))


emoji("🔅")(lambda c: brightness(c, False))
emoji("🔆")(lambda c: brightness(c, True))


# ---------------------------------------------------------------- gender, medical

VENUS = union(ringed(0, .24, .34, .18), stroke([(0, -.08), (0, -.62)], .18), stroke([(-.26, -.38), (.26, -.38)], .18))
MARS = union(ringed(-.16, -.16, .37, .18), stroke([(.1, .1), (.5, .5)], .18), stroke([(.12, .54), (.54, .54), (.54, .12)], .18))
button("♀", VENUS, "slate")
button("♂", MARS, "slate")
button("⚧", lambda: union(ringed(0, -.06, .25, .13), lines(.12, [(0, -.3), (0, -.7)], [(-.2, -.5), (.2, -.5)], [(.18, .14), (.58, .54)], [(.34, .58), (.6, .58), (.6, .32)],
                                                     [(-.18, .14), (-.58, .54)], [(-.36, .58), (-.6, .58), (-.6, .34)], [(-.44, .16), (-.2, .4)])), "slate")


def asclepius():
    snake = stroke(spline([(.16, .54), (.4, .42), (.3, .2), (-.16, .1), (-.36, -.06), (-.18, -.22), (.18, -.3), (.26, -.44), (.06, -.56), (-.16, -.6)]), .135)
    rod = union(rbox(-.065, -.68, .065, .6, .04), ell(0, .6, .11))
    return union(rod.difference(stroke(spline([(.3, .2), (-.16, .1), (-.36, -.06)]), .23)), snake, ell(.2, .54, .12, .09))


button("⚕", asclepius, "royal")


# ---------------------------------------------------------------- math, punctuation, currency

solid("✖", union(rotated(rbox(-.95, -.2, .95, .2, .06), 45), rotated(rbox(-.95, -.2, .95, .2, .06), -45)))
solid("➕", union(rbox(-.86, -.21, .86, .21, .06), rbox(-.21, -.86, .21, .86, .06)))
solid("➖", rbox(-.86, -.21, .86, .21, .06))
solid("➗", union(rbox(-.86, -.17, .86, .17, .06), ell(0, .6, .23), ell(0, -.6, .23)))
solid("🟰", union(rbox(-.84, .14, .84, .5, .06), rbox(-.84, -.5, .84, -.14, .06)))


def wire(ch, path, r=.12, color="indigo", closed=False):
    @emoji(ch)
    def draw(c):
        Model(c, 0, 0, 0, (-8, 8, 0)).tube(path(), r, paint(color), closed)


def loop(n):
    """A string running left to right through n loops, passing over itself."""
    a, b, R_, k = (.46, .55, .44, .2) if n == 1 else (.34, .34, .3, .17)
    over = .2 if n == 1 else .1
    t = np.linspace(-(1+over)*math.pi, (2*n-1+over)*math.pi, 50*n)
    return np.c_[a*(t/math.pi-n+1) - b*np.sin(t), -R_*np.cos(t), -k*np.sin(t)].tolist()


wire("➰", lambda: loop(1), .13)
wire("➿", lambda: loop(2), .095)
wire("♾", lambda: [(.78*math.cos(t)*k, 1.02*math.sin(t)*math.cos(t)*k, .14*math.sin(t)) for t in np.linspace(0, 2*math.pi, 120, endpoint=False) for k in [1.06/(1+.35*math.sin(t)**2)]], .13, closed=True)
wire("〰", lambda: [(x, .15*math.sin(x*2*math.pi/.82), 0) for x in np.linspace(-.82, .82, 80)], .115)

solid("❗", lambda: bang(0, 0, 1.84, .56), "red")
solid("❕", lambda: bang(0, 0, 1.84, .56), "white")
solid("❓", lambda: text("?", 0, 0, 1.84), "red")
solid("❔", lambda: text("?", 0, 0, 1.84), "white")
solid("‼", lambda: union(bang(-.4, 0, 1.84, .54), bang(.4, 0, 1.84, .54)), "red")
solid("⁉", lambda: union(bang(-.62, 0, 1.8, .5), text("?", .3, 0, 1.8, 1.16)), "red")
solid("💲", lambda: text("$", 0, 0, 1.88, 1.3), "green")
solid("💱", lambda: [(text("$", -.46, .42, 1.02, .8), "green"), (text("¥", .46, -.42, .98, .84), "orange"),
                    (moved(rotated(arrow([(-.3, 0), (.0, 0)], .24, .62, .36), -45), .5, .48), "blue"), (moved(rotated(arrow([(-.3, 0), (.0, 0)], .24, .62, .36), 135), -.5, -.48), "blue")], bevel=.05)


# ---------------------------------------------------------------- other symbols

CHECK = soften(LineString([(-.46, .0), (-.13, -.36), (.48, .44)]).buffer(.15, join_style="mitre", cap_style="flat"), .035)
CROSS = soften(union(LineString([(-.45, -.45), (.45, .45)]).buffer(.15, cap_style="flat"), LineString([(-.45, .45), (.45, -.45)]).buffer(.15, cap_style="flat")), .03)
button("✅", CHECK, "green")
button("☑", CHECK, "slate")
button("❎", CROSS, "green")
solid("❌", moved(CROSS, 0, 0, 1.66), "red")
solid("✔", soften(union(swoosh([(-.74, -.02), (-.52, -.18), (-.24, -.66)], [.3, .34, .3]), swoosh([(-.24, -.66), (.1, .05), (.76, .78)], [.3, .28, .16])), .02))
button("✳", lambda: lines(.18, *[[(-.58*math.cos(a), -.58*math.sin(a)), (.58*math.cos(a), .58*math.sin(a))] for a in np.arange(4)*math.pi/4]), "green")
button("✴", lambda: star(0, 0, .72, .36, 8, soft=.012), "orange")


def sparkle(r=.7, power=3.6):
    """Four-pointed star with hollow sides."""
    a = np.linspace(0, math.pi/2, 13)
    q = np.array([(r*math.cos(t)**power, r*math.sin(t)**power) for t in a])
    p = np.vstack([q @ np.array([[math.cos(b), math.sin(b)], [-math.sin(b), math.cos(b)]]) for b in np.arange(4)*math.pi/2])
    return soften(Polygon(p).buffer(.05), .01)


button("❇", sparkle, "green")
for _c, _t in (("©", "C"), ("®", "R")):
    solid(_c, lambda t=_t: union(ringed(0, 0, .82, .2), text(t, .02 if t == "R" else -.02, 0, .84)))
solid("™", lambda: text("TM", 0, .0, .98, 1.86))
solid("〽", lambda: soften(LineString([(-.8, -.12), (-.42, .56), (.0, .0), (.3, .5), (.8, -.68)]).buffer(.15, join_style="mitre", cap_style="flat"), .03), "gold")


@emoji("⭕")
def circle(c):
    Model(c, 0, 0, 0, (-8, 8, 0)).ring(0, 0, 0, .75, .17, paint("red"), rot=(90, 0, 0))


@emoji("♻")
def recycle(c):
    m = Model(c, 0, 0, 0, (-8, 8, 0))
    a = arrow([(-.36, -.62), (-.66, -.62), (-.8, -.4), (-.5, .12)], .34, .8, .42)
    for k in range(3):
        m.slab(moved(rotated(a, 120*k), 0, -.07, .96), .2, paint("green"), bevel=.05)


@emoji("⚜")
def fleur(c):
    m = Model(c, 0, 0, 0, (-6, 10, 0))
    side = swoosh([(.08, -.14), (.22, .16), (.5, .4), (.76, .28), (.76, .0), (.6, -.06)], [.1, .22, .3, .3, .2, .12])
    foot = swoosh([(.06, -.26), (.2, -.46), (.4, -.56), (.5, -.44)], [.14, .2, .16, .1])
    for k in (-1, 1):
        m.slab(mirrored(side, k), .22, paint("gold"), bevel=.09)
        m.slab(mirrored(foot, k), .18, paint("gold"), bevel=.07)
    m.slab(blob((0, .94), (.2, .56), (.23, .3), (.1, -.14), (-.1, -.14), (-.23, .3), (-.2, .56)), .32, paint("gold"), bevel=.13)
    m.slab(blob((0, -.92), (.15, -.6), (.1, -.24), (-.1, -.24), (-.15, -.6)), .28, paint("gold"), bevel=.1)
    m.slab(rbox(-.36, -.28, .36, -.08, .08), .38, paint("gold"), bevel=.08)


@emoji("🔱")
def trident(c):
    m = Model(c, 0, 0, 0, (-6, 10, 0))
    p = spline([(0, -.38), (.42, -.24), (.62, .1), (.6, .52)], n=10)
    for k in (-1, 1):
        m.tube([(x*k, y, 0) for x, y in p], .095, paint("gold"))
        m.slab(moved(poly((0, .36), (.21, -.12), (0, -.04), (-.21, -.12), r=.015), k*.6, .56), .16, paint("gold"), bevel=.06)
    m.tube([(0, -.86, 0), (0, .5, 0)], .1, paint("gold"))
    m.slab(moved(poly((0, .42), (.24, -.12), (0, -.03), (-.24, -.12), r=.015), 0, .52), .18, paint("gold"), bevel=.07)
    m.ball(0, -.38, 0, (.19, .15, .19), paint("gold"))
    m.ball(0, -.84, 0, .13, paint("gold"))


@emoji("📛")
def badge(c):
    crown = [(-.86, .0), (-.76, .8), (-.4, .4), (0, .96), (.4, .4), (.76, .8), (.86, .0)]
    g = soften(union(ell(0, -.06, .87, .82), poly(*crown)), .04)
    m, ob, z = plate(c, "red", g, s=1)
    m.slab(rbox(-.58, -.46, .58, .12, .07), .07, white_on("red"), z=z+.02, bevel=.03)
    m.slab(union(rbox(-.4, -.1, .4, -.01, .03), rbox(-.4, -.32, .16, -.23, .03)), .03, paint("slate"), z=z+.065, bevel=.01)


@emoji("🔰")
def beginner(c):
    m = Model(c, 0, 0, 0, (-6, 0, 0))
    out = poly((0, .56), (.86, .92), (.86, -.36), (0, -.94), r=.03)
    inn = poly((.045, .44), (.76, .74), (.76, -.31), (.045, -.8), r=.03)
    for k, col in ((-1, "yellow"), (1, "green")):
        m.slab(mirrored(out, k), .16, tint("#3C4A96"), rot=(0, k*18, 0), bevel=.04)
        m.slab(mirrored(inn, k), .1, paint(col), z=0, loc=(k*.03, 0, .09), rot=(0, k*18, 0), bevel=.035)


@emoji("🫟")
def splat(c):
    arms = [(68, .76, .17), (22, .8, .14), (-32, .74, .2), (-78, .62, .13), (-122, .82, .18), (172, .72, .15), (126, .84, .19)]
    g = [ell(0, 0, .36, .33)]
    for a, L, r in arms:
        x, y = math.cos(math.radians(a)), math.sin(math.radians(a))
        g += [stroke([(0, 0), (x*L, y*L)], r*1.5), ell(x*L, y*L, r)]
    c.puff(union(*g).buffer(.12).buffer(-.17).buffer(.05), paint("purple"), .6)
    for x, y, r in ((.76, .74, .13), (-.86, -.34, .09), (.26, -.88, .1)):
        c.puff(ell(x, y, r), paint("purple"), .9)


# ---------------------------------------------------------------- keycaps, letters, Japanese buttons

for _c in "0123456789#*":
    button(_c+"\u20e3", lambda t=_c: text(t, 0, 0, 1.06 if t != "*" else .86, 1.0), "slate")
button("🔟", lambda: text("10", 0, 0, .92, 1.22), "slate")


def four(s, h=.5):
    return union(*[text(t, x, y, h*(.78 if t in "ac" else 1), .56) for t, (x, y) in zip(s, ((-.33, .34), (.33, .34), (-.33, -.34), (.33, -.34)))])


button("🔠", lambda: four("ABCD"), "slate")
button("🔡", lambda: union(text("a", -.33, .3, .4), text("b", .33, .37, .54), text("c", -.33, -.41, .4), text("d", .33, -.34, .54)), "slate")
button("🔢", lambda: four("1234", .52), "slate")
button("🔣", lambda: four("〒♪&%", .54).buffer(.014), "slate")
button("🔤", lambda: text("abc", 0, .03, .66, 1.4), "slate")
DENSE = "指割無禁営満得祝秘"          # thinned a little so the gaps stay open when small
for _c, _t, _k, _h, _w in (("🅰", "A", "red", .96, 1.2), ("🆎", "AB", "red", .8, 1.36), ("🅱", "B", "red", .96, 1.2), ("🅾", "O", "red", .96, 1.2), ("🆑", "CL", "red", .8, 1.3),
                           ("🆒", "COOL", "slate", .68, 1.46), ("🆓", "FREE", "slate", .68, 1.42), ("ℹ", "i", "slate", 1.06, 1), ("🆔", "ID", "purple", .84, 1.2),
                           ("🆕", "NEW", "slate", .7, 1.44), ("🆖", "NG", "slate", .78, 1.34), ("🆗", "OK", "slate", .78, 1.34), ("🅿", "P", "royal", 1.0, 1.2),
                           ("🆘", "SOS", "red", .72, 1.42), ("🆙", "UP!", "slate", .74, 1.4), ("🆚", "VS", "orange", .78, 1.34), ("🈁", "ココ", "slate", .6, 1.36),
                           ("🈂", "サ", "royal", .98, 1.2), *[(a, b, k, 1.14, 1.14) for a, b, k in (("🈷", "月", "orange"), ("🈶", "有", "orange"), ("🈯", "指", "green"),
                            ("🈹", "割", "red"), ("🈚", "無", "orange"), ("🈲", "禁", "red"), ("🈸", "申", "orange"), ("🈴", "合", "red"), ("🈳", "空", "royal"),
                            ("🈺", "営", "orange"), ("🈵", "満", "red"))]):
    button(_c, lambda t=_t, h=_h, w=_w: text(t, 0, 0, h, w, bold=-.013 if t in DENSE else 0), _k)
for _c, _t, _k, _h in (("Ⓜ", "M", "royal", .8), ("🉐", "得", "red", 1.08), ("🉑", "可", "orange", 1.04), ("㊗", "祝", "red", 1.08), ("㊙", "秘", "red", 1.08)):
    button(_c, lambda t=_t, h=_h: text(t, 0, 0, h, 1.12, bold=-.013 if t in DENSE else 0), _k, shape=disc(.87))


# ---------------------------------------------------------------- geometric shapes

SHADE = {**{k: paint(k) for k in ("red", "orange")}, "yellow": paint("#FFC60A"), "green": paint("green"), "blue": paint("#2C63D2"), **{k: paint(k) for k in ("purple", "brown")}, "black": "dark", "white": "white"}
for _s, _n in (("🔴🟠🟡🟢🔵🟣🟤⚫⚪", "round"), ("🟥🟧🟨🟩🟦🟪🟫⬛⬜", "square")):
    for _c, _k in zip(_s, SHADE.values()):
        if _n == "round":
            emoji(_c)(lambda c, k=_k: c.puff(ell(0, 0, .91), k, .7))
        else:
            emoji(_c)(lambda c, k=_k: Model(c, 0, 0, 0, (-7, 9, 0)).slab(rbox(-.88, -.88, .88, .88, .12), .26, k, bevel=.09))
for _s, _r in (("◼◻", .74), ("◾◽", .58), ("▪▫", .44)):
    for _c, _k in zip(_s, ("dark", "white")):
        emoji(_c)(lambda c, k=_k, r=_r: Model(c, 0, 0, 0, (-7, 9, 0)).slab(rbox(-r, -r, r, r, .1), .24, k, bevel=.08))
for _s, _r in (("🔶🔷", .97), ("🔸🔹", .66)):
    for _c, _k in zip(_s, (SHADE["orange"], SHADE["blue"])):
        emoji(_c)(lambda c, k=_k, r=_r: gem(Model(c, 0, 0, 0, (-5, 7, 0)), [(0, r), (-r, 0), (0, -r), (r, 0)], k, r*.4))
for _c, _k in (("🔺", 1), ("🔻", -1)):
    emoji(_c)(lambda c, k=_k: gem(Model(c, 0, 0, 0, (-5, 7, 0)), [(0, .74*k), (-.82*k, -.66*k), (.82*k, -.66*k)], SHADE["red"], .32, .45))


@emoji("💠")
def diamond_dot(c):
    m = Model(c, 0, 0, 0, (-5, 7, 0))
    m.slab(rotated(rbox(-.67, -.67, .67, .67, .08), 45), .2, tint("#3F6FDC"), bevel=.06)
    for a in range(4):
        x, y = .43*math.cos(a*math.pi/2), .43*math.sin(a*math.pi/2)
        gem(m, [(x, y+.36), (x-.36, y), (x, y-.36), (x+.36, y)], "water", .2, .5, z=.1)
    m.ball(0, 0, .16, (.15, .15, .1), "white")


@emoji("🔘")
def radio(c):
    m = Model(c, 0, 0, 0, (-7, 9, 0))
    m.slab(disc(.87), .24, tint("#7C8FBE"), bevel=.09)
    m.slab(ringed(0, 0, .57, .1), .04, tint("#4A5688"), z=.12, bevel=.015)
    m.ball(0, 0, .12, (.5, .5, .2), "white")


for _c, _a, _b in (("🔳", "white", "dark"), ("🔲", "dark", "white")):
    @emoji(_c)
    def framed(c, a=_a, b=_b):
        m = Model(c, 0, 0, 0, (-7, 9, 0))
        m.slab(rbox(-.88, -.88, .88, .88, .12), .24, a, bevel=.08)
        m.slab(rbox(-.52, -.52, .52, .52, .06), .12, b, z=.13, bevel=.05)


# ---------------------------------------------------------------- flags

FIELD = rbox(-1, -1, 1, 1, .001)
PALE = "#F1F4FF"


def stripes(*colors):
    n = len(colors)
    return [(rbox(-1, .62-1.24*(i+1)/n-.002, 1, .62-1.24*i/n, .0005), k) for i, k in enumerate(colors)]


@emoji("🏁")
def chequered(c):
    n, r = 6, 4
    squares = union(*[rbox(-.9+1.8*i/n, -.62+1.24*j/r, -.9+1.8*(i+1)/n, -.62+1.24*(j+1)/r, .0005) for i in range(n) for j in range(r) if (i+j) % 2])
    flag(c, picture([(FIELD, PALE), (squares, DARK)]), pole=True)


def skull():
    bone = union(capsule((-.34, -.3), (.34, .06), .05), *[ell(x, y, .08) for x, y in ((-.4, -.27), (-.34, -.37), (.4, .03), (.34, .13))])
    head = union(ell(0, .16, .27, .25), rbox(-.15, -.2, .15, .06, .05))
    holes = union(ell(-.115, .12, .075, .085), ell(.115, .12, .075, .085), poly((0, .04), (-.04, -.03), (.04, -.03)))
    bones = affinity.translate(union(bone, mirrored(bone)), 0, -.12)
    return [(bones, PALE), (head.buffer(.035), DARK), (head, PALE), (holes, DARK), (union(*[rbox(x-.011, -.21, x+.011, -.1, .001) for x in (-.06, 0, .06)]), DARK)]


emoji("🏴")(lambda c: flag(c, picture([(FIELD, DARK)]), pole=True))
emoji("🏳")(lambda c: flag(c, picture([(FIELD, "#CDD5EA")]), pole=True))
emoji("🏴\u200d☠")(lambda c: flag(c, picture([(FIELD, DARK)] + [(moved(g, 0, .05, 1.1), k) for g, k in skull()]), pole=True))
emoji("🏳\u200d🌈")(lambda c: flag(c, picture(stripes("#EC4632", "#F98F2C", "#FFD72E", "#4FA55A", "#4C7FE0", "#8E56CC"))))
emoji("🏳\u200d⚧")(lambda c: flag(c, picture(stripes("#7CC6F6", "#F7A3B8", PALE, "#F7A3B8", "#7CC6F6"))))


@emoji("🚩")
def pennant(c):
    m = Model(c, 0, 0, 0, (0, -6, 0))
    m.tube([(-.72, -.93, 0), (-.72, .82, 0)], .065, "steel")
    m.ball(-.72, .87, 0, .1, "gold")
    cloth(m, picture([(FIELD, "#D9281A")]), 1.66, 1.3, .13, .16, wave=.13, taper=.96)


@emoji("🎌")
def crossed(c):
    art = svg(ART/"jp.svg")
    for k in (1, -1):
        m = Model(c, 0, -.36, -.1*k, (0, 0, k*13))
        m.tube([(0, -.6, 0), (0, 1.2, 0)], .05, "steel")
        m.ball(0, 1.23, 0, .085, "gold")
        cloth(m, art, .76, .66, -k*.4, .84, 0, wave=.07)
