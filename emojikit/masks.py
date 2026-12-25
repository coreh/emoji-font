"""Heads that wear a smiley's expressions: cats, monkeys, skulls and costume masks.

Every head here is a puff or an adopted sculpture, so eyes(), brows(), smile() ... paint onto it as onto a smiley.
"""
import numpy as np
from scipy.interpolate import LinearNDInterpolator

from . import props
from .canvas import GX, GY
from .creatures import Creature, Shape, above, drawn, fits, oval, point_ears, whiskers, without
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

CAT_BLACK = tint("#34343E")


def cat_head(c, muzzle=False, nose=-.16):
    """MSN's cat: a black cap over a white face. The eyes, and brows up to y = .46, land on the white; open mouths go below
    y = -.3. muzzle adds the cheeks and chin of a plain, closed-mouthed cat."""
    b, sh = Creature(c, (0, 0, 0)), Shape("x")
    pink = tint("#F49AA8")
    inner = point_ears(sh, (.76, .93), (.16, .54), (.74, .1), inset=.11, depth=.24, r=.06)
    sh.ell((0, -.02, 0), (.76, .66, .5)).ell((.36, -.28, .08), (.43, .4, .4), k=.15, both=True)
    if muzzle:
        sh.ell((.14, nose-.12, .5), (.19, .15, .16), k=.07, both=True).ell((0, nose-.31, .4), (.16, .11, .15), k=.06)
    side = union(ell(.31, .16, .27, .33), blob((-.05, .1), (.3, .06), (.55, .04), (.66, -.2), (1.0, -.34), (1.0, -1.1), (-.05, -1.1)))
    white = union(side, affinity.scale(side, -1, 1, origin=(0, 0))).buffer(.05).buffer(-.05)
    b.add(sh, CAT_BLACK, [(drawn(white), "white"), (without(inner, oval((0, -.02, 0), (.73, .63, 9))), pink)])
    b.ball((0, nose, fits(sh, 0, nose)+.03), (.11, .08, .07), pink)
    b.done(fit=False, y=-.03)
    whiskers(c, .46, nose-.12, length=.46)


def cat_paw(c, x, y, s=1.0, turn=0):
    """Raised front paw seen from the back: black, with a white sock."""
    b, sh = Creature(c, (0, 0, turn)), Shape("x", .04)
    sh.cap((0, -.3, 0), (0, .02, 0), .125, .15).ell((0, .1, .02), (.19, .15, .13))
    sh.ell((.0, .22, .04), (.07, .1, .09), k=.02).ell((.12, .18, .03), (.065, .095, .08), k=.02, both=True)
    b.add(sh, CAT_BLACK, [(above(.02), "white")], step=.012)
    with c.at(x, y, s):
        b.done(fit=False)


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
