"""Clay-like modelling with distance fields: smooth unions and clean cuts, meshed with exact normals."""
import bpy
import numpy as np


def smin(a, b, k):
    """Union with a fillet of size k."""
    h = np.clip(.5 + .5*(b-a)/k, 0, 1)
    return b + (a-b)*h - k*h*(1-h)


def smax(a, b, k):
    """Intersection with a rounded edge of size k."""
    return -smin(-a, -b, k)


def capsule3(P, a, b, ra, rb=None):
    a, b = np.array(a, float), np.array(b, float)
    ab, rb = b-a, ra if rb is None else rb
    t = np.clip(((P-a)@ab)/max(ab@ab, 1e-9), 0, 1)
    return np.linalg.norm(P - a - t[..., None]*ab, axis=-1) - (ra + (rb-ra)*t)


def ellipsoid(P, c, r):
    q, r = P - np.array(c, float), np.array(r, float)
    k0, k1 = np.linalg.norm(q/r, axis=-1), np.linalg.norm(q/r**2, axis=-1)
    return k0*(k0-1)/np.maximum(k1, 1e-9)


def roundbox(P, c, half, r):
    q = np.abs(P - np.array(c, float)) - (np.array(half, float) - r)
    return np.linalg.norm(np.maximum(q, 0), axis=-1) + np.minimum(q.max(-1), 0) - r


def slab(g, depth, bevel):
    """Field of a shapely outline extruded along z with rounded edges."""
    import shapely
    shapely.prepare(g)

    def field(P):
        pts = shapely.points(P[..., 0], P[..., 1])
        d = shapely.distance(g.boundary, pts)*np.where(shapely.contains(g, pts), -1, 1) + bevel
        z = np.abs(P[..., 2]) - depth/2 + bevel
        return np.hypot(np.maximum(d, 0), np.maximum(z, 0)) + np.minimum(np.maximum(d, z), 0) - bevel
    return field


def mesh(field, lo, hi, step=.016):
    """Vertices, faces and normals of field(P) = 0 inside the box lo..hi. step may differ per axis."""
    from skimage.measure import marching_cubes
    lo, hi, step = np.array(lo, float), np.array(hi, float), np.ones(3)*step
    P = np.stack(np.meshgrid(*[np.arange(a, b+s, s) for a, b, s in zip(lo, hi, step)], indexing="ij"), -1)
    F = field(P)
    tiny = .04*step.min()                    # keeps sliver triangles, which shade as specks, from forming
    F = np.where(np.abs(F) < tiny, np.where(F < 0, -tiny, tiny), F)
    v, f, *_ = marching_cubes(F, 0, allow_degenerate=False)
    v = v*step + lo
    e = .25*step.min()
    n = np.stack([field(v + d) - field(v - d) for d in np.eye(3)*e], -1)
    n /= np.maximum(np.linalg.norm(n, axis=1), 1e-9)[:, None]
    return v - field(v)[:, None]*n*.9, f, n


def add(col, name, geometry, mat, matrix=None):
    """Bake geometry through a (possibly mirroring) 4x4 matrix into a new object."""
    v, f, n = geometry
    if matrix is not None:
        M = np.array(matrix)
        v = v@M[:3, :3].T + M[:3, 3]
        n = n@np.linalg.inv(M[:3, :3])
        n /= np.linalg.norm(n, axis=1)[:, None]
        if np.linalg.det(M[:3, :3]) < 0:
            f = f[:, ::-1]
    me = bpy.data.meshes.new(name)
    me.from_pydata(v.tolist(), [], f.tolist())
    me.shade_smooth()
    me.normals_split_custom_set_from_vertices(n)
    me.materials.append(mat)
    ob = bpy.data.objects.new(name, me)
    col.objects.link(ob)
    return ob
