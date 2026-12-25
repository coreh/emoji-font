"""Things people wear, carry, eat, play with and are healed by; speech bubbles, waveforms, laurels."""
from emoji.activities import balloon, grip, medal, oval_ball, pin, soccer, stitched, strings, ball as patterned       # noqa: F401
from emoji.body import _ear, clay as sculpted
from emojikit.gear import paint as coloured
from emojikit.kitchen import steam, straw
from emojikit.palette import glass, shiny
from . import SHAPES, SKY, family, flat, resolve, symbol, when
from .kit import *                                             # noqa: F401,F403
from .kit import paint
from .marks import put
from .people import TILT, waves, whole
from .shapes import FORMS, ORBIT, inside

RUBBER = T("#4A5070")


# ---------------------------------------------------------------- speech bubbles

def speech(k=-1, up=False, middle=False):
    if middle:
        g = union(rbox(-.94, -.56, .94, .8, .3), poly((-.24, -.4), (.24, -.4), (0, -.94), r=.05))
        return mirrored(g, 1, -1) if up else g
    return SHAPES["bubble.left" if k < 0 else "bubble.right"][0]


for _n, _g in (("bubble bubble.left", lambda: speech(-1)), ("bubble.right", lambda: speech(1)), ("bubble.middle.bottom", lambda: speech(0, middle=True)), ("bubble.middle.top", lambda: speech(0, True, True))):
    for _k in _n.split():
        symbol(_k)(lambda c, g=_g: sign(c, [], "blue", shape=g()))


@symbol("bubble.left.and.bubble.right")
def talk(c, content=None):
    with c.at(-.24, .22, .72):
        sign(c, [], "blue", shape=speech(-1))
    c.depth += .4
    with c.at(.26, -.2, .72):
        sign(c, content or [], "green", shape=speech(1))
    c.depth -= .4


symbol("bubble.left.and.exclamationmark.bubble.right")(lambda c: talk(c, moved(BANG, 0, .14, .8)))
symbol("bubble.left.and.text.bubble.right")(lambda c: talk(c, union(rbox(-.6, .3, .6, .46, .07), rbox(-.6, -.06, .3, .1, .07))))


@symbol("bubble.and.pencil")
def compose(c):
    with c.at(-.08, -.08, .88):
        sign(c, [], "blue", shape=speech(-1))
    draw(c, "✏️", .42, .4, .56, .7)


# ---------------------------------------------------------------- balls and playing fields

symbol("australian.football")(lambda c: oval_ball(c, "red", 1.04, .72, False))


@symbol("cricket.ball")
def cricket_ball(c):
    m = Gear(c, 0, 0, 0, (0, 0, -42), .92)
    m.ball(0, 0, 0, 1, "red")
    for q, w, k in ((0, .03, "cream"), (-.13, .018, "cream"), (.13, .018, "cream")):
        r = math.sqrt(1-q*q)
        m.tube([(q, r*math.cos(t), r*math.sin(t)) for t in np.linspace(-.1, math.pi+.1, 60)], w, k)
    for t in np.linspace(.25, math.pi-.25, 13):
        for q in (-.13, .13):
            m.tube([(q-.045, .985*math.cos(t), .985*math.sin(t)), (q+.045, .985*math.cos(t), .985*math.sin(t))], .02, "cream")


@symbol("soccerball.inverse", "soccerball.circle.inverse")
def dark_soccer(c):
    def flipped(P):
        a = np.array(soccer(P))
        a[:, :3] = 255-a[:, :3]
        a[:, 2] = np.maximum(a[:, 2], np.where(a[:, 0] < 128, a[:, 2]+40, a[:, 2]))
        return a
    patterned(c, "dark", flipped, (18, -14, 6))


def bases(c, y=0.0, k=1.0, hot=0):
    m = Gear(c, 0, y, 0, (24, 0, 0), k)
    m.slab(rotated(rbox(-.66, -.66, .66, .66, .08), 45), .14, "green", bevel=.05)
    m.slab(rotated(rbox(-.52, -.52, .52, .52, .06), 45), .06, T("#D39A5C"), z=.09, bevel=.02)
    for i, (a, b) in enumerate(((.56, .0), (0, .56), (-.56, .0))):
        m.slab(moved(rotated(rbox(-.21, -.21, .21, .21, .04), 45), a, b), .16, "white" if i else "sun", z=.17, bevel=.05)


symbol("baseball.diamond.bases")(lambda c: bases(c))


@symbol("baseball.diamond.bases.outs.indicator")
def outs(c):
    bases(c, .24, .78)
    m = Model(c, 0, -.76, .3)
    for x, k in ((-.36, "red"), (0, "red"), (.36, "grey")):
        m.ball(x, 0, 0, .14, paint(k))


@symbol("sportscourt")
def court(c):
    m = Gear(c, 0, 0, 0, (-10, 9, 0), 1.03)
    f = rbox(-.96, -.66, .96, .66, .12)
    m.slab(f, .2, T("#4E9E52"), bevel=.06)
    w = .05
    g = union(f.buffer(-.1).difference(f.buffer(-.1-w)), rbox(-w/2, -.56, w/2, .56, .001), ringed(0, 0, .22, w), ell(0, 0, .05))
    for k in (-1, 1):
        a = affinity.scale(union(rbox(.54, -.3, .88, .3, .001).difference(rbox(.54+w, -.3+w, .9, .3-w, .001))), k, 1, origin=(0, 0))
        g = union(g, a)
    m.slab(g, .05, "white", z=.11, bevel=.012)


@symbol("hockey.puck")
def puck(c):
    m = Gear(c, 0, 0, 0, (32, 0, 0), .93)
    m.lathe([(.96, -.26), (1.0, -.2), (1.0, .2), (.96, .26), (.01, .26)], T("#3A3E54"), bevel=.02, n=110)
    m.ring(0, .26, 0, .74, .02, RUBBER)


@symbol("surfboard")
def surfboard(c):
    m = Gear(c, 0, 0, 0, (0, -18, -42), 1)
    g = blob((0, 1.16), (.2, .8), (.33, .2), (.3, -.5), (.14, -1.0), (0, -1.1), (-.14, -1.0), (-.3, -.5), (-.33, .2), (-.2, .8))
    ob = m.slab(g, .14, "orange", bevel=.06)
    m.print(ob, [(g.buffer(-.07), "#FFE9B8"), (union(rbox(-.05, -2, .05, 2, .001), rbox(-1, .1, 1, .2, .001), rbox(-1, -.02, 1, .05, .001)).intersection(g.buffer(-.07)), "#EC4632")])


@symbol("tennis.racket")
def racket(c):
    m = Gear(c, .0, .02, 0, (0, -14, -42), 1.02)
    g = ell(0, .5, .42, .52)
    strings(m, g, .125, .015, "white")
    m.tube([(a, b, 0) for a, b in arc(0, .5, .42, .52, 0, 354, 60)], .06, "red", True)
    for k in (-1, 1):
        m.tube([(k*.2, .05, 0), (k*.03, -.32, 0)], .045, "red")
    grip(m, -1.02, -.32, .08, "indigo")


@symbol("oar.2.crossed")
def oars(c):
    for k in (-1, 1):
        m = Gear(c, 0, 0, .1*k, (0, -8, k*40), 1)
        m.rod((0, -.5, 0), (0, 1.0, 0), .05, "crust")
        m.rod((-.12, 1.02, 0), (.12, 1.02, 0), .055, "dark")
        g = blob((-.07, -.34), (.07, -.34), (.19, -.62), (.17, -1.12), (-.17, -1.12), (-.19, -.62))
        ob = m.slab(g, .09, "crust", bevel=.035)
        m.slab(g.intersection(rbox(-1, -1.3, 1, -.86, .001)).buffer(.012), .1, "red", bevel=.03)


@symbol("helmet")
def helmet(c):
    m = Gear(c, 0, -.02, 0, (10, -58, 0), 1)

    def f(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        d = smax(ellipsoid(P, (0, -.1, 0), (.72, .82, .98)), -.06+.16*np.abs(z)**2*(z > 0)-.1*np.clip(-z, 0, 1)-y, .06)
        d = smax(d, -ellipsoid(P, (0, -.2, 0), (.6, .66, .85)), .03)
        for q in (-.34, 0, .34):
            d = smax(d, -capsule3(P*(1, .55, 1), (q, .44-.2*abs(q), .5), (q*.8, .44-.2*abs(q), -.5), .085), .04)
        return d
    m.clay(f, (-.8, -.3, -1.05), (.8, .85, 1.05), "sun", .022)
    for k in (-1, 1):
        m.tube([(k*.62, .0, .3), (k*.52, -.34, .22), (k*.24, -.62, .3), (0, -.68, .34)], .04, "indigo")
        m.tube([(k*.62, .0, -.3), (k*.52, -.34, .22)], .035, "indigo")
    m.ball(0, -.68, .34, (.12, .06, .08), "dark")


# ---------------------------------------------------------------- medicine

@symbol("cross.case")
def first_aid(c):
    m = Gear(c, 0, -.1, 0, (10, -18, 0), 1)
    m.box(0, -.06, 0, 1.76, 1.2, .56, "red", .12)
    m.tube([(x, y, 0) for x, y in spline([(-.36, .5), (-.36, .78), (-.2, .84), (.2, .84), (.36, .78), (.36, .5)])], .065, "white")
    m.box(0, .24, 0, 1.79, .05, .59, T("#B83024"), .02)
    m.slab(moved(MARKS["cross"](), 0, -.14, .66), .1, "white", z=.3, bevel=.03)


@symbol("pet.carrier")
def carrier(c):
    m = Gear(c, 0, -.1, 0, (10, -18, 0), 1)
    f = union(rbox(-.88, -.68, .88, .3, .16), rbox(-.76, -.2, .76, .52, .26))
    m.slab(f, .6, "blue", bevel=.12)
    m.tube([(x, y, 0) for x, y in spline([(-.36, .48), (-.36, .78), (-.2, .86), (.2, .86), (.36, .78), (.36, .48)])], .065, "indigo")
    paw = union(blob((0, .02), (.2, -.1), (.26, -.3), (.1, -.36), (0, -.32), (-.1, -.36), (-.26, -.3), (-.2, -.1)), ell(-.29, .02, .085, .12, 18), ell(-.11, .19, .085, .125, 6), ell(.11, .19, .085, .125, -6), ell(.29, .02, .085, .12, -18))
    m.slab(rbox(-.56, -.54, .56, .34, .2), .06, "white", z=.3, bevel=.02)
    m.slab(moved(paw, 0, -.04, 1.05), .08, "hair", z=.35, bevel=.03)


@symbol("cross.vial", "vial")
def vial(c):
    m = Gear(c, 0, -.02, 0, (10, 0, 0), 1)
    m.lathe([(.46, -.92), (.52, -.86), (.52, .3), (.44, .46), (.28, .54), (.26, .62), (.01, .62)], glass("#D6E8FB", .25), smooth=60)
    m.lathe([(.46, -.86), (.47, .08), (.01, .08)], "water", smooth=60)
    m.lathe([(.36, .6), (.38, .64), (.38, .86), (.34, .92), (.01, .92)], "steel", bevel=.02)
    m.rod((0, .9, 0), (0, .94, 0), .2, "red")
    m.lathe([(.53, -.62), (.54, -.61), (.54, .1), (.53, .11)], "white")
    m.slab(moved(MARKS["cross"](), 0, -.26, .4), .08, "red", z=.55, bevel=.025)


@symbol("pills")
def pills(c):
    m = Gear(c, -.18, .2, 0, (0, 0, 45), 1)
    t = np.linspace(0, math.pi/2, 14)
    m.lathe([(.34*math.sin(q)+1e-3, -.44-.34*math.cos(q)) for q in t]+[(.34, 0)], "sun", smooth=80, bevel=0)
    m.lathe([(.355, -.02)]+[(.355*math.cos(q)+1e-3, .44+.355*math.sin(q)) for q in t], "red", smooth=80, bevel=0)
    q = Gear(c, .5, -.5, .3, (46, 0, 20), .44)
    q.lathe([(.9, -.2), (1.0, -.1), (1.0, .1), (.9, .2), (.01, .22)], "white", bevel=.04)
    q.box(0, .21, 0, 1.7, .03, .09, T("#A9B4D6"), .01)


@symbol("medical.thermometer")
def fever(c):
    m = Gear(c, .02, .0, 0, (0, -14, -45), 1)
    g = union(rbox(-.25, -.36, .25, 1.12, .22), poly((-.2, -.2), (.2, -.2), (.09, -.8), (-.09, -.8), r=.03))
    m.slab(g, .3, "white", bevel=.12)
    m.rod((0, -.76, 0), (0, -1.12, 0), .075, "steel"); m.ball(0, -1.12, 0, .075, "steel")
    m.slab(rbox(-.15, .1, .15, .68, .05), .05, T("#BFE2C4"), z=.145, bevel=.015)
    m.slab(moved(rotated(text("38", 0, 0, .2), 90), 0, .39), .03, "dark", z=.17, bevel=.005)
    m.rod((0, .88, .12), (0, .88, .19), .1, "red")


@symbol("inhaler")
def inhaler(c):
    m = Gear(c, -.02, 0, 0, (6, -24, 0), 1)
    body = union(affinity.rotate(rbox(-.3, -.5, .3, .56, .1), 14, origin=(0, 0)), affinity.rotate(rbox(-.2, -.84, .74, -.4, .1), -12, origin=(0, -.6)))
    m.slab(soften(body, .03), .56, "blue", bevel=.13)
    a = Vector((-.13, .5, 0)); d = Vector((-math.sin(R(14)), math.cos(R(14)), 0))
    m.rod(a, a+d*.36, .23, "steel", bevel=.04)
    m.rod(a+d*.34, a+d*.42, .15, "steel", bevel=.02)
    m.slab(affinity.rotate(rbox(.7, -.86, .92, -.42, .06), -12, origin=(0, -.6)), .5, "sun", bevel=.1)
    m.slab(affinity.rotate(rbox(-.18, -.2, .18, .3, .05), 14, origin=(0, 0)), .06, "white", z=.28, bevel=.02)


@symbol("ivfluid.bag")
def drip(c):
    m = Gear(c, 0, .1, 0, (4, -14, 0), 1)
    f = rbox(-.52, -.56, .52, .72, .14)
    m.slab(f, .3, glass("#D8E8FA", .3), bevel=.12)
    m.slab(rbox(-.43, -.47, .43, .34, .08), .2, "water", bevel=.08)
    m.slab(rbox(-.2, .66, .2, .86, .06).difference(rbox(-.09, .72, .09, .8, .03)), .1, "steel", bevel=.03)
    m.slab(rbox(-.3, -.32, .3, .2, .06), .04, "white", z=.16, bevel=.012)
    m.slab(drop(0, -.08, .17), .06, "red", z=.19, bevel=.02)
    m.rod((0, -.5, 0), (0, -.74, 0), .08, "steel")
    m.tube([(x, y, 0) for x, y in spline([(0, -.7), (0, -.92), (.2, -1.0), (.5, -.96), (.72, -.9)], n=10)], .035, "red")


@symbol("blood.pressure.cuff")
def pressure(c):
    m = Gear(c, .2, .2, 0, (16, -20, 0), .98)
    m.band([(.5*math.cos(R(t)), 0, .5*math.sin(R(t))) for t in np.linspace(60, 420, 72)], 1.1, "blue", .1, up=(0, 1, 0))
    m.band([(.57*math.cos(R(t)), 0, .57*math.sin(R(t))) for t in np.linspace(62, 118, 20)], 1.12, "indigo", .06, up=(0, 1, 0))
    m.slab(rbox(-.12, -.2, .12, .2, .04), .04, "white", loc=(-.06, 0, .6), bevel=.012)
    p = spline([(.1, -.5), (.12, -.82), (-.1, -.96), (-.4, -.9), (-.62, -.8)], n=10)
    k = Gear(c, .2, .2, .3, (0, 0, 0), .98)
    k.tube([(x, y, 0) for x, y in p], .045, "dark")
    k.ball(-.84, -.72, 0, (.26, .19, .19), "red", (0, 0, -24))
    k.rod((-.66, -.8, 0), (-.56, -.84, 0), .08, "steel")


@symbol("flask")
def flask(c):
    m = Gear(c, 0, -.02, 0, (8, 0, 0), 1)
    m.lathe([(.7, -.9), (.8, -.82), (.78, -.72), (.24, .2), (.24, .8), (.32, .86), (.32, .92), (.22, .92)], glass("#D6E8FB", .22), smooth=60)
    m.lathe([(.68, -.86), (.74, -.78), (.7, -.68), (.42, -.2), (.01, -.2)], "green", smooth=60)
    m.ball(-.14, -.06, .1, .07, "green"); m.ball(.1, .12, .1, .05, "green")
    for y in (.0, .2, .4):
        m.tube([(-.06, y, .26 if y > .15 else .36), (.1, y, .25 if y > .15 else .35)], .018, "steel")


@symbol("testtube.2")
def tubes(c):
    for x, k, h, z in ((-.42, "red", .3, 0), (.42, "green", -.1, 0)):
        m = Gear(c, x, 0, z, (6, 0, 0), 1)
        t = np.linspace(-math.pi/2, 0, 12)
        low = [(.27*math.cos(q)+1e-3, -.62+.27*math.sin(q)) for q in t]
        m.lathe([*low, (.27, .8), (.34, .84), (.34, .92), (.22, .92)], glass("#D6E8FB", .22), smooth=60)
        m.lathe([(.21*math.cos(q)+1e-3, -.62+.21*math.sin(q)) for q in t]+[(.21, h), (.01, h)], k, smooth=60)
        for y in (.0, .24, .48):
            m.tube([(-.02, y, .28), (.14, y, .25)], .02, "steel")


# ---------------------------------------------------------------- drops

DROP = union(ell(0, -.3, .58), poly((-.54, -.1), (0, .95), (.54, -.1), r=.02)).buffer(.03).buffer(-.03)


@symbol("drop.degreesign")
def warm_water(c):
    draw(c, "💧", -.16, -.06, .92)
    Model(c, .62, .62, .1, TILT).slab(ringed(0, 0, .2, .13), .2, paint("red"), bevel=.06)


@symbol("drop.halffull")
def half_drop(c):
    m = Gear(c, 0, 0, 0, TILT, 1)
    m.slab(DROP.difference(DROP.buffer(-.13)), .3, paint("blue"), bevel=.09)
    m.slab(DROP.buffer(-.05), .1, "white", z=-.06, bevel=.02)
    x = np.linspace(-.7, .7, 40)
    low = Polygon([*zip(x, -.24+.05*np.sin(x*7)), (.7, -1.2), (-.7, -1.2)])
    m.slab(DROP.buffer(-.1).intersection(low), .2, "water", z=0, bevel=.05)


@symbol("drop.keypad.rectangle")
def dispenser(c):
    m = Gear(c, 0, 0, 0, TILT, 1.04)
    f = rbox(-.98, -.7, .98, .7, .18)
    m.slab(f, .22, paint("slate"), bevel=.07)
    m.slab(f.buffer(-.13), .06, "white", z=.11, bevel=.02)
    m.slab(moved(DROP, -.4, .02, .44), .14, "water", z=.17, bevel=.06)
    for i in range(3):
        for j in range(3):
            m.slab(ell(.16+i*.22, .27-j*.27, .08), .12, paint("royal"), z=.15, bevel=.04)


@symbol("drop.transmission")
def gearbox_oil(c):
    m = Gear(c, 0, 0, 0, TILT, 1.02)
    g = union(ell(0, 0, .76), *[rotated(poly((-.12, .6), (.12, .6), (.075, .95), (-.075, .95), r=.02), i*30) for i in range(12)]).difference(ell(0, 0, .58))
    m.slab(g, .3, paint("slate"), bevel=.07)
    m.slab(ell(0, 0, .62), .1, "white", z=-.04, bevel=.02)
    m.slab(moved(DROP, 0, .02, .46), .2, "red", z=.08, bevel=.08)


# ---------------------------------------------------------------- ears, headphones, earbuds

@symbol("ear.and.waveform")
def hearing(c):
    whole(c, "👂", -.4, 0, .88)
    m = Model(c, .56, 0, .1, TILT)
    for x, h in ((-.24, .24), (-.04, .56), (.16, .34), (.36, .16)):
        m.slab(rbox(x-.06, -h, x+.06, h, .055), .2, paint("blue"), bevel=.05)


@symbol("hearingdevice.and.signal.meter")
def hearing_signal(c):
    whole(c, "🦻", .22, 0, .92)
    m = Model(c, -.76, 0, .1)
    for i, k in enumerate(("grey", "green", "green", "green")):
        m.ball(0, .6-i*.4, 0, .125, paint(k))


def headphones(c, over=False, mic=False, mat="blue", pad=RUBBER):
    m = Gear(c, 0, -.04, 0, (4, -20, 0), 1)
    m.tube([(.7*math.cos(t), .08+.82*math.sin(t), 0) for t in np.linspace(-.1, math.pi+.1, 50)], .06 if mic else .085, "dark" if mic else mat)
    if not mic:
        m.tube([(.64*math.cos(t), .06+.76*math.sin(t), 0) for t in np.linspace(.4, math.pi-.4, 30)], .1, pad)
    r = .72 if mic else 1.18 if over else 1
    for k in (-1, 1):
        q = Gear(c, 0, -.04, 0, (4, -20, 0), 1)
        x = k*(.66 if mic else .64)
        q.lathe([(.36, 0), (.39, .05), (.39, .13), (.32, .22), (.02, .24)], mat, (x, -.34, 0), (0, 0, -k*90+(k*8 if over else 0)), scale=(1.2*r, 1, r), bevel=.03)
        q.lathe([(.35, 0), (.38, -.07), (.33, -.24), (.18, -.26)][::-1], pad, (x, -.34, 0), (0, 0, -k*90+(k*8 if over else 0)), scale=(1.2*r, 1, r), bevel=.03, smooth=60)
        if not mic:
            q.lathe([(.12, .2), (.12, .255), (.01, .256)], "sun" if over else "white", (x, -.34, 0), (0, 0, -k*90), bevel=.01)
    return m


symbol("headphones.over.ear")(lambda c: headphones(c, True, mat="indigo", pad=T("#7D88C8")))


@symbol("headphones.dots")
def headphones_level(c):
    draw(c, "🎧", 0, .2, .78)
    m = Model(c, 0, -.8, .2)
    for i, k in enumerate(("green", "green", "green", "grey")):
        m.ball(-.54+i*.36, 0, 0, .13, paint(k))


@symbol("headset")
def headset(c):
    with c.at(0, .06, .92):
        headphones(c, mic=True)
    m = Gear(c, 0, .023, 0, (4, -20, 0), .92)
    m.tube([(x, y, z) for x, y, z in np.c_[spline([(.74, -.5), (.72, -.78), (.46, -.92), (.16, -.9)], n=12), np.linspace(.1, .4, 37)]], .04, "dark")
    m.ball(.1, -.9, .42, (.17, .1, .11), "red")


BUD, TIP = "blue", T("#3E4666")


def earbud(c, k, x=0.0, y=0.0, s=1.0, kind="stem", z=0.0):
    """k = 1: worn in the left ear, its tip pointing right."""
    m = Gear(c, x, y, z, (0, 0, 0), s)
    if kind == "bone":                                       # a pad before the ear and a hook over it
        p = [(k*a, b) for a, b in spline([(-.3, .5), (.1, .88), (.6, .66), (.74, .1), (.5, -.5), (.12, -.72)], n=12)]
        m.tube([(a, b, 0) for a, b in p], list(np.linspace(.16, .075, len(p))), "indigo")
        m.clay(lambda P: capsule3(P, (-k*.38, .36, .04), (k*.1, -.1, .1), .3, .24), (-1, -.6, -.5), (1, .9, .6), BUD)
        m.lathe([(.12, 0), (.12, .03), (.01, .035)], "sun", (-k*.38, .36, .34), (90, 0, 0), bevel=.01)
        return
    big = kind == "inear"
    if kind == "ball":
        m.ball(-k*.24, .16, 0, (.6, .6, .5), BUD)
        m.lathe([(.16, 0), (.16, .03), (.01, .035)], "white", (-k*.34, .2, .47), (84, -k*12, 0), bevel=.01)
        o, r = Vector((k*.32, -.2, .3)), 1.0
    else:
        def body(P):
            d = ellipsoid(P, (-k*.12, .42, 0), (.44, .48, .4))
            return smin(d, capsule3(P, (-k*.14, .2, 0), (-k*.12, -.74, 0), .24, .17), .14)
        m.clay(body, (-1, -1.1, -.6), (1, 1.1, .6), BUD, .022)
        m.rod((-k*.12, -.84, 0), (-k*.12, -.95, 0), .13, "steel")
        o, r = Vector((k*.2, .48, .22)), 1.06 if big else .82
    d = Vector((k*.86, 0, .5)).normalized()
    m.turned(o, o+d, [(max(a, .01), b) for a, b in spline([(.24*r, -.1), (.36*r, .0), (.4*r, .12), (.36*r, .28), (.22*r, .4), (.15*r, .42)], n=6)], TIP if big or kind == "ball" else "white", smooth=70, bevel=0)
    m.turned(o+d*.42*1, o+d*1.42, [(.13*r, -.03), (.13*r, .012), (.01, .014)], "steel" if big or kind == "ball" else TIP, bevel=.004)


KINDS = {"": ("stem", .48), ".in.ear": ("inear", .5), ".stemless": ("ball", .5), ".bone.conduction": ("bone", .5)}
for _n, (_kind, _dx) in KINDS.items():
    symbol("earbuds"+_n)(lambda c, q=_kind, dx=_dx: [earbud(c, k, k*dx*(-1 if q in ("bone",) else 1), 0, .62 if q != "stem" else .72, q) for k in (-1, 1)])
    for _side, _k in (("left", 1), ("right", -1)):
        symbol("earbud."+_side if not _n else f"earbuds{_n}.{_side}")(lambda c, q=_kind, k=_k: earbud(c, k, {"stem": -k*.04, "inear": -k*.04, "ball": -k*.02, "bone": -k*.02}[q], 0, {"stem": .96, "inear": .92, "ball": 1.0, "bone": 1.0}[q], q))


@symbol("earbuds.case")
def bud_case(c):
    m = Gear(c, 0, 0, 0, (14, -18, 0), 1)
    f = lambda P: roundbox(P, (0, 0, 0), (.86, .62, .4), .3)
    m.clay(f, (-.92, -.68, -.46), (.92, .68, .46), "blue", .022)
    m.clay(lambda P: smax(f(P)-.014, np.abs(P[..., 1]-.17)-.028, .01), (-.92, .1, -.46), (.92, .24, .46), "indigo", .014)
    m.box(0, .0, .4, .36, .12, .06, "indigo", .03)
    m.ball(0, -.26, .4, .055, "green")


# ---------------------------------------------------------------- waveforms and heartbeats

for _n, _h in (("low", (.12, .3, .2, .36, .2, .3, .12)), ("mid", (.18, .34, .56, .72, .5, .34, .18))):
    put(f"waveform.{_n}", lambda h=_h: union(*[rbox(x-.065, -q, x+.065, q, .06) for x, q in zip(np.linspace(-.72, .72, 7), h)]))
ECG = stroke([(-.74, 0), (-.36, 0), (-.2, .24), (-.02, -.56), (.2, .58), (.36, 0), (.74, 0)], .15)
BARS = union(*[rbox(x-.06, -q, x+.06, q, .055) for x, q in zip(np.linspace(-.6, .6, 6), (.16, .46, .26, .58, .34, .14))])


def lens(c, what, color):
    m = Gear(c, -.14, .14, 0, (0, 0, 45), 1)
    m.rod((0, -.7, 0), (0, -1.12, 0), .14, "red")
    m.rod((0, -.6, 0), (0, -.74, 0), .1, "steel")
    q = Gear(c, -.14, .14, 0, TILT, 1)
    q.slab(ringed(0, 0, .62, .15), .26, "steel", bevel=.08)
    q.slab(ell(0, 0, .6), .08, "white", bevel=.02)
    q.slab(moved(what, 0, 0, .62), .14, paint(color), z=.08, bevel=.045)


symbol("waveform.path.ecg.magnifyingglass")(lambda c: lens(c, ECG, "red"))
symbol("waveform.and.magnifyingglass")(lambda c: lens(c, BARS, "blue"))


@symbol("waveform.and.mic")
def dictate(c):
    glyph(c, moved(BARS, -.34, .16, .98), "blue")
    draw(c, "🎤", .44, -.32, .66, .4)


@symbol("waveform.path.ecg.text")
def ecg_text(c):
    glyph(c, [(moved(ECG, 0, .36, .98), "red"), (union(rbox(-.8, -.52, .8, -.36, .07), rbox(-.8, -.86, .3, -.7, .07)), "blue")])


def ecg_marks(y, s):
    return [(moved(ECG, 0, y, s*.86), "#E03A2C"), (union(rbox(-.42, -.2, .42, -.11, .04), rbox(-.42, -.4, .42, -.31, .04), rbox(-.42, -.6, .16, -.51, .04)), "#8E9AB8")]


symbol("waveform.path.ecg.text.page", "ecg.text.page")(lambda c: page(c, ecg_marks(.24, .66), amount=.38))


@symbol("waveform.path.ecg.text.clipboard")
def chart_board(c):
    m = Gear(c, 0, -.04, 0, (4, -14, 0), 1)
    m.box(0, 0, 0, 1.44, 1.76, .12, "crust", .06)
    ob = m.slab(rbox(-.6, -.78, .6, .72, .03), .04, "white", z=.08, bevel=.01)
    m.print(ob, ecg_marks(.26, .66))
    m.slab(union(rbox(-.36, .7, .36, .9, .06), rbox(-.16, .8, .16, 1.02, .08)).difference(ell(0, .93, .05)), .14, "steel", z=.12, bevel=.04)


# ---------------------------------------------------------------- bags, clothes, luggage

def bag(c, mat, strap, trim=None):
    m = Gear(c, 0, -.16, 0, (14, -20, 0), 1)

    def f(P):
        d = roundbox(P, (0, -.06, 0), (.9, .42, .36), .3)
        return d
    m.clay(f, (-1, -.6, -.5), (1, .5, .5), mat, .022)
    for k in (-1, 1):
        m.band([(k*.36, y, z) for y, z in ((-.44, .34), (-.3, .385), (0, .385), (.22, .36), (.36, .22))], .13, strap, .05, up=(1, 0, 0))
        m.rod((k*.895, -.06, 0), (k*.92, -.06, 0), .24, trim or strap)
    m.tube([(x, y, .24) for x, y in spline([(-.36, .3), (-.32, .7), (-.14, .84), (.14, .84), (.32, .7), (.36, .3)], n=10)], .055, strap)
    m.tube([(x, .36, .0) for x in np.linspace(-.54, .54, 12)], .03, "steel")
    m.ball(.5, .37, .04, .05, "gold")
    return m


symbol("duffle.bag")(lambda c: bag(c, "blue", "indigo"))


@symbol("gym.bag")
def gym_bag(c):
    m = bag(c, "red", "dark", "white")
    m.rod((-.0, -.2, .36), (.0, -.2, .4), .2, "white")
    m.slab(union(rbox(-.13, -.03, .13, .03, .01), *[rbox(k*.12-.03, -.09, k*.12+.03, .09, .02) for k in (-1, 1)]), .04, "dark", loc=(0, -.2, .41), bevel=.01)


@symbol("jacket")
def jacket(c):
    line = "#2F538F"
    for k in (-1, 1):
        with c.at(sx=k):
            c.puff(poly((.32, .74), (.56, .62), (.86, -.42), (.92, -.62), (.66, -.72), (.42, -.1), r=.05), "blue", .4)
            c.puff(poly((.66, -.52), (.9, -.44), (.94, -.66), (.68, -.76), r=.03), "indigo", .5)
    c.puff(blob((-.34, .78), (0, .7), (.34, .78), (.54, .56), (.5, .0), (.52, -.7), (0, -.74), (-.52, -.7), (-.5, .0), (-.54, .56)), "blue", .32)
    c.puff(rbox(-.54, -.88, .54, -.66, .06), "indigo", .4)
    for k in (-1, 1):
        with c.at(sx=k):
            c.puff(poly((.02, .5), (.1, .92), (.3, .9), (.42, .6), (.2, .36), r=.03), "indigo", .5)
            c.line([(.2, -.2), (.4, -.42)], line, .04)
    m = Model(c)
    m.tube([(0, y, .4) for y in np.linspace(-.82, .42, 12)], .035, "steel")
    m.box(0, .34, .43, .1, .18, .06, "gold", .02)


def trolley(c, mat="red", x=0.0, y=0.0, s=1.0, z=0.0):
    """Suitcase on wheels with its handle out."""
    m = Gear(c, x, y, z, (8, -20, 0), s)
    for k in (-1, 1):
        m.rod((k*.22, .3, -.1), (k*.22, .92, -.1), .035, "steel")
        for q in (-.14, .14):
            m.ball(k*.36, -.92, q, (.06, .09, .09), "dark")
    m.rod((-.28, .92, -.1), (.28, .92, -.1), .065, "dark")
    m.box(0, -.18, 0, 1.12, 1.36, .5, mat, .13)
    for q in (-.3, 0, .3):
        m.box(q, -.18, 0, .07, 1.12, .54, mat, .03)
    m.box(0, .56, .0, .4, .06, .14, "dark", .03)


symbol("suitcase.rolling")(lambda c: trolley(c))


@symbol("suitcase.rolling.and.suitcase")
def luggage(c):
    trolley(c, "red", -.32, .06, .88, -.3)
    draw(c, "💼", .42, -.44, .56, .4)


@symbol("suitcase.rolling.and.film")
def film_luggage(c):
    trolley(c, "red", -.32, .06, .88, -.3)
    m = Gear(c, .4, -.44, .5, (0, -14, 0), 1)
    f = rbox(-.52, -.44, .52, .44, .06)
    g = f.difference(union(*[rbox(x-.055, y-.045, x+.055, y+.045, .02) for x in np.linspace(-.4, .4, 5) for y in (-.35, .35)]))
    m.slab(g, .1, T("#3E4260"), bevel=.025)
    m.slab(rbox(-.5, -.42, .5, .42, .02), .03, "white", z=-.04, bevel=.005)
    for k, col in ((-1, "sun"), (1, "water")):
        m.slab(moved(rbox(-.2, -.23, .2, .23, .03), k*.24, 0), .05, col, z=.05, bevel=.012)


@symbol("suitcase.cart")
def baggage_cart(c):
    m = Gear(c, 0, 0, 0, (6, -16, 0), 1)
    m.box(.08, -.62, 0, 1.5, .1, .6, "steel", .03)
    m.tube([(-.6, -.62, 0), (-.72, .5, 0), (-.94, .62, 0)], .06, "red")
    for x in (-.4, .56):
        for z in (-.24, .24):
            m.rod((x, -.82, z-.05), (x, -.82, z+.05), .13, "dark")
    draw(c, "🧳", .14, .05, .7, .1)


@symbol("wallet.bifold", "wallet")
def wallet(c):
    m = Gear(c, 0, -.08, 0, (10, -18, 0), 1)
    k = T("#A2632F")
    m.slab(affinity.rotate(rbox(-.72, -.1, .72, .62, .05), 7, origin=(0, 0)), .05, "green", z=-.02, bevel=.015)
    m.slab(affinity.rotate(rbox(-.72, -.1, .74, .52, .05), 4, origin=(0, 0)), .05, "water", z=.06, bevel=.015)
    m.slab(rbox(-.9, -.66, .86, .42, .14), .14, T("#8A5024"), z=-.12, bevel=.05)
    m.slab(rbox(-.9, -.66, .86, .34, .14), .16, k, z=.16, bevel=.06)
    m.slab(rbox(.4, -.3, .96, .02, .12), .14, T("#8A5024"), z=.27, bevel=.05)
    m.rod((.6, -.14, .33), (.6, -.14, .38), .075, "gold")


@symbol("wallet.pass")
def pass_(c):
    m = Gear(c, 0, 0, 0, (4, -14, 0), 1)
    f = rbox(-.62, -.92, .62, .92, .12).difference(ell(0, .96, .17))
    m.slab(f, .12, "blue", bevel=.04)
    m.slab(f.buffer(-.07).intersection(rbox(-1, -1, 1, .5, .001)), .04, "white", z=.06, bevel=.012)
    m.slab(union(rbox(-.42, .24, .1, .34, .04), rbox(-.42, .04, .34, .14, .04)), .04, paint("slate"), z=.085, bevel=.012)
    m.slab(union(*[rbox(x, -.68, x+w, -.2, .005) for x, w in ((-.42, .08), (-.28, .04), (-.18, .1), (-.02, .05), (.08, .04), (.18, .1), (.34, .08))]), .03, "dark", z=.085, bevel=.004)


@symbol("shoe.2")
def pair_of_shoes(c):
    draw(c, "👟", .16, .3, .74, -.5)
    draw(c, "👟", -.1, -.24, .84, .5)


@symbol("shoe.arrow.trianglehead.up.and.down")
def bounce(c):
    draw(c, "👟", .16, 0, .84)
    Model(c, -.8, -.1, .3, TILT).slab(arrow([(0, -.34), (0, .34)], .13, .36, .27, both=True), .2, paint("green"), bevel=.05)


@symbol("shoe.arrow.trianglehead.up.right")
def push_off(c):
    draw(c, "👟", .14, .1, .86)
    Model(c, -.56, -.6, .5, TILT).slab(arrow([(-.32, -.28), (.1, .1)], .15, .42, .32), .2, paint("green"), bevel=.05)


# ---------------------------------------------------------------- food, drink, parties

@symbol("mug")
def mug(c):
    m = Gear(c, -.12, 0, 0, (12, -14, 0), 1)
    m.tube([(x, y, 0) for x, y in spline([(.5, .46), (.86, .5), (1.0, .2), (.94, -.2), (.5, -.42)], n=10)], .1, "red")
    m.lathe([(.56, -.88), (.64, -.82), (.66, .8), (.62, .86), (.56, .82), (.55, .6), (.01, .58)], "red", smooth=50, bevel=.02)
    m.lathe([(.553, .56), (.54, .64), (.01, .64)], "coffee")


@symbol("cup.and.heat.waves")
def hot_cup(c):
    draw(c, mug, .0, -.34, .64)
    m = Gear(c, -.08, .02, .3)
    for x in (-.32, 0, .32):
        p = spline([(x, .3), (x-.1, .48), (x+.1, .7), (x, .92)], n=10)
        m.tube([(a, b, 0) for a, b in p], list(.02+.035*np.sin(np.linspace(0, math.pi, len(p)))), paint("orange"))


@symbol("takeoutbag.and.cup.and.straw")
def lunch(c):
    m = Gear(c, -.28, -.02, -.2, (8, -22, 0), 1)
    k = T("#D9A566")
    m.box(0, -.14, 0, .98, 1.4, .56, k, .03)
    m.box(0, .7, 0, .98, .34, .3, k, .03, (0, 0, 0))
    m.box(0, .62, .17, .99, .05, .05, T("#A97436"), .01)
    m.slab(rbox(-.26, -.42, .26, .06, .08), .04, "red", z=.29, bevel=.012)
    m.slab(union(*[rbox(x-.03, -.32, x+.03, -.04, .02) for x in (-.12, 0, .12)]), .03, "white", z=.315, bevel=.008)
    draw(c, "🥤", .5, -.3, .66, .6)


@symbol("waterbottle")
def bottle(c):
    m = Gear(c, 0, 0, 0, (8, 0, 0), 1)
    m.lathe([(.36, -.94), (.42, -.88), (.42, -.4), (.39, -.32), (.42, -.24), (.42, .28), (.36, .46), (.2, .6), (.18, .7), (.01, .7)], glass("#CFE6FB", .35), smooth=60)
    m.lathe([(.33, -.9), (.38, -.84), (.38, .24), (.01, .24)], "water", smooth=60)
    m.lathe([(.23, .68), (.24, .72), (.24, .9), (.21, .94), (.01, .94)], "blue", bevel=.02)
    m.lathe([(.43, -.2), (.44, -.19), (.44, .2), (.43, .21)], "white")
    m.slab(moved(DROP, 0, .0, .15), .06, "blue", z=.44, bevel=.02)


@symbol("spoon.serving")
def ladle(c):
    m = Gear(c, 0, -.04, 0, (0, -14, -42), 1)
    m.clay(lambda P: smax(smin(ellipsoid(P, (0, .72, 0), (.3, .42, .14)), capsule3(P, (0, .3, 0), (0, -1.08, 0), .065, .09), .1), -ellipsoid(P, (0, .74, .13), (.22, .33, .12)), .03), (-.4, -1.25, -.3), (.4, 1.2, .3), "crust", .018)


@symbol("giftcard")
def gift_card(c):
    m = Gear(c, 0, 0, 0, TILT, 1.03)
    f = rbox(-.98, -.7, .98, .7, .14)
    m.slab(f, .16, "blue", bevel=.05)
    m.slab(union(rbox(-1, -.02, 1, .22, .001), rbox(-.12, -1, .12, 1, .001)).intersection(f.buffer(.012)), .19, "red", bevel=.04)
    for k in (-1, 1):
        m.tube([(k*x, .1+y, .16) for x, y in spline([(.04, 0), (.2, .32), (.42, .36), (.48, .16), (.3, .02), (.04, 0)], n=8)], .065, "red")
        m.tube([(k*.03, .08, .16), (k*.24, -.2, .16), (k*.36, -.36, .14)], .06, "red")
    m.ball(0, .1, .2, (.12, .11, .1), "red")


@symbol("greetingcard")
def greeting(c):
    m = Gear(c, .04, 0, 0, (6, 0, 0), 1)
    m.slab(rbox(-.62, -.86, .62, .86, .04), .05, "white", loc=(0, 0, -.2), rot=(0, 24, 0), bevel=.012)
    q = Gear(c, -.54, 0, -.05, (6, -30, 0), 1)
    ob = q.slab(moved(rbox(-.62, -.88, .62, .88, .04), .62, 0), .05, "pink", bevel=.012)
    q.slab(heart(.62, .06, .34), .1, "red", z=.05, bevel=.04)
    for x, y in ((.2, .64), (1.04, .64), (.2, -.64), (1.04, -.64)):
        q.slab(star(x, y, .1, .05), .04, "sun", z=.04, bevel=.012)


@symbol("balloon.2")
def balloons(c):
    balloon(c, .32, .4, .54, "blue", string=((0, -.88), (.0, -1.3), (-.3, -1.8), (-.5, -2.5)))
    c.depth += .5
    balloon(c, -.34, .2, .66, "red", string=((0, -.88), (.1, -1.2), (.2, -1.4), (.34, -1.72)))
    c.depth -= .5


@symbol("bubbles.and.sparkles")
def fresh(c):
    draw(c, "🫧", -.08, -.02, .9)
    m = Gear(c, 0, 0, .3)
    for x, y, s in ((-.62, .7, .22), (.72, -.02, .16), (-.7, -.68, .16)):
        m.pillow(moved(spark(1.05, .3), x, y, s), "gold", .8)


# ---------------------------------------------------------------- nature

@symbol("allergens")
def pollen(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0), 1)
    gold = (1+5**.5)/2
    pts = np.array([(a, b*gold, 0) for a in (-1, 1) for b in (-1, 1)]+[(0, a, b*gold) for a in (-1, 1) for b in (-1, 1)]+[(a*gold, 0, b) for a in (-1, 1) for b in (-1, 1)])/math.hypot(1, gold)
    pts = pts@np.array(turned_matrix((12, 20, 14)))
    more = [(a+b)/np.linalg.norm(a+b) for i, a in enumerate(pts) for b in pts[i+1:] if np.linalg.norm(a-b) < 1.1]
    for x, y, r, k in ((-.3, .28, .46, "sun"), (.5, -.44, .34, "orange")):
        m.ball(x, y, 0, r, k)
        for p in [*pts, *more]:
            if p[2] > -.35:
                o = np.array((x, y, 0))+p*r
                m.tube([tuple(o), tuple(o+p*r*.32)], [r*.13, r*.05], k)
    for x, y, r in ((.44, .5, .1), (.72, .18, .07), (.72, .78, .06), (-.44, -.62, .1), (-.74, -.44, .06), (-.12, -.82, .07), (-.86, .8, .06)):
        m.ball(x, y, 0, r, "sun")


def laurel(c, k, x=0.0, s=1.0):
    """k = -1: the branch on the left of a wreath."""
    m = Gear(c, x, 0, 0, (0, 0, 0), s)
    pts = [(k*.62*math.cos(a)-k*.2, .92*math.sin(a)) for a in np.linspace(R(-78), R(66), 40)]
    m.tube([(a, b, 0) for a, b in pts], list(np.linspace(.04, .02, 40)), "gold")
    for i, t in enumerate(np.linspace(4, 37, 7)):
        p, q = np.array(pts[int(t)]), np.array(pts[min(int(t)+2, 39)])
        a = math.degrees(math.atan2(q[1]-p[1], q[0]-p[0]))-90
        for side in (-1, 1):
            g = blob((0, 0), (.1, .14), (.07, .3), (0, .4), (-.07, .3), (-.1, .14))
            m.pillow(moved(rotated(g, a+side*38), p[0], p[1]), "gold", .45, loc=(0, 0, .02))
    g = blob((0, 0), (.09, .14), (.06, .26), (0, .34), (-.06, .26), (-.09, .14))
    m.pillow(moved(rotated(g, k*32), *pts[-1]), "gold", .45, loc=(0, 0, .02))


symbol("laurel.leading")(lambda c: laurel(c, -1, .16, .9))
symbol("laurel.trailing")(lambda c: laurel(c, 1, -.16, .9))
symbol("laurel.leading.laurel.trailing")(lambda c: [laurel(c, k, k*.43, .86) for k in (-1, 1)])


@symbol("fossil.shell")
def ammonite(c):
    m = Gear(c, .02, 0, 0, (0, -12, 0), 1)
    k = T("#C49A66")
    t = np.linspace(0, 5.2*math.pi, 2601)
    r = .055*np.exp(t*.155)
    x, y = r*np.cos(t-.3), r*np.sin(t-.3)
    w = .27*r+.012
    pts = np.c_[x, y, 0*x]
    from scipy.spatial import cKDTree
    turn = 1000                                                        # one tree per whorl, so that neighbours meet in a clean groove
    whorls = [(cKDTree(pts[i:i+turn+1]), slice(i, i+turn+1)) for i in range(0, len(t)-1, turn)]

    def f(P):
        Q, out = P.reshape(-1, 3), None
        for tree, part in whorls:
            d, i = tree.query(Q)
            e = d-w[part][i]*1.75*(1+.1*np.sqrt(np.abs(np.sin(t[part][i]*5))))
            out = e if out is None else smin(out, e, .015)
        return out.reshape(P.shape[:-1])
    m.clay(f, (-1, -1, -.55), (1.05, 1, .55), k, .02)


@symbol("leaf.arrow.triangle.circlepath")
def renewable(c):
    glyph(c, mirrored(ORBIT), "green", depth=.2)
    draw(c, "🌿", 0, 0, .56, .3)


# ---------------------------------------------------------------- gadgets and the rest

@symbol("drone")
def drone(c):
    m = Gear(c, 0, -.02, 0, (30, 0, 0), 1)
    for x in (-1, 1):
        for z in (-1, 1):
            m.tube([(x*.2, 0, z*.1), (x*.68, .06, z*.42)], .055, "dark")
            m.rod((x*.68, -.04, z*.42), (x*.68, .2, z*.42), .075, "red" if z > 0 else "blue")
            m.lathe([(.29, -.012), (.3, 0), (.29, .012), (.01, .014)], glass("#A9C6EE", .45), (x*.68, .24, z*.42))
            m.box(x*.68, .25, z*.42, .56, .02, .07, "steel", .008, (0, 25*x*z, 0))
    m.clay(lambda P: ellipsoid(P, (0, .02, 0), (.36, .19, .4)), (-.5, -.3, -.5), (.5, .3, .5), "white")
    m.ball(0, -.14, .28, .13, "dark"); m.ball(0, -.14, .4, .06, "water")
    for k in (-1, 1):
        m.tube([(k*.22, -.1, .0), (k*.32, -.38, 0)], .03, "steel")
        m.tube([(k*.32, -.38, -.3), (k*.32, -.38, .3)], .035, "steel")


@symbol("stroller")
def pram(c):
    m = Gear(c, 0, 0, 0, (4, -16, 0), 1)
    basket_ = Polygon([(-.62, .12), *arc(-.0, .12, .62, .6, 180, 360), (.62, .12)])
    m.slab(soften(basket_, .03), .62, "blue", bevel=.12)
    hood = Polygon([(-.02, .14), *arc(-.02, .14, .64, .68, 0, 118)])
    m.slab(soften(hood, .03), .66, "indigo", bevel=.12)
    m.tube([(-.6, .1, 0), (-.78, .46, 0), (-.96, .5, 0)], .05, "steel")
    m.tube([(-.36, -.36, .24), (.34, -.74, .24)], .04, "steel"); m.tube([(.36, -.36, .24), (-.34, -.74, .24)], .04, "steel")
    for x in (-.42, .42):
        for z in (-.24, .3):
            m.ring(x, -.76, z, .15, .05, "dark", (90, 0, 0))
            m.ball(x, -.76, z, .06, "sun")


@symbol("rosette")
def award(c):
    m = Gear(c, 0, 0, 0, (0, -10, 0), 1)
    for k in (-1, 1):
        m.slab(poly((k*.04, .1), (k*.36, .1), (k*.52, -.88), (k*.3, -.74), (k*.14, -.94), r=.02), .08, "blue", z=-.08+k*.02, bevel=.025)
    n = 14
    g = union(ell(0, .3, .5), *[ell(.5*math.cos(i*math.tau/n), .3+.5*math.sin(i*math.tau/n), .13) for i in range(n)])
    m.slab(g, .18, "red", z=.04, bevel=.07)
    m.slab(ell(0, .3, .4), .14, "sun", z=.12, bevel=.05)
    m.slab(star(0, .28, .26, .12, soft=.02), .1, "white", z=.2, bevel=.035)


@symbol("laser.burst")
def laser(c):
    m = Gear(c, 0, 0, 0, TILT, 1)
    for i in range(16):
        a, L = i*22.5, (.95, .7)[i % 2]
        m.slab(rotated(poly((.16, -.055), (.16, .055), (L, .012), (L, -.012), r=.004), a), .1, "red" if i % 2 == 0 else "orange", bevel=.02)
    m.ball(0, 0, .04, .2, "sun")


@symbol("sleep")
def sleep(c):
    m = Gear(c, 0, 0, 0, TILT, 1.03)
    low = disc(.92).intersection(rbox(-1, -1, 1, -.3, .001))
    m.slab(disc(.92), .24, "indigo", bevel=.08)
    m.slab(low.buffer(-.02), .1, "lavender", z=.12, bevel=.03)
    m.slab(moved(ell(0, 0, .4).difference(ell(.2, .13, .34)), -.04, .26), .1, "sun", z=.15, bevel=.04)
    for x, y, r in ((.48, .4, .06), (-.52, .42, .05), (.36, -.02, .045)):
        m.ball(x, y, .13, r, "white")


@symbol("theatermask.and.paintbrush")
def stagecraft(c):
    from emoji.activities import mask
    m = Gear(c, 0, 0, 0)
    mask(m, "sun", True, -.2, .1, 0, (0, -12, 8), 1.1)
    draw(c, "🖌️", .42, -.3, .64, .6)


@family(r"(flame|umbrella)\.gauge\.open")
def open_gauge(c, m):
    g = LineString(arc(0, -.08, .82, .82, 222, -42)).buffer(.085)
    glyph(c, g, "orange" if m[1] == "flame" else "blue")
    draw(c, resolve(m[1]), 0, -.12, .6, .1)


@symbol("umbrella.percent")
def humidity(c):
    draw(c, "☂️", -.1, .1, .88)
    Model(c, .56, -.56, .8, TILT, .56).slab(MARKS["percent"](), .3, paint("blue"), bevel=.08)


@when(r"(.+)\.sensor\.tag\.radiowaves\.left\.and\.right", lambda m: resolve(m[1]))
def tagged(c, m):
    """A thing with a tracker in it: on a disc that sends out waves."""
    k = Model(c, 0, 0, 0, TILT, 1)
    k.slab(disc(.6), .2, "white", bevel=.06)
    k.slab(ringed(0, 0, .58, .08), .26, paint("blue"), bevel=.05)
    for a in (0, 180):
        waves(k, 0, 0, (.78, .97), a-34, a+34, r=.045)
    seat(c, resolve(m[1]), 0, 0, .42, .2)
