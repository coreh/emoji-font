"""Flat drawings for the few things that the 3D ones build in a way which has no good outline, in their place and of their shape."""
import numpy as np

import sf
from emoji import REGISTRY, key
from emojikit.props import Model
from icons import DRAWN
from emojikit.shapes import *
from emojikit.signs import moved, rotated
from sf.marks import fan

DEEP = "#8C9BC8"                                            # lines on steel and paper


def own(what):
    def deco(fn):
        if what in sf.DRAWN:
            sf.DRAWN[what] = fn
        else:
            (DRAWN if what in DRAWN else REGISTRY)[what if what in DRAWN else key(what)] = fn
        return fn
    return deco


@own("user-trash")
@own("🗑️")
def basket(c):
    m = Model(c)
    m.slab(poly((-.66, .62), (.66, .62), (.5, -.92), (-.5, -.92), r=.07), .1, "steel")
    for x in (-.28, 0, .28):
        m.slab(stroke([(x*1.12, .36), (x*.86, -.66)], .11), .04, DEEP, z=.1)
    m.slab(rbox(-.8, .6, .8, .8, .09), .1, DEEP, z=.1)


def horn(c, waves=0, x=0, s=1.0):
    m = Model(c, x, 0, 0, (0, 0, 0), s)
    m.slab(union(rbox(-.7, -.3, -.1, .3, .08), poly((-.4, -.26), (.36, -.82), (.36, .82), (-.4, .26), r=.08)), .2, "#5A648C")
    for i in range(waves):
        m.slab(stroke(arc(.1, 0, .56+i*.32, .56+i*.32, -38, 38), .15), .1, "blue")


own("🔈")(lambda c: horn(c, 0, .16, 1.05))
own("🔉")(lambda c: horn(c, 1, -.04))
own("🔊")(lambda c: horn(c, 2, -.18))


@own("🔇")
def muted(c):
    horn(c, 0, .16, 1.05)
    m = Model(c, 0, 0, 1)
    m.slab(stroke([(-.72, .74), (.72, -.74)], .28), .1, "white")
    m.slab(stroke([(-.72, .74), (.72, -.74)], .15), .1, "#CE1C12", z=.1)


@own("⌨️")
def keyboard(c):
    m = Model(c)
    ob = m.slab(rbox(-.96, -.56, .96, .56, .12), .1, "steel")
    rows = [rbox(-.8+i*.27, y, -.6+i*.27, y+.18, .03) for y in (.2, -.08) for i in range(6)]
    m.print(ob, [(union(*rows, rbox(-.8, -.36, -.6, -.18, .03), rbox(-.53, -.36, .48, -.18, .03), rbox(.55, -.36, .75, -.18, .03)), "#6E7DB2")])


@own("🛟")
def lifebuoy(c):
    m = Model(c)
    band = ell(0, 0, .92).difference(ell(0, 0, .38))
    m.slab(band, .1, "white")
    m.slab(union(*[rotated(poly((0, 0), (1.2, -.42), (1.2, .42)), a) for a in (0, 90, 180, 270)]).intersection(band), .1, "#F0452E", z=.05)


@own("📖")
def open_book(c):
    m = Model(c)
    for k in (-1, 1):
        page = poly(*[(k*x, y) for x, y in ((0, .5), (.25, .62), (.6, .64), (.92, .56), (.92, -.6), (.6, -.52), (.25, -.54), (0, -.66))], r=.02)
        ob = m.slab(page, .1, "paper")
        m.print(ob, [(union(*[stroke([(k*.22, y), (k*.72, y+.02)], .07) for y in (.36, .12, -.12)]), DEEP)])
    m.slab(rbox(-.035, -.66, .035, .5, .02), .04, "blue", z=.1)


DRAWN["org.byo.Solitaire"] = DRAWN["org.byo.Solitaire@small"]


@own("org.byo.ColorPicker@small")
@own("org.byo.ColorPicker")
def crayons(c):
    m = Model(c)
    for i, k in enumerate(("#E8442E", "#F08A3C", "#F2BE2C", "#3DA35D", "#3F7BDC")):
        x = -.76+i*.38
        m.slab(poly((x-.15, .42), (x-.06, .86), (x+.06, .86), (x+.15, .42), r=.03), .1, k)
        ob = m.slab(rbox(x-.16, -.86, x+.16, .44, .04), .1, k)
        m.print(ob, [(union(rbox(x-.2, .18, x+.2, .27, .001), rbox(x-.2, -.7, x+.2, -.61, .001)), "#2A2F45")])


@own("web-browser@small")
@own("web-browser-americas@small")
@own("web-browser-asia-australia@small")
def web(c):
    """The globe under its web; the hub leans to the right."""
    m = Model(c)
    disc = ell(0, 0, .92)
    m.slab(disc, .1, "blue")
    hub, turns = np.array((.16, .5)), np.radians((-160, -122, -88, -52, -18, 40, 90, 145))
    at = lambda t, d: hub+np.array((np.cos(t), np.sin(t)))*d
    threads = [stroke([hub, at(t, 1.7)], .085) for t in turns]
    for d in (.36, .82):
        threads += [stroke([at(a+(b-a)*u, d*(1-.2*np.sin(np.pi*u))) for u in np.linspace(0, 1, 9)], .075) for a, b in zip(turns, [*turns[1:], turns[0]+2*np.pi])]
    m.slab(union(*threads).intersection(disc.buffer(-.07)), .1, "white", z=.1)


@own("🎲")
def dice(c):
    m = Model(c)
    ob = m.slab(rbox(-.82, -.82, .82, .82, .2), .1, "white")
    m.print(ob, [(union(*[ell(x*.44, y*.44, .165) for x, y in ((-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0))]), "#3A4060")])


# ---------------------------------------------------------------- balls and flags, whose marks are painted on the 3D ones

def ball(c, color, seams, ink, w=.09):
    m = Model(c)
    disc = ell(0, 0, .9)
    ob = m.slab(disc, .1, color)
    m.print(ob, [(union(*[stroke(s, w) if isinstance(s, (list, np.ndarray)) else s for s in seams]), ink)])


own("🏀")(lambda c: ball(c, "#EE7F2D", [[(-1, 0), (1, 0)], [(0, -1), (0, 1)], arc(-1.12, 0, .74, .86, -90, 90), arc(1.12, 0, .74, .86, 90, 270)], "#3A2A2A"))
own("🎾")(lambda c: ball(c, "#B9D633", [arc(-1.12, 0, .74, .9, -90, 90), arc(1.12, 0, .74, .9, 90, 270)], "#5C7A12", .12))
own("⚾")(lambda c: ball(c, "white", [*[arc(k*1.12, 0, .74, .9, 90-k*0, 270) if k > 0 else arc(k*1.12, 0, .74, .9, -90, 90) for k in (-1, 1)],
                                     *[[(k*(1.12-.74*np.cos(t))-.09, .9*np.sin(t)-.02), (k*(1.12-.74*np.cos(t))+.09, .9*np.sin(t)+.02)] for k in (-1, 1) for t in (-.7, -.35, 0, .35, .7)]], "#D8402C", .06))


@own("⚽")
def football(c):
    at = lambda r, a: (r*np.cos(np.radians(a)), r*np.sin(np.radians(a)))
    spots = [poly(*[at(.34, 90+72*i) for i in range(5)], r=.02)]
    spots += [poly(at(.7, 90+72*i-19), at(.62, 90+72*i), at(.7, 90+72*i+19), at(1.1, 90+72*i+20), at(1.1, 90+72*i-20)) for i in range(5)]
    lines = [[at(.3, 90+72*i), at(.66, 90+72*i)] for i in range(5)]
    ball(c, "white", [*spots, *lines], "#2E3450", .07)


@own("🏐")
def volleyball(c):
    turned = lambda p, a: [(x*np.cos(a)-y*np.sin(a), x*np.sin(a)+y*np.cos(a)) for x, y in p]
    seams = []
    for i in range(3):
        a = np.radians(120*i+90)
        seams += [turned(spline([(0, 0), (.3, .2), (.62, .22), (1, .05)]), a), turned(spline([(.27, -.19), (.55, -.12), (.95, -.3)]), a), turned(spline([(.13, .1), (.3, .46), (.6, .8)]), a)]
    ball(c, "#F4D35E", seams, "#3F6FC4", .07)


WAVE = spline([(-.62, .78), (-.3, .86), (.1, .7), (.5, .62), (.88, .74)])


def banner(c, marks, color):
    m = Model(c)
    down = [(x, y-1.02) for x, y in WAVE]
    ob = m.slab(Polygon([*WAVE, *down[::-1]]).buffer(-.02).buffer(.02), .1, color)
    m.print(ob, marks(WAVE))
    m.slab(rbox(-.76, -.92, -.6, .94, .07), .1, "#6E7DB2", z=.1)


own("🏳️")(lambda c: banner(c, lambda w: [], "white"))


@own("🏁")
def finish(c):
    def squares(w):
        w = np.array(w)
        x = np.linspace(w[0, 0], w[-1, 0], 6)
        y = lambda v: float(np.interp(v, w[:, 0], w[:, 1]))
        return [(union(*[Polygon([(x[i], y(x[i])-.255*j), (x[i+1], y(x[i+1])-.255*j), (x[i+1], y(x[i+1])-.255*(j+1)), (x[i], y(x[i])-.255*(j+1))]).buffer(.004) for i in range(5) for j in range(4) if (i+j) % 2]), "#2A2F45")]
    banner(c, squares, "white")


def bell(c):
    m = Model(c)
    m.slab(ell(0, -.72, .2), .06, "#D88A1E", z=-.1)
    m.slab(ell(0, .84, .11), .06, "#F9CB2E")
    side = spline([(0, .84), (.3, .76), (.5, .5), (.56, .1), (.64, -.3), (.84, -.56)])
    m.slab(Polygon([*side, (.8, -.66), (-.8, -.66), *[(-x, y) for x, y in side[::-1]]]).buffer(-.02).buffer(.05), .1, "#F9CB2E")


own("🔔")(bell)


@own("🔕")
def bell_off(c):
    bell(c)
    m = Model(c, 0, 0, 1)
    m.slab(stroke([(-.72, .74), (.72, -.74)], .28), .1, "white")
    m.slab(stroke([(-.72, .74), (.72, -.74)], .15), .1, "#CE1C12", z=.1)


@own("folder-favorites")
def favourites(c):
    from icons.kit import shut_folder, star
    shut_folder(c)
    m = Model(c, .44, -.34, 1, (0, 0, 0), .56)
    g = star(0, 0, .95, .45, soft=.04)
    m.slab(g.buffer(.13), .1, "white")
    m.slab(g, .1, "#F08A1C", z=.1)


# ---------------------------------------------------------------- pictures that need another drawing in one colour

MONO = {}


def mono(*keys):
    def deco(fn):
        for k in keys:
            MONO[k+"@small"] = fn
        return fn
    return deco


def folded_map(c, pin=False):
    m = Model(c)
    x, d = (-.9, -.3, .3, .9), (.08, -.08, .08, -.08)
    panels = [poly((x[i], .62+d[i]), (x[i+1], .62+d[i+1]), (x[i+1], -.66+d[i+1]), (x[i], -.66+d[i]), r=.02) for i in range(3)]
    m.slab(union(*panels), .1, "white")
    m.slab(union(*[stroke([(x[i], .6+d[i]), (x[i], -.64+d[i])], .09) for i in (1, 2)]), .1, "#3A4060", z=.1)
    if pin:
        g = Model(c, .16, .3, 1, (0, 0, 0), .62)
        a = np.radians(np.linspace(-32, 212, 40))
        drop = Polygon([*np.c_[.62*np.cos(a), .3+.62*np.sin(a)], (0, -.92)]).difference(ell(0, .3, .24))
        g.slab(Polygon(drop.exterior).buffer(.13), .1, "white"); g.slab(drop, .1, "#E8442E", z=.1)
    return m


mono(key("🗺️"))(lambda c: folded_map(c))
DRAWN["org.byo.Maps@small"] = lambda c: folded_map(c, True)


@own("greetingcard")
def greeting(c):
    m = Model(c)
    m.slab(poly((.3, -.72), (.92, -.6), (.92, .8), (.3, .72), r=.04), .05, "white", z=-.1)
    m.slab(rbox(-.82, -.86, .52, .86, .07), .1, "pink", z=.05)
    m.slab(heart(-.15, .02, .42), .1, "red", z=.2)


@own("🪐")
def ringed_planet(c):
    m = Model(c, 0, 0, 0, (0, 0, 24))
    band = ell(0, 0, 1.0, .34).difference(ell(0, 0, .8, .2))
    m.slab(band, .1, "crust")
    ob = m.slab(ell(0, 0, .6), .1, "gold", z=.1)
    m.print(ob, [(rbox(-.7, .2, .7, .32, .01), "#F0A040")])
    m.slab(band.intersection(rbox(-1.1, -.5, 1.1, 0, .001)).buffer(.045), .1, "white", z=.2)
    m.slab(band.intersection(rbox(-1.1, -.5, 1.1, 0, .001)), .1, "crust", z=.3)


# In one colour the unlit part of a signal would look lit.
for _n in range(3):
    MONO[f"wifi.bars.{_n}@small"] = lambda c, n=_n: Model(c).slab(moved(union(fan(n), *[stroke(arc(0, -.44, r, r, 45, 135), .05) for r in (.44, .78, 1.1)[n:]]), 0, 0, 1.1), .1, "blue")
for _n in range(1, 6):
    MONO[f"signal.bars.{_n}@small"] = lambda c, n=_n: Model(c).slab(union(*[rbox(-.9+i*.38, -.72, -.62+i*.38, (-.36+i*.28) if i < n else -.58, .05) for i in range(5)]), .1, "blue")


@mono("hifispeaker")
def floor_speaker(c):
    box = union(rbox(-.5, -.84, .5, .94, .08), rbox(-.62, -.96, .62, -.86, .03))
    for y, r in ((-.4, .32), (.24, .24), (.68, .13)):
        box = box.difference(ell(0, y, r)).union(ell(0, y, r*.4))
    Model(c).slab(box, .1, "blue")
