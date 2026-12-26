"""Wax crayons for a colour picker, at ten stages of wear: crayon-0 is new, crayon-9 worn down to the paper, which is torn.

The pictures are red, so that a shader can give them any colour. Each is made of two renders: with white pigment (crayon-3), which becomes the
red channel, and with black (crayon-3-dark), which becomes green and blue. So

    mix(tex.ggg, tex.rrr, color.rgb)         with the alpha as it is

is what the crayon looks like in that colour. What is grey, such as the bands on the paper, stays as it is, and a black crayon still has a shape.
All stand on the same floor, in pictures of the same size.
"""
import numpy as np

from emojikit.palette import tint
from icons.kit import *

STAGES = 10
AREA = (.27, 1.0, 0)                                     # half width and height of the part of the canvas that is used
FLOOR = -.93
DRAWN = {}

# They stand in rows, one behind the other, so that only their tops are seen: all the wear is there, from the point to the torn paper.
# top of the wax, width of its tip, how round and how slanted it is, top of the paper, how ragged, how many of the upper bands are left
WEAR = [(.90, .052, .012, .0, .56, .0, 2), (.875, .060, .025, .04, .56, .0, 2), (.84, .075, .04, .08, .56, .0, 2), (.80, .09, .05, .13, .56, .0, 2), (.76, .105, .06, .08, .555, .008, 2),
        (.72, .12, .07, .16, .55, .016, 2), (.68, .135, .08, .10, .54, .028, 2), (.64, .145, .09, .17, .525, .042, 2), (.59, .15, .10, .12, .48, .05, 1), (.53, .155, .11, .19, .39, .075, 0)]


def crayon(c, stage, dark=False, pigment=None, wide=1.0):
    top, tip, soft, slant, sleeve, ragged, bands = WEAR[stage]
    wax = tint("#1B1B1B", "#050505", "#4A4A4A", "#000000") if dark else tint("#D2D2D2", "#808080", "#F4F4F4", "#5C5C5C")
    paper = tint("#242424", "#0A0A0A", "#525252", "#000000") if dark else tint("#E4E4E4", "#949494", "#FFFFFF", "#686868")
    ink = tint("#26262A", "#0C0C0E", "#4A4A50", "#000000")
    if pigment:
        wax, paper = tint(pigment), tint("#%02X%02X%02X" % tuple(round(int(pigment[i:i+2], 16)*.8+255*.2) for i in (1, 3, 5)))
    m = Gear(c, 0, 0, 0, (13, 0, 0), 1)
    rng = np.random.default_rng(stage+3)
    R, P = .186*wide, .212*wide                                     # radius of the wax and of the paper around it
    cone, neck = .31, .60                                 # the point of a new one: how long, and where it starts
    grain = [(rng.uniform(20, 60), rng.uniform(-40, 40), rng.uniform(0, 6)) for _ in range(5)]
    dents = [(rng.uniform(-1.4, 1.4), rng.uniform(sleeve+.03, max(sleeve+.05, top-.05)), rng.uniform(.02, .045)) for _ in range(min(stage, 5))]
    turn = rng.uniform(-.6, .6)

    def body(Q):
        x, y, z = Q[..., 0], Q[..., 1], Q[..., 2]
        r, t = np.hypot(x, z), np.arctan2(x, z)
        side = np.minimum(R, np.where(y > neck, R-.03-(y-neck)*(R-.03-.05*wide)/cone, R))
        d = r - side
        lid = y - (top - slant*(x*np.cos(turn)+z*np.sin(turn)*.6)/max(tip*wide, .06)*.5)        # rubbed flat at the angle it was held
        k = soft + 1e-3
        h = np.clip(.5+.5*(d-lid)/k, 0, 1)
        d = lid+(d-lid)*h + k*h*(1-h)                    # the edge of the flat, worn round
        for a, b, p in grain:
            d = d + .0004*(1+stage*.15)*np.clip(r/R, 0, 1)**2*np.sin(a*.4*t+b*.5*y+p)
        for a, b, s in dents:
            d = np.maximum(d, s*.55-np.sqrt((R*(t-a))**2+(y-b)**2+(r-R-s*.3)**2))
        return np.maximum(d, FLOOR+.012-y)

    waves = [(k, rng.uniform(0, 6.3), rng.uniform(.4, 1)) for k in (2, 5, 9, 16, 27)]
    flap = rng.uniform(.35, .8)*rng.choice((-1, 1)) if stage >= 6 else None

    def wrap(Q):
        x, y, z = Q[..., 0], Q[..., 1], Q[..., 2]
        r, t = np.hypot(x, z), np.arctan2(x, z)
        edge = sleeve + ragged*sum(w*np.sin(k*t+p)/(1+k*.12) for k, p, w in waves)*.5
        at = np.full(r.shape, P-.012)
        if flap is not None:                              # a strip that has come loose and curls outwards
            w = np.exp(-((t-flap)/.34)**4)
            edge = edge + .11*w
            at = at + w*np.clip(y-(sleeve-.07), 0, 1)**1.5*1.0
        return np.maximum(np.maximum(np.abs(r-at)-.012, y-edge), FLOOR-y)
    m.clay(body, (-.25*wide, FLOOR-.02, -.25*wide), (.25*wide, top+.12, .25*wide), wax, .0085)
    m.clay(wrap, (-.36*wide, FLOOR-.02, -.36*wide), (.36*wide, min(sleeve+.3, 1.0), .36*wide), paper, .0065)
    rows = [FLOOR+.1, FLOOR+.17] + [.36, .43][:bands]
    for y in rows:
        m.lathe([(P-.004, y-.014), (P+.003, y-.012), (P+.003, y+.012), (P-.004, y+.014)], ink, bevel=0, n=96)
    return m


for _i in range(STAGES):
    DRAWN[f"crayon-{_i}"] = lambda c, i=_i: crayon(c, i, False)
    DRAWN[f"crayon-{_i}-dark"] = lambda c, i=_i: crayon(c, i, True)
