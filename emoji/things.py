"""Sound, music, phones, tools, science, medicine, household and other objects."""
from emojikit import props
from emojikit.gear import *
from emojikit.gear import T
from emojikit.palette import LINES
from . import emoji

DARK = "#484C66"


def slash(c, z=1.3):
    """Red cancel bar from the upper left to the lower right."""
    Gear(c, 0, 0, z, (0, 0, -45)).slab(rbox(-1.12, -.085, 1.12, .085, .03), .12, "red", bevel=.04)


# ---------------------------------------------------------------- sound

def speaker(c, waves=0, x=0):
    m = Gear(c, -.2 if waves else -.08, -.06, 0, (0, 0, 0), .92 if waves else 1.04)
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
    m = Gear(c, .02, .02, 0, (0, -8, 40), 1)
    m.rod((-.1, .16, 0), (1.12, .16, 0), .045, "gold")
    horn_bell(m, (-.2, .16, 0), (-1.0, .16, .1), .05, .42)
    m.tube([(.6, .16, 0), (.72, .16, 0), (.86, .08, 0), (.86, -.12, 0), (.72, -.2, 0), (-.3, -.2, 0), (-.44, -.12, 0), (-.44, .06, 0), (-.34, .15, 0)], .045, "gold")
    m.lathe([(.05, 0), (.04, .06), (.1, .14), (.02, .13)], "steel", (1.1, .16, 0), (0, 0, -90), bevel=.01)
    for x in (.02, .22, .42):
        m.rod((x, -.32, .0), (x, .34, .0), .08, "gold"); m.rod((x, .34, 0), (x, .46, 0), .03, "steel"); m.ball(x, .48, 0, (.07, .03, .07), "white")


@emoji("🪊")
def trombone(c):
    m = Gear(c, .02, .0, 0, (0, -8, 38), .87)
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
    m = Gear(c, 0, -.16, 0, (22, 0, 0), .96)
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
    g = Gear(c, -.04, .04, 0, (24, 24, 0), 1)
    g.root.rotation_mode = "XYZ"
    g.root.rotation_euler = (R(-24), R(20), R(128))
    handset(g, "blue", 1.12)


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
