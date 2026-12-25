"""One rigged, skinned hand (models/hand.blend) and the poses that reuse it.

Rest pose: a left hand, fingers up +Y, palm towards the camera +Z, thumb on -X.
`python -m emojikit.hand` regenerates the model; edit the .blend by hand and it is used as is.
"""
import math
from pathlib import Path

import bpy
import numpy as np
from mathutils import Euler, Vector

MODEL = Path(__file__).resolve().parent.parent/"models/hand.blend"
R = math.radians

# name: (root, direction angle from +Y, phalanx lengths, root radius, tip radius)
FINGERS = {
    "index":  ((-.39, .24, 0), 13, (.27, .20, .15), .162, .142),
    "middle": ((-.13, .31, 0), 4, (.30, .22, .16), .166, .145),
    "ring":   ((.135, .29, 0), -5, (.28, .20, .15), .162, .142),
    "pinky":  ((.385, .18, 0), -15, (.21, .16, .13), .146, .126),
}
THUMB = ((-.27, -.2, .06), (-.76, .62, .2), (.27, .22, .19), .205, .172)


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


def _capsule(P, a, b, ra, rb):
    a, b = np.array(a), np.array(b)
    ab = b-a
    t = np.clip(((P-a)@ab)/(ab@ab), 0, 1)
    return np.linalg.norm(P - a - t[..., None]*ab, axis=-1) - (ra + (rb-ra)*t)


def _smin(a, b, k):
    h = np.clip(.5 + .5*(b-a)/k, 0, 1)
    return b + (a-b)*h - k*h*(1-h)


def _surface(step=.0125):
    from skimage.measure import marching_cubes
    lo, hi = np.array([-1.05, -1.14, -.4]), np.array([.74, 1.3, .55])
    ax = [np.arange(a, b, step) for a, b in zip(lo, hi)]
    P = np.stack(np.meshgrid(*ax, indexing="ij"), -1)
    J = joints()
    palm = None
    flat = P*(1, 1, 1.18)                              # palm is a little flatter than round
    for n in FINGERS:
        k = np.array(J[n][0][0])
        d = _capsule(flat, (k[0]*.72, -.2, 0), k*(1, 1, 0), .24, .2)
        palm = d if palm is None else _smin(palm, d, .1)
    palm = _smin(palm, _capsule(flat, (0, -.26, 0), (0, -.8, 0), .38, .36), .14)
    palm = _smin(palm, _capsule(P, (-.22, -.22, .09), (-.34, -.04, .08), .2, .17), .12)   # thenar
    palm = _smin(palm, _capsule(P, (.26, -.24, .06), (.28, 0, .05), .14, .12), .12)      # heel
    digits = np.full(P.shape[:-1], 9.)
    for n, (pts, r) in J.items():
        d = np.full(P.shape[:-1], 9.)
        for i in range(3):
            d = np.minimum(d, _capsule(P, pts[i], pts[i+1], r[i], r[i+1]))
        digits = np.minimum(digits, _smin(palm, d, .13 if n == "thumb" else .055))
    field = np.minimum(palm, digits)
    field = -_smin(-field, P[..., 1] + .56, .1)        # cut the wrist off flat, with a soft edge
    v, f, *_ = marching_cubes(field, 0, spacing=(step,)*3)
    return v + lo, f


def _weights(v):
    """Analytic skinning: smooth blends across each joint, no bleeding between fingers."""
    J = joints()
    names, W = ["palm"], [np.zeros(len(v))]
    dist = np.stack([np.min([_capsule(v, p[i], p[i+1], r[i], r[i+1]) for i in range(3)], 0) for p, r in J.values()])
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
    W[0] = np.clip(1 - W[1:].sum(0), 0, 1)
    return names, W/W.sum(0)


def build():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    v, f = _surface()
    me = bpy.data.meshes.new("hand")
    me.from_pydata(v.tolist(), [], f[:, ::-1].tolist())
    me.shade_smooth()
    hand = bpy.data.objects.new("hand", me)
    bpy.context.scene.collection.objects.link(hand)
    sm = hand.modifiers.new("relax", "SMOOTH")
    sm.factor, sm.iterations = .5, 6
    bpy.context.view_layer.objects.active = hand
    bpy.ops.object.modifier_apply(modifier="relax")
    names, W = _weights(np.array([x.co for x in me.vertices]))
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


# Per finger: (knuckle, middle, tip curl, sideways spread) in degrees.
# Thumb: (across the palm, towards the index, twist, middle, tip).
CURL = (88, 100, 62, 0)
POSES = {
    "open":    dict(index=(4, 6, 4, 9), middle=(2, 5, 4, 2), ring=(3, 6, 4, -5), pinky=(5, 8, 5, -13), thumb=(0, 0, 0, 4, 4)),
    "flat":    dict(index=(8, 10, 8, 0), middle=(7, 10, 8, 0), ring=(8, 10, 8, 0), pinky=(10, 12, 8, 1), thumb=(8, -22, 0, 8, 6)),
    "fist":    dict(index=CURL, middle=CURL, ring=CURL, pinky=CURL, thumb=(50, -22, 0, 38, 42)),
    "thumb":   dict(index=CURL, middle=CURL, ring=CURL, pinky=CURL, thumb=(0, 40, 0, -4, -10)),
    "victory": dict(index=(2, 3, 2, 10), middle=(2, 3, 2, -9), ring=CURL, pinky=CURL, thumb=(52, -26, 0, 40, 34)),
    "point":   dict(index=(4, 4, 4, 0), middle=CURL, ring=CURL, pinky=CURL, thumb=(0, 36, 0, -4, -8)),
}


def place(col, mat, pose, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0, mirror=False):
    """Append the model, pose its armature and put it in the scene. pose: a POSES name or dict."""
    with bpy.data.libraries.load(str(MODEL)) as (_, dst):
        dst.objects = ["hand", "hand_rig"]
    hand, rig = dst.objects
    col.objects.link(hand)
    col.objects.link(rig)
    pose = POSES[pose] if isinstance(pose, str) else pose
    for n, a in pose.items():
        if n == "thumb":
            across, up, twist, mid, tip = a
            eulers = [(across, twist, up), (mid, 0, 0), (tip, 0, 0)]
        else:
            k, m, t, spread = a
            eulers = [(k, 0, spread), (m, 0, 0), (t, 0, 0)]
        for i, e in enumerate(eulers):
            b = rig.pose.bones[f"{n}.{i}"]
            b.rotation_mode = "ZXY"
            b.rotation_euler = [R(x) for x in e]
    rig.rotation_euler = Euler([R(a) for a in rot])
    rig.location = loc
    rig.scale = (-s if mirror else s, s, s)
    rig.hide_render = True
    hand.data.materials.clear()
    hand.data.materials.append(mat)
    return hand, rig


if __name__ == "__main__":
    build()
    print("wrote", MODEL)
