"""Parts for the pictures about driving: cars from every side, small signs that go with them, gauges, waves, steering wheels. No names are registered here."""
import bpy

from emojikit.figure import _regroup
from emojikit.places import view
from emojikit.vehicles import CHARCOAL, LAMP, shell, tumble, wheel

from .kit import *

PANE = tint("#D2ECFB", "#84B4DE", "#FBFEFF")          # pale windows: they show on every body colour
TILT = (-8, 12, 0)                       # pose of free-standing flat signs
BLUE = tint("#5794E6")
COLORS = {"car": BLUE, "suv": "green", "pickup": "orange", "convertible": "red"}


# ---------------------------------------------------------------- small signs

def flatly(c, marks, z=0.0, depth=.2, x=0, y=0, s=1.0, bevel=.06, tilt=TILT):
    """Free-standing flat signs at depth z: (outline, colour) pairs."""
    m = Model(c, x, y, z, tilt, s)
    for g, k in marks:
        m.slab(g, depth, paint(k) if k[:4] != "tint" else k, bevel=min(bevel, depth*.4))
    return m


def rimmed(c, g, color, x=0, y=0, s=1.0, z=.7, rim=.075, depth=.16):
    """A sign with a white edge, to lie across something else."""
    m = Model(c, x, y, z, (-6, 9, 0), s)
    m.slab(g.buffer(rim), depth, "white", bevel=.05)
    m.slab(g, depth, paint(color), z=depth*.5, bevel=.05)
    return m


def bang(c, x, y, s=.6, color="red", z=.7):
    rimmed(c, BANG, color, x, y, s, z, .1/max(s, .5)*.6)


def tall_bang(h=1.0, w=.13):
    """A slim exclamation mark, h high."""
    return union(poly((-w, h/2), (w, h/2), (w*.6, -h/2+w*3), (-w*.6, -h/2+w*3), r=w*.5), ell(0, -h/2+w, w))


def beside(c, x=.8, h=1.5, w=.15, color="red", y=0):
    """Exclamation mark standing to the right of a subject."""
    flatly(c, [(moved(tall_bang(h, w), x, y), color)], .2)


def off(c, y=-.7, h=.4, color="red"):
    flatly(c, [(text("OFF", 0, y, h, 1.3), color)], .3)


def tri(a, x=0, y=0, s=.3):
    """Triangle pointing to a degrees, centred."""
    return moved(rotated(poly((-.42, .62), (-.42, -.62), (.62, 0), r=.08), a), x, y, s)


def waves(x, y, a, radii, spread=34, w=.09):
    """Radio waves around (x, y) opening towards a degrees."""
    return union(*[stroke(arc(x, y, r, r, a-spread, a+spread), w) for r in radii])


def wavy(x, y0, y1, w=.08, amp=.05, turns=1.0):
    t = np.linspace(0, 1, 30)
    return stroke(np.c_[x+amp*np.sin(t*2*math.pi*turns), y0+(y1-y0)*t], w)


def heat(xs, y0, y1, w=.08, amp=.05, head=0.0):
    """Waves of heat rising; head adds arrow tips of that size."""
    g = union(*[wavy(x, y0, y1, w, amp) for x in xs])
    if head:
        g = union(g, *[Polygon([(x-head*.7, y1-.02), (x+head*.7, y1-.02), (x, y1+head)]).buffer(.012) for x in xs])
    return g


def water(x0, x1, y, w=.1, amp=.05, n=2.5, phase=0.0):
    """A wavy water line."""
    t = np.linspace(0, 1, 60)
    return stroke(np.c_[x0+(x1-x0)*t, y+amp*np.cos(t*2*math.pi*n+phase)], w)


def fluid(form, y, amp=.05, n=2.0):
    """The part of an outline below a wavy surface at height y."""
    x0, y0, x1, _ = form.bounds
    t = np.linspace(x0-.1, x1+.1, 80)
    return form.intersection(Polygon([(x0-.1, y0-.1), *np.c_[t, y+amp*np.sin((t-x0)/(x1-x0)*2*math.pi*n)], (x1+.1, y0-.1)]))


def grouped(c, fn, rot=0, x=0, y=0, s=1.0, turned=False):
    """Run fn(c), then turn everything it drew by rot degrees in the picture and move it; turned makes it face the other way."""
    old = set(c.col.objects)
    fn(c)

    def fix(root):
        root.rotation_euler = (0, 0, math.radians(rot))
        root.location, root.scale = (x, y, 0), (-s if turned else s, s, s)
    _regroup(c, old, fix)


def burst_mark(c, x, y, s=.4, z=.4):
    """Collision: a jagged star."""
    a = np.random.RandomState(3)
    pts = lambda R_, r: Polygon([((R_*a.uniform(.86, 1.08) if i % 2 == 0 else r)*np.array([math.cos(t), math.sin(t)])) for i, t in enumerate(np.linspace(0, math.tau, 20, endpoint=False)+.2)])
    m = Model(c, x, y, z, TILT, s)
    m.slab(pts(1, .56), .24, paint("red"), bevel=.06)
    m.slab(pts(.6, .34), .24, paint("yellow"), z=.1, bevel=.06)


# ---------------------------------------------------------------- cars from the side, facing left

LOW = {"car": [(-.94, -.44), (-.96, -.12), (-.86, .05), (-.44, .16), (.62, .22), (.9, .17), (.96, .02), (.95, -.44)],
       "convertible": [(-.94, -.44), (-.96, -.12), (-.86, .05), (-.44, .16), (.3, .2), (.88, .24), (.97, .06), (.95, -.44)],
       "suv": [(-.94, -.4), (-.96, -.05), (-.88, .16), (-.5, .24), (.9, .26), (.95, .1), (.95, -.4)],
       "pickup": [(-.94, -.4), (-.96, -.05), (-.88, .13), (-.52, .22), (.92, .24), (.95, .14), (.95, -.4)]}
TOP = {"car": [(-.52, .1), (-.2, .58), (.04, .68), (.34, .66), (.56, .54), (.82, .12)],
       "suv": [(-.58, .18), (-.36, .68), (-.2, .76), (.72, .76), (.84, .68), (.92, .18)],
       "pickup": [(-.6, .14), (-.32, .68), (-.16, .75), (.14, .75), (.22, .68), (.26, .14)]}
SPLIT = {"car": .2, "suv": .18}
TOWARDS = view(8, 19)
WIDE = .84


def flank(kind, y=0.0):
    """Depth of a car's side at height y in its own coordinates."""
    return WIDE/2*float(tumble(np.array(0.0), np.array(y)))


def side(c, kind="car", x=0, y=0, s=.9, hood=False, trunk=False, clip=None, wheels=(-.54, .56), roll=0, z=0.0, color=None):
    """A car facing left; clip=(x0, x1) keeps only that stretch of it. Returns its Gear for marks: its flank is at z = flank(kind, y)."""
    m = Gear(c, x, y, z, view(8, 19, roll) if roll else TOWARDS, s)
    k = color or COLORS[kind]
    r, wy = .27, -.46
    keep = rbox(*[v for v in ((clip or (-3, 3))[0], -3, (clip or (-3, 3))[1], 3)], .001)
    cut = lambda g: g.intersection(keep)
    def put_(g, *a, **kw):
        g = cut(g)
        for p in getattr(g, "geoms", [g]):
            if p.area > .001:
                shell(m, p, *a, **kw)
    arches = union(*[ell(a, wy, r+.055) for a in wheels])
    low = poly(*LOW[kind], r=.08)
    if hood:
        low = low.difference(poly((-1.1, .0), (-.84, -.02), (-.52, .06), (-.5, .5), (-1.1, .5)))
        put_(rbox(-.8, -.14, -.54, .1, .04), WIDE*.6, "steel", None, .04)
        put_(stroke([(-.47, .2), (-.9, .68)], .085), WIDE*.86, k, tumble, .04)
    if kind == "convertible":
        put_(union(low).difference(arches), WIDE, k, tumble, .09)
        put_(poly((-.24, .22), (.5, .24), (.44, .1), (-.2, .1)), WIDE*.72, CHARCOAL, None, .02)
        for a in (.06, .42):
            put_(poly((a-.02, .1), (a+.14, .1), (a+.2, .5), (a+.06, .52), r=.05), WIDE*.62, "cream", None, .05)
        put_(stroke([(-.42, .16), (-.12, .56)], .06), WIDE*.8, "white", None, .025)
    else:
        top = poly(*TOP[kind], r=.07)
        if trunk:
            top = top.difference(poly((.98, .8), (.62, .74), (.7, .2), (.98, .1)) if kind == "suv" else poly((.98, .7), (.52, .6), (.62, .18), (.98, .1)))
        if kind == "pickup":
            low = low.difference(poly((.34, .14), (.86, .14), (.86, .5), (.34, .5)))
        body = union(low, top).buffer(.04).buffer(-.04).difference(arches) if kind != "pickup" else union(low, top).difference(arches)
        put_(body, WIDE, k, tumble, .08)
        glass = top.buffer(-.1).intersection(rbox(-2, .2 if kind == "car" else .28, 2, 2, .001)).buffer(-.02).buffer(.02)
        if kind in SPLIT:
            glass = glass.difference(rbox(SPLIT[kind]-.04, -1, SPLIT[kind]+.04, 1, .001)).buffer(-.025).buffer(.025)
        put_(glass, WIDE+.014, PANE, tumble, .02)
        (ax, ay), (bx, by) = TOP[kind][0], TOP[kind][1]
        at = lambda t: (ax+(bx-ax)*t, ay+(by-ay)*t)
        put_(stroke([at(.3), at(.86)], .07), WIDE*.82, PANE, tumble, .03)
        if trunk:
            a, b = ((.66, .72), (1.04, .92)) if kind == "suv" else ((.5, .58), (.98, .8))
            put_(stroke([a, b], .09), WIDE*.86, k, tumble, .04)
    put_(rbox(-.7, -.42, .72, -.2, .02), WIDE-.2, CHARCOAL, None, .03, .03)
    inside = lambda a: clip is None or clip[0] < a < clip[1]
    for q in (-1, 1):
        if inside(-.9):
            m.ball(-.9, .0, q*WIDE*.33, (.1, .1, .09), LAMP)
        if inside(.93):
            m.ball(.935, .06, q*WIDE*.4, (.075, .075, .07), "red" if k != "red" else "flame")
    put_(rbox(-1.0, -.38, -.86, -.26, .05), WIDE*.86, "steel", tumble, .05)
    put_(rbox(.86, -.38, 1.0, -.26, .05), WIDE*.86, "steel", tumble, .05)
    for a in wheels:
        if inside(a):
            for q in (-1, 1):
                wheel(m, a, wy, q*(WIDE/2-.1), r, .2, "steel", rot=(90 if q > 0 else -90, 0, 0))
    return m


def on_flank(m, g, color="white", under="blue", y=0.0, depth=.09):
    """Raised mark on the side of a car."""
    m.slab(g, depth, white_on(under) if color == "white" else paint(color), z=WIDE/2+.02 if y == 0 else flank("", y)+.03, bevel=.03)


# ---------------------------------------------------------------- cars from the front and from behind

def front(c, color=BLUE, x=0, y=0, s=1.0, z=0.0):
    from emojikit.vehicles import car_front
    keep, c.depth = c.depth, c.depth+z
    with c.at(x, y, s):
        car_front(c, color)
    c.depth = keep


def rear(c, x=0, y=0, s=1.0, color=BLUE, z=0.0, tilt=(9, 0, 0)):
    """A car from behind: big rear window, red lamps, number plate."""
    m = Gear(c, x, y, z, tilt, .95*s)
    for q in (-1, 1):
        m.box(q*.66, -.6, .2, .32, .44, .5, CHARCOAL, .07)
        m.ball(q*.93, .24, -.1, (.1, .085, .08), color)
    top = poly((-.54, .76), (.54, .76), (.78, .06), (-.78, .06), r=.15)
    m.slab(top, .8, color, z=-.2, bevel=.12)
    m.slab(top.buffer(-.12).intersection(rbox(-1, .2, 1, 1, .01)).buffer(-.05).buffer(.05), .1, PANE, z=.19, bevel=.03)
    m.slab(poly((-.88, -.48), (-.94, -.04), (-.8, .16), (.8, .16), (.94, -.04), (.88, -.48), r=.13), .8, color, z=.1, bevel=.14)
    m.slab(rbox(-.94, -.52, .94, -.34, .08), .2, "steel", z=.48, bevel=.07)
    m.slab(rbox(-.26, -.24, .26, .0, .04), .05, "white", z=.51, bevel=.02)
    for q in (-1, 1):
        m.slab(rbox(q*.67-.16, -.17, q*.67+.16, .05, .07), .12, "red", z=.5, bevel=.05)
    return m


# ---------------------------------------------------------------- cars from above, driving up

def above(c, x=0, y=0, s=1.0, doors=(), sliding=(), color=BLUE, z=0.0, clip=None, rot=0, tilt=(-7, 11)):
    """Seen from above, driving to the top of the picture. doors: pairs like ("front", "left"). clip: keep the part between two heights."""
    m = Gear(c, x, y, z, (*tilt, rot), s)
    keep = rbox(-3, (clip or (-3, 3))[0], 3, (clip or (-3, 3))[1], .001)

    def lay(g, *a, **k):
        g = g.intersection(keep)
        if not g.is_empty:
            m.slab(g, *a, **k)
    inside = lambda v: clip is None or clip[0] < v < clip[1]
    body = poly((-.36, .93), (.36, .93), (.47, .7), (.48, -.74), (.4, -.93), (-.4, -.93), (-.48, -.74), (-.47, .7), r=.12)
    for q in (-1, 1):
        for v in (.52, -.55):
            if inside(v):
                m.box(q*.44, v, -.06, .16, .34, .2, CHARCOAL, .05)
        if inside(.3) and ("front", "left" if q < 0 else "right") not in doors:
            lay(rotated(rbox(q*.54-.09, .23, q*.54+.09, .33, .04), q*-12, (q*.5, .28)), .1, color, z=.05, bevel=.04)
        if inside(.8):
            m.ball(q*.3, .86, .08, (.1, .08, .07), LAMP)
        if inside(-.8):
            m.ball(q*.32, -.88, .08, (.1, .06, .07), "red")
    lay(body, .3, color, bevel=.11)
    lay(poly((-.4, .42), (-.2, .47), (.2, .47), (.4, .42), (.34, -.6), (-.34, -.6), r=.09), .16, color, z=.19, bevel=.07)
    lay(poly((-.35, .4), (-.18, .44), (.18, .44), (.35, .4), (.28, .14), (-.28, .14), r=.04), .06, PANE, z=.27, bevel=.025)
    lay(poly((-.28, -.34), (.28, -.34), (.31, -.56), (-.31, -.56), r=.04), .06, PANE, z=.27, bevel=.025)
    for q in (-1, 1):
        for a, b in ((.1, -.08), (-.14, -.32)):
            lay(poly((q*.37, a), (q*.32, a-.02), (q*.31, b+.02), (q*.36, b), r=.01), .05, PANE, z=.245, bevel=.015)
    for end, hand in doors:
        q, v = (-1 if hand == "left" else 1), (.24 if end == "front" else -.2)
        g = stroke([(q*.47, v), (q*.47+q*.33, v-.36)], .12)
        m.slab(g, .22, paint("red"), z=.07, bevel=.05)
    for hand in sliding:
        q = -1 if hand == "left" else 1
        m.slab(rbox(q*.72-.07, -.5, q*.72+.07, .1, .05), .24, paint("red"), z=.07, bevel=.05)
        for v in (-.36, -.04):
            m.slab(rbox(*sorted((q*.45, q*.7))[:1], v-.03, sorted((q*.45, q*.7))[1], v+.03, .02), .08, "steel", z=.02, bevel=.02)
    return m


# ---------------------------------------------------------------- roads

def edge(q, x0=.5, x1=.9, y0=.55, y1=-.86, w0=.1, w1=.24, dashed=False, n=3):
    """One edge of a road running away from the viewer: q = -1 left, 1 right."""
    at = lambda t: (q*(x0+(x1-x0)*t), y0+(y1-y0)*t, w0+(w1-w0)*t)
    parts = []
    spans = [(i/n + .0, i/n + .62/n) for i in range(n)] if dashed else [(0, 1)]
    if dashed:
        k = 1/spans[-1][1]
        spans = [(a*k, b*k) for a, b in spans]
    for a, b in spans:
        (xa, ya, wa), (xb, yb, wb) = at(a), at(b)
        parts.append(poly((xa-wa/2, ya), (xa+wa/2, ya), (xb+wb/2, yb), (xb-wb/2, yb), r=.02))
    return union(*parts)


# ---------------------------------------------------------------- gauges and wheels

def gauge(c, q=.33, x=0, y=0, s=1.0, z=0.0, ticks=True, needle=True, color="slate", face=True, a0=225, a1=-45, w=.17):
    """Dial open at the bottom. q: where the needle points, from 0 to 1."""
    m = Model(c, x, y, z, (-7, 9, 0), s)
    if face:
        m.slab(ell(0, 0, .84), .14, "white", bevel=.04)
    m.slab(stroke(arc(0, 0, .84, .84, a0, a1, 50), w), .28, paint(color), bevel=.07)
    p = lambda a, r: (r*math.cos(math.radians(a)), r*math.sin(math.radians(a)))
    if ticks:
        m.slab(union(*[stroke([p(a, .52), p(a, .66)], .085) for a in np.linspace(a0-20, a1+20, 6)]), .1, paint(color), z=.09, bevel=.03)
    if needle:
        a = a0+(a1-a0)*q
        n = np.array(p(a+90, 1))
        e = np.array(p(a, 1))
        m.slab(Polygon([-.2*e+.09*n, .6*e+.03*n, .6*e-.03*n, -.2*e-.09*n]).buffer(.02), .1, paint("red"), z=.16, bevel=.03)
        m.slab(ell(0, 0, .15), .12, paint("dark"), z=.2, bevel=.04)
    return m


RIM = tint("#4A5072", "#262B48", "#7C84AC")


def steering(c, x=0, y=0, s=1.0, z=0.0, rot=0, color=RIM):
    m = Gear(c, x, y, z, (-6, 9, rot), s)
    m.ring(0, 0, 0, .78, .13, color, (90, 0, 0))
    m.slab(union(poly((-.72, .14), (.72, .14), (.7, -.1), (.26, -.16), (.14, -.74), (-.14, -.74), (-.26, -.16), (-.7, -.1), r=.06), ell(0, 0, .3)), .16, color, bevel=.06)
    m.slab(ell(0, 0, .2), .1, paint("blue"), z=.09, bevel=.04)
    return m


def lock(c, x=.54, y=-.5, s=.4, z=.8, open=False, mat="gold"):
    m = Gear(c, x, y, z, (4, -12, 0), 1)
    padlock(m, 0, 0, 0, s, mat, open)
    return m


def car_key(c, x=0, y=0, s=.6, rot=90, z=.5):
    m = Gear(c, x, y, z, (-6, 9, 0), 1)
    key_(m, 0, 0, 0, s, "gold", rot)
    return m
