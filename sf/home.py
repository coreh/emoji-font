"""Around the house: windows, doors, blinds, light, appliances, air and water, furniture, sockets."""
from . import family, resolve, symbol, when
from .gadgets import *

FRAME, DARKWOOD = TIMBER, TIMBERDARK
FABRIC = T("#F2B84A")


def each(names, *args):
    """symbol() for a parametrised drawing: each("a b", fn, args...)."""
    fn, *rest = args
    symbol(*names.split())(lambda c: fn(c, *rest))


# ---------------------------------------------------------------- doors

def leaf(m, w, h, x, y, z, rot=(0, 0, 0), knob=1, mat=None):
    """Panelled wooden door; knob is the side it is on."""
    k = mat or T("#A8623A")
    e = turned_matrix(rot)
    at = lambda a, b, q: tuple(Vector((x, y, z))+e@Vector((a, b, q)))
    m.box(x, y, z, w, h, .1, k, .02, rot)
    for v, q in ((h*.24, h*.36), (-h*.24, h*.36)):
        m.box(*at(0, v, .04), w*.66, q, .06, T("#8E4F2C") if mat is None else mat, .02, rot)
        m.box(*at(0, v, .055), w*.48, q-w*.18, .06, k, .02, rot)
    if knob:
        m.ball(*at(knob*w*.38, -.04, .13), .075, "gold")


def hinged_door(c, hand, open):
    k = 1 if hand == "right" else -1                          # side of the hinge
    m = up(c, 0, 0, 0, 1, -k*10 if open else -18, 4)
    m.slab(rbox(-.6, -.94, .6, .94, .03).difference(rbox(-.47, -.95, .47, .82, .01)), .22, DARKWOOD, bevel=.03)
    if open:
        view_out(m, .98, 1.8, 0, -.05)
        x, z, rot = swing(k*.47, -k*.92, 66)
        leaf(m, .92, 1.74, x, -.05, z+.06, rot, -k)
    else:
        leaf(m, .92, 1.74, 0, -.05, .02, knob=-k)


each("door.left.hand.open", hinged_door, "left", True)
each("door.right.hand.open", hinged_door, "right", True)
each("door.right.hand.closed", hinged_door, "right", False)


@family(r"door\.sliding\.(left|right)\.hand\.(open|closed)")
def sliding_door(c, m):
    k = -1 if m[1] == "left" else 1                           # side that opens
    g = up(c, 0, 0, 0, 1, -12, 4)
    g.slab(rbox(-.94, -.9, .94, .9, .03).difference(rbox(-.82, -.91, .82, .76, .01)), .26, "white", bevel=.03)
    if m[2] == "open":
        view_out(g, 1.68, 1.66, 0, -.06, -.1)
    for s in (-1, 1):
        moving = s == k
        x = s*.41 if not (moving and m[2] == "open") else -s*.35
        z = .08 if moving else -.02
        sash(g, .84, 1.64, 1, 1, x, -.06, z, frame=FRAME, b=.12)
        g.box(x-s*.0+(-s if not moving else s)*.34*(1 if moving else 0) + (0 if moving else 0), -.06, z+.07, .06, .36, .06, "gold", .02) if moving else None


@family(r"door\.french\.(open|closed)")
def french_door(c, m):
    g = up(c, 0, 0, 0, 1 if m[1] == "closed" else .96, -12, 4)
    g.slab(rbox(-.86, -.92, .86, .92, .03).difference(rbox(-.74, -.93, .74, .8, .01)), .2, DARKWOOD, bevel=.03)
    if m[1] == "open":
        view_out(g, 1.5, 1.74, 0, -.06, -.08)
    for s in (-1, 1):
        x, z, rot = swing(s*.74, -s*.73, 60 if m[1] == "open" else 0)
        sash(g, .73, 1.7, 2, 3, x, -.06, z+.03, rot, b=.09)
        if m[1] == "closed":
            g.ball(s*.07, -.1, .13, .05, "gold")


@family(r"door\.garage\.(double\.bay\.)?(open|closed)")
def garage(c, m):
    w, h = (.96, .8) if m[1] else (.84, .84)
    g = up(c, 0, 0, 0, 1, -12, 6)
    o = rbox(-w+.14, -h-.01, w-.14, h-.18, .01)
    g.slab(rbox(-w, -h, w, h, .03).difference(o), .3, T("#D9603E"), bevel=.03)
    g.box(0, h-.02, 0, 2*w+.06, .14, .4, "white", .03)
    W = 2*w-.3
    n = 4 if m[1] else 3
    if m[2] == "closed":
        rows = 4
        q = (2*h-.2)/rows
        for j in range(rows):
            y = -h+q*(j+.5)
            g.box(0, y, 0, W, q-.03, .1, "white", .025)
            if j == rows-1:
                for i in range(n):
                    g.box((i-(n-1)/2)*W/n, y, .04, W/n*.7, q*.6, .06, "blue", .012)
        g.box(0, -h+q*.5, .07, .3, .07, .06, T(DARK), .02)
    else:
        g.box(0, -.1, -.1, W+.04, 2*h-.2, .04, NIGHTBLUE, .01)
        g.box(0, h-.27, .1, W, .16, .14, "white", .03)
        g.box(0, -h+.02, 0, W, .05, .5, STONE, .01)
        if m[1]:
            draw(c, "🚘", -.38, -.3, .38, .1)
            draw(c, "🚘", .38, -.3, .38, .1)
        else:
            draw(c, "🚘", 0, -.26, .54, .1)


# ---------------------------------------------------------------- windows

def casing(m, w, h, x=0, y=0):
    """Wooden window frame with a sill; the opening is w by h."""
    m.slab(rbox(x-w/2-.12, y-h/2-.1, x+w/2+.12, y+h/2+.12, .03).difference(rbox(x-w/2, y-h/2, x+w/2, y+h/2, .01)), .22, FRAME, bevel=.035)
    m.box(x, y-h/2-.12, .08, w+.44, .11, .36, FRAME, .03)


@family(r"window\.vertical\.(open|closed)")
def sash_window(c, m):
    g = up(c, 0, .03, 0, 1, -16, 4)
    casing(g, 1.06, 1.5)
    sash(g, 1.04, .8, 2, 1, 0, .35, -.03)
    sash(g, 1.04, .8, 2, 1, 0, -.35 if m[1] == "closed" else .24, .06)


@family(r"window\.horizontal(\.closed)?")
def sliding_window(c, m):
    g = up(c, 0, .04, 0, 1, -14, 6)
    casing(g, 1.5, 1.14)
    sash(g, .8, 1.12, 1, 2, .35, 0, -.03)
    sash(g, .8, 1.12, 1, 2, -.35 if m[1] else .2, 0, .06)


@symbol("window.casement")
def open_casement(c):
    g = up(c, 0, .02, 0, .97, 0, 6)
    casing(g, .92, 1.44)
    for s in (-1, 1):
        x, z, rot = swing(s*.46, s*.5, 28)
        sash(g, .5, 1.46, 1, 3, s*.74, 0, .22, (0, -s*28, 0))


@family(r"window\.awning(\.closed)?")
def awning_window(c, m):
    g = up(c, 0, .06, 0, 1, -20, 10)
    casing(g, 1.2, 1.36)
    if m[1]:
        sash(g, 1.18, 1.34, 2, 2, 0, 0, .02)
    else:
        a = 40
        r = R(a)
        sash(g, 1.18, 1.3, 2, 2, 0, .68-.65*math.cos(r), .1+.65*math.sin(r), (-a, 0, 0))


@family(r"window\.ceiling(\.closed)?")
def skylight(c, m):
    """In a sloping roof."""
    g = Gear(c, 0, 0, 0, (0, 0, 0), .92)
    g.pose(("X", -38), ("Y", -24), ("X", 14))
    hole = rbox(-.56, -.66, .56, .62, .02)
    g.slab(rbox(-.98, -1.0, .98, 1.0, .04).difference(hole), .14, "red", bevel=.03)
    for y in np.linspace(-.8, .8, 6):
        for s in (-1, 1):
            g.box(s*.78, y, .07, .4, .06, .04, T("#C93624"), .015)
    g.slab(hole.buffer(.08).difference(hole.buffer(-.02)), .26, "white", bevel=.03)
    if m[1]:
        sash(g, 1.18, 1.34, 2, 2, 0, -.02, .16)
    else:
        a = 42
        g.slab(hole, .03, NIGHTBLUE, z=-.08, bevel=.005)
        sash(g, 1.18, 1.34, 2, 2, 0, .65-.67*math.cos(R(a)), .16+.67*math.sin(R(a)), (-a, 0, 0))


def looking_out(m, w=1.3, h=1.5, y=0):
    """Daylight window behind a blind."""
    m.slab(rbox(-w/2, y-h/2, w/2, y+h/2, .03), .1, "white", z=-.16, bevel=.02)
    view_out(m, w-.16, h-.16, 0, y, -.1)
    m.box(0, y, -.07, .06, h-.1, .05, "white", .01)
    m.box(0, y, -.07, w-.1, .06, .05, "white", .01)


def cord(m, x, y0, y1, z=.1):
    for y in np.arange(y0, y1, -.115):
        m.ball(x, y, z, .034, "steel")
    m.lathe([(.05, -.12), (.05, .06), (.02, .1)], "gold", (x, y1, z), bevel=.015)


@family(r"blinds\.(horizontal|vertical)\.(open|closed)")
def blinds(c, m):
    g = up(c, 0, 0, 0, 1, -12, 5)
    looking_out(g, 1.5, 1.6, -.06)
    g.box(0, .84, .06, 1.76, .14, .24, TIMBER, .04)
    shut = m[2] == "closed"
    if m[1] == "horizontal":
        n = 6
        for i in range(n):
            y = .62-i*.268
            if shut:
                g.box(0, y, .06, 1.6, .262, .05, "cream", .025, (-8, 0, 0))
            else:
                g.box(0, y, .06, 1.6, .035, .24, "cream", .015, (14, 0, 0))
        for x in (-.5, .5):
            g.box(x, -.05, .1 if shut else .19, .03, 1.5, .02, "crust", .005)
    else:
        n = 6
        for i in range(n):
            x = -.65+i*.26
            if shut:
                g.box(x, -.04, .06, .254, 1.62, .05, "cream", .025, (0, 10, 0))
            else:
                g.box(x, -.04, .06, .26, 1.62, .04, "cream", .015, (0, 66, 0))
    cord(g, -.84, .7, -.1, .16)


@family(r"roller\.shade\.(open|closed)")
def roller(c, m):
    g = up(c, 0, 0, 0, 1, -12, 5)
    looking_out(g, 1.5, 1.6, -.06)
    g.rod((-.86, .82, .08), (.86, .82, .08), .11, FABRIC)
    for s in (-1, 1):
        g.rod((s*.84, .82, .08), (s*.92, .82, .08), .14, "steel")
    y = -.8 if m[1] == "closed" else .5
    g.box(0, (.82+y)/2, .16, 1.6, .82-y, .04, FABRIC, .012)
    g.box(0, y, .17, 1.62, .08, .07, "crust", .025)
    g.ring(0, y-.12, .18, .05, .016, "steel", (90, 0, 0))
    cord(g, -.88, .66, 0 if m[1] == "closed" else -.5, .16)


@family(r"roman\.shade\.(open|closed)")
def roman(c, m):
    g = up(c, 0, 0, 0, 1, -12, 5)
    looking_out(g, 1.5, 1.6, -.06)
    g.box(0, .84, .08, 1.7, .14, .24, TIMBER, .04)
    n, h = (4, .42) if m[1] == "closed" else (4, .13)
    for i in range(n):
        y = .78-h*(i+.5)
        g.carve(T("#7FC3C8"), front=rbox(-.8, y-h/2-.04, .8, y+h/2, .02), side=blob((0, y+h/2), (.1, y+h/2-.02), (.2, y-h/2-.02), (.08, y-h/2-.05), (0, y-h/2)), r=.03, loc=(0, 0, .02 if m[1] == "closed" else .05*i))
    cord(g, -.86, .7, 0 if m[1] == "closed" else -.5, .2)


@family(r"window\.shade\.(open|closed)")
def window_shade(c, m):
    g = up(c, 0, 0, 0, 1, -14, 5)
    g.slab(rbox(-.72, -.94, .72, .94, .2).difference(rbox(-.54, -.74, .54, .76, .1)), .24, "white", bevel=.05)
    view_out(g, 1.16, 1.58, 0, 0, -.05)
    y = -.72 if m[1] == "closed" else .42
    g.slab(rbox(-.55, y, .55, .77, .04), .06, "blue", z=.02, bevel=.02)
    g.box(0, y+.09, .07, .34, .07, .07, "white", .025)


@family(r"curtains\.(open|closed)")
def curtains(c, m):
    g = up(c, 0, 0, 0, 1, -10, 5)
    looking_out(g, 1.36, 1.56, -.08)
    g.rod((-.9, .84, .16), (.9, .84, .16), .045, "gold")
    for s in (-1, 1):
        g.ball(s*.92, .84, .16, .075, "gold")
        w = .8 if m[1] == "closed" else .3
        n = 4
        x0 = s*.84
        t = np.linspace(0, 1, 60)
        top = [np.array((x0-s*w*u, .84, .16+.07*math.cos(u*n*2*math.pi))) for u in t]
        P = [np.array([(p[0]+(0 if m[1] == "closed" else -s*.05*(1-q)*u), .84-1.72*(1-q), p[2]) for p, u in zip(top, t)]) for q in np.linspace(0, 1, 6)]
        P = np.array(P)
        if s > 0:
            P = P[:, ::-1]
        g.surface(P, "red", .04, sharp=80)
        if m[1] == "open":
            g.box(s*.7, -.2, .17, .36, .1, .22, "gold", .04)


# ---------------------------------------------------------------- lamps

LIT = T("#FFE66E", "#F2B40C", "#FFFBD0")
ENAMEL = T("#E8674A")


@symbol("lamp.desk")
def desk_lamp(c):
    m = up(c, 0, 0, 0, 1, -14, 8)
    m.lathe([(.4, -.94), (.42, -.88), (.34, -.8), (.02, -.78)], "blue", (-.3, 0, 0), bevel=.02)
    m.tube([(-.3, -.8, 0), (-.56, -.1, 0), (.1, .54, 0)], .05, "steel")
    for p in ((-.56, -.1), (.1, .54)):
        m.ball(*p, 0, .1, "blue")
    a, b = (.1, .72, 0), (.62, -.06, 0)
    m.turned(a, b, [(.02, -.02), (.16, 0), (.2, .22), (.46, .62), (.48, .66), (.44, .66), (.18, .3), (.02, .3)], "blue", smooth=50)
    m.ball(.44, .2, 0, (.25, .25, .25), LIT)


@symbol("lamp.floor")
def floor_lamp(c):
    m = up(c, 0, 0, 0, 1, 0, 12)
    m.lathe([(.36, -.96), (.36, -.9), (.06, -.86), (.02, -.86)], "gold", bevel=.02)
    m.rod((0, -.9, 0), (0, .3, 0), .045, "gold")
    m.lathe([(.02, .2), (.5, .16), (.54, .18), (.3, .9), (.26, .92), (.02, .9)], LIT, bevel=.02)
    for y, r in ((.2, .54), (.89, .3)):
        m.ring(0, y, 0, r, .03, "orange")


@symbol("lamp.table")
def table_lamp(c):
    m = up(c, 0, 0, 0, 1, 0, 12)
    m.lathe([(.3, -.94), (.32, -.88), (.2, -.82), (.32, -.6), (.38, -.36), (.26, -.12), (.1, 0), (.07, .1), (.02, .1)], shiny("blue"), smooth=60)
    m.lathe([(.02, .06), (.66, .02), (.7, .04), (.42, .9), (.38, .92), (.02, .9)], LIT, bevel=.02)
    for y, r in ((.06, .7), (.89, .42)):
        m.ring(0, y, 0, r, .035, "orange")


def pendant(c, mat=ENAMEL, x=0, y=0, s=1.0):
    m = up(c, x, y, 0, s, 0, -12)
    m.lathe([(.02, .78), (.3, .78), (.26, .92), (.02, .94)][::-1], "steel", bevel=.02)
    m.rod((0, .3, 0), (0, .85, 0), .04, T(DARK))
    m.lathe([(.8, -.42), (.84, -.38), (.8, -.2), (.56, .06), (.24, .2), (.16, .38), (.02, .4)], mat, bevel=.015, smooth=50)
    m.lathe([(.01, -.39), (.74, -.39), (.74, -.36), (.01, -.36)], LIT, bevel=.005)
    m.ball(0, -.42, 0, (.26, .24, .26), LIT)
    return m


symbol("lamp.ceiling")(pendant)
symbol("lamp.ceiling.inverse")(lambda c: on_dark(c, pendant))


@symbol("chandelier")
def chandelier(c):
    m = up(c, 0, 0, 0, 1, 0, 6)
    m.lathe([(.02, .8), (.22, .82), (.2, .92), (.02, .94)], "gold", bevel=.02)
    m.rod((0, -.3, 0), (0, .84, 0), .045, "gold")
    m.ball(0, -.06, 0, .17, "gold")
    m.lathe([(.02, -.62), (.07, -.56), (.12, -.44), (.05, -.3), (.02, -.3)], "water", bevel=0, smooth=60)
    for x, z, y in ((-.78, .1, .06), (-.4, .3, -.14), (.4, .3, -.14), (.78, .1, .06)):
        m.tube([(a*x, -.06+(y+.0)*a*a-.38*math.sin(a*math.pi)*.8, a*z) for a in np.linspace(0, 1, 16)], .04, "gold")
        m.lathe([(.05, 0), (.14, .03), (.13, .08), (.02, .08)], "gold", (x, y-.06, z), bevel=.01)
        m.rod((x, y, z), (x, y+.24, z), .065, "white")
        m.lathe(np.maximum(spline([(.004, 0), (.07, .06), (.085, .13), (.05, .24), (.004, .34)]), .003), "orange", (x, y+.24, z), smooth=180, bevel=0)
        m.lathe([(.004, -.24), (.05, -.16), (.03, -.08), (.004, -.04)], "water", (x, y-.02, z), smooth=60, bevel=0)


def downlight(c, x=0, y=0, s=1.0, rim="white"):
    """Spot sunk into the ceiling, seen from below."""
    m = Gear(c, x, y, 0, (-52, 0, 0), s)
    m.lathe([(.5, .1), (.92, .06), (.95, 0), (.9, -.06), (.62, -.08), (.6, 0), (.5, .05)], rim, bevel=.015)
    m.lathe([(.01, .02), (.62, .02), (.62, .05), (.01, .05)], "steel", bevel=0)
    m.ball(0, .0, 0, (.42, .2, .42), LIT)


symbol("light.recessed")(downlight)
symbol("light.recessed.inverse")(lambda c: downlight(c, rim=NIGHTBLUE))


def three_lights(c, rim="white"):
    for x, y in ((-.48, .34), (.48, .34), (0, -.36)):
        downlight(c, x, y, .48, rim)


symbol("light.recessed.3")(three_lights)
symbol("light.recessed.3.inverse")(lambda c: three_lights(c, NIGHTBLUE))


def can_light(c, mat="white"):
    m = up(c, 0, 0, 0, 1, 0, -22)
    m.lathe([(.66, -.66), (.7, -.62), (.7, .6), (.66, .66), (.02, .66)], mat, bevel=.03)
    m.lathe([(.01, -.62), (.6, -.62), (.6, -.6), (.01, -.6)], "steel", bevel=0)
    m.ball(0, -.6, 0, (.44, .16, .44), LIT)


symbol("light.cylindrical.ceiling")(can_light)
symbol("light.cylindrical.ceiling.inverse")(lambda c: can_light(c, NIGHTBLUE))


@family(r"light\.overhead\.(left|right)")
def overhead(c, m):
    k = -1 if m[1] == "left" else 1
    g = Gear(c, 0, 0, 0, (-14, 0, 0), 1)
    g.box(0, .8, .1, 1.7, .22, .9, "steel", .05)
    g.ball(k*-.12, .68, .1, (.46, .36, .36), LIT)
    for i in range(4):
        x, a = k*(-.42+i*.3), R(-90+k*36)
        y = .28-(.1 if i in (1, 2) else 0)+(.1 if i == 3 else 0)
        g.tube([(x, y, .1), (x+math.cos(a)*(.95-.1*i), y+math.sin(a)*(.95-.1*i), .1)], .065, "orange")


@symbol("light.panel")
def light_panel(c):
    m = up(c, 0, 0, 0, 1, -16, 8)
    m.slab(rbox(-.94, -.72, .94, .72, .1), .16, "steel", bevel=.05)
    m.slab(rbox(-.78, -.56, .78, .56, .06), .06, LIT, z=.07, bevel=.02)


def led_strip(m, L=1.5, n=5, mat="white"):
    m.slab(rbox(-L/2, -.2, L/2, .2, .06), .1, mat, bevel=.03)
    for i in range(n):
        m.ball(-L/2+L*(i+.5)/n, 0, .06, (.1, .1, .07), LIT)


@symbol("light.strip.2")
def strips(c):
    for x in (-.36, .36):
        m = Gear(c, x, 0, 0, (0, -16, 0), 1)
        ob = m.slab(rbox(-.25, -.92, .25, .92, .06), .14, "blue", bevel=.04)
        for i in range(5):
            m.ball(0, -.68+i*.34, .09, (.12, .12, .07), LIT)


@symbol("light.ribbon")
def light_ribbon(c):
    for i, (x, y) in enumerate(((-.05, .42), (.05, -.42))):
        m = Gear(c, x, y, i*.2, (0, 0, 24), 1)
        led_strip(m, 1.72, 6, "blue")
    Model(c, 0, 0, -.1).tube([(-.78, .1, 0), (-.9, -.2, -.05), (-.7, -.7, 0)], .06, "blue")


def bare_light(c, dots):
    m = Model(c, 0, -.3, 0)
    m.lathe([(.01, 0), (.42, 0), (.42, .06), (.4, .06)], "steel", rot=(12, 0, 0), bevel=.01)
    m.ball(0, .08, 0, (.36, .34, .3), LIT)
    if dots:
        specks(m, 0, .1, .8, (0, 45, 90, 135, 180), .1)
    else:
        rays(m, 0, .1, .58, .98, (0, 45, 90, 135, 180), .075)


symbol("light.max")(lambda c: bare_light(c, False))
symbol("light.min")(lambda c: bare_light(c, True))


@family(r"light\.beacon\.(max|min)")
def beacon_light(c, m):
    g = up(c, 0, -.1, 0, 1, 0, 14)
    g.lathe([(.56, -.7), (.58, -.64), (.52, -.5), (.02, -.48)], T(DARK), bevel=.03)
    g.lathe([(.42, -.5), (.42, 0), (.36, .24), (.2, .38), (.02, .42)], shiny("red"), smooth=70)
    g.box(0, -.2, .4, .1, .4, .06, "pink", .03)
    f = Model(c, 0, -.1, 0)
    if m[1] == "max":
        rays(f, 0, 0, .66, .98, (10, 50, 90, 130, 170), .07)
    else:
        specks(f, 0, 0, .8, (10, 50, 90, 130, 170), .095)


def plain_bulb(c, kind=0, x=0, y=0, s=1.0, mat=None):
    """0 the usual bulb, 1 a LED bulb with a deep collar, 2 a wide reflector."""
    m = Model(c, x, y, 0, (6, 0, 0), s)
    prof = {1: [(.2, -.3), (.34, -.12), (.44, .06)], 2: [(.2, -.3), (.24, -.1), (.52, .3), (.66, .46)]}
    k = mat or shiny("bulb")
    if kind == 0:
        m.lathe(np.maximum(spline([(.19, -.42), (.24, -.3), (.42, .04), (.56, .36), (.42, .74), (.2, .87), (.01, .9)]), [.004, -9]), k, smooth=180, bevel=0)
    elif kind == 1:
        m.lathe([(.2, -.42), (.24, -.3), (.42, .02), (.5, .16), (.02, .17)], "white", bevel=.015, smooth=50)
        m.lathe(np.maximum(spline([(.5, .14), (.58, .42), (.42, .74), (.2, .87), (.01, .9)]), [.004, -9]), k, smooth=180, bevel=0)
    else:
        m.lathe([(.2, -.42), (.24, -.26), (.36, .06), (.74, .56), (.02, .57)], "white", bevel=.015, smooth=50)
        m.lathe(np.maximum(spline([(.74, .55), (.72, .68), (.5, .82), (.2, .89), (.01, .9)]), [.004, -9]), k, smooth=180, bevel=0)
    m.lathe([(.2, -.72), (.2, -.4)], "steel")
    for q in (-.46, -.55, -.64):
        m.ring(0, q, 0, .2, .035, "steel", (0, 0, 6))
    m.lathe([(.05, -.86), (.13, -.8), (.18, -.7)], T(DARK))


symbol("lightbulb.led")(lambda c: plain_bulb(c, 1))
symbol("lightbulb.led.wide")(lambda c: plain_bulb(c, 2))


@symbol("lightbulb.2")
def two_bulbs(c):
    plain_bulb(c, 0, -.36, .06, .94)
    c.depth += .8
    plain_bulb(c, 0, .38, -.08, .94)
    c.depth -= .8


@family(r"lightbulb\.(max|min)")
def glowing_bulb(c, m):
    plain_bulb(c, 0, 0, -.26, .74, LIT if m[1] == "max" else None)
    g = Model(c, 0, 0, 0)
    a = (-6, 42, 90, 138, 186)
    if m[1] == "max":
        rays(g, 0, .02, .62, .92, a, .065)
    else:
        specks(g, 0, .02, .74, a, .075)


@symbol("lightspectrum.horizontal")
def spectrum(c):
    m = Model(c, 0, 0, 0, (-7, 9, 0), 1.03)
    d = disc(.92)
    m.slab(d, .16, "white", bevel=.05)
    cols = ("#EC4632", "#F98F2C", "#FFCF24", "#4FA55A", "#3F9BE8", "#4A5AD0", "#9A5CD8")
    for i, k in enumerate(cols):
        x = -.8+i*1.6/6
        m.slab(rbox(x-.095, -1, x+.095, 1, .02).intersection(disc(.84)), .1, paint(k), z=.08, bevel=.03)


# ---------------------------------------------------------------- switches

def wall_plate(c, w=.62, h=.94):
    m = up(c, 0, 0, 0, 1, -16, 5)
    m.slab(rbox(-w, -h, w, h, .16), .16, "white", bevel=.06)
    return m


@family(r"lightswitch\.(on|off)(\.square)?")
def lightswitch(c, m):
    on = m[1] == "on"
    g = wall_plate(c, *((.9, .9) if m[2] else (.6, .94)))
    g.slab(rbox(-.36, -.64, .36, .64, .08), .06, T("#5A6286") if not on else T("#3E8E4C"), z=.07, bevel=.02)
    s = 1 if on else -1
    g.carve("green" if on else "steel", front=rbox(-.3, -.58, .3, .58, .05), side=poly((.06, -s*.58), (.1, -s*.58), (.3, s*.5), (.26, s*.58), (.06, s*.58), r=.02), r=.02, step=.018)
    if on:
        g.box(0, .3, .31, .07, .26, .03, "white", .02, (-s*10, 0, 0))
    else:
        g.slab(ell(0, 0, .13).difference(ell(0, 0, .07)), .03, "white", loc=(0, -.3, .27), rot=(10, 0, 0), bevel=.01)


@family(r"switch\.programmable(\.square)?")
def programmable_switch(c, m):
    g = wall_plate(c, *((.9, .9) if m[1] else (.6, .94)))
    for y in (.32, -.32):
        g.slab(rbox(-.38, y-.27, .38, y+.27, .08), .16, "blue", z=.1, bevel=.05)
        g.ball(0, y, .18, (.06, .06, .03), "white")


@family(r"button\.programmable(\.square)?")
def programmable_button(c, m):
    if m[1]:
        g = wall_plate(c, .9, .9)
        r = .58
    else:
        g = up(c, 0, 0, 0, 1, -16, 5)
        r = .7
        g.slab(disc(.92), .16, "white", bevel=.06)
    g.slab(disc(r), .2, "blue", z=.1, bevel=.08)


@symbol("togglepower")
def toggle_power(c): glyph(c, [(ringed(0, 0, .78, .22), "blue"), (rbox(-.11, -.44, .11, .44, .06), "blue")])


@symbol("switch.2")
def two_toggles(c):
    m = Model(c, 0, 0, 0, (-7, 9, 0), 1.02)
    for y, on in ((.45, False), (-.45, True)):
        m.slab(rbox(-.9, y-.38, .9, y+.38, .38), .2, paint("green" if on else "grey"), bevel=.07)
        m.slab(ell(.52 if on else -.52, y, .29), .2, "white", z=.12, bevel=.08)


# ---------------------------------------------------------------- sockets

HOLES = {}                                                    # type: (shape of the face, holes, marks in steel)
_slot = lambda x, y, w, h, a=0: affinity.translate(affinity.rotate(rbox(-w/2, -h/2, w/2, h/2, .02), a, origin=(0, 0)), x, y)
_round, _sq = disc(.84), rbox(-.8, -.8, .8, .8, .18)
_hexa = poly((-.96, 0), (-.62, .5), (.62, .5), (.96, 0), (.62, -.5), (-.62, -.5), r=.1)
_oval = disc(.92).intersection(rbox(-.72, -1, .72, 1, .001)).buffer(-.06).buffer(.06)
D_ = lambda x, y, r: union(ell(x, y, r).intersection(rbox(x-r, y-2*r, x+r, y, .001)), rbox(x-r, y-.02, x+r, y+r*.5, .02))
HOLES["a"] = _oval, [_slot(-.27, 0, .13, .62), _slot(.27, 0, .13, .5)], []
HOLES["b"] = _sq, [_slot(-.27, .26, .13, .5), _slot(.27, .26, .13, .4), affinity.rotate(D_(0, 0, .15), 180, origin=(0, 0)).buffer(0)], []
HOLES["b"][1][2] = affinity.translate(HOLES["b"][1][2], 0, -.4)
HOLES["c"] = _round, [ell(-.32, 0, .13), ell(.32, 0, .13)], []
HOLES["d"] = _sq, [ell(0, .36, .19), ell(-.33, -.24, .13), ell(.33, -.24, .13)], []
HOLES["e"] = _round, [ell(-.32, -.06, .13), ell(.32, -.06, .13)], [ell(0, .42, .12)]
HOLES["f"] = _round, [ell(-.32, 0, .13), ell(.32, 0, .13)], [_slot(0, .68, .26, .2), _slot(0, -.68, .26, .2)]
HOLES["g"] = _sq, [_slot(0, .34, .17, .42), _slot(-.34, -.3, .34, .17), _slot(.34, -.3, .34, .17)], []
HOLES["h"] = _round, [ell(-.32, .14, .14), ell(.32, .14, .14), ell(0, -.36, .14)], []
HOLES["i"] = _sq, [_slot(-.3, .24, .14, .46, -32), _slot(.3, .24, .14, .46, 32), _slot(0, -.34, .14, .46)], []
HOLES["j"] = _hexa, [ell(-.42, .08, .13), ell(.42, .08, .13), ell(0, -.18, .13)], []
HOLES["k"] = _round, [ell(-.32, .14, .13), ell(.32, .14, .13), D_(0, -.38, .16)], []
HOLES["l"] = rbox(-.36, -.94, .36, .94, .16), [ell(0, .5, .13), ell(0, 0, .13), ell(0, -.5, .13)], []
HOLES["m"] = _sq, [ell(0, .36, .21), ell(-.36, -.24, .17), ell(.36, -.24, .17)], []
HOLES["n"] = _hexa, [ell(-.44, .02, .13), ell(.44, .02, .13), ell(0, -.08, .13)], []
HOLES["o"] = _sq, [ell(0, .32, .13), ell(-.36, -.2, .13), ell(.36, -.2, .13)], []


@family(r"poweroutlet\.type\.([a-o])(\.square)?")
def outlet(c, m):
    face, holes, metal = HOLES[m[1]]
    if m[1] == "f":                                          # guides at the sides of the round recess
        face = face.difference(union(rbox(-1, -.13, -.72, .13, .03), rbox(.72, -.13, 1, .13, .03)))
    g = up(c, 0, 0, 0, 1, -10, 6)
    s, z = 1.1, 0
    if m[2]:
        g.slab(rbox(-.92, -.92, .92, .92, .2), .18, "white", bevel=.06)
        s, z = .74, .08
    f = moved(face, 0, 0, s)
    g.slab(f, .2, "blue", z=z, bevel=.05)
    g.slab(f.buffer(-.09), .12, "white", z=z+.06, bevel=.02)
    g.slab(moved(union(*holes), 0, 0, s*1.06), .05, T("#33385A"), z=z+.12, bevel=.01)
    if metal:
        g.slab(moved(union(*metal), 0, 0, s), .12, "gold", z=z+.14, bevel=.03)


@symbol("poweroutlet.strip")
def power_strip(c):
    m = Gear(c, 0, 0, 0, (18, -20, 14), 1)
    m.slab(rbox(-.92, -.28, .72, .28, .1), .3, "white", bevel=.08)
    m.box(-.76, 0, .14, .14, .26, .1, "red", .03)
    for x in (-.42, 0, .42):
        m.slab(disc(.19), .05, T("#C8D2EC"), loc=(x, 0, .14), bevel=.015)
        for k in (-1, 1):
            m.slab(ell(k*.075, 0, .042), .03, T("#33385A"), loc=(x, 0, .165), bevel=.008)
    m.lathe([(.1, 0), (.06, .14)], T(DARK), (.7, 0, 0), (0, 0, -90), bevel=.02)
    m.tube(spline([(.8, 0, 0), (.9, -.02, 0), (.94, -.2, 0), (.8, -.44, 0), (.5, -.5, 0)]), .05, T(DARK))


@symbol("powercord")
def power_cord(c):
    m = Gear(c, 0, 0, 0, (10, -14, 0), 1)
    k = T(DARK)
    for y in (.22, .54):
        m.box(.78, y, 0, .38, .1, .07, "gold", .015)
    m.carve(k, front=blob((.62, .74), (.62, .02), (.2, .06), (-.1, .24), (-.14, .38), (-.1, .52), (.2, .7)), depth=.44, r=.1)
    m.tube(spline([(-.08, .38, 0), (-.6, .38, 0), (-.86, .12, 0), (-.6, -.14, 0), (.2, -.16, 0), (.5, -.42, 0), (.2, -.72, 0), (-.5, -.74, 0), (-.9, -.76, 0)]), .085, k)


@symbol("powerplug.portrait")
def plug_down(c):
    m = Gear(c, 0, 0, 0, (8, -20, 0), 1)
    k = T(DARK)
    for x in (-.26, .26):
        m.box(x, .74, 0, .12, .42, .07, "gold", .015)
    m.carve(k, front=blob((-.56, .56), (0, .6), (.56, .56), (.52, .1), (.26, -.28), (0, -.34), (-.26, -.28), (-.52, .1)), depth=.6, r=.12)
    for i in range(4):
        m.lathe([(.17-.014*i, -.42-i*.1), (.17-.014*i, -.34-i*.1)], k, bevel=.02)
    m.rod((0, -.98, 0), (0, -.6, 0), .08, k)


# ---------------------------------------------------------------- appliances

def machine(c, x=0, y=0, s=1.0, turn=-18):
    """White cabinet of a washing machine. Returns the model; its front is at z = .5."""
    m = up(c, x, y, 0, s, turn, 10)
    m.box(0, 0, 0, 1.5, 1.72, 1.0, "white", .07)
    m.box(0, .64, .49, 1.4, .3, .06, T("#B9C6EE"), .025)
    m.box(-.42, .64, .52, .42, .16, .04, "white", .02)
    for x_, k in ((.18, "green"), (.5, "blue")):
        m.lathe([(.1, 0), (.09, .06), (.02, .07)], k, (x_, .64, .52), (90, 0, 0), bevel=.015)
    return m


def porthole(m, mat, y=-.12, r=.5):
    m.lathe([(r*.72, 0), (r, 0), (r, .08), (r*.92, .13), (r*.74, .1)], "steel", (0, y, .48), (90, 0, 0), bevel=.02, n=80)
    m.ball(0, y, .5, (r*.76, r*.76, .16), mat)


@symbol("washer")
def washer(c):
    m = machine(c)
    porthole(m, shiny("#3F9BE8"))
    m.tube(spline([(-.34, -.16, .64), (-.12, -.06, .67), (.1, -.18, .67), (.33, -.1, .63)]), .035, "white")
    for x, y, r in ((-.14, .08, .07), (.06, .12, .05), (.16, .02, .06)):
        m.ball(x, y, .64, r, "white")


@symbol("dryer")
def dryer(c):
    m = machine(c)
    porthole(m, T("#5A3A5E"))
    for x in (-.18, 0, .18):
        m.tube([(a, b, .69) for a, b in wiggle(x, -.36, .14, .05)], .045, "orange")


def plate_(m, x, y, z, r, rot=(90, 0, 0), mat="white"):
    m.lathe([(.01, -.02), (r*.6, -.02), (r, .05), (r*.98, .08), (r*.6, .02), (.01, .02)], mat, (x, y, z), rot, bevel=.01)


@symbol("dishwasher")
def dishwasher(c):
    m = machine(c)
    m.box(0, -.18, .5, 1.34, 1.24, .06, T("#D7DFF6"), .03)
    m.tube([(-.46, .3, .6), (.46, .3, .6)], .045, "steel")
    g = Gear(c, .34, -.46, 1.0, (8, -22, 0), .96)
    plate_(g, .2, .0, -.14, .44, mat="blue")
    plate_(g, 0, 0, 0, .44)
    g.slab(ell(0, 0, .27).difference(ell(0, 0, .23)), .02, paint("blue"), z=.045, bevel=.005)


@symbol("oven")
def oven(c):
    m = up(c, 0, 0, 0, 1, -18, 10)
    m.box(0, 0, 0, 1.7, 1.5, .9, "steel", .07)
    m.box(0, .54, .44, 1.6, .28, .05, T(DARK), .02)
    for x in (-.6, -.36, .36, .6):
        m.lathe([(.09, 0), (.08, .07), (.02, .08)], "white", (x, .54, .46), (90, 0, 0), bevel=.015)
    m.box(0, .54, .47, .4, .13, .03, "water", .01)
    m.box(0, -.18, .45, 1.54, 1.04, .08, "white", .04)
    m.slab(rbox(-.62, -.6, .62, .06, .08), .05, T("#FF9A3C", "#D8481A", "#FFD27A"), z=.49, bevel=.015)
    for y in (-.38, -.16):
        m.box(0, y, .53, 1.1, .035, .02, "crust", .008)
    m.tube([(-.56, .2, .6), (.56, .2, .6)], .05, "red")


def pot_(m, x, y, z, r=.3, h=.3, mat="red"):
    m.lathe([(r*.9, 0), (r, .04), (r, h), (r*.94, h+.02), (.02, h+.04)], mat, (x, y, z), bevel=.015)
    m.lathe([(.05, 0), (.06, .05), (.02, .07)], "steel", (x, y+h+.04, z), bevel=.01)
    for s in (-1, 1):
        m.box(x+s*(r+.05), y+h*.72, z, .14, .05, .12, T(DARK), .02)


@symbol("stove")
def stove(c):
    m = up(c, 0, -.12, 0, .96, -18, 14)
    m.box(0, 0, 0, 1.56, 1.3, 1.0, "white", .05)
    for x in (-.62, .62):
        for z in (-.36, .36):
            m.box(x, -.72, z, .14, .18, .14, T(DARK), .02)
    m.box(0, .67, 0, 1.6, .08, 1.04, T(DARK), .03)
    for x in (-.54, -.18, .18, .54):
        m.lathe([(.09, 0), (.08, .07), (.02, .08)], "red", (x, .5, .5), (90, 0, 0), bevel=.015)
    m.slab(rbox(-.58, -.46, .58, .2, .06), .06, T("#FF9A3C", "#D8481A", "#FFD27A"), z=.5, bevel=.02)
    m.tube([(-.52, .3, .6), (.52, .3, .6)], .045, "steel")
    m.lathe([(.26, 0), (.24, .03), (.02, .03)], "orange", (.42, .71, .1), bevel=.01)
    pot_(m, -.36, .72, .0, .32, .3, "blue")


@symbol("cooktop")
def cooktop(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0), 1).pose(("Z", 12), ("X", -40))
    m.slab(rbox(-.94, -.78, .94, .78, .12), .14, T("#3A3F5C"), bevel=.05)
    for x, y, r, hot in ((-.52, .36, .3, 0), (.2, .38, .24, 1), (-.52, -.36, .24, 1), (.2, -.32, .32, 0)):
        for q in (1, .55):
            m.slab(ell(x, y, r*q).difference(ell(x, y, r*q-.09)), .05, paint("red" if hot else "grey"), z=.08, bevel=.018)
    for y in (.48, .16, -.16, -.48):
        m.lathe([(.09, 0), (.08, .08), (.02, .09)], "white", (.72, y, .06), (90, 0, 0), bevel=.015)


@symbol("microwave")
def microwave(c):
    m = up(c, 0, 0, 0, 1, -18, 10)
    m.box(0, 0, 0, 1.86, 1.16, .9, "white", .07)
    m.box(-.24, 0, .44, 1.2, .96, .06, T(DARK), .04)
    m.slab(rbox(-.7, -.3, .22, .3, .06), .04, LIT, z=.47, bevel=.012)
    g = blob((-.52, -.22), (.04, -.22), (.1, -.08), (.06, .1), (-.24, .2), (-.54, .1), (-.58, -.08))
    m.slab(g, .05, "crust", z=.49, bevel=.02)
    m.tube([(.42, -.36, .54), (.42, .36, .54)], .04, "steel")
    m.box(.67, .32, .46, .3, .16, .03, "green", .015)
    for i in range(3):
        for j in range(3):
            m.box(.57+i*.1, .1-j*.13, .46, .07, .09, .03, "blue", .01)
    m.box(.67, -.34, .46, .28, .12, .04, "red", .02)


@symbol("refrigerator")
def fridge(c):
    m = up(c, 0, 0, 0, 1, -22, 8)
    k = T("#9CC9EE")
    m.box(0, -.02, -.06, 1.06, 1.84, .8, k, .07)
    m.box(0, .56, .37, 1.02, .62, .14, k, .05)
    m.box(0, -.36, .37, 1.02, 1.14, .14, k, .05)
    m.tube([(-.38, .4, .5), (-.38, .66, .5)], .045, "white")
    m.tube([(-.38, -.32, .5), (-.38, .08, .5)], .045, "white")
    m.box(.2, .02, .45, .18, .13, .03, "sun", .015, (0, 0, 8))
    m.slab(heart(.2, .66, .1), .04, "red", z=.45, bevel=.015)


def vents(m, x0, x1, y0, n, z, gap=.13, mat=None):
    for i in range(n):
        m.box((x0+x1)/2, y0-i*gap, z, x1-x0, .055, .03, mat or T("#5A6A9C"), .015)


@symbol("air.purifier")
def purifier(c):
    m = up(c, -.28, -.04, 0, 1, -18, 8)
    m.box(0, 0, 0, .96, 1.7, .6, "white", .1)
    m.box(0, .56, .29, .7, .24, .04, "green", .03)
    vents(m, -.32, .32, .22, 6, .31)
    for x in (-.3, .3):
        m.box(x, -.86, .1, .2, .08, .4, T(DARK), .02)
    breeze(c, [((.42, .62), (.58, .7), (.72, .6), (.92, .68)), ((.42, .38), (.58, .46), (.72, .36), (.92, .44)), ((.42, .14), (.58, .22), (.72, .12), (.92, .2))], .07)


@symbol("dehumidifier")
def dehumidifier(c):
    m = up(c, -.1, -.04, 0, 1, -18, 8)
    m.box(0, 0, 0, 1.12, 1.66, .7, "white", .1)
    m.box(-.18, .56, .34, .5, .2, .04, T("#5A6A9C"), .03)
    vents(m, -.4, .4, .2, 3, .36)
    m.box(0, -.48, .34, .84, .46, .05, "water", .04)
    raindrop(c, .56, .42, .7, .46, 0)


def ac_unit(m, w, h):
    m.box(0, 0, 0, w, h, .5, "white", .12)


@symbol("air.conditioner.horizontal")
def ac(c):
    m = up(c, 0, .5, 0, 1, -14, 6)
    ac_unit(m, 1.84, .7)
    m.box(0, -.2, .24, 1.56, .14, .06, T("#4A5A90"), .03)
    m.box(.62, .1, .25, .26, .1, .03, "green", .015)
    for x in (-.42, 0, .42):
        w = np.linspace(-.1, -.86, 24)
        Model(c, 0, 0, .1).tube([(x+.08*math.sin((y+.1)*8), y, 0) for y in w], .075, "water")
    for x, y in ((-.78, -.5), (.78, -.5)):
        small_flake(c, x, y, .1, .19)


@symbol("air.conditioner.vertical")
def ac_tower(c):
    m = up(c, -.46, 0, 0, 1, -14, 6)
    ac_unit(m, .84, 1.84)
    for x in (-.14, .1):
        m.box(x, .02, .25, .13, 1.3, .04, T("#4A5A90"), .03)
    m.box(-.02, .8, .25, .3, .08, .03, "green", .015)
    breeze(c, [[(x, y+.07*s) for x, s in ((.1, 0), (.3, 1), (.5, -1), (.72, 1))] for y in (.42, .14, -.14, -.42)], .085)
    for y in (.72, -.72):
        small_flake(c, .64, y, .1, .22)


def humidifier_body(c, y=0.0, s=1.0):
    m = up(c, 0, y, 0, s, 0, 12)
    m.lathe([(.5, -.9), (.62, -.84), (.72, -.5), (.68, -.16)], "white", bevel=.02, smooth=60)
    m.lathe([(.69, -.18), (.69, -.1), (.02, -.1)], "steel", bevel=.02)
    m.lathe([(.66, -.12), (.58, .2), (.42, .56), (.26, .8), (.18, .84), (.02, .84)], "water", bevel=.02, smooth=60)
    m.lathe([(.13, 0), (.12, .06), (.02, .07)], "green", (0, -.5, .7), (84, 0, 0), bevel=.02)


symbol("humidifier")(lambda c: humidifier_body(c))


@symbol("humidifier.and.droplets")
def humidifier_on(c):
    humidifier_body(c, -.26, .8)
    drops(c, ((-.44, .62), (-.2, .84), (0, .58), (.2, .84), (.44, .62)), .13)


@symbol("humidifier.and.ellipsis")
def humidifier_more(c):
    humidifier_body(c, .24, .8)
    three_dots(c, -.8, .13)


@symbol("humidity")
def humidity(c):
    breeze(c, [((-.92, .5), (-.6, .62), (-.24, .44), (.1, .56), (.5, .7), (.8, .56)), ((-.92, .04), (-.62, .16), (-.3, .0), (.0, .06)), ((-.92, -.42), (-.62, -.3), (-.34, -.46), (-.08, -.4))], .1, "blue")
    raindrop(c, .42, -.24, .4, .62, 0)


def vacuum(c, y=0.0, s=1.0):
    m = Gear(c, 0, y, 0, (30, 0, 0), s)
    m.lathe([(.86, -.22), (.94, -.16), (.94, .1), (.88, .18), (.02, .18)], T("#4A5276"), bevel=.03, n=96)
    m.lathe([(.86, .17), (.84, .22), (.02, .22)], "white", bevel=.02, n=96)
    m.lathe([(.3, .22), (.28, .33), (.02, .34)], "blue", (0, 0, -.24), bevel=.02)
    for x in (-.22, 0, .22):
        m.lathe([(.07, .21), (.06, .26), (.01, .26)], "green" if x == 0 else "steel", (x, 0, .42), bevel=.01)
    m.box(0, -.04, .92, .8, .12, .08, "steel", .03)


symbol("robotic.vacuum")(vacuum)


@symbol("robotic.vacuum.and.arrowtriangle.up")
def vacuum_go(c):
    vacuum(c, -.32, .84)
    glyph(c, poly((-.34, .42), (.34, .42), (0, .94), r=.05), "green")


@symbol("robotic.vacuum.and.ellipsis")
def vacuum_more(c):
    vacuum(c, .22, .9)
    three_dots(c, -.76, .13)


# ---------------------------------------------------------------- fans

def blades(m, r=.9, n=4, mat="blue", z=0, hub=None, depth=.09):
    """Broad swept propeller blades, each pitched a little."""
    g = affinity.scale(blob((.1, -.1), (.4, -.2), (.78, -.2), (.98, .1), (.9, .44), (.6, .5), (.3, .3), (.12, .12)), r, r, origin=(0, 0))
    for i in range(n):
        m.slab(g, depth, mat, loc=(0, 0, z), rot=(-20, 0, i*360/n+20), bevel=.035)
    m.lathe([(r*.25, -.08), (r*.25, .14), (r*.15, .2), (.02, .21)], hub or T(DARK), (0, 0, z), (90, 0, 0), bevel=.02)


def fan(c, x=0, y=0, s=1.0, mat="blue"):
    blades(Gear(c, x, y, 0, (6, -14, 0), s), .98, 4, mat)


symbol("fan", "fanblades")(fan)


def caged(m, r=.7, y=0):
    """Fan in its wire guard."""
    b = Gear(m.c, 0, 0, 0, (0, 0, 0), 1)
    b.root.parent = m.root
    b.root.location = (0, y, 0)
    blades(b, r*.92, 4, "blue")
    b.ring(0, 0, 0, r, .055, "white", (90, 0, 0))
    b.ring(0, 0, .13, r*.62, .018, "white", (90, 0, 0))
    for a in range(0, 360, 45):
        b.tube([(r*q*math.cos(R(a)), r*q*math.sin(R(a)), .19*(1-q*q)) for q in np.linspace(.16, 1, 8)], .016, "white")


@symbol("fan.desk")
def desk_fan(c):
    m = up(c, 0, 0, 0, 1, -14, 8)
    m.lathe([(.44, -.94), (.46, -.88), (.36, -.8), (.02, -.78)], "blue", bevel=.02)
    m.rod((0, -.84, -.05), (0, -.4, -.05), .08, "blue")
    caged(m, .7, .22)


@symbol("fan.floor")
def floor_fan(c):
    m = up(c, 0, 0, 0, 1, -14, 8)
    m.lathe([(.38, -.96), (.4, -.9), (.3, -.85), (.02, -.84)], "blue", bevel=.02)
    m.rod((0, -.9, -.05), (0, .3, -.05), .055, "steel")
    caged(m, .5, .42)


def ceiling_fan(c, light=False):
    m = up(c, 0, 0, 0, 1, 0, -16)
    m.lathe([(.02, .8), (.26, .8), (.2, .93), (.02, .95)][::-1], "steel", bevel=.02)
    m.rod((0, 0, 0), (0, .85, 0), .045, "steel")
    m.lathe([(.14, -.16), (.24, -.1), (.26, .06), (.12, .16), (.02, .17)], "gold", bevel=.02)
    for a in (14, 90+22, 180+14, 270+22):
        t = R(a)
        g = affinity.rotate(rbox(.2, -.13, .94, .13, .1), a, origin=(0, 0))
        m.slab(g, .05, TIMBER, rot=(-90, 0, 0), bevel=.02)
    if light:
        m.ball(0, -.22, 0, (.32, .26, .32), LIT)


symbol("fan.ceiling")(ceiling_fan)


@symbol("fan.and.light.ceiling")
def ceiling_fan_light(c):
    with c.at(0, .08):
        ceiling_fan(c, True)
        rays(Model(c), 0, -.2, .5, .78, (-150, -110, -70, -30), .055)


@symbol("fan.badge.automatic")
def fan_auto(c):
    base(c, fan)
    badge(c, text("A", 0, .02, 1.05), "green")


@symbol("fan.badge.arrow.up.and.down.and.arrow.left.and.right")
def fan_four_ways(c):
    base(c, fan)
    badge(c, moved(MARKS["arrow.4"](), 0, 0, 1.0), "green")


@symbol("fan.oscillation")
def fan_turning(c):
    fan(c, 0, .22, .74)
    g = Gear(c, 0, -.66, .2, (32, 0, 0), 1)
    ringy = lambda a0, a1: arrow([(.74*math.cos(t), .3*math.sin(t)) for t in np.radians(np.linspace(a0, a1, 20))], .13, .36, .26)
    Model(c, 0, -.7, .2, (-6, 8, 0)).slab(union(ringy(258, 212), mirrored(ringy(258, 212))), .16, paint("green"), bevel=.05)


GAUGE = lambda: arrow_free_ring()


def arrow_free_ring():
    return LineString(arc(0, -.04, .84, .84, 235, -55, 60)).buffer(.1)


@when(r"(fan|heat\.waves)\.gauge\.open", lambda m: resolve(m[1]))
def gauged(c, m):
    glyph(c, arrow_free_ring(), "blue", depth=.2)
    draw(c, resolve(m[1]), 0, -.06, .6, .1)


# ---------------------------------------------------------------- heat

symbol("heat.waves")(lambda c: heat(c, (-.58, 0, .58), -.9, .5, .2))


@symbol("heat.waves.and.fan")
def heat_fan(c):
    heat(c, (-.4, 0, .4), .16, .92, .14, head=False)
    fan(c, 0, -.4, .6)


@symbol("vent.heat.waves.upward")
def vent_up(c):
    heat(c, (-.46, 0, .46), -.42, .62, .17)
    m = up(c, 0, -.66, .3, 1, -12, 20)
    m.slab(union(rbox(-.92, -.24, .92, -.06, .05), rbox(-.92, -.24, -.74, .2, .05), rbox(.74, -.24, .92, .2, .05)), .5, "blue", bevel=.05)


@symbol("heat.element.windshield")
def heated_windshield(c):
    m = Gear(c, 0, 0, 0, (-8, 12, 0), 1)
    g = Polygon([*arc(0, -1.5, 2.22, 2.1, 114, 66), *arc(0, -1.3, 1.1, .82, 64, 116)]).buffer(-.02).buffer(.06)
    m.slab(g, .14, T(DARK), bevel=.05)
    m.slab(g.buffer(-.13), .1, CLEAR, z=.05, bevel=.02)
    m.slab(stroke([(-.62, .02), (-.36, .02), (-.24, .3), (-.08, -.2), (.08, .3), (.24, -.2), (.36, .02), (.62, .02)], .12), .1, paint("orange"), z=.12, bevel=.035)


@symbol("fireplace")
def hearth(c):
    m = up(c, 0, 0, 0, 1, -14, 6)
    for s in (-1, 1):
        m.box(s*.62, -.12, 0, .34, 1.42, .5, "#D9603E" and T("#D9603E"), .02)
        for i in range(6):
            m.box(s*.62, -.7+i*.24, .245, .36, .025, .02, "cream", .005)
    m.box(0, .4, 0, 1.3, .4, .5, T("#D9603E"), .02)
    m.box(0, .7, .04, 1.84, .18, .66, TIMBER, .04)
    m.box(0, -.88, .1, 1.84, .12, .8, STONE, .03)
    m.box(0, -.3, -.1, 1.0, 1.1, .1, T("#3A2A3A"), .01)
    for x, a in ((-.12, 12), (.12, -12)):
        m.rod((x-.26, -.74+.004*a, .1), (x+.26, -.74-.004*a, .1), .07, TIMBERDARK)
    with c.at(0, -.3, .4):
        c.depth += .55
        draw(c, "🔥")
        c.depth -= .55


# ---------------------------------------------------------------- water

@symbol("sink")
def sink(c):
    m = up(c, 0, 0, 0, 1, -14, 24)
    m.lathe([(.2, -.92), (.28, -.86), (.2, -.6), (.3, -.5), (.02, -.48)], "white", bevel=.02)
    m.lathe([(.3, -.56), (.7, -.4), (.88, -.06), (.92, 0), (.84, .02), (.6, -.24), (.02, -.3)], "white", bevel=.02, n=90, smooth=50)
    m.lathe([(.01, -.12), (.76, -.12)], "water", bevel=0)
    m.tube(spline([(0, -.02, -.8), (0, .56, -.8), (0, .8, -.62), (0, .8, -.36), (0, .56, -.24)]), .09, "steel")
    for k in (-1, 1):
        m.rod((k*.38, .0, -.76), (k*.38, .18, -.76), .07, "steel")
        m.ball(k*.38, .24, -.76, .1, "blue" if k > 0 else "red")


@symbol("spigot")
def spigot(c):
    m = Gear(c, 0, 0, 0, (4, -14, 0), 1)
    k = "steel"
    m.lathe([(.3, 0), (.3, .12), (.2, .16), (.2, .4), (.02, .4)], k, (-.92, -.02, 0), (0, 0, -90), bevel=.02)
    m.tube(spline([(-.6, -.02, 0), (-.1, 0, 0), (.32, .02, 0), (.6, -.12, 0), (.66, -.4, 0)]), [.2]*56+[.2], k)
    m.lathe([(.24, 0), (.24, .1), (.02, .1)], k, (.66, -.56, 0), bevel=.02)
    m.rod((-.1, .1, 0), (-.1, .52, 0), .12, k, .09)
    m.slab(union(rbox(-.52, -.09, .52, .09, .09), ell(-.42, 0, .13), ell(.42, 0, .13)), .16, "red", loc=(-.1, .6, 0), rot=(14, 0, 0), bevel=.05)
    raindrop(c, .62, -.76, .2, .19, 0)


@symbol("pipe.and.drop")
def leaking_pipe(c):
    m = Gear(c, 0, .42, 0, (10, -14, 0), 1)
    m.rod((-.9, 0, 0), (.9, 0, 0), .2, "steel")
    for x in (-.8, .8):
        m.rod((x-.1, 0, 0), (x+.1, 0, 0), .32, "steel", bevel=.03)
        for a in (30, 90, 150):
            m.ball(x-.1*0, .25*math.sin(R(a)), .25*math.cos(R(a)), .045, T("#5A6A9C"))
    m.slab(poly((-.1, .1), (.02, 0), (-.05, -.03), (.1, -.14), (-.02, -.05), (.04, -.02)).buffer(.012), .04, T(DARK), z=.19, bevel=.01)
    raindrop(c, 0, -.44, .3, .44, 0)


@symbol("sprinkler")
def sprinkler(c, y=0.0, s=1.0):
    m = up(c, 0, y, 0, s, -14, 14)
    m.box(0, -.84, 0, 1.7, .16, .9, GRASS, .06)
    m.rod((0, -.8, 0), (0, -.2, 0), .16, T(DARK))
    m.lathe([(.26, -.24), (.28, -.18), (.28, .1), (.2, .16), (.02, .16)], "blue", bevel=.03)
    m.rod((0, .1, 0), (0, .5, 0), .13, "steel")
    m.lathe([(.22, .44), (.3, .5), (.3, .74), (.2, .84), (.02, .86)], "red", bevel=.03)
    m.box(0, .62, .28, .2, .08, .08, "white", .02)


@symbol("sprinkler.and.droplets")
def sprinkler_on(c):
    sprinkler(c, -.24, .72)
    for i, (x, y) in enumerate(((-.36, .42), (.36, .42), (-.66, .66), (.66, .66), (-.3, .8), (.3, .8), (-.88, .34), (.88, .34), (0, .62))):
        raindrop(c, x, y, .2, .115, (-50 if x > 0 else 50 if x < 0 else 0)*.6)


@symbol("shower.handheld")
def hand_shower(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0), 1)
    m.tube(spline([(-.9, -.92, 0), (-.72, -.5, 0), (-.5, .1, 0), (-.28, .52, 0)]), .1, "steel")
    a, b = np.array((-.4, .66, -.05)), np.array((.0, .3, .22))
    m.turned(a, b, [(.1, 0), (.36, .3), (.4, .6), (.36, .7), (.02, .7)], "steel", smooth=50)
    for i, a_ in enumerate((8, -16, -40, -64)):
        for q in (.52, .78, 1.02):
            x, y = .0+q*math.cos(R(a_)), .3+q*math.sin(R(a_))
            if abs(x) < .95 and y > -.95:
                m.ball(x, y, .3, .06, "water")


@symbol("shower.sidejet")
def side_jet(c):
    m = Gear(c, 0, 0, 0, (6, 20, 0), 1)
    m.rod((-.98, 0, 0), (-.8, 0, 0), .42, "steel", bevel=.03)
    m.rod((-.8, 0, 0), (-.5, 0, 0), .16, "steel")
    m.lathe([(.2, 0), (.42, .12), (.5, .3), (.5, .52), (.42, .58), (.02, .6)], "steel", (-.6, 0, 0), (0, 0, -90), bevel=.02, smooth=50)
    m.lathe([(.38, .56), (.36, .64), (.02, .65)], T(DARK), (-.6, 0, 0), (0, 0, -90), bevel=.01)
    for a in (-32, -11, 11, 32):
        for q in (.36, .62, .88):
            Model(c, .06, 0, .1).ball(q*math.cos(R(a)), q*math.sin(R(a))*1.05, 0, .065, "water")


# ---------------------------------------------------------------- furniture and other household

@symbol("chair.lounge")
def armchair(c):
    m = up(c, 0, -.02, 0, 1, -20, 14)
    k = T("#E8674A")
    m.box(0, .3, -.32, 1.3, 1.1, .34, k, .16)
    m.box(0, -.3, .1, 1.1, .34, .84, k, .12)
    m.box(0, -.52, .06, 1.4, .26, .86, k, .08)
    for x in (-.72, .72):
        m.box(x, -.24, .08, .36, .76, .92, k, .14)
    for x in (-.66, .66):
        m.rod((x, -.6, .36), (x, -.86, .4), .07, TIMBERDARK, .05)


@symbol("cabinet")
def cabinet(c):
    m = up(c, 0, 0, 0, 1, -18, 8)
    m.box(0, .02, 0, 1.2, 1.7, .7, TIMBER, .04)
    m.box(0, .88, 0, 1.32, .1, .8, TIMBERDARK, .03)
    for x in (-.5, .5):
        m.box(x, -.9, .24, .12, .16, .12, TIMBERDARK, .02)
    for k in (-1, 1):
        m.box(k*.285, .02, .35, .54, 1.56, .06, "crust", .02)
        m.box(k*.285, .02, .375, .36, 1.34, .05, TIMBERLIGHT, .02)
        m.ball(k*.09, .02, .43, .06, "gold")


@symbol("table.furniture")
def table_(c):
    m = up(c, 0, .02, 0, 1, -26, 18)
    m.box(0, .34, 0, 1.76, .14, 1.0, "crust", .04)
    m.box(0, .2, 0, 1.56, .16, .82, TIMBER, .02)
    for x in (-.74, .74):
        for z in (-.38, .38):
            m.box(x, -.34, z, .15, 1.24, .15, TIMBER, .03)


@symbol("studentdesk")
def school_desk(c):
    m = up(c, 0, 0, 0, 1, -28, 16)
    for x in (-.46, .46):                                      # chair behind
        m.tube([(x, -.9, -.8), (x, .84, -.92)], .045, "steel")
    m.box(0, .62, -.88, 1.02, .46, .08, "red", .04)
    m.box(0, -.3, -.58, 1.02, .1, .6, "red", .04)
    m.box(0, .1, .26, 1.6, .12, .9, "crust", .04)
    m.box(0, -.04, .22, 1.36, .18, .72, T("#6379B0"), .03)
    for x in (-.68, .68):
        m.tube([(x, -.06, .5), (x, -.92, .62)], .05, "steel")
        m.tube([(x, -.06, -.06), (x, -.92, -.14)], .05, "steel")
        m.tube([(x, -.9, .62), (x, -.9, -.14)], .05, "steel")


@symbol("stairs")
def stairs(c):
    m = up(c, 0, -.02, 0, 1, -30, 16)
    n = 5
    for i in range(n):
        w = 1.5*(n-i)/n
        m.box(.75-w/2, -.8+i*.33, 0, w, .33, .9, "crust" if i % 2 else TIMBERLIGHT, .02)
        m.box(.75-w+.13, -.8+i*.33+.175, 0, .28, .05, .6, "red", .015)


@symbol("hanger")
def hanger(c):
    m = Gear(c, 0, -.12, 0, (6, -16, 0), 1)
    k = TIMBERLIGHT
    m.tube(spline([(0, .18, 0), (0, .42, 0), (.18, .56, 0), (.2, .8, 0), (.0, .96, 0), (-.18, .84, 0)]), .055, "steel")
    m.tube(spline([(0, .16, 0), (.46, -.08, 0), (.86, -.36, 0)]), .1, k)
    m.tube(spline([(0, .16, 0), (-.46, -.08, 0), (-.86, -.36, 0)]), .1, k)
    m.tube([(-.86, -.38, 0), (.86, -.38, 0)], .075, k)


@symbol("lanyardcard")
def lanyard(c):
    m = Gear(c, 0, 0, 0, (4, -16, 0), 1)
    for k in (-1, 1):
        m.slab(poly((k*.5-.08, .98), (k*.5+.08, .98), (k*.02+.08, .5), (k*.02-.08, .5)), .05, "red", z=k*.03, bevel=.012)
    m.slab(rbox(-.12, .4, .12, .58, .05), .1, "steel", bevel=.03)
    ob = m.slab(rbox(-.56, -.94, .56, .48, .1), .1, "white", bevel=.035)
    m.print(ob, [(rbox(-.56, .1, .56, .48, .001), "#4A86E8"), (rbox(-.16, .33, .16, .4, .03), "#FFFFFF"), (union(ell(0, -.12, .15), rbox(-.3, -.52, .3, -.3, .1)), "#7C96CE"),
                 (union(rbox(-.36, -.7, .36, -.63, .03), rbox(-.24, -.83, .24, -.77, .03)), "#98A4C6")])


@symbol("latch.2.case")
def toolcase(c):
    m = up(c, 0, -.08, 0, 1, -18, 14)
    m.tube([(-.34, .48, 0), (-.34, .78, 0), (.34, .78, 0), (.34, .48, 0)], .08, T(DARK))
    m.box(0, -.2, 0, 1.8, .96, .7, "red", .08)
    m.box(0, .38, 0, 1.8, .34, .7, "red", .08)
    m.box(0, .2, 0, 1.82, .05, .72, T(DARK), .01)
    for x in (-.46, .46):
        m.box(x, .16, .37, .26, .34, .08, "steel", .03)


@symbol("level")
def spirit_level(c):
    m = Gear(c, 0, 0, 0, (16, -18, 0), 1)
    m.box(0, 0, 0, 1.86, .7, .34, "sun", .06)
    m.slab(rbox(-.42, -.06, .42, .28, .12), .05, T(DARK), z=.17, bevel=.02)
    ob = m.slab(rbox(-.36, .0, .36, .22, .1), .06, T("#8ADB5C"), z=.2, bevel=.02)
    m.ball(0, .13, .24, (.13, .075, .04), "white")
    for x in (-.18, .18):
        m.box(x, .11, .24, .03, .22, .02, T(DARK), .004)
    for x in (-.68, .68):
        m.slab(ell(x, 0, .15).difference(ell(x, 0, .09)), .05, T(DARK), z=.17, bevel=.015)


# ---------------------------------------------------------------- trays

def basket(c, y=0.0, s=1.0, paper=False):
    from emoji.office import tray
    with c.at(0, y, s):
        tray(c, -.02)
        if paper:
            m = Gear(c, 0, .02, 0, (28, -18, 0), .95)
            for i, k in enumerate(("sun", "white", "white")):
                ob = m.box(0, -.06+i*.14, -.02+i*.02, 1.5, .1, .86, k, .02)
            m.box(0, .32, .1, 1.0, .03, .06, T("#7C96CE"), .008)
            m.box(0, .32, -.1, 1.0, .03, .06, T("#7C96CE"), .008)


symbol("tray")(lambda c: basket(c, .12))
symbol("tray.full")(lambda c: basket(c, .02, 1, True))


@symbol("tray.2")
def two_trays(c):
    basket(c, -.28, .86)
    c.depth += .9
    basket(c, .3, .86)
    c.depth -= .9


# ---------------------------------------------------------------- houses

@symbol("house.lodge")
def lodge(c):
    from emojikit.places import cottage, gable, window, TOWN, WALL
    m = Model(c, 0, .1, 0, TOWN, 1)
    for s in (-1, 1):
        f = gable(m, s*.6, -.62, -.12, .62, .44, .6, .2, TIMBERLIGHT, "red", .06, .07)
        window(m, s*.62, -.38, f, .26, .22)
    f = gable(m, 0, -.62, 0, .92, .62, .8, .44, WALL, "red", .1, .1)
    m.box(0, -.38, f, .32, .48, .06, TIMBERDARK, .015)
    m.box(0, .16, f, .22, .2, .05, PANE, .01)


@symbol("house.and.flag")
def house_flag(c):
    draw(c, "🏠", -.16, -.08, .86)
    m = Gear(c, .72, 0, .5, (4, -14, 0), 1)
    m.rod((0, -.86, 0), (0, .86, 0), .045, "steel")
    m.ball(0, .9, 0, .065, "gold")
    m.surface([[(x*.44-.44, .4+y*.46, .05*math.sin(x*7)) for x in np.linspace(0, 1, 16)] for y in np.linspace(0, 1, 5)], "orange", .04)
