"""Sky, weather and time."""
import math

import numpy as np

from emojikit.canvas import linear
from emojikit.palette import INK, LINES, glass, tint
from emojikit.parts import eyes, smile, star_shape
from emojikit.places import *
from emojikit.props import Model, party_hat
from . import emoji

# ---------------------------------------------------------------- clock faces

def clock(c, hour, minute):
    m = Model(c, 0, 0, 0, (-6, 10, 0))
    round_case(m, .92, "blue", .2, .34)
    dial(m, hour, minute, .74, .02, w=.105, long=.85, short=.55)

for _h in range(12):
    emoji(chr(0x1F550 + (_h-1) % 12))(lambda c, h=_h: clock(c, h, 0))
    emoji(chr(0x1F55C + (_h-1) % 12))(lambda c, h=_h: clock(c, h, 30))

@emoji("⌛")
def hourglass_done(c): hourglass(c, False)

@emoji("⏳")
def hourglass_flowing(c): hourglass(c, True)

@emoji("⌚")
def watch(c):
    m = Model(c, 0, 0, 0, (-4, 18, 0))
    for s in (-1, 1):
        m.slab(poly((-.36, s*.5), (.36, s*.5), (.3, s*.95), (-.3, s*.95), r=.05), .12, "indigo", z=-.08, bevel=.05)
    m.slab(rbox(-.58, -.64, .58, .64, .24), .3, "steel", bevel=.1)
    m.slab(rbox(-.47, -.53, .47, .53, .16), .08, CHARCOAL, z=.14, bevel=.03)
    for i in range(12):
        x, y = hand_pt(i/12, .37)
        m.ball(x*1.03, y*1.15, .185, .035 if i % 3 == 0 else .022, "white")
    for t, q, w in ((10/12+1/72, .22, .075), (1/6, .34, .055)):
        x, y = hand_pt(t, q)
        m.slab(stroke([(0, 0), (x, y)], w), .03, "white", z=.2, bevel=.012)
    m.slab(stroke([(0, .1), (0, -.36)], .026), .02, "orange", z=.225, bevel=.008)
    m.ball(0, 0, .22, .05, "orange")
    m.lathe([(.07, -.05), (.07, .05)], "steel", (.62, .2, 0), (0, 0, 90), bevel=.02)

@emoji("⏰")
def alarm(c):
    m = Model(c, 0, -.03, 0, (-4, 10, 0))
    for s in (-1, 1):
        m.lathe([(.055, -1.0), (.075, -.6)], "steel", rot=(0, 0, s*33), bevel=.02)
        m.lathe([(.3, .74), (.31, .78), (.27, .92), (.16, 1.01), (.01, 1.04)], "red", rot=(0, 0, s*36), bevel=.01, smooth=60)
        m.tube([(s*.42, .58, 0), (s*.5, .7, 0)], .04, "steel")
    m.tube([(-.13, .72, 0), (-.13, .9, 0), (.13, .9, 0), (.13, .72, 0)], .035, "steel")
    with c.at():
        round_case(m, .78, "red", .2, .42)
    dial(m, 10, 9, .6, .05, w=.085, second=30)

@emoji("⏱")
def stopwatch(c):
    m = Model(c, 0, -.12, 0, (-4, 10, 0))
    m.lathe([(.09, .74), (.09, .84)], "steel", bevel=.02)
    m.lathe([(.15, .84), (.16, .98)], "steel", bevel=.03)
    for s in (-1, 1):
        m.lathe([(.07, .74), (.07, .82), (.11, .83), (.11, .93)], "steel", rot=(0, 0, s*42), bevel=.02)
    round_case(m, .8, "steel", .17, .34)
    dial(m, 0, 8, .64, .03, tick="#5558B4", w=.05, second=None, long=.0, short=.0, hub=False)
    x, y = hand_pt(8/60, .52)
    m.slab(stroke([(-x*.25, -y*.25), (x, y)], .07), .05, "red", z=.1, bevel=.02)
    m.ball(0, 0, .12, (.08, .08, .05), "red")

@emoji("⏲")
def timer(c):
    m = Model(c, 0, 0, 0, (-4, 12, 0))
    m.slab(blob((-.6, -.9), (.6, -.9), (.9, -.3), (.8, .4), (.42, .86), (-.42, .86), (-.8, .4), (-.9, -.3)), .34, "red", bevel=.14)
    m.lathe([(.01, 0), (.72, 0), (.72, .06), (.01, .06)], "white", (0, 0, .15), (90, 0, 0), bevel=.02)
    for i in range(24):
        a, b = hand_pt(i/24, .54 if i % 6 == 0 else .59), hand_pt(i/24, .66)
        m.slab(stroke([a, b], .05 if i % 6 == 0 else .03), .02, "#4A5288", z=.215, bevel=.005)
    m.lathe([(.4, 0), (.38, .06), (.01, .07)], "steel", (0, 0, .2), (90, 0, 0), bevel=.02)
    m.slab(rbox(-.1, -.38, .1, .38, .09), .2, "steel", z=.34, bevel=.05)
    m.slab(stroke([(0, .2), (0, .32)], .06), .02, "red", z=.45, bevel=.008)

@emoji("🕰")
def mantel_clock(c):
    m = Model(c, 0, 0, 0, (4, 12, 0))
    m.slab(rbox(-.92, -.92, .92, -.72, .05), .56, WOOD, bevel=.05)
    m.slab(blob((-.8, -.74), (.8, -.74), (.76, -.45), (.62, -.1), (.66, .3), (.4, .72), (0, .9), (-.4, .72), (-.66, .3), (-.62, -.1), (-.76, -.45)), .42, WOOD, bevel=.08)
    m.lathe([(.07, .84), (.1, .9), (.03, .97)], "gold", bevel=.02)
    round_case(m, .6, "gold", .13, .56)
    with c.at():
        dial(m, 10, 9, .5, .29, "bulb", ink=tint("#5A3420"), tick="#8A5A2A", w=.075)

# ---------------------------------------------------------------- moons

for _ch, _k, _s in (("🌑", -1, 1), ("🌒", -.62, 1), ("🌓", 0, 1), ("🌔", .62, 1), ("🌕", 1, 1), ("🌖", .62, -1), ("🌗", 0, -1), ("🌘", -.62, -1)):
    emoji(_ch)(lambda c, k=_k, s=_s: moon_ball(c, k, s))

def _moon_face(c, mat, line, blush=None):
    c.puff(ell(0, 0, .9), mat)
    for x, y, r in ((-.6, .42, .15), (.58, .5, .12), (.66, -.3, .13), (-.62, -.42, .1), (-.02, .74, .09), (.1, -.78, .08)):
        c.soft(x, y, r*1.5, r*1.3, line, .5)
    with c.at(0, .02):
        eyes(c, (0, 0))
    c.line(spline([(.02, .02), (-.09, -.16), (.05, -.2)]), line, .05)
    smile(c, w=.36, depth=.17, y=-.36, color=line)
    if blush:
        c.soft(-.6, -.12, .24, .18, blush, .6); c.soft(.6, -.12, .24, .18, blush, .6)

@emoji("🌝")
def full_moon_face(c): _moon_face(c, "lavender", LINES["lavender"], "#F490B8")

@emoji("🌚")
def new_moon_face(c): _moon_face(c, tint("#4E5798", "#2A3068", "#8E98D6"), "#1C2050")

def quarter_face(c):
    """Crescent in profile looking left; its hollow side is a face."""
    g = ell(-.02, 0, .92).difference(ell(-.86, 0, 1.06))
    face = blob((.3, .5), (.14, .3), (.1, .16), (-.2, -.04), (.02, -.13), (-.04, -.24), (.06, -.31), (-.02, -.4), (.12, -.5), (.34, -.6), (.5, 0))
    g = union(g, face).buffer(-.02).buffer(.045).buffer(-.02)
    g = affinity.translate(g, -.3, 0)
    c.puff(g, "lavender", .75)
    with c.at(.14, .2, .95):
        c.flat(pill(0, 0, .15, .2), "#FFFFFF")
        c.flat(pill(-.03, -.04, .11, .13), INK)
        c.rim(pill(0, 0, .15, .2), LINES["lavender"], .03)
    c.line(spline([(-.0, .48), (.16, .54), (.32, .47)]), LINES["lavender"], .06, .6)
    c.line(spline([(-.26, -.31), (-.12, -.36), (.02, -.24)]), LINES["lavender"], .05, .4)
    c.soft(.22, -.14, .2, .17, "#F490B8", .6)

@emoji("🌛")
def first_quarter_face(c):
    with c.at(.02, 0): quarter_face(c)

@emoji("🌜")
def last_quarter_face(c):
    with c.at(-.02, 0, 1, 0, -1): quarter_face(c)

@emoji("🌞")
def sun_face(c):
    m = Model(c, z=-.2)
    for i in range(12):
        m.lathe([(.15, .6), (.012, .97)], "red", rot=(0, 0, i*30), bevel=.02, smooth=60)
    c.puff(ell(0, 0, .66), "sun")
    with c.at(0, -.01, .76):
        eyes(c, (0, -.2)); smile(c, w=.42, depth=.24, y=-.34)
        c.soft(-.6, -.14, .24, .18, "#F98F2C", .7); c.soft(.6, -.14, .24, .18, "#F98F2C", .7)

@emoji("🪐")
def planet(c):
    m = Model(c, 0, 0, 0, (22, 0, -38))
    p = [(.56*math.cos(t)+1e-4, .56*math.sin(t)) for t in np.linspace(-math.pi/2, math.pi/2, 60)]
    m.lathe(p, ["gold", "orange", "cream"], bevel=0, smooth=180, band=lambda a, y: 1 if -.02 < y < .1 or -.36 < y < -.27 else 2 if .22 < y < .36 or -.2 < y < -.1 else 0)
    for a, b, mat in ((.7, .84, "crust"), (.87, .99, "cream")):
        hoop(m, [(a, -.02), (a, .02), (b, .02), (b, -.02)], mat)

@emoji("🌟")
def glowing_star(c):
    star_shape(c, 0, -.03, .8)
    for i in range(5):
        with c.at(0, -.06, 1, 36+72*i):
            c.puff(poly((-.14, .62), (.14, .62), (0, .98), r=.03), "orange", .7)

@emoji("🌠")
def shooting_star(c):
    m, win = card(c, "#1E2A66", "#3A55A8", "#6C90DA")
    for a, b, w, k in (((-.1, 0), (.8, .72), .2, "#8FB4F0"), ((-.1, -.16), (.86, .36), .13, "#6E96E0"), ((-.25, .1), (.42, .8), .13, "#6E96E0")):
        relief(m, win, stroke([a, b], w), k, .2, .03, .01)
    for x, y, r in ((-.55, .55, .05), (-.2, .62, .035), (.5, -.5, .05), (.6, -.05, .03), (-.6, -.55, .035)):
        m.ball(x, y, -.04, r, "white")
    m.slab(affinity.translate(star(0, 0, .56, .27, rot=106, soft=.03), -.18, -.12), .2, "gold", z=.08, bevel=.08)

@emoji("🌌")
def milky_way(c):
    m, win = card(c, "#141A4A", "#2C2F7E", "#6A4EA8")
    band = spline([(-.85, -.42), (-.3, -.1), (.2, .12), (.85, .72)])
    relief(m, win, stroke(band, .62), "#5B4CB0", 0, .03, .01)
    relief(m, win, stroke(band, .36), "#8E78DC", .3, .03, .01)
    relief(m, win, stroke(band, .14), "#D2C0FA", .6, .03, .01)
    rng = np.random.default_rng(5)
    for i in range(26):
        t = rng.random(); p = band[int(t*(len(band)-1))]
        o = rng.normal(0, .16 if i % 2 else .4, 2)
        x, y = p[0]+o[0]*.6, p[1]+o[1]
        if abs(x) < .72 and -.4 < y < .72:
            m.ball(x, y, 0, rng.choice([.022, .03, .045]), "white" if i % 3 else "sun")
    relief(m, win, poly((-.9, -.9), (-.9, -.5), (-.5, -.36), (-.15, -.56), (.25, -.4), (.6, -.58), (.9, -.42), (.9, -.9), r=.03), SHADE, 2)

# ---------------------------------------------------------------- weather

BLUECLOUD = tint("#A9B8EC", "#6878C4", "#E2EAFF")

@emoji("☁")
def cloud_(c): cloud(c, 0, -.02, 0, .97)

@emoji("⛅")
def sun_cloud(c):
    sunny(c, -.3, .34, -.7, .68, turn=8)
    cloud(c, .06, -.36, .2, .9)

@emoji("🌤")
def sun_small_cloud(c):
    sunny(c, -.06, .06, -.7, .96)
    cloud(c, .4, -.42, .4, .58)

@emoji("🌥")
def sun_large_cloud(c):
    sunny(c, -.42, .42, -.7, .5, turn=8)
    cloud(c, .02, -.18, .2, .96)

@emoji("🌦")
def sun_rain(c):
    sunny(c, -.36, .42, -.7, .58, turn=8)
    cloud(c, .16, .02, .2, .8, BLUECLOUD)
    for x, y in ((-.34, -.6), (.0, -.76), (.3, -.56), (.62, -.74)): raindrop(c, x, y, .1, .19)

@emoji("🌧")
def rain(c):
    cloud(c, 0, .3, .2, .97, BLUECLOUD)
    for x, y in ((-.62, -.44), (-.3, -.74), (.04, -.44), (.36, -.74), (.66, -.44)): raindrop(c, x, y, .1, .22)

@emoji("⛈")
def storm(c):
    cloud(c, 0, .3, .2, .97, BLUECLOUD)
    for x, y in ((-.7, -.42), (-.42, -.72), (.42, -.72), (.72, -.42)): raindrop(c, x, y, .1, .21)
    bolt(c, .02, -.46, .1, .5)

@emoji("🌩")
def lightning(c):
    cloud(c, 0, .28, .2, .97, BLUECLOUD)
    bolt(c, .04, -.42, .1, .55)

@emoji("🌨")
def snow(c):
    cloud(c, 0, .3, .2, .97, BLUECLOUD)
    for i, (x, y) in enumerate(((-.62, -.42), (-.3, -.74), (.02, -.44), (.34, -.74), (.66, -.44))): small_flake(c, x, y, .1, .17, i*17)

@emoji("🌪")
def tornado(c):
    m = Model(c, 0, 0, 0, (14, 0, 0))
    n = 8
    for i in range(n):
        t = i/(n-1)
        r = .74*(1-t)**1.15 + .1
        x = .16*math.sin(t*4.6) - .1 + .22*t*t
        y = .72 - 1.5*t
        m.ring(x, y, 0, r, .125-.045*t, "lavender" if i % 2 else BLUECLOUD, (0, 0, -7+9*t))
    for i in range(n-1):
        t = (i+.5)/(n-1)
        r = .74*(1-t)**1.15 + .1
        m.lathe([(.01, -.09), (r, -.09), (r, .09), (.01, .09)], GREY, (.16*math.sin(t*4.6)-.1+.22*t*t, .72-1.5*t, 0))

@emoji("🌫")
def fog(c):
    cloud(c, 0, .36, -.5, .82)
    rows = [(-.12, -.62, .84), (-.42, -.86, .6), (-.72, -.5, .7)]
    for i, (y, a, b) in enumerate(rows):
        t = np.linspace(a, b, 40)
        c.puff(stroke(np.c_[t, y+.045*np.sin(t*5.5+i*1.7)], .21), "white" if i % 2 else BLUECLOUD, .8)

@emoji("🌬")
def wind_face(c):
    m = Model(c, -.36, .04, 0)

    def f(P):
        d = melt([ellipsoid(P, (a, b, e), (r, r, r*.8)) for a, b, e, r in
                  ((-.3, .3, -.05, .3), (-.04, .52, -.05, .32), (.24, .5, -.05, .22), (-.36, -.12, -.05, .28), (-.22, -.5, -.05, .3), (.1, -.58, -.05, .24))], .05)
        d = smin(d, ellipsoid(P, (.08, -.04, .1), (.46, .5, .42)), .03)
        d = smin(d, ellipsoid(P, (.54, .06, .16), (.14, .09, .1)), .1)            # nose
        d = smin(d, ellipsoid(P, (.3, -.25, .3), (.2, .18, .2)), .06)             # puffed cheek
        return smin(d, sculpt.capsule3(P, (.46, -.22, .2), (.6, -.2, .2), .1, .07), .05)     # pursed lips
    solid(m, f, (-.75, -.9, -.45), (.75, .92, .7), "white", .02)
    m.ball(.655, -.195, .2, (.03, .05, .05), "tongue")
    ink = tint("#5A66A8")
    m.tube([(*p, .5) for p in spline([(.1, .1), (.21, .02), (.34, .08)])], .03, ink)
    m.tube([(*p, .47) for p in spline([(.08, .26), (.2, .34), (.36, .29)])], .032, ink)
    for y, w, r, s in ((.12, .5, .13, 1), (-.18, .62, .0, 1), (-.4, .42, .12, -1)):
        p = [(.38, -.18+.4*(y+.18)), (.52, y), (.3+w*.8, y)]
        if r:
            p += [(.3+w*.8+r*math.cos(a)*1.0, y+s*(r+r*math.sin(a))) for a in np.radians(np.arange(-60, 200, 30))]
        else:
            p += [(.94, y+.02)]
        q = spline(p, n=8)
        c_ = Model(c, 0, 0, .1)
        c_.tube([(a, b, 0) for a, b in q], list(np.interp(np.linspace(0, 1, len(q)), [0, .3, 1], [.02, .05, .03])), "water")

@emoji("🌀")
def cyclone(c):
    t = np.linspace(0, 1, 160)
    a, r = np.radians(80 + 980*t), .8*(1-t)**.9 + .02
    m = Model(c, 0, 0, 0, (-6, 10, 0))
    m.tube([(q*math.cos(w), q*math.sin(w), .1*u) for q, w, u in zip(r, a, t)], list(np.interp(t, [0, .06, 1], [.09, .125, .07])), "blue")

@emoji("🌈")
def rainbow(c):
    m = Model(c, 0, -.52, 0, (6, -8, 0))
    for i, k in enumerate(("red", "orange", "sun", "green", "blue", "purple")):
        r = .85 - i*.115
        m.tube([(r*math.cos(t), max(r*1.12*math.sin(t), 0), 0) for t in np.linspace(0, math.pi, 60)], .066, k)

def umbrella(c, mats=("purple", "purple"), x=0, y=0, s=1, rot=(16, 10, 8), pole="steel", hook=True):
    m = Model(c, x, y, 0, rot, s)
    m.lathe([(.05, .5), (.035, .62), (.008, .66)], pole, bevel=.008)
    canopy(m, .92, .56, mats, 8, y=-.02, scallop=.12)
    if hook:
        p = [(0, .4), (0, -.7)] + [(.15-.15*math.cos(t), -.7-.15*math.sin(t)) for t in np.linspace(0, math.pi, 12)][1:] + [(.3, -.62)]
        m.tube([(a, b, 0) for a, b in p], .045, pole)
    else:
        m.tube([(0, .4, 0), (0, -1.0, 0)], .05, pole)
    return m

@emoji("☂")
def umbrella_(c): umbrella(c, ("purple", tint("#8C5CC8")), 0, .12, .97)

@emoji("☔")
def umbrella_rain(c):
    umbrella(c, ("purple", tint("#8C5CC8")), 0, -.12, .92)
    for x, y in ((-.78, .62), (-.4, .84), (.02, .72), (.42, .86), (.8, .56)): raindrop(c, x, y, .9, .17)

@emoji("⛱")
def beach_umbrella(c):
    m = Model(c, .06, .18, 0, (26, 0, -26), .93)
    canopy(m, .92, .56, ("red", "sun"), 8, y=0, scallop=.1)
    m.tube([(0, .5, 0), (0, -1.06, 0)], .045, WOOD)
    m.ball(0, .58, 0, .05, "red")
    Model(c, -.3, -.82, -.2, (18, 0, 0)).lathe([(.01, .16), (.2, .12), (.42, .02), (.44, -.04), (.01, -.06)][::-1], SAND, bevel=.02, smooth=60)

@emoji("🌂")
def closed_umbrella(c):
    m = Model(c, -.02, .02, 0, (0, 0, 40), 1)
    n = 60
    ys = np.linspace(-.72, .5, 50)
    rad = np.interp(ys, [-.72, -.5, .1, .38, .44, .5], [.05, .13, .24, .24, .17, .13])
    a = np.linspace(0, 2*math.pi, n, endpoint=False)
    P = [[((r*(1+.16*abs(math.sin(2.5*(t+y*2.2))))-.02)*math.sin(t), y, (r*(1+.16*abs(math.sin(2.5*(t+y*2.2))))-.02)*math.cos(t)) for t in a] for r, y in zip(rad, ys)]
    surface(m, P, "purple", closed=True)
    m.lathe([(.05, -.95), (.05, -.7)], "steel", bevel=.015)
    m.ring(0, .3, 0, .25, .045, tint("#6A3AA6"), (0, 0, 8))
    m.tube([(0, .45, 0), (0, .66, 0)], .05, "steel")
    p = [(0, .66)] + [(.15-.15*math.cos(t), .76+.17*math.sin(t)) for t in np.linspace(0, math.pi, 12)] + [(.3, .64)]
    m.tube([(a, b, 0) for a, b in p], .068, tint("#6A3AA6"))

@emoji("⚡")
def zap(c): bolt(c, 0, 0, 0, .93)

@emoji("❄")
def flake(c): snowflake(c, 0, 0, 0, 1.0, (-6, 14, 12))

def snowman_body(c, x=0, y=0, s=1):
    m = Model(c, x, y, 0, (6, 0, 0), s)
    solid(m, lambda P: smin(ellipsoid(P, (0, -.46, 0), (.56, .48, .5)), np.linalg.norm(P-np.array((0, .24, .02)), axis=-1)-.38, .05), (-.65, -1, -.6), (.65, .7, .6), "white", .022)
    for s_ in (-1, 1):
        m.tube([(s_*.48, -.24, 0), (s_*.72, -.02, .02), (s_*.9, .24, .02)], [.045, .038, .025], BARK)
        m.tube([(s_*.76, .04, .02), (s_*.92, .04, .03)], [.03, .02], BARK)
        m.tube([(s_*.8, .1, .02), (s_*.74, .3, .02)], [.03, .02], BARK)
        m.ball(s_*.14, .33, .35, (.055, .07, .05), "dark")
    for x_, y_ in ((-.16, .12), (-.085, .07), (0, .05), (.085, .07), (.16, .12)):
        m.ball(x_, y_, .39, .026, "dark")
    m.lathe([(.075, 0), (.05, .14), (.01, .3)], "orange", (0, .21, .36), (75, 0, 0), bevel=.02, smooth=60)
    for y_, z_ in ((-.22, .46), (-.44, .52), (-.68, .47)): m.ball(0, y_, z_, .055, "dark")
    m.lathe([(.01, .5), (.4, .5), (.41, .56), (.27, .57), (.24, .6), (.27, .9), (.01, .9)], [CHARCOAL, "red"], rot=(-3, 0, -5), bevel=.02, band=lambda a, y: 0)
    m.lathe([(.262, .575), (.262, .68), (.24, .68)], "red", rot=(-3, 0, -5), bevel=.01)
    return m

@emoji("⛄")
def snowman(c): snowman_body(c)

@emoji("☃")
def snowman_snow(c):
    snowman_body(c, 0, -.02, .96)
    for i, (x, y) in enumerate(((-.76, .78), (-.52, .46), (.54, .6), (.82, .86), (-.82, -.2), (.82, -.2), (.76, -.66), (-.78, -.7))): small_flake(c, x, y, -.3, .13, i*14)

@emoji("☄")
def comet(c):
    m = Model(c)
    d = np.array((.72, .66))
    n = np.array((-.66, .72))
    for off, w, ln, k, z in ((0, .5, 1.9, "blue", -.2), (.16, .28, 1.65, "water", 0), (-.18, .24, 1.6, "water", 0), (.0, .22, 1.5, "white", .12)):
        a = np.array((-.42, -.42)) + n*off
        p = [a + d*t*ln/1.35 + n*off*t*.5 + n*.04*math.sin(t*6) for t in np.linspace(0, .98, 26)]
        p = [q for q in p if max(abs(q)) < .95]
        m.tube([(*q, z) for q in p], list(np.linspace(w*.85, .02, len(p))), k)
    m.ball(-.42, -.42, .2, .47, tint("#8FD8F4", "#3A94D0", "#F0FCFF"))
    for x, y, r in ((-.6, -.28, .1), (-.3, -.55, .13), (-.62, -.62, .07), (-.25, -.24, .07)):
        z = .2 + math.sqrt(max(.47**2-(x+.42)**2-(y+.42)**2, 0))
        m.ball(x, y, z-.03, (r, r, .05), "blue")

@emoji("🪋")
def meteor(c):
    m = Model(c)
    d = np.array((.72, .66))
    n = np.array((-.66, .72))
    for off, w, ln, k, z in ((0, .52, 1.85, "red", -.25), (.27, .2, 1.35, "red", -.2), (-.27, .2, 1.3, "red", -.2), (.1, .32, 1.55, "orange", 0), (-.14, .26, 1.4, "orange", 0), (.0, .2, 1.25, "sun", .15)):
        a = np.array((-.42, -.42)) + n*off
        p = [a + d*t*ln/1.35 + n*.05*math.sin(t*7+off*9) for t in np.linspace(0, .98, 26)]
        p = [q for q in p if max(abs(q)) < .95]
        m.tube([(*q, z) for q in p], list(np.linspace(w*.85, .02, len(p))), k)
    o = np.array((-.42, -.42, .25))
    pits = [(-.62, -.22, .13), (-.26, -.52, .16), (-.66, -.62, .11), (-.3, -.16, .08), (-.46, -.8, .08)]

    def f(P):
        q = P - o
        e = np.linalg.norm(q, axis=-1) - .47 + .02*np.sin(q[..., 0]*11+1)*np.sin(q[..., 1]*10)*np.sin(q[..., 2]*9+2)
        for x, y, r in pits:
            z = math.sqrt(max(.47**2-(x-o[0])**2-(y-o[1])**2, 0))
            e = smax(e, -(np.linalg.norm(q - np.array((x-o[0], y-o[1], z))*1.12, axis=-1) - r), .04)
        return e
    solid(m, f, o-.55, o+.55, tint("#8A6A66", "#4A3040", "#D8B4A0"), .02)

@emoji("💧")
def droplet(c): raindrop(c, 0, -.02, 0, .95, 0, fat=.8)

@emoji("🌊")
def wave(c):
    m = Model(c, 0, 0, 0, (0, -10, 0))
    crest = blob((-.92, -.86), (-.9, -.1), (-.66, .44), (-.2, .78), (.26, .74), (.56, .46), (.6, .16), (.42, .34), (.16, .42), (-.1, .24), (-.18, -.08), (0, -.36), (.4, -.5), (.92, -.42), (.9, -.86))
    m.slab(crest, .5, SEA, bevel=.16)
    m.slab(affinity.translate(blob((-.78, -.9), (-.72, -.1), (-.46, .36), (-.3, .3), (-.42, -.1), (-.3, -.5), (.1, -.74), (.8, -.74), (.8, -.9)), 0, .02), .5, "blue", z=.06, bevel=.12)
    foam = [(-.62, .56, .15), (-.4, .74, .17), (-.12, .84, .16), (.16, .82, .17), (.4, .68, .16), (.58, .46, .15), (.66, .22, .12), (.5, .22, .09), (.4, .42, .1)]
    solid(m, lambda P: melt([ellipsoid(P, (x, y, .02), (r, r, .3)) for x, y, r in foam], .05), (-.95, 0, -.4), (.95, 1, .45), "white", .02)
    for x, y, r in ((-.92, -.62, .14), (-.72, -.76, .16), (-.45, -.82, .15), (-.15, -.8, .17), (.18, -.8, .15), (.48, -.8, .17), (.78, -.78, .16)):
        m.ball(x, y, .32, (r, r*.8, .14), "white")
    for x, y, r in ((.84, .08, .05), (.76, .64, .055), (.9, .4, .04)): m.ball(x, y, .1, r, "water")

@emoji("🌡")
def thermometer(c):
    m = Model(c, .02, 0, 0, (0, -10, 40))
    tube = lambda r, y1: np.maximum(spline([(.004, -.98), (r+.1, -.86), (r+.17, -.66), (r+.08, -.46), (r, -.34), (r, 0), (r, y1-.12), (r*.75, y1-.03), (.004, y1)]), [.003, -9])
    clear(m.lathe(tube(.2, 1.0), "white", bevel=0, smooth=180), "#D8E8FC", .14)
    m.ball(0, -.68, 0, .26, "red")
    m.tube([(0, -.6, 0), (0, .3, 0)], .085, "red")
    m.tube([(0, .3, 0), (0, .8, 0)], .06, "white")
    for i in range(6):
        m.slab(stroke([(.05, -.28+i*.19), (.17, -.28+i*.19)], .04), .03, "indigo", z=.17, bevel=.01)
