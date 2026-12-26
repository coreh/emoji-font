"""Minesweeper: tiles, what can lie on them, the counter's digits, the button with the face, and the frame around it all."""
from emojikit import parts
from . import *
from . import TILE, piece
from emojikit.palette import shiny

STONE, FLOOR, GROOVE = "#B9C6E2", "#CBD5EA", "#9DAACB"
NUMBERS = {1: "#2F6FE0", 2: "#2E9A48", 3: "#E8402E", 4: "#2A2F96", 5: "#96281E", 6: "#1C9AA6", 7: "#2B2D3A", 8: "#7D87A3"}
FULL = rbox(-.96, -.96, .96, .96, .012)


def covered(c):
    """A stone nobody has turned over yet."""
    m = Model(c)
    m.slab(FULL, .1, tint(GROOVE), z=-.2, bevel=.01)
    m.slab(rbox(-.94, -.94, .94, .94, .1), .5, tint(STONE), bevel=.17)
    return m


def opened(c, color=FLOOR):
    m = Model(c)
    m.slab(FULL, .1, tint(GROOVE), z=-.05, bevel=.01)
    m.slab(rbox(-.925, -.925, .925, .925, .03), .06, tint(color), z=0, bevel=.02)
    return m


def digit(c, n, z=.1):
    Model(c, 0, 0, z).slab(text(str(n), 0, 0, 1.24, bold=.03), .2, paint(NUMBERS[n]), bevel=.075)


def question(c, z=.35, color="blue"):
    Model(c, 0, 0, z).slab(text("?", 0, 0, 1.2, bold=.03), .2, paint(color), bevel=.075)


def flag(c, z=.35):
    m = Model(c, 0, 0, z)
    m.slab(union(rbox(-.5, -.76, .5, -.58, .05), rbox(-.3, -.6, .3, -.44, .04)), .22, "dark", bevel=.06)
    m.slab(rbox(-.07, -.5, .07, .76, .05), .2, "dark", bevel=.06)
    m.slab(poly((.08, .78), (.08, -.06), (-.66, .36), r=.03), .22, "red", z=.06, bevel=.08)


def mine(c, z=.3):
    m = Model(c, 0, 0, z)
    m.slab(union(*[rotated(rbox(-.8, -.075, .8, .075, .06), a) for a in (0, 45, 90, 135)]), .16, "dark", bevel=.06)
    m.ball(0, 0, 0, (.54, .54, .4), shiny("dark", .55))
    m.slab(ell(-.2, .2, .11), .04, "white", z=.37, bevel=.015)


def cross(c, z=.85):
    Model(c, 0, 0, z).slab(union(stroke([(-.66, -.66), (.66, .66)], .2), stroke([(-.66, .66), (.66, -.66)], .2)), .14, "red", bevel=.05)


for _n in range(1, 9):
    piece(f"tile-{_n}", TILE)(lambda c, n=_n: (opened(c), digit(c, n)))
    piece(f"number-{_n}")(lambda c, n=_n: digit(c, n))
piece("tile", TILE)(covered)
piece("tile-open", TILE)(opened)
piece("tile-flag", TILE)(lambda c: (covered(c), flag(c)))
piece("tile-question", TILE)(lambda c: (covered(c), question(c)))
piece("tile-question-open", TILE)(lambda c: (opened(c), question(c, .1)))
piece("tile-mine", TILE)(lambda c: (opened(c), mine(c)))
piece("tile-mine-hit", TILE)(lambda c: (opened(c, "#F2543E"), mine(c)))
piece("tile-mine-wrong", TILE)(lambda c: (opened(c), mine(c), cross(c)))
for _k, _f in dict(mine=mine, flag=flag, question=question, cross=cross).items():
    piece(_k)(_f)


# ---------------------------------------------------------------- the face

def oh(c):
    parts.head(c); parts.eyes(c, look=(0, 0), h=1.05); parts.o_mouth(c, .2, .24, -.44)


def lost(c):
    parts.head(c); parts.cross_eyes(c, .13, w=.085); parts.frown(c)


def happy(c):
    parts.head(c); parts.eyes(c); parts.smile(c)


def button(c, face, down=False):
    m = Model(c)
    m.slab(FULL, .1, tint(GROOVE), z=-.2, bevel=.01)
    m.slab(rbox(-.93, -.93, .93, .93, .1), .12 if down else .4, tint(FLOOR if down else STONE), z=-.1 if down else 0, bevel=.05 if down else .14)
    draw(c, face, .03 if down else 0, -.03 if down else 0, .8, .45)


for _k, _f in dict(smile=happy, oh=oh, cool="😎", dead=lost).items():
    piece(f"face-{_k}", TILE)(lambda c, f=_f: button(c, f))
piece("face-pressed", TILE)(lambda c: button(c, happy, True))


# ---------------------------------------------------------------- the counters

LED = (.52, .96, .0)
SEGMENTS = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcdfg", "minus": "g", "blank": ""}


def segments():
    w, h, t, e = .32, .74, .085, .025                      # half width, half height, half thickness, gap
    bar = lambda y: poly((-w+e, y), (-w+t+e, y+t), (w-t-e, y+t), (w-e, y), (w-t-e, y-t), (-w+t+e, y-t))
    post = lambda x, a, b: poly((x, a+e), (x-t, a+t+e), (x-t, b-t-e), (x, b-e), (x+t, b-t-e), (x+t, a+t+e))
    return dict(a=bar(h), d=bar(-h), g=bar(0), b=post(w, 0, h), c=post(w, -h, 0), f=post(-w, 0, h), e=post(-w, -h, 0))


def led(c, on):
    m = Model(c)
    m.slab(rbox(-.52, -.96, .52, .96, .012), .1, tint("#1A0D11"), bevel=.01)
    for k, g in segments().items():
        lit = k in on
        m.slab(g, .07 if lit else .03, tint("#FF3A26", "#E02412", "#FF9A84") if lit else tint("#3C171B"), z=.07 if lit else .055, bevel=.025 if lit else .01)


for _k, _v in SEGMENTS.items():
    piece(f"led-{_k}", LED)(lambda c, v=_v: led(c, v))


# ---------------------------------------------------------------- frames to stretch: only the middle third of each side may grow

def panel(c):
    Model(c).slab(rbox(-.96, -.96, .96, .96, .12), .4, tint("#C9D3EA"), bevel=.15)


def well(c):
    """The edge of a sunken field; the middle is empty."""
    m = Model(c)
    m.slab(rbox(-.96, -.96, .96, .96, .1).difference(rbox(-.76, -.76, .76, .76, .03)), .2, tint("#97A5C8"), bevel=.09)


piece("panel", (.96, .96, .12))(panel)
piece("well", (.96, .96, .1))(well)
