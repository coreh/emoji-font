"""Sound, music, phones, tools, science, medicine, household and other objects."""
from emojikit import props
from emojikit.gear import *
from emojikit.gear import T
from emojikit.palette import LINES, shiny, tint
from . import emoji

DARK = "#484C66"


def slash(c, z=1.3):
    """Red cancel bar from the upper left to the lower right."""
    Gear(c, 0, 0, z, (0, 0, -45)).slab(rbox(-1.12, -.085, 1.12, .085, .03), .12, "red", bevel=.04)


# ---------------------------------------------------------------- sound

def speaker(c, waves=0, x=0):
    m = Gear(c, -.1 if waves else -.02, -.1 if waves else -.02, 0, (0, 0, 0), 1.02 if waves else 1.24)
    a, b = np.array((-.62, -.3, -.5)), np.array((.24, .16, .22))
    d = (b-a)/np.linalg.norm(b-a)
    L = np.linalg.norm(b-a)
    at = lambda t: tuple(a+d*t)
    m.turned(at(0), at(L), [(.34, 0), (.34, .34)], T(DARK), bevel=.04)
    m.turned(at(0), at(L), [(.3, .3), (.36, .4), (.7, .92), (.74, .98), (.66, 1.0), (.3, .62), (.02, .6)], ["steel", T(DARK)], smooth=40, bevel=.008)
    m.turned(at(0), at(L), [(.2, .57), (.65, .985), (.63, .99), (.02, .62)], T(DARK), bevel=0)
    m.ball(*at(.74), .25, "steel")
    e = Vector((0, 1, 0)).rotation_difference(Vector(d))
    for r, t, w, mat in [(.72, .98, .055, "steel"), (.42, 1.2, .035, "blue"), (.56, 1.46, .035, "blue")][:waves+1]:
        p = [tuple(Vector(at(t)) + e@Vector((r*math.cos(q), 0, r*math.sin(q)))) for q in np.linspace(0, 2*math.pi, 60, endpoint=False)]
        m.tube(p, w, mat, True)


emoji("🔈")(lambda c: speaker(c))
emoji("🔉")(lambda c: speaker(c, 1))
emoji("🔊")(lambda c: speaker(c, 2))

@emoji("🔇")
def muted(c):
    speaker(c); slash(c)


@emoji("📢")
def loudspeaker(c):
    m = Gear(c, .1, 0, 0, (0, 0, 0), 1)
    a, b = np.array((.62, -.02, -.5)), np.array((-.4, .06, .3))
    L = np.linalg.norm(b-a)
    m.turned(a, b, [(.26, 0), (.28, .04), (.26, .26), (.2, .34)], "red", bevel=.03)
    m.turned(a, b, [(.18, .3), (.24, .6), (.4, .95), (.72, 1.2), (.78, 1.24), (.74, 1.27), (.4, 1.02), (.02, .8)], "white", smooth=60, bevel=.01)
    m.turned(a, b, [(.02, .7), (.12, .9), (.16, 1.1), (.13, 1.16), (.02, 1.18)], "steel", bevel=.01, smooth=60)
    m.tube(spline([(.3, -.24, -.1), (.36, -.62, 0), (.6, -.82, 0), (.78, -.6, -.1), (.74, -.2, -.3)]), .055, "steel")


@emoji("📣")
def megaphone(c):
    m = Gear(c, 0, .04, 0, (0, 0, 0), 1)
    a, b = np.array((.76, -.28, -.4)), np.array((-.42, .14, .3))
    m.turned(a, b, [(.17, -.06), (.2, -.03), (.2, .06), (.15, .1)], "red", bevel=.02)
    m.turned(a, b, [(.15, .05), (.58, 1.3), (.64, 1.34), (.66, 1.38), (.6, 1.4), (.14, .5), (.02, .4)], "sun", smooth=40, bevel=.015)
    m.turned(a, b, [(.4, .8), (.475, 1.02), (.4, 1.03)], "red", bevel=.004)
    m.tube(spline([(.42, -.36, .0), (.38, -.7, .1), (.08, -.76, .2), (.0, -.42, .2)]), .05, "red")


@emoji("📯")
def postal_horn(c):
    m = Gear(c, -.04, .04, 0, (0, -12, 6), 1)
    p = spline([(-.92, .34), (-.6, .48), (-.1, .6), (.3, .44), (.46, .06), (.26, -.36), (-.12, -.46), (-.46, -.2), (-.44, .22), (-.1, .42), (.3, .34)], n=14)
    z = np.linspace(-.1, .16, len(p))
    m.tube([(a, b, q) for (a, b), q in zip(p, z)], list(np.linspace(.04, .1, len(p))), "gold")
    m.turned((.22, .37, .15), (.92, .3, .3), [(.09, 0), (.12, .24), (.2, .46), (.36, .66), (.4, .7), (.36, .71), (.14, .5), (.02, .4)], "gold", smooth=60)
    m.rod((-.98, .3, -.1), (-.86, .37, -.1), .075, "steel", .05)
    for a, b in ((-.18, -.44), (-.06, -.46), (.06, -.45)):
        m.ring(a, b, .02, .11, .035, "red", (0, 0, 90))
    for k in (-1, 1):
        m.tube(spline([(-.06, -.52, .1), (-.06+k*.12, -.66, .1), (-.06+k*.12, -.76, .1)]), .025, "red")
        m.ball(-.06+k*.12, -.78, .1, .06, "red"); m.lathe([(.045, 0), (.08, -.16), (.02, -.16)][::-1], "red", (-.06+k*.12, -.8, .1), bevel=.01)


def bell(c, s=1.0):
    m = Gear(c, 0, .0, 0, (14, 0, -8), s)
    m.ball(0, -.68, .06, .19, "crust")
    m.lathe([(.76, -.64), (.84, -.6), (.84, -.52), (.72, -.44), (.58, -.22), (.52, .1), (.46, .42), (.3, .66), (.1, .74), (.02, .75)], "gold", bevel=.015, smooth=60, n=96)
    m.ring(0, -.36, 0, .665, .025, "sun"); m.ring(0, .3, 0, .49, .02, "sun")
    m.ring(0, .82, 0, .1, .045, "gold", (90, 0, 0))


emoji("🔔")(lambda c: bell(c))

@emoji("🔕")
def bell_off(c):
    bell(c, .96); slash(c)


# ---------------------------------------------------------------- music

CLEF = [(.0, -.12), (-.14, -.02), (-.06, .14), (.12, .13), (.24, -.06), (.14, -.28), (-.08, -.32), (-.3, -.16), (-.32, .1), (-.12, .36), (.1, .58), (.14, .82), (.04, .93),
        (-.06, .76), (-.04, .4), (.06, -.2), (.12, -.6), (.04, -.79), (-.12, -.77), (-.13, -.66)]


@emoji("🎼")
def score(c):
    m = Gear(c, 0, 0, 0, (0, -8, 0), 1)
    for y in (-.5, -.25, 0, .25, .5):
        m.box(0, y, -.05, 1.86, .045, .05, T("#8C98B8"), .01)
    m.box(-.9, 0, -.05, .07, 1.045, .07, T("#8C98B8"), .015)
    p = spline(CLEF, n=12)
    n = len(p)
    w = np.interp(np.arange(n)/n, [0, .12, .35, .5, .62, .75, .9, 1], [.05, .06, .085, .07, .045, .06, .05, .07])
    m.tube([(a*1.02-.24, b, .06+.0*i) for i, (a, b) in enumerate(p)], list(w), "indigo")
    m.ball(-.24-.1, -.68, .08, .1, "indigo")
    m.ball(.38, -.25, .05, (.17, .125, .09), "indigo", (0, 0, 18)); m.tube([(.53, -.22, .05), (.53, .42, .05)], .035, "indigo")


def beamed(m):
    for x, y in ((-.46, -.6), (.34, -.44)):
        m.ball(x, y, 0, (.27, .2, .15), "indigo", (0, 0, 18))
        m.tube([(x+.23, y+.04, 0), (x+.23, y+1.18, 0)], .055, "indigo")
    m.slab(poly((-.29, .64), (.63, .82), (.63, .52), (-.29, .34), r=.02), .13, "indigo", bevel=.04)


@emoji("🎶")
def notes(c):
    beamed(Gear(c, -.3, .18, 0, (0, -14, 0), .8))
    with c.at(.5, -.3, .62):
        props.note(c)


@emoji("🎙️")
def studio_microphone(c):
    m = Gear(c, 0, .06, 0, (8, -22, 0), 1)
    m.lathe([(.5, -.98), (.52, -.92), (.4, -.86), (.02, -.84)], T(DARK), bevel=.02)
    m.rod((0, -.88, 0), (0, -.62, 0), .075, "steel")
    m.tube([(.52*math.cos(t), -.12+.5*math.sin(t), 0) for t in np.linspace(math.pi, 2*math.pi, 30)], .05, "steel")
    for k in (-1, 1):
        m.rod((k*.42, -.1, 0), (k*.6, -.1, 0), .09, "steel")
    g = pill(0, .16, .42, .72)
    m.carve(T(DARK), front=g, side=pill(0, .16, .34, .72), r=.1)
    shell = lambda y0, y1: m.lathe([(.41, y0), (.44, y0+.02), (.44, y1-.02), (.41, y1)], "steel", scale=(1, 1, .84), bevel=.01)
    shell(-.1, .04)
    for a in np.linspace(-90, 270, 14, endpoint=False):
        p = [(.44*math.sin(t)*math.sin(R(a)), .4+.5*math.cos(t), .37*math.sin(t)*math.cos(R(a))) for t in np.linspace(.12, math.pi/2, 12)] + [(.44*math.sin(R(a)), .0, .37*math.cos(R(a)))]
        m.tube(p, .032, "steel")
        q = [(.44*math.sin(t)*math.sin(R(a)), -.12-.42*math.cos(t), .37*math.sin(t)*math.cos(R(a))) for t in np.linspace(.3, math.pi/2, 10)]
        m.tube(q, .032, "steel")
    m.lathe([(.12, .86), (.14, .93), (.02, .96)], "steel", scale=(1, 1, .84), bevel=.02)


def panel(c, w, h, mat="paper", tilt=(8, -16, 0), depth=.22, r=.16, s=1.0):
    m = Gear(c, 0, 0, 0, tilt, s)
    ob = m.slab(rbox(-w, -h, w, h, r), depth, mat, bevel=.07)
    return m, ob


@emoji("🎚️")
def level_slider(c):
    m, ob = panel(c, .6, .92)
    m.print(ob, [(rbox(-.07, -.7, .07, .7, .06), "#3A3C50"), (union(*[rbox(k*.34-.1, y-.018, k*.34+.1, y+.018, .015) for k in (-1, 1) for y in np.linspace(-.62, .62, 9)]), "#7D88A6")])
    m.box(0, .26, .2, .56, .28, .22, T(DARK), .06)
    m.box(0, .26, .32, .5, .045, .03, "white", .01)


@emoji("🎛️")
def control_knobs(c):
    m, ob = panel(c, .9, .9, r=.2)
    marks = []
    for x in (-.42, .42):
        for y in (-.42, .42):
            marks.append((union(*[ell(x+.375*math.cos(R(t)), y+.375*math.sin(R(t)), .026) for t in range(-45, 226, 30)]), "#6A749A"))
    m.print(ob, marks)
    for (x, y), a, k in zip(((-.42, .42), (.42, .42), (-.42, -.42), (.42, -.42)), (0, 130, 170, 40), ("red", "blue", "sun", "green")):
        m.lathe([(.3, 0), (.29, .1), (.24, .14), (.23, .28), (.02, .29)], T(DARK), (x, y, .1), (90, 0, 0), bevel=.02, smooth=40)
        m.slab(affinity.rotate(rbox(.04, -.035, .22, .035, .02), a, origin=(0, 0)), .04, k, loc=(x, y, .4), bevel=.012)


@emoji("🎤")
def microphone(c):
    m = Gear(c, -.08, -.08, 0, (0, -16, -42), 1)
    m.lathe([(.13, -1.06), (.15, -1.04), (.2, .12), (.3, .3), (.3, .36), (.02, .38)], T(DARK), bevel=.015, smooth=50)
    m.ring(0, .4, 0, .3, .05, "steel")
    m.ball(0, .62, 0, .34, "steel")
    m.lathe([(.35, .56), (.355, .58), (.355, .66), (.35, .68)], "steel", bevel=.005)
    for i in range(1, 6):
        for k in (-1, 1):
            t = i*math.pi/6
            m.tube([(.342*math.sin(q)*math.cos(t+k*q*.6), .62+.342*math.cos(q), .342*math.sin(q)*math.sin(t+k*q*.6)) for q in np.linspace(.25, 2.3, 24)], .01, "#6A749A")
    m.box(0, -.12, .19, .1, .26, .06, "sun", .02, (4, 0, 0))


@emoji("🎧")
def headphone(c):
    m = Gear(c, 0, -.04, 0, (4, -20, 0), 1)
    m.tube([(.7*math.cos(t), .06+.82*math.sin(t), 0) for t in np.linspace(-.1, math.pi+.1, 50)], .065, "steel")
    m.tube([(.68*math.cos(t), .06+.8*math.sin(t), 0) for t in np.linspace(.55, math.pi-.55, 30)], .1, "blue")
    for k in (-1, 1):
        m.lathe([(.36, 0), (.38, .05), (.38, .14), (.3, .22), (.02, .24)], "blue", (k*.62, -.36, 0), (0, 0, -k*90), scale=(1.18, 1, 1), bevel=.03)
        m.lathe([(.35, 0), (.37, -.06), (.33, -.2), (.2, -.22)][::-1], T(DARK), (k*.62, -.36, 0), (0, 0, -k*90), scale=(1.18, 1, 1), bevel=.03, smooth=60)
        m.rod((k*.7, -.1, 0), (k*.7, .1, 0), .09, "steel")


@emoji("📻")
def radio(c):
    m = Gear(c, 0, -.12, 0, (10, -20, 0), .96)
    k = T("#D89A58")
    m.tube([(-.5, .56, -.1), (.86, 1.02, -.16)], .025, "steel"); m.ball(.86, 1.02, -.16, .05, "steel")
    m.box(0, -.1, 0, 1.8, 1.24, .5, k, .1)
    m.tube([(a, b, 0) for a, b in spline([(-.6, .5), (-.56, .68), (0, .72), (.56, .68), (.6, .5)])], .05, T("#8A5226"))
    ob = m.slab(rbox(-.8, -.62, .8, .02, .06), .05, "cream", z=.25, bevel=.015)
    m.print(ob, [(union(*[rbox(x-.018, -.55, x+.018, -.05, .015) for x in np.linspace(-.7, .7, 19)]), "#B98A48")])
    ob = m.slab(rbox(-.42, .12, .42, .4, .05), .05, "bulb", z=.25, bevel=.015)
    m.print(ob, [(union(*[rbox(x-.012, .2, x+.012, .3 if i % 2 else .34, .005) for i, x in enumerate(np.linspace(-.34, .34, 9))]), "#8A5226"), (rbox(.08, .14, .11, .38, .005), "#EC4632")])
    for x in (-.62, .62):
        m.lathe([(.14, 0), (.13, .1), (.02, .11)], "red", (x, .26, .25), (90, 0, 0), bevel=.02)


def horn_bell(m, a, b, r0, r1, mat="gold", L=None):
    a, b = np.array(a, float), np.array(b, float)
    L = np.linalg.norm(b-a)
    m.turned(a, b, [(r0, 0), (r0+(r1-r0)*.12, L*.35), (r0+(r1-r0)*.35, L*.7), (r1*.94, L*.96), (r1, L), (r1*.95, L*1.02), (r0+(r1-r0)*.3, L*.75), (.02, L*.5)], mat, smooth=60, bevel=.01)


@emoji("🎷")
def saxophone(c):
    m = Gear(c, 0, .02, 0, (0, -8, -14), 1)
    p = spline([(.62, .84), (.34, .92), (.18, .78), (.1, .3), (.0, -.3), (-.1, -.72), (-.38, -.88), (-.6, -.66), (-.64, -.3)], n=14)
    m.tube([(a, b, 0) for a, b in p], list(np.interp(np.linspace(0, 1, len(p)), [0, .25, .7, 1], [.05, .08, .16, .2])), "gold")
    horn_bell(m, (-.65, -.36, 0), (-.78, .28, .12), .2, .36)
    m.tube([(.62, .84, 0), (.8, .74, 0)], [.075, .05], "dark")
    for i, y in enumerate((.42, .2, -.02, -.24, -.46)):
        x = .12+(y-.3)*.17
        m.lathe([(.085, 0), (.085, .03), (.05, .05), (.02, .05)], "steel", (x, y, .1+.05*(i/5)), (90, 0, 0), bevel=.01)
    m.tube(spline([(.27, .5, .06), (.24, .0, .1), (.13, -.6, .12)]), .022, "sun")
    for y in (-.4, -.6):
        m.lathe([(.1, 0), (.1, .03), (.05, .05)], "steel", (-.62, y+.1, .19), (90, 0, 0), bevel=.01)


@emoji("🎺")
def trumpet(c):
    m = Gear(c, 0.04, 0.04, 0, (0, -8, 40), 0.95)
    m.rod((-.1, .16, 0), (1.12, .16, 0), .045, "gold")
    horn_bell(m, (-.2, .16, 0), (-1.0, .16, .1), .05, .42)
    m.tube([(.6, .16, 0), (.72, .16, 0), (.86, .08, 0), (.86, -.12, 0), (.72, -.2, 0), (-.3, -.2, 0), (-.44, -.12, 0), (-.44, .06, 0), (-.34, .15, 0)], .045, "gold")
    m.lathe([(.05, 0), (.04, .06), (.1, .14), (.02, .13)], "steel", (1.1, .16, 0), (0, 0, -90), bevel=.01)
    for x in (.02, .22, .42):
        m.rod((x, -.32, .0), (x, .34, .0), .08, "gold"); m.rod((x, .34, 0), (x, .46, 0), .03, "steel"); m.ball(x, .48, 0, (.07, .03, .07), "white")


@emoji("🪊")
def trombone(c):
    m = Gear(c, 0.05, .0, 0, (0, -8, 38), 0.835)
    m.tube([(1.0, .2, 0), (-.5, .2, 0)], .035, "gold")
    m.tube([(1.0, .2, 0), (1.08, .16, 0), (1.12, .06, 0), (1.12, -.02, 0), (1.06, -.12, 0), (.96, -.14, 0), (.3, -.14, 0)], .045, "gold")
    horn_bell(m, (.32, -.14, 0), (-.62, -.14, .12), .05, .38)
    m.tube([(.2, .2, .0), (.2, -.14, 0)], .03, "gold"); m.tube([(.62, .2, 0), (.62, -.14, 0)], .03, "gold")
    m.tube([(.0, .2, .02), (-1.02, .2, .02), (-1.12, .26, .02), (-1.12, .4, .02), (-1.02, .46, .02), (.18, .46, .02)], .045, "steel")
    m.tube([(-.3, .2, .02), (-.3, .46, .02)], .028, "steel")
    m.lathe([(.05, 0), (.045, .06), (.1, .16), (.02, .15)], "steel", (.18, .46, .02), (0, 0, -90), bevel=.01)


@emoji("🪗")
def accordion(c):
    m = Gear(c, 0, 0, 0, (10, 0, -4), .98)
    n = 9
    for i in range(n):
        t = (i-(n-1)/2)/((n-1)/2)
        m.box(t*.4, -.02-.1*(1-t*t)+.1, 0, .11, 1.12+.1*0, .5, T(DARK) if i % 2 else "indigo", .02, (0, 0, -t*16))
    for k in (-1, 1):
        g = rbox(-.17, -.6, .17, .6, .07)
        ob = m.slab(g, .56, "red", loc=(k*.64, .0, 0), rot=(0, 0, -k*17), bevel=.05)
        if k > 0:
            marks = [(union(*[ell(x, y, .035) for x in (-.07, .06) for y in np.linspace(-.42, .42, 6)]), "#FFE27A")]
            m.print(ob, marks)
    ob = m.slab(rbox(-.13, -.52, .13, .52, .02), .1, "white", loc=(-.82, -.03, .22), rot=(0, 0, 17), bevel=.02)
    m.print(ob, [(union(*[rbox(-.14, y-.007, .14, y+.007, .001) for y in np.linspace(-.52, .52, 9)[1:-1]]), "#6A749A"),
                 (union(*[rbox(-.02, y-.03, .14, y+.03, .008) for i, y in enumerate(np.linspace(-.52, .52, 9)[1:-1]) if i not in (2, 6)]), "#22222C")])


GUITAR = [(0, .16), (.12, .14), (.3, .3), (.4, .24), (.3, -.02), (.24, -.14), (.42, -.36), (.42, -.64), (.22, -.84), (0, -.86), (-.26, -.86), (-.46, -.66), (-.42, -.38), (-.28, -.16), (-.34, .1), (-.38, .42), (-.24, .36), (-.12, .14)]


def fretboard(m, y0, y1, w0, w1, z, frets=9, mat="coffee", depth=.07):
    ob = m.slab(poly((-w0/2, y0), (w0/2, y0), (w1/2, y1), (-w1/2, y1)), depth, mat, z=z, bevel=.015)
    m.print(ob, [(union(*[rbox(-w0, y-.008, w0, y+.008, .001) for y in np.linspace(y0, y1, frets)[1:]]), "#D8C8A8")])


def pegs(m, y0, y1, x, r=.045, mat="steel", n=3):
    for y in np.linspace(y0, y1, n):
        for k in (-1, 1):
            m.rod((0, y, -.01), (k*x, y, -.01), .018, mat); m.ball(k*(x+.03), y, -.01, (r, r*.8, .03), mat)


@emoji("🎸")
def guitar(c):
    m = Gear(c, -.18, -.2, 0, (0, -12, -38), 1.02)
    m.slab(blob(*GUITAR), .17, "red", bevel=.055)
    m.slab(blob((-.2, .1), (.1, .08), (.2, -.12), (.32, -.42), (.24, -.7), (.06, -.62), (-.18, -.46)), .03, "white", z=.095, bevel=.01)
    fretboard(m, -.14, .94, .15, .12, .12, 11)
    for y in (-.24, -.4):
        m.box(0, y, .13, .26, .07, .05, T(DARK), .015)
    m.box(0, -.6, .13, .26, .09, .06, "steel", .015)
    for x in np.linspace(-.05, .05, 4):
        m.tube([(x*1.4, -.6, .175), (x, .94, .168)], .005, "#F4F6FF")
    m.slab(poly((-.06, .9), (.06, .9), (.1, 1.02), (.13, 1.3), (-.04, 1.28), (-.09, 1.02), r=.02), .08, "crust", z=.05, bevel=.02)
    for y in (1.02, 1.11, 1.2):
        m.rod((-.08, y, .05), (-.15, y, .05), .018, "steel"); m.ball(-.17, y, .05, .035, "steel")
    for x, y in ((.26, -.58), (.2, -.72)):
        m.rod((x, y, .1), (x, y, .15), .035, "gold")


@emoji("🎹")
def keyboard(c):
    m = Gear(c, 0, 0, 0, (12, -16, 0), .98)
    m.box(0, 0, -.1, 1.84, 1.6, .26, T(DARK), .06)
    for i in range(5):
        m.box((i-2)*.335, -.1, .12, .315, 1.28, .2, "white", .035)
    for i in (0, 1, 3):
        m.box((i-1.5)*.335, .16, .26, .19, .78, .18, "dark", .035)
    m.box(0, .64, .12, 1.72, .16, .22, "red", .03)


@emoji("🎻")
def violin(c):
    m = Gear(c, -.12, -.14, 0, (0, -14, -36), 1.02)
    g = blob((0, .3), (.24, .26), (.3, .06), (.18, -.12), (.2, -.26), (.38, -.44), (.34, -.76), (0, -.88), (-.34, -.76), (-.38, -.44), (-.2, -.26), (-.18, -.12), (-.3, .06), (-.24, .26))
    k = T("#C8702C")
    m.slab(g, .22, k, bevel=.05)
    ob = m.slab(g.buffer(-.035), .06, k, z=.12, bevel=.025)
    f = lambda s: stroke(spline([(s*.12, -.12), (s*.2, -.2), (s*.16, -.42), (s*.24, -.5)]), .035)
    m.print(ob, [(union(f(1), f(-1)), "#3A1808")])
    fretboard(m, -.16, .86, .13, .09, .19, 2, "dark")
    m.slab(poly((-.06, -.5), (.06, -.5), (.09, -.8), (-.09, -.8), r=.02), .05, "dark", z=.19, bevel=.015)
    m.box(0, -.4, .19, .24, .04, .1, "crust", .01)
    for x in (-.045, -.015, .015, .045):
        m.tube([(x, -.52, .235), (x, -.4, .26), (x*.7, .86, .235)], .005, "#F4F6FF")
    m.box(0, .92, .1, .1, .3, .1, k, .03); m.ball(0, 1.1, .1, (.08, .08, .08), k)
    for y, s in ((.86, 1), (.94, -1), (1.02, 1)):
        m.rod((0, y, .1), (s*.17, y, .1), .025, "dark")
    b = Gear(c, .16, -.02, .55, (0, -10, 24), 1)
    b.rod((0, -.94, 0), (0, .92, 0), .028, "hair"); b.box(-.09, 0, 0, .035, 1.66, .03, "white", .01)
    b.box(-.05, -.84, 0, .12, .16, .05, "dark", .02); b.box(-.05, .86, 0, .13, .07, .04, "hair", .02)


@emoji("🪕")
def banjo(c):
    m = Gear(c, -.26, -.28, 0, (0, -14, -40), 1.02)
    m.lathe([(.5, -.1), (.53, -.08), (.53, .1), (.5, .12), (.02, .12)], "crust", (0, -.24, 0), (90, 0, 0), bevel=.02)
    m.lathe([(.46, .1), (.46, .15), (.02, .155)], "cream", (0, -.24, 0), (90, 0, 0), bevel=.01, n=96)
    m.ring(0, -.24, .13, .49, .035, "steel", (90, 0, 0))
    for i in range(12):
        t = R(i*30+15)
        m.rod((.53*math.cos(t), -.24+.53*math.sin(t), -.08), (.53*math.cos(t), -.24+.53*math.sin(t), .12), .025, "steel")
    m.box(0, .62, .05, .13, .86, .08, "crust", .03)
    fretboard(m, .12, 1.04, .13, .1, .12, 10)
    m.slab(poly((-.06, 1.02), (.06, 1.02), (.1, 1.12), (.06, 1.34), (-.06, 1.34), (-.1, 1.12), r=.02), .08, "crust", z=.06, bevel=.02)
    pegs(m, 1.12, 1.26, .13, n=2)
    m.box(0, -.42, .19, .24, .04, .07, "crust", .01)
    for x in (-.045, -.015, .015, .045):
        m.tube([(x, -.7, .16), (x, -.42, .235), (x*.8, 1.04, .175)], .006, "#6A749A")


@emoji("🥁")
def drum(c):
    m = Gear(c, 0, -0.12, 0, (22, 0, 0), 0.902)
    m.lathe([(.78, -.58), (.78, .3)], "red", bevel=.02, n=96)
    for y in (-.56, .28):
        m.lathe([(.8, y-.08), (.84, y-.06), (.84, y+.06), (.8, y+.08)], "steel", bevel=.015, n=96)
    m.lathe([(.78, .3), (.76, .345), (.02, .35)], "white", bevel=.01, n=96)
    n = 7
    for i in range(-n, n):
        a, b = R(i*22.5), R((i+1)*22.5)
        ya, yb = (-.46, .18) if i % 2 else (.18, -.46)
        m.tube([(.8*math.sin(a+(b-a)*t), ya+(yb-ya)*t, .8*math.cos(a+(b-a)*t)) for t in np.linspace(0, 1, 8)], .022, "cream")
    for k in (-1, 1):
        a, b = np.array((k*.1, .42, .3)), np.array((k*.6, 1.12, .3))
        m.rod(a, b, .04, "crust", .055); m.ball(*a, .075, "crust")


@emoji("🪘")
def long_drum(c):
    m = Gear(c, 0, 0, 0, (16, 0, 8), 1)
    k = T("#C98244")
    p = spline([(.4, .78), (.5, .4), (.46, .0), (.3, -.5), (.32, -.86)])
    m.lathe(np.r_[p[::-1], [(.02, .8)]], k, smooth=60, n=96)
    m.lathe([(.41, .72), (.43, .74), (.42, .84), (.36, .87), (.02, .88)], "cream", bevel=.015, n=96)
    m.ring(0, .7, 0, .43, .04, "red"); m.ring(0, -.14, 0, .425, .04, "red"); m.ring(0, -.8, 0, .32, .045, "red")
    rad = lambda y: float(np.interp(y, p[::-1, 1], p[::-1, 0]))
    n = 12
    for i in range(n):
        a = 2*math.pi*i/n
        for s in (-1, 1):
            m.tube([((rad(y)+.012)*math.sin(a+s*t*math.pi/n), y, (rad(y)+.012)*math.cos(a+s*t*math.pi/n)) for t, y in zip(np.linspace(0, 1, 10), np.linspace(.7, -.14, 10))], .016, "cream")


@emoji("🪇")
def maracas(c):
    for x, a, cols, z in ((.36, -26, ("red", "sun", "green"), 0), (-.36, 26, ("sun", "red", "blue"), .5)):
        m = Gear(c, x*.2, -.1, z, (0, 0, a), 1)
        prof = [(.05, .1)] + [(max(.004, .37*math.sin(t)), .52-.43*math.cos(t)) for t in np.linspace(.3, math.pi, 40)]
        m.lathe(prof, list(cols), smooth=180, bevel=0, band=lambda q, y: 1 if .42 < y < .66 else 2 if .36 < y < .72 else 0)
        for i in range(12):
            t = 2*math.pi*i/12
            g = .375
            m.lathe([(.055, 0), (.004, .02)], cols[2] if i % 2 else "white", (g*math.sin(t), .54, g*math.cos(t)), (90, 180/math.pi*t, 0), bevel=0)
        m.rod((0, -.72, 0), (0, .14, 0), .062, "crust", .075); m.ball(0, -.74, 0, .085, cols[0])


@emoji("🪈")
def flute(c):
    m = Gear(c, 0, 0, 0, (0, -14, -45), 1)
    m.lathe([(.1, -1.16), (.105, -1.14), (.125, 1.14), (.12, 1.16), (.02, 1.16)], T("#B87840"), bevel=.01)
    for y in (-1.1, -.5, .52, 1.08):
        m.lathe([(.12, y-.05), (.142, y-.04), (.142, y+.04), (.12, y+.05)], "red", bevel=.01)
    for y in (-.92, -.72, -.34, -.16, .02, .2):
        m.lathe([(.042, 0), (.042, .012), (.01, .013)], "dark", (0, y, .113), (90, 0, 0), bevel=.002)
    m.lathe([(.06, 0), (.06, .012), (.01, .013)], "dark", (0, .78, .118), (90, 0, 0), scale=(1, 1, 1.4), bevel=.002)


@emoji("🪉")
def harp(c):
    m = Gear(c, 0, 0, 0, (4, -16, 0), 1)
    k = "gold"
    m.tube([(.62, -.7, 0), (.62, .76, 0)], .065, k); m.ball(.62, .86, 0, .1, k); m.ring(.62, .7, 0, .07, .03, k)
    neck = spline([(.62, .78), (.36, .82), (.1, .56), (-.2, .5), (-.5, .72), (-.7, .62)])
    m.tube([(a, b, 0) for a, b in neck], list(np.interp(np.linspace(0, 1, len(neck)), [0, .5, 1], [.07, .075, .09])), k)
    sb = spline([(-.72, .56), (-.5, .1), (-.1, -.36), (.4, -.76)])
    m.tube([(a, b, 0) for a, b in sb], list(np.linspace(.08, .15, len(sb))), k)
    m.box(.3, -.86, 0, .9, .14, .4, k, .05)
    nx, sx = neck[:, 0], sb[:, 0]
    for x in np.linspace(-.44, .5, 10):
        y1 = np.interp(-x, -nx, neck[:, 1])
        y0 = np.interp(x, sx, sb[:, 1])
        m.rod((x, y0, 0), (x, y1, 0), .012, "steel", n=8, bevel=0)


# ---------------------------------------------------------------- phones

def smartphone(m, w=.48, h=.94, mat="blue"):
    m.slab(rbox(-w, -h, w, h, .13), .14, mat, bevel=.05)
    ob = m.slab(rbox(-w+.06, -h+.06, w-.06, h-.06, .08), .03, "dark", z=.07, bevel=.01)
    cols = ("#5FC36A", "#5F92E0", "#FFCF24", "#F47E94", "#FFFFFF", "#F98F2C", "#9A68DA", "#EC4632", "#7CC6F6", "#5F92E0", "#FFFFFF", "#5FC36A", "#F98F2C", "#9A68DA", "#FFCF24")
    marks = [(rbox(-w+.06, -h+.06, w-.06, h-.06, .08), "#26305E"), (rbox(-w+.1, -h+.1, w-.1, -h+.36, .06), "#5A6AA8")]
    s = .083
    for i, k in enumerate(cols):
        x, y = (i % 3-1)*.255, .56-(i//3)*.235
        marks.append((rbox(x-s, y-s, x+s, y+s, .035), k))
    for x, k in ((-.255, "#5FC36A"), (0, "#FFFFFF"), (.255, "#7CC6F6")):
        marks.append((rbox(x-s, -h+.145, x+s, -h+.145+2*s, .035), k))
    marks.append((rbox(-.1, h-.14, .1, h-.09, .025), "#0A0A10"))
    m.print(ob, marks)


@emoji("📱")
def mobile_phone(c): smartphone(Gear(c, 0, 0, 0, (6, -20, 5), 1))


@emoji("📲")
def incoming(c):
    smartphone(Gear(c, .36, 0, 0, (6, -20, 5), 1))
    m = Gear(c, -.52, 0, .5, (0, -10, 0), 1)
    m.slab(poly((-.4, .13), (0, .13), (0, .36), (.44, 0), (0, -.36), (0, -.13), (-.4, -.13), r=.03), .16, "green", bevel=.05)


def handset(m, mat="blue", s=1.0):
    """Telephone receiver lying along x, cups facing down."""
    def f(P):
        x, y, z = P[..., 0]/s, P[..., 1]/s, P[..., 2]/s
        Q = np.stack([x, y, z], -1)
        d = np.sqrt((np.hypot(x, y+1.0)-1.12)**2*1.2 + z**2) - .15
        d = smax(d, np.abs(x)-.72, .1)
        for k in (-1, 1):
            e = roundbox(np.stack([(x-k*.7)*.9+ (y+.12)*k*.3, (y+.1)*.95-(x-k*.7)*k*.3, z], -1), (0, 0, 0), (.24, .19, .24), .1)
            d = smin(d, e, .1)
        return d*s*.9
    m.clay(f, (-1.05*s, -.5*s, -.35*s), (1.05*s, .4*s, .35*s), mat, .02*s)
    for k in (-1, 1):
        m.lathe([(.19*s, 0), (.19*s, .04*s), (.02, .045*s)], T(DARK), (k*.66*s, -.27*s, 0), (0, 0, 180+k*18), bevel=.008)


@emoji("📞")
def receiver(c):
    g = Gear(c, -.04, 0, 0, (24, 24, 0), .95)
    g.root.rotation_mode = "XYZ"
    g.root.rotation_euler = (R(-24), R(20), R(128))
    handset(g, "blue", 1.24)


@emoji("☎️")
def telephone(c):
    m = Gear(c, 0, -.1, 0, (18, -14, 0), 1)
    m.carve("red", front=poly((-.5, .34), (.5, .34), (.8, -.62), (.8, -.76), (-.8, -.76), (-.8, -.62), r=.08), side=poly((-.3, .34), (.02, .34), (.5, -.6), (.5, -.78), (-.42, -.78), r=.05), r=.06)
    for x in (-.3, .3):
        m.box(x, .4, -.12, .16, .2, .3, "red", .05)
    h = Gear(c, -.0, .44, -.0, (18, -14, 0), 1)
    handset(h, "red", .92)
    for i in range(3):
        for j in range(3):
            m.box((i-1)*.25, .02-j*.215, .255+j*.105-.0, .17, .14, .1, "white", .03, (-27, 0, 0))


@emoji("📟")
def pager(c):
    m = Gear(c, 0, 0, 0, (10, -16, 0), 1)
    m.slab(blob((-.86, .4), (-.6, .62), (0, .66), (.6, .62), (.86, .4), (.9, -.1), (.8, -.56), (.5, -.68), (0, -.7), (-.5, -.68), (-.8, -.56), (-.9, -.1)), .36, T("#565C7A"), bevel=.12)
    ob = m.slab(rbox(-.7, -.1, .7, .42, .06), .06, T("#8FE08A"), z=.18, bevel=.015)
    m.print(ob, [(text("555-0123", 0, .16, .24, 1.2), "#1E4A28")])
    for x, k in ((-.5, "red"), (.5, "green")):
        m.lathe([(.09, 0), (.08, .06), (.02, .07)], k, (x, -.38, .18), (90, 0, 0), bevel=.015)
    m.box(0, -.38, .2, .5, .13, .08, "dark", .04)


@emoji("📠")
def fax(c):
    m = Gear(c, 0, -.1, 0, (20, -22, 0), .98)
    P = [[(.18+(u-.5)*.86, .3+.66*v, -.2-.18*v) for u in (0, .5, 1)] for v in np.linspace(0, 1, 8)]
    m.surface(P, "white", .02, picture([(rbox(0, 0, 1, 1, .001), "#FFFFFF"), *stripes(.12, .86, .88, 5, .15, .05, color="#8E9AB8")], (0, 0, 1, 1), 200))
    m.carve("paper", front=rbox(-.9, -.56, .9, .32, .08), side=poly((-.5, .34), (.0, .34), (.56, -.1), (.56, -.56), (-.5, -.56), r=.04), r=.04)
    m.box(-.62, .2, .12, .36, .1, .2, "indigo", .04)
    g = Gear(c, -.62, .14, .55, (0, 0, 0), 1)
    g.root.rotation_mode = "XYZ"; g.root.rotation_euler = (Matrix.Rotation(R(20), 3, "X")@Matrix.Rotation(R(-22), 3, "Y")@Matrix.Rotation(R(38), 3, "X")@Matrix.Rotation(R(90), 3, "Y")).to_euler("XYZ")
    handset(g, "blue", .5)
    m.box(.22, .235, .185, .62, .2, .04, "green", .015, (-51, 0, 0))
    for i in range(4):
        for j in range(3):
            m.box(-.0+i*.17, .1-j*.105, .3+j*.13, .11, .07, .06, "white", .015, (-51, 0, 0))
    m.box(0, -.36, .56, 1.2, .06, .04, "dark", .01)


# ---------------------------------------------------------------- tools

WOODEN = T("#B8733C")


def haft(m, y0=-1.1, y1=.6, r=.09, mat=WOODEN, grip="red", g1=-.35):
    m.lathe([(r*.95, y0), (r*1.1, y0+.1), (r*.85, (y0+y1)/2), (r*.95, y1)], mat, bevel=.02, smooth=60, scale=(1, 1, .85))
    if grip:
        m.lathe([(r*1.2, y0-.02), (r*1.35, y0+.06), (r*1.1, g1-.2), (r*1.2, g1)], grip, bevel=.025, smooth=60, scale=(1, 1, .85))


def hammer_(m, grip="red", claw=True):
    haft(m, grip=grip)
    m.box(0, .66, 0, .3, .3, .26, "steel", .05)
    m.turned((.12, .66, 0), (.6, .66, 0), [(.11, 0), (.1, .14), (.19, .2), (.19, .4), (.17, .43)], "steel", bevel=.02)
    if not claw:
        return m.turned((-.12, .66, 0), (-.6, .66, 0), [(.11, 0), (.13, .14), (.19, .2), (.19, .4), (.17, .43)], "steel", bevel=.02)
    p = spline([(-.1, .68), (-.36, .72), (-.58, .6), (-.7, .36)])
    for k in (-1, 1):
        m.tube([(a, b, k*(.03+.1*i/len(p))) for i, (a, b) in enumerate(p)], list(np.linspace(.12, .03, len(p))), "steel")


def pick_(m, grip="red"):
    haft(m, y1=.72, grip=grip)
    p = spline([(-.92, .22), (-.6, .56), (0, .74), (.6, .56), (.92, .22)])
    m.tube([(a, b, 0) for a, b in p], list(.13*np.sin(np.linspace(.12, math.pi-.12, len(p)))**.7+.008), "steel")
    m.box(0, .72, 0, .26, .3, .28, "steel", .05)


def spanner(m, mat="steel"):
    jaw = ell(0, .74, .34).difference(union(poly((-.14, .62), (.14, .62), (.2, 1.3), (-.2, 1.3), r=.04)))
    ring = ell(0, -.84, .25)
    g = union(jaw, ring, poly((-.12, .6), (.12, .6), (.1, -.7), (-.1, -.7))).buffer(.05).buffer(-.05).difference(affinity.rotate(Polygon([(math.cos(R(a))*.13, math.sin(R(a))*.13-.84) for a in range(0, 360, 60)]), 15))
    m.slab(g.buffer(-.012).buffer(.012), .16, mat, bevel=.055)
    m.slab(rbox(-.045, -.5, .045, .32, .045), .02, T("#8E9CC0"), z=.08, bevel=.006)


@emoji("🔨")
def hammer(c): hammer_(Gear(c, .08, -.06, 0, (0, -14, 42), 1.02))

@emoji("⛏️")
def pick(c): pick_(Gear(c, .1, -.12, 0, (0, -10, 42), 1), "orange")

@emoji("🔧")
def wrench(c): spanner(Gear(c, 0, 0, 0, (0, -12, 42), 1.02))


@emoji("⚒️")
def hammer_and_pick(c):
    pick_(Gear(c, .06, -.02, -.3, (0, 0, -42), .92), "blue")
    hammer_(Gear(c, -.02, -.02, .3, (0, 0, 42), .92), claw=False)


@emoji("🛠️")
def hammer_and_wrench(c):
    spanner(Gear(c, .02, 0, -.3, (0, 0, -42), .96), "blue")
    hammer_(Gear(c, .02, -.04, .3, (0, 0, 42), .92))


@emoji("🪓")
def axe(c):
    m = Gear(c, 0.13, -.04, 0, (0, -14, 40), 0.998)
    haft(m, -1.08, .84, .1, grip=None)
    b = Polygon([(.14, .82), (-.12, .8)] + [tuple(p) for p in spline([(-.3, .84), (-.62, 1.02)])] + [tuple(p) for p in spline([(-.68, .98), (-.78, .56), (-.68, .12)])] + [tuple(p) for p in spline([(-.62, .1), (-.3, .3), (-.12, .36)])] + [(.14, .36)]).buffer(0).buffer(-.02).buffer(.02)
    m.slab(b.intersection(rbox(-.58, -1, 1, 2, .01)), .2, "red", bevel=.05)
    m.slab(b.difference(rbox(-.6, -1, 1, 2, .001)), .12, "steel", bevel=.05)


def sword(m, grip="indigo"):
    a = poly((-.13, -.42), (.13, -.42), (.11, .86), (0, 1.12), (-.11, .86), r=.01)
    P = np.array(a.exterior.coords)
    xs = lambda y: float(np.interp(y, [-.42, .86, 1.12], [.13, .11, .003]))
    m.loft([[(-xs(y), y, 0), (0, y, .055*xs(y)/.13), (xs(y), y, 0), (0, y, -.055*xs(y)/.13)] for y in np.linspace(-.42, 1.12, 14)], "steel", sharp=15)
    m.tube(spline([(-.34, -.36, 0), (-.18, -.46, 0), (0, -.48, 0), (.18, -.46, 0), (.34, -.36, 0)]), .06, "gold")
    m.ball(0, -.47, 0, (.12, .09, .1), "gold")
    m.lathe([(.06, -.9), (.075, -.7), (.06, -.5)], grip, bevel=0)
    for y in np.linspace(-.86, -.56, 5):
        m.ring(0, y, 0, .066, .018, grip)
    m.ball(0, -.98, 0, .1, "gold")


@emoji("🗡️")
def dagger(c): sword(Gear(c, .0, -.02, 0, (0, -20, 138), 1.0))


@emoji("⚔️")
def crossed_swords(c):
    sword(Gear(c, .02, -.02, -.2, (0, -14, -40), .98), "red")
    sword(Gear(c, -.02, -.02, .2, (0, 14, 40), .98), "blue")


@emoji("💣")
def bomb(c):
    m = Gear(c, -.12, -.16, 0, (0, 0, 0), 1)
    m.ball(0, 0, 0, .74, T("#33353F"))
    d = np.array((.52, .62, .3)); d = d/np.linalg.norm(d)
    m.rod(d*.66, d*.88, .2, T(DARK))
    p = spline([tuple(d*.84), (.62, .86, .3), (.78, .96, .3), (.9, .84, .3)])
    m.rope(p, .045, "cream", 9)
    g = Gear(c, .78, .62, .6)
    burst(g, 0, 0, 0, .22, 8)


@emoji("🪃")
def boomerang(c):
    m = Gear(c, .02, .06, 0, (14, -10, 0), 1)
    p = spline([(-.86, .6), (-.4, .66), (.3, .62), (.54, .44), (.6, -.2), (.62, -.84)], n=16)
    g = union(*[capsule(p[i], p[i+1], w0, w1) for i, (w0, w1) in enumerate(zip(np.interp(np.linspace(0, 1, len(p)), [0, .5, 1], [.13, .22, .13]), np.interp(np.linspace(.01, 1.01, len(p)), [0, .5, 1], [.13, .22, .13]))) if i < len(p)-1])
    ob = m.slab(g, .15, T("#C27A40"), bevel=.065)
    marks = []
    for x0, w, k in ((-.72, .1, "#EC4632"), (-.56, .07, "#FFD93A"), (-.44, .1, "#EC4632")):
        marks.append((rbox(x0, .3, x0+w, 1, .001), k))
    for y0, w, k in ((-.7, .1, "#EC4632"), (-.54, .07, "#FFD93A"), (-.42, .1, "#EC4632")):
        marks.append((rbox(.3, y0, 1, y0+w, .001), k))
    marks += [(union(*[ell(x, .63, .035) for x in (-.14, .0, .14)]), "#FFE9B0"), (union(*[ell(.57, y, .035) for y in (.2, .06, -.08)]), "#FFE9B0")]
    m.print(ob, marks)


@emoji("🏹")
def bow_and_arrow(c):
    m = Gear(c, -.04, .02, 0, (0, 8, -45), .98)
    p = spline([(-.98, -.3), (-.86, -.12), (-.6, .28), (-.2, .4), (0, .34), (.2, .4), (.6, .28), (.86, -.12), (.98, -.3)], n=12)
    m.tube([(a, b, 0) for a, b in p], list(np.interp(np.linspace(0, 1, len(p)), [0, .4, .5, .6, 1], [.035, .075, .08, .075, .035])), WOODEN)
    m.lathe([(.09, -.16), (.1, 0), (.09, .16)], "red", (0, .34, 0), (0, 0, 90), bevel=.02)
    m.tube([(-.97, -.28, 0), (0, -.52, .02), (.97, -.28, 0)], .014, "steel")
    m.rod((0, -.98, .1), (0, .96, .1), .035, "crust")
    m.slab(poly((0, 1.22), (.17, .9), (0, .97), (-.17, .9), r=.015), .1, "steel", z=.1, bevel=.035)
    for k in (-1, 1):
        m.slab(affinity.scale(poly((.02, -.96), (.17, -1.12), (.17, -.76), (.02, -.6), r=.01), k, 1, origin=(0, 0)), .04, "red", z=.1, bevel=.012)


@emoji("🛡️")
def shield(c):
    m = Gear(c, 0, -.02, 0, (4, -18, 0), 1)
    side = [(.78, .74), (.76, .2), (.58, -.38), (.0, -.96)]
    g = Polygon([(0, .92), (.4, .84)] + [tuple(p) for p in spline(side)] + [(-x, y) for x, y in spline(side)[::-1]] + [(-.4, .84)]).buffer(0).buffer(-.03).buffer(.03)
    m.pillow(g, "steel", .34)
    q = affinity.scale(g, .84, .84, origin=(0, .0))
    ob = m.pillow(q, "red", .34, loc=(0, 0, .09))
    m.print(ob, [(q.intersection(rbox(0, .02, 2, 2, .001)), "#F4F6FF"), (q.intersection(rbox(-2, -2, 0, .02, .001)), "#F4F6FF")])
    m.pillow(star(0, .04, .26, .115, soft=.015), "gold", .6, loc=(0, 0, .34))


@emoji("🪚")
def saw(c):
    m = Gear(c, 0, 0, 0, (0, -12, -42), 1)
    teeth = []
    n = 13
    for i in range(n):
        y = .16-i*1.22/n
        x = -.3+.16*i/n
        teeth += [(x, y), (x-.075, y-.05)]
    m.slab(Polygon([(.26, .3), (-.3, .3), *teeth, (-.14, -1.08), (.1, -1.1)]).buffer(.004), .06, "steel", bevel=.012)
    h = blob((-.36, .2), (.3, .16), (.36, .4), (.34, .86), (.2, 1.02), (.0, .98), (-.04, .9), (-.3, .86), (-.38, .7), (-.28, .5)).difference(blob((-.12, .44), (.12, .4), (.16, .72), (-.06, .74)))
    m.slab(h, .18, WOODEN, bevel=.065)
    for x, y in ((-.2, .32), (.22, .3)):
        m.ball(x, y, .09, (.05, .05, .02), "gold")


@emoji("🪛")
def screwdriver(c):
    m = Gear(c, 0, 0, 0, (0, -12, 42), 1.04)
    a = np.linspace(0, 2*math.pi, 72, endpoint=False)
    w = 1-.1*np.abs(np.cos(a*3))**2
    m.loft([np.c_[r*w*np.sin(a), np.full(72, y), r*w*np.cos(a)] for r, y in ((.1, -1.1), (.2, -1.04), (.24, -.8), (.25, -.4), (.2, -.26), (.15, -.2), (.2, -.12), (.2, -.06), (.1, -.03))], "green", sharp=60)
    m.lathe([(.25, -.72), (.255, -.7), (.258, -.52), (.25, -.5)], "sun", bevel=.005, scale=(.97, 1, .97))
    m.rod((0, -.1, 0), (0, .9, 0), .065, "steel")
    m.slab(poly((-.065, .8), (.065, .8), (.11, .98), (.08, 1.12), (-.08, 1.12), (-.11, .98), r=.01), .07, "steel", bevel=.02)


@emoji("🔩")
def nut_and_bolt(c):
    m = Gear(c, 0, 0, 0, (26, -14, 38), 1.02)
    hexa = lambda r, y0, y1: m.loft([np.c_[q*np.sin(np.radians(np.arange(0, 360, 60)+20)), np.full(6, y), q*np.cos(np.radians(np.arange(0, 360, 60)+20))] for q, y in ((r*.9, y0), (r, y0+.05), (r, y1-.05), (r*.9, y1))], "steel", sharp=25, bevel=.02)
    hexa(.46, .48, .86)
    m.rod((0, -.96, 0), (0, .5, 0), .21, "steel")
    m.coil((0, -.94, 0), (0, .3, 0), .215, .045, "steel", 11)
    hexa(.45, -.46, -.12)
    m.ring(0, -.12, 0, .25, .03, "steel")


@emoji("⚙️")
def gear_(c):
    m = Gear(c, 0, 0, 0, (10, -22, 0), 1)
    teeth = union(*[affinity.rotate(poly((-.16, .6), (.16, .6), (.1, .92), (-.1, .92), r=.02), a, origin=(0, 0)) for a in range(0, 360, 36)])
    m.slab(union(ell(0, 0, .7), teeth).buffer(-.03).buffer(.03).difference(ell(0, 0, .22)), .28, "steel", bevel=.06)
    m.slab(ell(0, 0, .5).difference(ell(0, 0, .42)), .04, "steel", z=.13, bevel=.015)
    m.slab(ell(0, 0, .34).difference(ell(0, 0, .2)), .42, "blue", bevel=.05)


@emoji("🗜️")
def clamp(c):
    m = Gear(c, -.08, -.02, 0, (6, -18, 0), 1)
    g = poly((-.7, .8), (.62, .8), (.62, .48), (-.24, .48), (-.36, .34), (-.36, -.44), (-.24, -.56), (.44, -.56), (.44, -.86), (-.5, -.86), (-.76, -.6), (-.76, .7), r=.07)
    m.slab(g, .28, "blue", bevel=.08)
    m.box(.44, -.52, 0, .34, .1, .34, "steel", .03)
    m.rod((.44, .96, 0), (.44, -.14, 0), .1, "steel"); m.coil((.44, .8, 0), (.44, -.12, 0), .1, .03, "steel", 11)
    m.lathe([(.1, 0), (.19, .02), (.19, .1), (.1, .13)], "steel", (.44, -.22, 0), bevel=.02)
    m.rod((.16, .92, .0), (.9, .98, .0), .045, "red"); m.ball(.16, .92, 0, .075, "red"); m.ball(.9, .98, 0, .075, "red")


@emoji("⚖️")
def balance_scale(c):
    m = Gear(c, 0, -.02, 0, (10, -14, 0), 1)
    k = "gold"
    m.lathe([(.44, -.92), (.46, -.84), (.3, -.76), (.1, -.68), (.06, -.5), (.05, .6), (.1, .66), (.06, .74), (.02, .84)], k, bevel=.015, smooth=50)
    m.tube(spline([(-.72, .56, 0), (-.4, .66, 0), (0, .62, 0), (.4, .66, 0), (.72, .56, 0)]), .05, k)
    for s in (-1, 1):
        for a in (30, 150, 270):
            m.tube([(s*.7, .54, 0), (s*.7+.29*math.cos(R(a)), -.2, .29*math.sin(R(a)))], .012, "steel")
        m.lathe([(.02, -.34), (.16, -.32), (.3, -.22), (.33, -.2), (.3, -.19), (.02, -.26)], k, (s*.7, 0, 0), bevel=.005, smooth=60)
        m.ball(s*.7, .56, 0, .07, k)


@emoji("🦯")
def white_cane(c):
    m = Gear(c, 0, 0, 0, (0, -10, -38), 1)
    m.rod((0, -.86, 0), (0, .62, 0), .05, "white"); m.rod((0, -.86, 0), (0, -.36, 0), .054, "red")
    m.lathe([(.05, -1.16), (.08, -1.12), (.08, -.92), (.05, -.86)], "white", bevel=.02)
    m.lathe([(.07, .56), (.078, .6), (.078, 1.04), (.06, 1.1)], "dark", bevel=.02)
    m.tube(spline([(0, 1.0, .02), (.1, 1.04, .05), (.28, .82, .06), (.26, .5, .06), (.12, .62, .06), (.02, .92, .06)]), .025, "dark")


def link_(m, x, y, z, rot, w=.26, h=.42, r=.09, mat="steel", gap=None, pitch=(0, 0)):
    """Chain link lying in the picture plane, its long axis turned by rot; pitch turns it out of the plane."""
    p = np.vstack([arc(0, h-w, w, w, 0, 180, 18), arc(0, -(h-w), w, w, 180, 360, 18)])
    M = np.array(Matrix.Rotation(R(rot), 3, "Z")@Matrix.Rotation(R(pitch[0]), 3, "Y"))
    q = np.c_[p, np.zeros(len(p))]
    q = resample(q, 64, True)
    if gap is not None:
        t = np.degrees(np.arctan2(q[:, 1], q[:, 0]))
        i = int(np.argmin(np.abs((t-gap+180) % 360-180)))
        q = np.roll(q, -i, axis=0)[5:-4]
    q = q@M.T + (x, y, z)
    m.tube(q, r, mat, gap is None)


@emoji("🔗")
def links(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0), 1)
    link_(m, .3, .28, 0, -45, .34, .6, .115, "steel", pitch=(26, 0))
    link_(m, -.3, -.28, 0, -45, .34, .6, .115, "blue", pitch=(-34, 0))


@emoji("⛓️")
def chains(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0), 1)
    for x, o in ((-.44, 0), (.44, 1)):
        for i, y in enumerate(np.linspace(.78, -.78, 5)):
            flat = (i+o) % 2 == 0
            link_(m, x, y, 0, 0, .235, .32, .085, "steel", pitch=(14 if flat else 78, 0))


@emoji("⛓️‍💥")
def broken_chain(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0), 1)
    d = np.array((1, 1))/2**.5
    for s in (-1, 1):
        for i, t in enumerate((.42, .86)):
            link_(m, *(d*s*t), 0, -45, .22, .33, .085, "steel", gap=None if i else (-90 if s > 0 else 90), pitch=(12 if not i else 74, 0))
    g = Gear(c, 0, 0, .2)
    for a, r in ((108, .62), (135, .7), (162, .6), (-72, .62), (-45, .7), (-18, .6)):
        e = np.array((math.cos(R(a)), math.sin(R(a))))
        n = np.array((-e[1], e[0]))
        g.slab(poly(e*(r-.34), e*(r+.16)+n*.09, e*(r+.16)-n*.09, r=.012), .09, "orange" if a % 27 else "sun", bevel=.03)


@emoji("🪝")
def hook(c):
    m = Gear(c, -.02, 0, 0, (4, -20, 0), 1)
    m.ring(0, .68, 0, .19, .085, "gold", (90, 0, 0))
    m.lathe([(.1, .3), (.13, .34), (.13, .42), (.1, .47)], "gold", bevel=.02)
    p = spline([(0, .42), (0, .2), (.2, .0), (.42, -.28), (.32, -.66), (-.06, -.82), (-.42, -.62), (-.5, -.28), (-.34, .02)], n=12)
    m.tube([(a, b, 0) for a, b in p], list(np.interp(np.linspace(0, 1, len(p)), [0, .2, .55, .85, 1], [.09, .1, .16, .1, .015])), "gold")


@emoji("🧰")
def toolbox(c):
    m = Gear(c, 0, -.1, 0, (16, -24, 0), .98)
    m.box(0, -.38, 0, 1.76, .66, .82, "red", .05)
    m.carve("red", side=poly((-.42, -.06), (.42, -.06), (.42, .12), (.2, .42), (-.2, .42), (-.42, .12), r=.04), front=rbox(-.9, -.08, .9, .44, .04), r=.03)
    m.tube([(-.44, .4, 0), (-.44, .66, 0), (-.34, .76, 0), (.34, .76, 0), (.44, .66, 0), (.44, .4, 0)], .07, T(DARK))
    for y in (-.24, -.48):
        m.box(0, y, .41, 1.5, .05, .06, "steel", .02)
    m.box(0, -.04, .43, .3, .28, .08, "steel", .03); m.box(0, -.06, .48, .14, .12, .03, T(DARK), .01)


@emoji("🧲")
def magnet(c):
    m = Gear(c, 0, -.02, 0, (12, -20, 0), 1)
    arm = lambda y0, y1: union(rbox(-.86, y0, -.34, y1, .001), rbox(.34, y0, .86, y1, .001))
    m.slab(union(Polygon(np.r_[arc(0, .06, .86, .84, 0, 180, 40), arc(0, .06, .34, .34, 180, 0, 30)]), arm(-.5, .08)), .42, "red", bevel=.07)
    for g in arm(-.88, -.51).geoms:
        m.slab(g, .42, "steel", bevel=.05)


@emoji("🪜")
def ladder(c):
    m = Gear(c, 0, -.02, 0, (12, -24, 0), 1)
    k = T("#D89A52")
    for s in (-1, 1):
        g = poly((s*.6, -.94), (s*.46, -.94), (s*.28, .86), (s*.4, .86), r=.015)
        m.slab(g, .14, k, loc=(0, 0, .0), rot=(-13, 0, 0), bevel=.03)
        g = poly((s*.56, -.94), (s*.46, -.94), (s*.28, .84), (s*.38, .84), r=.01)
        m.slab(g, .08, WOODEN, loc=(0, 0, -.36), rot=(15, 0, 0), bevel=.02)
    for i, t in enumerate(np.linspace(.12, .82, 5)):
        y = -.94+1.8*t
        m.box(0, y*.97, -.22*(y+.0)/.9*.95+.02, 2*(.56-.2*t)-.06, .09, .24, k, .025)
        if i < 4:
            m.box(0, y, -.36+.26*y, 2*(.5-.18*t), .05, .05, WOODEN, .015)
    m.box(0, .88, -.14, .86, .09, .4, "red", .03)


@emoji("🪏")
def shovel(c):
    m = Gear(c, -.02, -.02, 0, (0, -14, -42), 1.02)
    b = Polygon([tuple(p) for p in spline([(-.3, -.36), (-.33, -.7), (-.2, -.98), (0, -1.14), (.2, -.98), (.33, -.7), (.3, -.36)])]).buffer(0).buffer(-.02).buffer(.04)
    m.pillow(b, "steel", .22)
    m.slab(poly((-.045, -.3), (.045, -.3), (.012, -.86), (-.012, -.86)), .1, "steel", z=.12, bevel=.03)
    m.lathe([(.08, -.5), (.1, -.36), (.09, -.12)], "steel", bevel=.015)
    m.rod((0, -.16, 0), (0, .72, 0), .07, WOODEN)
    m.tube([(0, .68, 0), (-.2, .84, 0), (-.2, 1.0, 0), (.2, 1.0, 0), (.2, .84, 0), (0, .68, 0)], .065, "red")


@emoji("🪍")
def net_with_handle(c):
    m = Gear(c, -.09, -.08, 0, (0, -14, -40), .92)
    m.rod((0, -1.12, 0), (0, .1, 0), .055, WOODEN); m.lathe([(.075, -1.14), (.08, -.76)], "red", bevel=.02)
    cx, cy, rx, ry = 0, .56, .44, .48
    m.tube([(cx+rx*math.cos(t), cy+ry*math.sin(t), 0) for t in np.linspace(0, 2*math.pi, 60, endpoint=False)], .055, "blue", True)
    m.lathe([(.075, 0), (.075, .16)], "steel", (0, -.0, 0), bevel=.02)
    tip = np.array((.34, .06, -.5))                       # the bag sags to the lower right
    bag = lambda a, t: np.array((cx+rx*math.cos(a), cy+ry*math.sin(a), 0))*(1-t) + (np.array((cx, cy, 0))+tip)*t + (np.array((math.cos(a)*rx, math.sin(a)*ry, 0)))*.42*math.sin(math.pi*t) + np.array((.16, -.0, -.2))*math.sin(math.pi*t)
    for i in range(18):
        for s in (-1, 1):
            m.tube([tuple(bag(2*math.pi*i/18+s*t*1.0, t)) for t in np.linspace(0, .96, 16)], .013, "white")


# ---------------------------------------------------------------- science

@emoji("⚗️")
def alembic(c):
    m = Gear(c, -.06, -.02, 0, (12, 0, 0), 1)
    g = glass("#C6E4FA", .28)
    m.ball(0, .12, 0, (.55, .55, .55), g)
    m.lathe([(.02, -.42), (.3, -.35), (.48, -.16), (.53, .06), (.51, .08), (.02, .08)], "green", bevel=.005, smooth=60)
    m.lathe([(.18, .62), (.16, .78), (.2, .86), (.02, .9)], g, bevel=.01)
    m.tube(spline([(.14, .76, .05), (.5, .74, .06), (.78, .44, .06), (.94, .02, .06)]), list(np.linspace(.13, .045, 43)), g)
    m.ball(.96, -.14, .06, (.045, .065, .045), "green")
    m.lathe([(.5, -.42), (.56, -.4), (.56, -.33), (.5, -.31)], T(DARK), bevel=.015)
    for a in (-50, 50, 180):
        t = R(a)
        m.rod((.53*math.sin(t), -.38, .53*math.cos(t)), (.66*math.sin(t), -.96, .66*math.cos(t)), .06, T(DARK))
    for x, y, r in ((-.2, -.1, .06), (.1, -.2, .05), (.24, -.02, .07), (-.02, .0, .045)):
        m.ball(x, y, .5, r, T("#B8E8A8"))


@emoji("🧪")
def test_tube(c):
    m = Gear(c, -.04, -.04, 0, (0, -10, -36), 1.04)
    p = [(max(.004, .25*math.sin(t)), -.8-.25*math.cos(t)) for t in np.linspace(0, math.pi/2, 14)]
    m.lathe(p[:1]+[(r*.93, y+.012) for r, y in p[1:]]+[(.232, .22), (.02, .22)], "green", bevel=0, smooth=60)
    m.lathe(p+[(.25, .84), (.24, .85), (.02, .4)], glass("#D8EEFC", .16), bevel=0, smooth=60)
    m.ring(0, .86, 0, .27, .045, "lavender")
    for x, y, r in ((-.08, -.5, .06), (.08, -.24, .05), (-.02, -.02, .07), (.1, -.7, .045), (-.1, -.84, .04)):
        m.ball(x, y, .2, r, T("#BDEBA8"))
    g = Gear(c, 0, 0, .1)
    for x, y, r in ((.66, .86, .07), (.86, .72, .055), (.84, .92, .04)):
        g.ball(x, y, 0, r, "green")


@emoji("🧫")
def petri_dish(c):
    m = Gear(c, 0, 0, 0, (38, 0, 0), 1)
    m.lathe([(.8, -.2), (.86, -.18), (.86, .02), (.02, .03)], "pink", bevel=.02, n=96)
    g = glass("#CFE6FA", .1)
    m.lathe([(.9, -.26), (.92, -.24), (.92, .24), (.88, .24), (.88, .0), (.02, .0)][:4]+[(.88, .03), (.02, .035)], g, bevel=0, n=96)
    m.ring(0, .24, 0, .905, .025, "lavender"); m.ring(0, -.24, 0, .9, .03, "lavender")
    for x, z, r, k in ((-.36, -.1, .22, "green"), (-.1, .2, .13, "green"), (.3, -.2, .17, "purple"), (.4, .18, .22, "green"), (-.5, .3, .09, "purple"), (.06, -.44, .1, "green")):
        a = np.linspace(0, 2*math.pi, 11)[:-1]
        q = r*(1+.18*np.sin(a*3+x*9))
        m.slab(blob(*np.c_[q*np.cos(a), q*np.sin(a)]), .05, k, loc=(x, .05, z), rot=(-90, 0, 0), bevel=.02)


@emoji("🧬")
def dna(c):
    m = Gear(c, 0, 0, 0, (0, 0, -45), 1)
    y = np.linspace(-1.12, 1.12, 90)
    q = lambda t, s: (s*.36*math.cos(t*3.1), t, s*.3*math.sin(t*3.1))
    for i, t in enumerate(np.linspace(-1.04, 1.04, 15)):
        a, b = np.array(q(t, 1)), np.array(q(t, -1))
        if abs(a[0]) > .08:
            m.rod(a, (a+b)/2, .042, ("sun", "red")[i % 2], bevel=0); m.rod((a+b)/2, b, .042, ("green", "orange")[i % 2], bevel=0)
    for s, k in ((1, "blue"), (-1, "purple")):
        p = np.array([q(t, s) for t in y])
        m.band(p, .17, k, .07, up=(0, 1, .0))


@emoji("🔬")
def microscope(c):
    m = Gear(c, .02, -.02, 0, (8, -26, 0), 1)
    m.carve("steel", front=rbox(-.62, -.94, .62, -.76, .05), top=blob((-.6, 0), (-.4, .34), (.4, .34), (.62, .1), (.62, -.1), (.4, -.34), (-.4, -.34)), r=.05)
    arm = Polygon([tuple(p) for p in spline([(.02, .56), (.4, .42), (.6, .04), (.56, -.4), (.34, -.8)])] + [tuple(p) for p in spline([(.08, -.8), (.32, -.42), (.36, -.02), (.22, .2), (-.04, .3)])]).buffer(0).buffer(-.02).buffer(.04)
    m.slab(arm, .24, "steel", bevel=.08)
    m.box(-.14, -.36, 0, .74, .08, .56, T(DARK), .025)
    m.box(-.2, -.31, .0, .3, .02, .16, "water", .004)
    a, b = np.array((-.26, -.26, 0)), np.array((.1, .94, 0))
    m.turned(a, b, [(.06, 0), (.1, .1), (.1, .2), (.17, .26), (.17, .36)], T(DARK), bevel=.015)
    m.turned(a, b, [(.16, .36), (.16, .96)], "blue", bevel=.02); m.turned(a, b, [(.17, .84), (.17, .96)], "steel", bevel=.01)
    m.turned(a, b, [(.11, .96), (.11, 1.14), (.15, 1.16), (.15, 1.24)], T(DARK), bevel=.015)
    m.rod((.48, -.2, .1), (.48, -.2, .22), .13, "red", bevel=.03)
    m.rod((-.18, -.76, 0), (-.18, -.6, 0), .13, "bulb")


@emoji("🔭")
def telescope(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0), 1)
    a, b = np.array((.86, .22, -.16)), np.array((-.8, .66, .3))
    m.turned(a, b, [(.09, -.06), (.11, -.04), (.1, .1), (.14, .14), (.14, .34)], T(DARK), bevel=.012)
    m.turned(a, b, [(.17, .32), (.17, 1.0)], "white", bevel=.02)
    m.turned(a, b, [(.22, .94), (.23, 1.0), (.23, 1.62)], "white", bevel=.02)
    m.turned(a, b, [(.25, 1.56), (.28, 1.6), (.28, 1.76), (.25, 1.79), (.02, 1.74)], "blue", bevel=.015)
    m.turned(a, b, [(.2, 1.785), (.02, 1.8)], "indigo", bevel=0)
    m.turned(a+(0, .25, .1), b+(0, .25, .1), [(.05, .5), (.06, .52), (.06, 1.0), (.05, 1.02)], T(DARK), bevel=.01)
    m.turned(a, b, [(.18, .56), (.2, .58), (.2, .68), (.18, .7)], "red", bevel=.01)
    m.rod((.06, .4, .02), (.06, .02, .02), .1, T(DARK)); m.ball(.06, .0, .02, .13, "steel")
    for x, z in ((-.5, .3), (.62, .3), (.1, -.3)):
        m.rod((.06, .0, .02), (.06+x*.94, -.94, z), .055, "crust", .04)


@emoji("📡")
def satellite_antenna(c):
    m = Gear(c, .02, .04, 0, (0, 0, 0), 1.08)
    a = np.array((-.16, -.24, -.2)); d = np.array((.5, .52, .69)); d = d/np.linalg.norm(d)
    prof = [(.02, 0)] + [(.86*t, .3*t*t) for t in np.linspace(.1, 1, 16)] + [(.87, .34)] + [(.84*t, .3*t*t+.045) for t in np.linspace(1, .1, 14)] + [(.02, .045)]
    m.rod((-.42, -.96, -.3), (-.3, -.3, -.3), .12, T(DARK), .1); m.lathe([(.4, -.97), (.38, -.86), (.16, -.8)], T(DARK), (-.42, 0, -.3), bevel=.02)
    m.turned(a, a+d, prof, "white", bevel=0, smooth=50)
    f = a+d*.86
    e = Vector((0, 1, 0)).rotation_difference(Vector(d))
    for t in (20, 140, 260):
        q = Vector(a+d*.3)+e@Vector((.76*math.cos(R(t)), 0, .76*math.sin(R(t))))
        m.rod(q, f, .022, "steel")
    m.turned(f-d*.1, f+d*.2, [(.06, 0), (.12, .04), (.12, .2), (.08, .26)], "red", bevel=.02)


# ---------------------------------------------------------------- medical

@emoji("💉")
def syringe(c):
    m = Gear(c, 0, .0, 0, (0, -10, -45), 1.02)
    m.lathe([(.014, 1.24), (.018, .74)][::-1], "steel", bevel=0)
    m.lathe([(.12, .56), (.07, .62), (.06, .76)], "steel", bevel=.01)
    m.lathe([(.205, -.02), (.205, .56), (.1, .58)], "red", bevel=.01)
    m.lathe([(.23, -.5), (.23, .56), (.13, .6)], glass("#CFE4F8", .22), bevel=.01)
    for y in np.linspace(-.34, .44, 7):
        m.tube([(.236*math.sin(t), y, .236*math.cos(t)) for t in np.linspace(-.2, .5, 8)], .012, "#5A6494")
    m.lathe([(.2, -.1), (.21, -.08), (.21, 0), (.2, .02)], T(DARK), bevel=.01)
    m.box(0, -.52, 0, .74, .1, .26, "blue", .04)
    m.rod((0, -.96, 0), (0, -.06, 0), .07, "blue"); m.box(0, -1.0, 0, .46, .1, .3, "blue", .045)


@emoji("🩸")
def blood(c):
    m = Gear(c, 0, -.04, 0)
    p = [(math.sin(t)*math.sin(t/2)**1.5*.8+1e-3, math.cos(t)*.96) for t in np.linspace(0.02, math.pi-.02, 60)]
    m.lathe(p, "red", bevel=0, smooth=180, n=96)


@emoji("💊")
def pill_(c):
    m = Gear(c, 0, 0, 0, (0, -24, 42), 1)
    dome = [(max(.004, .49*math.cos(t)), .5+.49*math.sin(t)) for t in np.linspace(0, math.pi/2, 20)]
    m.lathe([(.49, 0)]+dome, "red", bevel=0, smooth=60, n=96)
    m.lathe([(max(.004, r*.97), -y*.985) for r, y in dome[::-1]]+[(.475, .02)], "sun", bevel=0, smooth=60, n=96)


@emoji("🩹")
def adhesive_bandage(c):
    m = Gear(c, 0, 0, 0, (0, -12, -45), 1)
    y = np.linspace(-1, 1, 40)
    k = T("#EDB483")
    P = lambda w, L, z: np.array([[(u*w*(1 if abs(t) < .74 else math.sqrt(max(.0004, 1-((abs(t)-.74)/.26)**2))), t*L, z+.16*(1-t*t)) for u in np.linspace(-1, 1, 14)] for t in y])
    m.surface(P(.34, 1.1, 0), k, .07)
    m.surface(np.array([[(u*.33, t*.4, .16*(1-(t*.36)**2)+.05) for u in np.linspace(-1, 1, 8)] for t in np.linspace(-1, 1, 14)]), "cream", .05)
    for s in (-1, 1):
        for yy in (.56, .7, .84):
            for x in (-.15, 0, .15):
                m.ball(x*(1-.3*(yy > .8)), s*yy, .16*(1-(yy/1.1)**2)+.035, (.026, .026, .01), T("#B87848"))
    for yy in (-.18, 0, .18):
        for x in (-.16, 0, .16):
            m.ball(x, yy, .235, (.026, .026, .01), T("#B87848"))


@emoji("🩼")
def crutch(c):
    m = Gear(c, -0.03, -0.03, 0, (0, -14, -40), 0.979)
    m.rod((0, -1.02, 0), (0, -.3, 0), .055, "steel"); m.lathe([(.1, -1.14), (.11, -1.1), (.07, -.96)], "dark", bevel=.02)
    for s in (-1, 1):
        m.tube([(0, -.36, 0), (s*.08, -.24, 0), (s*.2, .04, 0), (s*.24, .3, 0), (s*.24, .94, 0)], .05, "steel")
    m.lathe([(.075, -.22), (.075, .22)], "red", (0, .28, 0), (0, 0, 90), bevel=.02)
    m.carve("red", front=blob((-.38, .9), (0, .94), (.38, .9), (.42, 1.02), (.3, 1.12), (0, 1.08), (-.3, 1.12), (-.42, 1.02)), depth=.26, r=.08)
    for y in (-.86, -.76, -.66, -.56):
        m.ball(0, y, .05, (.02, .02, .012), "dark")


@emoji("🩺")
def stethoscope(c):
    m = Gear(c, 0, 0, 0, (0, -8, 0), 1)
    k = "blue"
    for s in (-1, 1):
        m.tube(spline([(-.42+s*.2, .9, .1), (-.42+s*.38, .78, 0), (-.42+s*.38, .4, 0), (-.42+s*.12, -.02, 0), (-.42, -.16, 0)]), .045, "steel")
        m.ball(-.42+s*.16, .92, .12, (.09, .07, .07), "dark")
    m.tube(spline([(-.42, -.1, 0), (-.42, -.4, 0), (-.28, -.8, 0), (.06, -.86, 0), (.2, -.5, 0), (.22, .1, 0), (.34, .5, 0), (.62, .54, 0), (.74, .2, 0), (.7, -.1, 0)]), .062, k)
    for s in (-1, 1):
        m.tube(spline([(-.42+s*.26, .2, 0), (-.42+s*.1, -.04, 0), (-.42, -.2, 0)]), .062, k)
    m.lathe([(.26, -.08), (.27, 0), (.2, .06), (.02, .07)], "steel", (.68, -.34, 0), (90, 0, 0), bevel=.02)
    m.lathe([(.19, .05), (.18, .08), (.02, .085)], "white", (.68, -.34, 0), (90, 0, 0), bevel=.01)


@emoji("🩻")
def x_ray(c):
    bone = "#D6F0FF"
    marks = [(blob((-.3, .8), (.3, .8), (.44, .56), (.78, .4), (.74, -.2), (.6, -.8), (-.6, -.8), (-.74, -.2), (-.78, .4), (-.44, .56)), "#2E5E9A")]
    marks.append((union(*[rbox(-.07, y-.055, .07, y+.055, .03) for y in np.linspace(.7, -.7, 11)]), bone))
    for i, y in enumerate((.42, .24, .06, -.12, -.3)):
        w = (.4, .5, .54, .52, .44)[i]
        for k in (-1, 1):
            marks.append((stroke(spline([(k*.08, y+.02), (k*w*.7, y+.06), (k*w, y-.1), (k*w*.8, y-.24), (k*.3, y-.24)][:5 if i < 4 else 4]), .06), bone))
    for k in (-1, 1):
        marks.append((stroke(spline([(k*.08, .56), (k*.36, .64), (k*.62, .58)]), .075), bone))
    marks.append((heart(.12, -.04, .13), "#EC4632"))
    m = photo(c, marks, sky="#1E3560")


# ---------------------------------------------------------------- household

@emoji("🚪")
def door(c):
    m = Gear(c, 0, 0, 0, (4, -22, 0), 1)
    k = T("#A8623A")
    m.box(0, 0, -.06, 1.14, 1.88, .14, T("#7E4526"), .03)
    m.box(0, -.02, .04, .96, 1.76, .14, k, .02)
    for y, h in ((.44, .62), (-.44, .62)):
        for x in (-.22, .22):
            m.box(x, y, .11, .32, h, .06, T("#8E4F2C"), .02); m.box(x, y, .125, .22, h-.1, .06, k, .025)
    m.ball(.38, -.02, .2, .085, "gold"); m.rod((.38, -.02, .08), (.38, -.02, .14), .09, "gold")


@emoji("🛗")
def elevator(c):
    m = Gear(c, 0, 0, 0, (-7, 9, 0), 1)
    m.slab(rbox(-.88, -.88, .88, .88, .24), .22, T("#5B8FE0"), bevel=.075)
    w = "white"
    m.slab(rbox(-.68, -.7, .68, .36, .1).difference(rbox(-.58, -.6, .58, .26, .05)), .07, w, z=.13, bevel=.03)
    for x in (-.34, 0, .34):
        m.slab(union(ell(x, .1, .085), rbox(x-.12, -.24, x+.12, -.01, .06), rbox(x-.085, -.5, x-.008, -.16, .03), rbox(x+.008, -.5, x+.085, -.16, .03)), .06, w, z=.13, bevel=.025)
    for x, s in ((-.2, 1), (.2, -1)):
        m.slab(affinity.translate(affinity.scale(poly((0, .15), (.15, -.02), (.06, -.02), (.06, -.15), (-.06, -.15), (-.06, -.02), (-.15, -.02), r=.012), 1, s, origin=(0, 0)), x, .58), .06, w, z=.13, bevel=.025)


@emoji("🪞")
def mirror(c):
    m = Gear(c, 0, 0, 0, (4, -20, 0), 1)
    g = blob((0, .94), (.2, .82), (.44, .74), (.5, .5), (.6, .26), (.62, 0), (.6, -.26), (.5, -.5), (.44, -.74), (.2, -.82), (0, -.94), (-.2, -.82), (-.44, -.74), (-.5, -.5), (-.6, -.26), (-.62, 0), (-.6, .26), (-.5, .5), (-.44, .74), (-.2, .82))
    m.slab(g.difference(g.buffer(-.12)), .2, "gold", bevel=.07)
    q = g.buffer(-.08)
    ob = m.slab(q, .08, T("#BFE4F8"), z=-.03, bevel=.01)
    m.print(ob, [(union(poly((-1, -.5), (1, .9), (1, .6), (-1, -.8)), poly((-1, -.9), (1, .5), (1, .4), (-1, -1.0))).intersection(q), "#F2FAFF")])


@emoji("🪟")
def window(c):
    m = Gear(c, 0, 0, 0, (4, -20, 0), 1)
    k = T("#B8703C")
    m.slab(rbox(-.7, -.8, .7, .92, .03).difference(rbox(-.54, -.66, .54, .76, .01)), .2, k, bevel=.04)
    for y0, y1, z in ((.04, .76, -.04), (-.66, .1, .04)):
        ob = m.box(0, (y0+y1)/2, z-.02, 1.06, y1-y0, .03, T("#BDE4FA"), .005)
        h = (y1-y0)/2
        m.print(ob, [(union(poly((-.53, -h*.5), (.2, h), (-.1, h), (-.53, .0)), poly((-.3, -h), (.53, h*.3), (.53, .05), (-.12, -h))), "#EEF9FF")])
        m.slab(rbox(-.55, y0, .55, y1, .02).difference(rbox(-.45, y0+.09, .45, y1-.09, .01)), .09, "crust", z=z, bevel=.025)
    m.box(0, -.86, .08, 1.6, .12, .34, k, .03)
    m.box(0, .07, .11, .16, .06, .06, "gold", .015)


@emoji("🛏️")
def bed(c):
    m = Gear(c, 0, .02, 0, (22, -30, 0), .94)
    k = T("#B06A38")
    m.box(-.86, .06, 0, .13, 1.16, 1.02, k, .06); m.box(.86, -.26, 0, .13, .54, 1.02, k, .06)
    m.box(0, -.28, 0, 1.7, .2, .96, k, .03)
    m.box(0, -.08, 0, 1.62, .26, .9, "white", .07)
    m.box(.24, -.05, 0, 1.12, .3, .95, "blue", .08)
    m.box(-.34, .02, 0, .24, .2, .955, T("#DCEBFF"), .06)
    m.ball(-.62, .16, 0, (.2, .13, .36), "white")


@emoji("🛋️")
def couch_and_lamp(c):
    m = Gear(c, -.12, -.2, 0, (14, -16, 0), .94)
    k = "blue"
    m.box(0, .1, -.24, 1.5, .8, .24, k, .1)
    for x in (-.35, .35):
        m.box(x, -.2, .1, .68, .24, .62, k, .09); m.box(x, .16, -.08, .66, .5, .16, k, .07)
    m.box(0, -.4, .04, 1.56, .22, .66, k, .05)
    for x in (-.82, .82):
        m.box(x, -.16, .04, .22, .56, .74, k, .1)
    for x in (-.76, .76):
        m.rod((x, -.5, .3), (x, -.64, .3), .05, "hair")
    g = Gear(c, .74, -.1, -.5, (12, -16, 0), 1)
    g.tube(spline([(.12, -.72, 0), (.14, .2, 0), (.06, .78, 0), (-.1, .9, 0), (-.24, .82, 0)]), .03, "steel")
    g.lathe([(.2, -.78), (.18, -.72), (.03, -.7)], "steel", (.12, 0, 0), bevel=.01)
    g.lathe([(.28, .5), (.14, .82), (.02, .84)], "sun", (-.24, 0, 0), bevel=.015)


@emoji("🪑")
def chair(c):
    m = Gear(c, 0, -0.04, 0, (18, -32, 0), 0.95)
    k = T("#B8703C")
    for x in (-.36, .36):
        m.box(x, .06, -.36, .11, 1.84, .11, k, .03); m.box(x, -.54, .36, .11, .72, .11, k, .03)
        m.box(x, -.56, 0, .06, .07, .66, k, .015)
    for y, h in ((.84, .2), (.54, .13), (.26, .13)):
        m.box(0, y, -.36, .7, h, .07, k, .025)
    m.box(0, -.16, .02, .92, .12, .92, k, .04); m.box(0, -.09, .02, .74, .08, .74, "red", .035)
    m.box(0, -.62, .36, .66, .07, .06, k, .015)


@emoji("🚽")
def toilet(c):
    m = Gear(c, 0, -0.04, 0, (16, -50, 0), 0.931)
    k = shiny(tint("#E2E8F6"), .7)
    m.box(0, .34, -.56, .84, .9, .34, k, .07); m.box(0, .82, -.56, .92, .12, .42, k, .04)
    m.lathe([(.05, 0), (.04, .05), (.01, .06)], "steel", (-.2, .6, -.39), (90, 0, 0), bevel=.01)
    bowl = lambda r: blob((0, .82*r), (.4*r, .56*r), (.46*r, .1*r), (.36*r, -.36*r), (0, -.42*r), (-.36*r, -.36*r), (-.46*r, .1*r), (-.4*r, .56*r))

    def f(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        k_ = np.interp(y, [-.96, -.88, -.6, -.3, -.1], [.62, .56, .5, .86, 1.0])
        g = np.sqrt((x/.46)**2+((z-.18)/.62)**2)
        d = (g-k_)*.46
        d = smax(smax(d, y+.1, .04), -.96-y, .02)
        return smax(d, -ellipsoid(P, (0, -.04, .22), (.34, .3, .46)), .03)*.8
    m.clay(f, (-.55, -1.02, -.6), (.55, -.0, .95), k)
    m.ball(0, -.2, .22, (.3, .03, .4), "water")
    seat = ell(0, 0, .49, .62).difference(ell(0, .02, .3, .4))
    m.slab(seat, .08, k, loc=(0, -.06, .18), rot=(-90, 0, 0), bevel=.035)
    m.slab(ell(0, .0, .48, .6), .07, k, loc=(0, .5, -.3), rot=(-8, 0, 0), bevel=.03)


@emoji("🪠")
def plunger(c):
    m = Gear(c, .02, .03, 0, (14, -10, -40), .97)
    m.lathe([(.075, -.42), (.07, .9), (.09, 1.0), (.07, 1.12), (.02, 1.14)], "crust", bevel=.01, smooth=60)
    m.lathe([(.4, -1.04), (.46, -1.0), (.44, -.86), (.36, -.7), (.2, -.6), (.17, -.54), (.18, -.46), (.13, -.36), (.02, -.36)], "red", bevel=.015, smooth=70)
    m.ring(0, -.62, 0, .22, .04, "red")


@emoji("🚿")
def shower(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0), 1)
    a, b = np.array((.62, .62, -.1)), np.array((.1, .16, .14))
    m.tube(spline([(.96, .9, -.2), (.86, .86, -.18), (.62, .62, -.1)]), .09, "steel")
    m.turned(a, b, [(.1, 0), (.14, .1), (.36, .5), (.44, .6), (.44, .7), (.4, .72), (.02, .72)], "steel", bevel=.015, smooth=50)
    d = (b-a)/np.linalg.norm(b-a)
    e = Vector((0, 1, 0)).rotation_difference(Vector(d))
    for r, n in ((.12, 3), (.3, 8)):
        for i in range(n):
            t = 2*math.pi*i/n+.3
            q = np.array(Vector(a+d*.74)+e@Vector((r*math.cos(t), 0, r*math.sin(t))))
            m.ball(*q, .035, T(DARK))
    n = np.array((-d[1], d[0], 0))/np.hypot(d[0], d[1])
    for i, u in enumerate(np.linspace(-1, 1, 6)):              # jets fanning out of the rose, broken into dashes
        p0, e_ = a+d*.8+n*u*.32, d+n*u*.16
        for t0, t1 in ((.04, .3), (.4, .72), (.82, 1.2))[:3] if i % 2 else ((.0, .16), (.26, .56), (.66, 1.0)):
            q0, q1 = p0+e_*t0, p0+e_*t1
            if min(q1[0], q1[1]) > -.95:
                m.tube([q0, q1], .034, "water")


@emoji("🛁")
def bathtub(c):
    m = Gear(c, 0, -.08, 0, (20, -18, 0), .94)
    china = shiny(tint("#E2E8F6"), .7)

    def f(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        k = np.interp(y, [-.7, -.6, -.3, .12], [.5, .72, .92, 1.0])
        g = (np.abs(x/.9)**2.6+np.abs(z/.5)**2.6)**(1/2.6)
        d = (g-k)*.5
        d = smax(smax(d, y-.12, .03), -.68-y, .04)
        return smax(d, -smax((g-k+.13)*.5, -.5-y, .04), .02)*.8
    m.clay(f, (-1, -.75, -.6), (1, .2, .6), china, .022)
    a = np.linspace(0, 2*math.pi, 90, endpoint=False)
    se = lambda t, w, h: (np.sign(np.cos(t))*np.abs(np.cos(t))**(2/2.6)*w, .12, np.sign(np.sin(t))*np.abs(np.sin(t))**(2/2.6)*h)
    m.tube([se(t, .89, .49) for t in a], .06, china, True)
    m.slab(Polygon([(se(t, .84, .45)[0], se(t, .84, .45)[2]) for t in a]), .06, "water", loc=(0, .02, 0), rot=(-90, 0, 0), bevel=.01)
    rng = np.random.default_rng(5)
    for i in range(26):
        x, z = rng.uniform(-.74, .5), rng.uniform(-.3, .32)
        m.ball(x, .1+.2*rng.random()*(1-abs(x)), z, rng.uniform(.08, .15), T("#E4F2FE") if i % 3 else "white")
    for x in (-.6, .6):
        for z in (-.3, .3):
            m.tube(spline([(x, -.56, z), (x*1.14, -.7, z*1.1), (x*1.1, -.84, z*1.2)]), .07, "gold")
    m.tube(spline([(.74, .1, -.42), (.74, .66, -.42), (.6, .84, -.36), (.42, .74, -.28)]), .05, "gold"); m.lathe([(.05, .12), (.15, .0), (.02, .0)][::-1], "gold", (.4, .6, -.26), bevel=.01)


@emoji("🪤")
def mouse_trap(c):
    m = Gear(c, 0, -.08, 0, (34, -30, 0), 1)
    m.box(0, -.4, 0, 1.76, .14, 1.04, "crust", .04)
    for z in (-.36, .36):
        m.tube([(-.1, -.28, z*1.0), (.72, -.28, z)], .035, "steel")
    m.tube([(.72, -.28, -.36), (.72, -.28, .36)], .035, "steel")
    m.coil((-.08, -.26, -.4), (-.08, -.26, .4), .085, .035, "steel", 9)
    m.box(-.5, -.3, 0, .36, .04, .34, "steel", .012)
    m.tube([(-.84, -.3, .16), (.2, -.2, .16)], .022, "steel")
    q = Gear(c, 0, -.08, 0, (34, -30, 0), 1)
    g = poly((-.3, 0), (.3, .0), (.3, .36), (-.3, .1), r=.02)
    ob = q.slab(g, .34, "cheese", loc=(-.5, -.27, 0), bevel=.03)
    q.print(ob, [(union(ell(.16, .2, .055), ell(-.06, .1, .04), ell(.2, .06, .035)), "#D08A1C")])


@emoji("🪒")
def razor(c):
    m = Gear(c, .0, .0, 0, (0, -16, -42), 1.04)
    m.lathe([(.08, -1.1), (.13, -1.04), (.15, -.7), (.11, -.3), (.12, 0), (.08, .22)], "orange", bevel=.02, smooth=60)
    for y in np.linspace(-.84, -.4, 5):
        m.ring(0, y, 0, .135, .02, T("#C85A14"))
    m.tube(spline([(0, .16, 0), (0, .4, .02), (0, .58, .08)]), .07, "steel")
    m.box(0, .74, .06, 1.04, .34, .16, "steel", .06, (-14, 0, 0))
    for y in (.66, .74, .82):
        m.box(0, y, .15+(y-.74)*-.25+.02, .9, .03, .04, T(DARK), .008)
    m.box(0, .9, .1, .94, .06, .1, "blue", .02)


@emoji("🧴")
def lotion_bottle(c):
    m = Gear(c, 0, -.04, 0, (10, -16, 0), 1)
    m.carve("pink", front=blob((-.46, .24), (-.3, .4), (0, .44), (.3, .4), (.46, .24), (.52, -.3), (.44, -.86), (0, -.92), (-.44, -.86), (-.52, -.3)), side=rbox(-.3, -.92, .3, .44, .16), r=.12)
    m.lathe([(.17, .4), (.17, .56), (.1, .6), (.06, .62), (.06, .74)], "white", bevel=.015)
    m.box(-.1, .8, 0, .44, .14, .22, "white", .05); m.tube([(-.28, .82, 0), (-.44, .8, 0), (-.5, .72, 0)], .05, "white")
    ob = m.slab(ell(0, -.26, .33, .4), .05, "white", z=.3, bevel=.015)
    m.print(ob, [(blob((0, -.02), (.12, -.14), (.1, -.32), (0, -.42), (-.1, -.32), (-.12, -.14)), "#5FB868"), (union(rbox(-.16, -.54, .16, -.5, .02)), "#F47E94")])


@emoji("🧷")
def safety_pin(c):
    m = Gear(c, 0, 0, 0, (0, -14, -40), 1.04)
    p = [(-.22, .66), (-.22, -.6)] + [tuple(q) for q in arc(0, -.74, .24, .24, 180, 360, 14)]
    m.tube([(a, b, 0) for a, b in [(-.2, .7), (-.2, -.74)] + [tuple(q) for q in arc(0, -.76, .2, .22, 180, 470, 26)] + [(-.02, -.5), (.1, .0), (.2, .66)]], .055, "steel")
    m.carve("blue", front=blob((-.34, .52), (-.32, .9), (0, 1.1), (.32, .9), (.34, .5), (.14, .58), (0, .74), (-.14, .58)), depth=.28, r=.08)


@emoji("🧹")
def broom(c):
    m = Gear(c, .06, .05, 0, (0, -14, -40), .94)
    m.rod((0, -.3, 0), (0, 1.16, 0), .06, WOODEN); m.ball(0, 1.16, 0, .06, WOODEN)
    a = np.linspace(0, 2*math.pi, 120, endpoint=False)
    w = 1+.05*np.abs(np.sin(a*12))
    m.loft([np.c_[rx*w*np.sin(a), np.full(120, y)-.03*(y < -1)*np.abs(np.sin(a*12)), rx*.5*w*np.cos(a)] for rx, y in ((.09, -.14), (.17, -.24), (.24, -.42), (.36, -.76), (.5, -1.1), (.44, -1.12))], "cream", sharp=70)
    for y, r in ((-.3, .2), (-.42, .25), (-.54, .29)):
        m.tube([(r*math.sin(t), y, r*.52*math.cos(t)) for t in np.linspace(0, 2*math.pi, 40, endpoint=False)], .028, "red", True)


@emoji("🧺")
def basket(c):
    m = Gear(c, 0, -.14, 0, (24, -12, 0), .98)
    k = "crust"
    rad = lambda y: np.interp(y, [-.62, .3], [.6, .84])
    n = 22
    for j, y in enumerate(np.linspace(-.6, .22, 7)):
        t = np.linspace(0, 2*math.pi, 132, endpoint=False)
        r = rad(y)+.03*np.sign(np.sin(t*n/2+math.pi*j))*np.abs(np.sin(t*n/2))**.5
        m.tube(np.c_[r*np.sin(t), np.full(132, y), r*.82*np.cos(t)], .066, k, True)
    m.lathe([(.5, -.68), (.78, .2), (.02, .1)], "hair", scale=(1, 1, .82), bevel=0)
    m.rope([(.87*math.sin(t), .3, .72*math.cos(t)) for t in np.linspace(0, 2*math.pi, 120)], .075, k, 22)
    for s in (-1, 1):
        m.rope([(s*(.86+.06*math.sin(t)), .3+.44*math.sin(t), .36*math.cos(t)) for t in np.linspace(0, math.pi, 40)], .06, k, 8)

    def f(P):
        d = 9*np.ones(P.shape[:-1])
        for x, y, z, r in ((-.4, .34, .1, .3), (.02, .42, -.1, .34), (.42, .34, .1, .3), (.0, .32, .3, .3)):
            d = smin(d, ellipsoid(P, (x, y, z), (r*1.2, r*.8, r)), .05)
        return d + .02*np.sin(P[..., 0]*13+P[..., 1]*8)*np.sin(P[..., 2]*11+P[..., 1]*9)
    m.clay(f, (-.85, .0, -.5), (.85, .85, .7), "white", .026)


@emoji("🧻")
def toilet_paper(c):
    m = Gear(c, 0, .04, 0, (28, -20, 0), 1)
    m.lathe([(.72, -.66), (.74, -.64), (.74, .6), (.72, .62), (.26, .62), (.25, .3), (.02, .28)], "white", bevel=.01, n=96)
    m.lathe([(.27, .3), (.27, .64), (.23, .64), (.22, .34), (.02, .32)], "crust", bevel=.005)
    for r in (.4, .52, .63):
        m.ring(0, .618, 0, r, .008, "steel")
    q = np.linspace(-.5, .9, 24)
    P = [[(.755*math.sin(t) if t < .6 else .755*math.sin(.6)+(t-.6)*.62, y-(0 if t < .6 else .0), .755*math.cos(t) if t < .6 else .755*math.cos(.6)+(t-.6)*-.1) for t in q] for y in np.linspace(-.64, .6, 6)]
    m.surface(np.array(P)*(1, 1, 1), "white", .025)
    x0 = .755*math.sin(.6)
    for y in np.linspace(-.6, .56, 9):
        m.ball(x0+.02, y, .755*math.cos(.6)+.018, (.012, .03, .01), "steel")


@emoji("🪣")
def bucket(c):
    m = Gear(c, 0, -.04, 0, (22, -14, 0), 1)
    m.lathe([(.52, -.86), (.54, -.84), (.74, .5), (.8, .52), (.8, .6), (.72, .6), (.52, -.7), (.02, -.72)], "blue", bevel=.012, smooth=40, n=96)
    m.lathe([(.69, .3), (.02, .3)], "water", bevel=0, n=96)
    m.ring(0, .57, 0, .77, .045, "blue")
    m.tube([(.78*math.cos(t), .5-.62*math.sin(t)*.7, .78*math.sin(t)*1.06) for t in np.linspace(0, math.pi, 40)], .032, "steel")
    m.lathe([(.07, -.16), (.075, .16)], "red", (0, .5-.434, .83), (0, 0, 90), bevel=.02)
    for s in (-1, 1):
        m.ball(s*.78, .5, 0, .08, "steel")


@emoji("🧼")
def soap(c):
    m = Gear(c, 0, -.12, 0, (28, -18, 6), 1)
    m.box(0, -.16, 0, 1.68, .46, 1.0, "pink", .2)
    ob = m.slab(rbox(-.52, -.22, .52, .22, .2).difference(rbox(-.45, -.15, .45, .15, .14)), .05, "pink", loc=(0, .07, 0), rot=(-90, 0, 0), bevel=.02)
    m.slab(text("SOAP", 0, 0, .17, .66), .04, "pink", loc=(0, .075, 0), rot=(-90, 0, 0), bevel=.012)
    g = Gear(c, 0, 0, .5)
    for x, y, r in ((-.5, .44, .24), (-.16, .66, .2), (.12, .5, .13), (.6, .34, .18), (.42, .7, .12), (-.72, .1, .13), (.78, -.02, .1), (-.06, -.5, .1), (.2, -.62, .14)):
        g.ball(x, y, 0, r, glass("#BFE2FA", .3)); g.ball(x-r*.4, y+r*.42, r*.7, (r*.16, r*.12, r*.08), "white")


@emoji("🫧")
def bubbles(c):
    m = Gear(c)
    y, x = np.mgrid[1:-1:300j, -1:1:300j]
    r = np.hypot(x, y)
    a = np.degrees(np.arctan2(y, x))
    out = np.zeros((300, 300, 4))
    cols = [(30, "#FFB4DC"), (100, "#FFFFFF"), (150, "#BFE8FF"), (215, "#C8B4FF"), (290, "#8FE8E0"), (340, "#FFE8A8")]
    w = np.stack([np.exp(-(((a-t+180) % 360-180)/40)**2) for t, _ in cols], -1)
    w /= w.sum(-1, keepdims=True)
    out[..., :3] = (w[..., None]*np.array([rgba(k)[:3] for _, k in cols], float)).sum(-2)
    out[..., 3] = 255*np.clip((r-.45)/.5, 0, 1)**1.3*.95
    out[..., 3][r > 1] = 0
    for x0, y0, q in ((-.28, .2, .62), (.56, -.52, .38), (.6, .66, .24)):
        m.ball(x0, y0, 0, q, glass("#C6E2FA", .16))
        ob = m.slab(ell(x0, y0, q*.985).difference(ell(x0, y0, q*.86)), .02, T("#B8D4F8"), z=q*.2, bevel=.005)
        m.print(ob, [(out.astype(np.uint8), (x0-q, y0-q, x0+q, y0+q))])
        m.slab(affinity.translate(affinity.scale(stroke(arc(0, 0, .62, .62, 112, 160), .13), q, q, origin=(0, 0)), x0, y0), .04, "white", z=q*.8, bevel=.015)
        m.ball(x0+q*.5, y0-q*.45, q*.7, (q*.09, q*.07, q*.05), "white")


@emoji("🪥")
def toothbrush(c):
    m = Gear(c, .0, -.02, 0, (0, -44, -42), 1.04)
    g = blob((-.09, -1.1), (.09, -1.1), (.13, -.6), (.1, -.1), (.055, .3), (.1, .56), (.12, .9), (0, 1.12), (-.12, .9), (-.1, .56), (-.055, .3), (-.1, -.1), (-.13, -.6))
    m.slab(g, .16, "blue", bevel=.065)
    m.slab(pill(0, -.62, .07, .36), .06, "white", z=.07, bevel=.02)
    for i, y in enumerate(np.linspace(.58, 1.0, 5)):
        for x in (-.055, .055):
            m.box(x, y, .22, .09, .085, .34, ("white", "red", "white", "red", "white")[i], .02)


@emoji("🧽")
def sponge(c):
    m = Gear(c, 0, 0, 0, (30, -26, 6), 1)
    rng = np.random.default_rng(6)
    top = blob((-.86, .3), (-.4, .42), (0, .34), (.4, .42), (.86, .3), (.9, -.2), (.6, -.42), (0, -.34), (-.6, -.42), (-.9, -.2))
    holes = []
    for _ in range(46):
        f = rng.integers(0, 3)
        x = rng.uniform(-.8, .8)
        r = rng.uniform(.035, .075)
        holes.append(((x, .28, rng.uniform(-.34, .34)), (r, r, r)) if f else ((x, rng.uniform(-.2, .2), .37), (r, r, r)))
    m.carve("sun", front=rbox(-.95, -.1, .95, .28, .08), top=top, r=.07, holes=holes, step=.018)
    m.carve("green", front=rbox(-.95, -.28, .95, -.08, .05), top=top, r=.05)


@emoji("🧯")
def fire_extinguisher(c):
    m = Gear(c, .06, -.04, 0, (10, -16, 0), 1)
    m.lathe([(.38, -.92), (.42, -.88), (.42, .22), (.34, .42), (.16, .52), (.12, .62), (.02, .63)], "red", bevel=.015, smooth=60)
    m.lathe([(.15, .56), (.15, .68)], "steel", bevel=.02)
    m.box(-.02, .72, 0, .24, .16, .2, T(DARK), .04)
    m.slab(poly((-.06, .78), (.5, .94), (.52, .86), (.04, .68), r=.02), .14, T(DARK), bevel=.04); m.slab(poly((.0, .7), (.48, .64), (.46, .56), (.0, .6), r=.02), .14, T(DARK), bevel=.04)
    m.tube(spline([(-.1, .74, .04), (-.42, .72, .06), (-.62, .4, .08), (-.62, -.2, .1), (-.6, -.4, .1)]), .06, T(DARK))
    m.lathe([(.06, 0), (.12, -.34), (.02, -.3)][::-1], T(DARK), (-.6, -.36, .1), bevel=.015)
    m.lathe([(.09, 0), (.09, .04), (.02, .045)], "white", (.02, .73, .1), (90, 0, 0), bevel=.01)
    ob = m.lathe([(.424, -.6), (.43, -.59), (.43, .11), (.424, .12)], "white", bevel=0)
    fl = blob((0, .02), (.1, -.12), (.17, -.3), (.1, -.46), (-.1, -.46), (-.17, -.3), (-.08, -.2), (-.06, -.08))
    m.print(ob, [(fl, "#EC4632"), (affinity.scale(fl, .55, .55, origin=(0, -.44)), "#FFB42C")])


@emoji("🛒")
def shopping_cart(c):
    m = Gear(c, 0, .04, 0, (14, -26, 0), .94)
    k, w = "steel", .026
    x0, x1 = -.56, .84
    corner = lambda t, s, z: np.array(((x0+.1*(1-t))*(1-s)+(x1-.14*(1-t))*s, -.18+.74*t+(.0 if s < 1 else 0), z*(.32+.12*t)))
    for z in (-1, 1):
        for t in np.linspace(0, 1, 6):
            m.rod(corner(t, 0, z), corner(t, 1, z), w if t not in (0, 1) else .042, k, n=12)
        for s in np.linspace(0, 1, 9):
            m.rod(corner(0, s, z), corner(1, s, z), w if s not in (0, 1) else .042, k, n=12)
    for s in (0, 1):
        for t in np.linspace(0, 1, 6):
            m.rod(corner(t, s, -1), corner(t, s, 1), w if t not in (0, 1) else .042, k, n=12)
        for q in (-.4, .4):
            m.rod(corner(0, s, q), corner(1, s, q), w, k, n=12)
    for s in np.linspace(0, 1, 7):
        m.rod(corner(0, s, -1), corner(0, s, 1), w, k, n=12)
    for z in (-1, 1):
        p = [tuple(corner(1, 0, z)), (-.82, .72, z*.42)]
        m.tube(p, .042, k)
        m.tube([(-.42, -.18, z*.3), (-.56, -.62, z*.34), (.66, -.62, z*.34)], .042, k)
        m.tube([(.62, -.18, z*.3), (.66, -.62, z*.34)], .042, k)
        for x in (-.5, .6):
            m.lathe([(.12, -.045), (.13, 0), (.12, .045)], T(DARK), (x, -.8, z*.34), (90, 0, 0), bevel=.015); m.lathe([(.05, -.05), (.05, .05)], k, (x, -.8, z*.34), (90, 0, 0), bevel=.005)
    m.rod((-.82, .72, -.5), (-.82, .72, .5), .07, "red")


# ---------------------------------------------------------------- other objects

@emoji("🚬")
def cigarette(c):
    m = Gear(c, 0, -.44, 0, (8, -14, 0), 1)
    m.turned((-.94, -.1, 0), (.94, -.1, 0), [(.16, .24), (.16, 1.3)], "white", bevel=.005)
    m.turned((-.94, -.1, 0), (.94, -.1, 0), [(.164, 1.28), (.164, 1.86), (.02, 1.87)], "orange", bevel=.02)
    m.turned((-.94, -.1, 0), (.94, -.1, 0), [(.168, 1.26), (.168, 1.31)], "gold", bevel=.005)
    m.turned((-.94, -.1, 0), (.94, -.1, 0), [(.15, .16), (.166, .2), (.16, .26)], "red", bevel=.005)
    m.turned((-.94, -.1, 0), (.94, -.1, 0), [(.02, .0), (.1, .02), (.15, .1), (.15, .18)], T("#8088A0"), bevel=.01)
    for p, w in (([(-.82, .14), (-.98+.1, .44), (-.6, .72), (-.78, 1.04), (-.56, 1.32)], .1), ([(-.62, .18), (-.4, .5), (-.56, .8), (-.3, 1.06)], .075)):
        q = spline(p)
        m.tube([(a, b, 0) for a, b in q], list(w*np.sin(np.linspace(.2, math.pi-.1, len(q)))+.004), "lavender")


@emoji("⚰️")
def coffin(c):
    m = Gear(c, 0, 0, 0, (10, -26, 34), 1.0)
    g = poly((-.28, .96), (.28, .96), (.5, .44), (.3, -.96), (-.3, -.96), (-.5, .44), r=.02)
    k = T("#9A5630")
    m.slab(g, .4, k, z=-.12, bevel=.03)
    m.slab(g.buffer(.05, join_style=2), .1, k, z=.12, bevel=.035)
    m.slab(g.buffer(-.08).difference(g.buffer(-.12)), .03, "gold", z=.17, bevel=.01)
    m.slab(union(rbox(-.05, -.36, .05, .56, .015), rbox(-.2, .2, .2, .3, .015)), .06, "gold", z=.18, bevel=.02)
    for y in (.1, -.5):
        m.tube([(.42-.09*(y < 0), y+.14, -.1), (.52-.09*(y < 0), y+.12, -.06), (.5-.09*(y < 0), y-.12, -.06), (.4-.09*(y < 0), y-.14, -.1)], .03, "gold")


@emoji("🪦")
def headstone(c):
    m = Gear(c, 0, -.04, 0, (12, -20, 0), 1)
    k = T("#A2ACC8")
    m.box(0, -.8, .04, 1.5, .22, .62, k, .04)
    ob = m.slab(union(rbox(-.56, -.72, .56, .4, .02), ell(0, .38, .56, .54)), .32, k, bevel=.05)
    m.slab(text("RIP", 0, .2, .32, .72), .05, T("#6A7598"), z=.16, bevel=.015)
    m.slab(union(rbox(-.36, -.1, .36, -.03, .02), rbox(-.26, -.26, .26, -.19, .02)), .04, T("#6A7598"), z=.16, bevel=.012)
    for x, h in ((-.6, .26), (-.48, .36), (-.36, .22), (.42, .24), (.54, .34), (.66, .22)):
        for s in (-1, 0, 1):
            m.rod((x, -.72, .28), (x+s*.07, -.72+h, .3), .03, "green", .004, n=10, bevel=0)


@emoji("⚱️")
def funeral_urn(c):
    m = Gear(c, 0, -.02, 0, (12, 0, 0), 1)
    p = spline([(.26, -.84), (.24, -.74), (.42, -.4), (.54, .06), (.46, .38), (.3, .52)])
    m.lathe([(.32, -.94), (.32, -.86)]+[tuple(q) for q in p]+[(.02, .54)], "gold", bevel=.01, smooth=50, n=96)
    m.lathe([(.36, .52), (.38, .56), (.36, .62), (.22, .74), (.08, .78), (.07, .82)], "gold", bevel=.015, smooth=50)
    m.ball(0, .88, 0, .09, "gold")
    m.lathe([(.545, .0), (.556, .02), (.55, .16), (.53, .18)], T("#B8641C"), bevel=.005, n=96)
    m.ring(0, .36, 0, .475, .025, "sun"); m.ring(0, -.3, 0, .455, .025, "sun")


@emoji("🧿")
def nazar(c):
    m = Gear(c, 0, 0, 0, (4, -14, 0), 1)
    m.lathe([(.82, -.14), (.9, -.08), (.91, 0), (.88, .1), (.6, .17), (.02, .19)], T("#3458D0"), rot=(90, 0, 0), bevel=.01, smooth=70, n=120)
    for r, z, k in ((.6, .16, "white"), (.4, .19, "water"), (.2, .22, "dark")):
        m.lathe([(r, 0), (r*.98, .035), (r*.6, .05), (.01, .055)], k, (0, 0, z), (90, 0, 0), bevel=.008, smooth=70, n=96)


@emoji("🪬")
def hamsa(c):
    m = Gear(c, 0, 0, 0, (4, -14, 0), 1)
    g = union(rbox(-.485, -.5, .485, .1, .1), blob((-.48, 0), (0, .02), (.48, 0), (.5, -.4), (.3, -.74), (0, -.9), (-.3, -.74), (-.5, -.4)), pill(0, .4, .135, .55), pill(-.345, .3, .135, .48), pill(.345, .3, .135, .48),
              *[stroke(spline([(k*.42, -.3), (k*.66, -.24), (k*.74, .0), (k*.84, .16)]), .22) for k in (-1, 1)]).buffer(.02).buffer(-.02)
    m.slab(g, .16, T("#3E62D8"), bevel=.06)
    m.slab(g.buffer(-.045).difference(g.buffer(-.075)), .03, "gold", z=.085, bevel=.01)
    eye = Polygon(np.r_[arc(0, -.5, .44, .42, 35, 145), arc(0, -.02, .44, .42, 215, 325)]).buffer(0).buffer(.02)
    m.slab(eye, .06, "white", z=.09, bevel=.02)
    for r, z, k in ((.17, .125, "water"), (.085, .145, "dark")):
        m.lathe([(r, 0), (r*.9, .03), (.01, .035)], k, (0, -.26, z), (90, 0, 0), bevel=.006)
    for x, y in ((0, .7), (-.345, .54), (.345, .54)):
        m.ball(x, y, .09, (.05, .05, .03), "gold")


@emoji("🗿")
def moai(c):
    m = Gear(c, -.04, 0, 0, (4, -34, 0), 1)

    def f(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        hw = np.interp(y, [-1, -.7, -.3, .3, .8, .96], [.5, .46, .55, .47, .42, .36])
        front = np.interp(y, [-1, -.8, -.62, -.5, .28, .36, .9], [.1, .16, .5, .5, .3, .54, .4])
        d = smax(np.abs(x)-hw, z-front, .24)
        d = smax(d, -.42-.1*np.clip(y, -1, 1)-z, .3)
        d = smax(smax(d, y-.95+.12*z, .2), -.94-y, .03)
        d = smax(d, -capsule3(P, (-.3, .2, .56), (-.2, .2, .56), .16, .14), .06)     # eye sockets under the brow
        d = smax(d, -capsule3(P, (.3, .2, .56), (.2, .2, .56), .16, .14), .06)
        nose = smin(capsule3(P, (0, .38, .46), (0, -.14, .66), .075, .12), ellipsoid(P, (0, -.17, .56), (.19, .09, .15)), .05)
        d = smin(d, nose, .05)
        lips = smin(ellipsoid(P, (0, -.38, .5), (.25, .055, .1)), ellipsoid(P, (0, -.5, .49), (.23, .06, .1)), .01)
        d = smin(d, lips, .03)
        for k in (-1, 1):
            d = smin(d, roundbox(P, (k*.5, .02, .0), (.07, .36, .12), .06), .03)
        return d
    m.clay(f, (-.7, -1, -.65), (.7, 1.02, .85), T("#98A2BE"), .02)


@emoji("🪧")
def placard(c):
    m = Gear(c, 0, 0, 0, (4, -16, 0), 1)
    m.box(0, -.12, -.08, .14, 1.8, .09, "crust", .025)
    m.slab(rbox(-.86, -.2, .86, .88, .06), .1, "white", bevel=.035)
    for y in (.72, -.06):
        m.ball(0, y, .05, (.04, .04, .02), "steel")


@emoji("🪪")
def identification_card(c):
    m = Gear(c, 0, 0, 0, (8, -20, 4), 1)
    ob = m.slab(rbox(-.94, -.62, .94, .62, .1), .08, "lavender", bevel=.028)
    ph = rbox(-.78, -.34, -.16, .34, .05)
    m.print(ob, [(rbox(-.94, .42, .94, .62, .001), "#5F86D8"), (ph, "#CFE6FA"), (Polygon(np.r_[arc(-.47, -.34, .27, .28, 0, 180)]), "#4FA55A"), (ell(-.47, .06, .16, .18), "#FFCF24"), (Polygon(np.r_[arc(-.47, .1, .18, .18, 0, 180)]), "#7E4A22"),
                 (rbox(0, .18, .74, .28, .04), "#3A4270"), (union(rbox(0, .02, .6, .08, .03), rbox(0, -.12, .7, -.06, .03), rbox(0, -.26, .44, -.2, .03)), "#7A86B8"), (stroke(spline([(-.76, -.5), (-.62, -.42), (-.56, -.52), (-.44, -.42), (-.36, -.52), (-.2, -.46)]), .03), "#3A4270")])
    m.slab(star(.64, -.42, .13, .09, 10, soft=.01), .04, "gold", z=.045, bevel=.012)
