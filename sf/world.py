"""Outside and on the move: weather and sky, buildings, transport, maps, signposts, tools, solids, locks and time."""
from emojikit.places import (BRICK, GREY, LEAF, MOON, SLATE, SNOW, TOWN, WALL, block, globe, glass_doors,          # noqa: F401
                             snowflake, windows)
from emojikit.vehicles import FRONT, rail_car, shell

from . import family, resolve, symbol, when
from .gadgets import *
from emojikit.gear import picture                         # not the one of signs
from .marks import put
from .shapes import dashes, pane

RAINCLOUD = T("#A9B8EC", "#6878C4", "#E2EAFF")


# ---------------------------------------------------------------- clouds

def halfmoon(c, x, y, s):
    draw(c, "🌙", x, y, s, -1.2)


def streaks(c, spots, L=.3, w=.05, mat="water"):
    m = Model(c, 0, 0, .1)
    for x, y in spots:
        m.tube([(x+L*.22, y+L/2, 0), (x-L*.22, y-L/2, 0)], w, mat)


def hailstones(c, spots, r=.095):
    m = Model(c, 0, 0, .1)
    for x, y in spots:
        m.ball(x, y, 0, r, T("#DCEBFF", "#8FA8E0", "#FFFFFF"))


ROW = ((-.62, -.44), (-.3, -.74), (.04, -.44), (.36, -.74), (.66, -.44))


@symbol("cloud.drizzle")
def drizzle(c):
    cloud(c, 0, .26, .2, .97)
    streaks(c, ((-.56, -.46), (-.2, -.46), (.16, -.46), (.52, -.46), (-.42, -.8), (-.06, -.8), (.3, -.8)), .16, .045)


@symbol("cloud.heavyrain")
def downpour(c):
    cloud(c, 0, .36, .2, .97, T("#7F8FD0"))
    streaks(c, [(x, -.56) for x in (-.6, -.3, 0, .3, .6)], .66, .07, "blue")


@symbol("cloud.hail")
def hail(c):
    cloud(c, 0, .3, .2, .97, RAINCLOUD)
    hailstones(c, ((-.6, -.4), (-.02, -.4), (.58, -.4), (-.32, -.72), (.28, -.72)), .12)
    streaks(c, ((-.32, -.38), (.28, -.38), (-.62, -.76), (-.02, -.76), (.56, -.76)), .2, .05)


@symbol("cloud.sleet")
def sleet(c):
    cloud(c, 0, .3, .2, .97, RAINCLOUD)
    for i, (x, y) in enumerate(ROW):
        small_flake(c, x, y, .1, .18, i*17) if i % 2 == 0 else raindrop(c, x, y, .1, .22)


def behind(c, what):
    if what == "sun":
        sunny(c, -.36, .42, -.7, .58, turn=8)
    else:
        halfmoon(c, -.42, .42, .5)


@family(r"cloud\.(sun|moon)\.(bolt|rain)")
def two_skies(c, m):
    behind(c, m[1])
    cloud(c, .16, .06, .2, .8, RAINCLOUD)
    if m[2] == "bolt":
        bolt(c, .16, -.52, .3, .46)
    else:
        for x, y in ((-.34, -.56), (.0, -.74), (.3, -.54), (.62, -.72)):
            raindrop(c, x, y, .1, .19)


BANDS = ("red", "orange", "sun", "green", "blue", "purple")


@symbol("cloud.rainbow.crop", "cloud.rainbow.half")
def cloud_rainbow(c):
    m = Model(c, .92, -.5, -.6, (0, -6, 0))
    for i, k in enumerate(BANDS):
        r = 1.36-i*.135
        m.tube([(r*math.cos(t), r*math.sin(t), 0) for t in np.linspace(math.pi, math.pi*.52, 40)], .075, k)
    cloud(c, -.14, -.42, .3, .82)


@family(r"carbon\.(monoxide|dioxide)\.cloud")
def gas(c, m):
    g = T("#A7ADC6")
    cloud(c, -.06, -.12, .0, 1.0, g)
    k = Model(c, 0, 0, .2)
    k.ball(.5, .62, 0, .17, g)
    k.ball(.84, .4, 0, .1, g)
    f = Model(c, -.06, -.16, .52, (-6, 10, 0))
    if m[1] == "monoxide":
        f.slab(text("CO", 0, 0, .46, .9), .12, "red", bevel=.03)
    else:
        f.slab(union(text("CO", -.12, .02, .44, .84), text("2", .44, -.12, .28)), .12, "red", bevel=.03)


@symbol("smoke")
def smoke(c):
    cloud(c, -.26, .3, -.4, .7, T("#7C829E"))
    cloud(c, .16, -.24, .3, .82, T("#A7ADC6"))


@symbol("wind.snow")
def blizzard(c):
    breeze(c, [((-.92, .34), (-.3, .36), (.1, .4), (.28, .62), (.1, .8), (-.06, .66)), ((-.92, .02), (0, .02), (.44, .06), (.64, .28), (.46, .46), (.3, .36)),
               ((-.92, -.3), (-.3, -.3), (.06, -.34), (.2, -.56), (.0, -.74), (-.14, -.6))], .085, "blue")
    for x, y, a in ((.76, .72, 0), (.74, -.2, 15), (.5, -.72, 30), (-.6, .72, 10), (-.6, -.7, 20)):
        small_flake(c, x, y, .1, .19, a)


@symbol("tropicalstorm")
def cyclone(c):
    m = Model(c, 0, 0, 0, (-7, 10, 0), 1)
    q = spline([(-.42, .0), (-.38, .38), (-.06, .72), (.42, .92)])
    t = np.linspace(0, 1, len(q))
    for k in (1, -1):
        m.tube([(k*x, k*y, 0) for x, y in q], list(.17*(1-.8*t)), paint("blue"))
    m.ring(0, 0, 0, .38, .17, paint("blue"), (90, 0, 0))
    m.ball(0, 0, 0, .13, "red")


# ---------------------------------------------------------------- sun and moon over a horizon

def rising(c, what, y=.0):
    """Half the sun or a moon above a line at height y."""
    if what == "sun":
        m = Model(c, 0, y, 0, (0, 0, 0), 1)
        g = ell(0, 0, .42).intersection(rbox(-1, 0, 1, 1, .001))
        c.puff(moved(g, 0, y), "sun", .5)
        for a in range(18, 180, 36):
            m.lathe([(.1, .54), (.012, .84)], "red", rot=(0, 0, a-90), bevel=.02, smooth=60)
    else:
        with c.at(0, y+.44, .56):
            draw(c, "🌙")
    Model(c, 0, y, .35).tube([(-.9, 0, 0), (.9, 0, 0)], .06, "blue")


def grains_(c, y):
    m = Model(c, 0, 0, .2)
    for j in range(3):
        for i in range(6):
            m.ball(-.75+i*.3+(.15 if j % 2 else 0), y-j*.22, 0, .065, T("#D9A24C"))


@family(r"(sun|moon)\.(dust|haze)")
def murky(c, m):
    rising(c, m[1], .02)
    if m[2] == "dust":
        grains_(c, -.3)
    else:
        g = Model(c, 0, 0, .3)
        for y, a, b in ((-.34, -.74, .9), (-.66, -.9, .7)):
            g.tube([(a, y, 0), (b, y, 0)], .085, "lavender")


@family(r"sun\.(rain|snow)")
def sun_wet(c, m):
    rising(c, "sun", .08)
    for i, (x, y) in enumerate(((-.6, -.28), (-.2, -.28), (.2, -.28), (.6, -.28), (-.4, -.7), (0, -.7), (.4, -.7))):
        if m[1] == "rain":
            raindrop(c, x, y, .2, .19)
        else:
            small_flake(c, x, y, .2, .17, i*15)


symbol("sun.and.horizon")(lambda c: rising(c, "sun", -.3))


@family(r"moon(rise|set)")
def moon_moves(c, m):
    with c.at(-.24, .22, .66):
        draw(c, "🌙")
    Model(c, 0, -.62, .35).tube([(-.9, 0, 0), (.9, 0, 0)], .07, "blue")
    Model(c, .5, .02, .4, (-6, 10, 0), .56).slab(UP if m[1] == "rise" else DOWN, .34, paint("blue" if m[1] == "rise" else "blue"), bevel=.09)


@symbol("moon.stars")
def moon_stars(c):
    draw(c, "🌙", -.12, -.1, .88)
    for x, y, s in ((.3, .22, .34), (.7, .66, .24)):
        Gear(c, x, y, .5).pillow(spark(s), "gold", .7)


@symbol("moon.zzz")
def moon_asleep(c):
    draw(c, "🌙", -.14, -.12, .86)
    for x, y, s in ((.2, .02, .26), (.44, .36, .34), (.7, .76, .4)):
        Model(c, x, y, .8, (0, -14, 8), s).slab(stroke([(-.4, .45), (.4, .45), (-.4, -.45), (.4, -.45)], .28), .4, "indigo", bevel=.09)


@symbol("moon.road.lanes")
def moonlit_road(c):
    m = Gear(c, 0, -.36, 0, (-4, 0, 0), 1)
    m.slab(poly((-.92, -.58), (.92, -.58), (.34, .5), (-.34, .5), r=.03), .12, T("#5A6286"), bevel=.04)
    for k in (-1, 1):
        m.slab(poly((k*.82, -.54), (k*.7, -.54), (k*.25, .47), (k*.31, .47)), .05, "white", z=.06, bevel=.01)
    for y0, y1, w in ((-.52, -.22, .06), (-.08, .14, .045), (.26, .42, .03)):
        m.slab(rbox(-w, y0, w, y1, .01), .05, "sun", z=.06, bevel=.01)
    with c.at(0, .56, .4):
        draw(c, "🌙")


@symbol("sun.min")
def dim_sun(c):
    m = Model(c)
    m.ball(0, 0, 0, .52, "sun")
    specks(m, 0, 0, .8, range(0, 360, 45), .1, "red")


@family(r"sun\.(left|right)half\.filled")
def contrast(c, m):
    k = -1 if m[1] == "left" else 1
    g = Model(c, 0, 0, 0, (-7, 9, 0), 1)
    g.slab(disc(.52), .24, "sun", bevel=.08)
    g.slab(disc(.42).intersection(Polygon([(0, -1), (k, -1), (k, 1), (0, 1)])), .1, T("#33385E"), z=.1, bevel=.03)
    for i in range(8):
        g.lathe([(.11, .64), (.012, .94)], "red", rot=(0, 0, i*45), bevel=.02, smooth=60)


# ---------------------------------------------------------------- water

def swell(m, y, w=.07, mat="water", amp=.09, turns=2.5, gap=0.0):
    x = np.linspace(-.9, .9, 60)
    p = [(a, y+amp*math.sin((a+.9)/1.8*2*math.pi*turns), 0) for a in x]
    for seg in ([p] if not gap else [[q for q in p if q[0] < -gap], [q for q in p if q[0] > gap]]):
        m.tube(seg, w, mat)


@symbol("water.waves")
def waves_(c):
    m = Model(c)
    for y, k in ((.52, "water"), (0, "blue"), (-.52, "water")):
        swell(m, y, .105, k, .13)


@family(r"water\.waves\.and\.arrow\.(?:trianglehead\.)?(up|down)")
def tide(c, m):
    g = Model(c)
    up_ = m[1] == "up"
    swell(g, .62, .095, "water", .11)
    swell(g, .2, .095, "blue", .11, gap=0 if up_ else .24)
    a = arrow([(0, -.9), (0, .3)], .24, .7, .5) if up_ else arrow([(0, .3), (0, -.44)], .24, .7, .5)
    if up_:
        a = moved(a, 0, -.12)
    Model(c, 0, 0, .4, (-6, 10, 0), 1).slab(a, .2, paint("blue" if up_ else "blue"), bevel=.06)


# ---------------------------------------------------------------- buildings and tents

def towers(c):
    m = Model(c, 0, 0, 0, TOWN, .96)
    g = block(m, .06, .86, -.9, .34, .7, T("#F6CE8E"), "red", z=-.1)
    windows(m, .12, .8, -.5, .28, g, 3, 3)
    m.box(.46, -.74, g+.01, .24, .3, .05, TIMBERDARK, .01)
    f = block(m, -.86, .14, -.9, .84, .8, T("#7F9BE0"), SLATE, z=.1)
    windows(m, -.8, .08, -.5, .78, f, 3, 4, "bulb")
    glass_doors(m, -.36, -.9, f, .36, .32, SLATE)


symbol("building.2")(towers)


@symbol("building.2.crop.circle")
def towers_round(c):
    sign(c, [], "#BCD6FA", shape=disc(.9))
    seat(c, towers, 0, -.02, .66, .24)


@symbol("tent.2")
def camp(c):
    from emojikit.places import tent
    tent(Model(c, -.4, .24, -1.2, view(10, 14), .62), 0, -.7, 0, 1.0, "green", "sun")
    tent(Model(c, .24, -.14, .4, view(10, 14), .8), 0, -.7, 0, 1.0)


# ---------------------------------------------------------------- planes, trains, buses

RUNWAY = T("#5A6286")


@symbol("airplane.cloud")
def plane_cloud(c):
    cloud(c, -.36, .5, -.8, .62)
    draw(c, "✈️", .14, -.14, .82, .3)


@symbol("airplane.landed")
def on_ground(c):
    from emoji.transport import _flight, _runway
    with c.at(0, -.14):
        _flight(c, 0, True)
    _runway(c, True)


def level_plane(c, x=0, y=0, s=1.0, z=0):
    """Seen from above, flying to the right."""
    from emojikit.vehicles import airliner
    airliner(Model(c, x, y, z, (-20, 16, -90), s), wing="blue", tail="blue", fat=.18)


@symbol("airplane.path.dotted")
def plane_trail(c):
    level_plane(c, .26, 0, .74)
    m = Model(c)
    for x in (-.62, -.84):
        m.ball(x, 0, .1, .085, "red")


@symbol("airplane.ticket")
def boarding(c):
    m = Gear(c, 0, 0, 0, (6, -14, 0), 1)
    g = rbox(-.96, -.62, .96, .62, .1).difference(union(ell(-.96, 0, .17), ell(.96, 0, .17), *[rbox(.42, y-.045, .48, y+.045, .01) for y in np.arange(-.5, .55, .2)]))
    m.slab(g, .12, "sun", bevel=.035)
    m.slab(union(rbox(.6, -.34, .68, .34, .01), rbox(.74, -.34, .78, .34, .01)), .03, T("#8A5A10"), z=.06, bevel=.008)
    level_plane(c, -.28, 0, .52, .3)


@symbol("bus.doubledecker")
def double_decker(c):
    m = Model(c, 0, 0, 0, FRONT, .95)
    for q in (-1, 1):
        m.box(q*.42, -.84, .3, .24, .28, .4, CHARCOAL, .05)
        m.box(q*.74, -.1, .3, .12, .3, .1, CHARCOAL, .04)
    m.slab(rbox(-.62, -.78, .62, .98, .14), .9, "red", z=-.1, bevel=.1)
    m.slab(rbox(-.52, .42, .52, .84, .07), .08, PANE, z=.35, bevel=.03)
    m.slab(rbox(-.52, -.32, .52, .14, .07), .08, PANE, z=.35, bevel=.03)
    m.slab(rbox(-.4, .19, .4, .36, .04), .06, CHARCOAL, z=.36, bevel=.02)
    m.slab(text("12", 0, .275, .12), .03, "sun", z=.395, bevel=.006)
    m.slab(rbox(-.24, -.62, .24, -.44, .04), .06, CHARCOAL, z=.37, bevel=.02)
    for q in (-1, 1):
        m.ball(q*.44, -.5, .36, (.11, .09, .06), "sun")
    m.slab(rbox(-.65, -.86, .65, -.7, .05), .16, CHARCOAL, z=.34, bevel=.04)


@family(r"train\.side\.(middle|rear)\.car")
def carriage(c, m):
    """Coaches of the high-speed train."""
    g = Model(c, 0, .06, 0, view(10, 34), .92)
    if m[1] == "middle":
        body = rbox(-.98, -.5, .98, .54, .05)
        tp = None
    else:
        body = blob((1.02, -.42), (.94, -.18), (.72, .2), (.4, .5), (.0, .54), (-1.4, .54), (-1.4, -.5), (.5, -.5)).intersection(rbox(-.98, -2, 2, 2, .001))
        tp = lambda X, Y: .4+.6*np.sqrt(np.clip(1-np.clip((X-.3)/.8, 0, 1)**2, 0, 1))
    shell(g, body, .8, "white", tp, .1)
    shell(g, body.intersection(rbox(-2, -.3, 2, -.12, .001)), .83, "blue", tp, .02)
    shell(g, body.intersection(rbox(-2, -.6, 2, -.38, .001)), .82, SLATE, tp, .03)
    for x in ((-.66, -.22, .22, .66) if m[1] == "middle" else (-.68, -.26)):
        shell(g, rbox(x-.16, .04, x+.16, .36, .05), .83, PANE, tp, .02)
    if m[1] == "rear":
        shell(g, body.buffer(.012).intersection(poly((.3, .06), (.16, .7), (.6, .7), (.86, .06), r=.02)), .82, PANE, tp, .04)
    else:
        for x in (-.86, .86):
            g.box(x, .56, 0, .1, .08, .5, SLATE, .02)
    g.box(0, -.62, 0, 1.9, .1, .3, GREY, .02)


@symbol("tram.card")
def tram_ticket(c):
    m = Gear(c, 0, 0, 0, (6, -14, 0), 1)
    m.slab(rbox(-.94, -.66, .94, .66, .14), .12, "green", bevel=.04)
    m.slab(rbox(-.94, -.5, .94, -.38, .001), .03, "sun", z=.055, bevel=.005)
    draw(c, "🚊", 0, .06, .54, .3)


@symbol("dot.car.top.radiowaves.2.rear.left.rear.rear.right")
def car_beacon(c):
    m = Gear(c, 0, .34, 0, (0, 0, 0), .62)
    m.slab(blob((0, .94), (.36, .86), (.46, .4), (.44, -.4), (.42, -.84), (0, -.94), (-.42, -.84), (-.44, -.4), (-.46, .4), (-.36, .86)), .3, "red", bevel=.12)
    m.slab(blob((0, .5), (.3, .44), (.34, .3), (0, .24), (-.34, .3), (-.3, .44)).buffer(.04), .1, T("#33406E"), z=.13, bevel=.03)
    m.slab(rbox(-.3, -.64, .3, -.46, .06), .1, T("#33406E"), z=.13, bevel=.03)
    m.ball(0, -.1, .2, .15, "sun")
    w = Model(c, 0, -.1, .1)
    for r in (.46, .76):
        for a in (225, 270, 315):
            bow_wave(w, 0, .12, r, a, 17, .055, "blue")


# ---------------------------------------------------------------- maps and signposts

NAV = poly((.8, .8), (-.86, .14), (-.08, .08), (-.14, -.86), r=.05)
NORTH = poly((0, .9), (.62, -.82), (0, -.46), (-.62, -.82), r=.06)
put("location", lambda: moved(NAV, 0, 0, .8))
put("location.north", lambda: moved(NORTH, 0, .04, .84))
symbol("location")(lambda c: glyph(c, NAV, "royal"))
symbol("location.north")(lambda c: glyph(c, NORTH, "royal"))


@family(r"location(\.north)?(\.slash)?\.(circle|square|app)")
def located(c, m):
    from . import SHAPES
    g = moved(NORTH, 0, .06, .58) if m[1] else moved(NAV, -.04, -.04, .58)
    sign(c, g, "royal", shape=SHAPES[m[3]][0])
    if m[2]:
        q = Model(c, 0, 0, .5, (-6, 9, 0), 1)
        q.slab(stroke([(-.72, .74), (.72, -.74)], .26), .12, "white", bevel=.04)
        q.slab(stroke([(-.72, .74), (.72, -.74)], .15), .12, paint("red"), z=.07, bevel=.05)


symbol("location.north.line")(lambda c: glyph(c, [(moved(NORTH, 0, -.26, .74), "royal"), (rbox(-.075, .54, .075, .94, .06), "red")]))


@symbol("location.magnifyingglass")
def find_place(c):
    draw(c, "🔍")
    Model(c, -.2, .2, .4, (-7, 9, 0), .4).slab(NAV, .4, paint("royal"), bevel=.1)


@symbol("mappin.and.ellipse")
def pin_spot(c):
    m = Gear(c, 0, -.68, 0, (24, 0, 0), 1)
    m.lathe([(.01, -.06), (.74, -.06), (.8, 0), (.74, .06), (.01, .06)], "green", bevel=.02, n=90)
    m.lathe([(.01, .05), (.5, .05), (.5, .09), (.01, .09)], GRASS, bevel=.01, n=90)
    draw(c, "📍", 0, .16, .8, .5)


def post(m):
    m.lathe([(.36, -.94), (.34, -.86), (.1, -.82), (.02, -.82)], LEAF, bevel=.02)
    m.rod((0, -.9, 0), (0, .9, 0), .085, TIMBER)
    m.ball(0, .9, 0, .1, TIMBER)


def arm(m, y, k, h=.24, w=.78, mat="green", z=.12):
    m.slab(poly((-k*w*.8, y-h), (-k*w*.8, y+h), (k*w*.62, y+h), (k*w*1.1, y), (k*w*.62, y-h), r=.04), .12, mat, z=z, bevel=.04)
    m.slab(rbox(min(-k*w*.58, k*w*.5), y-.045, max(-k*w*.58, k*w*.5), y+.045, .03), .03, "white", z=z+.06, bevel=.008)


@family(r"signpost\.(left|right|right\.and\.left)")
def signpost(c, m):
    g = up(c, 0, 0, 0, .96, -12, 4)
    post(g)
    if m[1] == "right.and.left":
        arm(g, .54, 1, .22, .72, "green")
        arm(g, -.06, -1, .22, .72, "blue")
    else:
        arm(g, .36, 1 if m[1] == "right" else -1, .32, .8, "green")


@symbol("signpost.and.arrowtriangle.up")
def signpost_ahead(c):
    g = up(c, 0, 0, 0, .96, -12, 4)
    post(g)
    g.slab(rbox(-.8, -.02, .8, .74, .08), .12, "green", z=.12, bevel=.04)
    g.slab(poly((-.3, .1), (.3, .1), (0, .62), r=.04), .06, "white", z=.2, bevel=.02)


symbol("globe.central.south.asia")(lambda c: globe(c, 75, 22))


@symbol("globe.desk")
def desk_globe(c):
    m = Gear(c, 0, 0, 0, (6, 0, 0), 1)
    m.lathe([(.46, -.96), (.46, -.9), (.3, -.84), (.02, -.82)], TIMBER, bevel=.02)
    m.rod((0, -.9, 0), (0, -.66, 0), .06, "gold")
    m.tube([(.8*math.cos(t), .14+.8*math.sin(t), 0) for t in np.radians(np.linspace(-118, 66, 40))], .045, "gold")
    m.ball(.33, .87, 0, .075, "gold")
    m.ball(-.37, -.57, 0, .075, "gold")
    with c.at(0, .14, .76):
        globe(c, 10, 20)


@symbol("helm")
def ships_wheel(c):
    m = Gear(c, 0, 0, 0, (4, -14, 0), 1)
    for i in range(8):
        a = R(i*45)
        x, y = math.cos(a), math.sin(a)
        m.tube([(0, 0, 0), (x*.6, y*.6, 0)], .04, TIMBERLIGHT)
        m.tube([(x*.62, y*.62, 0), (x*.76, y*.76, 0), (x*.92, y*.92, 0)], [.05, .075, .055], TIMBERLIGHT)
    m.ring(0, 0, 0, .58, .105, TIMBER, (90, 0, 0))
    m.ring(0, 0, .06, .58, .06, "gold", (90, 0, 0))
    m.lathe([(.2, -.1), (.2, .1), (.12, .16), (.02, .16)], "gold", rot=(90, 0, 0), bevel=.02)


@symbol("gyroscope")
def gyroscope(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0), 1)
    m.ring(0, 0, 0, .86, .06, "steel", (90, 0, 0))
    for a, k in ((50, "blue"), (-50, "red")):
        g = Gear(c, 0, 0, 0, (0, 0, 0), 1)
        g.pose(("X", 68), ("Z", a))
        g.ring(0, 0, 0, .84, .055, k, (90, 0, 0))
    m.ball(0, 0, 0, .26, "gold")
    m.rod((-.6, -.6, 0), (.6, .6, 0), .035, "steel")


# ---------------------------------------------------------------- dials and clocks

def dial_case(c, rim="gold"):
    m = Model(c, 0, 0, 0, (-7, 9, 0), 1.02)
    m.slab(disc(.92), .3, rim, bevel=.09)
    m.slab(disc(.76), .1, "white", z=.12, bevel=.03)
    return m


def needle(m, a, L=.6, back=.18, color="red", w=.08):
    p = np.array((math.cos(R(a)), math.sin(R(a))))
    n = np.array((-p[1], p[0]))
    m.slab(Polygon([-back*p+w*n, L*p+.015*n, L*p-.015*n, -back*p-w*n]).buffer(.015), .08, paint(color), z=.24, bevel=.025)
    m.slab(disc(.11), .12, "gold", z=.27, bevel=.04)


@symbol("barometer")
def barometer(c):
    m = dial_case(c, TIMBER)
    for i, a in enumerate(range(-40, 221, 26)):
        m.slab(rotated(rbox(.56, -.03, .68, .03, .01), a), .05, T(INK), z=.17, bevel=.01)
    m.slab(LineString(arc(0, 0, .46, .46, 100, 220)).buffer(.05), .05, "water", z=.17, bevel=.015)
    m.slab(LineString(arc(0, 0, .46, .46, -40, 80)).buffer(.05), .05, "orange", z=.17, bevel=.015)
    needle(m, 48, .62)


@symbol("powermeter")
def power_meter(c):
    m = Model(c, 0, 0, 0, (-7, 9, 0), 1.02)
    m.slab(disc(.92), .28, paint("slate"), bevel=.08)
    m.slab(disc(.78), .1, "white", z=.12, bevel=.03)
    for a0, a1, k in ((150, 225, "green"), (-45, 142, "blue")):
        m.slab(LineString(arc(0, 0, .58, .58, a0, a1)).buffer(.075, cap_style="flat"), .06, paint(k), z=.18, bevel=.02)
    needle(m, 142, .56)
    m.slab(moved(MARKS["bolt"](), 0, -.44, .32), .06, paint("gold"), z=.2, bevel=.02)


@symbol("deskclock")
def desk_clock(c):
    from emojikit.places import dial
    m = Model(c, 0, 0, 0, (4, 14, 0), 1)
    m.slab(union(rbox(-.94, -.94, .94, -.74, .06), poly((-.86, -.9), (.86, -.9), (.6, -.3), (-.6, -.3), r=.05)), .36, TIMBERDARK, z=-.12, bevel=.05)
    m.slab(disc(.86), .44, TIMBER, z=.0, bevel=.08, loc=(0, .06, 0))
    g = Model(c, 0, .06, .1, (4, 14, 0), 1)
    dial(g, 10, 9, .68, .14, w=.09, ink="indigo")


def clock_at(c, s=.64):
    draw(c, "🕒", 0, 0, s, .2)


@symbol("clock.arrow.2.circlepath", "clock.arrow.trianglehead.2.counterclockwise.rotate.90")
def clock_sync(c):
    g = union(*[rotated(arrow(arc(0, 0, .82, .82, 22, 158), .17, .48, .34), a) for a in (0, 180)])
    glyph(c, g, "blue", depth=.2)
    clock_at(c, .6)


@symbol("clock.arrow.trianglehead.clockwise.rotate.90.path.dotted")
def clock_later(c):
    m = glyph(c, arrow(arc(0, 0, .82, .82, 262, 12), .17, .48, .34), "blue", depth=.2)
    for a in (-34, -58, -82):
        m.slab(ell(.82*math.cos(R(a)), .82*math.sin(R(a)), .08), .2, paint("blue"), bevel=.05)
    clock_at(c, .6)


def sand_top(c):
    """Hourglass just turned over: all the sand is on top."""
    from emojikit.places import WOOD as W_, clear
    m = Model(c, 0, 0, 0, (10, 0, 0))
    for s in (-1, 1):
        m.lathe([(.4, s*.8), (.58, s*.78), (.62, s*.86), (.58, s*.93), (.4, s*.94)][::s], W_, bevel=.02, smooth=60)
    prof = spline([(.5, .78), (.52, .6), (.4, .34), (.16, .12), (.055, 0), (.16, -.12), (.4, -.34), (.52, -.6), (.5, -.78)])
    clear(m.lathe(prof[::-1], "white", bevel=0, smooth=180))
    inner = lambda y: np.interp(y, prof[::-1, 1], prof[::-1, 0]) - .045
    ys = np.linspace(.03, .68, 18)
    m.lathe([(max(inner(t), .012), t) for t in ys] + [(.01, .68)], SAND, bevel=0, smooth=50)
    for k in (-1, 1):
        m.tube([(k*.56, -.8, -.1), (k*.56, .8, -.1)], .05, W_)


symbol("hourglass.tophalf.filled", "hourglass.tophalf")(sand_top)


@symbol("hourglass.and.lock")
def time_locked(c):
    draw(c, "⏳", -.22, .06, .9)
    draw(c, "🔒", .46, -.42, .5, .9)


# ---------------------------------------------------------------- locks

@symbol("lock.document", "lock.doc")
def locked_page(c):
    page(c)
    draw(c, "🔒", .1, -.36, .54, .5)


@symbol("lock.heart")
def locked_heart(c):
    glyph(c, moved(heart(0, 0, .92), 0, -.02), "pink", depth=.24)
    draw(c, "🔒", 0, .0, .5, .3)


@family(r"lock\.(open\.)?rotation(\.open)?")
def rotation_lock(c, m):
    open_ = m[1] or m[2]
    glyph(c, arrow(arc(0, 0, .82, .82, 64, -238, 60), .17, .5, .34), "blue" if open_ else "blue", depth=.2)
    draw(c, "🔓" if open_ else "🔒", -.02, 0, .5, .3)


@symbol("lock.rectangle.on.rectangle.dashed")
def locked_windows(c):
    m = Model(c, 0, 0, 0, (-7, 9, 0), 1)
    f = rbox(-.68, -.48, .68, .48, .12)
    m.slab(moved(dashes(f, 14, .11), -.26, .34), .16, paint("slate"), bevel=.04)
    m.slab(moved(f, .22, -.26), .2, "white", z=.2, bevel=.05)
    m.slab(moved(f.buffer(.06), .22, -.26), .16, paint("blue"), z=.16, bevel=.05)
    draw(c, "🔒", .24, -.24, .4, .5)


# ---------------------------------------------------------------- tools and stationery

@symbol("eyedropper")
def dropper(c):
    pipette(c, .06, .08, .08, .92)
    raindrop(c, -.76, -.78, .1, .17, 0, "blue")


symbol("eyedropper.halffull")(lambda c: pipette(c, .62))
symbol("eyedropper.full")(lambda c: pipette(c, 1.0))


def pipette(c, level, x=0, y=0, s=1.0, fine=False):
    """fine: with a rounder bulb, for pictures that are shown large."""
    m = Gear(c, x, y, 0, (0, -14, -45), s)
    bulb = [(.18, .42), (.3, .58), (.32, .86), (.2, 1.12), (.02, 1.18)]
    if fine:
        bulb = np.maximum(spline([(.18, .42), (.29, .56), (.325, .76), (.3, .98), (.19, 1.13), (.004, 1.19)]), (.003, -9))
    m.lathe(bulb, "red", bevel=0 if fine else .01, smooth=180 if fine else 70)
    m.lathe([(.26, .3), (.3, .33), (.3, .43), (.26, .46), (.02, .46)], BLACK, bevel=.02)
    tube = [(.05, -1.2), (.07, -1.12), (.075, -.92), (.17, -.7), (.18, .32)]
    y1 = -1.1+1.36*level
    prof = [(np.interp(y, [p[1] for p in tube], [p[0] for p in tube])-.02, y) for y in np.linspace(-1.12, y1, 14)]
    m.lathe([*prof, (.01, y1)], T("#3F9BE8"), bevel=0, smooth=60)
    from emojikit.places import clear
    clear(m.lathe(tube, "white", bevel=0, smooth=60), "#D8E8FC", .16)


def marker(c, x=0, y=0, s=1.0, roll=-40):
    m = Gear(c, x, y, .1, (0, -14, roll), s)
    m.slab(poly((-.1, -.98), (.1, -.86), (.12, -.62), (-.12, -.62), r=.01), .16, "orange", bevel=.02)
    m.lathe([(.1, -.72), (.2, -.5), (.22, -.36), (.02, -.36)], BLACK, bevel=.02)
    m.lathe([(.22, -.38), (.26, -.2), (.26, .78), (.22, .86), (.02, .88)], "sun", bevel=.02)
    m.lathe([(.265, .3), (.265, .42)], BLACK, bevel=.01)


@symbol("highlighter")
def highlighter(c):
    marker(c, .16, .16, .92)
    Model(c, 0, -.8, 0).slab(rbox(-.9, -.1, .56, .1, .04), .06, "sun", bevel=.02)


@symbol("eraser.line.dashed")
def rubbing_out(c):
    draw(c, "🪌", .04, .14, .84)
    m = Model(c, 0, -.82, 0)
    for x in (-.02, .4, .82):
        m.slab(rbox(x-.14, -.065, x+.12, .065, .05), .12, paint("slate"), bevel=.04)


def pencil_at(c, x, y, s):
    draw(c, "✏️", x, y, s, .4)


@symbol("pencil.line")
def pencil_line(c):
    pencil_at(c, .08, .14, .84)
    Model(c, 0, -.84, 0).tube([(-.86, 0, 0), (.86, 0, 0)], .075, paint("blue"))


@symbol("pencil.and.scribble")
def scribble(c):
    p = spline([(-.92, -.1), (-.7, .28), (-.44, .34), (-.4, .06), (-.66, -.36), (-.6, -.66), (-.3, -.62), (-.02, -.44)])
    Model(c, 0, 0, 0).tube([(*q, 0) for q in p], .065, paint("blue"))
    pencil_at(c, .36, .2, .66)


@symbol("pencil.and.outline")
def pencil_outline(c):
    Model(c, 0, 0, 0).tube([(-.1+.8*math.cos(t), .8*math.sin(t), 0) for t in np.radians(np.linspace(24, 330, 60))], .065, paint("blue"))
    pencil_at(c, .16, .12, .74)


@symbol("pencil.and.ruler")
def pencil_ruler(c):
    m = Gear(c, -.52, 0, .2, (0, -10, 0), .84)
    pencil(m, -1.08, 1.08, .24)
    r = up(c, .36, 0, 0, 1, -12, 4)
    ob = r.slab(rbox(-.36, -.92, .36, .92, .06), .12, "sun", bevel=.03)
    for i in range(9):
        w = .3 if i % 2 == 0 else .17
        r.box(-.36+w/2+.02, -.72+i*.18, .065, w, .045, .02, T("#6A4A10"), .005)


@symbol("pencil.and.list.clipboard")
def pencil_clipboard(c):
    base(c, "📋", .96)
    pencil_at(c, .46, -.3, .56)


@symbol("pencil.and.ellipsis.rectangle")
def pencil_field(c):
    m = Model(c, -.04, -.12, 0, (-7, 9, 0), 1)
    f = rbox(-.88, -.44, .88, .44, .14)
    m.slab(f, .2, paint("blue"), bevel=.05)
    m.slab(f.buffer(-.1), .1, "white", z=.08, bevel=.02)
    for x in (-.5, -.12, .26):
        m.slab(ell(x, 0, .12), .08, paint("slate"), z=.14, bevel=.03)
    pencil_at(c, .5, .3, .56)


@symbol("compass.drawing")
def dividers(c):
    m = Gear(c, 0, 0, 0, (4, -12, 0), 1)
    m.rod((0, .62, 0), (0, .94, 0), .07, "steel")
    m.lathe([(.2, -.1), (.2, .1), (.02, .1)], "blue", (0, .5, 0), (90, 0, 0), bevel=.03)
    for k in (-1, 1):
        m.tube([(k*.06, .48, 0), (k*.42, -.52, 0)], .075, "steel")
        m.tube([(k*.42, -.52, 0), (k*.56, -.94, 0)], [.06, .015] if k < 0 else [.07, .05], "steel" if k < 0 else "sun")
    m.tube([(.36*math.sin(t), .5-.86*math.cos(t), .03) for t in np.linspace(-.62, .62, 16)], .035, "gold")
    m.ball(.0, -.36, .03, .07, "gold")


@symbol("wrench.adjustable")
def monkey_wrench(c):
    m = Gear(c, 0, 0, 0, (0, -14, -42), 1)
    m.slab(union(rbox(-.15, -1.0, .15, .3, .1)).difference(ell(0, -.84, .08)), .18, "red", bevel=.06)
    m.slab(poly((-.36, .1), (.34, .1), (.36, .46), (-.02, .46), (-.02, .98), (-.24, 1.02), (-.42, .7), r=.05), .24, "steel", bevel=.06)
    m.slab(poly((.08, .4), (.44, .4), (.44, .74), (.3, .98), (.12, .98), r=.04), .2, "steel", bevel=.05)
    m.lathe([(.11, -.13), (.11, .13), (.02, .13)], "gold", (.14, .26, .08), (0, 0, 90), bevel=.02)


@symbol("paint.bucket.classic")
def paint_bucket(c):
    m = Gear(c, -.14, .1, 0, (14, 0, -38), .92)
    m.lathe([(.52, -.62), (.56, -.58), (.56, .54), (.02, .54)], "steel", bevel=.02, n=80)
    m.ring(0, .54, 0, .55, .045, "steel")
    m.lathe([(.01, .52), (.5, .52), (.5, .56), (.01, .56)], "red", bevel=.005)
    m.tube([(.6*math.cos(t), .4+.62*math.sin(t), .1) for t in np.linspace(0, math.pi, 30)], .03, BLACK)
    c.depth += .8
    c.puff(blob((.24, .52), (.56, .5), (.78, .24), (.86, -.2), (.84, -.68), (.7, -.8), (.58, -.66), (.58, -.1), (.42, .14), (.2, .3)), "red", .5)
    c.depth -= .8


@symbol("loupe")
def loupe(c):
    m = Gear(c, 0, -.02, 0, (26, 0, 0), 1)
    m.lathe([(.86, -.8), (.9, -.72), (.8, -.3), (.62, .4), (.6, .62), (.52, .64), (.5, .5), (.02, .46)], T("#3A3F5C"), bevel=.02, n=90, smooth=45)
    m.lathe([(.01, .5), (.5, .5), (.5, .54), (.01, .6)], shiny("water"), bevel=0, smooth=60, n=80)
    m.lathe([(.615, .3), (.66, .34), (.64, .46), (.6, .48)], "gold", bevel=.01, n=80)


@symbol("scalemass")
def weight(c):
    m = up(c, 0, 0, 0, 1, -14, 8)
    m.loft([[(-.86, -.86, .46), (.86, -.86, .46), (.86, -.86, -.46), (-.86, -.86, -.46)], [(-.5, .4, .28), (.5, .4, .28), (.5, .4, -.28), (-.5, .4, -.28)]], T("#5C658C"), bevel=.09)
    m.ring(0, .62, 0, .24, .085, "steel", (90, 0, 0))
    m.slab(text("KG", 0, 0, .44, .84), .06, "white", loc=(0, -.36, .41), rot=(-8, 0, 0), bevel=.02)


@symbol("binoculars")
def binoculars(c):
    m = Gear(c, 0, .02, 0, (24, 0, 0), 1)
    k = T("#4A5276")
    for s in (-1, 1):
        a, b = (s*.26, .62, -.5), (s*.48, -.26, .5)
        m.turned(a, b, [(.17, -.1), (.2, 0), (.2, .24), (.32, .5), (.38, 1.0), (.4, 1.1), (.4, 1.3), (.33, 1.32), (.3, 1.24), (.02, 1.22)], k, smooth=50, bevel=.02)
        d = np.array(b)-np.array(a)
        d = d/np.linalg.norm(d)
        q = np.array(a)+d*1.2
        m.turned(tuple(q), tuple(q+d*.06), [(.31, 0), (.2, .05), (.02, .07)], shiny("#3F9BE8"), smooth=70, bevel=0)
        m.turned(tuple(np.array(a)-d*.16), a, [(.2, 0), (.21, .12), (.02, .14)], "blue", bevel=.02)
    m.rod((-.3, .34, 0), (.3, .34, 0), .1, k)
    m.rod((0, .2, .02), (0, .56, -.1), .1, "gold")


@symbol("bag")
def shopping_bag(c):
    m = up(c, 0, -.04, 0, 1, -22, 10)
    for z in (-.2, .24):
        m.tube([(-.32, .4, z), *[(.32*math.cos(t), .62+.3*math.sin(t), z) for t in np.linspace(math.pi, 0, 16)], (.32, .4, z)], .045, "red")
    m.loft([[(-.72, -.86, .34), (.72, -.86, .34), (.72, -.86, -.34), (-.72, -.86, -.34)], [(-.62, .5, .26), (.62, .5, .26), (.62, .5, -.26), (-.62, .5, -.26)]], "orange", bevel=.04)
    m.slab(heart(0, 0, .3), .06, "white", loc=(0, -.18, .32), rot=(-3, 0, 0), bevel=.02)


@symbol("bin.xmark")
def bin_x(c):
    base(c, resolve("trash"))
    badge(c, CROSS, "red")


@symbol("gearshape.2")
def two_gears(c):
    draw(c, "⚙️", -.3, .26, .68)
    draw(c, "⚙️", .46, -.44, .5, .3)


@symbol("flashlight.off")
def torch_off(c):
    m = Gear(c, 0, 0, 0, (0, -16, -45), 1)
    m.lathe([(.2, -1.12), (.24, -1.06), (.24, .3), (.02, .3)], T("#5C658C"), bevel=.02)
    for y in (-.9, -.76, -.62):
        m.ring(0, y, 0, .24, .025, "steel")
    m.lathe([(.25, .24), (.44, .6), (.46, .66), (.46, .92), (.38, .94), (.36, .84), (.02, .82)], "steel", bevel=.02, smooth=45)
    m.box(0, -.1, .24, .16, .34, .1, "red", .04)


@symbol("purchased")
def purchased(c):
    glyph(c, arrow([(-.32, .3), (-.32, -.42)], .22, .66, .46), "blue")
    glyph(c, stroke([(-.32, .3), *arc(.06, .38, .38, .42, 170, -80), (.02, -.04)], .22), "blue")


@symbol("mount")
def mount(c):
    glyph(c, [(poly((-.62, .42), (.62, .42), (0, .94), r=.05), "blue"), (rbox(-.78, .08, .78, .24, .06), "grey"), (rbox(-.78, -.24, .78, -.08, .06), "grey"), (poly((-.62, -.42), (.62, -.42), (0, -.94), r=.05), "blue")])


# ---------------------------------------------------------------- flags

def small_flag(c, k, kind):
    """Flag on a pole leaning to the side k; its cloth streams outwards."""
    m = Gear(c, 0, 0, .3 if k > 0 else 0, (0, 0, 0), 1)
    d, n = np.array((k*.44, .9)), np.array((.9, -k*.44))
    a = np.array((-k*.36, -.92))
    top = a+d*1.88
    m.rod((*a, 0), (*top, 0), .045, "steel")
    m.ball(*top, 0, .07, "gold")
    out = np.array((k*.62, -.16))
    P, im = [], None
    for v in np.linspace(0, 1, 9):
        q = top-d*(.86*(1-v)+.06)
        P.append([(*(q+out*.86*u+np.array((0, .05*math.sin(u*6)))), .06*math.sin(u*6.3)) for u in np.linspace(0, 1, 24)])
    P = np.array(P)
    if k < 0:
        P = P[:, ::-1]
    if kind == "check":
        t = [(rbox(0, 0, 1, 1, .0001), "#FFFFFF")] + [(rbox(i/4, j/4, (i+1)/4, (j+1)/4, .0001), "#26262F") for i in range(4) for j in range(4) if (i+j) % 2]
        im = picture(t, (0, 0, 1, 1), 300)
    m.surface(P, "white" if kind == "check" else kind, .04, im)


FLAGS = {"flag.2.crossed": ("blue", "red"), "flag.and.flag.filled.crossed": ("white", "red"), "flag.filled.and.flag.crossed": ("red", "white"),
         "flag.checkered.2.crossed": ("check", "check"), "flag.pattern.checkered.2.crossed": ("check", "check")}


@family("|".join(map(re.escape, FLAGS)))
def crossed_flags(c, m):
    a, b = FLAGS[m[0]]
    small_flag(c, -1, a)
    small_flag(c, 1, b)


@symbol("flag.pattern.checkered.lc")
def launch(c):
    draw(c, "🏁", -.02, .26, .74)
    Model(c, .36, -.6, .8, (-6, 10, 0), 1).slab(text("LC", 0, 0, .56), .24, paint("blue"), bevel=.07)


# ---------------------------------------------------------------- solids

SOLID = T("#5B8FE8")


def cube(c, mat=SOLID, s=1.0):
    m = Gear(c, 0, 0, 0, (30, -45, 0), s)
    m.box(0, 0, 0, 1.08, 1.08, 1.08, mat, .05)
    return m


symbol("cube", "cube.box")(cube)


@symbol("cube.transparent")
def clear_cube(c):
    m = Gear(c, 0, 0, 0, (30, -45, 0), 1)
    m.box(0, 0, 0, 1.0, 1.0, 1.0, glass("#9CC8F8", .3), .02)
    h = .52
    for a in (-1, 1):
        for b in (-1, 1):
            for p, q in (((-h, a*h, b*h), (h, a*h, b*h)), ((a*h, -h, b*h), (a*h, h, b*h)), ((a*h, b*h, -h), (a*h, b*h, h))):
                m.tube([p, q], .05, SOLID)


@symbol("cone")
def cone(c): Gear(c, 0, -.02, 0, (20, 0, 0), 1).lathe([(.01, -.78), (.8, -.78), (.8, -.74), (.02, .98)], "orange", bevel=.02, n=96, smooth=50)


@symbol("cylinder")
def cylinder(c): Gear(c, 0, 0, 0, (24, 0, 0), 1).lathe([(.01, -.78), (.74, -.78), (.74, .74), (.01, .74)], "green", bevel=.04, n=96)


@symbol("cylinder.split.1x2")
def database(c):
    m = Gear(c, 0, 0, 0, (24, 0, 0), 1)
    for y in (-.76, .04):
        m.lathe([(.01, y), (.76, y), (.76, y+.7), (.01, y+.7)], "green", bevel=.05, n=96)
        m.ball(.3, y+.32, .7, .055, "sun")
    m.lathe([(.6, -.2), (.6, .2)], T("#33405E"), bevel=.0, n=80)


@symbol("pyramid")
def pyramid(c):
    m = Gear(c, 0, 0, 0, (14, 34, 0), 1)
    m.loft([[(-.72, -.74, .72), (.72, -.74, .72), (.72, -.74, -.72), (-.72, -.74, -.72)], [(-.02, .9, .02), (.02, .9, .02), (.02, .9, -.02), (-.02, .9, -.02)]], "gold", bevel=.03)


@symbol("torus")
def torus(c): Gear(c, 0, 0, 0, (38, 0, 0), 1).ring(0, 0, 0, .6, .33, "purple")


# ---------------------------------------------------------------- animals, boxes, pages, wands

@symbol("shippingbox.and.arrow.backward")
def send_back(c):
    draw(c, "📦", .22, .04, .82)
    Model(c, -.52, -.42, .9, (-6, 10, 0), .6).slab(LEFT, .34, paint("blue"), bevel=.09)


HEXF = Polygon([(.96*math.cos(a), .96*math.sin(a)) for a in np.radians(np.arange(30, 390, 60))]).buffer(-.1).buffer(.1)


def capture(c):
    m = Model(c, 0, 0, 0, (-7, 9, 0), 1.03)
    m.slab(HEXF, .24, paint("blue"), bevel=.07)
    k = HEXF.buffer(-.14)
    ob = m.slab(k, .06, "water", z=.1, bevel=.015)
    m.print(ob, [(k, "#BFE4FF")])
    m.slab(poly((-1, -1), (-1, -.3), (-.36, .16), (.04, -.22), (.4, .1), (1, -.4), (1, -1), r=.03).intersection(k.buffer(-.02)), .08, "green", z=.15, bevel=.025)
    m.ball(-.24, .42, .15, (.17, .17, .1), "sun")


symbol("spatial.capture")(capture)


@symbol("spatial.capture.on.hexagon")
def captures(c):
    Model(c, .2, .12, 0, (-7, 9, 0), .84).slab(HEXF, .24, paint("slate"), bevel=.07)
    c.depth += .4
    with c.at(-.14, -.08, .86):
        capture(c)
    c.depth -= .4


@symbol("zipper.page")
def zip_page(c):
    m = Gear(c, 0, 0, 0, (4, -14, 3), 1)
    m.slab(rbox(-.68, -.92, .68, .92, .1), .12, "white", bevel=.04)
    m.slab(rbox(-.13, -.5, .13, .93, .02), .03, T("#5C658C"), z=.06, bevel=.008)
    for i in range(9):
        m.box(-.07 if i % 2 else .07, .82-i*.13, .09, .16, .09, .06, "gold", .02)
    m.box(0, -.42, .12, .26, .24, .12, "red", .04)
    m.slab(rbox(-.09, -.8, .09, -.46, .06).difference(rbox(-.035, -.74, .035, -.62, .02)), .06, "red", z=.14, bevel=.02)


@symbol("table.badge.more")
def table_more(c):
    base(c, resolve("table"))
    badge(c, MARKS["ellipsis"](), "blue")


PALE_WAND = [False]


def stick_(c, x=0, y=0, s=1.0):
    BLACK, white = ("white", T("#3A3D4C")) if PALE_WAND[0] else (globals()["BLACK"], "white")
    m = Gear(c, x, y, .2, (0, -10, 45), s)
    m.rod((0, -.9, 0), (0, .62, 0), .1, BLACK, .09)
    m.rod((0, .56, 0), (0, .92, 0), .098, white)
    m.rod((0, -1.0, 0), (0, -.72, 0), .11, white)


def wand_rays(c):
    stick_(c, .2, -.2, .84)
    m = Model(c, -.34, .34, 0)
    rays(m, 0, 0, .34, .6, (0, 45, 90, 135, 180, 225, 270), .055, "gold")


def wand_outline(c):
    Model(c, 0, 0, 0).tube([(-.06+.82*math.cos(t), .02+.82*math.sin(t), 0) for t in np.radians(np.linspace(-20, 290, 60))], .065, paint("blue"))
    stick_(c, .16, -.14, .8)


def wand_sparkles(c):
    stick_(c, -.12, -.12)
    for x, y, s in ((.62, .6, .34), (.12, .74, .2), (.76, .1, .2)):
        Gear(c, x, y, .3).pillow(spark(s), "gold", .7)


def pale_wand(c, f):
    PALE_WAND[0] = True
    f(c)
    PALE_WAND[0] = False



for _n, _f in (("rays", wand_rays), ("outline", wand_outline), ("sparkles", wand_sparkles), ("stars", wand_sparkles)):
    symbol(f"wand.and.{_n}.inverse")(lambda c, f=_f: pale_wand(c, f))
    if _f is not wand_sparkles:
        symbol(f"wand.and.{_n}")(_f)


def lasso(c, x=0, y=0, s=1.0):
    m = Gear(c, x, y, 0, (0, -10, 0), s)
    k = ["crust", T("#C98A3C")]
    p = [(.8*math.cos(t), .24+.58*math.sin(t), 0) for t in np.radians(np.linspace(-62, 298, 80))]
    m.rope(p, .1, k, 20)
    m.rope(spline([(.36, -.28, .06), (.2, -.5, .1), (.46, -.62, .06), (.56, -.4, 0), (.36, -.26, .1), (.12, -.42, .08), (.02, -.7, .04), (-.1, -.92, 0)]), .09, k, 9)


symbol("lasso")(lambda c: lasso(c))


@symbol("lasso.sparkles", "lasso.and.sparkles", "lasso.badge.sparkles")
def lasso_magic(c):
    lasso(c, .1, -.06, .86)
    for x, y, s in ((-.6, .56, .36), (-.24, .84, .18), (-.84, .1, .18)):
        Gear(c, x, y, .6).pillow(spark(s), "gold", .7)


@symbol("flashlight.slash")
def no_torch(c):
    from . import struck
    struck(c, "flashlight.off")
