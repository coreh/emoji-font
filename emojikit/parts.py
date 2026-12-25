"""The shared library: heads, eyes, brows, mouths, hands, props. Everything takes a Canvas."""
import math

import numpy as np
from shapely.geometry import LineString, Polygon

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
        c.fade(white, "#5A68A8", .5, .06, 2.2)                    # shade from the lid
        iris = pill(px, py, qx, qy).intersection(white.buffer(-.008))
        c.flat(iris, INK)
        c.glint(iris, px+.1*qx, py-.75*qy, 1.05*qx, .9*qy, "#8A4A22", .28)   # barely lifted at the bottom
        c.glint(iris, px-.28*qx, py+.4*qy, .62*qx, .62*qx, WHITE, 1)       # soft highlight
        c.rim(white, EYE, .03)


@part
def happy_eyes(c, sides="both", up=True, y=EY):
    """Smiling eyes: the top half of the MSN pill as a bold arch. up=False: a shut lid's curve."""
    for s in _side(sides):
        if up:
            top = arc(s*EX, y, .145, .15, 0, 180)
            a = np.r_[[(s*EX+.15, y-.1)], top, [(s*EX-.15, y-.1)]]
        else:
            a = arc(s*EX, y+.08, .16, .14, 195, 345)
        c.line(a, INK, .072)


@part
def closed_pills(c, sides="both", y=EY, slant=0.0, sag=.05, at=-.35, w=1.0, h=1.0, lid="#C87A0C", dy=(0, 0)):
    """The MSN eye shut: the pill is still there as a lid in shadow, with the lashes resting low on it.

    at places the lash line (-1 bottom .. 1 top), slant > 0 droops its outer ends, sag bends it down (< 0: up).
    """
    for s in _side(sides):
        rx, ry, x, cy = .16*w, .235*h, s*EX, y + dy[s > 0]
        lash = cy + at*ry
        line = np.array(spline([(x-s*(rx+.02), lash+slant), (x, lash-sag), (x+s*(rx+.02), lash-slant)]))
        line = line[np.argsort(line[:, 0])]
        cover = Polygon([(-2, line[0][1]), *map(tuple, line), (2, line[-1][1]), (2, 2), (-2, 2)]).buffer(0)
        shut = pill(x, cy, rx, ry).intersection(cover)
        c.fade(shut, lid, .5, .16, 1.2)
        c.rim(shut, lid, .022)
        c.line(line, INK, .066, .35)


@part
def wink(c, side="right"):
    s = 1 if side == "right" else -1
    c.line(spline([(s*.17, EY+.02), (s*.34, EY+.07), (s*.5, EY-.02)]), INK, .07)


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
def smile(c, w=.38, depth=.22, y=-.36, x=0, color=MOUTH, lean=0):
    """Closed smile; lean lifts the right corner (negative: the left)."""
    t = np.linspace(-1, 1, 40)
    c.line(np.c_[x + w*t, y - depth*(1 - np.abs(t)**2.3) + lean*t*abs(t)], color, .066)


@part
def frown(c, w=.37, depth=.2, y=-.62, x=0):
    t = np.linspace(-1, 1, 40)
    c.line(np.c_[x + w*t, y + depth*(1 - np.abs(t)**2.3)], MOUTH, .066)


@part
def flat_mouth(c, w=.31, y=-.55, dy=0):
    c.line([(-w, y-dy), (w, y+dy)], MOUTH, .072)


@part
def open_smile(c, w=.54, y=-.15, sag=.14, h=.5, teeth=1.0, lines=False):
    """MSN's :D - a crescent with upturned corners. teeth=1 fills it, less shows the throat."""
    t = np.linspace(-1, 1, 41)
    top = np.c_[w*t, y - sag*(1 - t*t)]
    low = np.c_[w*t, y - h*np.sqrt(1 - np.abs(t)**2.5)]
    m = Polygon(np.r_[top, low[::-1][1:-1]]).buffer(-.03).buffer(.055).buffer(-.025)
    if teeth == 1:
        c.flat(m, WHITE)
        c.fade(m, "#7A86B4", .4, .12, 2)
    else:
        open_mouth(c, m)
        band = m.intersection(affinity.translate(m, 0, 0)).difference(affinity.translate(m, 0, -h*teeth))
        band = band.intersection(rbox(-2, y-h*.62, 2, 2, .001)).buffer(-.012).buffer(.012)
        c.flat(band, WHITE)
        c.fade(band, "#7A86B4", .35, 0, 2)
    if lines:
        for x in (-.36, -.18, 0, .18, .36):
            c.flat(stroke([(x, y+.05), (x*.9, y-h)], .012).intersection(m), "#C9B49A")
    c.rim(m, MOUTH, .046)


def open_mouth(c, m, tongue=.32):
    """Throat with depth and a tongue resting at the bottom."""
    x0, y0, x1, y1 = m.bounds
    c.flat(m, THROAT)
    c.fade(m, "#2C0404", .75, 0, 1.4)
    t = ell((x0+x1)/2, y0 + (y1-y0)*.02, (x1-x0)*.33, (y1-y0)*tongue).intersection(m)
    c.flat(t, TONGUE)
    c.fade(t, THROAT, 0, .5, 1.5)


@part
def snarl(c, color=MOUTH, w=.36, y=-.6):
    """Down-turned mouth with gritted teeth."""
    t = np.linspace(-1, 1, 31)
    top = np.c_[w*t, y + .25*(1 - np.abs(t)**2.4)]
    low = np.c_[w*t, y + .07*(1 - t*t)]
    m = Polygon(np.r_[top, low[::-1][1:-1]]).buffer(-.02).buffer(.045).buffer(-.015)
    c.flat(m, WHITE)
    c.fade(m, "#7A86B4", .45, .1, 2)
    mid = LineString((top+low)/2).buffer(.008).intersection(m)
    c.flat(mid, "#A88C70")
    for x in (-.2, -.07, .07, .2):
        c.flat(stroke([(x, y-.1), (x*.92, y+.3)], .015).intersection(m), "#A88C70")
    c.rim(m, color, .046)


@part
def squiggle(c, w=.36, y=-.47, a=.085):
    """MSN :S mouth: one smooth wave with the ends turned in."""
    t = np.linspace(-1, 1, 60)
    c.line(np.c_[w*t, y - a*np.sin(-t*3.9)], MOUTH, .066)


@part
def o_mouth(c, rx=.14, ry=.19, y=-.45, teeth=False):
    m = ell(0, y, rx, ry)
    open_mouth(c, m)
    if teeth:
        c.flat(rbox(-1, y+ry*.5, 1, y+1, .01).intersection(m), WHITE)
    c.rim(m, MOUTH, .044)


@part
def kiss_mouth(c, x=.02, y=-.4):
    """Puckered lips from the front: a rounded 3."""
    up, dn = arc(x, y+.065, .085, .07, 115, -75), arc(x, y-.065, .085, .07, 75, -115)
    c.line(np.r_[up, dn], MOUTH, .06)


@part
def tongue(c, x=0, y=-.42, s=1.0, rot=0):
    """Round-ended tongue hanging from the mouth line."""
    with c.at(x, y, s, rot):
        c.puff(rbox(-.18, -.2, .18, .035, .034).union(rbox(-.18, -.4, .18, -.02, .178)), "tongue", .6)
        c.line([(0, -.02), (0, -.17)], LINES["tongue"], .03)


@part
def blush(c, x=.56, y=-.12, r=.26, alpha=.72):
    for s in (-1, 1):
        c.soft(s*x, y, r, r*.8, BLUSH, alpha)


@part
def shut_eyes(c, slant=.0, y=EY, half=.17, sides="both", w=.068, sag=.05, x=EX, dy=(0, 0)):
    """Closed lids as shallow curves. slant > 0 droops the outer ends (sad), slant < 0 lifts them (cross)."""
    for s in _side(sides):
        o = y + dy[s > 0]
        c.line(spline([(s*(x-half), o+slant), (s*x, o-sag), (s*(x+half), o-slant)]), INK, w, .3)


@part
def cross_eyes(c, r=.092, y=EY+.03, w=.058):
    """X X in otherwise empty pills"""
    for s in (-1, 1):
        eye = pill(s*EX, y, .185, .265)
        c.flat(eye, WHITE)
        c.fade(eye, "#5A68A8", .4, .04, 2.2)
        c.rim(eye, EYE, .03)
        for k in (-1, 1):
            c.line([(s*EX-r, y-k*r), (s*EX+r, y+k*r)], INK, w)


@part
def spiral_eyes(c, y=EY+.05, turns=2.1, w=.046, rx=.2, ry=.3):
    """Pills wound up into spirals."""
    for s in (-1, 1):
        x, t = s*.35, np.linspace(.06, .86, 120)
        a = s*t*turns*2*math.pi + (math.pi if s < 0 else 0)
        eye = pill(x, y, rx, ry)
        c.flat(eye, WHITE)
        c.fade(eye, "#5A68A8", .4, .04, 2.2)
        k = rx + (ry-rx)*np.clip(t*1.3, 0, 1)
        c.line(np.c_[x + rx*t*np.cos(a), y + k*t*np.sin(a)], INK, w)
        c.rim(eye, EYE, .03)


@part
def puppy_eyes(c, y=.06, r=.235, wet=False):
    """Huge glossy pupils with two highlights; wet adds a rim of tears about to spill."""
    for s in (-1, 1):
        x = s*.345
        ball = pill(x, y+.04, r*.9, r*1.3)
        c.flat(ball, WHITE)
        iris = pill(x, y, r*.77, r*1.06)
        c.flat(iris, INK)
        c.fade(iris, "#9A5426", 0, .75, 2)
        if wet:
            pool = ball.intersection(rbox(x-1, y-1, x+1, y-r*.38, .001))
            c.flat(pool, "#8AD0F8")
            c.fade(pool, WHITE, .75, 0, 1)
        c.flat(ell(x-.06, y+.09, r*.32, r*.36), WHITE)
        c.flat(ell(x+.07, y-.07, r*.16), WHITE)
        c.rim(ball, EYE, .03)


@part
def open_frown(c, w=.3, y=-.66, h=.36, teeth=False, color=MOUTH):
    """Open mouth with the corners pulled down: a D lying on its flat side."""
    t = np.linspace(-1, 1, 41)
    top = np.c_[w*t, y + h*np.sqrt(1 - np.abs(t)**2.4)]
    low = np.c_[w*t, y + h*.2*(1 - t*t)]
    m = Polygon(np.r_[top, low[::-1][1:-1]]).buffer(-.02).buffer(.055).buffer(-.025)
    open_mouth(c, m, .3)
    if teeth:
        band = m.difference(affinity.translate(m, 0, -h*.3)).intersection(rbox(-2, y+h*.42, 2, 2, .001))
        c.flat(band.buffer(-.01).buffer(.01), WHITE)
    c.rim(m, color, .046)


@part
def gritted_teeth(c, w=.47, y0=-.62, y1=-.24):
    """Two rows of clenched teeth in a wide rounded box."""
    m = rbox(-w, y0, w, y1, .1)
    c.flat(m, WHITE)
    c.fade(m, "#7A86B4", .45, .1, 2)
    c.line([(.02-w, (y0+y1)/2), (w-.02, (y0+y1)/2)], "#A88C70", .018)
    for x in (-.28, -.09, .09, .28):
        c.flat(stroke([(x*w/.47, y1+.04), (x*w/.47, y0-.04)], .018).intersection(m), "#A88C70")
    c.rim(m, MOUTH, .046)


@part
def zigzag_mouth(c, w=.36, y=-.48, a=.075, n=6, color=MOUTH):
    c.line([(-w + 2*w*i/n, y + (a if i % 2 else -a)) for i in range(n+1)], color, .062)


@part
def wobbly_mouth(c, w=.36, y=-.48, a=.05, waves=2.5, color=MOUTH):
    t = np.linspace(-1, 1, 70)
    c.line(np.c_[w*t, y + a*np.sin(t*waves*math.pi)], color, .062)


def motion_arcs(c, r, a0, a1, x=0, y=0, w=.05, gap=.13, n=2, color="#7E88AC"):
    """Comic movement lines around a point, outermost longest."""
    for i in range(n):
        k = (a1-a0)*.12*(n-1-i)
        c.line(arc(x, y, r+gap*i, r+gap*i, a0+k, a1-k), color, w, .6)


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


