"""Everything on and around a dashboard: tell-tale signs, lights, gauges, thermometers, wheels, windscreens, plugs, fluids, keys, roads."""
from emoji.symbols import HOOK                              # noqa: F401
from emojikit.places import SLATE, clear

from . import flat, resolve, symbol, when                   # noqa: F401
from .carkit import *
from .marks import put

AMBER = "gold"
RUBBER = CHARCOAL
MIDNIGHT = tint("#4A5478", "#282E50", "#7E88B0")
SKYPANE = tint("#CDE9FA", "#86BCE4", "#F8FDFF")

put("degreesign.celsius", lambda: text("°C", 0, 0, 1.2, 1.7))
put("degreesign.fahrenheit", lambda: text("°F", 0, 0, 1.2, 1.6))
put("electronic.toll.collection", lambda: text("ETC", 0, 0, .9, 1.6))
put("exclamationmark.2", lambda: text("!!", 0, 0, 1.2))
put("exclamationmark.3", lambda: text("!!!", 0, 0, 1.2))
put("exclamationmark.questionmark", lambda: text("!?", 0, 0, 1.2, 1.4))


def put_up(c, g, color, z=.3, depth=.2, **k):
    return flatly(c, [(g, color)], z, depth, **k)


# ---------------------------------------------------------------- base pictures with something beside or below them

ALARMED = r"(fuelpump|ev\.charger|steeringwheel|tow\.hitch|traction\.control\.tirepressure|windshield\.(?:front|rear)\.and\.wiper|retarder\.brakesignal\.and)"


@when(ALARMED + r"\.exclamationmark", lambda m: True)
def alarmed(c, m):
    draw(c, resolve(m[1].removesuffix(".and")), -.2, 0, .8)
    beside(c, .84, 1.4, .13)


@when(r"(fuelpump|ev\.charger|steeringwheel)\.arrowtriangle\.(left|right)", lambda m: True)
def towards(c, m):
    q = -1 if m[2] == "left" else 1
    draw(c, resolve(m[1]), -q*.17, 0, .8)
    put_up(c, tri(0 if q > 0 else 180, q*.82, 0, .34), "royal")


# ---------------------------------------------------------------- brake signals: a ring between two brackets

BRACKETS = union(*[stroke(arc(0, 0, .92, .92, a-40, a+40), .13) for a in (0, 180)])
SIGNAL = {None: "red", "1": AMBER, "2": AMBER, "abs": AMBER, "auto": "green", "automatic": "green", "bolt": "orange", "exclamationmark": "red", "fluid": "red",
          "hold": "green", "parkingsign": "red", "retarder": AMBER, "thermometer": "red"}
INNER = {"1": "1", "2": "2", "abs": "ABS", "auto": "A", "automatic": "A", "hold": "H", "parkingsign": "P"}


@when(r"(?:(\w+)\.)?brakesignal(\.dashed)?", lambda m: m[1] in SIGNAL)
def brake(c, m):
    k = AMBER if m[2] else SIGNAL[m[1]]
    br = BRACKETS
    if m[2]:
        br = union(*[LineString(arc(0, 0, .92, .92, a+o-10, a+o+10)).buffer(.07, cap_style="flat") for a in (0, 180) for o in (-32, 0, 32)])
    b = Model(c, 0, 0, 0, (-7, 9, 0), 1)
    b.slab(ell(0, 0, .68), .2, paint(k), bevel=.06)
    b.slab(ell(0, 0, .52), .08, "white", z=.09, bevel=.02)
    b.slab(br, .2, paint(k), bevel=.06)
    ink = "dark" if k == AMBER else k
    n = m[1]
    if n in INNER:
        b.slab(text(INNER[n], 0, 0, .62 if len(INNER[n]) == 1 else .4, .82), .1, paint(ink), z=.15, bevel=.03)
    elif n == "bolt":
        b.slab(moved(MARKS["bolt"](), 0, 0, .6), .1, paint(AMBER), z=.15, bevel=.03)
    elif n == "exclamationmark":
        b.slab(tall_bang(.76, .1), .1, paint(ink), z=.15, bevel=.03)
    elif n == "retarder":
        b.slab(moved(MARKS["infinity"](), 0, 0, .56), .1, paint(ink), z=.15, bevel=.03)
    elif n == "fluid":
        b.slab(fluid(ell(0, 0, .5), -.02, .05), .08, paint("orange"), z=.14, bevel=.03)
    elif n == "thermometer":
        thermo(c, 0, 0, .44, .24, ticks=False)


# ---------------------------------------------------------------- lights

LENS = union(rbox(-.1, -.62, .3, .62, .16), ell(.2, 0, .74, .62).intersection(rbox(.0, -1, 2, 1, .001)))


def lamp(c, color, beams, x=0, y=0, s=1.0, mark=None):
    """A lamp looking left, with its beams."""
    m = Model(c, x, y, 0, (-7, 10, 0), s)
    m.slab(LENS, .3, paint(color), bevel=.09)
    m.slab(LENS.buffer(-.13), .12, tint("#FFF3B8", "#E8BC50", "#FFFFF0"), z=.12, bevel=.05)
    if mark is not None:
        m.slab(mark, .1, paint(color), z=.21, bevel=.03)
    m.slab(beams, .18, paint(color), bevel=.05)
    return m


LEVEL = union(*[stroke([(-.92, y), (-.34, y)], .13) for y in (-.45, -.15, .15, .45)])
DIPPED = union(*[stroke([(-.94, y-.2), (-.34, y)], .13) for y in (-.4, -.1, .2, .5)])
FOG = union(*[stroke([(-.96, y-.02), (-.32, y)], .12) for y in (-.4, 0, .4)], stroke(np.c_[-.64+.07*np.sin(np.linspace(0, 9.4, 40)), np.linspace(-.66, .66, 40)], .11))
DOTS = union(*[ell(-.38-.26*i, y, .1-.015*i) for i in range(3) for y in (-.45, -.15, .15, .45)])
CAP_A = text("A", .34, 0, .62)

symbol("headlight.high.beam")(lambda c: lamp(c, "royal", LEVEL))
symbol("headlight.low.beam")(lambda c: lamp(c, "green", DIPPED))
symbol("headlight.fog")(lambda c: lamp(c, "green", FOG))
symbol("headlight.daytime")(lambda c: lamp(c, "green", DOTS))
symbol("automatic.headlight.high.beam", "auto.headlight.high.beam")(lambda c: lamp(c, "royal", LEVEL, mark=CAP_A))
symbol("automatic.headlight.low.beam", "auto.headlight.low.beam")(lambda c: lamp(c, "green", DIPPED, mark=CAP_A))


@symbol("taillight.fog")
def rear_fog(c):
    m = Model(c, 0, 0, 0, (-7, 10, 0), 1)
    f = lambda g: mirrored(g)
    m.slab(f(LENS), .3, paint("orange"), bevel=.09)
    m.slab(f(LENS.buffer(-.13)), .12, tint("#FFD98A", "#E89A30", "#FFF6D8"), z=.12, bevel=.05)
    m.slab(f(FOG), .18, paint("orange"), bevel=.05)


@symbol("parkinglight")
def side_lights(c):
    m = Model(c, 0, 0, 0, (-7, 10, 0), 1)
    g = moved(LENS, .1, 0, .54)
    rays = union(*[stroke([(.72+.0*a, a*.5), (.95, a*.78)], .11) for a in (-.5, 0, .5)])
    for f in (lambda g: g, lambda g: mirrored(g)):
        m.slab(f(g), .26, paint("green"), bevel=.08)
        m.slab(f(g.buffer(-.09)), .1, tint("#FFF3B8", "#E8BC50", "#FFFFF0"), z=.11, bevel=.04)
        m.slab(f(rays), .16, paint("green"), bevel=.05)


@symbol("warninglight")
def warning_light(c, mark=None):
    m = Gear(c, 0, -.06, 0, (6, -8, 0), 1)
    m.box(0, -.66, 0, .56, .2, .4, "slate" if False else SLATE, .06)
    m.lathe([(.44, -.56), (.46, -.3), (.42, .1), (.3, .32), (.004, .4)], shiny("orange", .5), smooth=180, bevel=0)
    for a in (0, 38, 90, 142, 180):
        p = lambda r: (r*math.cos(math.radians(a)), -.04+r*math.sin(math.radians(a)), 0)
        m.tube([p(.66), p(.9)], .062, "sun")
    if mark is not None:
        m.slab(mark, .1, "white", z=.46, bevel=.04)


symbol("exclamationmark.warninglight")(lambda c: warning_light(c, moved(tall_bang(.6, .085), 0, -.12)))


# ---------------------------------------------------------------- start-stop, axles, tyres, gearbox

@symbol("autostartstop")
def start_stop(c):
    put_up(c, arrow(arc(0, 0, .74, .74, -28, 288, 44), .2, .56, .4), "green", 0, .24)
    put_up(c, text("A", 0, 0, .66), "green", 0, .24)


@symbol("autostartstop.trianglebadge.exclamationmark")
def start_stop_fault(c):
    put_up(c, arrow(arc(0, 0, .78, .78, -28, 288, 44), .18, .5, .36), "green", 0, .24)
    m = Model(c, 0, .04, .1, (-5, 8, 0), .48)
    m.slab(poly((0, .92), (1.04, -.82), (-1.04, -.82), r=.16), .3, paint("yellow"), bevel=.08)
    m.slab(moved(BANG, 0, -.2, .78), .14, paint("dark"), z=.2, bevel=.04)


@when(r"ax[el]{2}\.2(?:\.(driveshaft|front\.and\.rear|front|rear)\.(engaged|disengaged|lock))?", lambda m: True)
def axles(c, m):
    b = Gear(c, 0, 0, 0, (6, -9, 0), 1)
    for y, a in ((.62, 16), (-.62, 0)):
        for q in (-1, 1):
            b.box(q*.68, y, 0, .3, .58, .34, RUBBER, .1, (0, 0, -a))
            b.lathe([(.01, 0), (.1, 0), (.1, .05), (.01, .05)], "steel", (q*.5, y, 0), (0, 0, q*90))
        b.tube([(-.52, y, 0), (.52, y, 0)], .07, "steel")
        b.ball(0, y, 0, .15, "steel")
    b.tube([(0, -.62, 0), (0, .62, 0)], .07, "steel")
    if not m[1]:
        return
    spots = {"driveshaft": [0], "front.and.rear": [.6, -.6], "front": [.6], "rear": [-.6]}[m[1]]
    for y in spots:
        if m[2] == "engaged":
            b.slab(ell(0, y, .27), .2, "white", z=.18, bevel=.06)
            b.slab(ell(0, y, .21), .2, paint("green"), z=.23, bevel=.07)
        elif m[2] == "lock":
            lock(c, 0, y-.02, .4, .5)
        else:
            rimmed(c, moved(CROSS, 0, 0, .48), "red", 0, y, 1, .35, .05)


TIRE = [(-.42, .8), (-.72, .56), (-.78, .1), (-.58, -.42), (-.6, -.62)]


@when(r"(?:(exclamationmark|thermometer|traction\.control)\.)?tirepressure", lambda m: True)
def tyre(c, m):
    """Cross-section of a tyre on the road, the dashboard's pressure warning."""
    b = Model(c, 0, .03, 0, (-7, 10, 0), 1)
    left = spline(TIRE)
    b.slab(union(stroke(left, .2), stroke(left*(-1, 1), .2)), .3, paint(AMBER), bevel=.09)
    b.slab(union(rbox(-.7, -.76, .7, -.52, .07), *[rbox(x-.085, -.94, x+.085, -.6, .03) for x in np.linspace(-.56, .56, 5)]), .34, RUBBER, bevel=.06)
    if m[1] == "exclamationmark":
        b.slab(tall_bang(1.0, .13), .2, paint("red"), z=0, bevel=.06)
    elif m[1] == "thermometer":
        thermo(c, 0, .12, .56, .0)
    elif m[1]:
        b.slab(text("TC", 0, .1, .5, .86), .2, paint("royal"), bevel=.06)


def cog(R_=.94, r=.8, n=14):
    return union(ell(0, 0, r), *[rotated(rbox(-.085, r-.1, .085, R_, .03), i*360/n) for i in range(n)])


@when(r"(?:(exclamationmark|thermometer|fluid)\.)?transmission", lambda m: True)
def gearbox(c, m):
    b = Model(c, 0, 0, 0, (-7, 10, 0), 1)
    b.slab(cog().difference(ell(0, 0, .6)), .3, paint("slate"), bevel=.06)
    if m[1]:
        b.slab(ell(0, 0, .64), .1, "white", bevel=.02)
    if m[1] == "exclamationmark":
        b.slab(tall_bang(.86, .12), .14, paint("red"), z=.12, bevel=.04)
    elif m[1] == "fluid":
        b.slab(fluid(ell(0, 0, .6), .04, .05), .14, paint("orange"), z=.08, bevel=.04)
    elif m[1]:
        thermo(c, 0, 0, .5, .2)


# ---------------------------------------------------------------- thermometers

def thermo(c, x=0, y=0, s=1.0, z=0.0, level=.5, ticks=True, color="red", dots=False):
    """Upright thermometer, 1.86 tall at s = 1, with its scale to the right."""
    m = Gear(c, x - (.14*s if ticks else 0), y, z, (0, -10, 0), s)
    g = union(rbox(-.2, -.7, .2, .92, .2), ell(0, -.58, .34))
    m.slab(g, .3, "white", bevel=.13)
    m.ball(0, -.58, .1, (.23, .23, .14), color)
    top = -.3+level*1.02
    m.tube([(0, -.5, .14), (0, top, .14)], .085, color)
    if ticks:
        for i in range(4):
            m.box(.42, .72-i*.27, 0, .26 if i % 2 == 0 else .18, .085, .16, paint("slate"), .03)
    if dots:
        for i in range(5):
            m.ball(0, .74-i*.2, .15, .035, "steel")
    return m


symbol("thermometer")(lambda c: thermo(c, level=.6, ticks=False))
symbol("thermometer.high")(lambda c: thermo(c, level=1.0, color="red"))
symbol("thermometer.medium")(lambda c: thermo(c, level=.55, color="orange"))
symbol("thermometer.low")(lambda c: thermo(c, level=.1, color=paint("blue")))
symbol("thermometer.variable")(lambda c: thermo(c, level=.42, ticks=False, dots=True))


@symbol("thermometer.and.ellipsis")
def measuring(c):
    thermo(c, 0, .24, .76, ticks=False)
    put_up(c, union(*[ell(x, -.78, .13) for x in (-.4, 0, .4)]), "royal", 0)


def bath(c, y=.12, x=0):
    thermo(c, x, y+.08, .82, level=.8)
    w = union(water(-.92, .92, -.5, .15, .07, 3), water(-.92, .92, -.8, .15, .07, 3))
    put_up(c, w, "#2F9BE8", .35, .18)


symbol("thermometer.and.liquid.waves")(lambda c: bath(c))


@symbol("thermometer.and.liquid.waves.snowflake")
def cold_bath(c):
    bath(c, x=.28)
    seat(c, "❄️", -.46, .4, .48, .0)


@symbol("thermometer.and.liquid.waves.trianglebadge.exclamationmark")
def hot_bath(c):
    bath(c, x=.3)
    small_warning(c, -.46, .4)


def small_warning(c, x, y, s=.44, z=.1):
    m = Model(c, x, y, z, (-5, 8, 0), s)
    m.slab(poly((0, .92), (1.04, -.82), (-1.04, -.82), r=.16), .3, paint("yellow"), bevel=.08)
    m.slab(moved(BANG, 0, -.2, .78), .14, paint("dark"), z=.2, bevel=.04)


@symbol("thermometer.snowflake")
def frost(c):
    thermo(c, -.42, 0, .98, level=.1, ticks=False, color=paint("blue"))
    seat(c, "❄️", .38, .3, .6, .0)


@symbol("thermometer.sun")
def heatwave(c):
    thermo(c, -.42, 0, .98, level=1.0, ticks=False)
    seat(c, "☀️", .38, .3, .6, .0)


@symbol("thermometer.variable.and.figure")
def body_heat(c):
    thermo(c, -.52, 0, .96, level=.5, ticks=False)
    seat(c, "🧍", .4, -.02, .94, .0)


@symbol("thermometer.gauge.open")
def heat_gauge(c):
    gauge(c, 0, needle=False, ticks=False, color="orange", s=1.06, face=False)
    thermo(c, 0, 0, .62)


# ---------------------------------------------------------------- gauges

@symbol("gauge.open")
def gauge_plain(c):
    gauge(c, 0, needle=False, ticks=False, s=1.06, y=-.06)


@when(r"gauge\.open\.with\.lines\.needle\.(\d+)percent(?:\.and\.arrow(triangle|\.trianglehead))?(\.from\.0percent\.to\.50percent)?(\.and\.car)?(\.exclamation)?", lambda m: True)
def gauge_set(c, m):
    q = int(m[1])/100
    if m[4]:
        front(c, BLUE, -.44, .46, .48, -.4)
        gauge(c, q, .14, -.24, .72, .2)
        put_up(c, tri(-135, .82, .56, .22), "royal", .3)
    elif m[5]:
        gauge(c, q, -.2, -.05, .84)
        beside(c, .84, 1.4, .13)
    elif m[3]:
        gauge(c, q, .06, -.04, .74, w=.16)
        put_up(c, arrow(arc(.06, -.04, .9, .9, 232, 96, 40), .1, .32, .24), "royal", 0)
    elif m[2]:
        gauge(c, q, 0, -.08, .88)
        a = math.radians(225-270*q)
        put_up(c, tri(math.degrees(a)+180, .94*math.cos(a)*1.02, -.08+.94*math.sin(a)*1.02+.04, .3), "royal", .1)
    else:
        gauge(c, q, 0, -.04, 1.04)


@symbol("gauge.open.righthalf.dotted.with.needle.and.arrow.trianglehead.backward")
def slower(c):
    m = Model(c, 0, -.06, 0, (-7, 9, 0), .9)
    m.slab(stroke(arc(0, 0, .84, .84, 225, 96, 40), .16), .26, paint("slate"), bevel=.07)
    m.slab(union(*[ell(.84*math.cos(a), .84*math.sin(a), .07) for a in np.radians(np.linspace(72, -45, 7))]), .2, paint("slate"), bevel=.05)
    a = np.radians(135)
    e, n = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    m.slab(Polygon([-.2*e+.1*n, .6*e+.03*n, .6*e-.03*n, -.2*e-.1*n]).buffer(.02), .14, paint("red"), bevel=.04)
    m.slab(ell(0, 0, .17), .2, paint("dark"), z=.04, bevel=.05)
    m.slab(arrow(arc(0, 0, 1.06, 1.06, 40, 82, 14), .1, .34, .26), .2, paint("royal"), bevel=.04)


def bands(c, *spans):
    m = Model(c, 0, -.06, 0, (-7, 9, 0), 1.06)
    for a0, a1, k in spans:
        m.slab(LineString(arc(0, 0, .72, .72, a0, a1)).buffer(.16, cap_style="flat").buffer(-.03).buffer(.03), .28, paint(k), bevel=.07)


symbol("gauge.chart.lefthalf.righthalf")(lambda c: bands(c, (225, 93, "royal"), (87, -45, "slate")))
symbol("gauge.chart.leftthird.topthird.rightthird")(lambda c: bands(c, (225, 138, "green"), (132, 48, "yellow"), (42, -45, "red")))


# ---------------------------------------------------------------- steering wheels

symbol("steeringwheel")(lambda c: steering(c))


@symbol("steeringwheel.and.hands")
def held(c):
    steering(c, 0, 0, .94)
    for q in (-1, 1):
        c.hand("skin0", "fist", q*.72, .1, .34, (0, 180, q*-14), .4, mirror=q < 0)


@symbol("steeringwheel.and.heat.waves")
def warm_wheel(c):
    steering(c, -.1, -.18, .84)
    m = put_up(c, heat((.34, .58, .82), .34, .92, .1, .06), "orange", .4)


@symbol("steeringwheel.and.key")
def ignition(c):
    steering(c, -.1, .1, .9)
    car_key(c, .5, -.42, .56, 0, .5)


@symbol("steeringwheel.and.lock", "steeringwheel.badge.lock")
def wheel_locked(c):
    steering(c, -.08, .1, .9)
    lock(c, .5, -.52, .48, .5)


@symbol("steeringwheel.badge.exclamationmark")
def wheel_fault(c):
    steering(c, -.08, -.08, .9)
    badge(c, BANG, "red", .54, .54)


@symbol("steeringwheel.and.liquid.wave")
def slippery(c):
    steering(c, 0, .16, .82)
    put_up(c, water(-.92, .92, -.82, .16, .08, 3), "#2F9BE8", .1)


@symbol("steeringwheel.arrow.trianglehead.counterclockwise.and.clockwise")
def turning(c):
    steering(c, 0, -.12, .8)
    g = arrow(arc(0, -.12, .92, .92, 112, 152, 14), .13, .4, .3)
    put_up(c, union(g, mirrored(g)), "royal", 0)


@symbol("steeringwheel.road.lane")
def lane_keeping(c, dashed=False):
    put_up(c, union(edge(-1, .5, .88, .72, -.84, dashed=dashed), edge(1, .5, .88, .72, -.84, dashed=dashed)), "slate", -.2, .14)
    steering(c, 0, .0, .54)


symbol("steeringwheel.road.lane.dashed")(lambda c: lane_keeping(c, True))


# ---------------------------------------------------------------- roads

def both_edges(x0=.34, x1=.82, y0=.7, y1=-.84, dashed=False):
    return union(edge(-1, x0, x1, y0, y1, dashed=dashed), edge(1, x0, x1, y0, y1, dashed=dashed))


symbol("lane")(lambda c: put_up(c, union(rbox(-.68, -.9, -.46, .9, .06), rbox(.46, -.9, .68, .9, .06)), "slate", 0))
MIDDLE = union(poly((-.05, .66), (.05, .66), (.06, .32), (-.06, .32)), poly((-.07, .12), (.07, .12), (.085, -.24), (-.085, -.24)), poly((-.1, -.46), (.1, -.46), (.12, -.86), (-.12, -.86)))


def tarmac(c, g, mid):
    m = Model(c, 0, 0, 0, (-14, 8, 0), 1.04)
    m.slab(g, .14, MIDNIGHT, bevel=.05)
    for h in mid[:-1]:
        m.slab(h, .06, "white", z=.075, bevel=.02)
    m.slab(mid[-1], .06, "sun", z=.075, bevel=.02)


def bent(q):
    """A road running away and curving to one side: its surface, edges and dashes."""
    def at(t, u):                                            # u across from -1 to 1, t from near to far
        y = -.9+1.72*t
        x = q*(.6*t**2.0-.18)
        w = .74-.46*t
        return x+u*w, y
    strip = lambda u0, u1, t0, t1: Polygon([at(t, u0) for t in np.linspace(t0, t1, 16)]+[at(t, u1) for t in np.linspace(t1, t0, 16)])
    return strip(-1, 1, 0, 1), [strip(-.92, -.76, .01, .99), strip(.76, .92, .01, .99), union(*[strip(-.07, .07, a, a+.18) for a in (.04, .33, .6, .82)][:4])]


@symbol("road.lanes")
def straight_road(c):
    at = lambda t, u: (u*(.86-.44*t), -.9+1.72*t)
    strip = lambda u0, u1, t0, t1: Polygon([at(t0, u0), at(t1, u0), at(t1, u1), at(t0, u1)])
    tarmac(c, strip(-1, 1, 0, 1), [strip(-.92, -.76, .01, .99), strip(.76, .92, .01, .99), union(*[strip(-.07, .07, a, a+.18) for a in (.04, .33, .6, .82)][:4])])


symbol("road.lanes.curved.left")(lambda c: tarmac(c, *bent(-1)))
symbol("road.lanes.curved.right")(lambda c: tarmac(c, *bent(1)))


@when(r"road\.lane\.arrowtriangle\.2\.(inward|outward)", lambda m: True)
def lane_width(c, m):
    a = 0 if m[1] == "inward" else 180
    put_up(c, moved(both_edges(.24, .62), 0, 0), "slate", 0)
    put_up(c, union(tri(a, -.78, .4, .36), tri(180-a, .78, .4, .36)), "royal", 0)


@when(r"snowflake\.road\.lane(\.dashed)?", lambda m: True)
def icy(c, m):
    put_up(c, both_edges(.46, .84, dashed=bool(m[1])), "slate", -.1, .16)
    seat(c, "❄️", 0, .02, .56, .0)


# ---------------------------------------------------------------- road signs

@symbol("yieldsign")
def give_way(c):
    t = rotated(poly((0, .98), (.98, -.72), (-.98, -.72), r=.13), 180)
    m = Model(c, 0, .1, 0, (-7, 9, 0), 1)
    m.slab(t, .2, paint("red"), bevel=.06)
    m.slab(moved(t, 0, -.055, .66), .1, "white", z=.08, bevel=.03)


@symbol("licenseplate")
def plate_(c):
    m = Model(c, 0, 0, 0, (-7, 10, 0), 1)
    m.slab(rbox(-.96, -.54, .96, .54, .14), .16, paint("royal"), bevel=.05)
    m.slab(rbox(-.86, -.44, .86, .44, .08), .1, "white", z=.06, bevel=.02)
    m.slab(text("AP123", 0, 0, .5, 1.44), .08, paint("royal"), z=.13, bevel=.025)
    for q in (-1, 1):
        for y in (-.36, .36):
            m.ball(q*.77, y, .1, (.045, .045, .03), "steel")


def purse(c, x=0, y=0, s=1.0, color="royal", z=0.0):
    """A free-standing P."""
    m = Model(c, x, y, z, TILT, s)
    m.slab(text("P", 0, 0, 1.3), .28, paint(color), bevel=.08)


@symbol("parkingsign.radiowaves.left.and.right")
def parking_seen(c):
    purse(c, .02, 0, .86)
    put_up(c, union(*[waves(0, 0, a, (.66, .9), 28, .12) for a in (0, 180)]), "blue", 0)


@symbol("parkingsign.radiowaves.down.right.off")
def parking_off(c):
    purse(c, -.24, .32, .86)
    put_up(c, waves(-.1, .4, -40, (.5, .74), 28, .12), "blue", 0)
    off(c, -.72)


@symbol("parkingsign.radiowaves.right.and.safetycone")
def parking_cone(c):
    purse(c, -.56, .14, .9)
    put_up(c, waves(-.52, .2, 4, (.54, .78), 28, .12), "blue", 0)
    cone(c, .58, -.3, .62)


def cone(c, x=0, y=0, s=1.0):
    m = Gear(c, x, y, .3, (12, 0, 0), s)
    m.box(0, -.72, 0, 1.1, .14, .8, "orange", .05)
    m.lathe([(.42, -.66), (.12, .74), (.06, .8), (.004, .8)], "orange", smooth=50)
    for a, b in ((-.3, -.04), (.24, .44)):
        r = lambda v: .42-.3*(v+.66)/1.4+.012
        m.lathe([(r(a), a), (r(b), b)], "white", smooth=50, bevel=.004)


@symbol("parkingsign.steeringwheel")
def self_parking(c):
    purse(c, -.54, .02, 1.0)
    steering(c, .38, -.04, .62, .1)


# ---------------------------------------------------------------- radio masts, sensors

@symbol("antenna.radiowaves.left.and.right")
def mast(c):
    m = Gear(c, 0, 0, 0, (4, -10, 0), 1)
    m.lathe([(.12, -.9), (.05, .2)], "steel", smooth=60)
    m.lathe([(.26, -.92), (.26, -.84), (.1, -.8)], SLATE, bevel=.02)
    m.ball(0, .26, 0, .19, "red")
    put_up(c, union(*[waves(0, .26, a, (.44, .7) if False else (.46, .74), 42, .13) for a in (0, 180)]), "royal", 0)


@symbol("contact.sensor")
def contact(c):
    m = Gear(c, 0, 0, 0, (8, -16, 0), 1)
    m.box(-.36, 0, 0, .58, 1.6, .4, "white", .1)
    m.box(.36, 0, 0, .58, 1.6, .4, "white", .1)
    m.box(-.36, 0, .2, .3, .8, .04, paint("blue"), .04)
    m.box(.36, 0, .2, .3, .8, .04, paint("blue"), .04)
    m.box(0, 0, -.06, .07, 1.86, .3, SLATE, .03)
    m.ball(-.36, .6, .2, (.06, .06, .03), "green")


# ---------------------------------------------------------------- electricity

@symbol("bolt.heart")
def heart_bolt(c):
    draw(c, resolve("heart"), 0, 0, 1)
    rimmed(c, MARKS["bolt"](), "yellow", 0, -.02, .74, .8, .08)


@symbol("bolt.house")
def house_bolt(c):
    draw(c, "🏠", 0, 0, 1)
    rimmed(c, MARKS["bolt"](), "yellow", 0, -.26, .82, .9, .08)


@symbol("bolt.ring.closed")
def charged(c):
    put_up(c, union(ringed(0, 0, .78, .24)), "green", 0, .26)
    put_up(c, moved(MARKS["bolt"](), 0, 0, .8), "yellow", 0, .26)


def block(c, mark="signs", x=0, y=0, s=1.0, z=0.0):
    """A car battery."""
    m = Gear(c, x, y, z, (8, -14, 0), s)
    for q in (-1, 1):
        m.box(q*.5, .6, 0, .36, .26, .34, "steel" if q < 0 else "red", .05)
    m.box(0, -.12, 0, 1.76, 1.28, .62, MIDNIGHT, .1)
    m.box(0, .36, 0, 1.8, .2, .66, paint("red"), .06)
    face = rbox(-.76, -.66, .76, .16, .08)
    m.slab(face, .05, "white", z=.31, bevel=.02)
    if "fluid" in mark:
        m.slab(fluid(face.buffer(-.02), -.2 if mark == "fluid" else -.38, .05), .05, paint("blue"), z=.345, bevel=.02)
    if "signs" in mark:
        y0 = -.12 if "fluid" in mark else -.24
        m.slab(moved(MINUS, -.38, y0, .4), .07, paint("royal"), z=.35, bevel=.025)
        m.slab(moved(PLUS, .38, y0, .4), .07, paint("red"), z=.35, bevel=.025)
    if mark == "bolt":
        m.slab(moved(MARKS["bolt"](), 0, -.25, .62), .08, paint("gold"), z=.36, bevel=.03)
    return m


symbol("minus.plus.batteryblock")(lambda c: block(c))
symbol("bolt.batteryblock")(lambda c: block(c, "bolt"))
symbol("fluid.batteryblock")(lambda c: block(c, "fluid"))
symbol("minus.plus.and.fluid.batteryblock")(lambda c: block(c, "signs fluid"))


def pack(c, x=0, y=0, s=1.0):
    for i in (2, 1, 0):
        block(c, "signs" if i == 0 else "", x+(i*.17-.12)*s, y+(.1-i*.12)*s*(-1), .84*s, -.62*i)


@when(r"minus\.plus\.batteryblock(\.stack)?(?:\.(exclamationmark)|((?:\.(?:and\.)?arrowtriangle\.(?:left|right))+))?", lambda m: m[0] != "minus.plus.batteryblock")
def batteries(c, m):
    paint_ = pack if m[1] else (lambda c, x=0, y=0, s=1.0: block(c, "signs", x, y, s))
    if m[2]:
        paint_(c, 0, -.12, .9)
        rimmed(c, tall_bang(1.1, .14), "red", 0, .32, 1, .8, .07)
    elif m[3]:
        left, right = "left" in m[3], "right" in m[3]
        paint_(c, .17*(left-right), 0, .7 if left and right else .82)
        put_up(c, union(*([tri(180, -.84, 0, .32)] if left else []), *([tri(0, .84, 0, .32)] if right else [])), "royal")
    else:
        paint_(c)


# ---------------------------------------------------------------- charging

def cable(m, mat=RUBBER):
    m.tube([(a, b, 0) for a, b in spline([(.36, -.5), (.62, -.66), (.78, -.4), (.76, .1)])], .055, mat)


@symbol("ev.charger")
def charger(c):
    m = Gear(c, -.06, 0, 0, view(6, 12), .98)
    m.box(-.18, -.88, 0, 1.16, .14, .6, SLATE, .05)
    m.box(-.18, -.02, 0, .96, 1.66, .48, "green", .12)
    m.slab(rbox(-.52, .22, .16, .66, .07), .05, tint("#D8F2FF", "#86BCE4", "#FFFFFF"), z=.24, bevel=.02)
    m.slab(moved(MARKS["bolt"](), -.18, -.28, .56), .08, paint("yellow"), z=.27, bevel=.03)
    cable(m)
    m.slab(union(rbox(.58, .04, .94, .36, .08), rbox(.63, .3, .71, .62, .03), rbox(.81, .3, .89, .62, .03)), .2, "white", bevel=.06)


def pins(form, holes, slots=(), body=MIDNIGHT):
    """The face of a charging connector: holes are (x, y, r), slots are outlines."""
    def fn(c):
        m = Model(c, 0, 0, 0, (-8, 12, 0), 1)
        m.slab(form, .4, body, bevel=.1)
        m.slab(form.buffer(-.1).difference(form.buffer(-.16)), .06, "steel", z=.2, bevel=.02)
        for x, y, r in holes:
            m.slab(ell(x, y, r).difference(ell(x, y, r*.55)), .12, "steel", z=.2, bevel=.03)
            m.slab(ell(x, y, r*.6), .1, paint("gold"), z=.19, bevel=.03)
        for g in slots:
            m.slab(g, .1, "steel", z=.2, bevel=.03)
    return fn


ROUND = ell(0, 0, .92)
FLAT_TOP = ell(0, 0, .92).intersection(rbox(-2, -2, 2, .74, .001)).buffer(-.05).buffer(.05)
TYPE1 = [(-.34, .28, .17), (.34, .28, .17), (0, -.46, .17), (-.46, -.18, .12), (.46, -.18, .12)]
TYPE2 = [(-.24, .42, .11), (.24, .42, .11), (-.5, .0, .16), (0, .0, .16), (.5, .0, .16), (-.26, -.44, .16), (.26, -.44, .16)]
symbol("ev.plug.ac.type.1")(pins(ROUND, TYPE1))
symbol("ev.plug.ac.type.2")(pins(FLAT_TOP, TYPE2))
symbol("ev.plug.ac.gb.t")(pins(FLAT_TOP, [(-.26, .4, .16), (.26, .4, .16), (-.54, -.02, .16), (0, -.02, .16), (.54, -.02, .16), (-.25, -.46, .11), (.25, -.46, .11)], body=tint("#5B66A8")))
symbol("ev.plug.dc.gb.t")(pins(FLAT_TOP, [(-.42, .1, .2), (.42, .1, .2), (0, -.46, .16), (-.2, .5, .09), (.2, .5, .09), (0, .12, .08), (-.42, -.4, .1), (.42, -.4, .1)], body=tint("#5B66A8")))
symbol("ev.plug.dc.chademo")(pins(ROUND, [(-.42, 0, .25), (.42, 0, .25)], [moved(CROSS, 0, y, .2) for y in (.48, -.48)]))


def combo(holes):
    form = union(ell(0, .4, .56), rbox(-.62, -.94, .62, -.2, .32), rbox(-.3, -.4, .3, .2, .05)).buffer(-.05).buffer(.05)
    return pins(form, [(x*.58, .4+y*.58, r*.62) for x, y, r in holes]+[(-.28, -.57, .2), (.28, -.57, .2)])


symbol("ev.plug.dc.ccs1")(combo(TYPE1))
symbol("ev.plug.dc.ccs2")(combo(TYPE2))
NACS = blob((-.6, .74), (0, .8), (.6, .74), (.9, .4), (.8, -.2), (.5, -.72), (0, -.86), (-.5, -.72), (-.8, -.2), (-.9, .4))
symbol("ev.plug.dc.nacs")(pins(NACS, [(-.46, .3, .24), (.46, .3, .24), (0, -.4, .15), (-.36, -.32, .1), (.36, -.32, .1)]))


# ---------------------------------------------------------------- engine and fluids

@symbol("engine.combustion")
def engine(c):
    m = Gear(c, 0, -.02, 0, (12, -18, 0), .96)
    m.box(-.04, -.06, 0, 1.1, .9, .7, "orange", .08)
    m.box(-.04, .48, 0, .84, .26, .56, "steel", .06)
    m.box(-.04, .7, 0, .5, .14, .3, "red", .05)
    m.box(-.7, -.02, 0, .3, .5, .44, SLATE, .06)
    m.box(-.92, -.02, 0, .12, .8, .3, SLATE, .04)
    m.box(.62, -.02, 0, .34, .56, .44, SLATE, .06)
    m.box(.86, -.08, 0, .2, .86, .5, "steel", .06)
    m.box(-.04, -.6, 0, .78, .26, .56, SLATE, .06)
    for i in range(3):
        m.box(-.36+i*.32, -.06, .36, .16, .6, .08, "gold", .03)


GUST = lambda y: [stroke([(-.9, y), (.34, y), *arc(.34, y+.2*np.sign(y or 1), .2, .2, -90*np.sign(y or 1), 130*np.sign(y or 1), 16)], .13)]
FUMES = union(*GUST(.28), *GUST(-.28), stroke([(-.9, 0), (.92, 0)], .13))


@when(r"engine\.emission\.and\.(exclamationmark|filter|drop\.2\.water\.wave\.below)", lambda m: True)
def exhaust(c, m):
    if m[1][0] == "e":
        put_up(c, FUMES.difference(rbox(-.52, -1, -.02, 1, .001)), "slate", 0)
        put_up(c, moved(tall_bang(1.5, .15), -.27, 0), "red", 0)
    elif m[1][0] == "f":
        put_up(c, FUMES, "slate", 0)
        g = Model(c, -.28, 0, .1, (0, 14, 0), 1)
        g.slab(rbox(-.17, -.9, .17, .9, .08), .5, paint("gold"), bevel=.06)
        for y in np.linspace(-.7, .7, 6):
            for x in (-.07, .07):
                g.ball(x, y, .25, .045, CHARCOAL)
    else:
        with c.at(.18, .3, .72):
            put_up(c, FUMES, "slate", 0)
        for x, y, s in ((-.52, .5, .38), (-.28, .1, .28)):
            Model(c, x, y, .4, TILT, 1).slab(drop(0, 0, s), .24, "white" if False else paint("#2F9BE8"), bevel=.08)
        put_up(c, water(-.92, .92, -.72, .17, .09, 3), "#2F9BE8", .1)


@symbol("fluid.coolant")
def coolant(c):
    m = Gear(c, 0, -.08, 0, (8, -14, 0), 1)
    form = rbox(-.86, -.72, .86, .42, .16)
    m.slab(form, .56, SKYPANE, bevel=.12)
    m.slab(fluid(form.buffer(-.1), -.1, .06), .06, paint("#2F9BE8"), z=.28, bevel=.025)
    m.lathe([(.2, .36), (.2, .62)], SKYPANE, (.24, 0, 0))
    m.lathe([(.3, .6), (.3, .84), (.26, .88), (.01, .88)], "red", (.24, 0, 0), bevel=.03)
    m.tube([(-.86, .2, 0), (-.96, .2, 0)], .08, SLATE)


@symbol("fuel.filter.water")
def water_filter(c):
    m = Gear(c, 0, 0, 0, (8, -14, 0), 1)
    m.tube([(-.9, .5, 0), (-.2, .5, 0)], .085, "steel")
    m.tube([(.9, .5, 0), (.2, .5, 0)], .085, "steel")
    m.lathe([(.18, .74), (.18, .92), (.004, .92)], "steel")
    m.lathe([(.56, .3), (.56, .7), (.46, .78), (.004, .78)], SLATE, smooth=50)
    m.lathe([(.12, -.92), (.12, -.66), (.36, -.56), (.52, -.36), (.52, .32)], SKYPANE, smooth=60)
    form = poly((-.44, .22), (.44, .22), (.44, -.34), (.3, -.5), (-.3, -.5), (-.44, -.34), r=.06)
    m.slab(fluid(form, -.02, .05), .1, paint("#2F9BE8"), z=.5, bevel=.04)


@symbol("oilcan")
def oil(c, x=0, y=0, s=1.0, dripping=True):
    m = Gear(c, x, y, 0, (8, 10, 0), s)
    m.slab(poly((-.56, .16), (.24, .16), (.86, .34), (.94, .22), (.3, -.52), (-.56, -.52), r=.05), .5, "red", bevel=.1)
    m.box(-.18, .22, 0, .8, .12, .4, "steel", .04)
    m.lathe([(.08, .26), (.08, .36), (.16, .38), (.16, .46), (.004, .46)], "steel", (-.18, 0, 0))
    m.tube([(a, b, 0) for a, b in spline([(-.54, -.36), (-.86, -.12), (-.9, .16), (-.54, .08)])], .07, "steel")
    if dripping:
        m.slab(drop(.88, -.22, .22), .22, paint("dark"), bevel=.08)


@symbol("oilcan.and.thermometer")
def oil_heat(c):
    oil(c, 0, -.36, .94)
    thermo(c, -.04, .3, .62, .45)


@symbol("fuelpump.thermometer")
def fuel_heat(c):
    draw(c, "⛽", -.26, 0, .84)
    thermo(c, .66, 0, .8, .2, ticks=False)


@symbol("fuelpump.and.filter")
def fuel_filter(c):
    draw(c, "⛽", 0, .3, .68)
    m = Model(c, 0, -.7, .1, (10, 0, 0), 1)
    m.box(0, 0, 0, 1.5, .34, .4, paint("gold"), .06)
    for x in np.linspace(-.6, .6, 6):
        for y in (-.07, .07):
            m.ball(x, y, .2, .045, CHARCOAL)
