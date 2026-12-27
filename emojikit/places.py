"""Weather, clocks, globes, scenery cards, landscape and buildings, all placed inside a posed Model."""
import json
import math
from functools import lru_cache
from pathlib import Path

import bpy
import numpy as np
import shapely
from mathutils import Matrix
from shapely.geometry import Polygon

from . import sculpt
from .lettering import text
from .mesh import triangulate
from .palette import glass, tint
from .props import Model
from .sculpt import capsule3, ellipsoid, roundbox, smax, smin
from .shapes import *

ROOT = Path(__file__).resolve().parent.parent

# Colours shared by places and vehicles.
PANE = tint("#6FB2E6", "#3A74B4", "#C8E8FF")          # window glass
NIGHT = tint("#3E4A86", "#262E60", "#6E7CBC")
STONE = tint("#C4CADF")
GREY = tint("#8D97B8")
SLATE = tint("#565E84")
CHARCOAL = tint("#3A3D55", "#20222F", "#666C90")
ROCK = tint("#9A8F9E", "#5E5670", "#D2CBD6")
EARTH = tint("#A9764A")
SAND = tint("#F6D488", "#D9A24C", "#FFF0C0")
GRASS = tint("#7CC056", "#3F8A3C", "#C0E890")
LEAF = "green"
PINE = tint("#3E8E5A", "#1E5A40", "#86C890")
WOOD = tint("#A86A3A")
BARK = tint("#8A5836")
SEA = tint("#4FB4EA", "#2478C0", "#A8E4FF")
WALL = tint("#FBE6BE", "#DDB478", "#FFF6E2")
BRICK = tint("#D9603E")
ROOF = "red"
SNOW = "white"
MOON = "lavender"
SHADE = tint("#454E8E", "#282E64", "#7A84C4")          # unlit side of the moon


# ---------------------------------------------------------------- building blocks

def pose(*steps):
    """Combine turns, first applied first: pose(("Z", -90), ("X", -55)) gives angles for Model(rot=...)."""
    M = Matrix.Identity(3)
    for ax, a in steps:
        M = Matrix.Rotation(math.radians(a), 3, ax) @ M
    return tuple(math.degrees(v) for v in M.to_euler("XYZ"))


def view(tilt, turn, roll=0):
    """Pose for upright things: turned about their own vertical, then seen from tilt degrees above, then rolled."""
    return pose(("Y", turn), ("X", tilt), ("Z", roll))


def solid(m, field, lo, hi, mat, step=.018, loc=(0, 0, 0), rot=(0, 0, 0)):
    """Mesh a distance field and add it to a Model."""
    v, f, n = sculpt.mesh(field, lo, hi, step)
    me = bpy.data.meshes.new("solid")
    me.from_pydata(v.tolist(), [], f.tolist())
    me.shade_smooth()
    me.normals_split_custom_set_from_vertices(n)
    return m._link(me, mat, loc, rot)


def melt(parts, k):
    """Smooth union of a list of fields already evaluated."""
    d = parts[0]
    for p in parts[1:]:
        d = smin(d, p, k)
    return d


def surface(m, P, mat, closed=False, thick=0):
    """Smooth sheet through a grid of points (rows, columns, 3); thick gives it a back."""
    P = np.asarray(P, float)
    ny, nx, _ = P.shape
    if thick:
        du, dv = np.gradient(P, axis=1), np.gradient(P, axis=0)
        if closed:
            du = (np.roll(P, -1, 1) - np.roll(P, 1, 1))/2
        n = np.cross(du, dv)
        n /= np.maximum(np.linalg.norm(n, axis=-1), 1e-9)[..., None]
        P = np.concatenate([P + n*thick/2, (P - n*thick/2)[::-1]])
        P = np.concatenate([P, P[:1]])
        ny = len(P)
    f = [(j*nx+i, j*nx+(i+1) % nx, (j+1)*nx+(i+1) % nx, (j+1)*nx+i) for j in range(ny-1) for i in range(nx if closed else nx-1)]
    me = bpy.data.meshes.new("surface")
    me.from_pydata(P.reshape(-1, 3).tolist(), [], f)
    me.shade_smooth()
    me.set_sharp_from_angle(angle=1)
    return m._link(me, mat)


def hoop(m, profile, mat, scale=(1, 1, 1), n=96):
    """Revolve a closed (radius, y) outline into an open ring (lathe would cap the hole)."""
    a = np.linspace(0, 2*math.pi, n, endpoint=False)
    p = list(profile)
    if p[0] != p[-1]:
        p.append(p[0])
    ob = surface(m, [np.c_[r*np.sin(a), np.full(n, y), r*np.cos(a)] for r, y in p], mat, closed=True)
    ob.scale = scale
    return ob


def clear(ob, color="#EAF2FC", alpha=.08):
    """Turn a part into thin glass without an outline shell, whose back would tint whatever is inside."""
    from .canvas import material
    mat = material(glass(color, alpha)).copy()
    mat.name = "clear"
    ob.data.materials[0] = mat
    ob.visible_shadow = False
    return ob


def gradient(*stops):
    """Vertical colour ramp as an RGBA array; stops run from top to bottom."""
    c = np.array([[int(s[i:i+2], 16) for i in (1, 3, 5)] for s in stops], float)
    t = np.linspace(0, len(stops)-1, 256)
    rgb = np.stack([np.interp(t, range(len(stops)), c[:, i]) for i in range(3)], -1)
    return np.repeat(np.c_[rgb, np.full(256, 255)][:, None], 4, 1).astype(np.uint8)


# ---------------------------------------------------------------- weather

def cloud(c, x=0, y=0, z=0, s=1.0, mat="white", rot=(0, 0, 0)):
    """Plump cloud about 1.85 wide and 1.15 tall at s = 1."""
    m = Model(c, x, y, z, rot, s)
    balls = [(-.58, -.14, .05, .34), (-.2, .2, 0, .4), (.24, .1, .12, .37), (.6, -.12, 0, .33), (0, -.16, .16, .36)]

    def f(P):
        d = melt([ellipsoid(P, (a, b, e), (r, r, r*.85)) for a, b, e, r in balls], .05)
        base = capsule3(P, (-.6, -.3, 0), (.6, -.3, 0), .23)
        return smax(smin(d, base, .07), -.5-P[..., 1], .08)
    solid(m, f, (-1, -.56, -.45), (1, .68, .6), mat, .02)
    return m


def raindrop(c, x, y, z=0, s=.16, rot=-16, mat="water", fat=.62):
    p = [(math.sin(t)*math.sin(t/2)**1.6*fat+1e-3, math.cos(t)) for t in np.linspace(.02, math.pi-.02, 40)]
    Model(c, x, y, z, (0, 0, rot), s).lathe(p, mat, bevel=0, smooth=180)


def flake_shape(s=1.0, w=.17, arms=6):
    """Six-armed snow crystal."""
    parts = []
    for i in range(arms):
        a = 90 + i*360/arms
        arm = union(stroke([(0, 0), (0, .9)], w), stroke([(-.25, .8), (0, .55), (.25, .8)], w*.9), stroke([(-.2, .5), (0, .3), (.2, .5)], w*.85))
        parts.append(affinity.rotate(arm, a-90, origin=(0, 0)))
    return affinity.scale(union(*parts), s, s, origin=(0, 0))


def snowflake(c, x=0, y=0, z=0, s=1.0, rot=(0, 0, 0), mat="water", w=.17, depth=.2):
    m = Model(c, x, y, z, rot, s)
    m.slab(flake_shape(1, w), depth, mat, bevel=.07)
    return m


def small_flake(c, x, y, z=0, s=.14, rot=0, mat="water"):
    """Chunky flake that still reads when tiny."""
    g = union(*[affinity.rotate(stroke([(0, -.85), (0, .85)], .36), i*60, origin=(0, 0)) for i in range(3)])
    Model(c, x, y, z, (0, 0, rot), s).slab(g, .4, mat, bevel=.14)


def bolt_shape():
    return poly((.2, 1), (-.62, -.1), (-.08, -.1), (-.3, -1), (.62, .24), (.06, .24), (.5, 1), r=.03)


def bolt(c, x=0, y=0, z=0, s=.9, rot=(0, -14, 0), mat="gold"):
    Model(c, x, y, z, rot, s).slab(bolt_shape(), .28, mat, bevel=.09)


def sunny(c, x=0, y=0, z=0, s=1.0, rays=8, r=.54, turn=0, core="sun", ray="red"):
    """MSN's sun: a yellow ball with red-orange rays."""
    m = Model(c, x, y, z, (0, 0, turn), s)
    m.ball(0, 0, 0, r, core)
    for i in range(rays):
        m.lathe([(.12, r+.08), (.012, r+.4)], ray, rot=(0, 0, i*360/rays), bevel=.02, smooth=60)
    return m


def canopy(m, r=.9, h=.5, mats=("purple",), gores=8, sag=.05, scallop=.1, y=0, thick=.03):
    """Umbrella top: gores bulging between ribs with a scalloped hem, apex at y + h."""
    n = 14
    for g in range(gores):
        a = np.linspace(0, 1, n)
        t = np.linspace(.0, 1, 18)[:, None]
        phi = (g + a)*2*math.pi/gores
        mid = np.sin(a*math.pi)
        R_ = r*np.sin(t*math.pi/2)*(1 - sag*mid*t) + .012
        Y = y + h*np.cos(t*math.pi/2) + mid*(t**3*scallop - .0) + .02*mid*np.sin(t*math.pi)
        P = np.stack([R_*np.sin(phi), np.broadcast_to(Y, R_.shape), R_*np.cos(phi)], -1)
        surface(m, P[::-1], mats[g % len(mats)], thick=thick)
    for g in range(gores):
        p = g*2*math.pi/gores
        m.ball(r*math.sin(p), y-.005, r*math.cos(p), .025, mats[0])


# ---------------------------------------------------------------- moon and time

CRATERS = [(-.36, .38, .2), (.3, .5, .13), (.08, .1, .15), (.46, .02, .19), (-.52, -.14, .15), (-.12, -.42, .23), (.38, -.5, .16), (-.1, .72, .1)]


def moon_ball(c, k=1.0, side=1, r=.9, lit=MOON, dark=SHADE):
    """Moon lit from one side. k: 1 full, 0 half, -1 new; side 1 lights the right."""
    m = Model(c)

    def body(P):
        d = np.linalg.norm(P, axis=-1) - r
        for x, y, q in CRATERS:
            z = math.sqrt(max(r*r - x*x - y*y, 0))
            pit = np.linalg.norm(P - np.array((x, y, z))*(1+q*.5/r), axis=-1) - q*1.05
            d = smax(d, -pit, .05)
        return d
    n = np.array((side*math.sqrt(1-k*k), 0, k))
    box = (-r-.05,)*3, (r+.05,)*3
    if k < 1:
        solid(m, lambda P: smax(body(P), P@n + .006, .02), *box, dark, .022)
    if k > -1:
        solid(m, lambda P: smax(body(P), -(P@n) + .006, .02), *box, lit, .022)
    return m


def hand_pt(turn, r):
    a = 2*math.pi*turn
    return r*math.sin(a), r*math.cos(a)


def dial(m, hour, minute, r=.72, z=0, face="white", ink="indigo", ticks=12, tick="#7E88B8", w=.085, second=None, long=.78, short=.52, hub=True):
    """Clock face with raised hands, facing +z with its surface at z."""
    m.lathe([(.01, 0), (r, 0), (r, .06), (.01, .06)], face, (0, 0, z-.06), (90, 0, 0), bevel=.01)
    for i in range(ticks):
        big = i*12/ticks % 3 == 0
        a, b = hand_pt(i/ticks, r*(.8 if big else .86)), hand_pt(i/ticks, r*.92)
        m.slab(stroke([a, b], r*(.075 if big else .05)), .02, tick, z=z+.008, bevel=.005)
    for turn, q, k, dz in ((minute/60, long, 1, .1), ((hour % 12 + minute/60)/12, short, 1.35, .05)):
        x, y = hand_pt(turn, r*q)
        m.slab(stroke([(-x*.12, -y*.12), (x, y)], w*k), .05, ink, z=z+dz, bevel=.02)
    if second is not None:
        x, y = hand_pt(second/60, r*.82)
        m.slab(stroke([(-x*.2, -y*.2), (x, y)], .03), .03, "red", z=z+.15, bevel=.012)
    if hub:
        m.ball(0, 0, z+.13, (w*.95, w*.95, .06), "red" if second is not None else ink)


def round_case(m, r=.9, mat="blue", w=.17, depth=.3):
    """Rounded metal ring around a dial."""
    a = np.linspace(-90, 90, 14)
    p = [(r-w/2 + w/2*math.cos(math.radians(t)), depth/2*math.sin(math.radians(t))) for t in a]
    m.lathe([(.01, -depth/2)] + p + [(r-w, depth*.3), (r-w, -.02), (.01, -.02)], mat, rot=(90, 0, 0), bevel=0, smooth=60)


def hourglass(c, flowing):
    m = Model(c, 0, 0, 0, (10, 0, 0))
    for s in (-1, 1):
        m.lathe([(.4, s*.8), (.58, s*.78), (.62, s*.86), (.58, s*.93), (.4, s*.94)][::s], WOOD, bevel=.02, smooth=60)
    top, low = [], []
    prof = spline([(.5, .78), (.52, .6), (.4, .34), (.16, .12), (.055, 0), (.16, -.12), (.4, -.34), (.52, -.6), (.5, -.78)])
    clear(m.lathe(prof[::-1], "white", bevel=0, smooth=180))
    inner = lambda y: np.interp(y, prof[::-1, 1], prof[::-1, 0]) - .045
    if flowing:
        ys = np.linspace(.03, .42, 16)
        m.lathe([(max(inner(t), .012), t) for t in ys] + [(.3, .43), (.01, .36)], SAND, bevel=0, smooth=50)
        m.tube([(0, .06, 0), (0, -.6, 0)], .022, SAND)
        ys = np.linspace(-.76, -.52, 8)
        m.lathe([(inner(t), t) for t in ys] + [(.3, -.42), (.1, -.24), (.01, -.2)], SAND, bevel=0, smooth=50)
    else:
        ys = np.linspace(-.76, -.26, 16)
        m.lathe([(inner(t), t) for t in ys] + [(.2, -.18), (.01, -.14)], SAND, bevel=0, smooth=50)
    for k in (-1, 1):
        m.tube([(k*.56, -.8, -.1), (k*.56, .8, -.1)], .05, WOOD)


# ---------------------------------------------------------------- maps

@lru_cache(None)
def land():
    return json.loads((ROOT/"assets/land.json").read_text())


def continents(lon0, lat0, r, soft=1.6):
    """Land outlines seen from above (lon0, lat0), as flat shapes on a disc of radius r."""
    from scipy.ndimage import gaussian_filter
    from skimage.measure import find_contours
    n = 420
    ax = np.linspace(-1.08, 1.08, n)
    X, Y = np.meshgrid(ax, ax)
    q = np.maximum(np.hypot(X, Y)/.999, 1)                      # outside the disc: continue what is on the limb
    X, Y = X/q, Y/q
    Z = np.sqrt(np.maximum(1-X*X-Y*Y, 0))
    b0 = math.radians(lat0)
    y, z = Y*math.cos(b0) + Z*math.sin(b0), Z*math.cos(b0) - Y*math.sin(b0)
    lon = (np.degrees(np.arctan2(X, z)) + lon0 + 180) % 360 - 180
    lat = np.degrees(np.arcsin(np.clip(y, -1, 1)))
    world = union(*[Polygon(g).buffer(0) for g in land()["land"]])
    shapely.prepare(world)
    F = gaussian_filter(shapely.contains_xy(world, lon, lat).astype(float), soft)
    F = np.pad(F, 1)
    g = Polygon()
    for ring in sorted((Polygon(p[:, ::-1]) for p in find_contours(F, .5) if len(p) > 12), key=lambda p: -p.area):
        g = g.symmetric_difference(ring.buffer(0))
    step = ax[1]-ax[0]
    g = affinity.affine_transform(g, [step*r, 0, 0, step*r, (ax[0]-step)*r, (ax[0]-step)*r])
    return g.simplify(.0015*r).intersection(ell(0, 0, r*.997))


def cap(m, g, r, h, mat):
    """A flat outline wrapped onto the front of a ball of radius r, raised by h."""
    for p in getattr(g, "geoms", [g]):
        p = Polygon(p.exterior, p.interiors).simplify(.002).intersection(ell(0, 0, r*.998))
        for p in getattr(p, "geoms", [p]):
            if p.is_empty or p.area < 1e-4:
                continue
            v, f = triangulate(p, .05)
            z = np.sqrt(np.maximum(r*r - (v**2).sum(1), 0))
            n = np.c_[v, z]/r
            d = shapely.distance(p.boundary, shapely.points(v))
            up = h*np.sqrt(np.clip(d/(h*1.2), .12, 1))
            top, low = n*(r+up[:, None]), n*(r-h)
            t = v[f]
            a, b = t[:, 1]-t[:, 0], t[:, 2]-t[:, 0]
            flip = a[:, 0]*b[:, 1] - a[:, 1]*b[:, 0] < 0
            f = f.copy()
            f[flip] = f[flip][:, ::-1]
            N, faces = len(v), f.tolist() + (f[:, ::-1]+len(v)).tolist()
            edge = {}
            for q in f:
                for i, j in zip(q, np.roll(q, -1)):
                    edge[(i, j)] = 1
            faces += [(j, i, i+N, j+N) for i, j in edge if (j, i) not in edge]
            me = bpy.data.meshes.new("cap")
            me.from_pydata(np.r_[top, low].tolist(), [], faces)
            me.shade_smooth()
            m._link(me, mat)


def globe(c, lon, lat, r=.9, land=.022):
    m = Model(c)
    m.ball(0, 0, 0, r, tint("#4A8CE4", "#2450A8", "#A4D0FF"))
    cap(m, continents(lon, lat, r), r, land, tint("#7CC24E", "#3E8A34", "#C4EA8C"))
    return m


# ---------------------------------------------------------------- scenery cards

def card(c, *sky, tilt=(-5, 8, 0)):
    """White framed picture with a gradient sky (colours top to bottom). Returns (model, window outline).

    Relief goes inside with relief(m, win, outline, material, layer).
    """
    m = Model(c, 0, 0, 0, tilt, 1)
    win = rbox(-.76, -.76, .76, .76, .05)
    back = m.slab(rbox(-.86, -.86, .86, .86, .08), .06, "white", z=-.1)
    m.print(back, [(gradient(*sky), (-.8, -.8, .8, .8))])
    m.slab(rbox(-.92, -.92, .92, .92, .13).difference(win), .2, "white", z=.02, bevel=.05)
    return m, win


def relief(m, win, g, mat, layer=0, depth=.07, bevel=.02, marks=()):
    """A flat piece of scenery inside a card; higher layers sit in front."""
    g = g.intersection(win.buffer(.02)).buffer(-.004).buffer(.004)
    ob = m.slab(union(*[p for p in getattr(g, "geoms", [g]) if p.area > 2e-4]), depth, mat, z=-.05+layer*.05, bevel=bevel)
    if marks:
        m.print(ob, list(marks))
    return ob


def lit_windows(x0, y0, x1, y1, nx, ny, w=.05, h=.06, on=lambda i, j: True):
    return union(*[rbox(x0+(i+.5)*(x1-x0)/nx-w/2, y0+(j+.5)*(y1-y0)/ny-h/2, x0+(i+.5)*(x1-x0)/nx+w/2, y0+(j+.5)*(y1-y0)/ny+h/2, .008)
                   for i in range(nx) for j in range(ny) if on(i, j)])


# ---------------------------------------------------------------- landscape

def ridge(P, peaks, base, amp=.13):
    """Field of craggy cones: peaks are (x, z, height above base, radius, number of ridges, phase, top radius)."""
    ds = []
    for x, z, H, R_, n, ph, flat in peaks:
        dx, dz, y = P[..., 0]-x, P[..., 2]-z, P[..., 1]-base
        r, a = np.hypot(dx, dz), np.arctan2(dx, dz)
        k = 1 + amp*np.cos(a*n+ph) + amp*.46*np.cos(a*(2*n+1)+ph*2)
        cone = (r - (R_*k*(1-np.clip(y/H, 0, 1))**.85*(1-flat) + R_*flat*(y < H)))*H/math.hypot(H, R_)
        ds.append(np.maximum(cone*.85, y-H))
    d = ds[0]
    for e in ds[1:]:
        d = smin(d, e, .04)
    return smax(d, base-P[..., 1], .04)


def facets(P, peaks, base, k=.025):
    """Field of cut-stone peaks: (x, z, height above base, steepness in degrees, sides, seed)."""
    d = None
    for x, z, H, steep, n, seed in peaks:
        rng = np.random.default_rng(seed)
        e = None
        for i in range(n):
            a = (i + rng.uniform(-.28, .28))*2*math.pi/n + seed
            s = math.radians(steep + rng.uniform(-9, 9))
            off = rng.uniform(0, .05)*H
            v = (P[..., 0]-x)*math.sin(a)*math.sin(s) + (P[..., 1]-base-H)*math.cos(s) + (P[..., 2]-z)*math.cos(a)*math.sin(s) - off
            e = v if e is None else smax(e, v, k)
        d = e if d is None else smin(d, e, .02)
    return smax(d, base-P[..., 1], .04)


def mountain(m, peaks, mat, base=-.8, patches=(), step=.02, box=1.0, field=ridge):
    """Crags with patches of another material: (outline seen from the front, thickness, material). field: ridge or facets."""
    f = lambda P: field(P, peaks, base) - .02
    top = max(base+p[2] for p in peaks) + .1
    lo, hi = (-box, base-.06, -.75), (box, top, .85)
    solid(m, f, lo, hi, mat, step)
    for g, off, k in patches:
        cut = sculpt.slab(g, 4, .02)
        x0, y0, x1, y1 = g.bounds
        solid(m, lambda P: smax(f(P) - off, cut(P), .02), (max(lo[0], x0-.05), max(lo[1], y0-.05), -.3), (min(hi[0], x1+.05), min(hi[1], y1+.05), hi[2]), k, step)


def butte(m, x, z, w, h, mat, y=-.8, talus=.42):
    """Flat-topped desert rock on a skirt of rubble."""
    def f(P):
        X, Y, Z = P[..., 0]-x, P[..., 1]-y, P[..., 2]-z
        cap = roundbox(P, (x, y+h*.55, z), (w/2, h*.45, w*.36), .05) + .009*np.cos(X*24 + x*9)
        skirt = (np.hypot(X, Z*1.25) - (w*.5 + .04 + (h*talus-Y)*.62))*.8
        return smax(smin(cap, smax(skirt, Y-h*talus, .05), .05), -Y, .02)
    r = w/2 + h*talus*.75
    solid(m, f, (x-r, y-.05, z-r*.85), (x+r, y+h+.06, z+r*.85), mat, .02)


def zigzag(x0, x1, y, amp, n, top=2.0):
    """Everything above a jagged line: the lower edge of a snow cap."""
    xs = np.linspace(x0, x1, 2*n+1)
    return poly((x1, top), (x0, top), *[(x, y+(amp if i % 2 else -amp)) for i, x in enumerate(xs)], r=.015)


def bush(m, x, y, z, r, mat=LEAF):
    solid(m, lambda P: melt([ellipsoid(P, (x+a*r, y+b*r, z+e*r), (q*r,)*3) for a, b, e, q in ((0, .2, 0, .8), (-.7, -.1, .1, .6), (.7, -.1, .1, .6), (-.2, -.2, .5, .6), (.35, .5, .2, .55))], .2*r),
          (x-1.5*r, y-1.0*r, z-1.1*r), (x+1.5*r, y+1.3*r, z+1.3*r), mat, max(.016, r/11))


def tree(m, x, y, z, s=1.0, mat=LEAF):
    """Broad-leaved tree standing at (x, y), 1.5 s tall."""
    m.tube([(x, y, z), (x+.02*s, y+.4*s, z), (x, y+.8*s, z)], [.12*s, .085*s, .08*s], BARK)
    m.tube([(x, y+.45*s, z), (x-.22*s, y+.75*s, z)], .05*s, BARK)
    bush(m, x, y+.98*s, z, .46*s, mat)


def pine(m, x, y, z, s=1.0, mat=PINE, tiers=4):
    """Fir tree standing at (x, y), 1.5 s tall."""
    m.lathe([(.09*s, 0), (.08*s, .4*s)], BARK, (x, y, z))
    for i in range(tiers):
        t = i/(tiers-1)
        r, y0, h = (.46-.26*t)*s, y+(.26+.29*i)*s, (.5-.08*t)*s
        a = np.linspace(0, 2*math.pi, 64, endpoint=False)
        P = [[((q*(1+.09*math.cos(9*u+i)*k))*math.sin(u), y0+v - .05*s*math.cos(9*u+i)*k, (q*(1+.09*math.cos(9*u+i)*k))*math.cos(u)) for u in a]
             for q, v, k in ((.01, .06*s, 0), (r*.92, .03*s, 1), (r, .03*s, 1), (r*.93, .08*s, .8), (r*.5, h*.55, .3), (.012, h, 0))]
        ob = surface(m, P, mat, closed=True)
        ob.location = (x, 0, z)


def palm(m, x, y, z, s=1.0, lean=.12, fronds=8, spin=.2):
    """Palm tree standing at (x, y), about 1.5 s tall."""
    top = np.array((x+lean*s, y+1.0*s, z))
    p = spline([(x, y), (x+lean*.25*s, y+.5*s), (top[0], top[1])], n=8)
    m.tube([(a, b, z) for a, b in p], list(np.linspace(.095*s, .06*s, len(p))), BARK)
    for i in range(2, len(p)-1, 3):
        m.ring(p[i][0], p[i][1], z, np.linspace(.09*s, .06*s, len(p))[i], .02*s, WOOD, (0, 0, -8))
    for i in range(3):
        a = i*2.1+.6
        m.ball(top[0]+.08*s*math.sin(a), top[1]-.07*s, top[2]+.09*s*math.cos(a), .062*s, BARK)
    for i in range(fronds):
        a = spin + i*2*math.pi/fronds
        rise = .3 if i % 2 else .12
        t = np.linspace(0, 1, 16)
        L = .72*s
        cx, cy = L*t, L*(rise*2.2*t - (rise+.55)*1.35*t**2.2)
        w = .135*s*np.sin(np.pi*np.clip(t, .02, .985)**.7)*(1 + .16*np.cos(t*34))
        P = []
        for u in (-1, -.5, 0, .5, 1):
            X = cx*math.cos(a) - u*w*math.sin(a)
            Z = cx*math.sin(a) + u*w*math.cos(a)
            P.append(np.c_[top[0]+X, top[1]+cy-np.abs(u)*w*.45, top[2]+Z])
        surface(m, P, LEAF, thick=.028*s)


def cactus(m, x, y, z, s=1.0):
    k = "green"
    m.tube([(x, y, z), (x, y+.9*s, z)], .12*s, k)
    m.tube([(x, y+.35*s, z), (x-.26*s, y+.38*s, z), (x-.28*s, y+.68*s, z)], .08*s, k)
    m.tube([(x, y+.25*s, z), (x+.25*s, y+.28*s, z), (x+.27*s, y+.52*s, z)], .08*s, k)


def island(m, y=-.62, rx=.72, sea=True):
    """Dome of sand in a round of sea."""
    if sea:
        m.lathe([(.01, -.1), (.86, -.1), (.93, -.03), (.9, .04), (.01, .05)], SEA, (0, y-.08, 0), bevel=.02, smooth=60)
        m.lathe([(rx, .03), (rx+.1, .05), (rx+.1, .07), (rx, .09)], "white", (0, y-.09, 0), bevel=.01, smooth=60)
    t = np.linspace(math.pi/2, 0, 20)
    m.lathe([(.01, -.04)] + [(rx*1.06*math.cos(a)+.002, -.04+.26*math.sin(a)) for a in t[::-1]], SAND, (0, y, 0), bevel=0, smooth=60)


def tent(m, x=0, y=-.8, z=0, s=1.0, mat="orange", flap="cream"):
    """Ridge tent opening towards +z."""
    W, H, D = .82*s, 1.35*s, 1.3*s
    tri = poly((x-W, y), (x+W, y), (x+.05*s, y+H), (x-.05*s, y+H), r=.03*s)
    m.slab(tri, D, mat, z=z, bevel=.03)
    m.slab(poly((x-.36*s, y+.01), (x+.36*s, y+.01), (x, y+H*.86), r=.01), .04, tint("#6E3A2C"), z=z+D/2+.005, bevel=.01)
    for q in (-1, 1):
        m.slab(poly((x+q*.15*s, y+.01), (x+q*.46*s, y+.01), (x+q*.02*s, y+H*.9), r=.02*s), .06*s, flap, z=z+D/2+.03, bevel=.02)
        m.tube([(x+q*W*.98, y+.04, z+D/2), (x+q*W*1.12, y-.02, z+D/2+.12*s)], .022*s, BARK)
    m.tube([(x, y+H, z-D/2), (x, y+H, z+D/2+.04)], .04*s, mat)


# ---------------------------------------------------------------- buildings

TOWN = view(9, -20)             # usual pose of a building: front lit, right side and roof just visible


def window(m, x, y, z, w, h, frame="white", pane=PANE, cross=True, arch=False, rot=(0, 0, 0)):
    m.box(x, y, z, w+.07, h+.07, .05, frame, .015, rot)
    if arch:
        m.lathe([(.01, -.025), (w/2+.035, -.025), (w/2+.035, .025), (.01, .025)], frame, (x, y+h/2, z), (90, 0, 0), bevel=.01, n=32)
        m.lathe([(.01, -.025), (w/2, -.025), (w/2, .035), (.01, .035)], pane, (x, y+h/2, z), (90, 0, 0), bevel=.005, n=32)
    m.box(x, y, z+.012, w, h, .05, pane, .01, rot)
    if cross:
        m.box(x, y, z+.03, .025, h, .03, frame, .005, rot)
        m.box(x, y, z+.03, w, .025, .03, frame, .005, rot)


def door(m, x, y, z, w, h, mat=WOOD, frame="white", knob=True, arch=False):
    """Door standing on y."""
    if arch:
        g = union(rbox(x-w/2, y, x+w/2, y+h-w/2, .005), ell(x, y+h-w/2, w/2))
        m.slab(g.buffer(.035).intersection(rbox(-9, y, 9, 9, .001)), .05, frame, z=z, bevel=.015)
        m.slab(g, .06, mat, z=z+.012, bevel=.015)
        return
    m.box(x, y+h/2+.015, z, w+.08, h+.03, .05, frame, .012)
    m.box(x, y+h/2, z+.012, w, h, .05, mat, .012)
    if knob:
        m.ball(x+w*.3, y+h*.45, z+.05, .025, "gold")


def glass_doors(m, x, y, z, w, h, frame=SLATE, awning=None):
    m.box(x, y+h/2, z, w+.06, h+.04, .06, frame, .012)
    for q in (-1, 1):
        m.box(x+q*w/4, y+h/2, z+.015, w/2-.03, h-.04, .06, PANE, .008)
    if awning:
        m.box(x, y+h+.06, z+.09, w+.2, .1, .26, awning, .025)


def windows(m, x0, x1, y0, y1, z, nx, ny, mat=PANE, fw=.62, fh=.62, skip=lambda i, j: False):
    """Grid of plain panes on a wall at depth z."""
    dx, dy = (x1-x0)/nx, (y1-y0)/ny
    for i in range(nx):
        for j in range(ny):
            if not skip(i, j):
                m.box(x0+(i+.5)*dx, y0+(j+.5)*dy, z, dx*fw, dy*fh, .035, mat, .008)


def block(m, x0, x1, y0, y1, d, mat, cap=None, z=0, bevel=.03, lip=.05, h=.09):
    """Plain box building with an optional roof ledge. Returns the depth of its front."""
    m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, d, mat, bevel)
    if cap:
        m.box((x0+x1)/2, y1+h/2-.02, z, x1-x0+2*lip, h, d+2*lip, cap, .025)
    return z+d/2


def gable(m, x, y, z, w, h, d, rise, wall=WALL, roof=ROOF, over=.09, thick=.09):
    """House body with its gable to the front, standing on y. Returns the depth of its front."""
    g = poly((x-w/2, y), (x+w/2, y), (x+w/2, y+h), (x, y+h+rise), (x-w/2, y+h))
    m.slab(g, d, wall, z=z, bevel=.015)
    a = math.degrees(math.atan2(rise, w/2))
    L = math.hypot(rise, w/2) + over*1.4
    for q in (-1, 1):
        cx, cy = x+q*(w/2+over*1.4*math.cos(math.radians(a)))/2, y+h+rise-(rise+over*1.4*math.sin(math.radians(a)))/2 + thick*.55
        m.box(cx, cy, z, L+thick*.5, thick, d+2*over, roof, .02, (0, 0, -q*a))
    return z+d/2


def chimney(m, x, y, z, h=.34, mat=BRICK, w=.18):
    m.box(x, y+h/2, z, w, h, w, mat, .015)
    m.box(x, y+h, z, w+.05, .07, w+.05, mat, .015)


def cottage(m, x=0, y=-.8, z=0, s=1.0, wall=WALL, roof=ROOF, dr=WOOD, chim=True):
    """The little house: door left, window right."""
    f = gable(m, x, y, z, 1.4*s, .8*s, 1.0*s, .58*s, wall, roof, .1*s, .1*s)
    if chim:
        chimney(m, x-.42*s, y+1.02*s, z-.05*s, .42*s, BRICK, .22*s)
    door(m, x-.32*s, y, f, .34*s, .62*s, dr)
    window(m, x+.3*s, y+.42*s, f, .42*s, .36*s)
    return f


def column(m, x, y0, y1, z, r=.08, mat=STONE):
    m.lathe([(r*.98, y0+.05), (r*.82, y1-.06)], mat, (x, 0, z), bevel=0)
    for a, b in ((y0, y0+.07), (y1-.08, y1)):
        m.box(x, (a+b)/2, z, r*2.5, b-a, r*2.5, mat, .012)


def pediment(m, x, y, z, w, h, d, mat=STONE, inner=None):
    m.slab(poly((x-w/2, y), (x+w/2, y), (x, y+h), r=.015), d, mat, z=z, bevel=.02)
    if inner:
        m.slab(poly((x-w*.36, y+h*.14), (x+w*.36, y+h*.14), (x, y+h*.8), r=.01), .03, inner, z=z+d/2+.005, bevel=.008)


def pagoda_roof(m, x, y, z, w, h, mat, mid=.5):
    """Square hipped roof with swept-up eaves, w wide at the eaves."""
    r = w/math.sqrt(2)
    m.lathe([(.01, y-.02), (r*.98, y+.03), (r*1.02, y+.07), (r*.78, y+h*.3), (r*mid*1.05, y+h*.62), (r*mid*.8, y+h), (.01, y+h)], mat, (x, 0, z), (0, 45, 0), bevel=.012, n=4, smooth=20)


def pennant(m, x, y, z=0, s=1.0, mat="red", pole="steel"):
    m.tube([(x, y, z), (x, y+.3*s, z)], .016*s+.004, pole)
    m.slab(poly((x+.01, y+.3*s), (x+.26*s, y+.22*s), (x+.01, y+.13*s), r=.008), .03, mat, z=z, bevel=.01)
