"""Limbs, organs, eyes and mouths."""
import numpy as np

from emojikit import sculpt
from emojikit.canvas import material
from emojikit.figure import matrix
from emojikit.palette import INK, THROAT, tint
from emojikit.props import Model
from emojikit.sculpt import capsule3, ellipsoid, roundbox, smax, smin
from emojikit.shapes import *
from . import emoji
from .hands import RIGHT, UP, hold, toned

_CACHE = {}


def clay(c, name, field, lo, hi, mat, step=.016):
    """Mesh a field once per process (skin tones share it) and place it."""
    key = field.__qualname__, name           # two drawings may both have, say, a "sole"
    if key not in _CACHE:
        _CACHE[key] = sculpt.mesh(field, lo, hi, step)
    return sculpt.add(c.col, name, _CACHE[key], material(mat), matrix(c))


def path(P, pts, r):
    """Tube field along 3D points with one radius per point (or a single one)."""
    r = np.ones(len(pts))*r
    return np.min([capsule3(P, pts[i], pts[i+1], r[i], r[i+1]) for i in range(len(pts)-1)], 0)


def curve(pts, z=0, n=8):
    return [(x, y, z) for x, y in spline(pts, n=n)]


def grooves(P, lines, width, depth):
    """Valley pressed into the front along 2D lines."""
    r2 = np.min([np.min([_seg2(P, a, b) for a, b in zip(q, q[1:])], 0) for q in lines], 0)/width**2
    return depth*np.exp(-r2)*np.clip(P[..., 2]/.1, 0, 1)


def _seg2(P, a, b):
    a, d = np.array(a), np.array(b)-np.array(a)
    q = P[..., :2]-a
    t = np.clip(q@d/max(d@d, 1e-9), 0, 1)
    return ((q - t[..., None]*d)**2).sum(-1)


# ---------------------------------------------------------------- limbs

@toned("💪")
def flexed_arm(c, tone):
    hold(c, tone, "flex", -.45, .62, .67, UP, RIGHT, right=False)


@emoji("🦾")
def mechanical_arm(c):
    joint, shell = "indigo", "steel"
    hold(c, shell, "jab", -.42, .62, .66, UP, RIGHT, right=False)
    m = Model(c, -.48, .24, 0, (0, 0, -5))
    m.lathe([(.01, .13), (.25, .13), (.25, -.01), (.01, -.01)], joint)
    m.lathe([(.01, 0), (.19, 0), *spline([(.2, -.02), (.27, -.24), (.29, -.5), (.24, -.76)]), (.01, -.76)], shell, bevel=.03)
    m.lathe([(.285, -.3), (.3, -.32), (.3, -.38), (.285, -.4)], "gold")
    m = Model(c, -.56, -.62, 0, (0, 0, -76))
    m.lathe([(.01, .2), (.19, .2), *spline([(.2, .22), (.28, .46), (.35, .74)]), (.01, .74)], shell, bevel=.03)
    m.lathe([(.3, .72), (.3, .8), (.01, .8)], joint)
    m.lathe([(.01, .8), (.36, .8), *spline([(.37, .82), (.39, 1.0), (.32, 1.2), (.14, 1.3)]), (.01, 1.3)], shell, bevel=.03)
    m.lathe([(.12, 1.28), (.12, 1.42), (.01, 1.42)], joint)
    m = Model(c, -.56, -.62, 0)
    m.lathe([(.01, -.3), (.27, -.3), (.27, .3), (.01, .3)], joint, rot=(90, 0, 0), bevel=.04)
    m.lathe([(.01, .28), (.13, .28), (.13, .36), (.01, .36)], "gold", rot=(90, 0, 0), bevel=.025)


@emoji("🦿")
def mechanical_leg(c):
    joint, shell = "indigo", "steel"
    knee, hip, ankle = np.array((.3, -.02)), np.array((-.2, .84)), np.array((-.12, -.62))

    def limb(a, b, profile, mat):
        d = b-a
        m = Model(c, *a, 0, (0, 0, -np.degrees(np.arctan2(d[0], d[1]))))
        return m, m.lathe([(r, t*np.hypot(*d)) for r, t in profile], mat, bevel=.02)
    m, _ = limb(knee, hip, [(.01, .2), (.14, .2), *spline([(.16, .22), (.24, .46), (.32, .76), (.27, 1.0), (.1, 1.1)]), (.01, 1.1)], shell)
    m.lathe([(.01, .05), (.09, .05), (.09, .3), (.01, .3)], joint)
    m.lathe([(.262, .5), (.285, .51), (.295, .56), (.28, .57)], "gold")
    m, _ = limb(knee, ankle, [(.01, .2), (.13, .2), *spline([(.15, .22), (.23, .42), (.2, .64), (.11, .92)]), (.01, .92)], shell)
    m.lathe([(.01, .05), (.09, .05), (.09, .85), (.01, .85)], joint)
    m = Model(c, *knee)
    m.lathe([(.01, -.17), (.2, -.17), (.2, .17), (.01, .17)], joint, rot=(90, 0, 0), bevel=.04)
    m.lathe([(.01, .15), (.1, .15), (.1, .23), (.01, .23)], "gold", rot=(90, 0, 0), bevel=.025)
    # Sneaker
    clay(c, "shoe", lambda P: smax(smin(capsule3(P, (-.2, -.7, 0), (.16, -.78, 0), .16, .12), capsule3(P, (-.15, -.6, 0), (-.14, -.75, 0), .13, .15), .06),
                                   -.83 - P[..., 1], .02), (-.5, -.95, -.25), (.4, -.4, .25), "red")
    clay(c, "sole", lambda P: smax(capsule3(P*(1, .35, 1), (-.21, -.87*.35, 0), (.19, -.87*.35, 0), .185, .15), np.abs(P[..., 1]+.86) - .06, .03),
         (-.5, -.98, -.25), (.45, -.7, .25), "white")


@toned("🦵")
def leg(c, tone):
    def field(P):
        Q = P*(1, 1, .95)
        thigh = smin(capsule3(Q, (-.26, .66, 0), (.26, .06, 0), .3, .19), ellipsoid(Q, (-.1, .42, 0), (.3, .42, .28)), .3)
        shin = smin(capsule3(Q, (.26, .03, 0), (-.12, -.7, 0), .19, .1), capsule3(Q, (.1, -.1, 0), (-.05, -.4, 0), .16, .14), .16)
        foot = smin(capsule3(P, (-.14, -.8, 0), (.2, -.86, 0), .12, .075), capsule3(P, (-.13, -.62, 0), (-.18, -.82, 0), .1, .12), .08)
        foot = smin(foot, capsule3(P, (.2, -.86, 0), (.3, -.87, 0), .075, .06), .03)
        d = smin(thigh, shin, .09)
        d = smin(d, foot, .1)
        return smax(d, -.93 - P[..., 1], .03)
    clay(c, "leg", field, (-.6, -.98, -.38), (.5, .97, .38), tone)


@toned("🦶")
def foot(c, tone):
    toes = [((-.36, .5), (-.36, .7), .19), ((-.06, .56), (-.05, .72), .125), ((.17, .5), (.19, .66), .112), ((.35, .4), (.39, .55), .102), ((.47, .24), (.53, .38), .095)]

    def sole(P):
        d = smin(ellipsoid(P, (-.02, .22, 0), (.52, .4, .22)), capsule3(P*(1, 1, 1.25), (.03, .0, 0), (.0, -.6, 0), .34, .33), .24)
        d = smin(d, ellipsoid(P, (-.24, .3, .08), (.27, .24, .19)), .08)                # ball
        d = smin(d, ellipsoid(P, (.01, -.6, .05), (.34, .32, .25)), .08)                # heel
        d = d + .07*np.exp(-((P[..., 0]+.32)**2/.05 + (P[..., 1]+.2)**2/.08))          # arch
        return d
    clay(c, "sole", sole, (-.7, -1, -.4), (.65, .8, .4), tone)
    for i, (a, b, r) in enumerate(toes):
        clay(c, f"toe{i}", lambda P: smin(capsule3(P, (*a, 0), (*b, .02), r*.86, r), ellipsoid(P, (*b, .05), (r, r, r)), .03),
             (min(a[0], b[0])-.25, a[1]-.25, -.3), (max(a[0], b[0])+.25, b[1]+.25, .35), tone, .012)


# ---------------------------------------------------------------- head parts

EAR = blob((-.44, .28), (-.36, .68), (.02, .9), (.42, .72), (.55, .26), (.38, -.24), (.16, -.66), (-.1, -.91), (-.32, -.8), (-.32, -.5), (-.4, -.2), (-.47, .02))


def _ear(P):
    d = sculpt.slab(EAR.buffer(-.02), .26, .12)(P)
    rim = path(P, curve([(-.2, .1), (-.36, .34), (-.27, .64), (.02, .78), (.32, .63), (.42, .24), (.28, -.2), (.1, -.52)], .13), .095)
    bowl = ellipsoid(P, (.02, .28, .3), (.33, .4, .24))
    d = smax(d, -bowl, .05)
    d = smin(d, rim, .05)
    fold = path(P, curve([(-.06, .5), (.12, .4), (.24, .18), (.18, -.12), (.0, -.34), (-.16, -.4)], .1), .075)
    d = smin(d, fold, .05)
    d = smin(d, path(P, curve([(-.34, .02), (-.22, -.1), (-.22, -.24), (-.16, -.38)], .13), .09), .05)    # tragus
    concha = ellipsoid(P, (-.04, -.04, .22), (.17, .24, .2))
    d = smax(d, -concha, .04)
    return smin(d, ellipsoid(P, (-.08, -.66, 0), (.27, .27, .17)), .16)


@toned("👂")
def ear(c, tone):
    clay(c, "ear", _ear, (-.7, -1.05, -.25), (.75, 1.05, .4), tone)
    clay(c, "canal", lambda P: ellipsoid(P, (-.1, -.06, .0), (.07, .12, .1)), (-.3, -.3, -.2), (.1, .2, .2), THROAT)


@toned("🦻")
def hearing_aid(c, tone):
    clay(c, "ear", _ear, (-.7, -1.05, -.25), (.75, 1.05, .4), tone).location.x = -.14
    clay(c, "aid", lambda P: smax(path(P, curve([(.2, .86), (.5, .68), (.62, .3), (.56, -.02)], -.1), .19), np.abs(P[..., 2]+.1)-.15, .05),
         (-.1, -.35, -.4), (.95, 1.1, .2), "steel")
    m = Model(c)
    m.tube([(x, y, z) for (x, y), z in zip(spline([(.16, .92), (-.2, .9), (-.5, .62), (-.46, .28), (-.26, .02), (-.22, -.06)], n=8), np.linspace(.02, .3, 80))],
           .028, "lavender")
    m.ball(-.22, -.1, .24, (.12, .15, .1), "indigo", (0, 0, 15))


@toned("👃")
def nose(c, tone):
    def field(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        a = np.stack([np.abs(x), y, z], -1)
        d = smin(capsule3(P, (0, 1.2, 0), (0, -.35, .12), .22, .34), ellipsoid(P, (0, -.44, .2), (.36, .34, .34)), .16)
        d = smin(d, ellipsoid(a, (.42, -.48, .02), (.29, .27, .27)), .12)
        d = smax(d, y - .92, .03)
        hole = ellipsoid(a, (.24, -.76, .1), (.14, .1, .16))
        return smax(d, -hole, .04)
    clay(c, "nose", field, (-.85, -.95, -.35), (.85, 1, .7), tone)
    m = Model(c)
    for k in (-1, 1):
        m.ball(k*.24, -.68, .08, (.12, .07, .14), THROAT)


# ---------------------------------------------------------------- organs

@emoji("🧠")
def brain(c):
    folds = [[(-.06, .84), (.0, .64), (-.08, .46), (.02, .26), (-.03, .02)], [(0, .56), (.1, .48)], [(-.3, .74), (-.27, .56), (-.36, .4), (-.24, .24), (-.28, .08)],
             [(-.35, .42), (-.48, .36)], [(-.6, .54), (-.5, .4), (-.6, .24), (-.52, .02)], [(-.88, .24), (-.74, .16), (-.76, -.06)],
             [(.2, .8), (.24, .62), (.18, .44), (.28, .24), (.22, 0)], [(.27, .26), (.38, .22)], [(.48, .7), (.44, .52), (.54, .36), (.46, .18), (.52, -.04)],
             [(.74, .48), (.7, .3), (.8, .12), (.74, -.02)], [(-.62, -.17), (-.36, -.09), (0, -.14), (.3, -.09), (.62, -.2), (.86, -.12)],
             [(-.46, -.35), (-.26, -.28), (-.06, -.34), (.16, -.28), (.4, -.35), (.6, -.36)], [(-.3, -.5), (-.1, -.47), (.1, -.51), (.24, -.49)]]
    lines = [spline(f, n=6) for f in folds]

    def field(P):
        d = smin(ellipsoid(P, (0, .2, 0), (.93, .6, .5)), ellipsoid(P, (.0, -.26, .06), (.68, .34, .44)), .06)
        return d - .03 + grooves(P, lines, .05, .085)
    clay(c, "brain", field, (-1.05, -.8, -.6), (1.05, .98, .65), "pink")
    clay(c, "cerebellum", lambda P: ellipsoid(P, (.46, -.52, -.05), (.36, .24, .32)) + .018*np.sin(P[..., 1]*52 + P[..., 0]*12),
         (0, -.85, -.45), (.9, -.2, .35), tint("#D85A78"))
    Model(c).tube([(.2, -.4, -.12), (.26, -.66, -.12), (.3, -.86, -.12)], [.15, .12, .1], tint("#E8909C"))


@emoji("🫀")
def anatomical_heart(c):
    red, blue = "red", tint("#4C86D8")

    def field(P):
        d = smin(ellipsoid(P, (-.07, -.1, 0), (.54, .5, .42)), ellipsoid(P, (.12, -.46, .02), (.34, .46, .34)), .3)
        return d
    ob = clay(c, "heart", field, (-.8, -1, -.55), (.75, .55, .6), red)
    m = Model(c)
    vein = lambda pts, w: stroke(spline(pts), w, .5)
    m.print(ob, [(vein(p, w), col) for p, w, col in (
        ([(.02, .3), (.06, 0), (-.04, -.26), (.08, -.52), (.12, -.74)], .06, "#3E6CC0"), ([(.0, -.18), (-.2, -.34), (-.24, -.52)], .045, "#3E6CC0"),
        ([(.02, -.34), (.2, -.42), (.26, -.6)], .045, "#3E6CC0"), ([(.16, .24), (.3, 0), (.26, -.22), (.36, -.4)], .05, "#A81E22"),
        ([(-.24, .16), (-.34, -.08), (-.44, -.2)], .05, "#A81E22"))])
    for i, (x, y, r) in enumerate(((-.42, .22, (.22, .28, .3)), (.36, .24, (.2, .2, .26)))):
        clay(c, f"atrium{i}", lambda P: ellipsoid(P, (x, y, .1), r), (x-.35, y-.4, -.35), (x+.35, y+.4, .5), tint("#D23A48"))
    m.tube([(x, y, -.02) for x, y in spline([(-.5, -.02), (-.48, .4), (-.46, .86)])], .13, blue)                    # vena cava
    m.tube([(x, y, .02) for x, y in spline([(-.1, .2), (-.18, .52), (.02, .76), (.28, .66), (.36, .3)])], .155, red)   # aorta
    for x, y in ((-.14, .92), (.08, .95), (.29, .88)):
        m.tube([(x*.6+.03, .62, 0), (x, y, 0)], .06, red)
    m.tube([(x, y, .3) for x, y in spline([(.04, .16), (.12, .38), (.36, .48), (.7, .52)])], .125, blue)              # pulmonary artery
    for k, y in ((1, .3), (1, .14), (-1, .22), (-1, .06)):
        m.tube([(k*.4, y, 0), (k*.4+k*.3, y+.03, 0)], .06, red)


@emoji("🫁")
def lungs(c):
    def lobe(k):
        def field(P):
            Q = P*(k, 1, 1)
            d = smin(ellipsoid(Q, (.37, .3, 0), (.25, .46, .3)), ellipsoid(Q, (.53, -.36, .02), (.41, .46, .36)), .3)
            d = smin(d, capsule3(Q, (.62, -.45, 0), (.74, -.7, 0), .2, .14), .2)
            d = smax(d, -ellipsoid(Q, (.0, -.55, .1), (.27, .5, .7)), .12)
            cut = [spline([(.1, .08), (.4, -.04), (.96, -.36)], n=6)] + ([spline([(.42, -.04), (.66, .12), (.86, .16)], n=6)] if k < 0 else [])
            return d + grooves(Q, cut, .04, .07)
        return field
    pink = tint("#F2828A")
    for k in (-1, 1):
        clay(c, f"lung{k}", lobe(k), (-1.0 if k < 0 else 0, -1, -.45), (0 if k < 0 else 1.0, .78, .5), pink)
    m = Model(c)
    for k in (-1, 1):
        m.tube([(x, y, 0) for x, y in spline([(0, .3), (k*.08, .16), (k*.24, .04), (k*.34, 0)])], .062, "cream")
    m.tube([(0, .9, 0), (0, .28, 0)], .085, "cream")
    for y in np.linspace(.36, .88, 6):
        m.ring(0, y, 0, .08, .034, "cream")


@emoji("🦷")
def tooth(c):
    def field(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        a = np.stack([np.abs(x), y, z], -1)
        d = roundbox(P, (0, .34, 0), (.78, .44, .42), .34)
        d = smin(d, ellipsoid(a, (.42, .56, 0), (.42, .32, .42)), .12)
        root = capsule3(a, (.4, .25, 0), (.46, -.8, 0), .38, .11)
        d = smin(d, root, .14)
        d = d + .06*np.exp(-(x**2/.03 + (y-.86)**2/.03))
        return d
    clay(c, "tooth", field, (-1, -1, -.6), (1, 1, .6), "white")


@emoji("🦴")
def bone(c):
    u, v = np.array((.7, .7, 0))/.99, np.array((-.7, .7, 0))/.99

    def field(P):
        d = capsule3(P, -.6*u, .6*u, .165)
        for s in (-1, 1):
            for t in (-1, 1):
                d = smin(d, ellipsoid(P, s*.68*u + t*.2*v, (.245,)*3), .07)
        return d
    clay(c, "bone", field, (-1, -1, -.35), (1, 1, .35), "white")


# ---------------------------------------------------------------- eyes and mouths

def _iris(c, x, y, rx, ry, inside):
    iris = pill(x, y, rx, ry).intersection(inside)
    c.flat(iris, INK)
    c.glint(iris, x+.1*rx, y-.7*ry, 1.05*rx, .95*ry, "#A05A28", .6)
    c.glint(iris, x-.28*rx, y+.42*ry, .5*rx, .5*rx, "#FFFFFF", 1)
    c.flat(ell(x-.28*rx, y+.42*ry, .24*rx, .24*rx), "#FFFFFF")


@emoji("👀")
def pair_of_eyes(c):
    for k in (-1, 1):
        w = pill(k*.48, 0, .42, .72)
        c.puff(w, "white", .7)
        _iris(c, k*.48-.12, -.12, .24, .32, w.buffer(-.03))


@emoji("👁")
def eye(c):
    w = blob((-.92, -.06), (-.5, .38), (0, .56), (.5, .38), (.92, -.06), (.5, -.42), (0, -.55), (-.5, -.42))
    c.puff(w, "white", .6)
    _iris(c, 0, -.02, .38, .46, w.buffer(-.03))
    lid = w.difference(affinity.translate(w, 0, -.17))
    c.puff(lid, "indigo", .5)


@emoji("👅")
def tongue(c):
    g = blob((-.7, .5), (0, .6), (.7, .5), (.76, -.15), (.54, -.68), (0, -.9), (-.54, -.68), (-.76, -.15))

    def field(P):
        return sculpt.slab(g, .5, .22)(P) + .09*np.exp(-(P[..., 0]/.09)**2)*np.clip((P[..., 1]+.55)/.5, 0, 1)*(P[..., 2] > 0)
    clay(c, "tongue", field, (-.85, -1, -.35), (.85, .75, .35), tint("#F26F6A"))
    lip = blob((-.95, .9), (-.74, .62), (-.4, .47), (0, .42), (.4, .47), (.74, .62), (.95, .9), (.6, .76), (0, .7), (-.6, .76))
    Model(c).slab(lip, .3, tint("#62180F"), z=.2, bevel=.08)


TOP_LIP = blob((-.94, 0), (-.56, .3), (-.24, .5), (0, .42), (.24, .5), (.56, .3), (.94, 0), (.5, .1), (.2, .13), (0, .09), (-.2, .13), (-.5, .1))
LOW_LIP = blob((-.94, 0), (-.5, -.12), (0, -.17), (.5, -.12), (.94, 0), (.6, -.36), (.26, -.54), (0, -.57), (-.26, -.54), (-.6, -.36))


def _mouth(c, low, teeth):
    c.puff(blob((-.86, 0), (0, .3), (.86, 0), (0, -.36)), tint("#74180E"), .1)
    c.puff(teeth, "white", .3)
    c.puff(TOP_LIP, "red", .7)
    c.puff(low, "red", .8)


@emoji("👄")
def lips(c):
    _mouth(c, LOW_LIP, blob((-.55, .14), (0, .16), (.55, .14), (.4, .01), (0, -.03), (-.4, .01)))


@emoji("🫦")
def biting_lip(c):
    low = blob((-.94, 0), (-.6, .0), (-.3, -.02), (.02, -.1), (.4, -.2), (.94, 0), (.66, -.34), (.3, -.54), (0, -.54), (-.3, -.42), (-.6, -.22))
    _mouth(c, low, blob((-.55, .14), (0, .16), (.55, .14), (.5, .0), (.1, -.03), (-.4, .01)))
    for x in (-.32, -.1):
        c.puff(rbox(x-.105, -.12, x+.105, .16, .05), "white", .5)
    c.puff(TOP_LIP, "red", .7)
