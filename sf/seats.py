"""Car seats, the people in them, windscreens, and the levers, keys and fittings of a car."""
from emojikit.figure import person, pose
from emojikit.palette import shiny
from emojikit.places import SLATE

from . import resolve, symbol, when
from .carkit import *
from .dashboard import MIDNIGHT, SKYPANE, beside, put_up, small_warning, thermo      # noqa: F401

AIR = "royal"
LEATHER = tint("#A9663C", "#6E3A1E", "#DDA270")
PIPING = tint("#F1D9B0", "#C89A5C", "#FFF6E0")


# ---------------------------------------------------------------- the seat

def car_seat(c, x=0, y=0, s=1.0, z=0.0, tilt=(8, 20)):
    """A car seat looking left."""
    m = Gear(c, x, y, z, view(*tilt), s)
    m.box(.02, -.86, 0, .9, .12, .6, SLATE, .04)
    m.slab(poly((-.72, -.5), (.44, -.42), (.5, -.82), (-.62, -.84), (-.76, -.7), r=.09), .84, LEATHER, bevel=.12)
    m.slab(poly((.1, -.5), (.3, .36), (.62, .4), (.62, -.7), (.2, -.72), r=.1), .84, LEATHER, bevel=.12)
    m.slab(poly((.34, .44), (.4, .84), (.54, .9), (.66, .82), (.64, .44), r=.07), .5, LEATHER, bevel=.1)
    for q in (-.12, .12):
        m.tube([(.5, .3, q), (.52, .55, q)], .035, "steel")
    m.slab(poly((-.66, -.46), (.12, -.4), (.12, -.52), (-.66, -.58), r=.04), .46, PIPING, bevel=.05)
    m.slab(poly((.06, -.34), (.2, .3), (.34, .3), (.24, -.34), r=.04), .46, PIPING, bevel=.05)
    return m


def fan_shape(r=.9, n=4):
    blade = blob((.02, .08), (.34, .2), (.5, .5), (.36, .84), (0, .92), (-.2, .74), (-.04, .44), (-.08, .2))
    return union(*[rotated(blade, i*360/n) for i in range(n)], ell(0, 0, .2))


def fan(c, x, y, s, z=.3):
    m = Model(c, x, y, z, TILT, s)
    m.slab(fan_shape(), .3, paint("blue"), bevel=.09)
    m.slab(ell(0, 0, .22), .2, "white", z=.14, bevel=.07)


def massage(c, s=1.0):
    m = put_up(c, union(*[stroke(spline([(a, b), (a-.09, b+.16), (a+.03, b+.34), (a+.04, b+.5)]), .11) for a, b in ((-.34, -.12), (-.1, .32))]), "red", .4)


SEAT_SIGNS = {
    "": lambda c: None,
    "and.heat.waves": lambda c: put_up(c, heat((-.76, -.48, -.2), -.24, .5, .11, .07), "orange", .4),
    "fan": lambda c: fan(c, -.48, .4, .5),
    "backrest.up.and.down": lambda c: put_up(c, union(tri(160, -.3, .62, .36), tri(-30, .82, .02, .36)), AIR, .4),
    "forward.and.backward": lambda c: put_up(c, union(tri(180, -.36, -.76, .34), tri(0, .3, -.76, .34)), AIR, .4),
    "up.and.down": lambda c: put_up(c, union(tri(90, -.5, .42, .36), tri(-90, -.5, -.74, .36)), AIR, .4),
    "massage": massage,
}
SEATS = {"": (0, 0, 1), "backrest.up.and.down": (-.08, 0, .96), "forward.and.backward": (0, .22, .76), "up.and.down": (.22, .14, .84)}


@when(r"carseat\.(left|right)(?:\.(.+))?", lambda m: (m[2] or "") in (*SEAT_SIGNS, "1", "2", "3"))
def seats(c, m):
    n = m[2] or ""
    x, y, s = SEATS.get(n, (.12, 0, .98))
    if m[1] == "left":
        car_seat(c, x, y, s)
    else:
        grouped(c, lambda c: car_seat(c, x, y, s), turned=True)
    q = 1 if m[1] == "left" else -1
    if n.isdigit():
        return put_up(c, text(n, -q*.44, .36, .92), AIR, .3)
    if q > 0 or n in ("", "fan"):
        return fan(c, -q*.48, .4, .5) if n == "fan" else SEAT_SIGNS[n](c)
    grouped(c, SEAT_SIGNS[n], turned=True)


# ---------------------------------------------------------------- windscreens

def sector(r0, r1, a, y):
    return Polygon([*arc(0, y, r1, r1, 90+a, 90-a, 30), *arc(0, y, r0, r0, 90-a, 90+a, 20)])


FRONT = sector(.92, 1.86, 30, -1.12).buffer(-.08).buffer(.08)
REAR = rbox(-.92, -.5, .92, .5, .2)
SPRAY = union(*[LineString(p).buffer(.055) for q in (-1, 1) for p in (arc(q*.42, .5, .36, .36, 90-q*60+q*o-12, 90-q*60+q*o+12, 6) for o in (0, 52, 104))])


def screen(c, front, x=0, y=0, s=1.0, wet=False, z=0.0):
    m = Model(c, x, y, z, (-7, 9, 0), s)
    g = FRONT if front else REAR
    m.slab(g, .18, paint("slate"), bevel=.06)
    m.slab(g.buffer(-.11), .1, SKYPANE, z=.06, bevel=.02)
    if wet:
        m.slab(fluid(g.buffer(-.11), (.12 if front else -.06), .05, 2.5), .08, paint("#2F9BE8"), z=.1, bevel=.03)
    return m


def wiper(m, front, y=0):
    a, b = ((-.02, -.72), (-.62, .46)) if front else ((-.02, -.84), (-.66, .44))
    m.slab(stroke([a, b], .1), .12, MIDNIGHT, z=.2, bevel=.04)
    t = lambda k: (a[0]+(b[0]-a[0])*k, a[1]+(b[1]-a[1])*k)
    m.slab(stroke([t(.42), t(1.03)], .17), .1, MIDNIGHT, z=.2, bevel=.04)
    m.slab(ell(*a, .14), .2, "steel", z=.18, bevel=.06)


SCREEN = r"windshield\.(front|rear)\.and\."


@when(SCREEN+r"(fluid|fluid\.and\.spray|heat\.waves|spray|wiper|wiper\.and\.drop|wiper\.and\.spray|wiper\.intermittent)", lambda m: True)
def windscreens(c, m):
    front, what = m[1] == "front", m[2].replace(".and.", " ").split()
    y = -.18 if "spray" in what or "wiper.intermittent" in what else .12 if "wiper" in what else .22 if "heat.waves" in what else 0
    if front:
        y -= .1
    b = screen(c, front, 0, y, .98, "fluid" in what)
    if "heat.waves" in what:
        g = heat((-.44, 0, .44), -.86, .12, .12, .07, .17)
        rimmed(c, g, "red", 0, y+(.12 if front else .06), 1, .3, .05, .12)
    if "wiper" in what or "wiper.intermittent" in what:
        wiper(b, front)
    if "spray" in what:
        top = y+(.72 if front else .46)
        jets = union(*[stroke(arc(q*.46, top-.06, .44, .4, 90-q*(a+20), 90-q*a, 8), .1) for q in (-1, 1) for a in (-56, -8, 40)],
                     rbox(-.055, top-.36, .055, top-.12, .05), rbox(-.055, top-.02, .055, top+.22, .05))
        put_up(c, jets, "#2F9BE8", .3)
    if "drop" in what:
        Model(c, .48, y+(.5 if front else .42), .4, TILT, 1).slab(drop(0, 0, .42).buffer(.05), .2, "white", bevel=.07)
        Model(c, .48, y+(.5 if front else .42), .5, TILT, 1).slab(drop(0, 0, .42), .24, paint("#2F9BE8"), bevel=.09)
    if "wiper.intermittent" in what:
        top = y+(.9 if front else .72)
        put_up(c, union(*[rbox(x-.17, top-.055, x+.17, top+.055, .05) for x in (-.69, -.23, .23, .69)]), AIR, .1)


# ---------------------------------------------------------------- people in seats, from the side

RIDER = pose((.3, -.42), (.52, .1), -90, s=.96, look=(-78, 0, 0), armL=[(.42, -.24), (.12, -.3)], armR=[(.4, -.22), (.1, -.26)],
             legL=[(-.16, -.2), (-.52, -.68)], legR=[(-.16, -.2), (-.52, -.68)], toeL=(-.8, .5), toeR=(-.8, .5))
SHADE = tint("#6E79A6")


def rider(c, x=0, y=0, s=1.0, belt=False):
    """Someone leaning back in a car seat, looking left, in the right half of the picture."""
    with c.at(x, y, s):
        person(c, RIDER, "skin0", "person", dict(top="blue"), style="short")
        m = Gear(c, 0, 0, -.12, (0, 0, 0), 1)
        m.slab(stroke([(.56, -.62), (.84, .06)], .2), .5, SHADE, bevel=.08)
        m.slab(stroke([(.0, -.66), (.52, -.7)], .2), .5, SHADE, bevel=.08)
        if belt:
            m.tube([(.62, .02, .36), (.5, -.14, .42), (.3, -.36, .42), (.2, -.5, .36)], .045, "orange")


def pointing(a, x, y, L=.62, w=.14, h=.4):
    """A whole arrow of length L centred on (x, y) pointing to a degrees."""
    l = h*.72
    return moved(rotated(arrow([(-L/2, 0), (L/2-l, 0)], w, h, l), a), x, y)


def flows(way, x=-.46, y=.46, k=1.0):
    """Arrows for where the air goes, in a field centred on (x, y)."""
    P = lambda a, dx, dy, L=.6: moved(pointing(a, dx, dy, L), x, y, k)
    U, D, M = "upper", "lower", "middle"
    S = {D: [P(-90, .06, 0, .8)], M: [P(0, .06, 0, .8)], U: [P(90, .06, 0, .8)],
         "middle.and.lower": [P(0, .16, .18, .72), P(-90, -.28, -.2, .62)],
         "middle.and.lower.angled": [P(0, .14, .2, .72), P(-45, -.2, -.2, .56)],
         "upper.and.lower": [P(90, 0, .28, .48), P(-90, 0, -.28, .48)],
         "upper.and.middle": [P(90, -.24, .16, .58), P(0, .2, -.12, .6)],
         "upper.and.middle.and.lower": [P(90, -.26, .3, .46), P(0, .2, 0, .56), P(-90, -.26, -.3, .46)],
         "lower.angled.and.upper.angled": [P(-45, -.1, .26, .56), P(45, -.1, -.26, .56)],
         "upper.angled.and.lower.angled": [P(45, -.1, .26, .56), P(-45, -.1, -.26, .56)],
         "upper.angled.and.dottedline.and.lower.angled": [P(45, -.2, .26, .52), P(-45, -.2, -.26, .52), *[moved(ell(u, v, .075), x, y, k) for u, v in ((.12, .42), (.3, .18), (.3, -.12), (.14, -.38))]],
         "upper.angled.and.middle": [P(45, -.2, .28, .54), P(0, .12, -.12, .7)],
         "upper.angled.and.middle.and.lower.angled": [P(45, -.24, .34, .5), P(0, .16, 0, .62), P(-45, -.24, -.34, .5)]}
    return union(*S[way])


FLOW = r"(?:(?:upper|lower|middle|dottedline|windshield)(?:\.angled)?(?:\.and\.)?)+"
SIDE_FIG = r"figure\.seated\.side(?:\.(left|right))?"


def sit(c, q, **k):
    if q > 0:
        rider(c, **k)
    else:
        grouped(c, lambda c: rider(c, **k), turned=True)


def side_by(c, q, g, color=AIR, z=.3):
    put_up(c, g if q > 0 else mirrored(g), color, z)


@when(SIDE_FIG, lambda m: True)
def seated(c, m):
    sit(c, -1 if m[1] == "right" else 1, x=-.24, y=.12, s=1.12)


@when(SIDE_FIG+rf"\.air(?:\.distribution)?\.({FLOW}|indirect)", lambda m: True)
def aired(c, m):
    q = -1 if m[1] == "right" else 1
    sit(c, q, x=.04, y=-.04)
    if m[2] == "indirect":
        side_by(c, q, arrow(spline([(-.92, .3), (-.66, .36), (-.4, .68), (-.12, .74)]), .14, .42, .3))
    elif m[2] == "windshield":
        mini_screen(c, -q*.56, .62, .44)
        side_by(c, q, pointing(90, -.56, .08, .5))
    else:
        side_by(c, q, flows(m[2], -.5, .46, 1.0))


def mini_screen(c, x, y, s):
    b = screen(c, True, x, y, s)
    b.slab(heat((-.4, 0, .4), -.72, .2, .15, .08), .1, paint("red"), z=.16, bevel=.04)


@when(SIDE_FIG+rf"\.windshield\.front\.and\.heat\.waves(?:\.air\.distribution\.({FLOW}))?", lambda m: True)
def defrosted(c, m):
    q = -1 if m[1] == "right" else 1
    if m[2]:
        sit(c, q, x=.14, y=-.16, s=.86)
        mini_screen(c, -q*.62, .62, .38)
        side_by(c, q, flows(m[2], -.02, .52, .78) if m[2] in ("lower", "middle", "upper") else flows(m[2], -.06, .46, .74))
    else:
        sit(c, q, x=.04, y=-.04)
        mini_screen(c, -q*.46, .5, .56)


@when(SIDE_FIG+r"\.airbag\.(on|off)(\.2)?", lambda m: True)
def airbag(c, m):
    q = -1 if m[1] == "right" else 1
    sit(c, q, x=.04, y=-.04, belt=True)
    bag(c, -q*.52, .46, .44, m[2] == "on")
    if m[3]:
        rimmed(c, text("2", 0, 0, .56), "red" if m[2] == "off" else AIR, q*.72, -.62, 1, .7, .06)


def bag(c, x, y, s, on):
    if on:
        Gear(c, x, y, .1, TILT, 1).pillow(ell(0, 0, s), "white", s*1.1)
    else:
        m = Model(c, x, y, .1, TILT, s)
        m.slab(ell(0, 0, .8), .2, "white", bevel=.06)
        m.slab(union(ringed(0, 0, .86, .24), *[rotated(rbox(-.84, -.11, .84, .11, .02), a) for a in (45, -45)]), .3, paint("red"), bevel=.09)


@when(SIDE_FIG+r"\.(automatic|fan|steeringwheel)", lambda m: True)
def driver(c, m):
    q = -1 if m[1] == "right" else 1
    sit(c, q, x=.04, y=-.04)
    if m[2] == "automatic":
        put_up(c, text("A", -q*.48, .44, .9), "green", .2)
    elif m[2] == "fan":
        fan(c, -q*.48, .46, .48)
    else:
        def column(c):
            b = Gear(c, 0, 0, .1, (0, -14, 0), 1)
            b.tube([(-.92, .1, 0), (-.52, .28, 0)], .08, SLATE)
            b.tube([(-.62, .62, 0), (-.4, -.06, 0)], .075, RIM)
            put_up(c, union(tri(125, -.26, .74, .3), tri(-25, -.06, .3, .3)), AIR, .2)
        grouped(c, column, turned=q < 0)


@symbol("figure.seated.side.right.child.lap")
def on_a_lap(c):
    def scene(c):
        with c.at(-.1, .04, 1.02):
            person(c, pose((.36, -.36), (.42, .2), -90, s=.92, look=(-78, 0, 0), armL=[(.3, -.14), (-.02, -.12)], armR=[(.3, -.12), (-.02, -.1)],
                           legL=[(-.18, -.34), (-.26, -.78)], legR=[(-.18, -.34), (-.26, -.78)], toeL=(-1, 0), toeR=(-1, 0)), "skin0", "person", dict(top="blue"), style="short")
            person(c, pose((.02, -.14, .1), (.04, .14, .1), -90, s=.52, look=(-70, 0, 0), armL=[(-.06, .02, .2), (-.18, -.04, .2)], armR=[(-.06, .02, 0), (-.18, -.04, 0)],
                           legL=[(-.2, -.14, .16), (-.24, -.34, .16)], legR=[(-.2, -.14, .04), (-.24, -.34, .04)], toeL=(-1, 0), toeR=(-1, 0)), "skin0", "person", dict(top="red"), style="short")
            m = Gear(c, 0, 0, -.12, (0, 0, 0), 1)
            m.slab(stroke([(.66, -.5), (.72, .3)], .2), .5, SHADE, bevel=.08)
            m.slab(stroke([(.02, -.6), (.6, -.6)], .2), .5, SHADE, bevel=.08)
    grouped(c, scene, turned=True)


# ---------------------------------------------------------------- people in seats, from the front

BELTED = pose((0, -.34), (0, .22), 0, s=1.02, armL=[(.36, -.08, .05), (.4, -.42, .16)], armR=[(-.36, -.08, .05), (-.4, -.42, .16)],
              legL=[(.17, -.42, .5), (.17, -.86, .5)], legR=[(-.17, -.42, .5), (-.17, -.86, .5)])


def belted(c, x=0, y=0, s=1.0):
    with c.at(x, y, s):
        person(c, BELTED, "skin0", "person", dict(top="blue"), style="short")
        m = Gear(c, 0, 0, 0, (0, 0, 0), 1)
        m.box(0, -.1, -.3, .84, 1.0, .2, SHADE, .1)
        m.tube([(.3, .22, .0), (.2, .1, .17), (.02, -.1, .24), (-.16, -.28, .22), (-.28, -.38, .1)], .055, "orange")
        m.tube([(-.28, -.36, .08), (-.12, -.36, .22), (.12, -.36, .22), (.28, -.36, .08)], .05, "orange")


symbol("figure.seated.seatbelt")(lambda c: belted(c, 0, .02, 1.0))


@when(r"figure\.seated\.seatbelt\.and\.airbag\.(on|off)", lambda m: True)
def bagged(c, m):
    belted(c, -.38, -.02, .94)
    bag(c, .54, .4, .4, m[1] == "on")


@when(r"figure\.seated\.seatbelt\.left\.drive\.seats\.(\d(?:\.\d)*)", lambda m: True)
def rows_of_seats(c, m):
    belted(c, -.46, -.02, .92)
    rows = [int(n) for n in m[1].split(".")]
    k = Model(c, .52, 0, .1, TILT, 1)
    pitch = .42 if len(rows) == 3 else .5
    top = pitch*(len(rows)-1)/2-.08
    k.slab(moved(poly((-.2, 0), (.2, 0), (0, .15), r=.02), 0, top+pitch*.62), .16, paint("royal"), bevel=.04)
    for i, n in enumerate(rows):
        for j in range(n):
            w = .29
            x, y = (j-(n-1)/2)*.32, top-i*pitch
            k.slab(rbox(x-w/2, y-.17, x+w/2, y+.17, .07), .2, paint("green" if i == 0 and j == 0 else "slate"), bevel=.05)
            k.slab(rbox(x-w/2+.075, y-.1, x+w/2-.075, y+.05, .03), .06, "white", z=.1, bevel=.02)


@when(r"figure\.child\.and\.lock(\.open)?", lambda m: True)
def child_lock(c, m):
    lock(c, .34, -.06, .82, -.1, bool(m[1]))
    child = pose((-.4, -.36), (-.4, -.06), 0, s=.66, armL=[(-.2, -.1), (-.04, -.2)], armR=[(-.6, -.1), (-.76, -.2)], legL=[(-.32, -.6), (-.3, -.82)], legR=[(-.48, -.6), (-.5, -.82)])
    c.depth += .55
    person(c, child, "skin0", "person", dict(top="red"), style="short")
    c.depth -= .55


# ---------------------------------------------------------------- pedals and levers

def pedal(g, rows, w):
    def fn(c):
        m = Gear(c, 0, 0, 0, (-12, 16, 0), 1)
        m.slab(g, .26, "steel", bevel=.08)
        m.slab(g.buffer(-.1), .12, RUBBER, z=.11, bevel=.04)
        for y, a, b in rows:
            m.slab(rbox(a, y-.055, b, y+.055, .05), .1, tint("#7580A8"), z=.18, bevel=.04)
    return fn


RUBBER = CHARCOAL
symbol("pedal.brake")(pedal(poly((-.9, .62), (.9, .74), (.76, -.7), (-.74, -.7), r=.18), [(y, -.62+.06*i, .62-.05*i) for i, y in enumerate((.38, .12, -.14, -.4))], .1))
symbol("pedal.clutch")(pedal(poly((-.6, .86), (.6, .86), (.7, -.86), (-.7, -.86), r=.2), [(y, -.42, .42) for y in (.5, .18, -.14, -.46)], .1))
symbol("pedal.accelerator")(pedal(poly((-.5, .92), (.5, .92), (.5, -.92), (-.28, -.92), (-.28, -.1), (-.56, .24), r=.14), [(.62, -.3, .3), (.32, -.3, .3), (.02, -.14, .3), (-.28, -.06, .3), (-.58, -.06, .3)], .1))


@when(r"paddleshifter\.(left|right)", lambda m: True)
def paddle(c, m):
    q = 1 if m[1] == "left" else -1
    f = (lambda g: g) if q > 0 else mirrored
    b = Model(c, 0, 0, 0, (-6, 14*q, 0), 1)
    blade = Polygon(spline([(-.02, .94), (.3, .8), (.2, .44), (.12, 0), (.18, -.5), (.24, -.7), (-.12, -.94), (-.36, -.66), (-.52, 0), (-.36, .6)], closed=True)).buffer(-.03).buffer(.03)
    b.slab(f(moved(rbox(.0, -.24, .56, .14, .07), 0, 0)), .22, SLATE, z=-.06, bevel=.07)
    b.slab(f(blade), .24, "steel", bevel=.1)
    b.slab(f(moved(MINUS if q > 0 else PLUS, -.16, .1, .3)), .08, paint("red" if q > 0 else "green"), z=.12, bevel=.03)


@symbol("gearshift.layout.sixspeed")
def six_speeds(c):
    m = Model(c, 0, 0, 0, (-7, 10, 0), 1)
    m.slab(rbox(-.96, -.86, .96, .86, .24), .2, MIDNIGHT, bevel=.06)
    m.slab(union(*[stroke([(x, -.56), (x, .56)], .14) for x in (-.6, 0, .6)], stroke([(-.6, 0), (.6, 0)], .14)), .1, "white", z=.1, bevel=.03)
    m.ball(-.6, .52, .24, .17, "red")


@symbol("glowplug")
def coil(c):
    m = Gear(c, 0, 0, 0, (-6, 14, 0), 1)
    t = np.linspace(0, 1, 160)
    a = 2*math.pi*(t*2+0)
    x = -.95+1.9*t+.34*np.sin(a)*np.sin(math.pi*t)**.2
    y = .56*np.cos(a) - .06
    m.tube(np.c_[x, y, .16*np.sin(a)], .085, "orange")


@symbol("horn")
def horn(c, x=0, s=1.0):
    m = Gear(c, x, 0, 0, (6, 16, 4), s)
    m.turned((-.8, 0, 0), (.95, 0, 0), np.maximum([*spline([(.16, 0), (.18, .14), (.14, .28), (.15, .8), (.28, 1.3), (.62, 1.74)]), (.55, 1.74), (.24, 1.34), (.01, 1.2)], (.004, -9)), "gold", smooth=70)
    m.ball(-.86, 0, 0, .16, "red")
    m.tube([(a, b, 0) for a, b in spline([(-.44, -.06), (-.5, -.4), (-.2, -.5), (.04, -.4), (.0, -.08)])], .06, "steel")


@symbol("horn.blast")
def honk(c):
    horn(c, -.24, .76)
    put_up(c, union(*[stroke([(.66, a*.4), (.94, a*.72)], .12) for a in (-1, 0, 1)]), "red", 0)


@symbol("heater.vertical")
def heater(c):
    m = Gear(c, -.4, 0, 0, (6, 16, 0), 1)
    m.box(0, 0, 0, .8, 1.84, .4, "white", .1)
    for x in (-.14, .14):
        for y in (-.56, 0, .56):
            m.slab(rbox(x-.055, y-.2, x+.055, y+.2, .05), .05, paint("orange"), z=.21, bevel=.02)
    t = np.linspace(0, 1, 30)
    put_up(c, union(*[stroke(np.c_[.2+.7*t, y+.08*np.sin(t*2*math.pi)], .12) for y in (-.3, 0, .3)]), "orange", 0)


@symbol("suspension.shock")
def shock(c):
    m = Gear(c, 0, 0, 0, (4, -10, 14), 1)
    m.ring(0, .8, 0, .11, .06, "steel", (90, 0, 0))
    m.ring(0, -.8, 0, .11, .06, "steel", (90, 0, 0))
    m.lathe([(.09, -.1), (.09, .7)], "steel")
    m.lathe([(.17, -.68), (.2, -.62), (.2, .02), (.14, .06)], SLATE, bevel=.02)
    m.lathe([(.38, -.5), (.38, -.4)], "steel", bevel=.02)
    m.lathe([(.38, .56), (.38, .66)], "steel", bevel=.02)
    m.coil((0, -.36, 0), (0, .54, 0), .3, .07, "red", 5)


@symbol("tow.hitch")
def hitch(c):
    m = Gear(c, 0, 0, 0, (10, -8, 0), 1)
    m.slab(stroke([(-.8, .32), (-.42, .32), (-.06, -.36), (.8, -.36)], .26), .4, SLATE, bevel=.09)
    m.lathe([(.12, -.66), (.12, -.5)], "steel", (.36, 0, 0))
    m.lathe([(.22, -.68), (.22, -.5)], "steel", (.36, 0, 0), bevel=.02)
    m.lathe([(.26, -.24), (.26, -.18), (.15, -.12), (.15, .14)], "steel", (.36, 0, 0), smooth=50)
    m.ball(.36, .38, 0, .38, shiny("steel", .6))


@symbol("entry.lever.keypad")
def keypad(c):
    m = Gear(c, 0, 0, 0, (4, -14, 0), 1)
    m.box(-.06, 0, 0, 1.06, 1.84, .26, "steel", .12)
    m.slab(rbox(-.46, .02, .34, .78, .06), .06, MIDNIGHT, loc=(0, 0, .13), bevel=.02)
    for x in (-.3, -.06, .18):
        for y in (.64, .4, .16):
            m.ball(x, y, .16, (.085, .085, .05), "white")
    m.slab(ell(.0, -.42, .24), .16, "gold", z=.18, bevel=.05)
    m.slab(rbox(-.06, -.53, .8, -.31, .1), .16, "gold", z=.32, bevel=.06)


@when(r"pedestrian\.gate\.(open|closed)(\.trianglebadge\.exclamationmark)?", lambda m: True)
def gate(c, m):
    k = .88 if m[2] else 1
    b = Gear(c, -.06 if m[2] else 0, .06 if m[2] else 0, 0, (8, -10, 0), k)
    shut = m[1] == "closed"
    for x in (-.86, .86):
        b.box(x, 0, 0, .14, 1.84, .16, "steel", .04)
    for i, y in enumerate((.6, .2, -.2, -.6)):
        if shut:
            b.box(0, y, 0, 1.56, .28, .1, "red" if i % 2 == 0 else "white", .04)
        else:
            t = y*.86
            b.slab(poly((.76, y-.13), (.76, y+.13), (-.02, y*.8+.09), (-.02, y*.8-.09), r=.03), .1, "red" if i % 2 == 0 else "white", loc=(0, 0, 0), bevel=.035)
    if m[2]:
        small_warning(c, .54, -.52, .46, .6)


# ---------------------------------------------------------------- keys

@symbol("key.2.on.ring")
def bunch(c):
    m = Gear(c, 0, 0, 0, (0, -10, 0), 1)
    m.ring(0, .6, 0, .27, .05, "steel", (90, 0, 0))
    key_(m, -.3, -.16, .0, .68, "gold", -20)
    key_(m, .3, -.16, .12, .68, "steel", 20)


symbol("key.horizontal")(lambda c: car_key(c, -.0, 0, 1.0, -90, 0))
FOBWAVES = waves(-.1, 0, 0, (.56, .84), 34, .13)


@symbol("key.radiowaves.forward")
def key_radio(c):
    car_key(c, -.42, 0, .96, 0, 0)
    put_up(c, moved(FOBWAVES, .1, .42), AIR, 0)


def hotel_card(c, x=0, y=0, s=1.0):
    m = Model(c, x, y, 0, (-6, 14, 0), s)
    m.slab(rbox(-.6, -.92, .6, .92, .16), .16, paint("royal"), bevel=.05)
    m.slab(rbox(-.5, -.82, .5, .82, .1), .06, "white", z=.07, bevel=.02)
    m.slab(rbox(-.16, .62, .16, .7, .04), .05, paint("slate"), z=.1, bevel=.02)
    g = Gear(c, x, y-.06*s, .16*s, (-6, 14, 0), s)
    key_(g, 0, 0, 0, .58, "gold", 0)


symbol("key.card")(lambda c: hotel_card(c))


@symbol("key.car.radiowaves.forward")
def card_radio(c):
    hotel_card(c, -.34, 0, .98)
    put_up(c, moved(FOBWAVES, .06, 0), AIR, 0)


@symbol("key.sensor.tag.radiowaves.left.and.right")
def tagged(c):
    m = Model(c, 0, 0, 0, (-6, 9, 0), 1)
    m.slab(ell(0, 0, .58), .2, paint("royal"), bevel=.07)
    m.slab(ell(0, 0, .48), .1, "white", z=.07, bevel=.03)
    car_key(c, 0, 0, .4, 0, .22)
    put_up(c, union(*[waves(0, 0, a, (.74, .93), 27, .1) for a in (0, 180)]), AIR, 0)


# ---------------------------------------------------------------- warnings on things

@symbol("exclamationmark.lock")
def lock_warned(c):
    m = Gear(c, 0, -.3, 0, (4, -14, 0), 1)
    padlock(m, 0, 0, 0, 1.1, "gold", False, False)
    m.slab(moved(tall_bang(.72, .1), 0, 0), .1, paint("red"), z=.3, bevel=.04)


@symbol("exclamationmark.magnifyingglass")
def looked_into(c):
    draw(c, "🔍", 0, 0, 1)
    rimmed(c, tall_bang(.78, .11), "red", -.2, .2, 1, .3, .05)


@symbol("exclamationmark.triangle.text.page")
def warned_page(c):
    page(c, [(rbox(-.4, -.32, .4, -.22, .04), "#98A4C6"), (rbox(-.4, -.56, .16, -.46, .04), "#98A4C6")])
    small_warning(c, 0, .28, .4, .2)


@symbol("automatic")
def automatic(c):
    put_up(c, text("A", 0, 0, 1.5), "green", 0, .3)


@symbol("bolt.badge.automatic")
def auto_flash(c):
    base(c, "⚡")
    badge(c, text("A", 0, .04, .98), "green")
