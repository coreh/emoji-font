"""Busts, after MSN's hug figures: round heads, plain bright shirts, no face, cut flat at the base.

Give a bust a face only when the expression is what the emoji means.

    m = bust(c, tone, style="long", shirt="blue", arms=[...])     # a Model that also knows its own surface:
    m.wear(outline, "white", .035)       cloth over the torso inside a 2D outline (coats, aprons, vests, ties)
    m.mask(outline, "red", .03)          the same over the head (masks, beards, face paint with thickness)
    m.cord(points, .03, "dark")          a tube lying on the chest; m.stud(x, y, r, mat) a button
    m.chest(x, y), m.face(x, y)          depth of the front surface there, for anything else

Hair styles: see STYLES. Hats, outfits and held props: wardrobe.py.
"""
from functools import lru_cache

import numpy as np
import shapely
from scipy.spatial import cKDTree

from . import sculpt
from .canvas import polish
from .props import Model
from .sculpt import capsule3, ellipsoid, smax, smin
from .shapes import *

HAIR = ("blond", "blond", "blond", "hair", "hairdark", "hairdark")     # default per skin tone
HEAD, HEAD_R = (0, .24, 0), (.43, .47, .42)
BASE = -.93


# ---------------------------------------------------------------- meshing

def _place(c, name, geometry, mat):
    from .canvas import material
    a, b, d, e, f, g = c.m
    M = np.array([[a, b, 0, f], [d, e, 0, g], [0, 0, c._scale, c.depth], [0, 0, 0, 1]])
    return sculpt.add(c.col, name, geometry, material(mat), M)


def _sculpt(c, name, field, lo, hi, mat, step=.02):
    return _place(c, name, sculpt.mesh(field, lo, hi, step), mat)


@lru_cache(64)
def _cached(maker, args, lo, hi, step):
    """Mesh of maker(*args): the skin tones of one drawing share their geometry."""
    return sculpt.mesh(maker(*args), lo, hi, step)


def flat_distance(g, P):
    """Signed distance to a 2D outline at the x, y of every point (negative inside)."""
    shapely.prepare(g)
    Q = P[:, :, 0] if P.ndim == 4 else P
    pts = shapely.points(Q[..., 0], Q[..., 1])
    d = shapely.distance(g.boundary, pts)*np.where(shapely.contains(g, pts), -1, 1)
    return np.broadcast_to(d[..., None], P.shape[:-1]) if P.ndim == 4 else d


# ---------------------------------------------------------------- hair

def _balls(points, r):
    tree = cKDTree(points)
    return lambda P: tree.query(P.reshape(-1, 3))[0].reshape(P.shape[:-1]) - r


def _chain(P, pts, radii, n=8):
    """A lock of hair: spheres of changing size along a curve."""
    q = spline([(*p, r) for p, r in zip(pts, radii)], n=n)
    d = np.linalg.norm(P - q[0, :3], axis=-1) - q[0, 3]
    for x, y, z, r in q[1:]:
        d = smin(d, np.linalg.norm(P - (x, y, z), axis=-1) - max(r, .01), .03)
    return d


def _curtain(P, rx, rz, bottom, soft=.16, top=.3):
    """Hair falling straight from the sides and back of the head."""
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    d = np.sqrt((x/rx)**2 + ((z+.06)/rz)**2)*min(rx, rz) - min(rx, rz)
    return smax(smax(d, y - top, .1), bottom - y, soft)


STYLES = ("short", "crop", "medium", "long", "straight", "bun", "ponytail", "pigtails", "curly", "curlylong", "spiky", "fringe",
          "quiff", "bob", "low", "bunches", "tousled")


@lru_cache(None)
def _curl_points(long):
    """Lumps spread evenly over the scalp (and, long, down the sides)."""
    n, gold = 190, np.pi*(3 - 5**.5)
    k = 1 - 2*(np.arange(n)+.5)/n
    q = np.sqrt(1-k*k)
    u = np.c_[q*np.cos(gold*np.arange(n)), k, q*np.sin(gold*np.arange(n))]
    p = u*[r+.07 for r in HEAD_R] + (0, HEAD[1]+.03, -.03)
    front = p[:, 1] > .5 - .5*np.clip((.3-p[:, 2])/.3, 0, 1.2)
    out = [p[front]]
    if long:
        for i, y in enumerate(np.arange(-.42, .5, .115)):
            for t in np.radians(np.arange(-52, 233, 17) + 8*(i % 2)):
                out.append([(.53*np.cos(t), y, -.08 - .4*np.sin(t))])
    return np.concatenate(out)


def _hair(style, hat, bow=0.0):
    """A cap of real thickness around the skull, cut back to a hairline."""
    def field(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        if style in ("curly", "curlylong") and not hat:
            core = ellipsoid(P, (0, HEAD[1]+.02, -.04), [r+.05 for r in HEAD_R])
            core = smax(core, np.interp(z, [-.3, -.1, .06, .2, .34], [-.05, .02, .3, .5, .56]) - y, .04)
            return smin(core, _balls(_curl_points(style == "curlylong"), .098)(P), .025)
        if style == "tousled" and hat:                       # what shows of it below a hat
            d = ellipsoid(P, (0, HEAD[1]+.01, -.02), [r+.06 for r in HEAD_R])
            for k in (-1, 1):
                d = smin(d, ellipsoid(P, (k*.41, .28, .0), (.11, .24, .27)), .08)
            low = np.interp(z, [-.4, -.1, .16, .28, .36], [-.04, .05, .12, .32, .36]) - .1*np.clip(np.abs(x)-.3, 0, .1)/.1 - bow
            return smax(smax(d, low + .02*np.cos(x*22) - y, .04), y - .5, .02)
        if style == "tousled":                               # short, over the tops of the ears, with a fringe in three locks
            d = ellipsoid(P, (0, HEAD[1]+.01, -.02), [r+.085 for r in HEAD_R])
            d = smin(d, ellipsoid(P, (0, .62, .02), (.36, .15, .32)), .12)
            for k in (-1, 1):
                d = smin(d, ellipsoid(P, (k*.4, .36, -.06), (.11, .22, .26)), .08)
            for a, b, q in (((.06, .71, .16), (-.36, .46, .28), .1), ((.08, .71, .2), (-.2, .46, .38), .1), ((.1, .7, .22), (0, .48, .42), .1),
                            ((.13, .69, .2), (.2, .48, .39), .1), ((.16, .68, .16), (.37, .47, .27), .1)):
                d = smin(d, capsule3(P, a, b, q, .045), .03)
            low = np.interp(z, [-.4, -.1, .12, .24, .34], [-.02, .1, .2, .4, .43]) - bow
            return smax(d, low + .02*np.cos(x*22) - y, .04)
        thick = .05 if hat else .06 if style == "crop" else .1 if style == "fringe" else .085
        d = ellipsoid(P, (0, HEAD[1]+.01, -.02), [r+thick for r in HEAD_R])
        if not hat and style not in ("crop", "fringe", "pigtails", "bunches", "ponytail", "straight", "spiky"):
            d = smin(d, ellipsoid(P, (-.12, .66, .1), (.3, .13, .26)), .12)            # swept volume on top
        # The hairline: high over the forehead, dropping past the temples to the nape.
        line = np.interp(z, [-.3, -.1, .06, .2, .34], [-.08, .02, .26, .45, .5]) - .16*x*np.clip(z/.2, 0, 1) + .35*x*x
        line = line - bow
        opening = line - y
        if style in ("long", "curlylong", "straight", "bob", "medium", "low", "pigtails", "bunches"):
            if style == "medium":
                fall, side = _curtain(P, .5, .42, -.08, .12), np.interp(y, [-.4, 0, .5], [.34, .36, .42])
            elif style == "bob":
                fall, side = _curtain(P, .56, .42, -.2, .16), np.interp(y, [-.4, 0, .5], [.3, .36, .42])
            elif style == "low":                                                       # gathered at the nape
                fall, side = _chain(P, [(-.1, .1, -.3), (.36, -.12, -.12), (.5, -.34, .1), (.46, -.62, .26)], (.2, .17, .15, .04)), 9
            elif style in ("pigtails", "bunches"):
                fall, side = _curtain(P, .44, .42, -.02, .1), 9
            elif style == "straight":
                fall, side = _curtain(P, .54, .42, -.76, .1), np.interp(y, [-.4, 0, .5], [.27, .34, .42])
            else:
                fall, side = _curtain(P, .56, .42, -.44), np.interp(y, [-.4, 0, .5], [.27, .36, .42])
            d = smin(d, fall, .1)
            if style in ("straight", "pigtails", "bunches"):                                      # centre parting
                line = np.interp(z, [-.3, -.1, .06, .2, .34], [-.08, .02, .26, .42, .54]) - .5*np.abs(x)*np.clip(z/.2, 0, 1) + .35*x*x
                line = line - bow
                opening = line - y
                if not hat:
                    d = d + .035*np.exp(-(x/.03)**2)*(y > .2)
            if style == "low":
                opening = np.where(y > -.05, opening, np.minimum(opening, -np.abs(x)+.4))
            elif style not in ("pigtails", "bunches"):
                opening = smin(opening, z - .02, .05)                                  # only the face is cut free
                opening = smin(opening, side - np.abs(x), .05)
        if style == "fringe":                                                          # what is left around a bald crown
            d = smax(d, y - (.36 + .25*np.clip(-z, 0, .3)), .06)
            opening = np.maximum(z - .17, np.interp(z, [-.3, 0, .15], [-.12, -.02, .1]) - y)
        d = smax(d, opening, .045)
        if hat:
            return smax(d, y - .5, .02)
        if style == "bun":
            d = smin(d, ellipsoid(P, (0, .87, -.08), (.17, .16, .17)), .04)
        if style == "ponytail":
            d = smin(d, _chain(P, [(-.2, .72, -.1), (-.5, .7, -.12), (-.68, .42, -.1), (-.66, .1, -.06), (-.8, -.08, -.02)],
                               (.08, .15, .17, .13, .03)), .03)
        if style == "pigtails":
            for k in (-1, 1):
                d = smin(d, _chain(P, [(k*.46, .05, -.04), (k*.62, -.06, 0), (k*.69, -.24, .02), (k*.8, -.38, .04)], (.05, .13, .14, .03)), .02)
        if style == "bunches":                                                         # the same, hanging close to the cheeks
            for k in (-1, 1):
                d = smin(d, _chain(P, [(k*.43, -.02, 0), (k*.51, -.12, .06), (k*.52, -.28, .1), (k*.56, -.44, .1)], (.05, .125, .12, .02)), .02)
        if style == "spiky":
            for px, py, pz in ((-.62, .42, 0), (-.68, .72, 0), (-.45, .95, .05), (-.12, 1.02, .1), (.22, 1.02, .05), (.52, .9, .02), (.7, .66, 0),
                               (.62, .4, 0), (-.28, .85, .3), (.3, .84, .3), (.02, .8, .4)):
                v = np.array((px, py-.24, pz))
                d = smin(d, capsule3(P, v*.55 + (0, .24, 0), (px, py, pz), .19, .01), .03)
        if style == "quiff":
            d = smin(d, _chain(P, [(.28, .62, .12), (0, .78, .16), (-.28, .8, .14), (-.36, .7, .16)], (.13, .17, .13, .05)), .05)
        return d
    return field


# ---------------------------------------------------------------- body

def _torso(shrug=0.0, arms=(), w=1.0, belly=0.0):
    def field(P):
        Q = P*(1/w, 1, 1.45)                                 # deeper than a plaque, flatter than a barrel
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


def _depth(field, x, y):
    """z where a ray from the camera first meets the field."""
    z = np.linspace(.9, -.3, 400)
    f = field(np.c_[np.full(400, x), np.full(400, y), z])
    i = np.argmax(f < 0)
    return z[i] if f[i] < 0 else 0


class Bust(Model):
    def __init__(self, c, tone, field, box):
        super().__init__(c)
        self.tone, self.torso, self.box = tone, field, box

    def chest(self, x, y):
        return _depth(self.torso, x, y)

    def face(self, x, y):
        k = 1 - (x/HEAD_R[0])**2 - ((y-HEAD[1])/HEAD_R[1])**2
        return HEAD_R[2]*max(k, 0)**.5

    def wear(self, outline, mat, t=.03, back=False, edge=.012, step=.018, base=True):
        """Cloth of thickness t over the torso wherever outline (seen from the front) covers it."""
        def field(P):
            d = smax(self.torso(P) - t, flat_distance(outline, P), edge)
            d = smax(d, BASE - (.006 if base else -.02) - P[..., 1], .012)
            return d if back else smax(d, -.02 - P[..., 2], edge)
        lo, hi = np.array(self.box[0]) - .06, np.array(self.box[1]) + .06
        x0, y0, x1, y1 = outline.bounds
        lo[:2], hi[:2] = np.maximum(lo[:2], (x0-.05, y0-.05)), np.minimum(hi[:2], (x1+.05, y1+.05))
        if not back:
            lo[2] = -.08
        return _sculpt(self.c, "cloth", field, lo, hi, mat, step)

    def mask(self, outline, mat, t=.03, grow=(0, 0, 0), back=False, edge=.012, step=.018, center=HEAD):
        """The same over the head. grow adds to the radii, for shapes that stand away from the face."""
        r = [a + t + g for a, g in zip(HEAD_R, grow)]

        def field(P):
            d = smax(ellipsoid(P, center, r), flat_distance(outline, P), edge)
            return d if back else smax(d, -P[..., 2], edge)
        x0, y0, x1, y1 = outline.bounds
        lo = (max(x0, -r[0])-.05, max(y0, center[1]-r[1])-.05, (-r[2] if back else 0)-.05)
        hi = (min(x1, r[0])+.05, min(y1, center[1]+r[1])+.05, r[2]+.05)
        return _sculpt(self.c, "mask", field, lo, hi, mat, step)

    def cord(self, pts, r, mat, lift=.4, smooth=True):
        p = spline(pts, n=10) if smooth else np.array(pts, float)
        return self.tube([(x, y, max(self.chest(x, y), .1) + r*lift) for x, y in p], r, mat)

    def stud(self, x, y, r, mat, lift=0.0):
        return self.ball(x, y, self.chest(x, y) + lift, (r, r, r*.6), mat)


def bust(c, tone="skin0", hair=None, style="short", shirt="green", collar=None, shrug=0.0, hat=False, arms=(), w=1.0, ears=None, neck=None, head=1.0):
    """style: one of STYLES or None (bald). arms: list of sleeve centre lines [(x, y, z), ...].
    hat trims the hair so that headwear covers it. w: shoulder width. collar=False leaves the ring out.
    head: size of the head, > 1 for children; draw on such a head inside head_space(c, head)."""
    _sculpt(c, "neck", lambda P: capsule3(P, (0, .05, -.05), (0, -.6, -.05), .155), (-.2, -.8, -.25), (.2, .25, .15), neck or tone)
    arms = tuple(tuple(tuple(map(float, p)) for p in a) for a in arms)
    reach = np.array([p for a in arms for p in a] or [(0, 0, 0)])
    lo = np.minimum(reach.min(0)-.2, (-.8*w-.06, -.98, -.3))
    hi = np.maximum(reach.max(0)+.2, (.8*w+.06, -.1, .3))
    args = (shrug, arms, w)
    m = Bust(c, tone, _torso(*args), (lo, hi))
    _place(c, "shirt", _cached(_torso, args, tuple(lo), tuple(hi), .02), shirt)
    if collar is not False:
        m.ring(0, -.285, -.04, .175, .045, collar or shirt, (12, 0, 0))
    with head_space(c, head):
        head_only(c, tone, hair, style, hat, ears, tie=shirt)
    return m


def head_space(c, size):
    return c.at(0, -.2*(1-size), size)


def head_only(c, tone="skin0", hair=None, style="short", hat=False, ears=None, bow=0.0, tie="red", shine=False):
    """A head without a body, centred on HEAD. bow > 0 tips it forward: the hairline comes down that much. shine: a polished bald top."""
    hair = hair or (HAIR[int(tone[-1])] if tone[-1].isdigit() else "hairdark")
    c.puff(ell(*HEAD[:2], *HEAD_R[:2]), tone, .95)
    if shine:
        polish(c.solids[-1][0])
    m = Model(c)
    if style:
        box = ((-.98, -.85, -.62), (.98 if style == "pigtails" else .86, 1.12, .6))
        if style in ("short", "crop", "medium", "bun", "bob", "long", "fringe", "tousled"):
            box = ((-.68, -.55, -.62), (.68, 1.12, .55))
        _place(c, "hair", _cached(_hair, (style, hat, bow), *box, .02), hair)
    if style == "pigtails":
        for k in (-1, 1):
            m.ball(k*.5, .02, -.02, (.085, .1, .1), tie, (0, 0, k*35))
    if style == "bunches":
        for k in (-1, 1):
            m.ball(k*.47, -.02, .03, (.1, .055, .1), tie, (0, 0, k*20))
    if ears if ears is not None else style not in ("long", "straight", "bob", "curlylong"):
        for k in (-1, 1):
            m.ball(k*.445, .2, .03, (.07, .1, .06), tone)
    return m


# What a head without shoulders takes up, in head space: left, bottom, right, top.
_EXTENT = {"long": (-.58, -.46, .58, .82), "straight": (-.58, -.78, .58, .82), "ponytail": (-.86, -.25, .54, .85), "bun": (-.53, -.25, .53, 1.04),
           "pigtails": (-.86, -.42, .86, .8), "bunches": (-.66, -.5, .66, .8), "curly": (-.64, -.25, .64, .96), "curlylong": (-.68, -.54, .68, .96), "medium": (-.58, -.25, .58, .82),
           "quiff": (-.53, -.25, .53, .97), "tousled": (-.54, -.25, .54, .82), None: (-.51, -.25, .51, .73)}


def portrait(c, tone="skin0", hair=None, style="short", hat=False, ears=None, grow=(0, 0, 0, 0), shine=False):
    """Context: a head alone that fills the frame, for the emoji that are only a face. Yields it as a Bust without a torso.
    grow: room to add for headwear and beards, as (left, bottom, right, top)."""
    from contextlib import contextmanager

    @contextmanager
    def go():
        x0, y0, x1, y1 = (a+b for a, b in zip(_EXTENT.get(style, (-.54, -.25, .54, .8)), grow))
        s = min(1.86/(x1-x0), 1.86/(y1-y0), 1.72)
        with c.at(-(x0+x1)/2*s, -(y0+y1)/2*s, s):
            head_only(c, tone, hair, style, hat, ears, shine=shine)
            yield Bust(c, tone, None, None)
    return go()


def hand_at(c, side, tone, wrist, pose="open", turn=0, s=.36, turned=False):
    """Hand whose wrist sits inside a sleeve end. side: -1 left, 1 right of the picture."""
    a, d = np.radians(turn), .6*s
    c.hand(tone, pose, wrist[0] - np.sin(a)*d, wrist[1] + np.cos(a)*d, wrist[2], (0, 180 if turned else 0, -turn if turned else turn),
           s, mirror=(side < 0) != turned)


def _grip(side, tilt):
    """A fist seen from the back of the hand, thumb on top: directions of fingers and palm, before and after tilting."""
    a, t = np.radians(28), np.radians(tilt)
    f, p = np.array((-side*np.cos(a), 0, np.sin(a))), np.array((-side*np.sin(a), 0, -np.cos(a)))
    T = np.array(((np.cos(t), -np.sin(t), 0), (np.sin(t), np.cos(t), 0), (0, 0, 1)))
    return T@f, T@p


def hold(m, side, x, y, z=.6, s=.27, tilt=0):
    """Fist around something upright at (x, y); returns where its axis passes. Give bust() the matching sleeve: reach()."""
    from .hand import aim
    f, p = _grip(side, tilt)
    m.c.hand(m.tone, "fist", x, y, z, s=s, **aim(f, p, side < 0))
    q = np.array((x, y, z)) + p*.25*s
    return tuple(q)


def at(p, dx, dy, dz=0):
    """The point p shifted, for props whose own origin is not where the fist goes."""
    return p[0]+dx, p[1]+dy, p[2]+dz


def reach(side, x, y, z=.6, s=.27, tilt=0):
    """Sleeve centre line from the shoulder to a fist placed by hold() with the same numbers."""
    q = np.array((x, y, z)) - _grip(side, tilt)[0]*.62*s
    return [(side*.55, -.62, 0), (side*.76, -.78, .24), tuple(q)]


def bottom_fit(c, top, base=BASE):
    """Shrink a drawing whose highest point is `top` so that it fits, still standing on the same line."""
    s = min(1, (.94-base)/(top-base))
    return c.at(0, base*(1-s), s)


from .wardrobe import badge, hard_hat, police_cap          # noqa: E402,F401  (older drawings import them from here)
