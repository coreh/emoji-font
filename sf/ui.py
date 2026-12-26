"""Shared parts of the interface signs and documents: signs in several colours, panels, the mouse pointer, sheets of paper, photos, bubbles."""
from . import SKY, family, flat, resolve, symbol, when                    # noqa: F401
from .kit import *                                                        # noqa: F401,F403
from .kit import MODE, light
from .marks import CHECK as TICK, CHEVRON, LINE, MARKS, POINTER, SLIM, STRAIGHT, TRIANGLE, WALL, dots, put, rows   # noqa: F401
from .marks import CROSS as EX, MINUS as LESS, PLUS as MORE               # noqa: F401
from .shapes import FORMS, dashes, inside, pane as _pane, soft                     # noqa: F401

RECT, SQ, TALL, ROUND = FORMS["rectangle"], FORMS["square"], FORMS["rectangle.portrait"], FORMS["circle"]
TILT = (-7, 9, 0)
PERSON = union(ell(0, .34, .3), rbox(-.56, -.62, .56, -.08, .3).union(rbox(-.56, -.62, .56, -.4, .06)))


def fit(layers, size=1.78):
    """Centre some (outline, colour) layers and bring them to the size of a free-standing sign."""
    x0, y0, x1, y1 = union(*[g for g, *_ in layers]).bounds
    k = size/max(x1-x0, y1-y0)
    return [(moved(affinity.translate(g, -(x0+x1)/2, -(y0+y1)/2), 0, 0, k), *r) for g, *r in layers]


SWAP = {**dict.fromkeys(("blue", "slate", "royal", "indigo", "#98A4C6", "#4A86E8"), "white"), "grey": "#BCD6FA"}        # signs on a panel that is filled


def lay(m, layers, z=0.0, depth=.24):
    """Slabs on one model: (outline, colour) or (outline, colour, extra height)."""
    for g, k, *up in layers:
        m.slab(g, depth, paint(k), z=z+(up[0] if up else 0), bevel=min(.065, depth*.35))
    return m


def pane(c, form, inner=(), color="slate", s=1.05, face="white"):
    """A framed white panel with coloured parts raised on it: (outline, colour) or (outline, colour, extra height)."""
    if MODE[0] == "fill" and face == "white":
        m = Model(c, 0, 0, 0, TILT, s)
        m.slab(form, .28, paint("blue" if color == "grey" else color), bevel=.08)
        return lay(m, [(g, SWAP.get(k, k), *up) for g, k, *up in inner], .13, .1)
    return lay(_pane(c, form, (), color, s=s, face=face), inner, .1, .1)


def duo(names, fn, mark=False, size=1.78):
    """A flat sign in several colours. mark: its outline also goes onto plates, badges and the like."""
    names = names.split()
    symbol(*names)(lambda c: lay(Model(c, 0, 0, 0, (-8, 12, 0)), fit(fn(), size)))
    if mark:
        put(" ".join(names), lambda: union(*[g for g, *_ in fn()]))


def panel(names, form, inner=lambda: [], over=lambda: [], color="slate", s=1.05, face="white"):
    """A framed panel with things on it: inner is set into it, over stands out and may reach beyond the frame."""
    symbol(*names.split())(lambda c: lay(pane(c, form, inner(), color, s=s, face=face), over(), .22, .16))


def mini(c, what, x=0, y=0, s=.5, z=0.0):
    """Any name or drawing, smaller and somewhere else."""
    keep, c.depth = c.depth, c.depth+z
    with c.at(x, y, s):
        (resolve(what) if isinstance(what, str) else what)(c)
    c.depth = keep


def bar(x0, y, x1, h=.13):
    return rbox(x0, y-h/2, x1, y+h/2, h*.45)


def cursor(c, x=0, y=0, s=1.0, z=.0):
    """The mouse pointer: white with a dark blue edge."""
    m = Model(c, x, y, z, TILT, s)
    m.slab(POINTER.buffer(.12), .2, paint("indigo"), bevel=.06)
    m.slab(POINTER, .12, "white", z=.12, bevel=.04)


def bust(c, x=.5, y=-.46, s=.5, z=.7, color="indigo", rim=True):
    """Head and shoulders standing in front of something."""
    m = Model(c, x, y, z, TILT, s)
    if rim:
        m.slab(PERSON.buffer(.13), .2, "white", z=-.12, bevel=.05)
    m.slab(PERSON, .3, paint(color), bevel=.09)


def leaf(c, marks=(), x=0, y=0, s=1.0, z=0.0, curl="tr", amount=.55):
    """A sheet of paper with coloured print on it: marks are (outline, "#hex") on 1.36 x 1.8."""
    mini(c, lambda c: page(c, list(marks), curl, amount), x, y, s, z)


INKS = {"blue": "#4A86E8", "slate": "#98A4C6", "red": "#EC4632", "green": "#3FA24E", "gold": "#F0B020", "dark": "#3A4060", "royal": "#4A86E8", "sky": "#8CCBF8", "white": "#FFFFFF", "orange": "#F98F2C", "purple": "#8A5CD0"}


def ink(layers):
    return [(g, INKS.get(k, k)) for g, k in layers]


def print_lines(x0, x1, ys, last=None, h=.1):
    """Lines of print between x0 and x1; the last may end early."""
    return union(*[bar(x0, y, x1 if last is None or i < len(ys)-1 else last, h) for i, y in enumerate(ys)])


SUN_, HILLS = ell(-.44, .24, .17), poly((-.8, -.52), (-.8, -.2), (-.42, .08), (-.12, -.2), (.3, .26), (.8, -.16), (.8, -.52))


def snap(c, s=1.05, tilt=TILT):
    """A snapshot in a white border: sun and hills."""
    m = Model(c, 0, 0, 0, tilt, s)
    m.slab(RECT, .2, "white", bevel=.06)
    m.slab(rbox(-.84, -.56, .84, .56, .07), .1, paint("#8CCBF8"), z=.08, bevel=.02)
    m.slab(HILLS.intersection(rbox(-.84, -.56, .84, .56, .07)), .08, paint("green"), z=.12, bevel=.025)
    m.slab(SUN_, .08, paint("yellow"), z=.12, bevel=.03)
    return m


BUBBLE = soften(union(rbox(-.94, -.5, .94, .8, .3), poly((-.62, -.3), (-.02, -.4), (-.62, -.94), r=.03)), .04)


def say(c, layers=(), color="white", ink_="indigo", side=-1):
    """Speech bubble with signs in it, centred on (0, .15)."""
    if color == "white" and MODE[0]:
        if MODE[0] == "fill":
            color, layers = "blue", [(g, SWAP.get(k, k), *up) for g, k, *up in layers]
        else:
            m = Model(c, 0, 0, .1, TILT, 1.03)
            m.slab(BUBBLE.difference(BUBBLE.buffer(-.09)), .2, light("blue"), bevel=.03)
    m = Model(c, 0, 0, 0, TILT, 1.03)
    m.slab(BUBBLE if side < 0 else mirrored(BUBBLE), .26, paint(color), bevel=.08)
    return lay(m, layers, .15, .1)


def telly(c, layers=(), body="slate", screen="#8CCBF8"):
    """Flat television with signs on its screen."""
    m = Model(c, 0, 0, 0, TILT, 1.03)
    m.slab(union(rbox(-.46, -.94, .46, -.8, .06), rbox(-.12, -.86, .12, -.5, .01)), .22, paint(body), z=-.06, bevel=.05)
    m.slab(rbox(-.96, -.68, .96, .8, .14), .24, paint(body), bevel=.06)
    m.slab(rbox(-.84, -.56, .84, .68, .07), .1, paint(screen), z=.1, bevel=.02)
    return lay(m, [(moved(g, 0, .06), *r) for g, *r in layers], .18, .1)


def plates_behind(c, n=2, w=.8, top=.72, step=.17, color="slate"):
    """Edges of further cards peeping out behind a card."""
    m = Model(c, 0, 0, -.3, TILT, 1.03)
    for i in range(n):
        k = w-.14*i
        m.slab(rbox(-k, top+i*step-.05, k, top+i*step+.06, .05), .2, paint(color if i % 2 == 0 else "grey"), z=-.1*i, bevel=.04)
