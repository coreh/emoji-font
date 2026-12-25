"""One rigged, skinned hand (models/hand.blend) and the poses that reuse it.

Rest pose: a left hand, fingers up +Y, palm towards the camera +Z, thumb on -X.
The .blend holds the rig and a skinned preview to pose interactively. For renders the skin is
sculpted afresh around the posed bones (`_skin`), which keeps creases clean at any bend.

`python -m emojikit.hand` regenerates the model; edit the .blend by hand and it is used as is.
"""
import json
import math
from functools import lru_cache
from pathlib import Path

import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector

from .shapes import spline
from .sculpt import add, capsule3, ellipsoid, mesh, roundbox, smax, smin

MODEL = Path(__file__).resolve().parent.parent/"models/hand.blend"
R = math.radians

# name: (root, direction angle from +Y, phalanx lengths, root radius, tip radius)
FINGERS = {
    "index":  ((-.335, .27, 0), 9, (.29, .24, .16), .132, .118),
    "middle": ((-.112, .31, 0), 3, (.31, .26, .17), .136, .122),
    "ring":   ((.112, .29, 0), -4, (.29, .25, .16), .132, .118),
    "pinky":  ((.325, .23, 0), -12, (.24, .20, .13), .118, .106),
}
ARM = ((0, -.45, 0), .23)           # wrist joint and how far the forearm shows below it
THUMB = ((-.24, -.22, .05), (-.76, .62, .2), (.30, .25, .20), .185, .145)


def joints():
    out = {}
    for n, (root, ang, lens, r0, r1) in FINGERS.items():
        d = Vector((-math.sin(R(ang)), math.cos(R(ang)), 0))
        out[n] = _chain(root, d, lens, r0, r1)
    out["thumb"] = _chain(THUMB[0], Vector(THUMB[1]).normalized(), *THUMB[2:])
    return out


def _chain(root, d, lens, r0, r1):
    p, pts = Vector(root), [Vector(root)]
    for l in lens:
        p = p + d*l
        pts.append(p)
    return pts, np.linspace(r0, r1, 4)


def _digit(P, pts, r):
    """A finger: three tapered bones with softened knuckles."""
    d = capsule3(P, pts[0], pts[1], r[0], r[1])
    for i in (1, 2):
        d = smin(d, capsule3(P, pts[i], pts[i+1], r[i], r[i+1]), .012)
    return d


def _forearm(P, palm, arm):
    """Blend the wrist into the palm and saw the forearm off square. arm: (joint, cut end, flat side's normal)."""
    joint, end, n = (np.array(q) for q in arm)
    d = end - joint
    length = np.linalg.norm(d)
    d = d/length
    if d[1] < -.999 and abs(length-ARM[1]) < 1e-3:
        return smin(palm, capsule3(P*(1, 1, 1.3), (0, -.2, 0), (0, -1, 0), .3, .27), .16)
    flat = np.eye(3) + .3*np.outer(n, n)
    wrist = capsule3(P*(1, 1, 1.3), (0, -.2, 0), joint, .3, .285)
    fore = capsule3((P - joint)@flat, (0, 0, 0), d*(length+.4), .285, .285 + .06*(length+.4))
    return smin(palm, smin(smax(wrist, (P-end)@d, .03), smax(fore, (P-end)@d, .03), .08), .16)


def _body(P, J, arm, fused, web=(), flow=None, flesh=None):
    """Palm, wrist and thumb, plus the straight fingers that flow into the palm.

    web: curled fingers whose knuckles flow into the hand too, on its back or (flow="all") all around."""
    thumb, tr = J["thumb"]
    palm = roundbox(P, (0, -.03, 0), (.455, .36, .165), .15)
    palm = _forearm(P, palm, arm)
    palm = smin(palm, capsule3(P, (.27, -.2, .05), (.3, .05, .05), .13, .12), .1)     # heel
    root = capsule3(P, thumb[0], thumb[1], tr[0], tr[1])
    d = np.minimum(smin(palm, root, .16), _digit(P, thumb, tr))
    for n in fused:
        pts, r = J[n]
        if (pts[1]-pts[0])@(pts[3]-pts[2]) > .85*np.linalg.norm(pts[1]-pts[0])*np.linalg.norm(pts[3]-pts[2]):
            d = np.minimum(d, smin(palm, _digit(P, pts, r), .07))
        else:                                 # only the first bone may melt into the palm
            d = np.minimum(d, np.minimum(smin(palm, capsule3(P, pts[0], pts[1], r[0], r[1]), .07), _digit(P, pts, r)))
    if web:
        k = .07 if flow == "all" else .012 + .1*np.clip(.5 - P[..., 2]/.2, 0, 1)
        for n in web:
            pts, r = J[n]
            d = np.minimum(d, np.minimum(smin(palm, capsule3(P, pts[0], pts[1], r[0], r[1]), k), _digit(P, pts, r)))
    if len(fused) == 4:                       # open palm: emboss shallow creases that follow the surface
        for pts in (((-.33, .1), (-.16, .08), (-.05, -.06), (-.03, -.3)), ((-.14, .2), (.02, .13), (.2, .12), (.36, .17))):
            q = spline(pts, n=30)
            t = np.linspace(-1, 1, len(q))
            r2 = np.min([((P[..., 0]-x)**2 + (P[..., 1]-y)**2)/(.034*(1.05-abs(u)**3))**2 for (x, y), u in zip(q, t)], 0)
            d = d + .02*np.exp(-r2)*(P[..., 2] > 0)
    if flesh:
        d = smin(d, FLESH[flesh][0](P), .1)
    return smax(d, -(P[..., 1] + .68), .03) if arm == REST_ARM and not flesh else d


def _flexed(P):
    """Forearm, elbow and biceps for a hand that shows its thumb side (palm towards the shoulder)."""
    Q = P*(.95, 1, 1)
    fore = smin(capsule3(Q, (0, -.35, 0), (0, -1.15, -.1), .27, .38), capsule3(Q, (0, -1.15, -.1), (0, -2.0, -.26), .38, .37), .25)
    upper = smin(capsule3(Q, (0, -2.0, -.22), (0, -1.72, 1.4), .36, .5), ellipsoid(Q, (0, -1.42, 1.1), (.54, .6, .8)), .3)
    return smin(fore, upper, .15)


FLESH = {"flex": (_flexed, (-.65, -2.45, -.7), (.65, .3, 2.05), .02)}      # more body to grow from the wrist: field, box, step
REST_ARM = ((0., -.45, 0.), (0., -.68, 0.), (0., 0., 1.))


def _skin(J, arm=REST_ARM, flow=None, flesh=None, step=.014):
    """Meshes for a posed skeleton: one body, and a separate solid for each curled finger."""
    def bent(n):
        p = [np.array(q) for q in J[n][0]]
        a, b = p[1]-p[0], p[3]-p[2]
        return n != "thumb" and (a@b < .5*np.linalg.norm(a)*np.linalg.norm(b) or abs(a[2]) > .7*np.linalg.norm(a))
    curled = [n for n in J if bent(n)]
    straight = [n for n in FINGERS if n not in curled]
    web, curled = (curled, []) if flow else ((), curled)
    reach = np.array([p for n in (*straight, *web, "thumb") for p in J[n][0]] + [(-.5, -.7, -.2), (.5, .3, .2)])
    if arm != REST_ARM:
        reach = np.r_[reach, np.array(arm[1])[None] + [[-.1]*3, [.1]*3]]
    if flesh:
        reach, step = np.r_[reach, FLESH[flesh][1:3]], FLESH[flesh][3]
    out = [mesh(lambda P: _body(P, J, arm, straight, web, flow, flesh), reach.min(0)-.24, reach.max(0)+.24, step)]
    for n in curled:
        q = np.array(J[n][0])
        out.append(mesh(lambda P: _digit(P, *J[n]), q.min(0)-.17, q.max(0)+.17, step))
    return out


@lru_cache(maxsize=16)
def _sculpted(key):
    """Skin tones share one sculpture. key: the posed skeleton as JSON."""
    J, arm, flow, flesh = json.loads(key)
    radii = joints()
    return _skin({n: ([np.array(q) for q in p], radii[n][1]) for n, p in J.items()}, tuple(map(tuple, arm)), flow, flesh)


def _weights(v, edges):
    """Analytic skinning: smooth blends across each joint, no bleeding between fingers."""
    J = joints()
    names, W = ["palm"], [np.zeros(len(v))]
    dist = np.stack([np.min([capsule3(v, p[i], p[i+1], r[i], r[i+1]) for i in range(3)], 0) for p, r in J.values()])
    owner = dist.argmin(0)
    for k, (n, (pts, r)) in enumerate(J.items()):
        a = np.array(pts[0])
        d = np.array(pts[3]) - a
        L = np.linalg.norm(d)
        t = (v-a)@(d/L)
        cuts = np.cumsum([0, *[(pts[i+1]-pts[i]).length for i in range(3)]])
        soft = .13 if n == "thumb" else .075
        def step(c, w):
            x = np.clip((t-c)/(2*w)+.5, 0, 1)
            return x*x*(3-2*x)
        near = np.clip(1 - (dist[k]-.015)/.09, 0, 1)*(owner == k)
        s = [step(cuts[0]+.04, soft)*near, step(cuts[1], .07), step(cuts[2], .06)]
        W += [s[0]*(1-s[1]), s[0]*s[1]*(1-s[2]), s[0]*s[1]*s[2]]
        names += [f"{n}.{i}" for i in range(3)]
    W = np.array(W)
    # Let weights diffuse over the surface so webbing and the thumb root bend instead of tearing.
    from scipy.sparse import coo_matrix
    i, j = np.r_[edges[:, 0], edges[:, 1]], np.r_[edges[:, 1], edges[:, 0]]
    A = coo_matrix((np.ones(len(i)), (i, j)), (len(v),)*2).tocsr()
    A = A.multiply(1/np.maximum(A.sum(1), 1)).tocsr()
    for _ in range(30):
        W[1:] = .5*W[1:] + .5*(A@W[1:].T).T
    x = np.clip((ARM[0][1]+.08 - v[:, 1])/.16, 0, 1)
    fore = x*x*(3-2*x)*np.clip(1 - W[1:].sum(0), 0, 1)
    W[0] = np.clip(1 - W[1:].sum(0) - fore, 0, 1)
    names, W = [*names, "arm"], np.r_[W, fore[None]]
    return names, W/W.sum(0)


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    (v, f, _), *_ = _skin(joints())
    me = bpy.data.meshes.new("hand")
    me.from_pydata(v.tolist(), [], f.tolist())
    me.shade_smooth()
    hand = bpy.data.objects.new("hand", me)
    bpy.context.scene.collection.objects.link(hand)
    names, W = _weights(np.array([x.co for x in me.vertices]), np.array([e.vertices[:] for e in me.edges]))
    for n, w in zip(names, W):
        g = hand.vertex_groups.new(name=n)
        for i in np.nonzero(w > .002)[0]:
            g.add([int(i)], float(w[i]), "REPLACE")

    arm = bpy.data.armatures.new("hand_rig")
    rig = bpy.data.objects.new("hand_rig", arm)
    bpy.context.scene.collection.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    palm = arm.edit_bones.new("palm")
    palm.head, palm.tail = (0, -.6, 0), (0, .2, 0)
    palm.align_roll((0, 0, 1))
    fore = arm.edit_bones.new("arm")
    fore.head, fore.tail, fore.parent = ARM[0], Vector(ARM[0]) - Vector((0, ARM[1], 0)), palm
    fore.align_roll((0, 0, 1))
    for n, (pts, _) in joints().items():
        parent = palm
        for i in range(3):
            b = arm.edit_bones.new(f"{n}.{i}")
            b.head, b.tail, b.parent = pts[i], pts[i+1], parent
            # Local +X rotation always curls towards the palm (for the thumb: across it).
            b.align_roll((.62, .28, .73) if n == "thumb" else (0, 0, 1))
            parent = b
    bpy.ops.object.mode_set(mode="OBJECT")
    hand.parent = rig
    m = hand.modifiers.new("rig", "ARMATURE")
    m.object, m.use_deform_preserve_volume = rig, True
    c = hand.modifiers.new("corrective", "CORRECTIVE_SMOOTH")
    c.factor, c.iterations, c.smooth_type = .5, 20, "LENGTH_WEIGHTED"
    MODEL.parent.mkdir(exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(MODEL), compress=True)
    backup = MODEL.with_suffix(".blend1")
    backup.unlink(missing_ok=True)


# Fingers: (knuckle, middle, tip curl, sideways) in degrees; sideways > 0 leans to the thumb side.
# Thumb: a direction for each of its three bones, in hand space (x right, y to the fingertips, z out of the palm).
# Fingers may also be given as three directions (and a factor to lengthen them); `to` finds them from where the fingertip should be.
# arm: optional vector from the wrist along the forearm; its length is how much of it shows.
# flesh: name of a FLESH entry, for hands that belong to a visible limb.
# near: strength of perspective, for hands that come at the viewer.
# flow="back": knuckles melt into the back of the hand, for closed hands seen from behind; "all": every finger root does.
def to(n, target, pole, long=1, tip=.7):
    """Directions of the bones of finger n that put its tip on target, knuckles bulging towards pole."""
    pts, _ = joints()[n]
    lens = [(b-a).length*long for a, b in zip(pts, pts[1:])]
    chord = Vector(target) - pts[0]
    x = chord.normalized()
    y = Vector(pole) - x*Vector(pole).dot(x)
    y.normalize()

    def tipped(a):
        angs = (0, -a, -a*(1+tip))
        return sum(l*math.cos(t) for l, t in zip(lens, angs)), sum(l*math.sin(t) for l, t in zip(lens, angs)), angs
    lo, hi = 0, 2.4
    for _ in range(40):
        a = (lo+hi)/2
        u, v, angs = tipped(a)
        lo, hi = (a, hi) if math.hypot(u, v) > chord.length else (lo, a)
    turn = -math.atan2(v, u)
    return tuple(tuple(x*math.cos(t+turn) + y*math.sin(t+turn)) for t in angs) + (long,)


def _curl(k=86, m=96, t=66):
    """Closed fingers, straightened from their natural fan so they lie side by side."""
    return {n: (k, m, t, -ang) for n, (_, ang, *_) in FINGERS.items()}


POSES = {
    "open":    dict(index=(4, 6, 4, 5), middle=(2, 5, 4, 1), ring=(3, 6, 4, -3), pinky=(5, 8, 5, -8),
                    thumb=((-.85, .5, .2), (-.8, .6, .1), (-.75, .66, .05))),
    "flat":    dict(index=(6, 8, 6, -9), middle=(5, 8, 6, -2), ring=(6, 8, 6, 2), pinky=(8, 10, 6, 10),
                    thumb=((-.7, .68, .2), (-.4, .9, .1), (-.2, .98, 0))),
    "fist":    dict(_curl(), thumb=((-.1, .16, .98), (.72, .12, .62), (1, .1, -.08))),
    "thumb":   dict(_curl(), thumb=((-.9, .32, .3), (-1, .06, .02), (-1, -.12, -.04))),
    "victory": dict(_curl(), index=(2, 3, 2, 4), middle=(2, 3, 2, -13),
                    thumb=((-.05, .02, 1), (.85, .1, .5), (1, .1, -.12))),
    "point":   dict(_curl(), index=(2, 4, 3, -13), thumb=((-.9, .35, .28), (-1, .1, .02), (-1, -.05, -.04))),
    "raised":  dict(index=(3, 5, 4, -3), middle=(2, 5, 4, -1), ring=(3, 6, 4, 1), pinky=(5, 8, 5, 3),
                    thumb=((-.85, .5, .2), (-.86, .5, .1), (-.8, .6, .05))),
    "splay":   dict(index=(2, 4, 3, 9), middle=(1, 4, 3, 2), ring=(2, 5, 4, -6), pinky=(3, 7, 5, -13),
                    thumb=((-.88, .46, .2), (-.9, .42, .1), (-.84, .54, .05))),
    "vulcan":  dict(index=(2, 4, 3, 7), middle=(2, 4, 3, 9), ring=(2, 4, 3, -9), pinky=(3, 5, 4, -4),
                    thumb=((-.88, .46, .2), (-.9, .42, .1), (-.84, .54, .05))),
    "up":      dict(_curl(), index=(2, 3, 2, -8), thumb=((-.05, .02, 1), (.85, .1, .5), (1, .1, -.12))),
    "horns":   dict(_curl(), index=(2, 3, 2, -4), pinky=(2, 4, 3, 1), thumb=((-.05, .02, 1), (.85, .1, .5), (1, .1, -.12))),
    "love":    dict(_curl(), index=(2, 3, 2, -4), pinky=(2, 4, 3, 1), thumb=((-.88, .44, .2), (-.9, .42, .1), (-.84, .54, .05))),
    "call":    dict(_curl(), pinky=(2, 4, 3, -8), thumb=((-.9, .32, .3), (-1, .06, .02), (-1, -.12, -.04))),
    "crossed": dict(_curl(), index=((.3, .93, .3), (.36, .93, .05), (.36, .93, -.05)),
                    middle=((-.16, .98, -.14), (-.3, .95, -.05), (-.3, .95, .02)), thumb=((-.05, .02, 1), (.85, .1, .5), (1, .1, -.12))),
    # Seen from behind
    "aim":     dict(_curl(), index=(2, 4, 3, -11), thumb=((-.85, .48, .28), (-.75, .66, 0), (-.7, .72, -.05)), flow="back"),
    "middle":  dict(_curl(), middle=(2, 4, 3, -3), thumb=((-.75, .3, .7), (-.3, .8, .5), (.3, .9, .3)), flow="back"),
    # Fingertips meeting the thumb
    "ok": dict(index=to("index", (-.36, .12, .62), (0, 1, .1)), middle=(-4, 12, 10, 2), ring=(10, 14, 12, 0), pinky=(24, 16, 12, -4),
                    thumb=to("thumb", (-.38, -.12, .62), (0, -1, -.1)), arm=(0, -.13, 0), flow="all"),
    "pinch": dict(_curl(75, 92, 60), index=(36, 6, 6, -9), thumb=to("thumb", (-.36, .32, .63), (-.1, -1, .5), 1.15)),
    "bunch": dict(index=to("index", (-.12, .8, .42), (-.4, .3, -1), 1.2), middle=to("middle", (-.03, .84, .41), (0, .3, -1), 1.15),
                    ring=to("ring", (.07, .8, .42), (.2, .3, -1), 1.15), pinky=to("pinky", (.13, .74, .42), (.6, .3, -1), 1.2),
                    thumb=to("thumb", (-.12, .74, .62), (-.1, -.2, 1), 1.5), arm=(0, 0, .75), flow="all"),
    # From the side
    "droop":   dict(index=(12, 12, 10, 4), middle=(20, 14, 12, 0), ring=(30, 16, 12, -2), pinky=(40, 18, 12, -4),
                    thumb=((-.3, .55, .8), (-.1, .7, .7), (0, .75, .66)), arm=(0, -.4, -.04)),
    "offer": dict(index=(4, 12, 12, 4), middle=(8, 14, 14, 0), ring=(13, 18, 18, -2), pinky=(19, 22, 20, -4),
                    thumb=((-.35, .55, .8), (-.05, .5, .9), (.05, .35, .95)), arm=(0, -.4, -.04)),
    "push":    dict(index=(-4, 5, 4, -6), middle=(-2, 5, 4, -2), ring=(3, 6, 4, 2), pinky=(8, 8, 5, 6),
                    thumb=((-.75, .5, .4), (-.35, .9, .25), (-.1, .98, .05)), arm=(0, -.1, -.62)),
    "punch":   dict(_curl(), thumb=((-.1, .16, .98), (.72, .12, .62), (1, .1, -.08)), near=.22),
    "you": dict(_curl(), index=(2, 3, 2, -17), thumb=((-.85, .25, .6), (-.1, .6, .8), (.8, .55, .2)), near=.36),
    "jab": dict(_curl(), thumb=((-.35, .3, .9), (.2, .7, .6), (.8, .55, .1)), arm=(0, -.42, 0)),
    "tend":    dict(index=(3, 5, 4, 2), middle=(2, 5, 4, 1), ring=(3, 6, 4, -1), pinky=(5, 8, 5, -3),
                    thumb=((-.75, .62, .2), (-.6, .8, .1), (-.4, .92, .05))),
    "flex":    dict(_curl(), thumb=((-.35, .3, .9), (.2, .7, .6), (.8, .55, .1)), arm=(0, -.5, 0), flesh="flex"),
    # Holding things
    "write": dict(_curl(50, 90, 60), index=to("index", (-.36, .87, .42), (0, .5, -1), 1.3), middle=to("middle", (-.12, .74, .62), (0, .5, -1), 1.25),
                    thumb=to("thumb", (-.62, .64, .55), (-.3, -.8, .4), 1.35), arm=(0, -.35, 0), flow="all"),
    "grip":    dict(index=to("index", (.36, .74, .42), (0, .7, -1), 1.25), middle=to("middle", (.38, .5, .42), (.3, .5, -1), 1.15),
                    ring=to("ring", (.4, .25, .42), (.7, .3, -1), 1.05), pinky=to("pinky", (.4, .02, .42), (1, .3, -.6), 1.1),
                    thumb=to("thumb", (-.34, .38, .46), (-1, 0, .2)), arm=(0, -.15, 0)),
    "press": dict(index=(3, 4, 3, -9), middle=(2, 4, 3, -3), ring=(3, 5, 3, 4), pinky=(4, 6, 4, 11),
                    thumb=((-.75, .6, .15), (-.35, .93, .05), (-.15, .98, 0))),
    "pray":    dict(index=(3, 4, 3, -9), middle=(2, 4, 3, -3), ring=(3, 5, 3, 4), pinky=(4, 6, 4, 11),
                    thumb=((-.75, .6, .15), (-.35, .93, .05), (-.15, .98, 0)), arm=(0, -.3, -.24)),
    "bowl":    dict(index=(10, 12, 10, -8), middle=(10, 12, 10, -2), ring=(12, 12, 10, 4), pinky=(14, 14, 10, 10),
                    thumb=((-.75, .5, .45), (-.45, .85, .25), (-.2, .97, .05)), arm=(0, -.12, 0)),
    "heart": dict(index=((0, .88, .47), (0, .22, .97), (0, -.68, .73), 1.25), middle=((0, .88, .47), (0, .26, .96), (0, -.64, .76), 1.2),
                    ring=((0, .87, .5), (0, .2, .98), (0, -.68, .73), 1.25), pinky=((0, .82, .57), (0, .18, .98), (0, -.68, .73), 1.4),
                    thumb=((-.1, -.05, 1), (.05, -.3, .95), (.1, -.5, .85)), arm=(0, -.32, -.12), flow="all"),
    "snap": dict(_curl(38, 100, 50), index=((.4, .9, 0), (.45, .88, .06), (.48, .87, .06)),
                    thumb=((.2, .85, .4), (-.35, .93, .02), (-.5, .87, -.04), 1.6), flow="back"),
}


def place(col, mat, pose, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0, mirror=False):
    """Append the rig, pose it and put it in the scene. pose: a POSES name or dict."""
    with bpy.data.libraries.load(str(MODEL)) as (_, dst):
        dst.objects = ["hand_rig"]
    rig, = dst.objects
    col.objects.link(rig)
    pose = POSES[pose] if isinstance(pose, str) else pose
    for n, a in pose.items():
        if n in ("flow", "near", "flesh"):
            continue
        if n == "arm":
            b = rig.pose.bones["arm"]
            d = Vector(a)
            turn = (b.bone.tail_local - b.bone.head_local).rotation_difference(d)
            size = Matrix.Diagonal((1, d.length/ARM[1], 1)).to_4x4()
            b.matrix = Matrix.Translation(b.bone.head_local) @ (turn.to_matrix() @ b.bone.matrix_local.to_3x3()).to_4x4() @ size
            continue
        bones = [rig.pose.bones[f"{n}.{i}"] for i in range(3)]
        if not np.isscalar(a[0]):
            head = bones[0].bone.head_local.copy()
            long = a[3] if len(a) > 3 else 1
            for b, d in zip(bones, a):
                rest = b.bone.matrix_local.to_3x3()
                turn = (b.bone.tail_local - b.bone.head_local).rotation_difference(Vector(d))
                b.matrix = Matrix.Translation(head) @ (turn.to_matrix() @ rest).to_4x4() @ Matrix.Diagonal((1, long, 1, 1))
                bpy.context.view_layer.update()
                head = head + Vector(d).normalized()*b.bone.length*long
        else:
            k, m, t, side = a
            for b, e in zip(bones, ((k, 0, side), (m, 0, 0), (t, 0, 0))):
                b.rotation_mode = "XYZ"
                b.rotation_euler = [R(x) for x in e]
    rig.rotation_euler = Euler([R(a) for a in rot])
    rig.location = loc
    rig.scale = (-s if mirror else s, s, s)
    rig["skin"], rig["flow"], rig["flesh"] = mat.name, pose.get("flow", ""), pose.get("flesh", "")
    rig["near"] = float(pose.get("near", 0))
    skin(rig, col)
    return rig


def aim(fingers, palm, right=False):
    """rot and mirror for c.hand so that the fingers and the palm face the given directions."""
    y = Vector(fingers).normalized()
    z = Vector(palm)
    z = (z - y*z.dot(y)).normalized()
    m = Matrix((y.cross(z), y, z)).transposed()
    return dict(rot=[math.degrees(a) for a in m.to_euler()], mirror=right)


def nails(c, rig, polish, long=1.0):
    """Painted fingernails on every finger of a placed hand."""
    from .canvas import material
    bpy.context.view_layer.update()
    for n, (_, r) in joints().items():
        b = rig.pose.bones[f"{n}.2"]
        x, y, z = (v.normalized() for v in (b.x_axis, b.y_axis, b.z_axis))
        M = rig.matrix_world @ Matrix.Translation(b.tail + y*.035*long - z*r[3]*.62) @ Matrix((x, y, z)).transposed().to_4x4()

        def field(P):
            d = ellipsoid(P, (0, 0, 0), (.098, .15*long, .085))
            return smax(d, P[..., 2] - .03, .02)
        add(c.col, "nail", mesh(field, (-.13, -.2*long, -.13), (.13, .2*long, .08), .01), material(polish), M)


def skin(rig, col):
    """Sculpt the surface around the rig's current pose."""
    bpy.context.view_layer.update()
    row = lambda v: [round(x, 4)+0. for x in v]
    J = {}
    for n in joints():
        b = [rig.pose.bones[f"{n}.{i}"] for i in range(3)]
        J[n] = [row(b[0].head), *(row(x.tail) for x in b)]
    b = rig.pose.bones["arm"]
    arm = [row(b.head), row(b.tail), row(b.z_axis.normalized())]
    near = rig.get("near", 0)
    for g in _sculpted(json.dumps([J, arm, rig.get("flow") or None, rig.get("flesh") or None])):
        ob = add(col, "skin", g, bpy.data.materials[rig["skin"]], rig.matrix_world)
        if near:                              # a little perspective for hands that come at the viewer
            for v in ob.data.vertices:
                k = 1/(1 - near*(v.co.z - rig.location.z))
                v.co.x, v.co.y = (rig.location[i] + (v.co[i]-rig.location[i])*k for i in (0, 1))
        ob["rig"] = rig.name


def reskin(scene):
    """After hand-editing a saved .blend: rebuild every hand from its rig."""
    for ob in [o for o in scene.objects if "rig" in o]:
        bpy.data.objects.remove(ob)
    for rig in [o for o in scene.objects if "skin" in o]:
        skin(rig, rig.users_collection[0])


if __name__ == "__main__":
    build()
    print("wrote", MODEL)
