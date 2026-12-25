"""One rigged, skinned hand (models/hand.blend) and the poses that reuse it.

Rest pose: a left hand, fingers up +Y, palm towards the camera +Z, thumb on -X.
The .blend holds the rig and a skinned preview to pose interactively. For renders the skin is
sculpted afresh around the posed bones (`_skin`), which keeps creases clean at any bend.

`python -m emojikit.hand` regenerates the model; edit the .blend by hand and it is used as is.
"""
import math
from pathlib import Path

import bpy
import numpy as np
from mathutils import Euler, Matrix, Vector

from .shapes import spline
from .sculpt import add, capsule3, mesh, roundbox, smax, smin

MODEL = Path(__file__).resolve().parent.parent/"models/hand.blend"
R = math.radians

# name: (root, direction angle from +Y, phalanx lengths, root radius, tip radius)
FINGERS = {
    "index":  ((-.335, .27, 0), 9, (.29, .24, .16), .132, .118),
    "middle": ((-.112, .31, 0), 3, (.31, .26, .17), .136, .122),
    "ring":   ((.112, .29, 0), -4, (.29, .25, .16), .132, .118),
    "pinky":  ((.325, .23, 0), -12, (.24, .20, .13), .118, .106),
}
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


def _body(P, J, fused):
    """Palm, wrist and thumb, plus the straight fingers that flow into the palm."""
    thumb, tr = J["thumb"]
    palm = roundbox(P, (0, -.03, 0), (.455, .36, .165), .15)
    palm = smin(palm, capsule3(P*(1, 1, 1.3), (0, -.2, 0), (0, -1, 0), .3, .27), .16)
    palm = smin(palm, capsule3(P, (.27, -.2, .05), (.3, .05, .05), .13, .12), .1)     # heel
    root = capsule3(P, thumb[0], thumb[1], tr[0], tr[1])
    d = np.minimum(smin(palm, root, .16), _digit(P, thumb, tr))
    for n in fused:
        pts, r = J[n]
        d = np.minimum(d, smin(palm, _digit(P, pts, r), .07)) if n != "thumb" else d
    if len(fused) == 4:                       # open palm: emboss shallow creases that follow the surface
        for pts in (((-.33, .1), (-.16, .08), (-.05, -.06), (-.03, -.3)), ((-.14, .2), (.02, .13), (.2, .12), (.36, .17))):
            q = spline(pts, n=30)
            t = np.linspace(-1, 1, len(q))
            r2 = np.min([((P[..., 0]-x)**2 + (P[..., 1]-y)**2)/(.034*(1.05-abs(u)**3))**2 for (x, y), u in zip(q, t)], 0)
            d = d + .02*np.exp(-r2)*(P[..., 2] > 0)
    return smax(d, -(P[..., 1] + .68), .03)


def _skin(J, step=.014):
    """Meshes for a posed skeleton: one body, and a separate solid for each curled finger."""
    def bent(n):
        p = [np.array(q) for q in J[n][0]]
        a, b = p[1]-p[0], p[3]-p[2]
        return n != "thumb" and (a@b < .5*np.linalg.norm(a)*np.linalg.norm(b) or abs(a[2]) > .7*np.linalg.norm(a))
    curled = [n for n in J if bent(n)]
    straight = [n for n in FINGERS if n not in curled]
    reach = np.array([p for n in (*straight, "thumb") for p in J[n][0]] + [(-.5, -.7, -.2), (.5, .3, .2)])
    out = [mesh(lambda P: _body(P, J, straight), reach.min(0)-.24, reach.max(0)+.24, step)]
    for n in curled:
        q = np.array(J[n][0])
        out.append(mesh(lambda P: _digit(P, *J[n]), q.min(0)-.17, q.max(0)+.17, step))
    return out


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
    W[0] = np.clip(1 - W[1:].sum(0), 0, 1)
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
}


def place(col, mat, pose, loc=(0, 0, 0), rot=(0, 0, 0), s=1.0, mirror=False):
    """Append the rig, pose it and put it in the scene. pose: a POSES name or dict."""
    with bpy.data.libraries.load(str(MODEL)) as (_, dst):
        dst.objects = ["hand_rig"]
    rig, = dst.objects
    col.objects.link(rig)
    pose = POSES[pose] if isinstance(pose, str) else pose
    for n, a in pose.items():
        bones = [rig.pose.bones[f"{n}.{i}"] for i in range(3)]
        if n == "thumb":
            head = bones[0].bone.head_local.copy()
            for b, d in zip(bones, a):
                rest = b.bone.matrix_local.to_3x3()
                turn = (b.bone.tail_local - b.bone.head_local).rotation_difference(Vector(d))
                b.matrix = Matrix.Translation(head) @ (turn.to_matrix() @ rest).to_4x4()
                bpy.context.view_layer.update()
                head = head + Vector(d).normalized()*b.bone.length
        else:
            k, m, t, side = a
            for b, e in zip(bones, ((k, 0, side), (m, 0, 0), (t, 0, 0))):
                b.rotation_mode = "XYZ"
                b.rotation_euler = [R(x) for x in e]
    rig.rotation_euler = Euler([R(a) for a in rot])
    rig.location = loc
    rig.scale = (-s if mirror else s, s, s)
    rig["skin"] = mat.name
    skin(rig, col)
    return rig


def skin(rig, col):
    """Sculpt the surface around the rig's current pose."""
    bpy.context.view_layer.update()
    J = {}
    for n, (_, r) in joints().items():
        b = [rig.pose.bones[f"{n}.{i}"] for i in range(3)]
        J[n] = [np.array(b[0].head), *(np.array(x.tail) for x in b)], r
    for g in _skin(J):
        ob = add(col, "skin", g, bpy.data.materials[rig["skin"]], rig.matrix_world)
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
