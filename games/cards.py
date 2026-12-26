"""The front of the cards. The print is drawn in faces.py; here are the paper it goes on, the jokers, and the marks on an empty table."""
from emojikit import parts
from emojikit.palette import RAMPS, shiny
from emojikit.kitchen import rich as rich_
from . import *
from . import CARD, outline, piece
from .faces import SHAPE


@piece("paper", CARD)
def paper(c):
    Model(c).slab(outline(CARD), .1, "white", bevel=.03)


def cap(c, one, two, three):
    """A jester's cap with three horns and bells, checked in two colours, over a frilled band."""
    m = Model(c, 0, 0, .1)
    bell = lambda x, y, z: (m.ball(x, y, z, .14, shiny("gold", .6)), m.slab(union(rbox(x-.07, y-.05, x+.07, y-.02, .01), ell(x, y-.05, .03)), .03, "dark", z=z+.13, bevel=.01))
    for k, a, b in ((-1, one, two), (1, two, one)):
        horn = blob((k*.06, .42), (k*.5, .32), (k*.82, .4), (k*1.12, .06), (k*1.2, .3), (k*.98, .92), (k*.5, 1.12), (k*.06, .95))
        ob = m.slab(horn, .5, a, bevel=.2)
        check = [rotated(rbox(x-.11, y-.11, x+.11, y+.11, .01), 45) for x in np.arange(-1.6, 1.7, .22) for y in np.arange(-1.6, 1.7, .22) if round((x+y)/.22) % 2 == 0]
        m.print(ob, [(union(*check).intersection(horn.buffer(-.03)).intersection(ell(k*.95, .35, .5)), RAMPS[b][1])])
        bell(k*1.17, .06, .2)
    mid = blob((-.44, .45), (-.4, .95), (-.06, 1.52), (.12, 1.5), (.4, .95), (.44, .45))
    ob = m.slab(mid, .62, three, z=.12, bevel=.26)
    m.print(ob, [(union(*[ell(x, y, .06) for x, y in ((-.16, .9), (.14, .86), (0, 1.12), (.04, 1.34), (-.02, .68), (-.3, .66), (.28, .64))]), "#FFE27A")])
    bell(.04, 1.57, .25)
    band = arc(0, -.35, .86, .9, 35, 145, 11)
    m.slab(union(*[ell(x, y-.06, .1) for x, y in band]), .3, "white", z=.56, bevel=.08)
    m.slab(stroke(arc(0, -.32, .86, .9, 33, 147), .15), .4, shiny("gold", .5), z=.6, bevel=.07)


def ruff(c, one, two):
    """Two rows of pointed collar with bells."""
    m = Model(c, 0, 0, -.3)
    for n, r, mat, z, o in ((9, 1.3, one, -.1, 0), (8, 1.18, two, .06, 11)):
        for i in range(n):
            a = 180 + 180*(i+.5)/n
            t = np.radians(a)
            tip = np.array((np.cos(t), np.sin(t)))
            side = np.array((-tip[1], tip[0]))
            m.slab(poly(tip*.6-side*.2, tip*.6+side*.2, tip*r+side*.0, r=.02), .16, mat if i % 2 == 0 else two if mat is one else one, z=z, bevel=.05)
            if z < 0:
                m.ball(*(tip*(r+.02)), z+.05, .07, shiny("gold", .6))


def jester(c, one, two, three, wink):
    """The joker: the smiley in cap and bells. Printed twice on the card, like the court figures it is alone and large."""
    with c.at(0, -.2, .62):
        ruff(c, one, two)
        parts.head(c)
        if wink:
            parts.wink(c, "right"); parts.eyes(c, sides="left"); parts.brows(c, .5, sides="left")
        else:
            parts.eyes(c); parts.brows(c, .5)
        parts.open_smile(c, sag=.05, h=.52, teeth=.26); parts.blush(c)
        cap(c, one, two, three)


piece("jester-red")(lambda c: jester(c, rich_("#E83A2C"), rich_("#3E78DE"), rich_("#46A84E"), False))
piece("jester-black")(lambda c: jester(c, rich_("#3A3C52"), rich_("#C9D2EA"), rich_("#7A4CC0"), True))


# ---------------------------------------------------------------- the empty table

GREEN = "#2E8B57"


def slot(c, mark=None, color="green"):
    """A place for cards: a sunken outline in the baize, with a mark if asked."""
    m = Model(c)
    m.slab(outline(CARD), .06, tint(GREEN), bevel=.02)
    m.slab(outline(CARD).difference(outline(CARD, .06)), .06, tint("#257347"), z=.04, bevel=.02)
    if mark is not None:
        m.slab(mark, .12, paint(color), z=.09, bevel=.045)


piece("slot-empty", CARD)(lambda c: slot(c))
piece("slot-redeal", CARD)(lambda c: slot(c, ell(0, 0, .46).difference(ell(0, 0, .3)), "#7FE39A"))
piece("slot-stop", CARD)(lambda c: slot(c, moved(CROSS, 0, 0, .72), "red"))
for _s in SHAPE:
    piece(f"slot-{_s}", CARD)(lambda c, s=_s: slot(c, moved(SHAPE[s], 0, 0, .36), "#257347"))
