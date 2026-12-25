"""The shared library: heads, eyes, brows, mouths, hands, props. Everything takes a Canvas."""
import math

from shapely import affinity

from .palette import BLUSH, BROW, EYE, INK, LINES, MOUTH, THROAT, TONGUE, WHITE
from .shapes import (arc, blob, capsule, drop, ell, heart, pill, poly, rbox, spline, star, stroke, union)

EX, EY = .335, .12                 # eye centres
PARTS = {}


def part(fn):
    PARTS[fn.__name__] = fn
    return fn


# ---------------------------------------------------------------- face

@part
def head(c, mat="yellow", r=.88):
    c.puff(ell(0, 0, r), mat)
    c.soft(-.42*r, .56*r, .34*r, .26*r, WHITE, .4)


def _side(sides):
    return {"both": (-1, 1), "left": (-1,), "right": (1,)}[sides]


@part
def eyes(c, look=(0, -1), sides="both", w=1.0, h=1.0, pupil=(1.0, 1.0), lid=0.0, y=EY, slant=0, dy=(0, 0)):
    """The MSN eye: a white pill whose lower half is one solid brown block of pupil.

    look in [-1, 1] slides the pupil to the pill's edges. w/h/pupil scale the shapes,
    lid cuts the top off, slant > 0 tilts the lids into a scowl.
    """
    for s in _side(sides):
        rx, ry, cy = .15*w, .245*h, y + dy[s > 0]
        x = s*EX
        white = pill(x, cy, rx, ry)
        if lid:
            cut = affinity.rotate(rbox(x-1, cy-1, x+1, cy+ry*(1-2*lid), .001), s*slant, origin=(x, cy+ry*(1-2*lid)))
            white = white.intersection(cut)
        qx, qy = .118*w*pupil[0], .138*h*pupil[1]
        px, py = x + look[0]*max(rx-qx-.014, 0), cy + look[1]*max(ry-qy-.016, 0)
        c.flat(white, WHITE)
        c.flat(pill(px, py, qx, qy).intersection(white.buffer(-.008)), INK)
        c.flat(ell(px-.3*qx, py+.34*qy, .3*qx, .3*qx), WHITE)
        c.rim(white, EYE, .03)


@part
def happy_eyes(c, sides="both", up=True):
    for s in _side(sides):
        a = arc(s*EX, EY-.08, .15, .19, 12, 168) if up else arc(s*EX, EY+.08, .16, .14, 195, 345)
        c.line(a, INK, .076, .4)


@part
def wink(c, side="right"):
    s = 1 if side == "right" else -1
    c.line(spline([(s*.17, EY+.02), (s*.34, EY+.07), (s*.5, EY-.02)]), INK, .074, .4)


@part
def squeezed_eyes(c):
    for s in (-1, 1):
        c.line([(s*.5, EY+.14), (s*.2, EY), (s*.5, EY-.14)], INK, .058)


@part
def flat_eyes(c):
    for s in (-1, 1):
        c.line([(s*.18, EY), (s*.5, EY)], INK, .064)


@part
def brows(c, y=.52, tilt=0.0, arch=.08, sides="both", x=.36, half=.17, dy=(0, 0)):
    """tilt > 0 is worried (inner ends up), tilt < 0 is angry."""
    for s in _side(sides):
        o = dy[0] if s < 0 else dy[1]
        c.line(spline([(s*(x-half), y+tilt+o), (s*x, y+arch+o), (s*(x+half), y-tilt+o)]), BROW, .078, .7)


@part
def smile(c, w=.38, depth=.22, y=-.36, x=0, color=MOUTH):
    c.line(arc(x, y, w, depth, 188, 352), color, .072, .4)
    if w > .3:                    # dimples
        for s in (-1, 1):
            c.line([(x+s*(w+.03), y+.01), (x+s*(w-.05), y-.0)], color, .04, .4)


@part
def frown(c, w=.38, depth=.2, y=-.62, x=0):
    c.line(arc(x, y, w, depth, 12, 168), MOUTH, .072, .4)


@part
def flat_mouth(c, w=.31, y=-.55, dy=0):
    c.line([(-w, y-dy), (w, y+dy)], MOUTH, .072)


@part
def open_smile(c, w=.54, y=-.15, sag=.14, h=.5, teeth=1.0, lines=False):
    """MSN's :D - a crescent with upturned corners. teeth=1 fills it, less shows the throat."""
    m = blob((-w, y+.02), (-w*.5, y-sag*.8), (0, y-sag), (w*.5, y-sag*.8), (w, y+.02), (w*.94, y-h*.42), (w*.55, y-h*.86),
             (0, y-h), (-w*.55, y-h*.86), (-w*.94, y-h*.42))
    c.flat(m, WHITE if teeth == 1 else THROAT)
    if teeth < 1:
        c.flat(ell(0, y-h*1.04, w*.5, h*.3).intersection(m), TONGUE)
        c.flat(m.difference(affinity.translate(m, 0, -h*teeth)).intersection(
            rbox(-w*.86, -2, w*.86, y+1, .001)), WHITE)
    if lines:
        for x in (-.36, -.18, 0, .18, .36):
            c.flat(stroke([(x, y+.05), (x*.9, y-h)], .012).intersection(m), "#C9B49A")
    c.rim(m, MOUTH, .042)


@part
def squiggle(c, x=0, y=-.44, s=1.0):
    """MSN :S mouth."""
    c.line(spline([(x-.32*s, y+.1*s), (x-.26*s, y-.1*s), (x-.1*s, y-.13*s), (x+.02*s, y), (x+.16*s, y+.07*s), (x+.3*s, y+.02*s), (x+.33*s, y-.13*s)]),
           MOUTH, .07, .25)


@part
def o_mouth(c, rx=.14, ry=.19, y=-.45, teeth=False):
    m = ell(0, y, rx, ry)
    c.flat(m, THROAT)
    if teeth:
        c.flat(rbox(-1, y+ry*.55, 1, y+1, .01).intersection(m), WHITE)
    c.flat(ell(0, y-ry*.85, rx*.7, ry*.5).intersection(m), TONGUE)
    c.rim(m, THROAT, .036)


@part
def kiss_mouth(c, x=.02, y=-.4):
    c.line(spline([(x-.06, y+.15), (x+.09, y+.1), (x, y+.01), (x+.09, y-.07), (x-.06, y-.14)]), MOUTH, .058, .4)


@part
def tongue(c, x=0, y=-.42, s=1.0, rot=0):
    with c.at(x, y, s, rot):
        c.puff(blob((-.18, .06), (0, .08), (.18, .06), (.19, -.2), (0, -.37), (-.19, -.2)), "tongue", .7)
        c.line([(0, .02), (0, -.18)], LINES["tongue"], .028, .5)


@part
def blush(c, x=.56, y=-.12, r=.26, alpha=.72):
    for s in (-1, 1):
        c.soft(s*x, y, r, r*.8, BLUSH, alpha)


# ---------------------------------------------------------------- props

@part
def heart_shape(c, x=0, y=0, s=1.0, rot=0, mat="red"):
    c.puff(heart(x, y, s, rot), mat, .75)
    a = math.radians(rot)
    gx, gy = -.46*s, .42*s
    c.soft(x+gx*math.cos(a)-gy*math.sin(a), y+gx*math.sin(a)+gy*math.cos(a), .26*s, .2*s, WHITE, .75)


@part
def star_shape(c, x=0, y=0, s=1.0, rot=0, mat="gold"):
    with c.at(x, y, s, rot):
        c.puff(star(0, -.04, 1, .46, soft=.05), mat, .8)


@part
def flame(c, mat="red", mid="orange"):
    c.puff(blob((-.1, .93), (.14, .62), (.2, .32), (.36, .5), (.38, .7), (.6, .3), (.68, -.2), (.5, -.66), (0, -.88), (-.5, -.66), (-.68, -.2),
                (-.56, .16), (-.42, .34), (-.36, .06), (-.14, .4)), mat, .8)
    c.puff(blob((.02, .4), (.14, .1), (.3, .12), (.42, -.2), (.34, -.62), (0, -.8), (-.38, -.62), (-.46, -.24), (-.3, -.06), (-.16, 0)), mid, .7)
    c.puff(blob((.02, -.02), (.2, -.36), (.18, -.66), (0, -.76), (-.2, -.66), (-.22, -.4)), "sun", .7)


