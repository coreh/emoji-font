"""Families of plain geometry: half-filled shapes, panels with parts marked, grids, stacks, dashed outlines, dice, batteries, dials, moon phases."""
from . import HEX, OCT, SHIELD, SKY, color_of, family, flat, resolve, symbol, when
from .kit import *
from .kit import MODE, SWAP

PENT = Polygon([(math.cos(a), math.sin(a)) for a in np.radians(np.arange(90, 450, 72))])
FORMS = {"circle": disc(.9), "square": rbox(-.86, -.86, .86, .86, .2), "app": rbox(-.86, -.86, .86, .86, .36), "squareshape": rbox(-.86, -.86, .86, .86, .06),
         "rectangle": rbox(-.94, -.68, .94, .68, .16), "rectangle.portrait": rbox(-.7, -.96, .7, .96, .16),
         "capsule": rbox(-.95, -.5, .95, .5, .5), "capsule.portrait": rbox(-.52, -1, .52, 1, .52), "oval": ell(0, 0, .94, .66), "oval.portrait": ell(0, 0, .68, .98),
         "triangle": poly((0, .92), (1.0, -.8), (-1.0, -.8), r=.12), "diamond": rotated(rbox(-.68, -.68, .68, .68, .12), 45),
         "hexagon": HEX.buffer(-.12).buffer(.1), "octagon": OCT.buffer(-.12).buffer(.1), "pentagon": PENT.buffer(-.12).buffer(.1), "shield": SHIELD,
         "rhombus": poly((0, .98), (.72, 0), (0, -.98), (-.72, 0), r=.1), "seal": union(*[rotated(rbox(-.68, -.68, .68, .68, .12), a) for a in (0, 30, 60)]),
         "righttriangle": poly((-.86, .92), (.92, -.82), (-.86, -.82), r=.1), "trapezoid": poly((-.5, .6), (.5, .6), (.94, -.6), (-.94, -.6), r=.08)}
FORM = "|".join(re.escape(k) for k in sorted(FORMS, key=len, reverse=True))

for _k in FORMS:
    symbol(_k)(lambda c, g=FORMS[_k]: glyph(c, g, "blue"))


# ---------------------------------------------------------------- parts of a shape

SIDE = {"left": (-1, -1, 0, 1), "right": (0, -1, 1, 1), "top": (-1, 0, 1, 1), "bottom": (-1, -1, 1, 0)}
SIDE["leading"], SIDE["trailing"] = SIDE["left"], SIDE["right"]
THIRD = {"left": (-1, -1, -.3, 1), "right": (.3, -1, 1, 1), "top": (-1, .3, 1, 1), "bottom": (-1, -1, 1, -.3), "middle": (-1, -.3, 1, .3)}
THIRD["leading"], THIRD["trailing"] = THIRD["left"], THIRD["right"]
PART = r"(?:(?:left|right|top|bottom|leading|trailing)half|(?:left|right|top|bottom|leading|trailing|middle)third|(?:top|bottom)(?:left|right|leading|trailing)|center)"


def box_of(part, among=()):
    """Where a part lies in the square -1 .. 1; among names the parts it shares the shape with."""
    if part == "center":
        return -.5, -.5, .5, .5
    if m := re.fullmatch(r"(\w+?)(half|third)", part):
        if m[1] == "middle" and any(p.startswith(("left", "leading")) for p in among):
            return -.3, -1, .3, 1
        return (SIDE if m[2] == "half" else THIRD)[m[1]]
    v, h = re.fullmatch(r"(top|bottom)(\w+)", part).groups()
    a, b = SIDE[v], SIDE[h]
    return b[0], a[1], b[2], a[3]


def region(form, parts, gap=0.0):
    """The parts of an outline, cut along its bounding box, with gaps between neighbours."""
    x0, y0, x1, y1 = form.bounds
    out = []
    for p in parts:
        a, b, c, d = box_of(p, parts)
        cx, cy, w, h = (x0+x1)/2, (y0+y1)/2, (x1-x0)/2, (y1-y0)/2
        g = [cx+a*w + (gap if a > -1 else -1), cy+b*h + (gap if b > -1 else -1), cx+c*w - (gap if c < 1 else -1), cy+d*h - (gap if d < 1 else -1)]
        out.append(form.intersection(shbox(*g)))
    return out


def shbox(x0, y0, x1, y1):
    return Polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)])


def pane(c, form, marks=(), color="slate", tilt=(-7, 9, 0), s=1.05, border=.12, face="white"):
    """A framed white panel with coloured parts raised on it: marks are (outline, colour)."""
    m = Model(c, 0, 0, 0, tilt, s)
    if MODE[0] == "fill" and face == "white":
        m.slab(form, .26, paint("blue" if color == "grey" else color), bevel=.06)
        for g, k in marks:
            m.slab(g, .1, paint(SWAP.get(k, k)), z=.12, bevel=.035)
        return m
    m.slab(form.difference(form.buffer(-border)), .26, paint(color), bevel=.06)
    m.slab(form.buffer(-border*.6), .16, face, bevel=.02)
    for g, k in marks:
        m.slab(g, .1, paint(k), z=.1, bevel=.035)
    return m


def soft(g, r=.04):
    return g.buffer(-r).buffer(r)


@family(rf"({FORM})\.({PART})\.(?:inset|inset\.filled)(?:\.arrow\.(left|right|leading|trailing))?")
def inset_part(c, m):
    f = FORMS[m[1]]
    inner = f.buffer(-.235)
    marks = [(soft(g), "blue") for g in region(inner, [m[2]], .045)]
    pane(c, f, marks)
    if m[3]:
        a = {"left": 180, "leading": 180}.get(m[3], 0)
        g = marks[0][0].bounds
        Model(c, 0, 0, 0, (-7, 9, 0), 1.05).slab(moved(rotated(RIGHT, a), (g[0]+g[2])/2, 0, .42), .07, "white", z=.2, bevel=.02)


@family(rf"inset\.filled\.({PART}(?:\.{PART})*)(?:\.arrow\.(left|right|leading|trailing))?\.({FORM})")
def inset_parts(c, m):
    parts = m[1].split(".")
    f = FORMS[m[3]]
    marks = [(soft(g), "blue") for g in region(f.buffer(-.235), parts, .045)]
    pane(c, f, marks)
    if m[2]:
        g = marks[0][0].bounds
        Model(c, 0, 0, 0, (-7, 9, 0), 1.05).slab(moved(rotated(RIGHT, 180 if m[2][0] == "l" else 0), (g[0]+g[2])/2, 0, .42), .07, "white", z=.2, bevel=.02)


@family(rf"(?:inset\.filled\.({FORM})|({FORM})\.inset\.filled)")
def inset_whole(c, m):
    f = FORMS[m[1] or m[2]]
    pane(c, f, [(f.buffer(-.24), "blue")])


@family(rf"({FORM})\.({PART})(\.filled)?(\.inverse)?")
def half(c, m):
    f = FORMS[m[1]]
    if not m[3]:                                             # only that half of the shape exists
        ghost = f.difference(f.buffer(-.1))
        glyph(c, [(region(f, [m[2]], .0)[0], "blue"), (ghost.difference(region(f, [m[2]], -.02)[0]), "grey")])
        return
    a = region(f.buffer(-.1), [m[2]], .0)[0]
    if m[4]:
        a = f.buffer(-.1).difference(a)
    pane(c, f, [(a, "blue")], "blue")


# ---------------------------------------------------------------- dashes and dots

def dashes(form, n=16, w=.13, duty=.6):
    """The outline of a form as n dashes."""
    ring = form.buffer(-w/2).exterior
    L = ring.length
    out = []
    for i in range(n):
        a = (i-duty/2)*L/n
        pts = [ring.interpolate((a+t*duty*L/n) % L) for t in np.linspace(0, 1, 9)]
        out.append(LineString(pts).buffer(w/2, cap_style="flat" if duty > .4 else "round"))
    return union(*out)


@when(rf"(?:(.+?)\.)?({FORM})\.(dashed|dotted)(\.inset)?(\.filled)?", lambda m: not m[1] or resolve(m[1]))
def dashed(c, m):
    f = FORMS[m[2]]
    m1 = m[1]
    k = (flat(m1)[1] if flat(m1) else "slate") if m1 else "blue"
    ob = glyph(c, dashes(f, 14 if m[3] == "dashed" else 20, .13, .6 if m[3] == "dashed" else .06), k, depth=.2, bevel=.05)
    if m[4]:
        ob.slab(f.buffer(-.26), .2, paint(k), bevel=.05)
    if m1:
        inside(c, m1, .6)


def inside(c, name, s, x=0, y=0, z=.3):
    """A subject small, in the middle of something."""
    if sg := flat(name):
        g, k = sg
        Model(c, x, y, z, (-7, 9, 0), s).slab(moved(g, 0, 0, 1.15), .3, paint(k), bevel=.08)
    else:
        seat(c, resolve(name), x, y, s, z-.3)


@when(r"(?:(.+?)\.)?viewfinder", lambda m: not m[1] or resolve(m[1]))
def viewfinder(c, m):
    g = union(*[rotated(stroke([(.5, .86), (.86, .86), (.86, .5)], .15), a) for a in range(0, 360, 90)])
    glyph(c, g, "slate", depth=.22)
    if m[1]:
        inside(c, m[1], .64)


# ---------------------------------------------------------------- grids and splits

def cells(form, n, k, gap=.05):
    """n columns and k rows inside an outline, row by row from the top left."""
    x0, y0, x1, y1 = form.bounds
    w, h = (x1-x0)/n, (y1-y0)/k
    return [form.intersection(shbox(x0+i*w+gap, y1-(j+1)*h+gap, x0+(i+1)*w-gap, y1-j*h-gap)) for j in range(k) for i in range(n)]


@family(r"(square|rectangle|squareshape|rectangle\.portrait)\.split\.(\d)x(\d)")
def split(c, m):
    f = FORMS[m[1]]
    x0, y0, x1, y1 = f.bounds
    n, k = int(m[2]), int(m[3])
    divided(c, f, [[(x0+(x1-x0)*i/n, y0), (x0+(x1-x0)*i/n, y1)] for i in range(1, n)]+[[(x0, y0+(y1-y0)*j/k), (x1, y0+(y1-y0)*j/k)] for j in range(1, k)])


def divided(c, form, lines):
    """A shape cut up by lines: one frame with the lines in it, or, filled, the pieces alone with gaps between them."""
    cut = lambda w: union(*[LineString(p).buffer(w/2, cap_style="square") for p in lines])
    m = Model(c, 0, 0, 0, (-7, 9, 0), 1.05)
    if MODE[0] == "fill":
        m.slab(soft(form.difference(cut(.15)), .05), .26, paint("blue"), bevel=.06)
    else:
        m.slab(union(form.difference(form.buffer(-.13)), cut(.12).intersection(form)), .26, paint("blue"), bevel=.05)
        m.slab(form.buffer(-.07), .16, "white", bevel=.02)


CELL = [a+b for a in ("top", "middle", "bottom") for b in ("left", "middle", "right")]
CELL[4] = "middle"


@family(r"(square|rectangle|circle)\.grid\.(\d)x(\d)(?:\.(\w+)(\.filled)?)?")
def grid(c, m):
    n, k = int(m[2]), int(m[3])
    w = 1.8/n if m[1] != "rectangle" else 1.86/n
    h = w if m[1] != "rectangle" else 1.62/k
    if m[1] != "rectangle":
        w = h = min(w, 1.8/k)
    out = []
    for i in range(n*k):
        x, y = (i % n-(n-1)/2)*w, ((k-1)/2-i//n)*h
        g = ell(x, y, w*.4) if m[1] == "circle" else rbox(x-w*.42, y-h*.42, x+w*.42, y+h*.42, .16*min(w, h))
        if m[4] in ("left", "right"):
            hot = (i % n == 0) == (m[4] == "left")
        else:
            hot = m[4] is None or (CELL.index(m[4]) == i if m[4] in CELL else True)
        out.append((g, "blue" if hot else "grey"))
    glyph(c, out)


# ---------------------------------------------------------------- stacks

def layered(c, form, front, n=2, step=.17, s=.82, back=None):
    """Copies of a panel behind each other; front(c) draws the first one's content. The front panel lies at the depth of the drawing, so badges stay above it."""
    keep = c.depth
    for i in range(n-1, -1, -1):
        c.depth = keep - i*.45
        t = (i-(n-1)/2)*step
        with c.at(-t, t, s):
            sign(c, [], SKY if i == 0 and front else "blue" if i == 0 else "grey", shape=back if i and back else form)
            if i == 0 and front:
                c.depth += .16
                front(c)
    c.depth = keep


@when(rf"(?:(.+?)\.)?({FORM})\.(?:filled\.)?(on|stack)(?:\.({FORM}))?", lambda m: (not m[1] or resolve(m[1])) and (m[3] == "stack") == (m[4] is None))
def stacked(c, m):
    f = FORMS[m[2]]
    layered(c, f, (lambda c: inside(c, m[1], .62)) if m[1] else None, 3 if m[3] == "stack" else 2, back=FORMS[m[4]] if m[4] else None)


# ---------------------------------------------------------------- dice

PIPS = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)], 4: [(-1, 1), (1, 1), (-1, -1), (1, -1)], 5: [(-1, 1), (1, 1), (-1, -1), (1, -1), (0, 0)],
        6: [(-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1)]}


@family(r"die\.face\.([1-6])")
def die(c, m):
    b = Model(c, 0, 0, 0, (14, -20, 0), .92)
    b.box(0, 0, 0, 1.6, 1.6, 1.6, "white", .2)
    n = int(m[1])
    for x, y in PIPS[n]:
        b.ball(x*.42, y*.42, .72, .2 if n == 1 else .155, "red" if n == 1 else T(INK))


# ---------------------------------------------------------------- batteries

@family(r"battery\.(\d+)(?:percent)?(\.bolt)?")
def battery(c, m):
    q = int(m[1])/100
    k = "red" if q <= .25 else "yellow" if q <= .5 else "green"
    b = pane(c, moved(rbox(-.96, -.5, .84, .5, .18), 0, 0), [(rbox(-.73, -.27, -.73+1.34*q, .27, .05), k)] if q else [])
    b.slab(rbox(.86, -.2, 1.0, .2, .07), .22, paint("slate"), bevel=.05)
    if m[2]:
        b.slab(moved(MARKS["bolt"](), -.06, 0, .95), .16, paint("gold"), z=.24, bevel=.05)


# ---------------------------------------------------------------- dials

def dial_face(c, q, ticks=True, bottom=False, color="slate"):
    """Speedometer: q from 0 to 1 is where the needle points."""
    m = Model(c, 0, 0, 0, (-7, 9, 0), 1.03)
    m.slab(disc(.92), .28, paint(color), bevel=.08)
    m.slab(disc(.77), .1, "white", z=.12, bevel=.03)
    span = 100 if bottom else 130
    at = lambda t: math.radians(90+span-2*span*t)
    for i, t in enumerate(np.linspace(0, 1, 9)):
        a = at(t)
        m.slab(ell(.6*math.cos(a), .6*math.sin(a), .06), .06, paint("red" if t > .8 else "slate"), z=.18, bevel=.02)
    a = at(q)
    p = np.array([math.cos(a), math.sin(a)])
    n = np.array([-p[1], p[0]])
    m.slab(Polygon([-.16*p+.07*n, .56*p+.02*n, .56*p-.02*n, -.16*p-.07*n]).buffer(.015), .08, paint("red"), z=.24, bevel=.025)
    m.slab(ell(0, 0, .13), .12, paint("dark"), z=.27, bevel=.04)
    return m


@family(r"gauge\.with\.dots\.needle(\.bottom)?\.(\d+)percent")
def gauge(c, m):
    dial_face(c, int(m[2])/100, bottom=bool(m[1]))


for _n, _q in (("gauge", .35), ("gauge.with.needle", .5), ("gauge.high", .85), ("gauge.medium", .5), ("gauge.low", .15), ("speedometer", .7), ("tachometer", .75)):
    symbol(_n)(lambda c, q=_q: dial_face(c, q))


def arc_band(a0, a1, r=.8, w=.3):
    return LineString(arc(0, -.12, r, r, a0, a1)).buffer(w/2, cap_style="flat")


@when(r"(\w+sign)\.gauge\.chart\.(lefthalf\.righthalf|leftthird\.topthird\.rightthird)", lambda m: flat(m[1]))
def money_gauge(c, m):
    bands = [(arc_band(218, 94), "green"), (arc_band(86, -38), "slate")] if m[2][4] == "h" else [(arc_band(218, 136), "green"), (arc_band(129, 51), "yellow"), (arc_band(44, -38), "red")]
    glyph(c, bands+[(moved(flat(m[1])[0], 0, -.14, .6), "green")])


@when(r"(\w+sign)\.bank\.building", lambda m: flat(m[1]))
def bank(c, m):
    b = Model(c, 0, 0, 0, (8, -14, 0), 1)
    b.box(0, -.84, 0, 1.8, .14, .7, "steel", .03)
    b.box(0, -.7, 0, 1.6, .14, .6, "white", .03)
    b.box(0, -.1, -.1, 1.2, 1.1, .3, "paper", .02)
    for x in (-.64, .64):
        b.box(x, -.1, .12, .2, 1.1, .2, "white", .04)
    b.slab(poly((-.96, .5), (.96, .5), (0, 1.0), r=.03), .66, "red", bevel=.05)
    b.slab(moved(flat(m[1])[0], 0, -.1, .72), .14, paint("green"), z=.22, bevel=.05)


ORBIT = arrow(arc(0, 0, .8, .8, 150, -140), .2, .56, .4)


@when(r"(.+)\.arrow\.(?:circlepath|trianglehead\.(?:counter)?clockwise(?:\.rotate\.90)?|triangle\.2\.circlepath|trianglehead\.2\.clockwise(?:\.rotate\.90)?)", lambda m: resolve(m[1]))
def orbited(c, m):
    two = ".2." in m[0]
    back = "counterclockwise" in m[0] or m[0].endswith("arrow.circlepath")
    g = union(*[rotated(arrow(arc(0, 0, .8, .8, 160, 34), .19, .52, .36), a) for a in (0, 180)]) if two else arrow(arc(0, 0, .8, .8, 175, -85), .19, .54, .38)
    glyph(c, mirrored(g) if back else g, "blue", depth=.2)
    inside(c, m[1], .54)


# ---------------------------------------------------------------- the moon

@family(r"moonphase\.(new\.moon|waxing\.crescent|first\.quarter|waxing\.gibbous|full\.moon|waning\.gibbous|last\.quarter|waning\.crescent)")
def moon(c, m):
    e = "🌑🌒🌓🌔🌕🌖🌗🌘"["new.moon waxing.crescent first.quarter waxing.gibbous full.moon waning.gibbous last.quarter waning.crescent".split().index(m[1])]
    draw(c, e)


# ---------------------------------------------------------------- lining things up

BARS = {"left": (-1, "x"), "center": (0, "x"), "right": (1, "x"), "top": (1, "y"), "bottom": (-1, "y")}


@family(r"(align|distribute)\.(horizontal|vertical)(?:\.(left|right|center|top|bottom))?")
def lined_up(c, m):
    vert = m[2] == "vertical"
    k = {"left": -1, "right": 1, "top": 1, "bottom": -1}.get(m[3], 0)
    if m[1] == "align":
        a, b = ((.62, .34) if k == 0 else (.7, .46))
        blocks = [rbox(-a, .1, a, .52, .08), rbox(-b, -.52, b, -.1, .08)]
        blocks = [moved(g, k*(.62-h), 0) for g, h in zip(blocks, (a, b))]
        line = rbox(k*.8-.05, -.88, k*.8+.05, .88, .04)
    else:
        blocks = [rbox(x-.17, -h, x+.17, h, .06) for x, h in ((-.5, .5), (.5, .5))]
        line = union(*[rbox(x+k*.17-.045, -.88, x+k*.17+.045, .88, .04) for x in (-.5, .5)])
        if not m[3]:                                         # equal gaps: one block between two lines
            blocks, line = [rbox(-.24, -.62, .24, .62, .07)], union(*[rbox(x-.05, -.88, x+.05, .88, .04) for x in (-.74, .74)])
    if vert:
        turn = lambda g: affinity.affine_transform(g, [0, 1, 1, 0, 0, 0])
        blocks, line = [turn(g) for g in blocks], turn(line)
    glyph(c, [(g, "blue") for g in blocks])
    Model(c, 0, 0, 0, (-8, 12, 0)).slab(line, .1, paint("grey"), z=-.1 if k == 0 else 0, bevel=.03)


# ---------------------------------------------------------------- sliders

def knobs(c, vals, vertical=False):
    turn = (lambda g: affinity.affine_transform(g, [0, 1, 1, 0, 0, 0])) if vertical else (lambda g: g)
    m = Model(c, 0, 0, 0, (-7, 10, 0), 1.02)
    n = len(vals)
    for i, v in enumerate(vals):
        y = ((n-1)/2-i)*(1.7/n)
        y = -y if vertical else y
        m.slab(turn(rbox(-.88, y-.075, .88, y+.075, .07)), .16, paint("slate"), bevel=.05)
        m.slab(turn(rbox(-.88, y-.075, v, y+.075, .07)), .18, paint("blue"), bevel=.05)
        m.slab(ell(*((y, v) if vertical else (v, y)), .21), .3, "white", bevel=.09)


for _n, _v in (("slider.horizontal.3", (.36, -.4, .1)), ("slider.horizontal.2", (.36, -.36))):
    symbol(_n)(lambda c, v=_v: knobs(c, v))
symbol("slider.vertical.3")(lambda c: knobs(c, (-.3, .36, 0), True))
