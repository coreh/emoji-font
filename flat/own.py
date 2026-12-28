"""Flat drawings for the few things that the 3D ones build in a way which has no good outline, in their place and of their shape."""
from emoji import REGISTRY, key
from emojikit.props import Model
from icons import DRAWN
from emojikit.shapes import *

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
