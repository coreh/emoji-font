"""Animals: smooth sculpted bodies with crisp coat markings, and the skeletons and parts they share.

    sh = Shape("z")                          # mirror plane for both=True: "z" for bodies seen from the side, "x" for faces
    sh.cap(a, b, ra, rb); sh.ell(c, r); sh.tube(pts, radii); sh.plate(outline, depth); sh.cut.ell(...)
    b = Creature(c, rot=(8, 28, 0))
    b.add(sh, fur, [(region, other_material), ...])      # region(P) < 0 takes the other material, with a clean edge
    b.eye(sh, (x, y, z), .05)
    b.done()                                 # scales and centres the whole animal in the frame, then builds it

Bodies face left: -x is forward, y up, +z the side towards the viewer.
"""
import math

import bpy
import numpy as np
from scipy.ndimage import gaussian_filter, grey_closing
from shapely import affinity
from shapely.geometry import Polygon

from . import sculpt
from .palette import INK, WHITE, tint
from .parts import EX, EY, eyes
from .sculpt import capsule3, ellipsoid, smax, smin
from .shapes import ell, spline, stroke, union


def rotation(x=0, y=0, z=0):
    """Matrix for rotations in degrees, applied x first, then y, then z."""
    x, y, z = np.radians((x, y, z))
    cx, sx, cy, sy, cz, sz = math.cos(x), math.sin(x), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
    return (np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]])
            @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]]))


def curve(pts, radii, n=8):
    """Smooth 3D curve through pts with radii interpolated along it."""
    q = spline(pts, n=n)
    r = np.interp(np.linspace(0, 1, len(q)), np.linspace(0, 1, len(radii)), radii) if np.ndim(radii) else np.full(len(q), radii)
    return q, r


class Frame:
    """A local coordinate system, such as a turned head: Frame(origin, (rx, ry, rz), scale)."""

    def __init__(self, at=(0, 0, 0), rot=(0, 0, 0), s=1.0, parent=None):
        self.o, self.R, self.s = np.array(at, float), rotation(*rot), s
        if parent:
            self.o, self.R, self.s = parent(self.o), parent.R @ self.R, parent.s*s

    def __call__(self, p):
        return self.o + self.s*(np.asarray(p, float) @ self.R.T)

    def local(self, P):
        return (P - self.o) @ self.R / self.s


class Shape:
    """A distance field put together part by part. k is the size of the fillet with everything before it."""

    def __init__(self, mirror="z", k=.06):
        self.ops, self.k, self.f, self.mode = [], k, Frame(), min
        self.flip = np.array({"z": (1, 1, -1), "x": (-1, 1, 1)}[mirror])
        self.lo, self.hi = np.full(3, np.inf), np.full(3, -np.inf)

    # ---- plumbing
    def _put(self, fn, lo, hi, k, both):
        f, flip, s = self.f, self.flip, self.f.s
        k = self.k if k is None else k

        def field(P):
            L = f.local(P)
            return fn(L)*s
        fields = [field]
        if both:
            fields.append(lambda P: fn(f.local(P)*flip)*s)
        corners = np.array([[(lo, hi)[i >> j & 1][j] for j in range(3)] for i in range(8)], float)
        if both:
            corners = np.r_[corners, corners*flip]
        box = f(corners).min(0), f(corners).max(0)
        if self.mode is min:
            self.lo, self.hi = np.minimum(self.lo, box[0]), np.maximum(self.hi, box[1])
        for g in fields:
            self.ops.append((self.mode, g, max(k, 1e-4), box))
        self.mode = min
        return self

    @property
    def cut(self):
        """The next part is carved away instead of added."""
        self.mode = max
        return self

    @property
    def keep(self):
        """Only what lies inside the next part stays."""
        self.mode = "keep"
        return self

    def __call__(self, P):
        d = np.full(P.shape[:-1], 9.)
        for mode, g, k, (lo, hi) in self.ops:
            m = .15 + k                                      # further away than this a part has no influence
            near = ((P > lo-m) & (P < hi+m)).all(-1)
            if not near.any():
                if mode == "keep":
                    d = np.full_like(d, 9.)
                continue
            e = np.full(d.shape, 9.)
            e[near] = g(P[near])
            d = smin(d, e, k) if mode is min else smax(d, -e, k) if mode is max else smax(d, e, k)
        return d

    # ---- parts
    def cap(self, a, b, ra, rb=None, k=None, both=False, wide=1.0):
        """Tapered capsule; wide < 1 flattens it across the mirror direction z."""
        rb = ra if rb is None else rb
        a, b = np.array(a, float), np.array(b, float)
        z = np.array((1, 1, 1/wide))
        fn = (lambda L: capsule3(L*z, a*z, b*z, ra, rb)*min(1, wide)) if wide != 1 else (lambda L: capsule3(L, a, b, ra, rb))
        r = np.array((1, 1, wide))
        return self._put(fn, np.minimum(a-ra*r, b-rb*r), np.maximum(a+ra*r, b+rb*r), k, both)

    def ell(self, c, r, rot=(0, 0, 0), k=None, both=False):
        c, r = np.array(c, float), np.array((r,)*3 if np.isscalar(r) else r, float)
        R_ = rotation(*rot)
        e = np.sqrt((R_**2) @ (r**2))
        return self._put(lambda L: ellipsoid((L-c)@R_, (0, 0, 0), r), c-e, c+e, k, both)

    def tube(self, pts, r, k=None, both=False, n=8, wide=1.0):
        """Smooth limb through pts; r is one radius or several, spread evenly along it."""
        q, r = curve(pts, r, n)
        z = np.array((1, 1, 1/wide))
        w = q*z

        def fn(L):
            L = L*z
            return np.min([capsule3(L, a, b, ra, rb) for a, b, ra, rb in zip(w, w[1:], r, r[1:])], axis=0)*min(1, wide)
        m = r.max()*max(1, wide)
        return self._put(fn, q.min(0)-m, q.max(0)+m, k, both)

    def plate(self, g, depth, at=(0, 0, 0), rot=(0, 0, 0), bevel=None, k=None, both=False, dome=0.0):
        """Flat outline with rounded edges (ears, fins, feathers). dome bulges its middle towards z."""
        base = sculpt.slab(g, depth, depth*.48 if bevel is None else bevel)
        at, R_ = np.array(at, float), rotation(*rot)
        x0, y0, x1, y1 = g.bounds
        cx, cy, h = (x0+x1)/2, (y0+y1)/2, max(x1-x0, y1-y0)/2

        def fn(L):
            Q = (L-at)@R_
            if dome:
                Q = Q - np.array((0, 0, 1))*(dome*(1 - ((Q[..., 0]-cx)**2 + (Q[..., 1]-cy)**2)/h**2))[..., None]
            return base(Q)
        corners = np.array([(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (-depth/2-abs(dome), depth/2+abs(dome))])@R_.T + at
        return self._put(fn, corners.min(0), corners.max(0), k, both)

    def box(self, c, half, r, rot=(0, 0, 0), k=None, both=False):
        c, R_ = np.array(c, float), rotation(*rot)
        e = np.abs(R_) @ np.array(half, float)
        return self._put(lambda L: sculpt.roundbox((L-c)@R_, (0, 0, 0), half, r), c-e, c+e, k, both)

    def raw(self, fn, lo, hi, k=None, both=False):
        return self._put(fn, np.array(lo, float), np.array(hi, float), k, both)

    def snap(self, p, n=12):
        """Nearest surface point to p (in the current frame) and the normal there, in body coordinates."""
        p = self.f(p)[None]
        for _ in range(n):
            e = .004
            g = np.array([(self(p+d) - self(p-d))[0] for d in np.eye(3)*e])
            g /= max(np.linalg.norm(g), 1e-9)
            p = p - self(p)[:, None]*g*.8
        return p[0], g

    def mesh(self, step=.018):
        lo, hi = self.lo - 3*step - .02, self.hi + 3*step + .02
        n = np.ceil((hi-lo)/step/4).astype(int)
        big = np.stack(np.meshgrid(*[a + (np.arange(m)+.375)*4*step for a, m in zip(lo, n)], indexing="ij"), -1)
        rough = self(big)
        F = rough.repeat(4, 0).repeat(4, 1).repeat(4, 2)
        near = (np.abs(rough) < 5.5*step).repeat(4, 0).repeat(4, 1).repeat(4, 2)
        I = np.argwhere(near)
        F[near] = np.concatenate([self(lo + q*step) for q in np.array_split(I, len(I)//150000+1)])
        tiny = .04*step
        F = np.where(np.abs(F) < tiny, np.where(F < 0, -tiny, tiny), F)
        from skimage.measure import marching_cubes
        v, f, *_ = marching_cubes(F, 0, allow_degenerate=False)
        v = v*step + lo
        nrm = self.normals(v, step)
        return v - np.clip(self(v), -step, step)[:, None]*nrm*.9, f

    def normals(self, v, step=.018):
        n = np.stack([self(v+d) - self(v-d) for d in np.eye(3)*.25*step], -1)
        return n/np.maximum(np.linalg.norm(n, axis=1), 1e-9)[:, None]


def split(v, f, regions):
    """Cut a triangle mesh along region(P) = 0 so that every marking has a sharp edge. Returns v, f, region index per face."""
    slot = np.zeros(len(f), int)
    for i, g in enumerate(regions, 1):
        s = g(v)
        s = np.where(np.abs(s) < 1e-7, 1e-7, s)
        neg = s < 0
        count = neg[f].sum(1)
        slot[count == 3] = i
        mixed = np.flatnonzero((count == 1) | (count == 2))
        if not len(mixed):
            continue
        t = f[mixed]
        lone = np.where(count[mixed] == 1, neg[t].argmax(1), (~neg[t]).argmax(1))        # the corner on its own side
        r = np.arange(len(t))
        a, b, c = t[r, lone], t[r, (lone+1) % 3], t[r, (lone+2) % 3]
        e = np.sort(np.r_[np.c_[a, b], np.c_[a, c]], axis=1)
        e, back = np.unique(e, axis=0, return_inverse=True)
        back = back.ravel()
        k = np.clip(s[e[:, 0]]/(s[e[:, 0]] - s[e[:, 1]]), .06, .94)[:, None]
        ab, ac = back[:len(t)] + len(v), back[len(t):] + len(v)
        v = np.r_[v, v[e[:, 0]]*(1-k) + v[e[:, 1]]*k]
        old, one = slot[mixed], count[mixed] == 1
        rest = np.ones(len(f), bool)
        rest[mixed] = False
        f = np.r_[f[rest], np.c_[a, ab, ac], np.c_[ab, b, c], np.c_[ab, c, ac]]
        slot = np.r_[slot[rest], np.where(one, i, old), np.where(one, old, i), np.where(one, old, i)]
    return v, f, slot


class Creature:
    """Collects sculpted parts, then fits them into the frame together."""

    def __init__(self, c, rot=(8, 28, 0)):
        self.c, self.R, self.parts = c, rotation(*rot), []

    def add(self, shape, mat, marks=(), step=.018):
        v, f = shape.mesh(step)
        v, f, slot = split(v, f, [g for g, _ in marks])
        self.parts.append((v, f, shape.normals(v, step), slot, [mat] + [m for _, m in marks]))
        return shape

    def ball(self, p, r, mat, rot=None, n=18):
        """Plain ellipsoid at a point in body coordinates. rot: 3x3 matrix whose columns are its axes."""
        r = np.array((r,)*3 if np.isscalar(r) else r, float)
        t, a = np.linspace(0, math.pi, n), np.linspace(0, 2*math.pi, 2*n, endpoint=False)
        u = np.array([(math.sin(i)*math.cos(j), math.sin(i)*math.sin(j), math.cos(i)) for i in t[1:-1] for j in a] + [(0, 0, 1), (0, 0, -1)])
        m, w = len(t)-2, len(a)
        f = [(i*w+j, (i+1)*w+j, (i+1)*w+(j+1) % w) for i in range(m-1) for j in range(w)]
        f += [(i*w+j, (i+1)*w+(j+1) % w, i*w+(j+1) % w) for i in range(m-1) for j in range(w)]
        f += [(m*w, j, (j+1) % w) for j in range(w)] + [(m*w+1, (m-1)*w+(j+1) % w, (m-1)*w+j) for j in range(w)]
        R_ = np.eye(3) if rot is None else np.array(rot)
        nrm = u/r
        nrm /= np.linalg.norm(nrm, axis=1)[:, None]
        self.parts.append(((u*r)@R_.T + np.array(p, float), np.array(f), nrm@R_.T, np.zeros(len(f), int), [mat]))

    def quills(self, points, dirs, length, r, mat, sides=6):
        """Thin cones standing on points: hedgehog spines, hairs, thorns. length may be one number or one per point."""
        p, d = np.array(points, float), np.array(dirs, float)
        d /= np.linalg.norm(d, axis=1)[:, None]
        length = np.broadcast_to(length, len(p))
        u = np.cross(d, (.3, .5, .81))
        u /= np.linalg.norm(u, axis=1)[:, None]
        w = np.cross(d, u)
        a = np.linspace(0, 2*math.pi, sides, endpoint=False)
        ring = u[:, None]*np.cos(a)[None, :, None] + w[:, None]*np.sin(a)[None, :, None]
        tip = p + d*length[:, None]
        v = np.concatenate([p[:, None] + ring*r, tip[:, None] + ring*r*.12, tip[:, None] + d[:, None]*r*.1], 1)
        n = np.concatenate([ring, ring, d[:, None]], 1)
        i = np.arange(sides)
        j = (i+1) % sides
        f = np.r_[np.c_[i, j, j+sides], np.c_[i, j+sides, i+sides], np.c_[i+sides, j+sides, np.full(sides, 2*sides)]]
        f = (f[None] + (np.arange(len(p))*(2*sides+1))[:, None, None]).reshape(-1, 3)
        self.parts.append((v.reshape(-1, 3), f, n.reshape(-1, 3), np.zeros(len(f), int), [mat]))

    def wrap(self, shape, region, mat, t=.02, marks=()):
        """A layer of thickness t over part of a shape: blankets, straps, vests, hoods."""
        s = Shape()
        s.raw(lambda P: smax(shape(P)-t, region(P), .015), shape.lo-t, shape.hi+t)
        return self.add(s, mat, marks)

    def tube(self, pts, r, mat, both=False, marks=(), n=8, step=.014):
        s = Shape()
        s.tube(pts, r, both=both, n=n)
        return self.add(s, mat, marks, step)

    def _screen_axes(self, n):
        """Axes on a surface with normal n: right and up as the viewer sees them."""
        up = self.R.T @ np.array((0, 1, 0))
        right = np.cross(up, n)
        right /= max(np.linalg.norm(right), 1e-9)
        return np.c_[right, np.cross(n, right), n]

    def eye(self, shape, p, r=.05, style="bead", both=True, mat="dark"):
        """style "bead": shiny dark dot. "msn": white oval with a brown pupil low in it."""
        for q in ([p, np.array(p)*shape.flip] if both else [p]):
            q, n = shape.snap(q)
            A = self._screen_axes(n)
            if style == "bead":
                self.ball(q, (r, r*1.12, r*.55), mat, A)
                self.ball(q + A@np.array((-.3, .38, .46))*r, (r*.3, r*.3, r*.16), WHITE, A, 9)
            else:
                self.ball(q, (r, r*1.4, r*.4), "white", A)
                self.ball(q + A@np.array((-.12, -.36, .2))*r, (r*.66, r*.8, r*.36), INK, A)
                self.ball(q + A@np.array((-.32, .02, .52))*r, (r*.2, r*.2, r*.09), WHITE, A, 9)

    def done(self, box=.92, x=0, y=0, fit=True):
        """box: half size of the square to fill, or (half width, half height)."""
        from .canvas import EXT, N, material
        c, bw = self.c, (box, box) if np.isscalar(box) else box
        pts = np.concatenate([p[0] for p in self.parts]) @ self.R.T
        k, mid = 1, np.zeros(3)
        if fit:
            lo, hi = pts.min(0), pts.max(0)
            k, mid = min(2*bw[0]/(hi[0]-lo[0]), 2*bw[1]/(hi[1]-lo[1])), (lo+hi)/2
        a, b, d, e, tx, ty = c.m
        T = np.array([[a, b, 0], [d, e, 0], [0, 0, c._scale]])
        W = T @ (k*self.R)
        o = np.array((tx, ty, c.depth)) + T @ (np.array((x, y, 0)) - k*mid)
        self.to_canvas = lambda p: (np.asarray(p) @ W.T + o)
        out = []
        for v, f, n, slot, mats in self.parts:
            v, n = v@W.T + o, n@np.linalg.inv(W)
            n /= np.linalg.norm(n, axis=1)[:, None]
            t = v[f]                                         # wind faces to agree with the normals
            wrong = (np.cross(t[:, 1]-t[:, 0], t[:, 2]-t[:, 0])*n[f].sum(1)).sum(1) < 0
            f = np.where(wrong[:, None], f[:, ::-1], f)
            me = bpy.data.meshes.new(mats[0])
            me.from_pydata(v.tolist(), [], f.tolist())
            me.shade_smooth()
            me.normals_split_custom_set_from_vertices(n)
            for m in mats:
                me.materials.append(material(m))
            me.polygons.foreach_set("material_index", slot.astype(np.int32))
            ob = bpy.data.objects.new("creature", me)
            c.col.objects.link(ob)
            out.append(ob)
            # Let paint and puffs land on it like on any other solid.
            q = np.array([(i, j, 4-i-j) for i in range(5) for j in range(5-i)])/4
            s = np.einsum("qk,fkd->fqd", q, v[f]).reshape(-1, 3)
            g = np.round((s[:, :2]+EXT)*(N-1)/(2*EXT)).astype(int)
            ok = ((g >= 0) & (g < N)).all(1)
            h = np.zeros((N, N))
            np.maximum.at(h, (g[ok, 1], g[ok, 0]), np.maximum(s[ok, 2]-c.depth, .002))
            h = grey_closing(h, (3, 3))
            c.h = np.maximum(c.h, h)
            if (h > 0).sum() > 40:
                from skimage.measure import find_contours
                rings = [Polygon(r[:, ::-1]*2*EXT/(N-1) - EXT).buffer(.004) for r in find_contours(gaussian_filter((h > 0)*1., .6), .5) if len(r) > 8]
                if rings:
                    c.solids.append([ob, union(*rings), None])
        return out


# ---------------------------------------------------------------- markings: functions of position, negative inside

def spots(points, r):
    """Round spots at 3D points."""
    q = np.array(points, float)
    r = np.broadcast_to(r, len(q))
    from scipy.spatial import cKDTree
    trees = [(k, cKDTree(q[r == k])) for k in np.unique(r)]
    return lambda P: np.min([t.query(P)[0] - k for k, t in trees], axis=0)


def scatter(shape, spacing, seed=0, jitter=.3):
    """Points spread evenly over a shape's surface."""
    v, _ = shape.mesh(.04)
    rng = np.random.default_rng(seed)
    v = v[rng.permutation(len(v))]
    keep = []
    for p in v:
        if not keep or np.min(np.linalg.norm(np.array(keep)-p, axis=1)) > spacing*(1-jitter*rng.random()):
            keep.append(p)
    return np.array(keep)


def cells(points, gap):
    """Patches around points with channels of width gap between them (giraffe, tortoise)."""
    from scipy.spatial import cKDTree
    tree = cKDTree(points)

    def g(P):
        d, _ = tree.query(P, 2)
        return gap - (d[..., 1]-d[..., 0])
    return g


def both(*g):
    """Where all regions overlap."""
    return lambda P: np.max([f(P) for f in g], axis=0)


def either(*g):
    return lambda P: np.min([f(P) for f in g], axis=0)


def without(g, *h):
    return lambda P: np.max([g(P)] + [-f(P) for f in h], axis=0)


def below(y, axis=1):
    return lambda P: P[..., axis] - y


def above(y, axis=1):
    return lambda P: y - P[..., axis]


def oval(c, r, rot=(0, 0, 0), frame=None):
    R_ = rotation(*rot)
    f = frame or Frame()
    return lambda P: ellipsoid((f.local(P)-np.array(c, float))@R_, (0, 0, 0), np.array((r,)*3 if np.isscalar(r) else r, float))


def drawn(g, axes=(0, 1), frame=None, where=None):
    """A 2D outline projected through the body along the third axis; where: only on that side, e.g. (2, 1) for z > 0."""
    import shapely
    shapely.prepare(g)
    f = frame or Frame()

    def fn(P):
        L = f.local(P)
        pts = shapely.points(L[..., axes[0]], L[..., axes[1]])
        d = shapely.distance(g.boundary, pts)*np.where(shapely.contains(g, pts), -1, 1)
        return np.maximum(d, -L[..., where[0]]*where[1]) if where else d
    return fn


def stripes(period, width, along=(1, 0, 0), wobble=.0, freq=7.0, phase=0.0):
    """Bands across a direction; width is a number or a function of P."""
    d = np.array(along, float)
    d /= np.linalg.norm(d)
    o = np.array((-d[1], d[0], 0))

    def g(P):
        u = P@d + phase + wobble*np.sin(P@o*freq + 3*(P@d))
        w = width(P) if callable(width) else width
        return np.abs((u/period) % 1 - .5)*period - w/2
    return g


def zebra(q, period, width):
    """Stripes that wrap each part of a Quadruped the way they do on a zebra."""
    d = (q.head - q.neck0)/np.linalg.norm(q.head - q.neck0)

    def g(P):
        neck = ((P-q.neck0)@d > .02) & (P[..., 0] < q.front[0]+.1)
        L = q.h.local(P)
        head = np.linalg.norm(L-(-.04, 0, 0), axis=-1) < .24
        head |= (L[..., 0] < -.05) & (L[..., 0] > -.6) & (np.abs(L[..., 1]) < .3)
        u = P[..., 0] + .25*(P[..., 1]-q.front[1])*np.sign(P[..., 0]-.05)*np.clip(np.abs(P[..., 0]-.05)*4, 0, 1)
        u = np.where(P[..., 1] < q.leg - .02, P[..., 1]*.8, u)
        u = np.where(neck, (P-q.neck0)@d, u)
        u = np.where(head, L[..., 0]*.62 - L[..., 1]*.5, u)
        w = width(P) if callable(width) else width
        return np.abs((u/period) % 1 - .5)*period - w/2
    return g


def band(a, b, axis=0):
    """Slab between two coordinates."""
    return lambda P: np.abs(P[..., axis] - (a+b)/2) - abs(b-a)/2


def fluff(sh, c, r, n=40, lump=.3, k=.02, both=False):
    """Curly ball: small spheres over an ellipsoid (poodle pompoms, wool)."""
    c, r = np.array(c, float), np.array((r,)*3 if np.isscalar(r) else r, float)
    i = np.arange(n) + .5
    y, a = 1-2*i/n, i*math.pi*(3-5**.5)
    u = np.c_[np.cos(a)*np.sqrt(1-y*y), y, np.sin(a)*np.sqrt(1-y*y)]
    b = lump*r.min()
    q, inner = c + u*(r-b*.75), r - b*.6

    from scipy.spatial import cKDTree
    tree, soft = cKDTree(q), 3.2/b

    def fn(P):
        near = tree.query(P, 4)[0]
        d = near[..., 0] - np.log(np.exp((near[..., :1]-near)*soft).sum(-1))/soft - b*.8
        return smin(d, ellipsoid(P, c, inner), k)
    return sh._put(fn, c-r-b*.3, c+r+b*.3, k, both)


# ---------------------------------------------------------------- faces

def face_eyes(c, x=.33, y=.08, s=.85, look=(0, -.6), w=1.0, h=.95, **kw):
    """The MSN eye at any spacing and height."""
    for k, side in ((-1, "left"), (1, "right")):
        with c.at(k*(x - EX*s), y - EY*s, s):
            eyes(c, look, side, w, h, **kw)


def mouth(c, x=0, y=-.45, w=.12, h=.11, t=.042, color=INK):
    """The two little arcs under an animal's nose."""
    from .shapes import arc
    c.line(np.r_[arc(x-w, y, w, h, 190, 360), arc(x+w, y, w, h, 180, 350)], color, t)


def whiskers(c, x=.42, y=-.3, color="#30303C", length=.5, w=.026, spread=.1):
    for s in (-1, 1):
        for a in (.5, -.5):
            c.line([(s*x, y+a*spread), (s*(x+length), y+a*spread*2.6)], color, w, .5)


def fur(sh, pts, size=.12, r=.05, k=.04, both=True):
    """Tufts along a line of (x, y, z, angle) points: short tapered spikes pointing along the angle in the picture plane."""
    for x, y, z, a in pts:
        d = np.array((math.cos(math.radians(a)), math.sin(math.radians(a)), 0))*size
        sh.cap((x, y, z), np.array((x, y, z))+d, r, .012, k, both)
    return sh


# ---------------------------------------------------------------- four legs

class Quadruped:
    """Body, neck, head and legs of a standing animal in side view, as one shape `sh`.

    The head has its own frame `h`: origin in the middle of the skull, facing -x, turned by head_rot. Sizes are in body units:
    the trunk runs from x = -len/2 to len/2, feet stand on y = 0. legs overrides the four legs (front near, front far, back near,
    back far) with joints [(dx, dy), ...] relative to the shoulder or hip.
    """

    def __init__(self, length=.9, leg=.55, chest=.27, belly=.25, hip=.25, wide=.8,
                 neck=(-.2, .3), neck_r=(.2, .15), head=.19, head_rot=(0, 10, 0), snout=(-.24, -.06), snout_r=(.12, .085),
                 leg_r=(.12, .075, .065), foot=(.085, .05), gap=.15, stance=(-.03, .1, .04, -.1), lift=0.0, bend=.05, sag=0.0,
                 withers=0.0, k=.08, legs=None):
        sh = self.sh = Shape("z", k)
        top = leg + chest*.75
        f, b = np.array((-length/2+chest*.7, top, 0)), np.array((length/2-hip*.8, leg+hip*.8, 0))
        self.front, self.back, self.leg, self.hip = f, b, leg, hip
        sh.cap(f, b, chest, hip, wide=wide)
        sh.ell((f+b)/2 - (0, sag, 0), (length*.38, belly, belly*wide*1.05), k=.12)
        if withers:
            sh.ell(f + (.08, chest*.55, 0), (.34, withers+.1, .2), k=.16)
        # neck and head
        n0 = f + (-chest*.3, chest*.3, 0)
        o = n0 + (*neck, 0)
        self.neck0, self.head, self.nr = n0, o, neck_r
        sh.cap(n0, o, *neck_r, k=.14)
        self.h = h = Frame(o, head_rot)
        sh.f = h
        sh.ell((0, 0, 0), (head, head*.95, head*.9), k=.08)
        s = np.array((*snout, 0))
        self.nose = s
        if snout_r:
            sh.cap((-head*.2, -head*.15, 0), s, *snout_r, k=.08)
        sh.f = Frame()
        # legs: stance is each foot's step forward or back: front near, front far, back near, back far
        r0, r1, r2 = leg_r
        self.toes = []
        fx, bx = f[0]+.03, b[0]+.02
        for i, (x, side) in enumerate(((fx, 1), (fx, -1), (bx, 1), (bx, -1))):
            dx, z = stance[i], side*gap
            if i < 2 and lift and side > 0:                       # a raised front paw
                pts = [(x+.02, leg+.12, z*.9), (x-leg*.36, leg*(.62+lift), z), (x-leg*.3, leg*(.2+lift), z)]
            elif i < 2:
                pts = [(x+.02, leg+.12, z*.9), (x+dx*.5, leg*.5, z), (x+dx, foot[1], z)]
            else:
                pts = [(x, leg+.12, z*.9), (x-bend+dx*.4, leg*.6, z*1.03), (x+bend+dx*.8, leg*.3, z*1.03), (x+dx, foot[1], z)]
            if legs:
                pts = [(x+u, top-.1+w, z) for u, w in legs[i]]
            q = np.array(pts)
            sh.cap(q[0], q[1], r0, r1, k=.07)
            for a, b_ in zip(q[1:-1], q[2:]):
                sh.cap(a, b_, r1, r2, k=.05)
            fo = q[-1] + (-foot[0]*.25, 0, 0)
            self.toes.append(fo)
            sh.ell(fo, (foot[0], foot[1]*1.1, foot[0]*.85), k=.03)
        self.feet = foot[1]

    def ears(self, at=(.04, .15, .12), size=.13, r=(.06, .015), lean=(.02, 1, .25), flat=.5):
        """Upright pointed ears: cones from `at`, in head coordinates."""
        self.sh.f = self.h
        d = np.array(lean, float)
        d *= size/np.linalg.norm(d)
        self.sh.cap(at, np.array(at)+d, *r, k=.03, both=True, wide=1)
        self.sh.f = Frame()

    def tail(self, pts, r, k=.05):
        """Points relative to the top of the rump."""
        o = self.back + (self.hip*.7, self.hip*.35, 0)
        self.sh.tube([o + np.array(p) for p in pts], r, k)

    def collar(self, b, mat, t=.5, w=.08, thick=.03):
        """Band around the neck, t of the way from chest to head."""
        d = (self.head - self.neck0)/np.linalg.norm(self.head - self.neck0)
        p = self.neck0 + (self.head - self.neck0)*t
        b.wrap(self.sh, lambda P: np.maximum(np.abs((P-p)@d) - w/2, np.linalg.norm(P-p, axis=-1) - .42), mat, thick)

    def mane(self, b, mat, r=(.05, .08, .07), out=.8, top=(-.02, .2, 0), wide=.7, down=0.0, tufts=()):
        """Crest from the forehead along the back of the neck to the withers."""
        d = (self.head - self.neck0)/np.linalg.norm(self.head - self.neck0)
        back = np.array((d[1], -d[0], 0))
        n0, n1 = self.nr
        s = Shape()
        a, c = self.h(top), self.neck0 - d*down + back*n0*out
        pts = [a, self.head + back*n1*(out+.15) + d*.08, self.head*.5+self.neck0*.5 + back*(n0+n1)/2*out, c]
        s.tube(pts, r, wide=wide)
        for p, q_ in tufts:
            s.cap(self.h(p), self.h(q_), r[0], .02, .04)
        b.add(s, mat)

    def on_head(self, b, pts, r, mat, both=True, marks=(), step=.014):
        """Tube in head coordinates: horns, tusks, whiskers."""
        s = Shape()
        s.f = self.h
        s.tube(pts, r, both=both)
        b.add(s, mat, marks, step)

    def eye(self, b, p, r=.045, **kw):
        self.sh.f = self.h
        b.eye(self.sh, p, r, **kw)
        self.sh.f = Frame()

    def nosetip(self, b, mat="dark", r=(.045, .04, .055), at=None):
        p = self.h(self.nose + (-.06, .03, 0) if at is None else at)
        b.ball(p, r, mat, self.h.R)


def fits(shape, x, y):
    """Front surface height of a face shape at (x, y): where to seat a nose or an eye."""
    z = np.linspace(shape.hi[2]+.05, shape.lo[2], 400)
    f = shape(np.c_[np.full(400, x), np.full(400, y), z])
    i = int(np.argmax(f < 0))
    return z[i]


def round_ears(sh, x, y, r, depth=.16, z=-.05, hollow=.55):
    """Round ears with a dished front. Returns the region of the inside."""
    sh.ell((x, y, z), (r, r, depth), k=.06, both=True)
    sh.cut.ell((x, y, z+depth*1.05), (r*hollow, r*hollow, depth*.6), k=.04, both=True)
    return both(spots([(-x, y, z+depth*.4), (x, y, z+depth*.4)], r*hollow*1.12), above(z, 2))


def point_ears(sh, *pts, depth=.2, z=-.05, r=.05, inset=.075, dy=-.02):
    """Pointed ears from the outline of the right one. Returns the region of the inside."""
    from .shapes import poly
    g = poly(*pts, r=r)
    sh.plate(g, depth, (0, 0, z), k=.07, both=True)
    inner = affinity.translate(g.buffer(-inset), 0, dy)
    return both(drawn(union(inner, affinity.scale(inner, -1, 1, origin=(0, 0)))), above(z, 2))


def spikes(sh, c, r, n, size, thick, a0=0, a1=360, z=0.0, k=.05, sag=0.0, jitter=0.0, seed=1, tip=.02):
    """Pointed tufts radiating from an ellipse: manes, ruffs, spines."""
    rng = np.random.default_rng(seed)
    for a in np.linspace(a0, a1, n, endpoint=abs(a1-a0) < 360):
        t = math.radians(a + jitter*rng.uniform(-1, 1)*8)
        d = np.array((math.cos(t), math.sin(t)-sag))
        l = size*(1 + jitter*rng.uniform(-.5, .5))
        p = np.array(c, float) + np.array(r)*(math.cos(t), math.sin(t))
        sh.cap((*(p-d*thick), z), (*(p+d*l), z), thick, tip, k)
    return sh


def pale(body):
    """tint() for creams and other near-white coats: their shadow stays soft instead of turning orange or violet."""
    r, g, b = (int(body[i:i+2], 16) for i in (1, 3, 5))
    warm = r >= b
    k = (.86, .74, .64) if warm else (.68, .7, .8)
    return tint(body, "#" + "".join(f"{round(v*q):02X}" for v, q in zip((r, g, b), k)))


MONKEY_COAT, MONKEY_SKIN = "#A5673A", "#F6CF9E"


def monkey_head(c, ears=True):
    """Monkey face without eyes and mouth. Paint features on it with face_eyes, c.flat, open_smile ..."""
    b, sh = Creature(c, (0, 0, 0)), Shape("x")
    skin, marks = pale(MONKEY_SKIN), []
    if ears:
        marks = [(round_ears(sh, .74, .06, .22, .13, -.02, .62), skin)]
    sh.ell((0, .06, 0), (.7, .74, .52)).ell((0, -.36, .14), (.56, .42, .42), k=.12)
    mask = union(ell(-.25, .14, .3, .36), ell(.25, .14, .3, .36), ell(0, -.42, .54, .4)).buffer(.05).buffer(-.05)
    b.add(sh, tint(MONKEY_COAT), [(drawn(mask), skin)] + marks)
    b.done(fit=False, y=-.02)
    c.flat(union(ell(-.055, -.21, .03, .022), ell(.055, -.21, .03, .022)), "#8A4E2C")
    return b


def monkey_paw(c, at, turn, elbow, s=1.0, lean=0, floor=-.97):
    """Big stubby monkey hand seen from the back, on a furry arm that comes up from elbow and is cut flat at the floor.
    at: middle of the palm (x, y, z); turn: degrees the fingers lean to the left; lean: tips towards the viewer."""
    b, f = Creature(c, (0, 0, 0)), Frame(at, (lean, 0, turn), s)
    hand = Shape("x", .05)
    hand.f = f
    hand.ell((0, 0, 0), (.225, .2, .115))
    for x, l in ((-.165, .27), (-.056, .33), (.056, .33), (.165, .27)):
        hand.cap((x*.9, .06, .01), (x*1.12, l, -.015), .074, .07, k=.018)
    b.add(hand, pale("#EDBE8C"), step=.013)
    arm = Shape("x", .05)
    wrist, e = f((0, -.17, -.01)), np.array(elbow, float)
    d = (wrist-e)/np.linalg.norm(wrist-e)
    n = np.array((d[1], -d[0], 0))
    n /= np.linalg.norm(n)
    arm.tube([wrist, wrist*.5 + e*.5 + n*.0, e], (.155*s, .165*s, .185*s))
    a0 = math.degrees(math.atan2(d[1], d[0]))
    for u, z, l in ((-.15, .0, .1), (-.09, .1, .13), (-.02, .14, .1), (.05, .13, .14), (.11, .08, .1), (.155, .0, .11)):   # ragged cuff
        q = wrist + (n*u + (0, 0, z))*s
        arm.cap(q - d*.03*s, q + d*(l+.03)*s - (0, 0, .02), .055*s, .008, k=.025)
    L = np.linalg.norm(wrist-e)
    for t in np.arange(.2, L, .15*s):                                                         # tufts down both sides
        for k in (-1, 1):
            q = wrist - d*t + n*k*.13*s
            arm.cap(q, q + (n*k*.075 - d*.09)*s, .05*s, .01, k=.03)
    arm.cut.box((0, floor-1, 0), (3, 1, 3), .01, k=.02)
    b.add(arm, tint(MONKEY_COAT), step=.013)
    b.done(fit=False)
    for t, u in ((.22, -.05), (.3, .05), (.42, -.03), (.52, .06), (.64, -.05), (.74, .04)):    # fur strokes
        q = wrist - d*t*s + n*u*s
        if q[1] > floor+.12:
            c.line(spline([q[:2], (q - d*.045*s + n*.008*s)[:2], (q - d*.085*s + n*.024*s)[:2]]), "#6E3E20", .026, .5)


def tufts(n, r0, r1, turn=0, swirl=.35, soft=.03):
    """Flame-edged ring as a 2D outline: n curved locks between radii r0 and r1, for manes and ruffs."""
    w = 2*math.pi/n
    pts = []
    for i in range(n):
        a = math.radians(turn+90) + i*w
        for u, r in ((0, r0), (.3, r0+(r1-r0)*.55), (.5+swirl, r1), (.8+swirl*.3, r0+(r1-r0)*.35)):
            pts.append((r*math.cos(a+u*w), r*math.sin(a+u*w)))
    return Polygon(pts).buffer(-soft).buffer(2*soft).buffer(-soft)


def ridge(pts, radii, n=8):
    """Points, radii, tangents and left-hand normals along a limb lying in the picture plane: for spines, bellies and rings."""
    p, r = curve(pts, radii, n)
    t = np.gradient(p, axis=0)
    t /= np.maximum(np.linalg.norm(t, axis=1), 1e-9)[:, None]
    return p, r, t, np.c_[-t[:, 1], t[:, 0], np.zeros(len(t))]


def near_line(p, r):
    """Region around a chain of points; r is one radius or one per point."""
    from scipy.spatial import cKDTree
    tree, r = cKDTree(p), np.broadcast_to(r, len(p))

    def g(P):
        d, i = tree.query(P)
        return d - r[i]
    return g


def rings(p, period, width):
    """Bands around a limb given by its centre points."""
    from scipy.spatial import cKDTree
    s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
    t = np.gradient(p, axis=0)
    t /= np.linalg.norm(t, axis=1)[:, None]
    tree = cKDTree(p)

    def g(P):
        _, i = tree.query(P)
        u = s[i] + ((P-p[i])*t[i]).sum(-1)
        return np.abs((u/period) % 1 - .5)*period - width/2
    return g
