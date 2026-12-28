"""Flat drawings for the few things that the 3D ones build in a way which has no good outline, in their place and of their shape."""
import numpy as np

from emoji import REGISTRY, key
from emojikit.props import Model
from icons import DRAWN
from emojikit.shapes import *
from emojikit.signs import rotated

DEEP = "#8C9BC8"                                            # lines on steel and paper


def own(what):
    def deco(fn):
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
