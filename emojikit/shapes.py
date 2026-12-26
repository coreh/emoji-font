"""2D outlines (shapely geometry). The canvas is roughly [-1, 1] squared, y up."""
import math
import numpy as np
from shapely import affinity
from shapely.geometry import LineString, MultiPoint, Point, Polygon, box as _box
from shapely.ops import unary_union


def ell(x, y, rx, ry=None, rot=0):
    g = affinity.scale(Point(0, 0).buffer(1, 32), rx, rx if ry is None else ry)
    return affinity.translate(affinity.rotate(g, rot, origin=(0, 0)), x, y)


def capsule(p, q, r, r2=None):
    return union(ell(*p, r), ell(*q, r if r2 is None else r2)).convex_hull


def pill(x, y, rx, ry):
    """Upright stadium: straight sides, round ends."""
    return capsule((x, y-ry+rx), (x, y+ry-rx), rx) if ry > rx else ell(x, y, rx, ry)


def rbox(x0, y0, x1, y1, r=0.05):
    return _box(x0 + r, y0 + r, x1 - r, y1 - r).buffer(r)


def poly(*pts, r=0.0):
    """Polygon with optionally rounded corners."""
    g = Polygon(pts)
    return g.buffer(-r).buffer(2 * r).buffer(-r) if r else g


def spline(pts, closed=False, n=14):
    """Catmull-Rom curve through pts."""
    p = np.array(pts, float)
    p = np.vstack([p[-1], p, p[:2]]) if closed else np.vstack([2*p[0]-p[1], p, 2*p[-1]-p[-2]])
    out = []
    for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
        t = np.linspace(0, 1, n, endpoint=False)[:, None]
        out.append(.5*(2*b + (c-a)*t + (2*a-5*b+4*c-d)*t**2 + (3*b-a-3*c+d)*t**3))
    if not closed:
        out.append(p[-2:-1])
    return np.vstack(out)


def blob(*pts):
    return Polygon(spline(pts, closed=True)).buffer(0)


def arc(x, y, rx, ry, a0, a1, n=28):
    a = np.radians(np.linspace(a0, a1, n))
    return np.c_[x + rx*np.cos(a), y + ry*np.sin(a)]


def stroke(pts, w, taper=0.0):
    """Round-capped line of width w; taper=1 narrows the ends to a point."""
    pts = np.asarray(pts, float)
    if not taper:
        return LineString(pts).buffer(w / 2)
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(pts, axis=0).T))]
    r = w/2 * (1 - taper*np.abs(2*d/d[-1] - 1)**2.2) + 1e-3
    return union(*[capsule(a, b, ra, rb) for a, b, ra, rb in zip(pts, pts[1:], r, r[1:])])


def star(x, y, R, r, n=5, rot=90, soft=0.0):
    a = [math.radians(rot + i*180/n) for i in range(2*n)]
    return poly(*[(x + (r if i % 2 else R)*math.cos(t), y + (r if i % 2 else R)*math.sin(t))
                  for i, t in enumerate(a)], r=soft)


def heart(x=0, y=0, s=1.0, rot=0):
    t = np.linspace(0, 2*math.pi, 90, endpoint=False)
    X = 16*np.sin(t)**3
    Y = 13*np.cos(t) - 5*np.cos(2*t) - 2*np.cos(3*t) - np.cos(4*t) + 2.5
    g = Polygon(np.c_[X, Y]*s/16).buffer(-.03*s).buffer(.03*s)
    return affinity.translate(affinity.rotate(g, rot, origin=(0, 0)), x, y)


def drop(x, y, s, rot=0):
    g = blob((0, 1), (.28, .35), (.56, -.25), (.38, -.78), (0, -.95), (-.38, -.78), (-.56, -.25), (-.28, .35))
    return affinity.translate(affinity.rotate(affinity.scale(g, s, s, origin=(0, 0)), rot, origin=(0, 0)), x, y)


def union(*g):
    return unary_union(g)
