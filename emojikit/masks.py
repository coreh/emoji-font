"""Heads that wear a smiley's expressions: cats, monkeys, skulls and costume masks.

Every head here is a puff or an adopted sculpture, so eyes(), brows(), smile() ... paint onto it as onto a smiley.
"""
import numpy as np
from scipy.interpolate import LinearNDInterpolator

from . import props
from .canvas import GX, GY
from .creatures import Creature, Frame, Shape, drawn, fits, oval, point_ears, whiskers, without
from .palette import tint
from .parts import *
from .parts import _side, part
from .people import _sculpt
from .sculpt import capsule3, ellipsoid, smax, smin
from .shapes import *

BONE = "white"
SOCKET = "#23232F"


def adopt(c, ob, outline):
    """Let c.flat / c.line / eyes() paint onto a sculpted object whose silhouette is `outline`."""
    v = np.array([ob.matrix_world@v.co for v in ob.data.vertices])
    front = v[np.array([(ob.matrix_world.to_3x3()@q.normal).z for q in ob.data.vertices]) > .05]
    front = front[::max(1, len(front)//4000)]
    z = LinearNDInterpolator(front[:, :2], front[:, 2] - c.depth, fill_value=0)(GX, GY)
    c.h = np.maximum(c.h, np.nan_to_num(z))
    c.solids.append([ob, c._xf(outline), None])
    return ob


# ---------------------------------------------------------------- cat

CAT_BLACK = tint("#1D1D23", "#0B0B0F", "#474752")
CAT_WHITE = tint("#E6EBF8", "#D3DBF0", "#F6F8FF", "#8E96B4")               # pale shadows: grey under the muzzle reads as a beard
CAT_INK = "#121217"


def cat_head(c, nose=-.14, turn=0.0):
    """MSN's cat: solid black ears and a flat black cap, a white patch round the eyes that narrows between black cheeks to a muzzle, a black nose
    and short thick whiskers. The eyes, and brows up to y = .46, land on the white; open mouths go below y = -.3.
    turn > 0 looks to the left of the picture, as the original does: draw the features that much further left."""
    b, sh = Creature(c, (0, 0, 0)), Shape("x")
    point_ears(sh, (.72, .97), (.24, .5), (.82, .1), depth=.24, r=.05)
    sh.ell((0, .06, 0), (.84, .57, .5)).ell((0, -.26, .0), (.63, .53, .46), k=.2, both=True)
    sh.ell((-.8*turn, -.42, .26), (.54, .36, .38), k=.08, both=not turn)                          # the muzzle: a ledge on top, no chin
    sh.hi = np.asarray(sh.hi) + .1                                          # the blend bulges past either shape
    half = [(.42, .48), (.66, .4), (.73, .17), (.63, -.02), (.42, -.12), (.42, -.2), (.55, -.33), (.56, -.46), (.46, -.62), (.26, -.7)]
    face = blob((0, .47), *half, (0, -.72), *[(-x, y) for x, y in half[::-1]])      # wide round the eyes, black cheeks, muzzle
    if turn:
        face = affinity.translate(affinity.scale(face, 1-.7*turn, 1), -.55*turn, 0)
    b.add(sh, CAT_BLACK, [(drawn(face), CAT_WHITE)])
    b.done(fit=False, y=-.03)
    x = -turn
    snout = poly((x-.15, nose+.05), (x+.15, nose+.05), (x, nose-.11), r=.018)
    c.flat(snout, CAT_INK)
    white = affinity.translate(face, 0, -.03).buffer(-.01).difference(snout)
    c.glint(white, x, -.08, .52, .13, "#98A0B8", .6)                # the muzzle: a faint shade above it, light along its top
    c.glint(white.intersection(ell(x, -.42, .62, .27)), x, -.29, .5, .13, "#FFFFFF", 1)
    for s in (-1, 1):
        for y, dy in ((-.1, .03), (-.27, -.05)):
            c.line([(x+s*.5, nose+y+.04), (s*.92, nose+y+.04+dy)], CAT_INK, .065, .15)


@part
def cat_eyes(c, look=(0, 0), sides="both", y=.1, w=1.0, h=1.0, lid=0.0, slant=0):
    """The cat's eyes: solid black pills with a soft highlight, no white of their own."""
    for s in _side(sides):
        x = s*EX + .05*look[0]
        g = pill(x, y, .115*w, .21*h)
        if lid:
            top = y + .21*h*(1-2*lid)
            g = g.intersection(affinity.rotate(rbox(x-1, y-1, x+1, top, .001), s*slant, origin=(x, top)))
        c.flat(g, CAT_INK)
        c.glint(g, x-.035+.03*look[0], y+.07*h+.05*look[1], .06*w, .075*h, "#FFFFFF", .95)


def cat_paw(c, at, turn=0, s=1.0, floor=-.95):
    """Open front paw laid flat on something, seen from its black back: toes up and spread, foreleg cut at the floor."""
    b, sh = Creature(c, (0, 0, 0)), Shape("x", .05)
    sh.f = Frame(at, (0, 0, turn), s)
    sh.ell((0, 0, 0), (.2, .19, .09))
    sh.ell((.062, .2, 0), (.072, .12, .075), (0, 0, -6), k=.015, both=True).ell((.168, .12, -.01), (.066, .11, .07), (0, 0, -24), k=.015, both=True)
    sh.cap((0, -.1, 0), (0, -.8, -.03), .135, .15, k=.06)
    sh.f = Frame()
    sh.cut.box((0, floor-1, 0), (3, 1, 3), .01, k=.02)
    b.add(sh, CAT_BLACK, step=.012)
    b.done(fit=False)


# ---------------------------------------------------------------- skull

def skull(c):
    """Cranium with a separate jaw of teeth, about as big as a smiley."""
    jaw = blob((-.4, -.4), (0, -.36), (.4, -.4), (.36, -.74), (.2, -.88), (-.2, -.88), (-.36, -.74))
    c.puff(jaw, BONE, .8)
    head_ = blob((0, .9), (.5, .8), (.8, .42), (.78, .02), (.64, -.22), (.52, -.32), (.42, -.52), (0, -.58), (-.42, -.52), (-.52, -.32), (-.64, -.22),
                 (-.78, .02), (-.8, .42), (-.5, .8))
    c.puff(head_, BONE, .95)
    for s in (-1, 1):
        e = blob(*[(s*x, y) for x, y in ((.12, .02), (.2, .22), (.42, .27), (.58, .12), (.54, -.1), (.36, -.2), (.18, -.14))])
        c.flat(e, SOCKET)
        c.fade(e, "#6A6E94", 0, .75, 2)
    n = blob((0, -.14), (.09, -.28), (.07, -.35), (0, -.31), (-.07, -.35), (-.09, -.28))
    c.flat(n, SOCKET)
    c.line([(-.33, -.6), (.33, -.6)], SOCKET, .05, .3)
    for x in (-.24, -.08, .08, .24):
        c.line([(x, -.48), (x*.95, -.74)], SOCKET, .032, .4)


def crossbones(c, z=-.5):
    for k in (-1, 1):
        m = props.Model(c, 0, 0, z)
        p, q = (-.72, -.72*k), (.72, .72*k)
        m.tube([(*p, 0), (*q, 0)], .11, BONE)
        for (x, y) in (p, q):
            sx, sy = np.sign(x), np.sign(y)
            m.ball(x+.1*sx, y-.05*sy, 0, .155, BONE)
            m.ball(x-.05*sx, y+.1*sy, 0, .155, BONE)


# ---------------------------------------------------------------- costumes

def poo(c):
    """Soft-serve swirl; paintable."""
    mat = tint("#8A5230", "#4E2A14", "#C08A58")
    a = np.linspace(0, 2*np.pi*3.2, 110)
    t = a/a[-1]
    R = .54*(1-t)**.7
    pts = np.c_[R*np.sin(a), -.6 + 1.22*t**.92, R*np.cos(a)*.9]
    rad = .27*(1-t)**.75 + .035

    def f(P):
        d = np.full(P.shape[:-1], 9.)
        for p, q, r, r2 in zip(pts, pts[1:], rad, rad[1:]):
            d = smin(d, capsule3(P, p, q, r, r2), .025)
        d = smin(d, ellipsoid(P, (0, -.56, 0), (.8, .3, .66)), .06)
        d = smin(d, capsule3(P, (-.04, .56, 0), (.12, .82, .04), .09, .015), .08)
        return smax(d, -.86 - P[..., 1], .1)
    ob = _sculpt(c, "poo", f, (-.95, -.95, -.9), (.95, .98, .95), mat, .028)
    adopt(c, ob, blob((.12, .84), (.24, .5), (.46, .2), (.62, -.1), (.78, -.36), (.82, -.66), (.6, -.84), (-.6, -.84), (-.82, -.66), (-.78, -.36), (-.62, -.1), (-.46, .2), (-.24, .5)))


def ogre_horns(c, mat, x=.42, y=.6, h=.42, lean=14):
    for s in (-1, 1):
        m = props.Model(c, s*x, y, .2, (0, 0, -s*lean))
        m.lathe([(.15, 0), (.12, h*.4), (.02, h), (.002, h+.01)], mat, bevel=.0, smooth=80)


def curls(c, pts, r, mat, z=0):
    """A fringe of tight curls: balls at [(x, y), ...]."""
    m = props.Model(c)
    for x, y in pts:
        m.ball(x, y, z, r, mat)
