"""Hearts beyond the plain ones in objects.py, and the comic-book symbols of the emotion subgroup."""
import math

import numpy as np

from emojikit import props
from emojikit.lettering import text
from emojikit.palette import WHITE, tint
from emojikit.parts import *
from emojikit.props import Model
from emojikit.shapes import *
from emojikit.signs import plate
from . import emoji

ROSE = tint("#F4649E", "#B81E62", "#FFB4D2")


# ---------------------------------------------------------------- hearts

for _ch, _mat in {"🩷": ROSE, "🩵": tint("#8FE6F2", "#3AA6C4", "#DEFBFF"), "🤎": tint("#8E5630", "#4E2A14", "#C48E60"), "🩶": tint("#9AA2B6", "#5C6480", "#D8DCE8")}.items():
    emoji(_ch)(lambda c, m=_mat: heart_shape(c, 0, -.02, .9, mat=m))

@emoji("💌")
def love_letter(c):
    props.envelope(c)
    Model(c, 0, -.04, .2, (-6, -16, -5)).slab(heart(0, 0, .46), .22, "red", bevel=.1)

@emoji("💘")
def heart_with_arrow(c):
    heart_shape(c, 0, .02, .74, mat=ROSE)
    d = np.array([.74, -.6])
    m = Model(c)
    shaft = lambda t, z: (*(d*t), z)
    m.tube([shaft(-.95, .1), shaft(-.42, .12)], .045, "blue"); m.tube([shaft(.5, .5), shaft(.95, .3)], .045, "blue")
    a = math.degrees(math.atan2(d[1], d[0]))
    m.slab(poly((.0, .17), (.34, 0), (0, -.17), (.07, 0), r=.015), .12, "steel", loc=(*(d*.92), .3), rot=(0, 0, a), bevel=.04)
    for k in (-1, 1):
        g = poly((-.02, .02), (.3, .02), (.18, .2), (-.18, .2), r=.02)
        m.slab(affinity.scale(g, 1, k, origin=(0, 0)), .08, "blue", loc=(*(d*-1.12), .1), rot=(0, 0, a), bevel=.03)

@emoji("💝")
def heart_with_ribbon(c):
    heart_shape(c, 0, -.02, .9, mat=ROSE)
    band = affinity.rotate(rbox(-1.2, -.1, 1.2, .1, .001), 8, origin=(0, 0)).intersection(heart(0, .06, .9)).buffer(.02)
    c.puff(band, "gold", .3)
    with c.at(-.3, .04, 1.05, 8):
        for k in (-1, 1):
            c.puff(blob((k*.03, 0), (k*.14, -.22), (k*.34, -.5), (k*.42, -.34), (k*.54, -.34), (k*.3, -.06)), "gold", .5)
        for k in (-1, 1):
            loop = blob((k*.02, .0), (k*.2, .28), (k*.48, .3), (k*.52, .05), (k*.3, -.08))
            c.puff(loop, "gold", .8)
            c.flat(blob((k*.16, .06), (k*.28, .18), (k*.42, .18), (k*.42, .06), (k*.3, .02)), "#A8720C")
        c.puff(ell(0, .02, .12, .13), "gold", .9)

def sparkle(c, x, y, s, mat="gold"):
    """Four-pointed twinkle."""
    t = np.linspace(0, 2*np.pi, 80, endpoint=False)
    p = np.sign(np.c_[np.cos(t), np.sin(t)])*np.abs(np.c_[np.cos(t), np.sin(t)])**2.7
    c.puff(affinity.translate(poly(*map(tuple, p*s)).buffer(.02), x, y), mat, .9)

@emoji("💖")
def sparkling_heart(c):
    heart_shape(c, 0, -.02, .88, mat=ROSE)
    sparkle(c, -.56, -.4, .4); sparkle(c, .58, .52, .36); sparkle(c, .5, -.52, .22)

@emoji("💗")
def growing_heart(c):
    for s, mat in ((.92, tint("#FBC2D8", "#E288AE", "#FFE6F0")), (.68, tint("#F796BC", "#CE4A84", "#FFD0E2")), (.43, ROSE)):
        c.puff(heart(0, -.02, s), mat, .4)

@emoji("💓")
def beating_heart(c):
    heart_shape(c, 0, -.16, .74, mat=ROSE)
    for k in (-1, 1):
        for r, w in ((.13, .055), (.29, .055)):
            c.line(arc(k*.36, .2, .37+r, .4+r, *((8, 100) if k > 0 else (172, 80))), "#F4649E", w, .5)

@emoji("💞")
def revolving_hearts(c):
    heart_shape(c, -.26, -.22, .58, 12, ROSE); heart_shape(c, .42, .42, .4, -10, ROSE)
    for a in (0, 180):
        with c.at(0, 0, 1, a):
            p = arc(0, 0, .84, .84, 98, 176, 40)
            c.puff(union(*[ell(*q, w) for q, w in zip(p, np.linspace(.07, .015, 40))], poly((.12, .84), (-.12, 1.0), (-.1, .66), r=.02)), tint("#F9A8C8", "#D0588E", "#FFDCEA"), .8)

@emoji("💕")
def two_hearts(c):
    heart_shape(c, -.26, -.22, .64, 10, ROSE); heart_shape(c, .5, .5, .4, -12, ROSE)

@emoji("💟")
def heart_decoration(c):
    m, _, z = plate(c, "purple")
    m.slab(heart(0, -.02, .56), .14, "white", z=z+.03, bevel=.06)

@emoji("❣")
def heart_exclamation(c):
    heart_shape(c, 0, .3, .62)
    Model(c).ball(0, -.7, .1, .22, "red")

@emoji("❤‍🩹")
def mending_heart(c):
    h = heart(0, 0, .9)
    c.puff(h, "red", .75)
    c.line([(.02, .62), (-.12, .36), (.1, .2), (-.06, .02)], "#7E120C", .05, .3)
    for a, y in ((-30, .08), (34, -.12)):
        b = affinity.rotate(rbox(-.72, y-.15, .72, y+.15, .15), a, origin=(0, y))
        c.puff(b, tint("#F6D2AC", "#CC9468", "#FFEEDC"), .35)
        with c.at(0, y, 1, a):
            c.puff(rbox(-.2, -.12, .2, .12, .03), "cream", .25)
            for x in (-.56, -.44, .44, .56):
                for k in (-.05, .05):
                    c.flat(ell(x, k, .018), "#B87C50")


# ---------------------------------------------------------------- comic symbols

@emoji("💋")                       # MSN (K)
def kiss_mark(c):
    with c.at(0, 0, 1, 10):
        up = blob((-.92, .06), (-.6, .26), (-.26, .52), (0, .4), (.26, .52), (.6, .26), (.92, .06), (.5, .1), (.2, .08), (0, .02), (-.2, .08), (-.5, .1))
        low = blob((-.84, -.04), (-.46, -.03), (-.18, -.02), (0, -.07), (.18, -.02), (.46, -.03), (.84, -.04), (.5, -.4), (.2, -.56), (-.2, -.56), (-.5, -.4))
        cuts = union(*[stroke([(x, y0), (x*k, y1)], w, 1) for x, y0, y1, k, w in ((-.5, .02, .26, 1.0, .05), (-.24, .0, .34, .95, .05), (.12, .0, .3, 1.1, .045), (.4, .0, .32, 1.05, .05),
                       (-.36, .0, -.32, .9, .05), (-.08, .0, -.36, .8, .05), (.2, .0, -.38, .9, .05), (.48, .0, -.28, .9, .05))])
        c.puff(up.difference(cuts).buffer(-.008).buffer(.008), "red", .8); c.puff(low.difference(cuts).buffer(-.008).buffer(.008), "red", .8)

@emoji("💯")
def hundred(c):
    m = Model(c, 0, 0, 0, (0, -8, 0))
    g = affinity.skew(affinity.rotate(text("100", 0, .24, 1.0, 1.62, bold=.0), 8, origin=(0, 0)), 14, origin=(0, 0))
    m.slab(g, .2, "red", bevel=.07)
    for x0, x1, y, w in ((-.66, .74, -.52, .15), (-.44, .5, -.8, .13)):
        m.slab(stroke(spline([(x0, y-.05), (0, y+.03), (x1, y+.14)]), w, .6), .2, "red", bevel=.06)

@emoji("💢")
def anger(c):
    for k in range(4):
        with c.at(0, 0, 1, 90*k+4):
            c.puff(stroke(spline([(.2, .88), (.24, .42), (.46, .22), (.9, .18)]), .24, .45), "red", .9)

@emoji("🫯")
def fight_cloud(c):
    dust = [(-.36, .28, 0, .3), (.02, .4, .05, .3), (.38, .24, 0, .3), (.46, -.12, .05, .28), (.28, -.4, 0, .28), (-.12, -.44, .08, .29), (-.46, -.18, .05, .31), (0, 0, .2, .42)]
    c.hand("skin0", "fist", .68, .54, -.1, (0, -10, -46), .48)
    c.hand("skin0", "fist", -.7, .48, -.1, (0, 10, 54), .46, mirror=True)
    boot(c, -.52, -.56, -28); boot(c, .56, -.52, 34, -1)
    props.smoke(c, dust, "white", .05)
    c.depth = .66
    star_shape(c, -.22, .18, .36, 14); star_shape(c, .27, -.17, .28, -12, "red")
    c.puff(poly((.06, .12), (.3, .56), (.32, .32), (.52, .42), (.24, .02), (.22, .22), r=.012), "sun", .7)
    c.depth = 0

def boot(c, x, y, rot, side=1):
    """A kicking leg: blue trousers and a red shoe, toe to the left (side = 1) or right."""
    with c.at(x, y, 1, rot, sx=side):
        c.puff(rbox(-.13, -.06, .13, .4, .05), "blue", .7)
        c.puff(blob((-.17, .04), (.16, .04), (.18, -.2), (-.1, -.24), (-.36, -.22), (-.36, -.07)), "red", .8)

@emoji("💥")
def collision(c):
    def spiky(r0, r1, n, seed, dx=0, dy=0):
        rng = np.random.default_rng(seed)
        p = []
        for i in range(2*n):
            t = math.pi*i/n + .12*rng.uniform(-1, 1)
            r = r1*rng.uniform(.82, 1.02) if i % 2 == 0 else r0*rng.uniform(.9, 1.1)
            p.append((dx + r*math.cos(t), dy + r*math.sin(t)))
        return poly(*p, r=.012)
    c.puff(spiky(.5, .97, 12, 3), "red", .5); c.puff(spiky(.36, .7, 12, 3), "orange", .5); c.puff(spiky(.2, .44, 12, 3), "sun", .5)

@emoji("💫")
def dizzy(c):
    p = [(r*math.cos(t), .8*r*math.sin(t)) for t, r in zip(np.radians(np.linspace(196, -112, 90)), np.linspace(.86, .8, 90))]
    k = math.radians(-38)
    p = np.array(p) @ [[math.cos(k), math.sin(k)], [-math.sin(k), math.cos(k)]]
    w = np.linspace(.02, .1, len(p))
    m = Model(c)
    m.tube([(x, y, z) for (x, y), z in zip(p, np.linspace(-.3, .1, len(p)))], w.tolist(), "gold")
    c.depth = .5; star_shape(c, -.24, -.16, .62, 14, "gold"); c.depth = 0

@emoji("💦")
def sweat_drops(c):
    for x, y, s, r in ((-.5, -.3, .62, -14), (.3, .4, .66, -58), (.44, -.5, .48, -34)):
        props.tear(c, x, y, 0, s, r)

@emoji("💨")
def dashing(c):
    props.smoke(c, [(.52, .1, 0, .34), (.24, .4, 0, .27), (.2, -.2, .1, .33), (.58, -.34, 0, .28), (.0, .1, .1, .28), (.68, .36, 0, .2), (.3, -.52, 0, .2), (.36, .04, 0, .4)], "white", .09)
    m = Model(c)
    for x0, x1, y, w in ((-.2, -.92, .36, .085), (-.2, -.72, .08, .075), (-.0, -.94, -.16, .1), (.06, -.62, -.44, .08)):
        m.tube([(x, y, 0) for x in np.linspace(x0, x1, 12)], np.linspace(w, .012, 12).tolist(), "white")

@emoji("🕳")
def hole(c):
    c.puff(ell(0, -.4, .94, .4), tint("#8C96B4"), .16)
    pit = ell(0, -.42, .82, .32)
    c.flat(pit, "#14141E"); c.fade(pit, "#5E688C", .85, 0, 5)


# ---------------------------------------------------------------- bubbles

def bubble(c, mat="white", side=-1, outline=None):
    """Speech bubble with its tail at the lower left (side = -1) or right."""
    g = union(ell(0, .14, .92, .7), poly((side*.72, -.14), (side*.2, -.5), (side*.74, -.9), r=.04)).buffer(.05).buffer(-.1).buffer(.05)
    c.puff(outline or g, mat, .5)

@emoji("💬")
def speech_balloon(c):
    bubble(c)
    for x in (-.4, 0, .4):
        c.puff(ell(x, .14, .11), "indigo", .8)

@emoji("🗨")
def left_speech_bubble(c): bubble(c, "dark", 1)

@emoji("👁‍🗨")
def eye_in_bubble(c):
    bubble(c, "indigo", 1)
    c.puff(ell(0, -.3, .86).intersection(ell(0, .62, .86)).buffer(-.03).buffer(.03), "white", .35)
    iris = ell(0, .16, .3); c.flat(iris, "#5AA0F0"); c.flat(ell(0, .16, .3).difference(ell(0, .16, .25)), "#2A4C86")
    c.flat(ell(0, .16, .15), "#1C1C28"); c.flat(ell(-.09, .27, .07), WHITE)

@emoji("🗯")
def anger_bubble(c):
    p = []
    n = 13
    for i in range(2*n):
        t = 2*math.pi*i/(2*n) + .1
        r = 1.0 if i % 2 == 0 else .72
        p.append((.94*r*math.cos(t), .1 + .82*r*math.sin(t)))
    g = union(poly(*p), poly((-.62, -.2), (-.1, -.5), (-.92, -.95))).buffer(.012)
    c.puff(g, "white", .4)

@emoji("💭")
def thought_balloon(c):
    props.smoke(c, [(-.46, .3, 0, .36), (0, .48, 0, .38), (.46, .32, 0, .36), (.56, -.02, 0, .32), (.2, -.2, 0, .36), (-.26, -.16, 0, .36), (-.58, .0, 0, .3), (0, .12, .02, .5)], "white", .09)
    m = Model(c)
    m.ball(-.5, -.62, 0, .16, "white"); m.ball(-.78, -.84, 0, .1, "white")

@emoji("💤")
def zzz(c):
    for x, y, s in ((-.62, -.6, .32), (-.12, -.06, .44), (.5, .5, .56)):
        Z = stroke([(-.4, .45), (.4, .45), (-.4, -.45), (.4, -.45)], .26)
        Model(c, x, y, 0, (0, -16, 6), s*1.18).slab(Z, .34, "indigo", bevel=.09)
