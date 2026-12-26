"""2D outlines -> triangulated, inflated height fields."""
import numpy as np
from mathutils import Vector
from mathutils.geometry import delaunay_2d_cdt
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import spsolve
from shapely import contains_xy


def _rings(g, step):
    for ring in (g.exterior, *g.interiors):
        r = ring.segmentize(step) if step else ring
        yield np.array(r.coords)[:-1, :2]


def triangulate(g, step=None):
    pts, edges = [], []
    for ring in _rings(g, step):
        n, k = len(pts), len(ring)
        pts += map(tuple, ring)
        edges += [(n+i, n+(i+1) % k) for i in range(k)]
    if step:
        x0, y0, x1, y1 = g.bounds
        X, Y = np.meshgrid(np.arange(x0, x1, step), np.arange(y0, y1, step*.866))
        X[1::2] += step/2
        X, Y = X.ravel(), Y.ravel()
        keep = contains_xy(g.buffer(-step*.45), X, Y)
        pts += zip(X[keep], Y[keep])
        # A tight inner ring keeps the rounded rim smooth.
        inner = g.buffer(-step*.22)
        for p in getattr(inner, "geoms", [inner]):
            if not p.is_empty:
                for ring in _rings(p, step*.8):
                    pts += map(tuple, ring)
    v, _, f, *_ = delaunay_2d_cdt([Vector(p) for p in pts], edges, [], 0, 1e-6)
    v, f = np.array(v), np.array(f)
    c = v[f].mean(1)
    return v, f[contains_xy(g, c[:, 0], c[:, 1])]


def inflate(g, v, f, height):
    """Height = 2*sqrt(u), laplacian(u) = -1: exactly a hemisphere for a disc."""
    n = len(v)
    I, J, W, area = [], [], [], np.zeros(n)
    for k in range(3):
        a, b, c = f[:, k], f[:, (k+1) % 3], f[:, (k+2) % 3]
        e1, e2 = v[a]-v[c], v[b]-v[c]
        cr = np.abs(e1[:, 0]*e2[:, 1] - e1[:, 1]*e2[:, 0]) + 1e-12
        w = (e1*e2).sum(1)/cr/2
        I += [a, b, a, b]; J += [b, a, a, b]; W += [-w, -w, w, w]
        np.add.at(area, c, cr/6)
    L = coo_matrix((np.concatenate(W), (np.concatenate(I), np.concatenate(J))), (n, n)).tocsr()
    inside = contains_xy(g.buffer(-1e-5), v[:, 0], v[:, 1])
    u = np.zeros(n)
    u[inside] = spsolve(L[inside][:, inside], area[inside])
    u = np.maximum(u, 0)
    # Normals from grad(u), which stays finite at the rim where the height itself is vertical.
    p0, p1, p2 = v[f[:, 0]], v[f[:, 1]], v[f[:, 2]]
    d = (p1[:, 0]-p0[:, 0])*(p2[:, 1]-p0[:, 1]) - (p2[:, 0]-p0[:, 0])*(p1[:, 1]-p0[:, 1])
    u0, u1, u2 = u[f].T
    d = np.where(np.abs(d) < 1e-12, 1e-12, d)
    gx = ((u1-u0)*(p2[:, 1]-p0[:, 1]) - (u2-u0)*(p1[:, 1]-p0[:, 1]))/d
    gy = ((u2-u0)*(p1[:, 0]-p0[:, 0]) - (u1-u0)*(p2[:, 0]-p0[:, 0]))/d
    grad, weight = np.zeros((n, 2)), np.zeros(n)
    for k in range(3):
        np.add.at(grad, f[:, k], np.c_[gx, gy]*np.abs(d)[:, None])
        np.add.at(weight, f[:, k], np.abs(d))
    grad /= np.maximum(weight, 1e-12)[:, None]
    N = np.c_[-grad*height, np.sqrt(u) + 1e-4]
    return 2*np.sqrt(u)*height, N/np.linalg.norm(N, axis=1)[:, None]
