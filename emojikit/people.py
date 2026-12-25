"""Busts, after MSN's hug figures: round heads, plain bright shirts, no face, cut flat at the base.

Give a bust a face only when the expression is what the emoji means.
"""
import numpy as np

from . import sculpt
from .props import Model
from .sculpt import capsule3, ellipsoid, smax, smin
from .shapes import *

HAIR = ("hair", "blond", "blond", "hair", "hairdark", "hairdark")     # default per skin tone
HEAD, HEAD_R = (0, .24, 0), (.43, .47, .42)
BASE = -.93


def _sculpt(c, name, field, lo, hi, mat, step=.02):
    from .canvas import material
    a, b, d, e, f, g = c.m
    M = np.array([[a, b, 0, f], [d, e, 0, g], [0, 0, c._scale, c.depth], [0, 0, 0, 1]])
    return sculpt.add(c.col, name, sculpt.mesh(field, lo, hi, step), material(mat), M)


def _hair(style, hat):
    """A cap of real thickness around the skull, cut back to a hairline."""
    def field(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        thick = .05 if hat else .085
        d = ellipsoid(P, (0, HEAD[1]+.01, -.02), [r+thick for r in HEAD_R])
        if not hat:
            d = smin(d, ellipsoid(P, (-.12, .66, .1), (.3, .13, .26)), .12)            # swept volume on top
        # The hairline: high over the forehead, dropping past the temples to the nape.
        line = np.interp(z, [-.3, -.1, .06, .2, .34], [-.08, .02, .26, .45, .5]) - .16*x*np.clip(z/.2, 0, 1) + .35*x*x
        opening = line - y
        if style == "long":
            fall = np.sqrt((x/.56)**2 + ((z+.06)/.42)**2)*.42 - .42
            fall = smax(smax(fall, y - .3, .1), -.44 - y, .16)
            d = smin(d, fall, .1)
            opening = smin(opening, z - .02, .05)                                      # only the face is cut free
            opening = smin(opening, np.interp(y, [-.4, 0, .5], [.27, .36, .42]) - np.abs(x), .05)
        d = smax(d, opening, .045)
        if style == "bun":
            d = smin(d, ellipsoid(P, (0, .87, -.08), (.17, .16, .17)), .04)
        if hat:
            d = smax(d, y - .5, .02)
        return d
    return field


def _torso(shrug, arms):
    def field(P):
        Q = P*(1, 1, 1.45)                                   # deeper than a plaque, flatter than a barrel
        y = -.62 + shrug
        d = capsule3(Q, (-.5, y, 0), (.5, y, 0), .24)
        for k in (-1, 1):
            d = smin(d, capsule3(Q, (0, -.42, 0), (k*.45, y+.06, 0), .2, .2), .08)
            d = smin(d, capsule3(Q, (k*.5, y, 0), (k*.53, -1.3, 0), .25, .25), .1)      # sides fall straight
        d = smin(d, sculpt.roundbox(Q, (0, -1, 0), (.6, .42, .3), .1), .12)
        for pts in arms:
            for i in range(len(pts)-1):
                d = smin(d, capsule3(P, pts[i], pts[i+1], .15 if i else .17, .135 if i else .15), .05)
        return smax(d, BASE - P[..., 1], .012)               # sawn off flat
    return field


def bust(c, tone="skin0", hair=None, style="short", shirt="green", collar=None, shrug=0.0, hat=False, arms=()):
    """style: short, long, bun or None. arms: list of sleeve centre lines [(x, y, z), ...]."""
    hair = hair or HAIR[int(tone[-1])]
    c.puff(ell(*HEAD[:2], *HEAD_R[:2]), tone, .95)
    _sculpt(c, "neck", lambda P: capsule3(P, (0, .05, -.05), (0, -.6, -.05), .155), (-.2, -.8, -.25), (.2, .25, .15), tone)
    reach = np.array([p for a in arms for p in a] or [(0, 0, 0)])
    lo, hi = np.minimum(reach.min(0)-.2, (-.86, -.98, -.3)), np.maximum(reach.max(0)+.2, (.86, -.1, .3))
    _sculpt(c, "shirt", _torso(shrug, arms), lo, hi, shirt)
    m = Model(c)
    m.ring(0, -.285, -.04, .175, .045, collar or shirt, (12, 0, 0))
    if style:
        _sculpt(c, "hair", _hair(style, hat), (-.68, -.55, -.62), (.68, 1.12, .55), hair)
    if style != "long":
        for k in (-1, 1):
            m.ball(k*.445, .2, .03, (.07, .1, .06), tone)
    return m


def hand_at(c, side, tone, wrist, pose="open", turn=0, s=.36, turned=False):
    """Hand whose wrist sits inside a sleeve end. side: -1 left, 1 right of the picture."""
    a, d = np.radians(turn), .6*s
    c.hand(tone, pose, wrist[0] - np.sin(a)*d, wrist[1] + np.cos(a)*d, wrist[2], (0, 180 if turned else 0, -turn if turned else turn),
           s, mirror=(side < 0) != turned)


def badge(c, x, y, z, r):
    keep, c.depth = c.depth, c.depth + z*c._scale
    c.puff(star(x, y, r, r*.48, soft=.01), "gold", .8)
    c.depth = keep


def police_cap(m):
    m.lathe([(.47, .5), (.48, .6), (.63, .76), (.57, .84), (.02, .9)], "indigo", (0, 0, -.06), (10, 0, 0), smooth=60, bevel=.03)
    m.lathe([(.49, .49), (.495, .585)], "dark", (0, 0, -.06), (10, 0, 0))
    m.ball(0, .46, .36, (.36, .045, .2), "dark", (22, 0, 0))
    badge(m.c, 0, .73, .62, .13)


def hard_hat(m):
    m.ball(0, .46, -.06, (.54, .46, .53), "sun")
    m.ball(0, .47, .1, (.57, .05, .56), "sun", (8, 0, 0))
    for x in (-.17, 0, .17):
        m.tube([(x, .46+.44*np.cos(t), -.06+.53*np.sin(t)) for t in np.linspace(-.3, 1.25, 16)], .045, "sun")
