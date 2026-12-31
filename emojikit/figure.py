"""Whole people: soft toy bodies with a big faceless head, posed by joint positions and sculpted in one go.

    P = pose(pelvis=(0, -.2), neck=(0, .22), face=-90,             # -90 faces left, 0 the camera, 90 right
             armL=[(.1, 0), (-.08, -.2)], armR=[...],              # elbow, wrist
             legL=[(-.1, -.5), (.1, -.8)], legR=[...],             # knee, ankle
             toeL=(-1, 0), toeR=(-1, .2))                          # which way the shoe points
    person(c, P, tone, who="man")                                  # default clothes and hair
    person(c, P, tone, who="woman", wear=dict(top="red", sleeve=0, legs="indigo", leg=.6), hat=("helmet", "red"))

L and R are the person's own left and right: facing left, L is nearest the camera; facing the camera, L is on the right
of the picture. Points may be 2D: z then follows from the shoulder or hip they hang from. Every length is in canvas units;
pose(s=...) scales thickness and head. A standing figure at s=1 is about 1.85 tall. Everything except the final placement is cached.

Clothes are separate, slightly thicker solids over the skin, so nothing is coplanar:
    top (material or None), sleeve and leg: 0 none, 1 to the elbow / knee, 2 to the wrist / ankle
    skirt=(material, hem point, waist radius, hem radius)   socks   gloves   shoes   sole
"""
from functools import lru_cache, wraps

import numpy as np

from . import sculpt
from .palette import tint
from .props import Model
from .sculpt import capsule3, ellipsoid, roundbox, smax, smin

HAIR = ("blond", "blond", "blond", "hair", "hairdark", "hairdark")     # default per skin tone
DENIM = tint("#4C5A9C")
SHOE = tint("#343858")
CLOTHES = {"person": "purple", "man": "green", "woman": "blue"}
STYLE = {"person": "tousled", "man": "short", "woman": "long"}
HEAD_R = (.43, .47, .42)            # head space: origin in the middle of the skull, y up, z out of the face
HEAD = .64                          # head space to canvas units at s=1
GENDERS = {"person": "", "man": "\u200d♂️", "woman": "\u200d♀️"}


# ------------------------------------------------------------------ placing cached geometry

def matrix(c):
    a, b, d, e, f, g = c.m
    return np.array([[a, b, 0, f], [d, e, 0, g], [0, 0, c._scale, c.depth], [0, 0, 0, 1]])


def place(c, name, geometry, mat, local=None):
    from .canvas import material
    M = matrix(c)
    return sculpt.add(c.col, name, geometry, material(mat), M if local is None else M@local)


_solids = {}


def solid(c, key, field, lo, hi, mat, step=.018, local=None):
    """One-off sculpted solid in canvas coordinates, cached under key. Unlike Model parts it follows c.at mirroring and rotation."""
    if key not in _solids:
        _solids[key] = sculpt.mesh(field, lo, hi, step)
    return place(c, "solid", _solids[key], mat, local)


def _regroup(c, old, fix):
    """Hang everything drawn since old under one new parent, which fix() then places."""
    import bpy
    root = bpy.data.objects.new("group", None)
    for ob in [o for o in c.col.objects if o not in old and o.parent is None]:
        ob.parent = root
    c.col.objects.link(root)
    fix(root)


def mirrored(draw):
    """Turn a drawing round to face the other way. Mirrors everything it adds, Model props included."""
    @wraps(draw)
    def flipped(c, *a, **k):
        old = set(c.col.objects)
        draw(c, *a, **k)
        _regroup(c, old, lambda root: setattr(root, "scale", (-1, 1, 1)))
    return flipped


def framed(draw, size=1.87, most=1.15):
    """Centre a finished drawing and scale it so that its longer side fills the frame, or its share of it inside a c.at."""
    @wraps(draw)
    def fitted(c, *a, **k):
        import bpy
        old = set(c.col.objects)
        draw(c, *a, **k)
        bpy.context.view_layer.update()
        lo, hi = np.full(2, 9.0), np.full(2, -9.0)
        for ob in [o for o in c.col.objects if o not in old and o.type in ("MESH", "CURVE")]:
            if ob.type == "MESH":
                v = np.empty(len(ob.data.vertices)*3, np.float32)
                ob.data.vertices.foreach_get("co", v)
                v = v.reshape(-1, 3)
            else:
                v = np.array(ob.bound_box)
            M = np.array(ob.matrix_world)
            v = (v@M[:3, :3].T + M[:3, 3])[:, :2]
            lo, hi = np.minimum(lo, v.min(0)), np.maximum(hi, v.max(0))
        z = min(size*c._scale/(hi-lo).max(), most)
        at = np.array([c.m[4], c.m[5]])

        def fix(root):
            root.scale = (z,)*3
            root.location = (*(at-(lo+hi)/2*z), c.depth*(1-z))
        _regroup(c, old, fix)
    return fitted


def rotation(yaw=0, pitch=0, roll=0):
    """yaw > 0 turns the face to the right of the picture, pitch > 0 looks up, roll > 0 tips the crown to the left."""
    y, p, r = np.radians([yaw, -pitch, roll])
    Y = np.array([[np.cos(y), 0, np.sin(y)], [0, 1, 0], [-np.sin(y), 0, np.cos(y)]])
    X = np.array([[1, 0, 0], [0, np.cos(p), -np.sin(p)], [0, np.sin(p), np.cos(p)]])
    Z = np.array([[np.cos(r), -np.sin(r), 0], [np.sin(r), np.cos(r), 0], [0, 0, 1]])
    return Z@Y@X


# ------------------------------------------------------------------ pose

def unit(v):
    v = np.array(v, float)
    return v/max(np.linalg.norm(v), 1e-9)


def _freeze(v):
    if isinstance(v, dict):
        return tuple((k, _freeze(x)) for k, x in sorted(v.items()))
    if isinstance(v, (list, tuple, np.ndarray)):
        return tuple(_freeze(x) for x in v)
    return float(v) if isinstance(v, (int, float, np.number)) else v


def pose(pelvis, neck, face=0, armL=None, armR=None, legL=None, legR=None, toeL=None, toeR=None, spine=None,
         head=None, look=None, s=1.0, wide=1.0, handL="mitt", handR="mitt", palmL=None, palmR=None, cut=None):
    """Work out every joint. look: (yaw, pitch, roll) of the head, by default as the body faces. spine: middle of a bent back.
    cut: height at which the body is sawn off flat, for busts and people standing in water."""
    p3 = lambda q, z=0.0: np.array([*q, z] if len(q) == 2 else q, float)
    pelvis = p3(pelvis)
    neck = p3(neck, pelvis[2])
    up = unit(neck-pelvis)
    fwd = np.array([np.sin(np.radians(face)), 0, np.cos(np.radians(face))]) if np.isscalar(face) else unit(face)
    side = unit(np.cross(up, fwd))                        # towards the person's left
    fwd = np.cross(side, up)
    J = dict(pelvis=pelvis, neck=neck, side=side, fwd=fwd, up=up, s=s, wide=wide, cut=cut,
             spine=(pelvis+neck)/2 if spine is None else p3(spine, (pelvis[2]+neck[2])/2))
    for k, sg in (("L", 1), ("R", -1)):
        sh = neck + side*sg*.155*s*wide - up*.075*s
        hip = pelvis + side*sg*.085*s*wide
        for name, root, pts in (("arm", sh, {"L": armL, "R": armR}[k]), ("leg", hip, {"L": legL, "R": legR}[k])):
            if pts is None:
                continue
            J[name+k] = [root] + [p3(q, root[2]) for q in pts]
        toe = {"L": toeL, "R": toeR}[k]
        J["toe"+k] = unit(fwd if toe is None else p3(toe))
        J["hand"+k] = {"L": handL, "R": handR}[k]
        palm = {"L": palmL, "R": palmR}[k]                # where the thumb points
        J["palm"+k] = unit(fwd if palm is None else p3(palm))
    if look is None:
        look = (face if np.isscalar(face) else np.degrees(np.arctan2(fwd[0], fwd[2])), 0, 0)
    J["look"] = look
    J["head"] = neck + unit(up + np.array([0, 1.2, 0]))*.335*s if head is None else p3(head, neck[2])
    return _freeze(J)


# ------------------------------------------------------------------ fields

def _limb(P, pts, r, ends=None, k=.02):
    """Tapered tube through three joints. ends: how many bones it covers (1.5 stops halfway down the second)."""
    pts = [np.array(q) for q in pts]
    n = len(pts)-1 if ends is None else min(ends, len(pts)-1)
    d = None
    for i in range(int(np.ceil(n-1e-6))):
        a, b = pts[i], pts[i+1]
        e = capsule3(P, a, b, r[i], r[i+1])
        if ends is not None and i+1 >= n-1e-6:            # hem
            stop = a + (b-a)*(n-i)
            e = smax(e, (P-stop)@unit(b-a), .02)
        d = e if d is None else smin(d, e, k)
    return d


def _near(P, q, a, b, k0, k1):
    """Fillet size that is k0 within a of the joint q and fades to k1 beyond b."""
    t = np.clip((np.linalg.norm(P-np.array(q), axis=-1)-a)/(b-a), 0, 1)
    return k0 + (k1-k0)*t


def _trunk(P, J, grow, part="all"):
    s, w, side = J["s"], J["wide"], np.array(J["side"])
    pelvis, spine, neck, up = (np.array(J[k]) for k in ("pelvis", "spine", "neck", "up"))
    chest = neck - unit(neck-spine)*.13*s
    rel = P-pelvis
    lat = rel@side
    t = np.clip((rel@up)/max(np.linalg.norm(chest-pelvis), 1e-6), 0, 1)
    half = (.05 + .035*t)*s*w
    Q = P - (np.clip(lat, -half, half))[..., None]*side       # thickened sideways
    a = capsule3(Q, pelvis, spine, (.135+grow)*s, (.128+grow)*s)
    b = capsule3(Q, spine, chest, (.128+grow)*s, (.12+grow)*s)
    return smin(a, b, .05*s)


ARM = (.082, .072, .062)
LEG = (.118, .098, .078)


def _shirt(P, J, sleeve, grow=.022, low=None):
    s = J["s"]
    d = _trunk(P, J, grow)
    for k in "LR":
        if "arm"+k in J and sleeve:
            a = J["arm"+k]
            e = _limb(P, a, [(r+grow)*s for r in ARM], sleeve)
            d = smin(d, e, _near(P, a[0], .1*s, .22*s, .06*s, .008))
    if low is not None:                                    # hem at this distance below the pelvis
        up = np.array(J["up"])
        d = smax(d, -((P-np.array(J["pelvis"]))@up) - low*s, .02)
    return d


def _trousers(P, J, leg, grow=.012):
    s, up = J["s"], np.array(J["up"])
    pelvis = np.array(J["pelvis"])
    d = smax(_trunk(P, J, grow), (P-pelvis)@up - .06*s, .03)
    for k in "LR":
        if "leg"+k in J and leg:
            a = J["leg"+k]
            e = _limb(P, a, [(r+grow)*s for r in LEG], leg)
            d = smin(d, e, _near(P, a[0], .1*s, .25*s, .06*s, .008))
    return d


def _skin(P, J, arms=True, legs=True):
    s = J["s"]
    d = capsule3(P, np.array(J["neck"])-np.array(J["up"])*.08*s, J["head"], .085*s, .085*s)
    d = np.minimum(d, _trunk(P, J, -.02))
    for k in "LR":
        if "arm"+k in J and arms:
            d = smin(d, _limb(P, J["arm"+k], [r*s for r in ARM]), _near(P, J["arm"+k][0], .1*s, .22*s, .05*s, .006))
        if "leg"+k in J and legs:
            d = smin(d, _limb(P, J["leg"+k], [r*s for r in LEG]), _near(P, J["leg"+k][0], .1*s, .22*s, .05*s, .006))
    return d


def _hand(P, J, k):
    """A mitten: palm and four fingers in one, and a thumb."""
    s, (_, elbow, wrist), kind = J["s"], J["arm"+k], J["hand"+k]
    wrist = np.array(wrist)
    d = unit(wrist-np.array(elbow))
    t = np.array(J["palm"+k])
    t = unit(t - d*(t@d))
    n = np.cross(d, t)
    Q = np.stack([(P-wrist)@t, (P-wrist)@d, (P-wrist)@n], -1)/s
    wristy = capsule3(Q, (0, -.03, 0), (0, .04, 0), .06, .062)
    if kind == "point":                                    # one finger out
        e = np.minimum(ellipsoid(Q, (0, .07, 0), (.09, .09, .085)), capsule3(Q, (.03, .1, 0), (.03, .24, 0), .036, .032))
    elif kind == "fist":
        e = smin(ellipsoid(Q, (0, .07, 0), (.095, .095, .088)), capsule3(Q, (.05, .06, .05), (.0, .1, .085), .034), .015)
    elif kind == "flat":                                   # palm flat on something
        e = smin(ellipsoid(Q, (0, .1, 0), (.085, .13, .052)), capsule3(Q, (.05, .06, 0), (.12, .13, 0), .034), .02)
    else:
        e = smin(ellipsoid(Q, (0, .085, 0), (.085, .115, .07)), capsule3(Q, (.04, .05, .01), (.1, .1, .015), .034), .025)
    return smin(wristy, e, .04)*s


def _foot(J, k):
    """Origin on the ankle; axes sideways, up, towards the toes."""
    knee, ankle = (np.array(q) for q in J["leg"+k][-2:])
    f = np.array(J["toe"+k])
    up = unit(knee-ankle)
    up = unit(up - f*(up@f)) if abs(up@f) < .95 else unit(np.array(J["up"]) - f*(np.array(J["up"])@f))
    return ankle, np.stack([np.cross(up, f), up, f])


def _shoe(P, J, k, sole=False):
    s = J["s"]
    o, A = _foot(J, k)
    Q = (P-o)@A.T/s
    e = capsule3(Q*(1, 1, 1), (0, -.045, -.03), (0, -.05, .16), .105, .1)
    e = smin(e, capsule3(Q, (0, .04, 0), (0, -.02, 0), .092, .1), .05)
    if sole:
        e = smax(e-.014, np.abs(Q[..., 1]+.11) - .022, .012)
    else:
        e = smax(e, -Q[..., 1]-.11, .02)
    return e*s


def _bounds(J, keys):
    pts = np.array([q for k in keys if k in J for q in (J[k] if isinstance(J[k][0], tuple) else [J[k]])])
    m = .26*J["s"]
    return pts.min(0)-m, pts.max(0)+m


# Regions of the trunk in body coordinates: x to the person's left, y up from the neck, z forward.
PATCHES = {
    "vee": lambda Q: np.maximum(np.abs(Q[..., 0]) - .1 - .42*(Q[..., 1]+.06), -Q[..., 2]),
    "tie": lambda Q: np.maximum(np.abs(Q[..., 0]) - .028 + .05*np.clip(Q[..., 1]+.2, -.1, .1), np.maximum(-Q[..., 2], -.34-Q[..., 1])),
    "belt": lambda Q: np.abs(Q[..., 1]+.4) - .035,
    "stripe": lambda Q: np.abs(np.abs(Q[..., 0]) - .19) - .03,
    "bib": lambda Q: np.maximum(np.maximum(np.abs(Q[..., 0]) - .12, np.abs(Q[..., 1]+.24)-.12), -Q[..., 2]),
    "back": lambda Q: np.maximum(np.maximum(np.abs(Q[..., 0]) - .12, np.abs(Q[..., 1]+.22)-.12), Q[..., 2]),
    "vest": lambda Q: np.maximum(np.abs(Q[..., 1]+.21) - .17, .045 - np.abs(Q[..., 0]) - (Q[..., 2] < 0)),
}


@lru_cache(None)
def _part(frozen, part, *opt):
    """Mesh one garment or body part of a pose."""
    J = dict(frozen)
    s = J["s"]
    step = .0155*max(s, .6)
    def carve(field, lo, hi, step):
        if J["cut"] is None:
            return sculpt.mesh(field, lo, hi, step)
        lo = np.maximum(lo, (-9, J["cut"]-.06, -9))
        return sculpt.mesh(lambda P: smax(field(P), J["cut"]-P[..., 1], .012), lo, hi, step)
    core = ("pelvis", "spine", "neck")
    if part == "skin":
        return carve(lambda P: _skin(P, J), *_bounds(J, (*core, "head", "armL", "armR", "legL", "legR")), step)
    if part == "top":
        return carve(lambda P: _shirt(P, J, *opt), *_bounds(J, (*core, "armL", "armR")), step)
    if part == "legs":
        return carve(lambda P: _trousers(P, J, *opt), *_bounds(J, ("pelvis", "legL", "legR")), step)
    if part.startswith("hand"):
        w = np.array(J["arm"+part[-1]][-1])
        return carve(lambda P: _hand(P, J, part[-1]) - (opt[0] if opt else 0), w-.26*s, w+.26*s, .013*s)
    if part.startswith(("shoe", "sole")):
        w = np.array(J["leg"+part[-1]][-1])
        return carve(lambda P: _shoe(P, J, part[-1], part[:4] == "sole"), w-.32*s, w+.32*s, .014*s)
    if part.startswith("sock"):
        a = np.array(J["leg"+part[-1]])
        lo, hi = opt
        def field(P):
            d = _limb(P, a, [(r+.012)*s for r in LEG])
            i = 1 if lo >= 1 else 0
            u = unit(a[i+1]-a[i])
            top, bottom = a[i]+(a[i+1]-a[i])*(lo-i), a[i]+(a[i+1]-a[i])*(hi-i)
            return smax(smax(d, -((P-top)@u), .015), (P-bottom)@u, .015)
        return carve(field, a.min(0)-.2*s, a.max(0)+.2*s, step)
    if part == "patch":                                    # something worn flat on the trunk, see PATCHES
        kind, grow = opt
        o, A = np.array(J["neck"]), np.stack([np.array(J[k]) for k in ("side", "up", "fwd")])
        return carve(lambda P: smax(_trunk(P, J, grow), PATCHES[kind]((P-o)@A.T/s)*s, .012), *_bounds(J, core), .012*max(s, .6))
    if part == "skirt":
        hem, r0, r1, *ruffle = opt                         # ruffle: (number of folds, depth)
        a = np.array(J["pelvis"]) + np.array(J["up"])*.09*s
        b = np.array([*hem, a[2]] if len(hem) == 2 else hem)
        side, u, L = np.array(J["side"]), unit(b-a), np.linalg.norm(b-a)
        def field(P):
            R = P-a
            t = R@u
            R = R - t[..., None]*u
            lat = R@side
            q = np.sqrt((lat/1.12)**2 + np.maximum((R*R).sum(-1) - lat**2, 0))
            r = np.interp(t/L, [0, .4, 1], [r0, r0+(r1-r0)*.5, r1])
            if ruffle:
                n, deep = ruffle[0]
                r = r*(1 + deep*np.clip(t/L, 0, 1.1)**1.5*np.cos(n*np.arctan2(lat, R@np.cross(side, u))))
            return smax((q-r)*L/np.hypot(L, r1-r0), np.abs(t-L/2)-L/2, .03)
        m = max(r0, r1)*1.35 + .05
        return carve(field, np.minimum(a, b)-m, np.maximum(a, b)+m, step)
    raise ValueError(part)


# ------------------------------------------------------------------ heads, in head space

def _skull(P, nose):
    d = ellipsoid(P, (0, 0, 0), HEAD_R)
    if nose:                                                                  # just enough for a profile to read
        d = smin(d, ellipsoid(P, (0, -.06, .42), (.045, .055, .055)), .08)
    for k in (-1, 1):
        d = smin(d, ellipsoid(P, (k*.44, -.04, .02), (.06, .1, .075)), .03)
    return d


def _cap(P, thick=.085, line=None):
    """Hair of real thickness around the skull, cut back to a hairline."""
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    d = ellipsoid(P, (0, .01, -.02), [r+thick for r in HEAD_R])
    opening = np.interp(z, [-.34, -.12, .06, .2, .34], line or [-.34, -.2, .04, .2, .26]) - .16*x*np.clip(z/.2, 0, 1) + .35*x*x - y
    return d, opening


def _hair(P, style, tail, covered):
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    if style in ("pony", "bun", "pigtails"):
        d, opening = _cap(P, .07, [-.24, -.12, .1, .24, .28])
    else:
        d, opening = _cap(P)
    if style == "short":
        d = smin(d, ellipsoid(P, (-.1, .42, .12), (.3, .13, .26)), .12)
    elif style == "tousled":                               # short, over the tops of the ears, with a fringe in three locks
        d = smin(d, ellipsoid(P, (0, .4, .02), (.36, .17, .32)), .12)
        for k in (-1, 1):
            d = smin(d, ellipsoid(P, (k*.42, .1, -.06), (.13, .24, .26)), .08)
        for a, b in (((-.02, .5, .2), (-.3, .25, .36)), ((.08, .5, .22), (-.02, .26, .44)), ((.16, .48, .2), (.29, .27, .36))):
            d = smin(d, capsule3(P, a, b, .13, .06), .045)
        low = np.interp(z, [-.4, -.1, .12, .24, .34], [-.26, -.14, -.06, .15, .18])
        d = smax(d, low + .02*np.cos(x*22) - y, .04)
        return smax(d, ellipsoid(P, (0, .01, -.02), [r+.045 for r in HEAD_R]) - 3*np.clip(.2-y, 0, 1), .03) if covered else d
    else:
        d = smin(d, ellipsoid(P, (0, .4, .0), (.3, .12, .3)), .14)
    if style in ("medium", "long", "flow"):
        low = {"medium": -.3, "long": -.68, "flow": -.3}[style]
        bend = np.clip(-(y+.1), 0, 1)
        X, Z = x, z + .06 + (.0 if style == "medium" else .12*bend)
        fall = np.sqrt((X/(.54+.06*bend))**2 + (Z/(.44+.06*bend))**2)*.44 - .44
        fall = smax(smax(fall, y - .3, .1), low - y, .13)
        d = smin(d, fall, .1)
        opening = smin(opening, z + .04 - .3*np.clip(y/.3, 0, 1), .05)      # only the face is cut free
        opening = smin(opening, np.interp(y, [-.6, -.24, .26], [.27, .36, .42]) - np.abs(x), .05)
    d = smax(d, opening, .045)
    if covered:                                            # pressed flat under a hat
        d = smax(d, ellipsoid(P, (0, .01, -.02), [r+.045 for r in HEAD_R]) - 3*np.clip(.2-y, 0, 1), .03)
    if style == "bun" and not covered:
        d = smin(d, ellipsoid(P, (0, .6, -.14), (.18, .17, .18)), .04)
    if style == "pigtails":
        for k in (-1, 1):
            for a, b, q, r in (((k*.42, .1, -.08), (k*.6, .06, -.08), .07, .13), ((k*.6, .06, -.08), (k*.66, -.26, -.06), .13, .05)):
                d = smin(d, capsule3(P, a, b, q, r), .03)
    if tail:
        pts, r = tail
        for i in range(len(pts)-1):
            d = smin(d, capsule3(P, pts[i], pts[i+1], r[i], r[i+1]), .05)
    return d


TAILS = {
    "pony": (((0, .16, -.42), (0, .2, -.62), (0, -.06, -.8), (0, -.42, -.84)), (.08, .15, .16, .04)),
    "flow": (((0, .1, -.3), (.0, -.02, -.62), (0, .04, -.95), (0, -.06, -1.2)), (.3, .27, .18, .04)),
    "streak": (((0, .16, -.42), (0, .22, -.64), (0, .14, -.92), (0, .2, -1.16)), (.08, .15, .13, .03)),
}


COVERS = ("shower", "helmet", "hard", "swim", "cap", "bowler", "fedora", "hood")


def _dome(P, thick, cut, k=.03):
    return smax(ellipsoid(P, (0, .02, -.02), [r+thick for r in HEAD_R]), cut-P[..., 1], k)


def _hat(P, kind):
    x, y, z = P[..., 0], P[..., 1], P[..., 2]
    if kind == "helmet":                                   # bike and riding helmets
        d = smax(ellipsoid(P, (0, .06, -.04), (.56, .56, .6)), .1 - .12*z - y, .05)
        for q in (-.2, 0, .2):                             # vents pressed in
            d = smax(d, -(capsule3(P*(1, 1, 1), (q, .62, .36), (q, .62, -.36), .06)), .03)
        return d
    if kind == "hard":
        return smin(smax(ellipsoid(P, (0, .06, -.02), (.54, .54, .55)), .14-y, .03), capsule3(P*(1, 2.2, 1), (0, .4, .3), (0, .36, .56), .2), .05)
    if kind == "swim":
        return smax(_dome(P, .055, -.9), .12 + .3*np.clip(-z, -.3, .1)*1.0 - .2*np.clip(-z/.4, 0, 1)*1.4 - y, .03)
    if kind == "cap":                                      # peaked cap
        d = _dome(P, .1, .12)
        return smin(d, smax(ellipsoid(P, (0, .14, .5), (.36, .06, .34)), .3-z, .02), .03)
    if kind == "band":                                     # sweatband
        return smax(_dome(P, .1, -.9), np.abs(y-.2-.0*z)-.075, .03)
    if kind == "bowler":
        d = smin(smax(ellipsoid(P, (0, .3, -.02), (.5, .52, .5)), .28-y, .02), smax(ellipsoid(P, (0, .3, -.02), (.74, .1, .72)), -1-y, .02), .04)
        return d
    if kind == "fedora":
        crown = smax(smax(ellipsoid(P, (0, .2, -.02), (.5, .62, .52)), .2-y, .02), -ellipsoid(P, (0, .84, .05), (.12, .12, .42)), .06)
        return smin(crown, ellipsoid(P, (0, .24, 0), (.72, .055, .74)), .04)
    if kind == "kiss":                                     # puckered lips
        return smin(ellipsoid(P, (0, -.185, .385), (.085, .042, .085)), ellipsoid(P, (0, -.245, .37), (.075, .042, .085)), .02)
    if kind == "bowband":
        return smax(ellipsoid(P, (0, .3, -.02), (.515, .54, .515)), np.abs(y-.44)-.05, .01)
    if kind == "shower":                                   # puffy shower cap with a gathered edge
        a = np.arctan2(x, z)
        d = smax(ellipsoid(P, (0, .16, -.06), (.55, .54, .57)) + .012*np.cos(12*a), .14 + .1*z - y, .04)
        return smin(d, np.hypot(np.hypot(x/.97, z+.02)-.46, y-.16-.1*z)-.055-.012*np.cos(18*a), .03)
    if kind == "fedoraband":
        return smax(smax(ellipsoid(P, (0, .2, -.02), (.52, .64, .54)), np.abs(y-.36)-.05, .01), .1-y, .01)
    if kind == "rose":
        d = np.linalg.norm(P-(.34, .3, .28), axis=-1)-.12
        for t in range(5):
            d = smin(d, np.linalg.norm(P-(.34+.1*np.cos(t*1.257), .3+.1*np.sin(t*1.257), .27), axis=-1)-.085, .015)
        return d
    if kind == "ears":                                     # bunny ears
        d = smax(_dome(P, .115, -.9), np.maximum(np.abs(z+.02)-.045, .12-y), .02)
        for k in (-1, 1):
            e = ellipsoid((P-(k*.22, .86, -.02))@rotation(roll=-k*9), (0, 0, 0), (.115, .36, .08))
            d = smin(d, e, .02)
        return d
    if kind == "ears_in":
        d = None
        for k in (-1, 1):
            e = ellipsoid((P-(k*.22, .85, .045))@rotation(roll=-k*9), (0, 0, 0), (.06, .26, .045))
            d = e if d is None else np.minimum(d, e)
        return d
    if kind == "shades":
        d = smax(_dome(P, .06, -.9), np.maximum(np.abs(y-.02)-.09 - .02*np.abs(x), .1-z), .03)
        return smax(d, .03-np.abs(x) - 5*np.clip(y-.03, 0, 1), .02)
    if kind == "goggles":
        return smax(_dome(P, .1, -.9), np.maximum(np.abs(y-.02)-.1, .16-z), .05)
    if kind == "strap":
        return smax(_dome(P, .1, -.9), np.abs(y-.04)-.045, .02)
    if kind == "mask":                                     # fencing mask
        return smax(smin(ellipsoid(P, (0, .0, .06), (.49, .54, .56)), ellipsoid(P, (0, -.36, .2), (.33, .3, .36)), .15), .12-z-.1*y, .03)
    if kind == "hood":
        d = smin(ellipsoid(P, (0, .0, .0), (.53, .57, .53)), ellipsoid(P, (0, -.36, .12), (.38, .3, .36)), .15)
        return d
    raise ValueError(kind)


@lru_cache(None)
def _headpart(kind, *opt):
    if kind == "skull":
        return sculpt.mesh(lambda P: _skull(P, *opt), (-.6, -.6, -.6), (.6, .6, .6), .03)
    if kind == "hair":
        style, tail, covered = opt
        tail = TAILS.get(tail or style)
        lo, hi = np.array((-.8, -.95, -.75)), np.array((.8, .9, .6))
        if tail:
            q = np.array(tail[0])
            lo, hi = np.minimum(lo, q.min(0)-.3), np.maximum(hi, q.max(0)+.3)
        return sculpt.mesh(lambda P: _hair(P, style, tail, covered), lo, hi, .028)
    return sculpt.mesh(lambda P: _hat(P, kind), (-.95, -.9, -.95), (.95, 1.4, 1.1), .026)


def freckles(c, skull, J, color="#A04808", r=.05, alpha=.85, spots=tuple((k*x, y) for k in (-1, 1) for x, y in ((.15, -.13), (.27, -.12), (.21, -.21)))):
    """On the cheeks of children: spots in the skin itself, so that no outline makes eyes of them."""
    from .canvas import linear
    m = skull.active_material.copy()
    skull.data.materials[0] = m
    t = m.node_tree
    add, link = t.nodes.new, t.links.new
    base = t.nodes["Principled BSDF"].inputs["Base Color"]
    M = matrix(c)@headspace(J)
    size = np.linalg.norm(M[:3, 0])*r
    at = add("ShaderNodeTexCoord").outputs["Object"]
    for x, y in spots:
        far, fade, mix = add("ShaderNodeVectorMath"), add("ShaderNodeMapRange"), add("ShaderNodeMix")
        far.operation, fade.interpolation_type, mix.data_type = "DISTANCE", "SMOOTHSTEP", "RGBA"
        far.inputs[1].default_value = (M@(x, y, HEAD_R[2]*(1 - (x/HEAD_R[0])**2 - (y/HEAD_R[1])**2)**.5, 1))[:3]
        fade.inputs["From Min"].default_value, fade.inputs["From Max"].default_value = .25*size, size
        fade.inputs["To Min"].default_value, fade.inputs["To Max"].default_value = alpha, 0
        mix.inputs[7].default_value = linear(color)
        link(at, far.inputs[0])
        link(far.outputs["Value"], fade.inputs["Value"])
        link(fade.outputs[0], mix.inputs[0])
        link(base.links[0].from_socket, mix.inputs[6])
        link(mix.outputs[2], base)


def headspace(J):
    J = dict(J)
    M = np.eye(4)
    M[:3, :3] = rotation(*J["look"])*HEAD*J["s"]
    M[:3, 3] = J["head"]
    return M


def head(c, J, tone, hair=None, style="short", hats=(), tail=None):
    """The head alone. hats: list of (kind, material), see _hat."""
    M = headspace(J)
    skull = place(c, "head", _headpart("skull", abs(dict(J)["look"][0]) > 40), tone, M)
    if style and style != "none":
        covered = any(k in COVERS for k, _ in hats)
        place(c, "hair", _headpart("hair", style, tail, covered), hair or HAIR[int(tone[-1])], M)
    for kind, mat in hats:
        place(c, kind, _headpart(kind), mat, M)
    return skull


# ------------------------------------------------------------------ the whole person

def person(c, J, tone="skin0", who="person", wear=None, hair=None, style=None, hats=(), tail=None, skull=1.0, freckled=False):
    """who: person, man or woman; picks clothes and hair unless wear / style say otherwise. skull: size of the head for its body. freckled: for children."""
    w = dict(top=CLOTHES[who], sleeve=.75, legs=DENIM, leg=1.95, shoes=SHOE, sole=None, socks=None, gloves=None, skirt=None, low=.03, patches=())
    w.update(wear or {})
    j = dict(J)
    place(c, "skin", _part(J, "skin"), tone)
    if w["legs"]:
        place(c, "legs", _part(J, "legs", w["leg"]), w["legs"])
    if w["top"]:
        place(c, "top", _part(J, "top", w["sleeve"], w.get("grow", .026), w["low"]), w["top"])
    for kind, mat, *g in w["patches"]:
        place(c, "patch", _part(J, "patch", kind, *(g or [.04])), mat)
    if w["skirt"]:
        mat, *shape = w["skirt"]
        place(c, "skirt", _part(J, "skirt", *_freeze(shape)), mat)
    for k in "LR":
        if "arm"+k in j and j["hand"+k] != "none":
            place(c, "hand", _part(J, "hand"+k, *([.012] if w["gloves"] else [])), w["gloves"] or tone)
        if "leg"+k in j:
            if w["socks"]:
                mat, lo, hi = w["socks"]
                place(c, "sock", _part(J, "sock"+k, lo, hi), mat)
            if j["toe"+k]:
                place(c, "shoe", _part(J, "shoe"+k), w["shoes"] or tone)
                if w["sole"]:
                    place(c, "sole", _part(J, "sole"+k), w["sole"])
    J = J if skull == 1 else _freeze(j | {"s": j["s"]*skull})
    top = head(c, J, tone, hair, style or STYLE[who], hats, tail)
    if freckled:
        freckles(c, top, J)
    return j
