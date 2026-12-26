"""Cars: from the side, from above, from behind and from the front, with whatever a dashboard says about them."""
from . import symbol, when
from .carkit import *

KINDS = {"car": "car", "suv": "suv", "convertible": "convertible", "truck.pickup": "pickup", "truck": "pickup", "pickup": "pickup"}
KIND = r"(car|suv|convertible|truck\.pickup|truck|pickup)\.side"


# ---------------------------------------------------------------- from the side

VIEWS = {}


def aspect(*names):
    def deco(fn):
        for n in names:
            VIEWS[n] = fn
        return fn
    return deco


@when(KIND + r"(?:\.(.+))?", lambda m: (m[2] or "") in VIEWS)
def from_side(c, m):
    VIEWS[m[2] or ""](c, KINDS[m[1]])


def middle(k):
    return .06 if k in ("suv", "pickup") else .0


@aspect("")
def plain_side(c, k):
    side(c, k, 0, -middle(k), .93)


UTURN = arrow([(.3, .18), (-.22, .18), *arc(-.22, .0, .18, .18, 90, 270, 12), (.12, -.18)], .12, .36, .26)


@aspect("air.circulate")
def circulate(c, k):
    m = side(c, k, 0, -middle(k), .93)
    rim = moved(UTURN, .04, .1, 1.24)
    m.slab(rim.buffer(.05), .08, "white", z=WIDE/2+.02, bevel=.03)
    m.slab(rim, .1, paint("royal"), z=WIDE/2+.06, bevel=.035)


@aspect("air.fresh")
def fresh(c, k):
    m = side(c, k, 0, -.1, .93)
    g = arrow(spline([(-.98, .74), (-.66, .5), (-.34, .16), (.1, .04)]), .13, .4, .3)
    m.slab(g.buffer(.05), .08, "white", z=WIDE/2+.02, bevel=.03)
    m.slab(g, .1, paint("royal"), z=WIDE/2+.06, bevel=.035)


@aspect("and.exclamationmark")
def warned(c, k):
    side(c, k, 0, -.18, .9)
    rimmed(c, tall_bang(1.15, .15), "red", 0, .3, z=.8)


@aspect("arrow.left.and.right")
def back_and_forth(c, k):
    side(c, k, 0, .18, .86)
    flatly(c, [(arrow([(-.5, -.74), (.5, -.74)], .15, .42, .32, both=True), "blue" if k != "car" else "royal")], .2)


def lift(c, k, up, down):
    m = side(c, k, 0, .14 if down else -middle(k), .86 if down else .93)
    if up:
        m.slab(tri(90, .02, .06, .34).buffer(.05), .08, "white", z=WIDE/2+.02, bevel=.03)
        m.slab(tri(90, .02, .06, .34), .1, paint("royal"), z=WIDE/2+.07, bevel=.035)
    if down:
        flatly(c, [(tri(-90, 0, -.68, .42), "royal")], .3)


aspect("arrowtriangle.up")(lambda c, k: lift(c, k, True, False))
aspect("arrowtriangle.down")(lambda c, k: lift(c, k, False, True))
aspect("arrowtriangle.up.arrowtriangle.down")(lambda c, k: lift(c, k, True, True))


def roof_arrow(c, k, fwd, back):
    side(c, k, 0, -.18, .9)
    g = arc(.2, -.2, .78, .78, 135, 42, 24)
    a = arrow(g if fwd else g[::-1], .14, .42, .32, both=fwd and back)
    flatly(c, [(a, "royal")], .5)


aspect("arrow.trianglehead.forward")(lambda c, k: roof_arrow(c, k, True, False))
aspect("arrow.trianglehead.backward")(lambda c, k: roof_arrow(c, k, False, True))
aspect("arrow.trianglehead.forward.and.backward")(lambda c, k: roof_arrow(c, k, True, True))


@aspect("front.open")
def hood_up(c, k):
    side(c, k, 0, -.04, .93, hood=True)


@aspect("rear.open")
def trunk_up(c, k):
    side(c, k, -.03, -.06, .9, trunk=True)


@aspect("front.open.crop")
def hood_near(c, k):
    side(c, k, .52, -.02, 1.26, hood=True, clip=(-1.1, .2))


@aspect("rear.open.crop")
def trunk_near(c, k):
    side(c, k, -.56, -.12, 1.22, trunk=True, clip=(-.16, 1.2))


@aspect("rear.crop.trunk.partition")
def partition(c, k):
    m = side(c, k, -.62, -.06, 1.3, clip=(-.16, 1.2))
    m.slab(rbox(.12, .1, .82, .17, .03), .06, "white", z=WIDE/2+.03, bevel=.02)
    m.slab(tri(-90, .48, .35, .22).buffer(.04), .06, "white", z=WIDE/2+.02, bevel=.02)
    m.slab(tri(-90, .48, .35, .22), .08, paint("royal"), z=WIDE/2+.06, bevel=.03)


@aspect("rear.tow.hitch")
def towing(c, k):
    m = side(c, k, -.72, 0, 1.24, clip=(-.1, 1.2))
    m.tube([(.9, -.36, 0), (1.22, -.36, 0), (1.22, -.2, 0)], .05, "steel")
    m.lathe([(.07, -.2), (.1, -.14), (.1, -.1)], "steel", (1.22, 0, 0))
    m.ball(1.22, -.03, .0, .13, "steel")


HILL = {"down": 28, "up": -28}


def hill(c, k, way, x=0, y=0, s=1.0, tip=True):
    a = HILL[way]
    def scene(c):
        side(c, k, 0, .15, .72)
        b = Model(c, 0, 0, 0, TOWARDS, 1)
        b.box(0, -.46, 0, 2.0, .14, .7, tint("#8C7F9A"), .05)
        if tip:
            Model(c, 0, 0, .4, TILT, 1).slab(tri(180, -.86, -.02 if way == "down" else .05, .3), .16, paint("royal"), bevel=.05)
    grouped(c, scene, a, x, y, s)


aspect("hill.down")(lambda c, k: hill(c, k, "down", .02, .04, .98))
aspect("hill.up")(lambda c, k: hill(c, k, "up", .02, .04, .98))


@aspect("hill.descent.control")
def descent(c, k):
    hill(c, k, "down", -.02, .2, .92, tip=False)
    flatly(c, [(text("HDC", .42, -.74, .4, .96), "royal")], .5)


@aspect("hill.down.and.gauge.open.with.lines.needle.25percent.and.arrowtriangle")
def descent_speed(c, k):
    hill(c, k, "down", .14, -.1, .84, tip=False)
    gauge(c, .25, -.5, .52, .4, .6)
    flatly(c, [(tri(-40, -.9, .88, .2), "royal")], .6)


@aspect("lock")
def locked(c, k, open=False):
    side(c, k, 0, -.18, .9)
    lock(c, 0, .3, .6, .7, open)


aspect("lock.open")(lambda c, k: locked(c, k, True))


@aspect("roof.cargo.carrier")
def roof_box(c, k):
    m = side(c, k, 0, -.2, .9)
    x, y = {"car": (.12, .82), "suv": (.2, .9), "pickup": (-.04, .9)}.get(k, (.1, .8))
    w = .4 if k == "pickup" else .56
    shell(m, blob((x-w, y-.08), (x-w*.6, y+.12), (x+w*.7, y+.17), (x+w, y+.06), (x+w, y-.08), (x, y-.1)), .6, tint("#5B6596"), None, .1)
    for q in (-.5, .6):
        shell(m, rbox(x+w*q-.04, y-.2, x+w*q+.04, y-.04, .02), .5, "steel", None, .02)


@when(rf"(air|key|wave\.3\.down)\.{KIND}", lambda m: True)
def lettered_side(c, m):
    k = KINDS[m[2]]
    b = side(c, k, 0, -middle(k), .93)
    z = WIDE/2
    if m[1] == "air":
        g = text("AIR", .02, .08, .42, .92)
        b.slab(g.buffer(.05), .08, "white", z=z+.02, bevel=.03)
        b.slab(g, .1, paint("royal"), z=z+.06, bevel=.03)
    elif m[1] == "key":
        key_(b, -.02, .08, z+.1, .56, "gold", 90)
    else:
        g = waves(.02, .5, -90, (.2, .42, .64), 36, .1)
        b.slab(g.buffer(.045), .08, "white", z=z+.02, bevel=.03)
        b.slab(g, .1, paint("royal"), z=z+.06, bevel=.03)


# ---------------------------------------------------------------- one car running into another

def crash(c, y=-.2, s=1.0):
    """The tail of one car on the left, the nose of the next on the right."""
    side(c, "car", -.98*s, y, .96*s, clip=(.12, 1.2))
    side(c, "suv", 1.02*s, y, .96*s, clip=(-1.2, -.12))


@symbol("car.side.rear.and.collision.and.car.side.front")
def collision(c):
    crash(c, -.36)
    burst_mark(c, .0, .52, .44)


@symbol("car.side.rear.and.collision.and.car.side.front.and.arrow.forward")
def pushed(c):
    crash(c, -.1, .94)
    burst_mark(c, .0, .62, .34)
    flatly(c, [(arrow([(.7, -.8), (-.1, -.8)], .17, .44, .32), "royal")], .3)


@symbol("car.side.rear.and.collision.and.car.side.front.and.steeringwheel")
def swerve(c):
    crash(c, -.02, .94)
    steering(c, 0, .62, .34, .3)
    burst_mark(c, .0, -.66, .32)


@symbol("car.side.rear.and.exclamationmark.and.car.side.front")
def too_close(c, s=1.0, y=-.36):
    crash(c, y)
    flatly(c, [(moved(tall_bang(.86, .14), 0, y+.88), "red")], .3)


@symbol("car.side.rear.and.exclamationmark.and.car.side.front.off")
def too_close_off(c):
    with c.at(0, .22, .84):
        too_close(c)
    off(c)


@symbol("car.side.rear.and.wave.3.and.car.side.front")
def sensing(c):
    crash(c, -.36)
    flatly(c, [(waves(.62, -.1, 128, (.34, .58, .82), 30, .11), "royal")], .4)


# ---------------------------------------------------------------- from above

AT = {"front.left": (-1, .34, 0), "front.right": (1, .34, 180), "rear.left": (-1, -.4, 0), "rear.right": (1, -.4, 180)}


@when(r"car\.top\.arrowtriangle\.(front|rear)\.(left|right)|car\.top\.(front|rear)(left|right)\.arrowtriangle", lambda m: True)
def corner(c, m):
    q, y, a = AT[f"{m[1] or m[3]}.{m[2] or m[4]}"]
    above(c, 0, 0, .96)
    flatly(c, [(tri(a, q*.8, y, .4), "blue")], .1)


@when(r"car\.top\.door\.((?:front|rear)\.(?:left|right)(?:\.and\.(?:front|rear)\.(?:left|right))*)\.open", lambda m: True)
def doors_open(c, m):
    above(c, 0, 0, .98, [tuple(d.split(".")) for d in m[1].split(".and.")])


@when(r"car\.top\.door\.sliding\.(left|right)\.open", lambda m: True)
def door_slid(c, m):
    above(c, 0, 0, .98, (), [m[1]])


def beams(c, *g):
    flatly(c, [(w, "royal") for w in g], .0, .16)


def ends(c, q):
    above(c, 0, -.3*q, .7)
    beams(c, waves(0, q*.1, q*90, (.46, .72), 32, .12))


symbol("car.top.radiowaves.front")(lambda c: ends(c, 1))
symbol("car.top.radiowaves.rear")(lambda c: ends(c, -1))


def rear_corners(c, sides, x=0, y=0, s=1.0):
    with c.at(x-.14*sum(sides)*s, y, s):
        above(c, 0, .19, .78)
        beams(c, *[waves(q*.12, -.26, -90+q*47, (.5, .75), 27, .13) for q in sides])


symbol("car.top.radiowaves.rear.left")(lambda c: rear_corners(c, [-1]))
symbol("car.top.radiowaves.rear.right")(lambda c: rear_corners(c, [1]))
symbol("car.top.radiowaves.rear.left.and.rear.right")(lambda c: rear_corners(c, [-1, 1]))


def all_round(c, q):
    above(c, 0, -.36*q, .62)
    beams(c, *[waves(0, q*.02, q*90+a, (.5, .74), 18, .12) for a in (-45, 0, 45)])


symbol("car.top.radiowaves.2.front.left.front.front.right")(lambda c: all_round(c, 1))
symbol("car.top.radiowaves.2.rear.left.rear.rear.right")(lambda c: all_round(c, -1))


def near(c, q):
    """Half a car close up, with three big fans."""
    above(c, 0, -.66*q, .98, clip=(.02, 1.2) if q > 0 else (-1.2, -.02))
    beams(c, *[waves(0, q*-.26, q*90+a, (.8, 1.08), 17, .14) for a in (-44, 0, 44)])


symbol("car.top.front.radiowaves.front.left.and.front.and.front.right")(lambda c: near(c, 1))
symbol("car.top.rear.radiowaves.rear.left.and.rear.and.rear.right")(lambda c: near(c, -1))


@when(r"car\.top\.radiowaves\.rear\.(left|right)\.car\.top\.front", lambda m: True)
def blind_spot(c, m):
    q = -1 if m[1] == "left" else 1
    above(c, -q*.36, .42, .5)
    beams(c, waves(-q*.2, .02, -90+q*52, (.36, .56), 34, .11))
    above(c, q*.52, -.92, .56, color="red", clip=(-.1, 1.2))


@when(r"car\.top\.radiowaves\.rear\.right\.badge\.(exclamationmark|xmark)", lambda m: True)
def rear_warned(c, m):
    rear_corners(c, [1], .12, -.08, .9)
    badge(c, BANG if m[1][0] == "e" else CROSS, "red", -.54, .54)


def dashed_lanes(x=.8, w=.13):
    return union(*[rbox(q*x-w/2, y-.2, q*x+w/2, y+.2, .04) for q in (-1, 1) for y in (-.66, 0, .66)])


@when(r"car\.top\.lane\.dashed\.departure\.(left|right)", lambda m: True)
def departing(c, m):
    q = -1 if m[1] == "left" else 1
    flatly(c, [(dashed_lanes(), "slate")], -.3, .14)
    above(c, q*.3, .04, .84, rot=-q*28)


@symbol("car.top.lane.dashed.arrowtriangle.inward")
def lane_kept(c):
    flatly(c, [(dashed_lanes(.5, .11), "slate"), (tri(0, -.84, 0, .34), "royal"), (tri(180, .84, 0, .34), "royal")], -.1, .14)
    above(c, 0, 0, .74)


@symbol("car.top.lane.dashed.badge.steeringwheel")
def lane_steered(c):
    flatly(c, [(moved(dashed_lanes(.62, .12), -.16, .05, .94), "slate")], -.2, .14)
    above(c, -.16, .05, .84)
    steering(c, .54, -.5, .46, .5)


# ---------------------------------------------------------------- from behind, on the road

def road(c, dashed=False, color="slate", z=-.3, x0=.42, x1=.86, y0=.5, y1=-.88):
    flatly(c, [(union(edge(-1, x0, x1, y0, y1, dashed=dashed), edge(1, x0, x1, y0, y1, dashed=dashed)), color)], z, .14)


symbol("car.rear")(lambda c: rear(c))


@symbol("car.rear.road.lane")
def on_road(c, dashed=False):
    road(c, dashed, x0=.5, x1=.9, y0=.6)
    rear(c, 0, .02, .6)


symbol("car.rear.road.lane.dashed")(lambda c: on_road(c, True))


@symbol("car.rear.road.lane.dashed.arrowtriangle.2.outward")
def drifting(c):
    with c.at(0, 0, .8):
        on_road(c, True)
    flatly(c, [(tri(180, -.84, .2, .32), "royal"), (tri(0, .84, .2, .32), "royal")], .0)


@symbol("car.rear.road.lane.off")
def on_road_off(c):
    with c.at(0, .24, .78):
        on_road(c)
    off(c, -.72)


@symbol("car.rear.road.lane.wave.up")
def on_road_seen(c):
    road(c, x0=.42, x1=.88, y0=.06)
    rear(c, 0, -.24, .52)
    flatly(c, [(waves(0, -.06, 90, (.58, .84), 36, .12), "royal")], .1)


@symbol("car.rear.tilt.road.lanes.curved.right")
def cornering(c):
    grouped(c, lambda c: rear(c, 0, 0, .62), 10, .06, -.06)
    bend = lambda x: stroke(spline([(x*.62+.34, .86), (x*.72+.08, .3), (x*.86, -.3), (x, -.9)]), .17)
    flatly(c, [(union(bend(-.84), bend(.84)), "slate")], -.3, .14)


def distance(c, n):
    road(c, x0=.36, x1=.88, y0=.5, y1=-.88)
    rear(c, 0, .5, .46)
    ys = np.linspace(-.78, -.02, n) if n > 2 else {1: [-.24], 2: [-.52, -.06]}[n]
    bars = []
    for y in ys:
        half = .36+.52*(.5-y)/1.38-.16
        bars.append(rbox(-half, y-.055, half, y+.055, .03))
    flatly(c, [(union(*bars), "royal")], -.25, .16)


@when(r"car\.rear\.road\.lane\.distance\.([1-5])(\.and\.gauge\.open\.with\.lines\.needle\.67percent\.and\.arrowtriangle)?", lambda m: True)
def following(c, m):
    if not m[2]:
        return distance(c, int(m[1]))
    with c.at(-.2, .14, .8):
        distance(c, int(m[1]))
    gauge(c, .67, .5, -.48, .5, .5, w=.2)
    flatly(c, [(tri(-135, .92, .06, .2), "royal")], .5)


def skids(y0=-.34, y1=-.92, w=.16, amp=.09):
    t = np.linspace(0, 1, 40)
    return union(*[stroke(np.c_[q*.42+.05+amp*np.sin(t*2*math.pi*1.25), y0+(y1-y0)*t], w) for q in (-1, 1)])


@symbol("car.rear.and.tire.marks")
def skidding(c):
    flatly(c, [(skids(), "dark")], -.1, .14)
    grouped(c, lambda c: rear(c, 0, 0, .72), 0, 0, .3)


@symbol("car.rear.and.tire.marks.off")
def skidding_off(c):
    with c.at(0, .26, .74):
        skidding(c)
    off(c, -.74, .38)


@symbol("car.rear.and.collision.road.lane")
def ahead(c):
    road(c, x0=.42, x1=.88)
    rear(c, 0, .5, .5)
    burst_mark(c, 0, -.4, .46, .1)


@symbol("car.rear.hazardsign")
def car_hazard(c):
    hazard(c, .1)
    rear(c, 0, -.24, .44, z=.25)


@symbol("car.rear.waves.up")
def rear_seen(c):
    rear(c, 0, -.36, .66)
    flatly(c, [(waves(0, -.1, 90, (.66, .92), 36, .13), "royal")], .1)


# ---------------------------------------------------------------- from the front

@symbol("car.front.waves.up")
def front_seen(c):
    front(c, BLUE, 0, -.36, .66)
    flatly(c, [(waves(0, -.1, 90, (.66, .92), 36, .13), "royal")], .1)


@symbol("car.front.waves.down")
def front_from_above(c):
    front(c, BLUE, 0, -.36, .66)
    flatly(c, [(waves(0, 1.2, -90, (.38, .66), 40, .13), "royal")], .1)


@symbol("car.front.waves.left.and.right.and.up")
def front_all_round(c):
    front(c, BLUE, 0, -.24, .54)
    flatly(c, [(union(waves(0, -.1, 90, (.6, .84), 30, .12), waves(0, -.22, 0, (.7, .92), 26, .12), waves(0, -.22, 180, (.7, .92), 26, .12)), "royal")], .1)


@symbol("car.2")
def two_cars(c):
    front(c, "red", -.3, .16, .68, -.5)
    front(c, BLUE, .22, -.1, .78, .3)


@symbol("bolt.car")
def electric(c):
    front(c, BLUE, 0, .03)
    rimmed(c, MARKS["bolt"](), "yellow", 0, -.02, .92, .75, .08)


@symbol("car.ferry")
def ferry(c):
    front(c, BLUE, 0, .42, .56, -.1)
    m = Gear(c, 0, -.4, .1, (6, 0, 0), 1)
    m.slab(poly((-.92, .16), (0, .3), (.92, .16), (.6, -.32), (-.6, -.32), r=.06), .5, "red", bevel=.1)
    m.slab(rbox(-.9, .16, .9, .26, .04), .56, "white", bevel=.04)
    flatly(c, [(water(-.88, .88, -.8, .15, .07, 3), paint("blue"))], .5)


def hazard(c, z=0.0, color="red"):
    """Warning triangle standing on the road."""
    tr = poly((0, .94), (1.0, -.8), (-1.0, -.8), r=.13)
    m = Model(c, 0, 0, 0, (-7, 9, 0), 1)
    m.slab(tr, .2, paint(color), bevel=.06)
    m.slab(moved(tr, 0, -.09, .68), .1, "white", z=.09, bevel=.03)
    return m


@symbol("hazardsign")
def hazard_lights(c):
    m = hazard(c)
    m.slab(moved(poly((0, .94), (1.0, -.8), (-1.0, -.8), r=.13), 0, -.13, .44).difference(moved(poly((0, .94), (1.0, -.8), (-1.0, -.8), r=.13), 0, -.17, .2)), .08, paint("red"), z=.15, bevel=.03)


# ---------------------------------------------------------------- door windows

def door_window(c, q, x=0, y=0, s=1.0):
    """A car door from inside its car: q = -1 slants to the left."""
    m = Model(c, x, y, 0, (-5, -8*q, 0), s)
    f = lambda g: mirrored(g) if q > 0 else g
    frame = f(poly((-.94, -.86), (-.94, -.02), (-.3, .86), (.88, .86), (.88, -.86), r=.12))
    m.slab(frame, .26, paint("blue"), bevel=.09)
    pane = f(poly((-.72, .06), (-.19, .68), (.7, .68), (.7, .06), r=.05))
    m.slab(pane, .08, tint("#BFE4FA", "#7FB8E4", "#F2FBFF"), z=.11, bevel=.03)
    m.slab(f(rbox(-.9, -.1, .84, .05, .05)), .1, "steel", z=.12, bevel=.04)
    m.slab(f(rbox(.3, -.42, .66, -.28, .06)), .14, "white", z=.14, bevel=.05)
    return m


@when(r"car\.window\.(left|right)(?:\.(badge\.)?(exclamationmark|lock|xmark))?", lambda m: True)
def windows(c, m):
    q = -1 if m[1] == "left" else 1
    if not m[3]:
        door_window(c, q)
    elif not m[2]:
        door_window(c, q, -.3, 0, .72)
        g = tall_bang(1.4, .16) if m[3][0] == "e" else moved(CROSS, 0, 0, .56)
        flatly(c, [(moved(g, .74, 0), "red")], .2)
    elif m[3] == "lock":
        door_window(c, q, -.1*q, .08, .9)
        lock(c, q*.5, -.5, .44)
    else:
        door_window(c, q, -.1*q, -.08, .88)
        badge(c, BANG if m[3][0] == "e" else CROSS, "red", q*.54, .52)
