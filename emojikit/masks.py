"""Heads that wear a smiley's expressions: cats, monkeys, skulls and costume masks.

Every head here is a puff or an adopted sculpture, so eyes(), brows(), smile() ... paint onto it as onto a smiley.
"""
import numpy as np
from scipy.interpolate import LinearNDInterpolator

from . import props
from .canvas import GX, GY
from .palette import tint
from .parts import *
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

CAT = blob((-.42, .62), (0, .56), (.42, .62), (.78, .2), (.74, -.36), (.4, -.74), (0, -.82), (-.4, -.74), (-.74, -.36), (-.78, .2))


def cat_head(c, coat="yellow", stripe="#E08A10", nose=-.16):
    """The smiley's colours on 🐱's head: ears, nose and whiskers. Mouths go below y = -.35."""
    for s in (-1, 1):
        c.puff(poly((s*.8, .92), (s*.18, .6), (s*.76, .1), r=.05), coat, .8)
        c.puff(poly((s*.67, .74), (s*.36, .56), (s*.65, .32), r=.03), "pink", .6)
    c.puff(CAT, coat, .95)
    for x, l in ((0, .27), (-.19, .2), (.19, .2)):
        c.line([(x, .57), (x*.8, .57-l)], stripe, .13, .6)
    for s in (-1, 1):
        for y0, y1 in ((-.2, -.13), (-.3, -.34)):
            c.line([(s*.5, y0), (s*.96, y1)], "#6A3A10", .03, .5)
    c.puff(poly((-.1, nose+.05), (.1, nose+.05), (0, nose-.07), r=.025), "pink")


# ---------------------------------------------------------------- monkey

MONKEY = tint("#9C6236", "#5E3214", "#CE9660")
MONKEY_PAW = tint("#C48A58", "#84502A", "#ECC090")
MONKEY_FACE = tint("#F2C594", "#CC8E54", "#FFE8C8")


def monkey_head(c, ears=True):
    """Brown head with the pale heart-shaped face; eyes sit at y = .1, mouths below -.4."""
    for s in (-1, 1) if ears else ():
        c.puff(ell(s*.74, .06, .24, .28), MONKEY, .7)
        c.puff(ell(s*.76, .05, .14, .18), MONKEY_FACE, .5)
    c.puff(blob((0, .88), (.44, .8), (.7, .44), (.72, .02), (.6, -.42), (.36, -.74), (0, -.84), (-.36, -.74), (-.6, -.42), (-.72, .02), (-.7, .44), (-.44, .8)), MONKEY, .95)
    c.puff(blob((0, .36), (.24, .48), (.48, .38), (.54, .1), (.46, -.12), (.58, -.38), (.42, -.68), (0, -.78), (-.42, -.68), (-.58, -.38), (-.46, -.12),
                (-.54, .1), (-.48, .38), (-.24, .48)), MONKEY_FACE, .42)
    for s in (-1, 1):
        c.flat(ell(s*.055, -.2, .028, .04, s*20), "#7A4420")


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
