"""Flowers, trees, leaves and other plants."""
import math

import numpy as np
import shapely

from emojikit.kitchen import *
from emojikit.kitchen import _unit
from emojikit.palette import tint
from emojikit.props import Model
from emojikit.sculpt import capsule3, ellipsoid, smax, smin
from emojikit.shapes import *
from . import emoji
from .food import toadstool

R = math.radians


# ================================================================ flowers

@emoji("💐")
@placed(0, -0.04, 0.94)
def bouquet(c):
    m = Model(c, 0, 0, 0)
    tie = np.array([.5, -.56, 0])
    heads = [(-.62, .16, .1, 62, "#FFD02A", "r"), (-.42, .66, -.1, 30, "#F0467E", "r"), (.24, .7, -.05, -10, "#FFD02A", "r"),
             (.0, .1, .35, 24, "#FF7EB6", "r"), (.62, .3, .1, -34, "#A868E8", "r")]
    for x, y, z, a, *_ in heads:
        stem(m, [(x, y, z), tuple((np.array([x, y, z])+tie)/2 + (.02, -.06, 0)), tuple(tie)], .036, "#4FAE38")
    for q, col in (((-.86, -.24, 0), "#3E9A3A"), ((-.46, -.5, .1), "#4FAE38"), ((.92, .06, 0), "#3E9A3A"), ((.76, .72, -.2), "#4FAE38"), ((-.12, .98, -.3), "#3E9A3A"), ((-.94, .56, -.25), "#3E9A3A")):
        leaf(m, curve(tie+(-.05, .1, -.05), q, (0, .04, .06)), .13, col, "blade", vein="#2F8432")
    for x, y, z, a, col, _ in heads:
        petal = tint(col, "#F2A416", "#FFF08A", "#C27C10") if col == "#FFD02A" else rich(col)
        k = Model(c, x+.0, y, z, (34, 0, a), .62)
        bloom(k, .46, .72, petal, y=-.3, layers=((.24, 2, 1.06), (.55, 3, 1.0), (1, 4, .9)), span=130)
        calyx(k, (0, -.27, 0), k=5, l=.4, w=.11, mat="#4FAE38", droop=-.4, rise=-.1)
    for i, a in enumerate((118, 130, 142, 154, 166)):
        d = np.array([math.sin(R(a)), math.cos(R(a)), 0])
        sweep(m, [tie, tie+d*(.44-.03*abs(i-2))+(0, 0, .03*(-1)**i)], .034, tint("#5DB53A"), ends=(1, 0))
    ribbon = rich("#EE3340")
    m.ring(.52, -.58, 0, .13, .055, ribbon, (0, 0, 48))
    for a, l in ((200, .3), (75, .3)):
        d = np.array([math.sin(R(a)), math.cos(R(a)), 0])
        q = np.array([.53, -.58, .16])
        leaf(m, curve(q, q+d*l, (0, 0, .06)), .1, ribbon, "round", fold=.2)


def stamens(m, n, r, z, mat, dot, size=.045, start=.05, turn=0, bulge=.1):
    """Filaments with pollen tips, fanning out from the centre."""
    tips = []
    for i in range(n):
        a = R(turn + 360*i/n)
        k = r*(1 if i % 2 else .74)
        q = np.array([k*math.cos(a), k*math.sin(a), z])
        m.tube([tuple(p) for p in curve((start*math.cos(a), start*math.sin(a), z-.03), q, (0, 0, bulge), 8)], .014, mat)
        tips.append((q, size, None))
    many(m, tips, dot, 12)


@emoji("🌸")
def cherry_blossom(c):
    m = Model(c, 0, -.03, 0, (-8, 10, 0), 1.0)
    for i in range(5):
        a = R(90+72*i)
        d = np.array([math.cos(a), math.sin(a), 0])
        ob = lobed(m, d*.03+(0, 0, .02*(i % 2)), d*.97+(0, 0, .08+.02*(i % 2)), .39, rich("#FF94BE", .4), notch=.17, fold=.1, cup=.1)
        s = np.array([-d[1], d[0]])
        m.print(ob, [(stroke([d[:2]*.1+s*k*.02, d[:2]*(.42+.1*(k == 0))+s*k*.13], .05, .8), "#EE5A94") for k in (-1, 0, 1)])
    stamens(m, 10, .4, .2, "#D9346E", rich("#D9346E"), turn=36*.5+18)
    m.ball(0, 0, .06, (.15, .15, .1), rich("#FFCB2E"))


def blossom_outline(r, notch=.12):
    """Five-petalled cherry blossom outline."""
    out = []
    for i in range(5):
        p = blob((0, .02), (.34, .36), (.42, .7), (.2, .98), (0, .86), (-.2, .98), (-.42, .7), (-.34, .36))
        out.append(affinity.rotate(affinity.scale(p, r, r, origin=(0, 0)), 72*i, origin=(0, 0)))
    return union(*out, ell(0, 0, .5*r)).buffer(.02*r).buffer(-.02*r)


@emoji("💮")
def white_flower(c):
    from emojikit.lettering import text
    m = Model(c, 0, -.04, 0, (-7, 10, 0), 1.0)
    red = rich("#E8322E")
    g = blossom_outline(.96)
    m.slab(g, .2, tint("#F4F5FC", light="#FFFFFF"), z=-.02, bevel=.06)
    m.slab(g.buffer(.0).difference(g.buffer(-.07)), .1, red, z=.09, bevel=.03)
    for s, x, y in (("大変", .3, .16), ("よくでき", .02, .03), ("ました", -.27, -.05)):          # "very well done"
        for i, ch in enumerate(s):
            m.slab(text(ch, x*1.08, y + ((len(s)-1)/2-i)*.31, .27, bold=-.002), .05, red, z=.1, bevel=.01)


@emoji("🪷")
def lotus(c):
    m = Model(c, 0, -.06, 0, (22, 0, 0), 1.0)
    pad = affinity.scale(ell(0, 0, .96).difference(poly((0, 0), (.42, -1.4), (.02, -1.4))), 1, 1)
    m.slab(pad, .1, rich("#3E9A3A"), loc=(0, -.5, 0), rot=(-90, 0, 0), bevel=.045)
    for k, l, w, up_, col, off in ((9, .84, .25, .22, "#F58CB4", 0), (8, .84, .25, .58, "#FF9FC4", .5), (6, .88, .24, .95, "#FFB6D2", 0), (4, .84, .2, 1.3, "#FFC9DE", .5)):
        for i in range(k):
            a = 2*math.pi*(i+off)/k + math.pi/2
            d = np.array([math.cos(a), 0, math.sin(a)])
            e = d*l*math.cos(up_) + (0, l*math.sin(up_), 0)
            b = np.array([0, -.4, 0])
            leaf(m, curve(b+d*.08, b+e, (d*.16-(0, .1, 0))), w, rich(col, .45), "leaf", fold=0, cup=.35, up=-_unit(d*math.sin(up_)-(0, math.cos(up_), 0))*1.0, thick=.06, nu=28, nv=11)
    m.ball(0, -.18, 0, (.16, .16, .16), rich("#FFC92E"))


@emoji("🏵️")
def rosette(c):
    m = Model(c, 0, 0, 0, (-8, 10, 0), 1.0)
    m.slab(star(0, 0, .97, .8, 10, soft=.05), .1, rich("#C9401A"), z=-.1, bevel=.04)
    for n, r, w, z, col, turn in ((8, .92, .33, -.02, "#F59A14", 90), (8, .66, .24, .1, "#FFC41E", 67.5), (5, .4, .17, .2, "#F07A14", 90)):
        for i in range(n):
            a = R(turn + 360*i/n)
            d = np.array([math.cos(a), math.sin(a), 0])
            leaf(m, curve(d*.05+(0, 0, z), d*r+(0, 0, z+.06), (0, 0, .03)), w, rich(col), "petal", fold=.12, cup=.1, notch=.08*r, thick=.08, nu=30)
    m.ball(0, 0, .28, (.14, .14, .1), rich("#FFF0A8"))


@emoji("🥀")
def wilted(c):
    m = Model(c)
    sweep(m, spline([(-.34, -1.0, 0), (-.4, -.4, 0), (-.36, .3, 0), (-.12, .76, 0), (.24, .78, 0), (.4, .52, 0)]), [.075, .06, .055, .05, .05], tint("#6F8A3A"))
    leaf(m, curve((-.38, -.42, 0), (-.86, -.82, .1), (-.16, .12, .1)), .17, "#7E9440", vein="#56702A")
    leaf(m, curve((-.38, -.1, 0), (.06, -.4, .1), (.14, .14, .1)), .14, "#7E9440", vein="#56702A")
    k = Model(c, .4, .56, .1, (-22, 0, 190), .84)
    red = rich("#B01E24")
    bloom(k, .42, .82, red, layers=((.35, 2, .9), (.68, 3, .98), (1, 4, .9)), span=125, flare=.25, y=.0)
    calyx(k, (0, .04, 0), k=5, l=.4, w=.09, mat="#6F8A3A", droop=.1, rise=.0, turn=20)
    k.ball(0, .02, 0, (.13, .1, .13), tint("#6F8A3A"))
    leaf(m, curve((.36, -.78, 0), (.88, -.9, 0), (0, .16, .05)), .15, red, "round", fold=.2, up=(0, .3, 1))


@emoji("🌺")
def hibiscus(c):
    m = Model(c, 0, 0, 0, (-8, 8, 0), 1.0)
    for a, l in ((198, 1.0), (-18, 1.0), (126, .96)):
        d = np.array([math.cos(R(a)), math.sin(R(a)), 0])
        leaf(m, curve(d*.3+(0, 0, -.2), d*l+(0, 0, -.15)), .27, "#3E9A3A", vein="#2F7A32", sides=4)
    pink = rich("#EE3A6E", .3)
    for i in range(5):
        a = R(54+72*i)
        d = np.array([math.cos(a), math.sin(a), 0])
        s = np.array([-d[1], d[0]])
        ob = leaf(m, curve(d*.02+(0, 0, .0), d*.86+(0, 0, .02+.07*(i % 2)), (0, 0, .12)), .4, pink, "petal", fold=.06, cup=.04, ruffle=.035, waves=4, thick=.08)
        m.print(ob, [(stroke([d[:2]*.12+s*k*.02, d[:2]*.36+s*k*.12, d[:2]*.62+s*k*.2], .035, .9), "#C41850") for k in (-1, 0, 1)])
    m.ball(0, 0, .12, (.17, .17, .08), rich("#A81244"))
    d = np.array([-.42, .56, .6])
    sweep(m, [(0, 0, .1), tuple(d*.95)], [.055, .035], rich("#FF8AAE"))
    g = rng(4)
    many(m, [(d*(.55+.42*i/16) + _unit(g.normal(size=3))*.1, .042, None) for i in range(17)], rich("#FFC92E"))


@emoji("🌻")
def sunflower(c):
    m = Model(c)
    stem(m, [(0, .2, -.1), (.02, -.5, -.05), (0, -1.0, 0)], .06, "#4FAE38")
    for s in (-1, 1):
        leaf(m, curve((0, -.82, 0), (s*.8, -.56, .1), (0, -.1, .1)), .2, "#4FAE38", vein="#2F8432", sides=3)
    k = Model(c, 0, .26, .1, (-6, 8, 0), 1.0)
    for n, l, z, col, t in ((14, .74, -.06, "#F2A00E", 0), (14, .68, .03, "#FFC81E", .5)):
        for i in range(n):
            a = 2*math.pi*(i+t)/n + math.pi/2
            d = np.array([math.cos(a), math.sin(a), 0])
            leaf(k, curve(d*.26+(0, 0, z), d*l+(0, 0, z+.06), (0, 0, .03)), .125, rich(col), "leaf", fold=.25, thick=.06, nu=24, nv=9)
    k.ball(0, 0, .06, (.37, .37, .16), rich("#6B3A1C"))
    many(k, [((.33*math.sqrt((i+.5)/70)*math.cos(i*2.39996), .33*math.sqrt((i+.5)/70)*math.sin(i*2.39996), .06+.16*math.sqrt(1-.8*(i+.5)/70)), .026, None) for i in range(70)], rich("#A8642C"), 8)


@emoji("🌼")
def blossom(c):
    m = Model(c, 0, 0, 0, (-8, 10, 0), 1.0)
    for i in range(8):
        a = R(90+45*i)
        d = np.array([math.cos(a), math.sin(a), 0])
        leaf(m, curve(d*.15+(0, 0, .02*(i % 2)), d*.94+(0, 0, .04+.03*(i % 2)), (0, 0, .05)), .27, rich("#FFD934", .4), "petal", fold=.2, cup=.05, thick=.09, notch=.06, vein="#F2B414")
    m.ball(0, 0, .08, (.3, .3, .17), rich("#F08A14"))
    many(m, [((.27*math.sqrt((i+.5)/44)*math.cos(i*2.4), .27*math.sqrt((i+.5)/44)*math.sin(i*2.4), .08+.17*math.sqrt(1-.8*(i+.5)/44)), .03, None) for i in range(44)], rich("#FFB22E"), 8)


@emoji("🌷")
def tulip_(c):
    m = Model(c)
    stem(m, [(0, .1, 0), (0, -.5, 0), (0, -1.0, 0)], .07, "#5DB53A")
    for s, h in ((-1, .06), (1, .16)):
        leaf(m, spline([(s*.02, -.98, .06), (s*.26, -.62, .16), (s*.5, -.2, .1), (s*.8, h, 0)], n=8), .17, "#4FAE38", "blade", fold=.0, cup=.3, vein="#8AD04A")
    k = Model(c, 0, -.04, .1, (8, 14, 0), 1.0)
    tulip(k, .5, 1.0, "#F0508A")


@emoji("🪻")
def hyacinth(c):
    m = Model(c)
    stem(m, [(0, .4, 0), (0, -1.0, 0)], .07, "#5DB53A")
    for a, l, z in ((-46, .74, 0), (46, .74, 0), (-22, .74, .16), (24, .78, .14)):
        d = np.array([math.sin(R(a)), math.cos(R(a)), 0])
        leaf(m, curve((0, -.98, z), (d[0]*l, -.98+d[1]*l, z), (0, .04, .06)), .12, "#4FAE38", "blade", fold=0, cup=.3)
    p = [(.004, -.42), (.3, -.36), (.42, -.06), (.42, .32), (.32, .68), (.14, .9), (.004, .95)]
    turned(m, p, rich("#4A34A8"))
    petals, eyes_ = [], []
    for i, y in enumerate(np.arange(-.3, .92, .155)):
        r = on(p, 0, y)[0][2]
        n = max(5, int(round(2*np.pi*r/.24)))
        for j in range(n):
            q, nn = on(p, 360*(j+(i % 2)*.5)/n, y)
            if nn[2] < -.35:
                continue
            F = frame(nn, 36*(i % 2)+10*j)
            for t in np.radians(np.arange(5)*72):
                petals.append((q + F@np.array([.075*math.cos(t), .075*math.sin(t), .02]), (.06, .042, .022), F@np.array([[math.cos(t), -math.sin(t), 0], [math.sin(t), math.cos(t), 0], [0, 0, 1]])))
            eyes_.append((q + nn*.045, .022, None))
    many(m, petals, rich("#7A5CE0", .35), 8)
    many(m, eyes_, tint("#FFF0C8"), 6)


# ================================================================ leaves and trees

@emoji("🌱")
def seedling(c):
    m = Model(c)
    stem(m, [(.12, .16, 0), (.18, -.3, 0), (.1, -.9, 0)], .075, "#6CC23A", flare=.2)
    leaf(m, curve((.12, .14, .05), (.94, .74, .1), (-.16, .16, .15)), .3, "#6CC23A", vein="#3F9A2C", sides=4)
    leaf(m, curve((.12, .12, .05), (-.94, -.1, .1), (.06, .32, .15)), .3, "#6CC23A", vein="#3F9A2C", sides=4)


@emoji("🪴")
def potted(c):
    m = Model(c, 0, 0, 0, (12, 0, 0), 1.0)
    pot(m, .5, .82, -.95)
    stem(m, [(0, -.2, 0), (.02, .2, 0), (0, .5, 0)], .045, "#5DB53A")
    for a, l, y, z in ((-74, .72, -.02, .1), (74, .74, .02, .1), (-40, .72, .22, .05), (44, .7, .26, .05), (2, .6, .4, .0)):
        d = np.array([math.sin(R(a)), math.cos(R(a)), 0])
        q = np.array([0, y, 0])
        leaf(m, curve(q, q+d*l+(0, 0, z), (0, .1, .06)), .18, ("#4FAE38", "#3E9A3A")[abs(a) > 60], vein="#2A7A30", sides=3)


@emoji("🌲")
def evergreen(c):
    m = Model(c, 0, 0, 0, (14, 0, 0), 1.0)
    m.lathe([(.16, -.98), (.14, -.4)], rich(BARK), bevel=.02)
    for i, (y0, y1, r, col) in enumerate(((-.62, -.0, .84, "#1F7A48"), (-.28, .32, .68, "#26874E"), (.05, .64, .51, "#2D9455"), (.38, .98, .33, "#35A05C"))):
        n = 11 - i*2

        def droop(v, n=n, r=r, y0=y0, i=i):
            a, q = np.arctan2(v[:, 0], v[:, 2]), np.hypot(v[:, 0], v[:, 2])/r
            w = np.abs(np.sin(n*a/2+i))
            k = 1 - .2*(1-w)*q**2
            return np.c_[v[:, 0]*k, v[:, 1] - .1*w*q**3 + .02, v[:, 2]*k]
        ob = turned(m, [(.004, y0+.1), (r*.7, y0+.06), (r, y0-.0), (r*.98, y0+.05), (r*.6, y0+(y1-y0)*.42), (r*.22, y0+(y1-y0)*.8), (.004, y1)], rich(col), n=180, raw=False, smooth=60)
        warp(ob, droop)


@emoji("🌳")
def tree(c):
    m = Model(c, 0, 0, 0)
    bark = rich(BARK)
    clay(m, lambda P: smin(smin(capsule3(P, (0, -1.1, 0), (0, -.2, 0), .13, .11), capsule3(P, (0, -.6, .05), (-.26, -.24, .1), .07, .06), .06), capsule3(P, (0, -.55, .05), (.28, -.2, .1), .07, .06), .06),
         (-.45, -.98, -.25), (.45, -.05, .3), bark, .022)
    foliage(m, [(-.54, -.06, 0, .36), (.56, -.04, 0, .35), (-.64, .3, -.1, .3), (.64, .32, -.1, .3), (-.36, .6, -.05, .34), (.36, .6, -.05, .34), (0, .3, -.1, .55), (0, .7, -.1, .28),
                (-.26, .02, .38, .3), (.26, .0, .38, .31), (0, .36, .42, .32), (-.42, .34, .28, .28), (.42, .36, .28, .27)], rich("#4FA02C"), .03, 24, .021, .02)


@emoji("🌴")
def palm(c):
    m = Model(c)
    p = spline([(.06, -1.0, 0), (.02, -.5, 0), (.08, 0, 0), (.04, .4, 0)])
    sweep(m, p, lambda u: (.15-.055*u)*(1.1-.2*((u*8.5) % 1)), rich("#A56A38"), k=240, n=40, smooth=180)
    top = np.array([.04, .42, .05])
    for q, b, z, col in (((-.92, -.1), (-.1, .5), .1, "#2F9A3E"), ((.94, -.06), (.1, .5), .1, "#2F9A3E"), ((-.52, -.24), (-.22, .5), .35, "#46B03E"), ((.6, -.22), (.22, .5), .35, "#46B03E"),
                         ((-.8, .4), (-.06, .34), -.15, "#3BA53E"), ((.84, .46), (.06, .3), -.15, "#3BA53E"), ((-.1, -.12), (-.12, .4), .5, "#5CC046"), ((.12, .92), (.0, .04), -.2, "#2F9A3E")):
        leaf(m, curve(top, (q[0], q[1], z), (b[0], b[1], .1), 30), .19, col, lambda u: np.sin(np.pi*np.minimum(u**.65, 1))**.55, fold=-.55, teeth=8, tooth=.26, thick=.055, nu=96, vein="#8AD85A")
    for x, y, z in ((-.09, .32, .18), (.12, .3, .2), (.02, .22, .24)):
        m.ball(x, y, z, .095, rich("#8E5A30"))


@emoji("🌵")
@placed(0, -0.01, 0.97)
def cactus(c):
    m = Model(c)
    g = rich("#3E9A3C")
    rib = lambda k: (lambda u, a: 1 - .1*(1-np.abs(np.cos(a*k/2))**.7))
    parts = [([(0, -1.0, 0), (0, -.3, 0), (0, .88, 0)], .31, 14, (0, 1)),
             (spline([(-.1, -.3, 0), (-.46, -.3, 0), (-.68, -.12, 0), (-.7, .2, 0), (-.7, .42, 0)]), .185, 10, (1, 1)),
             (spline([(.1, -.52, .05), (.44, -.52, .05), (.68, -.38, .05), (.72, -.1, .05), (.72, .12, .05)]), .17, 10, (1, 1))]
    dots = []
    for p, r, k, e in parts:
        sweep(m, p, r, g, n=k*8, section=rib(k), ends=e, k=90)
        p = np.asarray(spline(p, n=8) if len(p) == 3 else p)
        d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))]
        for j in range(-3, 4):
            a = 2*np.pi*j/k
            if abs(a) > 1.35:
                continue
            for s in np.arange(r*.7 + (.13 if j % 2 else 0), d[-1]-r*.5, .27):
                q = np.array([np.interp(s, d, p[:, i]) for i in range(3)])
                q2 = np.array([np.interp(s+.02, d, p[:, i]) for i in range(3)])
                T = _unit(q2-q)
                S = _unit(np.cross(T, (0, 0, 1)))
                n = S*math.sin(a)+np.array([0, 0, math.cos(a)])
                for t in (-1, 0, 1):
                    dots.append((q+n*r*1.02, n+T*.7*t+S*.3*t, .1, .013))
    rods(m, dots, tint("#FFF6D0"))
    k = Model(c, .02, .84, .16, (40, 0, 0), 1.0)
    for i in range(6):
        a = 2*math.pi*i/6
        d = np.array([math.sin(a), 0, math.cos(a)])
        leaf(k, curve((0, 0, 0), d*.2+(0, .1, 0), (0, -.02, 0)), .09, rich("#F2488C"), "drop", fold=.1, up=(0, 1, 0), nu=16, nv=7)
    k.ball(0, .06, 0, .06, rich("#FFC92E"))


@emoji("🌾")
def rice_ear(c):
    m = Model(c)
    for pts, w in (([(-.62, -1, 0), (-.72, -.3, .05), (-.86, .5, 0)], .1), ([(-.5, -1, .1), (-.42, -.2, .1), (-.42, .72, 0)], .1), ([(-.44, -1, .1), (-.2, -.5, .15), (.16, -.32, .1)], .09)):
        leaf(m, spline(pts, n=10), w, "#5DB53A", "blade", fold=.3, vein="#3F8F2C")
    gold = rich("#EBAE34")
    for pts in ([(-.52, -.96, 0), (-.34, .2, 0), (.06, .74, 0), (.5, .76, 0), (.78, .5, 0)], [(-.46, -.96, .1), (-.2, -.06, .1), (.24, .38, .1), (.62, .24, .1), (.76, -.42, .1)],):
        p = spline(pts, n=12)
        stem(m, pts, .03, "#A5B23C")
        L = len(p)
        out = []
        for i in range(17):
            j = int(L*(.52 + .47*i/16))
            j = min(j, L-2)
            T = _unit(p[j+1]-p[j])
            S = np.array([-T[1], T[0], 0])
            s = (-1)**i
            d = _unit(T + S*s*.75)
            out.append((p[j]+S*s*.075+(0, 0, .03*s), d, .24, .066))
        out.append((p[-1], _unit(p[-1]-p[-3]), .24, .06))
        rods(m, out, gold)


@emoji("🌿")
@placed(0, -0.02, 0.96)
def herb(c):
    m = Model(c)
    p = spline([(-.42, -.96, 0), (-.18, -.4, 0), (.12, .16, 0), (.5, .7, 0)])
    sweep(m, p, [.055, .04, .03], tint("#6CC23A"))
    for t, a, l in ((.26, -62, .62), (.22, 88, .8), (.5, -48, .62), (.46, 80, .74), (.74, -34, .54), (.7, 72, .58), (1, 34, .42)):
        q = p[int(t*(len(p)-1))]
        d = np.array([math.sin(R(a)), math.cos(R(a)), 0])
        leaf(m, curve(q, q+d*l+(0, 0, .06), (0, .05, .08)), .175 if t < 1 else .14, "#3E9A3A" if a < 0 else "#4FAE38", vein="#2A7A30", sides=4)


def clover(c, n, turn, y=.12):
    m = Model(c, 0, y, 0, (-8, 8, 0), 1.0)
    stem(m, [(0, 0, -.05), (.03, -.5, -.05), (.18, -1.02, -.05)], .055, "#6CC23A", flare=.5)
    for i in range(n):
        a = R(turn + 360*i/n)
        d = np.array([math.cos(a), math.sin(a), 0])
        l, w = (.84, .38) if n == 3 else (.82, .34)
        lobed(m, d*.03, d*l+(0, 0, .08), w, rich("#4CB636", .3), notch=.2, fold=.28, vein="#94D860", grow=.85)


emoji("☘️")(lambda c: clover(c, 3, 90))
emoji("🍀")(lambda c: clover(c, 4, 45, .14))

MAPLE = [(0, .96), (.13, .68), (.27, .76), (.22, .34), (.5, .58), (.56, .44), (.82, .48), (.72, .24), (.88, .14), (.5, -.12), (.58, -.3), (.1, -.26), (.03, -.34)]


@emoji("🍁")
def maple(c):
    m = Model(c, 0, 0, .1, (-10, 14, 0), 1.03)
    g = Polygon(MAPLE + [(-x, y) for x, y in MAPLE[::-1]][:-1]).buffer(-.012).buffer(.024).buffer(-.012)
    ob = m.slab(g, .13, rich("#E8481C"), bevel=.055)
    fade = picture(lambda X, Y: (1, .72, .12, np.clip(.75-(np.hypot(X, Y+.2))/.75, 0, 1)), -1, -1, 1, 1)
    top = picture(lambda X, Y: (.72, .06, .08, np.clip((np.hypot(X, Y+.2)-.62)/.6, 0, .75)), -1, -1, 1, 1)
    veins = [(stroke([(0, -.26), q], .035, .75), "#A82810") for q in ((0, .8), (.68, .38), (-.68, .38), (.42, -.22), (-.42, -.22))]
    veins += [(stroke([(s*x0, y0), (s*x1, y1)], .024, .8), "#A82810") for s in (-1, 1) for x0, y0, x1, y1 in ((0, .3, .17, .58), (.34, .08, .74, .16), (.34, .1, .46, .46))]
    m.print(ob, [fade, top] + veins, bounds=(-1, -1, 1, 1))
    stem(m, [(0, -.24, 0), (.02, -.6, 0), (-.08, -.94, 0)], .04, "#B5401A", flare=.5)


@emoji("🍂")
def fallen(c):
    m = Model(c)
    for a, b, bul, w, col, v in (((.0, .5, 0), (.74, -.84, .1), (-.02, -.04, .2), .42, "#D9791E", "#9A4E10"), ((-.4, .78, .1), (-.72, -.34, .1), (.12, .0, .2), .3, "#C4581A", "#8A3A10"),
                                 ((.18, .86, -.1), (.86, .3, 0), (.14, .1, .15), .2, "#E8A02A", "#B06A12")):
        ob = leaf(m, curve(a, b, bul), w, rich(col), "leaf", fold=.3, teeth=7, tooth=.05, vein=v, sides=5, thick=.06, nu=90)
        d = _unit(np.array(a)-np.array(b))
        stem(m, [a, tuple(np.array(a)+d*.12+(-.02, .02, 0)), tuple(np.array(a)+d*.2+(-.08, .02, 0))], .03, v)


@emoji("🍃")
def fluttering(c):
    m = Model(c)
    for a, b, bul, w in (((-.72, .14, 0), (.56, -.72, .1), (-.16, -.16, .2), .36), ((.62, .72, 0), (-.2, .1, .1), (.1, -.14, .15), .26)):
        leaf(m, curve(a, b, bul), w, rich("#4FAE2C", .3), "leaf", fold=.3, vein="#2F7F24", sides=5, thick=.06)
        d = _unit(np.array(a)-np.array(b))
        stem(m, [a, tuple(np.array(a)+d*.1), tuple(np.array(a)+d*.18+(.0, .05, 0))], .032, "#4F9A2C")
    wind = tint("#C3CEE8", light="#EDF2FF")
    for pts in ([(-.92, .06, 0), (-.94, .4, 0), (-.78, .7, 0)], [(-.7, .36, 0), (-.68, .56, 0), (-.58, .72, 0)], [(.92, .3, 0), (.98, .62, 0), (.86, .92, 0)], [(.72, .26, 0), (.8, .42, 0), (.8, .56, 0)]):
        p = spline(pts, n=10)
        m.tube([tuple(q) for q in p], list(.035*np.sin(np.linspace(.1, math.pi-.1, len(p)))+.004), wind)


def nest(c):
    m = Model(c, 0, .0, 0, (30, 0, 0), 1.0)
    dark = rich("#5E3820")
    inner = vessel(m, [(.02, -.5), (.42, -.48), (.7, -.22), (.8, .06)], .16, dark)
    g = rng(12)
    twigs = {"#8E5A34": [], "#A9703E": [], "#6F4326": []}
    prof = [(.42, -.46), (.72, -.22), (.84, .04), (.8, .16), (.66, .14), (.56, -.02), (.5, -.12), (.4, -.22), (.25, -.27)]
    q = spline(prof, n=10)
    for i in range(230):
        a = g.uniform(0, 2*np.pi)
        r, y = q[g.integers(0, len(q))]
        t = np.array([math.cos(a), 0, -math.sin(a)])
        o = np.array([math.sin(a), 0, math.cos(a)])
        L = g.uniform(.3, .62)
        s = np.linspace(-L/2, L/2, 5)
        tiltd = g.uniform(-.28, .28)
        # follow the curve of the nest
        rr = np.sqrt(r*r + 0*s)
        aa = a + s/max(r, .3)
        P = np.c_[rr*np.sin(aa), y + s*tiltd, rr*np.cos(aa)] + o*g.uniform(-.01, .05)
        k = list(twigs)[i % 3]
        for u, v in zip(P, P[1:]):
            twigs[k].append(((u+v)/2, v-u, np.linalg.norm(v-u)*1.35, .028))
    for k, v in twigs.items():
        rods(m, v, rich(k))
    return m


@emoji("🪹")
def empty_nest(c): nest(c)


@emoji("🪺")
def nest_eggs(c):
    m = nest(c)
    blue = rich("#5CC4E8", .4)
    for x, z, y, r in ((-.3, .06, .1, 16), (.28, .1, .14, -20), (.0, -.22, .16, 4)):
        turned(m, [(.004, .36), (.12, .32), (.23, .12), (.25, -.06), (.18, -.24), (.004, -.3)], blue, loc=(x, y, z), rot=(-10, 0, r))


@emoji("🍄")
def mushroom(c):
    m = Model(c, 0, .02, 0, (8, 0, 0))
    toadstool(m, "#E2281E", "#F4E6D2", "#FBF1DE")
    p = [(.004, .9), (.4, .84), (.74, .6), (.92, .2), (.9, -.02)]
    out = []
    for a, y, r in ((8, .42, .2), (-46, .56, .16), (62, .6, .15), (-26, .1, .13), (-72, .12, .16), (46, .12, .17), (88, .26, .14), (10, .8, .13), (24, -.0, .07)):
        q, n = on(p, a, y)
        out.append((q - n*.01, (r, r, .035), frame(n)))
    many(m, out, "white", 24)


@emoji("🪾")
def bare_tree(c):
    m = Model(c)
    limbs = [((.0, -1.1, 0), (-.02, -.3, 0), .24, .17), ((-.02, -.3, 0), (-.06, .3, 0), .17, .13), ((-.06, .3, 0), (-.1, .84, 0), .13, .05),
             ((.0, -.36, 0), (.42, .02, .05), .12, .08), ((.42, .02, .05), (.6, .5, 0), .08, .035), ((.42, .02, .05), (.86, .12, 0), .07, .03), ((.55, .34, 0), (.8, .62, 0), .05, .025),
             ((-.04, -.18, 0), (-.46, .1, .04), .11, .075), ((-.46, .1, .04), (-.6, .56, 0), .07, .03), ((-.46, .1, .04), (-.88, .18, 0), .07, .028), ((-.55, .4, 0), (-.82, .62, 0), .045, .025),
             ((-.06, .34, 0), (.24, .66, 0), .08, .05), ((.24, .66, 0), (.3, .94, 0), .05, .025), ((.22, .64, 0), (.5, .84, 0), .045, .025), ((-.08, .5, 0), (-.34, .84, 0), .06, .028),
             ((0, -.9, 0), (-.36, -1.1, .05), .12, .08), ((0, -.9, 0), (.36, -1.1, .05), .12, .08)]

    def f(P):
        d = 9.
        for a, b, r0, r1 in limbs:
            d = smin(d, capsule3(P, a, b, r0, r1), .05)
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        d = d + .008*np.sin(38*x+4*np.sin(3*y))*np.clip((.3-y)*2, 0, 1)
        d = smax(d, -ellipsoid(P, (.04, -.42, .2), (.06, .1, .08)), .03)
        return smax(d, -.96-y, .02)
    clay(m, f, (-1, -1.0, -.32), (1, 1.02, .34), rich("#8E5C38"), .018)
