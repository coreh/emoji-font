"""Shared pieces for food and plants: thick sheets (leaves, petals, wrappers), swept bodies, turned fruit,
grains, crockery, glassware with contents, and ready-made ingredients.

Everything lives in the coordinates of a props.Model `m`. Points are 3D (x right, y up, z to the camera).
"""
import math

import bpy
import numpy as np
from mathutils import Matrix, Vector

from . import sculpt
from .palette import glass, shiny, tint
from .shapes import *

LEAF, DEEP, STEM = "#5DB53A", "#2F8F45", "#6FA83A"         # leaf greens
WOOD, BARK, SOIL = "#D9A566", "#8E5A34", "#5A3826"
CHINA, CLEAR = "#DDE4F3", "#DCE8F6"


def rich(body, light=.22):
    """Like tint, but the lit side stays saturated instead of going pastel: for ripe fruit and glazes."""
    import colorsys
    h, l, s = colorsys.rgb_to_hls(*(int(body[i:i+2], 16)/255 for i in (1, 3, 5)))
    c = colorsys.hls_to_rgb(h, l+(1-l)*light, s)
    return tint(body, light="#" + "".join(f"{round(v*255):02X}" for v in c))


SILVER = tint("#B4C2DE", light="#F2F6FF")


def placed(x=0.0, y=0.0, s=1.0):
    """Decorator: draw everything shifted and scaled, to seat a finished composition in the frame."""
    def deco(fn):
        def draw(c):
            with c.at(x, y, s):
                fn(c)
        draw.__module__, draw.__name__ = fn.__module__, fn.__name__
        return draw
    return deco


def rng(seed=1):
    return np.random.default_rng(seed)


# ---------------------------------------------------------------- mesh builders

def _object(m, v, f, mat, smooth=50, pick=None, **kw):
    me = bpy.data.meshes.new("part")
    me.from_pydata(np.asarray(v, float).tolist(), [], f)
    me.shade_smooth()
    if smooth < 180:
        me.set_sharp_from_angle(angle=math.radians(smooth))
    ob = m._link(me, mat, **kw)
    if pick is not None:
        me.polygons.foreach_set("material_index", np.asarray(pick, np.int32))
    return ob


def clay(m, field, lo, hi, mat, step=.02, **kw):
    """Sculpted distance field as part of a model."""
    v, f, n = sculpt.mesh(field, lo, hi, step)
    me = bpy.data.meshes.new("clay")
    me.from_pydata(v.tolist(), [], f.tolist())
    me.shade_smooth()
    me.normals_split_custom_set_from_vertices(n)
    return m._link(me, mat, **kw)


def warp(ob, fn):
    """Move the vertices of an unprinted part: fn(array n x 3) returns the new positions."""
    me = ob.data
    v = np.empty(len(me.vertices)*3)
    me.vertices.foreach_get("co", v)
    me.vertices.foreach_set("co", np.asarray(fn(v.reshape(-1, 3)), float).ravel())
    me.update()
    return ob


def curve(p, q, bulge=(0, 0, 0), n=24):
    """Arc from p to q whose middle is pushed out by `bulge`."""
    p, q, b = (np.array(v, float) for v in (p, q, bulge))
    t = np.linspace(0, 1, n)[:, None]
    return p*(1-t) + q*t + b*4*t*(1-t)


def _unit(v):
    return v/np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)


def frame(normal, twist=0.0):
    """3x3 matrix whose z column is the normal; twist (degrees) turns x and y about it."""
    n = _unit(np.array(normal, float))
    x = _unit(np.cross((0, 1, 0) if abs(n[1]) < .95 else (0, 0, -1), n))
    y = np.cross(n, x)
    a = math.radians(twist)
    return np.c_[x*math.cos(a)+y*math.sin(a), y*math.cos(a)-x*math.sin(a), n]


def sheet(m, P, thick, mat, back=None, pillow=0.0, smooth=50, v=None):
    """Closed thick surface through a grid of points (nu, nv, 3); thick may be an (nu, nv) array. `back`: other colour behind.

    pillow > 0 thins the sheet towards its long edges, which makes it look puffed."""
    P = np.asarray(P, float)
    nu, nv = P.shape[:2]
    N = _unit(np.cross(np.gradient(P, axis=0), np.gradient(P, axis=1)))
    v = np.linspace(-1, 1, nv) if v is None else v
    t = thick/2*(1 - pillow + pillow*np.sqrt(np.maximum(1-v**2, 0)))[None, :]
    t = np.broadcast_to(t, (nu, nv))[..., None]
    V = np.r_[(P + N*t).reshape(-1, 3), (P - N*t).reshape(-1, 3)]
    n = nu*nv
    q = [(i*nv+j, (i+1)*nv+j, (i+1)*nv+j+1, i*nv+j+1) for i in range(nu-1) for j in range(nv-1)]
    b = [tuple(k+n for k in f[::-1]) for f in q]
    e = [i*nv for i in range(nu)] + [(nu-1)*nv+j for j in range(1, nv)] + [i*nv+nv-1 for i in range(nu-2, -1, -1)] \
        + [j for j in range(nv-2, 0, -1)]
    side = [(e[k], e[k]+n, e[(k+1) % len(e)]+n, e[(k+1) % len(e)]) for k in range(len(e))]
    pick = [0]*len(q) + [1]*len(b) + [0]*len(side) if back else None
    return _object(m, V, q + b + side, [mat, back] if back else mat, smooth, pick)


SHAPES = {          # half width along a leaf or petal, 0..1 from base to tip
    "leaf": lambda u: np.sin(np.pi*u**.8)**.9,
    "blade": lambda u: np.sin(np.pi*np.minimum(u**.6, 1))**.7,
    "petal": lambda u: np.sqrt(np.maximum(1-np.maximum((u-.6)/.4, 0)**2, 0))*(.3+.7*np.sin(np.pi/2*np.minimum(u/.6, 1))),
    "round": lambda u: np.sqrt(np.maximum(1-(2*u-1)**2, 0)),
    "drop": lambda u: np.sqrt(np.maximum(1-np.maximum((u-.72)/.28, 0)**2, 0))*np.minimum(u/.72, 1)**.8,
    "strap": lambda u: np.sqrt(np.maximum(1-np.maximum((u-.8)/.2, 0)**2, 0)),
}


def leaf(m, path, width, mat=LEAF, shape="leaf", fold=.35, cup=0.0, up=(0, 0, 1), thick=.05, back=None,
         vein=None, sides=0, teeth=0, tooth=.12, ruffle=0.0, waves=5, notch=0.0, nu=44, nv=19):
    """Leaf or petal along a 3D path. fold: V along the midrib; cup: rounded trough; ruffle: wavy edge;
    teeth: saw edge; notch: heart-shaped tip; vein: "#hex" of a printed midrib with `sides` side veins."""
    mat = tint(mat) if mat.startswith("#") else mat
    path = np.asarray(path, float)
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    u = (1-np.cos(np.linspace(0, np.pi, nu)))/2
    c = np.c_[[np.interp(u*d[-1], d, path[:, i]) for i in range(3)]].T
    T = _unit(np.gradient(c, axis=0))
    S = _unit(np.cross(np.array(up, float), T))
    N = np.cross(T, S)
    w = np.maximum((SHAPES[shape] if isinstance(shape, str) else shape)(u), .02)*width
    if teeth:
        w = w*(1 + tooth*(1 - 2*((u*teeth) % 1)))
    v = np.sin(np.linspace(-np.pi/2, np.pi/2, nv))           # fine towards the edges, which round off there
    V, W = v[None, :, None], w[:, None, None]
    lift = fold*(np.sqrt(v*v+.01)-.1) + cup*v*v
    P = c[:, None] - S[:, None]*V*W + N[:, None]*W*lift[None, :, None]
    if ruffle:
        P = P + N[:, None]*(ruffle*np.sin(2*np.pi*waves*u)[:, None]*np.abs(v)[None]**2*np.sign(v)[None]**2)[..., None]
    if notch:
        P = P - T[:, None]*(notch*np.maximum(0, 1-np.abs(v)/.55)[None]**1.3*np.clip((u-.55)/.45, 0, 1)[:, None]**2)[..., None]
    P = P[:, ::-1]
    ob = sheet(m, P, thick, mat, tint(back) if back and back.startswith("#") else back, pillow=.6, v=v)
    if vein:
        mid = nv//2
        k = slice(1, int(nu*.93))
        marks = [(stroke(P[k, mid, :2], .1*width + .008, .8), vein)]
        for i in range(sides):
            a = int(nu*(.2 + .6*i/max(sides, 1)))
            b = min(nu-2, a+max(3, nu//9))
            for s in (-1, 1):
                j = mid + int(s*mid*.6)
                marks.append((stroke([P[a, mid, :2], (P[a, mid, :2]+P[b, j, :2])/2 + (P[b, mid, :2]-P[a, mid, :2])*.12, P[b, j, :2]],
                                     .055*width + .006, .8), vein))
        m.print(ob, marks)
    return ob


def sweep(m, path, r, mat, n=36, flat=1.0, section=None, up=(0, 0, 1), ends=(1, 1), k=70, smooth=50):
    """Solid body along a 3D path. r: number, list or function of 0..1. ends: 1 round, 0 flat.
    flat: thickness towards `up` relative to width. section(u, angle) scales the radius."""
    path = np.asarray(path, float)
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]
    L = d[-1]
    f = r if callable(r) else (lambda u: np.interp(u, np.linspace(0, 1, np.size(r)), np.atleast_1d(r)))
    r0, r1 = float(f(np.array(0.))), float(f(np.array(1.)))
    turn = np.linspace(0, np.pi/2, 9)[:-1]
    head = r0*min(1, L/2/r0)*(1-np.cos(turn)) if ends[0] else np.zeros(0)
    tail = L - r1*min(1, L/2/r1)*(1-np.cos(turn))[::-1] if ends[1] else np.zeros(0)
    a, b = (r0*min(1, L/2/r0) if ends[0] else 0), (L - r1*min(1, L/2/r1) if ends[1] else L)
    s = np.r_[head, np.linspace(a, max(b, a+1e-4), k), tail]
    cap = np.ones(len(s))
    if ends[0]:
        cap[:len(head)] = np.maximum(np.sin(turn), .02)
    if ends[1]:
        cap[len(s)-len(tail):] = np.maximum(np.sin(turn), .02)[::-1]
    u = s/L
    if len(path) > 2:
        from scipy.interpolate import CubicSpline, PchipInterpolator       # a coarse polyline gets its corners rounded
        keep = np.r_[True, np.diff(d) > 1e-6]
        c = (CubicSpline if len(path) > 12 else PchipInterpolator)(d[keep], path[keep])(s)
    else:
        c = np.stack([np.interp(s, d, path[:, i]) for i in range(3)], -1)
    T = _unit(np.gradient(c, axis=0))
    X = np.empty_like(T)
    x = np.cross(np.array(up, float), T[0])
    if np.linalg.norm(x) < .05:
        x = np.cross((1, 0, 0), T[0])
    for i, t in enumerate(T):                                # carry the frame along without twisting
        x = _unit(x - t*(x@t))
        X[i] = x
    Y = np.cross(T, X)
    ang = np.linspace(0, 2*np.pi, n, endpoint=False)
    R_ = (f(u)*cap)[:, None]*np.ones(n)[None]
    if section:
        R_ = R_*section(u[:, None], ang[None])
    V = c[:, None] + X[:, None]*(R_*np.cos(ang))[..., None] + Y[:, None]*(R_*np.sin(ang)*flat)[..., None]
    kk = len(s)
    F = [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(kk-1) for j in range(n)]
    F += [tuple(range(n))[::-1], tuple(range((kk-1)*n, kk*n))]
    return _object(m, V.reshape(-1, 3), F, mat, smooth)


def many(m, items, mat, n=12):
    """One object made of many small ellipsoids: items are (position, (rx, ry, rz), 3x3 matrix or None)."""
    if not items:
        return None
    t, a = np.linspace(-np.pi/2, np.pi/2, max(6, n*2//3)), np.linspace(0, 2*np.pi, n, endpoint=False)
    q = np.array([(math.cos(p)*math.cos(b), math.cos(p)*math.sin(b), math.sin(p)) for p in np.r_[-1.45, t[1:-1], 1.45] for b in a])
    kk = len(t)
    F0 = [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(kk-1) for j in range(n)]
    F0 += [tuple(range(n))[::-1], tuple(range((kk-1)*n, kk*n))]
    V, F = [], []
    for i, (p, r, R_) in enumerate(items):
        r = (r,)*3 if np.isscalar(r) else r
        w = q*np.array(r)
        V.append((w if R_ is None else w@np.asarray(R_).T) + np.array(p))
        F += [tuple(k+i*len(q) for k in f) for f in F0]
    return _object(m, np.concatenate(V), F, mat, 180)


def rods(m, items, mat):
    """Many little round-ended sticks as one object: items are (centre, direction, length, radius)."""
    out = []
    for p, d, l, r in items:
        z = _unit(np.array(d, float))
        out.append((p, (r, r, l/2), frame(z)))
    return many(m, out, mat, 10)


def turned(m, pts, mat, lobes=0, depth=.1, sharp=.6, n=144, phase=0.0, where=None, raw=False, **kw):
    """Smooth lathe through a few (radius, y) points. lobes pinches it into segments (pepper, pumpkin, garlic)."""
    p = np.maximum(np.array(pts, float) if raw else spline(pts, n=12), (.003, -9))
    ob = m.lathe(p, mat, bevel=0, smooth=kw.pop("smooth", 180), n=n, **kw)
    if lobes:
        def fn(v):
            a = np.arctan2(v[:, 0], v[:, 2]) + math.radians(phase)
            k = 1 - depth*(1-np.abs(np.sin(a*lobes/2))**sharp)*(1 if where is None else where(v[:, 1]))
            return v*np.c_[k, np.ones(len(v)), k]
        warp(ob, fn)
    return ob


def on(pts, a, y, raw=False):
    """Point and normal on a turned profile at angle a (degrees, 0 = towards the camera) and height y."""
    p = np.array(pts, float) if raw else spline(pts, n=12)
    if p[0, 1] > p[-1, 1]:
        p = p[::-1]
    k = int(np.clip(np.searchsorted(p[:, 1], y), 1, len(p)-1))
    r = np.interp(y, p[:, 1], p[:, 0])
    dr, dy = p[k] - p[k-1]
    a = math.radians(a)
    return np.array([r*math.sin(a), y, r*math.cos(a)]), _unit(np.array([math.sin(a)*dy, -dr, math.cos(a)*dy]))


def wash(m, ob, color, x, y, rx, ry, alpha=.8, core=.0):
    """Soft patch of another colour over a part's own shading (ripe side of a fruit, browned crust)."""
    n = 96
    Y, X = np.mgrid[1:-1:n*1j, -1:1:n*1j]
    d = np.clip((np.hypot(X, Y)-core)/(1-core), 0, 1)
    a = alpha*(1-d*d*(3-2*d))
    rgb = [int(color[i:i+2], 16) for i in (1, 3, 5)]
    im = np.dstack([np.full((n, n), v) for v in rgb] + [a*255]).astype(np.uint8)
    return m.print(ob, [(im, (x-rx, y-ry, x+rx, y+ry))])


def picture(fn, x0, y0, x1, y1, n=256):
    """RGBA picture from fn(X, Y) -> (r, g, b, a) arrays in 0..1, ready for m.print."""
    h = max(8, int(n*(y1-y0)/(x1-x0)))
    Y, X = np.mgrid[y1:y0:h*1j, x0:x1:n*1j]
    ch = [np.broadcast_to(np.asarray(v, float), X.shape) for v in fn(X, Y)]
    return (np.clip(np.dstack(ch), 0, 1)*255).astype(np.uint8), (x0, y0, x1, y1)


# ---------------------------------------------------------------- plant parts

def stem(m, pts, r=.045, mat=STEM, flare=0.0):
    p = spline(pts, n=10) if len(pts) > 2 else np.array(pts, float)
    rr = lambda u: r*(1 + flare*np.maximum(0, np.abs(2*u-1)**6))
    return sweep(m, p, rr, tint(mat) if mat.startswith("#") else mat, n=20, k=40)


def calyx(m, p, normal=(0, 1, 0), k=5, l=.4, w=.1, mat=LEAF, droop=.3, rise=.08, turn=0.0, shape="leaf", thick=.05, fold=.2):
    """Little star of leaves on top of a fruit."""
    R_, p = frame(normal), np.array(p, float)
    for i in range(k):
        a = 2*math.pi*i/k + math.radians(turn)
        out = R_@np.array([math.cos(a), math.sin(a), 0])
        n = R_[:, 2]
        ll = l*(1 if np.isscalar(l) and i % 2 == 0 else .88)
        leaf(m, curve(p, p + out*ll - n*droop*ll, n*rise), w, mat, shape, fold=fold, up=n, thick=thick, nu=26, nv=9)


def lobed(m, p, q, width, mat=LEAF, notch=.2, bulge=(0, 0, .06), fold=.25, cup=0.0, up=(0, 0, 1), thick=.09, vein=None, ruffle=0.0, waves=3, grow=.6):
    """Petal or leaflet with a heart-shaped notch in its tip, from p to q (cherry blossom, clover)."""
    mat = tint(mat) if mat.startswith("#") else mat
    u, v = np.meshgrid(np.linspace(0, 1, 34), np.linspace(-1, 1, 41), indexing="ij")
    a = np.abs(v)
    arch = np.sqrt(np.maximum(1-((a-.5)/.5)**2, 0))
    E = np.where(a < .5, 1-notch+notch*arch, .62+.38*arch)
    k = u*E
    p, q, b = (np.array(t, float) for t in (p, q, bulge))
    T = _unit(q-p)
    S = _unit(np.cross(np.array(up, float), T))
    N = np.cross(T, S)
    w = width*(.06+.94*np.sin(np.pi/2*u**grow))
    c = p + (q-p)*k[..., None] + b*4*(k*(1-k))[..., None]
    lift = w*(fold*(np.sqrt(v*v+.01)-.1) + cup*v*v) + ruffle*np.sin(2*np.pi*waves*v)*u**3
    P = c - S*(v*w)[..., None] + N*lift[..., None]
    t = np.sqrt(np.maximum(1-u**6, 0))*np.sqrt(np.maximum(1-v**4, 0))*.8+.2
    ob = sheet(m, P[:, ::-1], thick*t[:, ::-1], mat)
    if vein:
        Q = lambda uu, vv: P[int(uu*33), int((vv+1)*20), :2]
        m.print(ob, [(stroke([Q(.08, 0), Q(.9, 0)], .042, .8), vein)] + [(stroke([Q(t, 0), Q(t+.14, s*.35), Q(t+.22, s*.7)], .026, .8), vein) for t in (.3, .52) for s in (-1, 1)])
    return ob


def flower(m, petals, l, w, mat, p=(0, 0, 0), shape="petal", tilt=.15, lift=.0, turn=90.0, start=.05, stagger=.02, **kw):
    """Ring of petals facing the camera."""
    x, y, z = p
    for i in range(petals):
        a = math.radians(turn + 360*i/petals)
        d = np.array([math.cos(a), math.sin(a), 0])
        q = np.array([x, y, z])
        leaf(m, curve(q + d*start, q + d*l + (0, 0, tilt*l), (0, 0, lift)), w, mat, shape, **kw)
        z += stagger*(1 if i % 2 == 0 else -1)


# ---------------------------------------------------------------- crockery and glass

def vessel(m, outer, wall=.05, mat="white", raw=False, shape=None, **kw):
    """Hollow turned vessel from its outer profile, bottom to rim; shape(vertices) may deform it. Returns the inner profile."""
    p = np.maximum(np.array(outer, float) if raw else spline(outer, n=8), (.003, -9))
    t = _unit(np.gradient(p, axis=0))
    q = p + np.c_[-t[:, 1], t[:, 0]]*wall
    q = q[(q[:, 0] > .02) & (q[:, 1] > p[0, 1]+wall*.9)]
    q[:, 1] = np.minimum(q[:, 1], p[-1, 1])
    lip = [((p[-1, 0]+q[-1, 0])/2, p[-1, 1]+wall*.35)]
    ob = m.lathe(np.r_[p, lip, q[::-1], [(.003, q[0, 1])]], mat, bevel=0, smooth=60, **kw)
    if shape:
        warp(ob, shape)
    return np.r_[[(.003, q[0, 1])], q]


def liquid(m, inner, y0, y1, mat, gap=.012, dome=0.0, **kw):
    """Contents of a vessel between two heights, just short of touching its wall."""
    q = np.array(inner)
    ys = np.linspace(max(y0, q[:, 1].min()+gap), y1, 40)
    r = np.maximum(np.interp(ys, q[:, 1], q[:, 0])-gap, .004)
    top = [(r[-1]*k, y1+dome*(1-k*k)) for k in ((.98, .7, .35, .004) if dome else (.004,))]
    return m.lathe(np.r_[np.c_[r, ys], top], tint(mat) if mat.startswith("#") else mat, bevel=0, smooth=40, **kw)


def bowl(m, r=.86, h=.75, mat=CHINA, y=-.4, wall=.05, foot=.36, belly=.72, **kw):
    """Round bowl with a foot; its rim sits at y+h. Returns the inner profile for `liquid`."""
    mat = shiny(mat) if mat.startswith("#") else mat
    m.lathe([(foot*r, y-.07), (foot*r*1.06, y+.12)], mat, bevel=.015)
    return vessel(m, [(.02, y), (foot*r*1.1, y+.02), (belly*r, y+h*.3), (r*.94, y+h*.68), (r, y+h)], wall, mat, **kw)


def dish(m, r=.9, mat=CHINA, y=-.3, lip=.12, well=.62, loc=(0, 0, 0), rot=(0, 0, 0)):
    """Dinner plate."""
    mat = shiny(mat) if mat.startswith("#") else mat
    m.lathe([(well*r*.9, y-.05), (well*r, y-.04), (r*.99, y+lip-.03), (r, y+lip), (r*.98, y+lip+.012),
             (well*r*1.04, y+.02), (well*r*.94, y), (.004, y)], mat, loc, rot, bevel=.008, smooth=40)


def steam(m, xs=(-.2, .2), y=.4, h=.5, r=.05, z=0):
    for i, x in enumerate(xs):
        k = .85 + .15*(i % 2)
        p = spline([(x, y), (x-.1, y+.33*h*k), (x+.09, y+.62*h*k), (x-.03, y+h*k)])
        m.tube([(a, b, z) for a, b in p], list(r*np.sin(np.linspace(.15, math.pi-.12, len(p)))+.004), "white")


def straw(m, a, knee, b, mat="red", r=.05):
    """Bendy straw: from a up to the knee, then off to b."""
    a, knee, b = (np.array(v, float) for v in (a, knee, b))
    p = np.r_[[a], curve(knee + _unit(a-knee)*.08, knee + _unit(b-knee)*.08, (knee - (2*knee + _unit(a-knee)*.08 + _unit(b-knee)*.08)/2)*.5, 8), [b]]
    return sweep(m, p, r, mat, n=24, ends=(0, 0), k=60)


def ice(m, x, y, z, s=.26, rot=(20, 30, 10), mat=None):
    return m.box(x, y, z, s, s, s, mat or glass("#CDE8FA", .35), s*.16, rot)


# ---------------------------------------------------------------- ingredients

def grains(m, field, count, mat, l=.13, r=.035, seed=2):
    """Rice-like grains lying on a surface; field(rng) returns a (point, normal)."""
    g, out = rng(seed), []
    for _ in range(count):
        p, n = field(g)
        F = frame(n, g.uniform(0, 180))
        out.append((np.array(p) - np.array(n)*r*.15, (l/2, r, r*.8), F@_tip(g.uniform(-8, 8))))
    return many(m, out, mat, 10)


def _tip(deg):
    a = math.radians(deg)
    return np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])


def mound(c, r, low=.0):
    """Point sampler over the upper part of an ellipsoid, for `grains`."""
    c, r = np.array(c, float), np.array(r, float)

    def pick(g):
        while True:
            d = _unit(g.normal(size=3))
            if d[1] > low and d[2] > -.35:
                return c + d*r, _unit(d/r)
    return pick


def ruffle(m, r, y, mat=LEAF, amp=.06, k=11, inner=.6, droop=.05, thick=.05, seed=0, wob=.05, squash=1.0):
    """Lettuce edge peeping out all around: a wavy ring in the xz plane."""
    a = np.linspace(0, 2*np.pi, 181)
    t = np.linspace(0, 1, 9)
    A, Q = np.meshgrid(a, t, indexing="ij")
    w = np.sin(k*A + seed)
    rr = r*(inner + (1-inner)*Q)*(1 + wob*Q*np.sin((k-3)*A + 1 + seed))
    P = np.dstack([rr*np.sin(A), y + Q**2*(amp*w - droop), rr*np.cos(A)*squash])
    return sheet(m, P[:, ::-1], thick, tint(mat) if mat.startswith("#") else mat)


def bun_top(m, y, r=.86, h=.5, mat="#E59A45", seeds=0, squash=1.0):
    p = [(.004, y+.01), (r*.8, y), (r*.97, y+.05), (r, y+.14), (r*.93, y+h*.55), (r*.62, y+h*.9), (.004, y+h)]
    turned(m, p, tint(mat), scale=(1, 1, squash))
    if seeds:
        g, out = rng(5), []
        for i in range(seeds):
            a, q = -78 + 156*((i*.618) % 1), y+h*(.45 + .5*((i*.37+.1) % 1))
            pt, n = on(p, a, q)
            out.append((pt*(1, 1, squash), (.032, .052, .02), frame(n, g.uniform(-40, 40))))
        many(m, out, tint("#FFF0C8"))


def cut_disc(m, x, y, z, r, skin, flesh, thick=.08, rot=(0, 0, 0), marks=()):
    """Round slice (cucumber, tomato, lemon): skin-coloured edge, printed flesh. marks are drawn at unit radius."""
    ob = m.slab(ell(0, 0, r), thick, tint(skin), loc=(x, y, z), rot=rot, bevel=thick*.3)
    k = lambda g: affinity.scale(g, r, r, origin=(0, 0))
    m.print(ob, [(ell(0, 0, r*.87), flesh)] + [(k(g), col) for g, col in marks])
    return ob


def wedges(n=8, r0=.12, r1=.76, gap=.09, turn=0.0):
    """Citrus segments inside a unit circle."""
    out = []
    for i in range(n):
        a = [math.radians(turn + 360*(i+k)/n) for k in np.linspace(0, 1, 9)]
        g = Polygon([(0, 0)] + [(r1*math.cos(t), r1*math.sin(t)) for t in a]).buffer(-gap/2)
        out.append(g.buffer(-.04).buffer(.04).difference(ell(0, 0, r0)))
    return union(*out)


# ---------------------------------------------------------------- blossoms

def bloom(m, r=.42, h=.8, mat="red", layers=((.2, 2, 1.08), (.45, 3, 1.04), (.72, 3, .98), (1, 3, .86)), flare=.22, span=165, y=0.0, turn=0.0, droop=.0):
    """Rose head opening upwards from y: rings of cupped, overlapping petals. layers: (radius, petals, height) relative."""
    mat = tint(mat) if mat.startswith("#") else mat
    for j, (q, n, k) in enumerate(layers):
        for i in range(n):
            a0 = math.radians(turn + 360*(i+.5*(j % 2))/n)
            v, t = np.meshgrid(np.linspace(-1, 1, 33), np.linspace(0, 1, 22), indexing="ij")
            ang = a0 + v*math.radians(span if n > 1 else 190)/2
            wall = np.sin(np.pi/2*np.minimum(t*1.9, 1))**.8*(1-.16*np.maximum(t-.5, 0)) + flare*q*np.maximum(t-.72, 0)**1.6*7
            rad = r*q*wall*(1 + .11*v) + .02
            top = h*k*(1 - .3*np.abs(v)**2.6)
            yy = y + top*t - droop*q*np.maximum(t-.8, 0)**2*h*4
            P = np.dstack([rad*np.sin(ang), yy, rad*np.cos(ang)])
            sheet(m, P[:, ::-1][::-1], .05*r/.42, mat, smooth=80)


def rose(c, mat=None):
    """Long-stemmed rose filling the glyph."""
    from .props import Model
    mat = mat or rich("#DC1E22")
    m = Model(c, 0, 0, 0, (0, 0, 0))
    stem(m, [(-.06, -.02, 0), (-.02, -.45, 0), (.06, -1.0, 0)], .05, "#3E9A3A")
    leaf(m, curve((.0, -.52, .02), (.66, -.2, .1), (.06, -.06, .1)), .19, "#4FAE38", vein="#2F8432", sides=3)
    leaf(m, curve((-.0, -.72, .02), (-.64, -.42, .1), (-.06, -.06, .1)), .18, "#4FAE38", vein="#2F8432", sides=3)
    k = Model(c, -.06, -.08, .2, (26, 0, 6), 1.0)
    calyx(k, (0, .06, 0), k=5, l=.44, w=.1, mat="#3E9A3A", droop=-.35, rise=-.1, turn=20)
    bloom(k, .46, .92, mat, y=.02)
    k.ball(0, .06, 0, (.16, .1, .16), tint("#3E9A3A"))


def tulip(m, r=.4, h=.85, mat="#F2608C", y=0.0):
    """Closed tulip cup: three petals in front of three."""
    mat = rich(mat) if mat.startswith("#") else mat
    for q, turn, k in ((.88, 60, 1.02), (1, 0, 1)):
        for i in range(3):
            v, t = np.meshgrid(np.linspace(-1, 1, 33), np.linspace(0, 1, 26), indexing="ij")
            half = math.radians(66)*np.sqrt(np.maximum(1-np.maximum((t-.45)/.55, 0)**2.2, .0006))
            ang = math.radians(turn+120*i) + v*half
            rad = r*q*(np.sin(np.pi/2*np.minimum(t*2.1, 1))**.7*(1-.24*np.maximum(t-.45, 0)) + .5*np.maximum(t-.8, 0)**1.5) + .02
            P = np.dstack([rad*np.sin(ang), y + h*k*t, rad*np.cos(ang)])
            sheet(m, P[:, ::-1][::-1], .06, mat, smooth=80)


def foliage(m, balls, mat, rough=.03, freq=15, step=.026, k=.03):
    """Leafy crown from overlapping balls [(x, y, z, r)]."""
    b = np.array(balls, float)

    def f(P):
        d = 9.
        for x, y, z, r in b:
            d = smin_(d, np.linalg.norm(P-np.array([x, y, z]), axis=-1)-r, k)
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        return d + rough*np.sin(freq*x+1)*np.sin(freq*y)*np.sin(freq*z+2)
    r = b[:, 3:].max()+.06
    return clay(m, f, (b[:, :3]-b[:, 3:]).min(0)-.06, (b[:, :3]+b[:, 3:]).max(0)+.06, mat, step)


smin_ = sculpt.smin


def pot(m, r=.44, h=.6, y=-.95, mat="#D9713A"):
    """Terracotta flowerpot with soil; its rim is at y+h."""
    mat = rich(mat)
    m.lathe([(r*.68, y), (r*.72, y+.02), (r*.9, y+h*.62), (r*1.08, y+h*.64), (r*1.12, y+h*.98), (r*1.08, y+h), (r*.94, y+h), (r*.92, y+h*.88), (.004, y+h*.88)],
            mat, bevel=.014, smooth=40)
    m.lathe([(r*.93, y+h*.8), (r*.93, y+h*.9), (.004, y+h*.95)], rich(SOIL), bevel=0)
