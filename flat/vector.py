"""Layers to SVG: outlines as lines and Bezier curves, in one colour or in flat colours."""
import colorsys

import numpy as np
from shapely import affinity
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient
from shapely.ops import unary_union

VIEW, UNIT = 24, 22/2.0                                     # a picture is 2 units wide and stands in a square of 24 with a margin of 1
TOL = .0022                                                 # how far a curve may leave the outline, in units: 1/40 px at 24 px
LINE, GAP, LEAST = .11, .07, .012                           # one colour: border of what is light; gap around what lies on top; smallest area


def clean(g, eps=.004):
    """No slivers and no hairline gaps."""
    if g.is_empty:
        return g
    g = g.buffer(-eps, 16, join_style="mitre").buffer(2*eps, 16, join_style="mitre").buffer(-eps, 16, join_style="mitre")
    return g if g.is_empty else unary_union([p for p in getattr(g, "geoms", [g]) if p.area > .0012])


# ---------------------------------------------------------------- outlines to curves

def _bez(P, t):
    t = t[:, None]
    return (1-t)**3*P[0] + 3*(1-t)**2*t*P[1] + 3*(1-t)*t*t*P[2] + t**3*P[3]


def _fit(p, a, b, tol, depth=0):
    """Schneider: cubic curves through p with the end directions a and b."""
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    L = d[-1]
    if len(p) == 2 or L < 1e-6:
        return [np.array([p[0], p[0]+a*L/3, p[-1]+b*L/3, p[-1]])]
    t = d/L
    for _ in range(5):
        b0, b1, b2, b3 = (1-t)**3, 3*(1-t)**2*t, 3*(1-t)*t*t, t**3
        A1, A2 = b1[:, None]*a, b2[:, None]*b
        X = p - (b0+b1)[:, None]*p[0] - (b2+b3)[:, None]*p[-1]
        c = np.array([[np.sum(A1*A1), np.sum(A1*A2)], [np.sum(A1*A2), np.sum(A2*A2)]])
        y = np.array([np.sum(A1*X), np.sum(A2*X)])
        try:
            l, r = np.linalg.solve(c, y)
        except np.linalg.LinAlgError:
            l = r = L/3
        if not (L*.02 < l < L*1.5 and L*.02 < r < L*1.5):
            l = r = L/3
        P = np.array([p[0], p[0]+a*l, p[-1]+b*r, p[-1]])
        e = np.hypot(*(_bez(P, t)-p).T)
        if e.max() < tol:
            return [P]
        d1 = 3*((1-t)**2)[:, None]*(P[1]-P[0]) + 6*((1-t)*t)[:, None]*(P[2]-P[1]) + 3*(t*t)[:, None]*(P[3]-P[2])
        d2 = 6*(1-t)[:, None]*(P[2]-2*P[1]+P[0]) + 6*t[:, None]*(P[3]-2*P[2]+P[1])
        q = _bez(P, t)-p
        den = np.sum(d1*d1, 1)+np.sum(q*d2, 1)
        t = np.clip(t-np.where(np.abs(den) > 1e-9, np.sum(q*d1, 1)/np.where(np.abs(den) > 1e-9, den, 1), 0), 0, 1)
        if (np.diff(t) < 0).any():
            t = np.sort(t)
    k = min(max(int(np.argmax(e)), 1), len(p)-2)
    v = p[k+1]-p[k-1]
    v = v/max(np.hypot(*v), 1e-9)
    return _fit(p[:k+1], a, -v, tol, depth+1) + _fit(p[k:], v, b, tol, depth+1)


def ring(coords, tol=TOL):
    """Closed outline -> start and segments: ("L", p) or ("C", p1, p2, p)."""
    p = np.asarray(coords, float)[:-1]
    keep = np.hypot(*(p-np.roll(p, 1, 0)).T) > 1e-5
    p = p[keep]
    p = np.asarray(Polygon(p).simplify(tol*.12).exterior.coords)[:-1] if len(p) > 3 else p
    n = len(p)
    d = np.roll(p, -1, 0)-p
    l = np.hypot(*d.T)
    u = d/np.maximum(l, 1e-9)[:, None]
    turn = np.degrees(np.arccos(np.clip(np.sum(u*np.roll(u, 1, 0), 1), -1, 1)))
    straight = (l > .16) | ((l > .05) & (l > 4*np.minimum(np.roll(l, 1), np.roll(l, -1))))        # a side of its own, not a step of a curve
    corner = (turn > 24)
    ends = corner | straight | np.roll(straight, 1)
    if not ends.any():
        ends[0] = True
        smooth = u[0]+u[-1]; smooth /= np.hypot(*smooth)
        half = n//2
        v = u[half]+u[half-1]; v /= np.hypot(*v)
        P = np.r_[p, p[:1]]
        cur = _fit(P[:half+1], smooth, -v, tol) + _fit(P[half:], v, -smooth, tol)
        return P[0], [("C", *c[1:]) for c in cur]
    s = int(np.argmax(ends))
    p, u, straight, ends, corner = (np.roll(a, -s, 0) for a in (p, u, straight, ends, corner))
    P = np.r_[p, p[:1]]
    idx = [*np.where(ends)[0], n]
    out = []
    for i, j in zip(idx, idx[1:]):
        if j == i+1 and (straight[i] or True):
            out.append(("L", P[j]))
            continue
        a = u[i-1] if straight[i-1] and not corner[i] else u[i]
        b = -u[j % n] if straight[j % n] and not corner[j % n] else -u[j-1]
        out += [("C", *c[1:]) for c in _fit(P[i:j+1], a, b, tol)]
    return P[0], out


def num(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s.replace("0.", ".", 1) if s.startswith("0.") else s.replace("-0.", "-.", 1)


def path(g, place):
    """Path data; place maps units to the picture."""
    def pt(q): return " ".join(num(v) for v in place(q))
    out = []
    for p in sorted(getattr(g, "geoms", [g]), key=lambda p: (round(p.bounds[0], 2), p.bounds[1])):
        p = orient(p)
        for r in (p.exterior, *p.interiors):
            start, segs = ring(r.coords)
            if len(segs) and segs[-1][0] == "L":
                segs = segs[:-1]                             # closing draws it
            out.append("M"+pt(start)+"".join(s[0]+" ".join(pt(q) for q in s[1:]) for s in segs)+"Z")
    return "".join(out)


# ---------------------------------------------------------------- one colour

def light(h):
    r, g, b = (int(h[i:i+2], 16)/255 for i in (1, 3, 5))
    _, l, s = colorsys.rgb_to_hls(r, g, b)
    return .3*r+.59*g+.11*b > .74 and (min(r, g, b) > .62)


def slim(g):
    """A line, not a face."""
    return g.buffer(-.062).area < .06*g.area


def together(layers):
    """Neighbours in the stack that are pieces of one light body, such as the balls of a cloud, as one."""
    out = []
    for q in layers:
        if out and q.color == out[-1].color and q.kind in ("mesh", "tube") and out[-1].kind in ("mesh", "tube") and light(q.color) and not (q.kind == "tube" and slim(q.shape)) and q.shape.distance(out[-1].shape) < .01:
            out[-1] = q._replace(shape=out[-1].shape.union(q.shape).buffer(.02).buffer(-.02))      # no hairlines between them
        else:
            out.append(q)
    return out


def silhouettes(layers):
    """The parts of a person in one colour. Plates keep theirs, and so does everything on a badge or a sign beside the person."""
    out, signs = [], Polygon()
    for q in layers:
        g = q.shape
        if light(q.color) and q.kind == "slab" and .03 < g.area < 1.6 and g.area > .96*g.convex_hull.area:
            signs = signs.union(g.buffer(.03))
        keep = q.kind == "slab" and g.area > 1.6 or light(q.color) and g.area > .5 or not signs.is_empty and g.difference(signs).area < .1*g.area
        out.append(q if keep else q._replace(color="#111111"))
    return out


GREYS = ("#8C98B8", "#BCD6FA", "#98A4C6")


def emphasis(layers):
    """Of a row of things of which one is meant, the others are only outlined."""
    grey = [q for q in layers if q.color in GREYS]
    return layers if not grey or len(grey) == len(layers) else [q._replace(color="#E9EDF8") if q in grey else q for q in layers]


def mono(layers, person=False, one_of=False):
    """All in one colour. Dark parts are solid. Light ones are cut out of what lies below them; if nothing dark follows along their edge they get a
    border, and if they are lines, they are drawn as lines. Where parts of different colour meet, a gap parts them."""
    layers = silhouettes(layers) if person else together(emphasis(layers) if one_of else layers)
    ink, tops = Polygon(), []                               # tops: (colour, visible area) of what is drawn, to know where gaps belong
    darks = [None if light(q.color) else q.shape for q in layers]

    def cut(g):
        nonlocal ink, tops
        ink = ink.difference(g)
        tops = [(k, b) for k, a in tops if not (b := a.difference(g)).is_empty]
    for i, q in enumerate(layers):
        g = q.shape
        near = [d for d in darks[i+1:i+3] if d is not None]
        edge = bool(near) and unary_union(near).intersection(g).area > .4*g.area                    # the white edge of the sign that follows
        if light(q.color) and edge and g.intersection(ink).area > .02 and slim(g):
            cut(g)
        elif light(q.color) and not (slim(g) and g.intersection(unary_union([a for c, a in tops if c != "line"])).area < .5*g.area):
            free = g.difference(ink).area > .25*g.area and g.area > .02
            before = ink
            cut(g)
            if not free:
                continue
            later = unary_union([d for d in darks[i+1:i+6] if d is not None])
            halo = not later.is_empty and g.intersection(before).area > .02 and g.buffer(-.082*np.sqrt(g.area)).difference(later).area < .015*g.area
            if near and not halo and g.intersection(before).area > .02:                            # around letters and other thin signs
                sign = unary_union(near).intersection(g)
                halo = .25*g.area < sign.area < .56*g.area and g.difference(sign.buffer(.11)).area < .08*g.area
            w = min(LINE, .3*np.sqrt(g.area))
            rim = g.difference(g.buffer(-w, 16, join_style="mitre"))
            if halo or not later.is_empty and later.intersection(rim).area > .6*rim.area:
                continue
            ink = ink.union(rim)
            tops.append(("rim", rim))
        else:
            k = "line" if light(q.color) else q.color
            if k != "line" and g.area < .7*ink.area and g.intersection(ink).area > (.6 if slim(g) and q.kind == "tube" else .9)*g.area and not person and all(c != k for c, a in tops if a.intersects(g)):
                cut(g)                                      # a mark on a face
                continue
            other = [a for c, a in tops if c not in (k, "rim")]
            if other and (o := unary_union(other).intersection(g)).area > .004 or other and unary_union(other).distance(g) < 1e-6:
                cut(g.buffer(GAP, 16))
            ink = ink.union(g)
            tops.append((k, g))
    return clean(ink)


# ---------------------------------------------------------------- documents

def frame(b):
    """How units come into the square: always the same, but for a picture that would not fit."""
    m = max(abs(v) for v in b)
    k = UNIT*min(1, 1.06/m) if m > 1.06 else UNIT
    return lambda q: (VIEW/2+q[0]*k, VIEW/2-q[1]*k)


HEAD = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VIEW} {VIEW}" width="{VIEW}" height="{VIEW}"'


def svg_mono(layers, person=False, one_of=False):
    g = mono(layers, person, one_of)
    if g.is_empty:
        return None
    return f'{HEAD} fill="currentColor"><path d="{path(g, frame(g.bounds))}"/></svg>\n'


def told_apart(layers):
    """White things on a white plate become a little darker."""
    if not layers or not (light(layers[0].color) and layers[0].kind == "slab" and layers[0].shape.area > 1.6):
        return layers
    far = lambda k: max(abs(int(k[i:i+2], 16)-int(layers[0].color[i:i+2], 16)) for i in (1, 3, 5))
    return [q if i == 0 or q.kind == "print" or far(q.color) > 14 else q._replace(color="#BECAEE") for i, q in enumerate(layers)]


def svg_color(layers, tone=lambda k: k):
    """Flat colours: neighbours in the stack with one colour become one path, and what nobody sees is left out."""
    layers = told_apart(layers)
    seen, cover = [], Polygon()
    for q in reversed(layers):
        vis = q.shape.difference(cover)
        if vis.area > .0015:
            seen.append(q)
            cover = cover.union(q.shape)
    if not seen:
        return None
    runs = []
    for q in reversed(seen):
        if runs and runs[-1][0] == q.color:
            runs[-1][1].append(q.shape)
        else:
            runs.append((q.color, [q.shape]))
    place = frame(cover.bounds)
    body = "".join(f'<path fill="{tone(k)}" d="{path(g, place)}"/>' for k, gs in runs if not (g := clean(unary_union(gs), .002)).is_empty)
    return f"{HEAD}>{body}</svg>\n"
