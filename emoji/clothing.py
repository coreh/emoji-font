"""Clothing, shoes, bags, hats and jewellery."""
from emojikit.gear import *
from emojikit.gear import T
from . import emoji
from .activities import bow

SEAM = {"white": "#929CC0", "blue": "#3E6CB4", "red": "#8E140C", "orange": "#B4480C", "green": "#236A3A"}


def both(c, fn):
    """Draw fn(k) on the left as given and mirrored on the right."""
    for k in (1, -1):
        with c.at(sx=k):
            fn(k)


def body(top=.86, bottom=-.9, shoulder=.42, chest=.5, waist=.47, hem=.52, neck=.2):
    """Outline of a garment's trunk."""
    side = spline([(shoulder, top-.1), (chest, top-.45), (waist, (top+bottom)/2-.1), (hem, bottom+.02)])
    pts = [(neck, top)] + [tuple(p) for p in side] + [(hem-.04, bottom)]
    return Polygon(pts + [(-x, y) for x, y in pts[::-1]]).buffer(0).buffer(-.02).buffer(.045).buffer(-.02)


def buttons(c, pts, r=.032, mat="#6E7AA0"):
    for x, y in pts:
        c.flat(ell(x, y, r), mat)


# ---------------------------------------------------------------- eyewear

def spectacles(c, lens, frame="dark", shape=None, w=.055):
    m = Gear(c, -0.09, -.02, 0, (10, -20, 0), 0.98)
    g = shape or blob((-.3, .24), (0, .31), (.32, .25), (.36, -.02), (.2, -.3), (-.1, -.32), (-.3, -.12))
    for k in (-1, 1):
        q = affinity.scale(g, k, 1, origin=(0, 0))
        m.slab(q.buffer(.05).difference(q.buffer(-w)), .16, frame, loc=(k*.49, 0, .1), bevel=.05)
        m.slab(q.buffer(-.03), .05, lens, loc=(k*.49, 0, .1), bevel=.015)
        m.tube(spline([(k*.88, .2, .1), (k*.93, .22, -.05), (k*.93, .22, -.3), (k*.93, .1, -.52)]), .05, frame)
    m.tube(spline([(-.18, .12, .1), (0, .19, .12), (.18, .12, .1)]), .06, frame)


@emoji("👓")
def glasses(c): spectacles(c, T("#CDEBF6"))

@emoji("🕶️")
def dark_glasses(c): spectacles(c, T("#2A2C3A"), w=.01, shape=blob((-.32, .22), (0, .27), (.36, .24), (.37, -.04), (.22, -.29), (-.12, -.31), (-.31, -.1)))


@emoji("🥽")
def goggles(c):
    m = Gear(c, 0, 0, 0, (10, -14, 0), 1)
    g = blob((-.72, .32), (0, .36), (.72, .32), (.84, .02), (.7, -.34), (.3, -.4), (0, -.16), (-.3, -.4), (-.7, -.34), (-.84, .02))
    a = np.radians(np.linspace(0, 180, 40))
    m.band(np.c_[.84*np.cos(a), .06+.42*np.sin(a), -.86*np.sin(a)-.06], .2, "dark", .05, up=(0, 1, 0))
    m.slab(g.buffer(.07).difference(g.buffer(-.07)), .36, "blue", bevel=.09)
    m.slab(g.buffer(-.04), .08, T("#DDF0FB"), z=.08, bevel=.03)
    for x in (-.36, 0, .36):
        m.box(x, .4, .02, .16, .06, .16, "white", .02)
    for k in (-1, 1):
        m.box(k*.9, .04, -.02, .1, .3, .2, "white", .03)


# ---------------------------------------------------------------- shirts and coats

@emoji("👕")
def t_shirt(c):
    line = "#3E6CB4"
    both(c, lambda k: (c.puff(poly((.3, .8), (.56, .72), (.95, .24), (.66, .02), (.4, .26), r=.05), "blue", .42), c.line([(.7, .08), (.9, .27)], line, .022)))
    c.puff(body(.82, -.86, .5, .52, .5, .52, .24), "blue", .32)
    c.puff(ell(0, .84, .22, .2).intersection(rbox(-1, 0, 1, .86, .01)), T("#4F7FC4"), .2)
    c.line(arc(0, .86, .26, .26, 188, 352), line, .03)
    c.line([(-.49, -.76), (.49, -.76)], line, .02)


@emoji("👚")
def blouse(c):
    line = "#B0305A"
    both(c, lambda k: (c.puff(poly((.24, .8), (.5, .74), (.86, .22), (.6, .06), (.36, .3), r=.06), "pink", .45), c.line([(.64, .12), (.81, .26)], line, .022)))
    c.puff(body(.86, -.88, .46, .46, .4, .58, .22), "pink", .32)
    c.flat(poly((-.2, .96), (.2, .96), (0, .32), r=.02), "#B0305A")
    both(c, lambda k: c.puff(poly((.12, .9), (.3, .84), (.22, .56), (0, .28), (-.02, .4), r=.03), T("#FFB4C0"), .4))
    for x in (-.24, .24):
        c.line(spline([(x*.8, -.2), (x, -.5), (x*1.25, -.8)]), line, .02)


@emoji("👔")
def necktie(c):
    c.puff(rbox(-.86, -.86, .86, .72, .14), "blue", .3)
    g = rbox(-.86, -.86, .86, .72, .14)
    for x in np.linspace(-.72, .72, 9):
        c.flat(rbox(x-.025, -.9, x+.025, .9, .01).intersection(g), "#E4F0FE")
    c.puff(poly((-.16, .52), (.16, .52), (.12, .3), (.24, -.5), (0, -.76), (-.24, -.5), (-.12, .3), r=.02), "gold", .5)
    t = poly((-.12, .3), (.12, .3), (.24, -.5), (0, -.76), (-.24, -.5))
    for y in (.24, -.02, -.28, -.54):
        c.flat(poly((-.3, y-.2), (.3, y+.08), (.3, y-.02), (-.3, y-.3)).intersection(t.buffer(-.012)), "#D06A18")
    c.puff(poly((-.16, .56), (.16, .56), (.1, .28), (-.1, .28), r=.03), "gold", .8)
    both(c, lambda k: c.puff(poly((.04, .6), (.2, .88), (.44, .84), (.56, .5), (.3, .34), r=.04), "blue", .55))
    c.puff(poly((-.3, .92), (.3, .92), (.36, .78), (.04, .6), (-.04, .6), (-.36, .78), r=.04), "indigo", .3)


def coat(c, mat, line, lapel=None, top=.9, bottom=-.92, hem=.6, cuff=None, belt=None, double=False):
    def sleeve(k):
        c.puff(poly((.26, .82), (.5, .74), (.72, .2), (.82, -.36), (.58, -.42), (.44, .1), r=.05), mat, .42)
        c.line([(.565, -.31), (.81, -.25)], line, .022)
    both(c, sleeve)
    c.puff(body(top, bottom, .46, .46, .42, hem, .2), mat, .3)
    x = .12 if double else .03
    c.line([(x, .3), (x+.01, bottom+.06)], line, .024)
    c.puff(poly((-.18, .92), (.18, .92), (.06, .5), (0, .36), (-.06, .5)), T("#FFFFFF") if lapel is None else lapel, .25)
    both(c, lambda k: c.puff(poly((.1, .95), (.3, .82), (.36, .52), (.28, .48), (.3, .4), (.04, .16), (.02, .3), (.16, .7), r=.02), mat, .5))
    if belt:
        c.puff(rbox(-.47, -.14, .47, .02, .04), belt, .5)
        c.puff(rbox(-.12, -.18, .1, .06, .03).difference(rbox(-.06, -.12, .04, 0, .01)), "crust", .5)


@emoji("🥼")
def lab_coat(c):
    line = "#929CC0"
    coat(c, "white", line, "blue")
    buttons(c, [(-.07, y) for y in (.06, -.2, -.46)], .035)
    both(c, lambda k: (c.puff(rbox(.18, -.6, .46, -.3, .03), "white", .3), c.line([(.2, -.37), (.44, -.37)], line, .02)))
    c.puff(rbox(.18, .14, .38, .36, .02), "white", .3)
    c.puff(rbox(.22, .28, .26, .46, .015), "red", .4); c.puff(rbox(.3, .28, .34, .44, .015), "indigo", .4)


@emoji("🧥")
def trench_coat(c):
    k = T("#D8A95C")
    coat(c, k, "#8E6424", "cream", belt=T("#B98742"), hem=.64, double=True)
    buttons(c, [(x, y) for x in (-.16, .22) for y in (.08, -.34, -.56)], .04, "#6E4416")
    both(c, lambda q: c.line([(.3, -.3), (.46, -.42)], "#8E6424", .03))


@emoji("🦺")
def safety_vest(c):
    g = rbox(-.68, -.88, .68, .9, .08).difference(union(ell(-.86, .62, .34, .5), ell(.86, .62, .34, .5), poly((-.26, 1.2), (.26, 1.2), (.0, .1), r=.02))).buffer(-.03).buffer(.03)
    c.puff(rbox(-.5, .1, .5, .82, .05).difference(ell(0, .9, .24, .2)), T("#C85A14"), .25)
    c.puff(g, T("#F2641E"), .32)
    for k in (-1, 1):
        for bandw, col in ((.2, "#F6F23A"), (.09, "#DCE4F4")):
            c.flat(stroke([(k*.4, 1), (k*.42, -1)], bandw).intersection(g.buffer(-.015)), col)
    for y in (-.42,):
        for w, col in ((.24, "#F6F23A"), (.11, "#DCE4F4")):
            c.flat(rbox(-1, y-w/2, 1, y+w/2, .001).intersection(g.buffer(-.015)), col)
    c.line([(0, .06), (0, -.86)], "#6A3A10", .035)
    c.puff(rbox(-.05, -.02, .05, .12, .02), "steel", .6)


@emoji("👖")
def jeans(c):
    mat, line = T("#4A74C0"), "#24407E"
    c.puff(poly((-.44, .9), (.44, .9), (.56, .2), (.6, -.9), (.13, -.9), (.02, .22), (-.02, .22), (-.13, -.9), (-.6, -.9), (-.56, .2), r=.035), mat, .42)
    both(c, lambda k: (c.puff(rbox(.1, -.95, .62, -.74, .04), T("#8FB2E8"), .5), c.line(spline([(.46, .6), (.36, .5), (.32, .76)]), "#F2B84A", .025), c.line([(.5, .4), (.53, -.68)], line, .02)))
    c.puff(rbox(-.46, .76, .46, .94, .04), mat, .4)
    for x in (-.34, -.14, .14, .34):
        c.puff(rbox(x-.03, .74, x+.03, .96, .015), mat, .5)
    c.flat(ell(0, .85, .045), "#F2C84A")
    c.line(spline([(.0, .74), (.0, .46), (-.1, .32)]), "#F2B84A", .025)


@emoji("🧣")
def scarf(c):
    line = "#A82014"
    for x, a, h in ((-.2, 8, .74), (.12, -9, .9)):
        with c.at(x, .1, 1, -a):
            c.puff(poly((-.2, .1), (.2, .1), (.24, -h+.12), (-.24, -h+.12), r=.03), "red", .4)
            for t in np.linspace(-.2, .2, 6):
                c.puff(stroke([(t, -h+.14), (t*1.1, -h-.04)], .055), "red", .8)
            for y in (-h+.3, -h+.42):
                c.flat(rbox(-.22, y-.028, .22, y+.028, .01), "#FFD0A0")
            for y in np.arange(-.02, -h+.46, -.14):
                c.line([(-.17, y), (.17, y)], line, .018)
    c.puff(ell(0, .5, .56, .4).difference(ell(0, .62, .3, .16)), "red", .5)
    c.puff(ell(0, .62, .3, .16), T("#A82014"), .2)
    for d in (.11, .24):
        c.line(arc(0, .56, .32+d, .2+d*.85, 200, 340), line, .022)
    for t in range(206, 340, 16):
        c.line([(.36*math.cos(R(t)), .54+.22*math.sin(R(t))), (.54*math.cos(R(t+3)), .5+.38*math.sin(R(t+3)))], line, .014)


def mitten_glove(c, mat, line):
    for x, h, a, y in ((-.36, .56, 14, .02), (-.12, .74, 4, .1), (.13, .72, -5, .1), (.36, .56, -15, .02)):
        c.puff(affinity.rotate(pill(x, y+h/2-.06, .145, h/2+.1), a, origin=(x, y)), mat, .8)
    c.puff(affinity.rotate(pill(.62, -.14, .155, .38), -42, origin=(.45, -.3)), mat, .8)
    c.puff(blob((-.5, .1), (0, .22), (.5, .1), (.5, -.3), (.36, -.62), (-.36, -.62), (-.5, -.3)), mat, .42)
    c.puff(rbox(-.42, -.92, .42, -.56, .08), mat, .6)
    for t in np.linspace(-.3, .3, 6):
        c.line([(t, -.88), (t, -.6)], line, .024)


@emoji("🧤")
def gloves(c):
    c.depth = -.5
    with c.at(.22, .08, .8, -16):
        mitten_glove(c, T("#357E46"), "#1C4A2A")
    c.depth = .1
    c.h[:] = 0
    with c.at(-.2, -.06, .88, 8, sx=1):
        mitten_glove(c, "green", "#236A3A")


@emoji("🧦")
def socks(c):
    g = Polygon(spline([(-.34, .9), (.16, .9), (.2, .1), (.3, -.16), (.72, -.44), (.8, -.72), (.6, -.88), (.2, -.84), (-.2, -.62), (-.36, -.3), (-.34, .3)], closed=True)).buffer(0)
    for x, y, z in ((.1, .06, -.5), (-.2, -.04, 0)):
        c.depth = z
        if z == 0:
            c.h[:] = 0
        with c.at(x, y, .94, -14):
            c.puff(g, "cream", .42)
            c.flat(union(ell(.74, -.7, .32, .34), ell(-.36, -.52, .3, .32)).intersection(g), "#EC4632")
            for y0 in (.44, .2):
                c.flat(rbox(-.6, y0-.06, .4, y0+.06, .001).intersection(g), "#EC4632")
            c.puff(rbox(-.37, .64, .19, .93, .06), "red", .6)
            for t in np.linspace(-.28, .1, 6):
                c.line([(t, .68), (t, .89)], "#8E140C", .022)


@emoji("👗")
def dress(c):
    mat, line = T("#3EC8B4"), "#167E74"
    both(c, lambda k: c.puff(stroke(spline([(.12, .4), (.24, .66), (.2, .95)]), .08), mat, .8))
    skirt = Polygon([tuple(p) for p in spline([(-.24, .06), (-.44, -.24), (-.8, -.72)])] + [tuple(p) for p in spline([(-.84, -.8), (-.6, -.9), (-.42, -.84), (-.2, -.94), (0, -.88), (.2, -.94), (.42, -.84), (.6, -.9), (.84, -.8)])]
                    + [tuple(p) for p in spline([(.8, -.72), (.44, -.24), (.24, .06)])]).buffer(0)
    c.puff(skirt, mat, .4)
    for x0, x1, y1 in ((-.14, -.5, -.8), (-.05, -.16, -.84), (.05, .18, -.84), (.14, .5, -.8)):
        c.line(spline([(x0, -.1), ((x0+x1)/2*.9, -.44), (x1, y1)]), line, .024)
    c.puff(blob((-.3, .5), (-.14, .6), (0, .42), (.14, .6), (.3, .5), (.26, .2), (.24, 0), (-.24, 0), (-.26, .2)), mat, .5)
    c.puff(rbox(-.27, -.02, .27, .12, .04), "red", .6)


def blossoms(c, spots, inside, color="#FFE27A"):
    for x, y, r in spots:
        c.flat(union(*[ell(x+r*math.cos(R(t)), y+r*math.sin(R(t)), r*.66) for t in range(18, 378, 72)]).intersection(inside), color)
        c.flat(ell(x, y, r*.42).intersection(inside), "#EC4632")


@emoji("👘")
def kimono(c):
    line = "#A8420A"
    for k in (1, -1):
        g = poly((k*.2, .82), (k*.94, .6), (k*.94, -.1), (k*.52, -.16), (k*.46, .3), r=.04)
        c.puff(g, "orange", .35)
        blossoms(c, [(k*.74, .3, .1), (k*.6, .04, .07)], g.buffer(-.02))
        c.line([(k*.88, .56), (k*.88, -.07)], line, .022)
    b = body(.86, -.94, .4, .42, .42, .48, .2)
    c.puff(b, "orange", .32)
    blossoms(c, [(-.26, -.44, .1), (.22, -.7, .12), (-.1, -.82, .07), (.3, -.36, .07), (.3, .5, .07)], b.buffer(-.02))
    c.puff(poly((-.18, .92), (.18, .92), (0, .4)), "white", .2)
    c.line([(.1, -.2), (.16, -.9)], line, .024)
    c.puff(poly((.24, .92), (.1, .94), (-.24, .2), (-.24, .06), (-.1, .06), r=.02), "red", .5)
    c.puff(poly((-.24, .92), (-.1, .94), (.24, .2), (.24, .06), (.1, .06), r=.02), "red", .5)
    c.puff(rbox(-.45, -.2, .45, .16, .04), "indigo", .4)
    c.puff(rbox(-.46, -.06, .46, .02, .02), "gold", .7)


@emoji("🥻")
def sari(c):
    line = "#8E140C"
    both(c, lambda k: c.puff(poly((.12, .84), (.34, .82), (.56, .46), (.38, .32), (.14, .5), r=.04), T("#B4242E"), .5))
    c.puff(body(.84, .2, .32, .32, .28, .3, .16), T("#B4242E"), .35)
    skirt = Polygon([tuple(p) for p in spline([(-.27, .28), (-.36, 0), (-.42, -.5), (-.48, -.92)])] + [(.48, -.92)] + [tuple(p) for p in spline([(.44, -.5), (.36, 0), (.27, .28)])]).buffer(0)
    c.puff(skirt, "orange", .42)
    for x in (-.14, -.02, .1):
        c.line(spline([(x, .1), (x*1.2, -.4), (x*1.5, -.8)]), "#B4480C", .024)
    c.flat(rbox(-1, -.86, 1, -.72, .001).intersection(skirt), "#FFD93A")
    sash = Polygon([tuple(p) for p in spline([(-.32, .24), (-.04, .42), (.06, .66), (.1, .92)])] + [tuple(p) for p in spline([(.32, .9), (.34, .4), (.47, -.1), (.48, -.62)])] + [tuple(p) for p in spline([(.24, -.56), (.22, -.1), (.02, .1), (-.32, -.02)])]).buffer(0)
    c.puff(sash, "red", .4)
    c.line(spline([(.24, -.5), (.2, -.12), (0, .06), (-.3, -.01)]), "#FFD93A", .05)
    c.line(spline([(.44, -.56), (.43, -.1), (.3, .4), (.28, .8)]), "#FFD93A", .05)
    c.line(spline([(.18, .8), (.16, .4), (.28, 0)]), line, .022)


@emoji("🩱")
def swimsuit(c):
    mat = T("#2A9AA8")
    g = Polygon([tuple(p) for p in spline([(-.36, .92), (-.38, .52), (-.38, .1), (-.42, -.2), (-.44, -.4)])] + [tuple(p) for p in spline([(-.3, -.62), (-.12, -.9)])] + [(.12, -.9)]
                + [tuple(p) for p in spline([(.12, -.9), (.3, -.62)])] + [tuple(p) for p in spline([(.44, -.4), (.42, -.2), (.38, .1), (.38, .52), (.36, .92)])] + [(.22, .92)]
                + [tuple(p) for p in spline([(.2, .92), (.16, .56), (0, .42), (-.16, .56), (-.2, .92)])]).buffer(0).buffer(-.015).buffer(.03)
    c.puff(g, mat, .55)
    for k in (-1, 1):
        c.flat(Polygon([tuple(p) for p in spline([(k*.42, .4), (k*.24, .1), (k*.26, -.2), (k*.5, -.44)])] + [(k*.8, 0)]).buffer(0).intersection(g.buffer(-.01)), "#1C5C84")
        c.line(spline([(k*.4, .4), (k*.24, .1), (k*.26, -.2), (k*.42, -.42)]), "#FFFFFF", .045)


@emoji("🩲")
def briefs(c):
    g = Polygon([(-.88, .5), (.88, .5)] + [tuple(p) for p in spline([(.8, .02), (.42, -.18), (.2, -.58)])] + [tuple(p) for p in spline([(-.2, -.58), (-.42, -.18), (-.8, .02)])]).buffer(-.03).buffer(.06).buffer(-.02)
    c.puff(g, "green", .42)
    c.puff(rbox(-.9, .32, .9, .54, .05), "white", .5)
    both(c, lambda k: c.line(spline([(.84, .02), (.48, -.16), (.25, -.54)]), "#E8F4E8", .04))
    c.line(spline([(-.16, .3), (-.2, -.1), (-.1, -.5)]), "#236A3A", .024); c.line(spline([(.16, .3), (.2, -.1), (.1, -.5)]), "#236A3A", .024)


@emoji("🩳")
def shorts(c):
    c.puff(poly((-.7, .8), (.7, .8), (.94, -.8), (.12, -.86), (.0, -.1), (-.12, -.86), (-.94, -.8), r=.05), "sun", .4)
    both(c, lambda k: (c.line([(.73, .4), (.83, -.66)], "#FFFFFF", .06), c.line([(.14, -.74), (.9, -.68)], "#C98A12", .024), c.line([(.6, .5), (.74, .1)], "#C98A12", .026)))
    c.puff(rbox(-.72, .62, .72, .88, .06), T("#F6B21A"), .5)
    c.line([(0, .6), (0, -.06)], "#C98A12", .024)
    both(c, lambda k: c.puff(stroke(spline([(.02, .72), (.1, .5), (.08, .24)]), .06), "red", .8))


@emoji("👙")
def bikini(c):
    dots = lambda g, pts: [c.flat(ell(x, y, .06).intersection(g), "#FFE23A") for x, y in pts]
    for k in (1, -1):
        c.puff(stroke(spline([(k*.34, .4), (k*.26, .7), (k*.1, .94)]), .055), "pink", .9)
        c.puff(stroke(spline([(k*.6, .1), (k*.8, .14), (k*.92, .1)]), .055), "pink", .9)
        g = Polygon(spline([(k*.04, .02), (k*.3, .5), (k*.42, .46), (k*.66, .04), (k*.4, -.1)], closed=True)).buffer(0).buffer(-.02).buffer(.03)
        c.puff(g, "pink", .7)
        dots(g.buffer(-.02), [(k*.34, .3), (k*.22, .08), (k*.48, .1), (k*.36, -.04)])
    c.puff(rbox(-.08, -.02, .08, .1, .03), "pink", .8)
    g = Polygon([(-.66, -.36)] + [(.66, -.36)] + [tuple(p) for p in spline([(.62, -.46), (.3, -.6), (.12, -.88)])] + [tuple(p) for p in spline([(-.12, -.88), (-.3, -.6), (-.62, -.46)])]).buffer(-.015).buffer(.04)
    c.puff(g, "pink", .6)
    dots(g.buffer(-.02), [(-.46, -.44), (-.2, -.46), (.06, -.44), (.32, -.46), (.54, -.42), (-.06, -.62), (.12, -.7)])
    both(c, lambda k: c.puff(rbox(.6, -.5, .74, -.3, .05), "sun", .8))


@emoji("🪭")
def folding_fan(c):
    m = Gear(c, .66, -.7, 0, (4, 0, -8), 1.02)
    n = 15
    for i in range(n):
        a0, a1 = 88+i*96/n, 88+(i+1)*96/n
        am = (a0+a1)/2
        for (p, q), mat in (((a0, am), "red"), ((am, a1), T("#C8281C"))):
            P = [[(r*math.cos(R(p+(q-p)*u)), r*math.sin(R(p+(q-p)*u)), .1*(u if mat == "red" else 1-u)) for u in (0, 1)] for r in (.62, 1.52)]
            m.surface(P, mat, .02)
        m.box(.36*math.cos(R(am)), .36*math.sin(R(am)), .02, .72, .035, .04, "crust", .01, (0, 0, am))
    m.tube([(1.45*math.cos(t), 1.45*math.sin(t), .1) for t in np.radians(np.linspace(88, 184, 40))], .03, "gold")
    for a in (88, 184):
        m.box(.74*math.cos(R(a)), .74*math.sin(R(a)), .06, 1.56, .1, .07, "crust", .02, (0, 0, a))
    m.ball(0, 0, .06, .08, "gold")


# ---------------------------------------------------------------- bags

@emoji("👛")
def purse(c):
    m = Gear(c, 0, -.06, 0, (10, -16, 0), 1)
    g = blob((-.5, .3), (0, .34), (.5, .3), (.84, -.2), (.7, -.74), (0, -.86), (-.7, -.74), (-.84, -.2))
    side = blob((-.12, .36), (.12, .36), (.36, -.3), (.34, -.8), (-.34, -.8), (-.36, -.3))
    m.carve("pink", front=g, side=side, r=.16)
    for x in (-.4, -.14, .14, .4):
        m.tube([(x, .28, .14), (x*1.25, .02, .29), (x*1.35, -.14, .33)], .012, T("#D8486E"))
    m.tube([(a, b, 0) for a, b in spline([(-.58, .16), (-.5, .4), (0, .46), (.5, .4), (.58, .16)])], .09, "gold")
    m.rod((-.08, .5, 0), (-.05, .62, 0), .04, "gold"); m.rod((.08, .5, 0), (.05, .62, 0), .04, "gold")
    m.ball(-.09, .7, .03, .11, "gold"); m.ball(.09, .7, -.03, .11, "gold")


@emoji("👜")
def handbag(c):
    m = Gear(c, 0, -.08, 0, (12, -22, 0), .98)
    k = T("#B5723C")
    m.carve(k, front=poly((-.62, .26), (.62, .26), (.86, -.78), (-.86, -.78), r=.08), side=poly((-.12, .28), (.12, .28), (.36, -.8), (-.36, -.8), r=.06), r=.06)
    m.tube([(a, b, .0) for a, b in [(-.5, .24), (0, .27), (.5, .24)]], .035, "gold")
    for z, q in ((.2, T("#8A5226")), (-.16, T("#6E3E1C"))):
        m.tube([(a, b, z*(1-.4*max(0, b-.2))) for a, b in spline([(-.36, .02), (-.36, .4), (-.24, .78), (0, .9), (.24, .78), (.36, .4), (.36, .02)])], .055, q)
    for x in (-.36, .36):
        m.box(x, .0, .27, .2, .24, .07, T("#8A5226"), .03, (-12, 0, 0)); m.box(x, .02, .31, .12, .12, .05, "gold", .02, (-12, 0, 0))
    m.tube([(a, -.52, .335) for a in np.linspace(-.76, .76, 8)], .016, "hair")


@emoji("👝")
def clutch(c):
    m = Gear(c, 0, -.02, 0, (18, -30, 0), 1)
    k = T("#D09A56")
    m.carve(k, front=rbox(-.8, -.6, .8, .5, .12), side=blob((0, .52), (.2, .4), (.42, -.1), (.42, -.5), (0, -.6), (-.42, -.5), (-.42, -.1), (-.2, .4)), r=.12)
    m.tube([(a, .515, 0) for a in np.linspace(-.72, .72, 8)], .05, "gold")
    m.tube(spline([(.7, .52, 0), (.86, .46, .06), (.9, .28, .1), (.86, .1, .12)]), .035, "red")
    m.ball(.86, .08, .12, .07, "red")
    for y in (-.32,):
        m.tube([(a, y, .43) for a in np.linspace(-.72, .72, 8)], .014, "hair")


def shopping_bag(m, mat, marks, handle, x, z, s=1.0):
    ob = m.box(x, -.3*s, z, 1.0*s, 1.24*s, .4*s, mat, .02)
    ob2 = m.slab(rbox(-.49*s, -.61*s, .49*s, .61*s, .01), .02, mat, loc=(x, -.3*s, z+.2*s), bevel=.004)
    m.print(ob2, marks, (-.49*s, -.61*s, .49*s, .61*s))
    for d in (.17, -.17):
        m.tube([(x+a*s, b*s, z+d*s) for a, b in spline([(-.24, .22), (-.22, .56), (0, .72), (.22, .56), (.24, .22)])], .03*s, handle)
    m.box(x, .325*s, z, .92*s, .012, .32*s, "coffee", .002)


@emoji("🛍️")
def shopping_bags(c):
    m = Gear(c, -0.06, -.02, 0, (14, -26, 0), 0.931)
    stripes_ = [(rbox(-.5, y-.045, .5, y+.045, .001), "#EC8A1C") for y in np.linspace(-.54, .54, 6)]
    shopping_bag(m, "sun", stripes_, "orange", .42, -.5, 1.0)
    dots = [(union(*[ell(x+(.11 if j % 2 else 0), y, .035) for j, y in enumerate(np.linspace(-.5, .5, 8)) for x in np.linspace(-.44, .33, 4)]), "#FFFFFF")]
    shopping_bag(m, "pink", dots, "purple", -.4, .1, 1.0)


@emoji("🎒")
def backpack(c):
    m = Gear(c, -.02, 0, 0, (10, -24, 0), .98)
    m.carve("red", front=blob((-.5, .56), (0, .84), (.5, .56), (.62, -.1), (.6, -.8), (0, -.88), (-.6, -.8), (-.62, -.1)), side=rbox(-.34, -.9, .34, .86, .24), r=.14)
    m.carve("red", front=blob((-.4, .02), (0, .1), (.4, .02), (.46, -.4), (.42, -.76), (0, -.82), (-.42, -.76), (-.46, -.4)), depth=.44, r=.12, z=.28)
    m.tube([(a, b, .345+.02*0) for a, b in spline([(-.53, .1), (-.42, .52), (0, .7), (.42, .52), (.53, .1)])], .026, "sun")
    m.tube([(a, b, .5) for a, b in spline([(-.34, -.12), (0, -.06), (.34, -.12)])], .024, "sun")
    m.rod((.34, -.12, .5), (.34, -.3, .52), .03, "sun")
    m.tube([(a, b, 0) for a, b in spline([(-.16, .8), (-.12, .96), (.12, .96), (.16, .8)])], .05, "dark")
    for k in (-1, 1):
        m.tube(spline([(k*.44, .5, -.3), (k*.74, .24, -.44), (k*.78, -.3, -.42), (k*.56, -.74, -.28)]), .065, T("#A8261A"))
    m.box(0, -.4, .5, .3, .16, .05, "white", .02)


# ---------------------------------------------------------------- shoes (side view, toe to the right)

FOOT = blob((-.86, 0), (-.7, .2), (-.2, .19), (.35, .3), (.75, .25), (.92, 0), (.75, -.25), (.35, -.3), (-.2, -.19), (-.7, -.2))


def sole(m, mat, y0, y1, foot=FOOT, grow=.03, **kw):
    g = foot.buffer(grow)
    x0, _, x1, _ = g.bounds
    return m.carve(mat, front=kw.pop("front", None) or rbox(x0-.1, y0, x1+.1, y1, .01), top=g, r=.03, **kw)


def eyelets(m, pts, w, mat, r=.028):
    """Laces across the instep, at points (x, y) of the ridge."""
    for x, y in pts:
        m.tube(spline([(x, y-.1, -w), (x+.01, y+.01, -w*.5), (x+.01, y+.03, 0), (x+.01, y+.01, w*.5), (x, y-.1, w)], n=6), r, mat)


@emoji("👞")
def mans_shoe(c):
    m = Gear(c, -.02, .08, 0, (26, -36, 0), 1.06)
    k = T("#A85A30")
    up = blob((-.84, .42), (-.9, .0), (-.86, -.36), (0, -.4), (.88, -.4), (.95, -.22), (.8, -.04), (.42, .08), (.14, .26), (-.1, .44), (-.45, .4))
    m.carve(k, front=up, top=FOOT, r=.2, holes=[((-.46, .5, 0), (.32, .4, .15))])
    m.ball(-.46, .12, 0, (.28, .08, .12), "cream")
    sole(m, "coffee", -.46, -.36)
    sole(m, "coffee", -.62, -.42, front=rbox(-1, -.62, -.42, -.42, .01))
    eyelets(m, ((-.02, .38), (.12, .28), (.26, .19)), .16, "coffee")
    m.tube(spline([(.5, -.3, .3), (.52, -.05, .22), (.5, .04, 0), (.52, -.05, -.22)]), .014, "coffee")


@emoji("👟")
def sneaker(c):
    m = Gear(c, -.02, .06, 0, (26, -36, 0), 1.06)
    up = blob((-.86, .5), (-.88, .1), (-.86, -.3), (0, -.36), (.88, -.36), (.93, -.18), (.76, .02), (.42, .12), (.14, .32), (-.08, .5), (-.44, .36))
    ob = m.carve("white", front=up, top=FOOT, r=.2, holes=[((-.46, .54, 0), (.32, .42, .15))])
    m.print(ob, [(poly((-.95, -.4), (-.5, -.4), (-.56, .0), (-.98, .1)), "#5F92E0"), (blob((.62, -.4), (.66, -.1), (.8, .1), (1.1, .1), (1.1, -.4)), "#5F92E0"),
                 (union(*[poly((x, .22), (x+.1, .24), (x+.22, -.34), (x+.1, -.34)) for x in (-.24, -.04, .16)]), "#EC4632")])
    m.ball(-.46, .12, 0, (.28, .08, .12), "indigo")
    sole(m, "white", -.5, -.3, grow=.05, front=blob((-1, -.24), (-.4, -.32), (.4, -.32), (1.0, -.22), (1.0, -.42), (.8, -.54), (-.2, -.54), (-.9, -.54), (-1.0, -.42)))
    sole(m, "blue", -.6, -.5, grow=.03)
    eyelets(m, ((-.02, .43), (.11, .34), (.24, .25), (.37, .18)), .15, "blue")


@emoji("🥾")
def hiking_boot(c):
    m = Gear(c, 0, -.08, 0, (18, -34, 0), 1.0)
    k = T("#9A6A42")
    up = blob((-.8, .92), (-.36, .98), (-.02, .9), (.04, .5), (.2, .2), (.56, .04), (.84, -.06), (.92, -.3), (.86, -.5), (0, -.54), (-.8, -.52), (-.84, 0))
    top = blob((-.86, 0), (-.7, .27), (-.2, .28), (.35, .32), (.75, .27), (.92, 0), (.75, -.27), (.35, -.32), (-.2, -.28), (-.7, -.27))
    ob = m.carve(k, front=up, top=top, r=.2, holes=[((-.4, 1.06, 0), (.3, .32, .17))])
    m.print(ob, [(blob((.5, -.6), (.56, -.2), (.74, .1), (1.1, .1), (1.1, -.6)), "#4A4250"), (blob((-1, -.6), (-.98, -.1), (-.66, -.1), (-.5, -.6)), "#4A4250"), (rbox(-1, .7, .2, .78, .01), "#F0A030")])
    m.ball(-.4, .74, 0, (.28, .06, .16), "coffee")
    sole(m, "orange", -.6, -.5, foot=top, grow=.03)
    sole(m, "dark", -.8, -.58, foot=top, grow=.05, front=union(rbox(-1, -.72, 1.1, -.56, .02), *[rbox(x, -.82, x+.16, -.6, .02) for x in np.linspace(-.92, .74, 8)]))
    eyelets(m, ((.02, .74), (.05, .56), (.12, .38), (.26, .23), (.42, .14)), .19, "water", .034)


@emoji("🥿")
def flat_shoe(c):
    m = Gear(c, 0, .04, 0, (30, -36, 0), 1.08)
    up = blob((-.82, .22), (-.9, .0), (-.86, -.24), (0, -.28), (.88, -.28), (.95, -.16), (.8, .0), (.5, .1), (.2, .02), (-.3, -.02))
    m.carve(T("#4A78D0"), front=up, top=FOOT, r=.16, holes=[((-.24, .24, 0), (.56, .38, .17))])
    m.ball(-.24, -.12, 0, (.5, .04, .16), "cream")
    sole(m, "coffee", -.33, -.25); sole(m, "coffee", -.44, -.3, front=rbox(-1, -.44, -.5, -.3, .01))
    b = [m]
    for k in (-1, 1):
        m.ball(.5, .16, k*.09, (.07, .06, .1), "red")
    m.ball(.5, .17, 0, .05, "red")


@emoji("👠")
def high_heel(c):
    m = Gear(c, -.02, .06, 0, (22, -36, 0), 1.0)
    up = Polygon([tuple(p) for p in spline([(-.72, .84), (-.82, .5), (-.74, .16), (-.4, -.02), (-.02, -.38), (.26, -.72), (.5, -.86), (.88, -.88), (.96, -.8), (.8, -.6), (.44, -.36), (.16, -.02), (-.1, .22), (-.42, .42), (-.6, .8)], closed=True)]).buffer(0)
    top = blob((-.86, 0), (-.7, .17), (-.2, .16), (.35, .27), (.72, .2), (.97, 0), (.72, -.2), (.35, -.27), (-.2, -.16), (-.7, -.17))
    body, plan = field2(up), field2(top)
    scoop, inner = field2(affinity.translate(up, .09, .15).intersection(rbox(-2, -2, .42, 2, .01)).buffer(-.02).buffer(.02)), field2(top.buffer(-.045))

    def f(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        return smax(smax(body(x, y), plan(x, z), .1), -smax(scoop(x, y), inner(x, z), .06), .025)
    m.clay(f, (-.95, -.95, -.32), (1.0, .95, .32), "red", .018)
    line = np.array(spline([(-.5, .5), (-.36, .28), (-.02, .06), (.2, -.19), (.4, -.4)]))
    m.surface([[(x, y+.02, w*k) for (x, y), w in zip(line, np.interp(line[:, 0], [-.5, -.2, .1, .4], [.1, .115, .16, .2]))] for k in (1, .5, 0, -.5, -1)], "cream", .02)
    m.carve("dark", front=blob((-.8, .24), (-.74, -.2), (-.68, -.9), (-.58, -.9), (-.5, -.3), (-.36, .02), (-.5, .16)), depth=.24, r=.06)


@emoji("👡")
def sandal(c):
    m = Gear(c, 0, .0, 0, (18, -30, 0), 1.02)
    k = T("#E8B888")
    curve = [(-.8, .12), (-.44, .06), (-.02, -.26), (.36, -.52), (.88, -.52)]
    s = Polygon([tuple(p) for p in spline(curve)] + [tuple(p) for p in spline([(.94, -.62), (.36, -.66), (0, -.42), (-.42, -.1), (-.8, -.02)])]).buffer(0)
    top = FOOT
    m.carve(k, front=s.buffer(.02), top=top, r=.03)
    sole(m, "crust", -.8, -.6, front=Polygon([tuple(p) for p in spline([(.96, -.64), (.36, -.68), (0, -.44), (-.1, -.42)])] + [(.1, -.78), (.96, -.78)]).buffer(0))
    m.carve("crust", front=poly((-.86, .0), (-.4, -.1), (-.36, -.2), (-.46, -.8), (-.8, -.8), r=.03), top=top, r=.04)
    for x0, x1, h in ((.28, .66, .34),):
        a = np.linspace(-1.25, 1.25, 26)
        P = [[(x0+(x1-x0)*u, -.6+.04*(1-u)*3+(h+.12*(1-u))*math.cos(t), .33*math.sin(t)) for u in np.linspace(0, 1, 6)][::1] for t in a]
        m.surface(P, "red", .06)
    m.tube(spline([(-.6, .1, .2), (-.66, .42, .2), (-.76, .5, 0), (-.66, .42, -.2), (-.6, .1, -.2)]), .05, "red")
    m.tube(spline([(-.66, .4, .2), (-.42, .46, .18), (-.3, .48, 0), (-.42, .46, -.18), (-.66, .4, -.2)]), .045, "red")


@emoji("👢")
def womans_boot(c):
    m = Gear(c, -.02, .0, 0, (8, -26, 0), 1.0)
    k = T("#D8A05C")
    up = Polygon([tuple(p) for p in spline([(-.6, .92), (-.58, .2), (-.52, -.2), (-.62, -.4), (-.5, -.56), (-.1, -.6), (.3, -.82), (.72, -.84), (.82, -.72), (.66, -.54), (.3, -.38), (.06, -.12), (.1, .3), (.16, .92)], closed=True)]).buffer(0)
    top = blob((-.7, 0), (-.5, .27), (-.1, .28), (.35, .24), (.7, .2), (.86, 0), (.7, -.2), (.35, -.24), (-.1, -.28), (-.5, -.27))
    m.carve(k, front=up, top=top, r=.14, holes=[((-.22, 1.0, 0), (.32, .26, .2))])
    m.ball(-.22, .8, 0, (.29, .06, .18), "coffee")
    m.carve("coffee", front=poly((-.62, -.48), (-.2, -.6), (-.26, -.94), (-.58, -.94), r=.03), top=top, r=.04)
    m.carve("coffee", front=Polygon([tuple(p) for p in spline([(-.2, -.62), (.28, -.84), (.86, -.8)])] + [(.86, -.94), (.24, -.94)]).buffer(0), top=top.buffer(.02), r=.03)
    m.tube([(-.4, y, .27+.0*y) for y in np.linspace(.0, .86, 10)], .02, "gold"); m.box(-.4, .74, .31, .07, .14, .04, "gold", .015)


@emoji("🩰")
def ballet_shoes(c):
    for x, a, z, sx in ((.38, -8, -.3, 1), (-.32, 10, .3, 1)):
        m = Gear(c, x, -.02, z, (0, 0, a), .98)
        foot = blob((0, .7), (.24, .56), (.27, .1), (.2, -.5), (.1, -.86), (-.1, -.86), (-.2, -.5), (-.27, .1), (-.24, .56))
        m.carve("pink", front=foot, side=blob((-.1, .72), (.16, .74), (.26, .2), (.24, -.5), (.12, -.88), (-.1, -.88), (-.2, -.2)), r=.1, holes=[((0, .24, .32), (.17, .44, .3))])
        m.ball(0, .24, .0, (.17, .4, .05), T("#F9C8B4"))
        for p in ([(-.23, .3, .1), (-.02, .46, .3), (.24, .74, .08)], [(.23, .3, .1), (.02, .46, .3), (-.24, .74, .08)]):
            m.band(spline(p), .08, "pink", .03, up=(0, 1, .5))
        k = 1 if x > 0 else -1
        p = spline([(k*.2, .66, .06), (k*.36, .86, .1), (k*.18, .96, .1), (k*.06, .84, .1), (k*.3, .7, .16), (k*.44, .3, .1)], n=10)
        m.band(p, .075, "pink", .025, up=(.3, .2, 1))
        m.tube([(a_, b_, .17) for a_, b_ in arc(0, -.24, .1, .06, 200, 340)], .02, "red")


@emoji("🩴")
def flip_flop(c):
    m = Gear(c, 0, .0, 0, (64, 0, 38), 1.04)
    foot = blob((0, 1.0), (.3, .9), (.42, .5), (.3, .0), (.3, -.5), (.24, -.86), (0, -.98), (-.24, -.86), (-.3, -.5), (-.28, .0), (-.4, .5), (-.28, .9))
    foot = affinity.scale(foot, 1.22, 1, origin=(0, 0))
    m.carve(T("#46B8A8"), front=None, top=affinity.scale(foot, 1, -1, origin=(0, 0)), side=rbox(-2, -.1, 2, .06, .02), r=.03)
    m.carve("white", front=None, top=affinity.scale(foot, 1, -1, origin=(0, 0)).buffer(.015), side=rbox(-2, -.17, 2, -.09, .01), r=.02)
    for k in (-1, 1):
        p = spline([(0, .04, -.52), (k*.12, .22, -.34), (k*.36, .24, .0), (k*.42, .0, .32)])
        m.tube(p, list(np.linspace(.06, .085, len(p))), "indigo")
    m.ball(0, .08, -.54, .08, "indigo")


# ---------------------------------------------------------------- comb, hats

@emoji("🪮")
def hair_pick(c):
    m = Gear(c, .02, .02, 0, (0, -14, -40), 1)
    top = blob((-.46, .12), (-.3, .3), (-.12, .5), (-.12, .74), (0, 1.0), (.12, .74), (.12, .5), (.3, .3), (.46, .12), (.46, -.1), (0, -.14), (-.46, -.1)).difference(ell(0, .8, .055, .09))
    top = union(top, ell(0, .82, .17, .2)).difference(ell(0, .84, .07))
    tines = [poly((x-.032, 0), (x+.032, 0), (x+.012, -1.0+abs(x)*.15), (x-.012, -1.0+abs(x)*.15), r=.01) for x in np.linspace(-.42, .42, 9)]
    m.slab(top, .13, T("#5A5F7E"), bevel=.045)
    m.slab(union(*tines), .09, T("#5A5F7E"), bevel=.03)


@emoji("👑")
def crown(c):
    m = Gear(c, 0, -.02, 0, (18, 0, 0), 1)
    n = 200
    a = np.linspace(0, 2*math.pi, n, endpoint=False)
    k = np.abs(((a/(2*math.pi)*8+.5) % 1)*2-1)            # 1 between points, 0 at a point
    tip = .62-.62*k**.8
    ring = lambda r, y: np.c_[r*np.sin(a), y, r*np.cos(a)]
    m.loft([ring(.66, np.full(n, -.5)), ring(.7, np.full(n, -.5)), ring(.7+.18*(tip+.4)/1.0, tip), ring(.66+.18*(tip+.4)/1.0, tip), ring(.66, np.full(n, -.49))], "gold", sharp=60)
    m.ring(0, -.5, 0, .7, .075, "gold"); m.ring(0, -.2, 0, .745, .035, "gold")
    for i in range(8):
        t = 2*math.pi*i/8
        m.ball(.885*math.sin(t), .68, .885*math.cos(t), .085, "sun")
    for i, q in enumerate((-72, -36, 0, 36, 72)):
        t = R(q)
        m.ball(.72*math.sin(t), -.35, .72*math.cos(t), (.11, .1, .06) if i % 2 == 0 else (.085, .085, .05), ("red", "blue", "green", "blue", "red")[i], (0, q, 0))


@emoji("👒")
def womans_hat(c):
    m = Gear(c, 0, .0, 0, (30, 0, -6), 1)
    m.lathe([(.4, -.14), (.92, -.2), (.95, -.15), (.6, -.06), (.48, 0), (.45, .3), (.3, .48), (.01, .52)], "cream", bevel=.01, smooth=70, n=96)
    for r in (.62, .78):
        m.ring(0, -.045-.13*(r-.6)/.3, 0, r, .014, "crust")
    m.lathe([(.49, -.05), (.485, .12), (.47, .13)], "red", bevel=.01)
    b = Gear(c, .02, -.3, .62, (8, 0, 0))
    bow(b, "red", .62, False)


@emoji("🎩")
def top_hat(c):
    m = Gear(c, 0, -.02, 0, (18, 0, 0), 1)
    k = T("#3A3C4C")
    a = np.linspace(0, 2*math.pi, 96, endpoint=False)
    lift = .1*np.cos(2*a+math.pi)
    m.loft([np.c_[r*np.sin(a), y+lift*w, r*.86*np.cos(a)] for r, y, w in ((.5, -.62, .3), (.88, -.66, 1), (.93, -.6, 1), (.88, -.56, 1), (.56, -.54, .2))], k, sharp=60)
    m.lathe([(.56, -.6), (.53, -.2), (.6, .72), (.62, .8), (.58, .84), (.01, .82)], k, scale=(1, 1, .9), bevel=.02, smooth=50, n=96)
    m.lathe([(.585, -.55), (.56, -.28), (.55, -.24)], "red", scale=(1, 1, .9), bevel=.01, n=96)


@emoji("🎓")
def graduation_cap(c):
    m = Gear(c, 0, .06, 0, (30, 0, 0), 1)
    k = T("#3A3C4C")
    m.lathe([(.5, -.56), (.52, -.1), (.02, -.05)], k, bevel=.03)
    m.box(0, .06, 0, 1.36, .09, 1.36, k, .02, (0, 45, 0))
    m.ball(0, .13, 0, (.08, .04, .08), "sun")
    m.tube(spline([(0, .13, 0), (-.4, .13, .22), (-.66, .1, .34), (-.7, -.1, .37), (-.7, -.4, .37)]), .026, "sun")
    m.ball(-.7, -.42, .37, .075, "sun"); m.lathe([(.06, 0), (.11, -.34), (.1, -.35)][::-1], "sun", (-.7, -.44, .37), bevel=.02)


@emoji("🧢")
def billed_cap(c):
    m = Gear(c, -.1, .02, 0, (14, 36, 0), 1)

    def f(P):
        d = ellipsoid(P, (0, -.24, 0), (.66, .72, .74))
        return smax(d, -.26-P[..., 1], .04)
    m.clay(f, (-.8, -.4, -.85), (.8, .6, .85), "blue")

    a = np.linspace(-1.2, 1.2, 40)
    P = []
    for t in np.linspace(1, 0, 14):
        P.append([(.66*math.sin(q)*(1+.0*t), -.24-.16*(math.sin(q)**2)*(.4+t*.6)-.06*t, .72*math.cos(q)+t*.72*math.cos(q*.92)**.7) for q in a])
    m.surface(P, "blue", .06)
    for q in (0, 60, 120):
        t = np.linspace(0, math.pi, 40)
        r = R(q)
        m.tube([(.665*math.cos(u)*math.sin(r), -.24+.725*math.sin(u), .745*math.cos(u)*math.cos(r)) for u in t], .012, T("#4A78C4"))
    m.ball(0, .49, 0, (.08, .05, .08), "blue")


@emoji("🪖")
def military_helmet(c):
    m = Gear(c, 0, .02, 0, (10, -24, 0), 1)
    k = T("#6E8A4A")

    def f(P):
        d = ellipsoid(P, (0, -.1, 0), (.74, .82, .84))
        d = np.minimum(d, 9)
        rim = -.12 + .1*np.clip(P[..., 2], -1, 1) - .12*np.exp(-((np.abs(P[..., 0])-.7)/.25)**2)
        d = smax(d, rim-P[..., 1], .03)
        return smax(d, -ellipsoid(P, (0, -.16, 0), (.66, .72, .76)), .02)
    m.clay(f, (-.9, -.5, -1), (.9, .85, 1), k)
    a = np.linspace(0, 2*math.pi, 80)
    m.tube([(.75*math.sin(t), -.12+.1*.85*math.cos(t)-.12*math.exp(-((abs(.74*math.sin(t))-.7)/.25)**2)+.0, .85*math.cos(t)) for t in a[:-1]], .035, T("#4E6434"), True)
    m.tube([(.735*math.sin(t), .1+.06*math.cos(t), .83*math.cos(t)) for t in a[:-1]], .05, "hair", True)
    for s in (-1, 1):
        m.band(spline([(s*.68, -.2, .1), (s*.56, -.56, .3), (s*.2, -.86, .44), (0, -.88, .46)]), .1, "hair", .04, up=(0, .3, 1))
    m.ball(0, -.86, .47, (.2, .1, .08), "hair")


@emoji("⛑️")
def rescue_helmet(c):
    m = Gear(c, 0, .1, 0, (12, -18, 0), 1)

    def f(P):
        d = ellipsoid(P, (0, -.12, 0), (.76, .84, .84))
        return smax(d, -.14-P[..., 1], .03)
    m.clay(f, (-.9, -.3, -.95), (.9, .85, .95), "red")
    m.lathe([(.7, -.22), (.92, -.2), (.95, -.16), (.9, -.11), (.7, -.08)], "red", scale=(.93, 1, 1.02), bevel=.01, n=96)
    z = Gear(c, -.02, .36, .9, (-18, -18, 0))
    z.slab(union(rbox(-.26, -.09, .26, .09, .02), rbox(-.09, -.26, .09, .26, .02)), .08, "white", bevel=.025)
    for s in (-1, 1):
        m.band(spline([(s*.7, -.16, .2), (s*.6, -.6, .34), (s*.24, -.92, .46), (0, -.94, .47)]), .09, "dark", .04, up=(0, .3, 1))
    m.box(.0, -.93, .5, .2, .14, .08, "steel", .02)


# ---------------------------------------------------------------- jewellery

@emoji("📿")
def prayer_beads(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0), 1)
    p = spline([(-.1, -.4), (-.5, -.1), (-.8, .3), (-.6, .72), (-.1, .84), (.4, .78), (.82, .5), (.76, .06), (.34, -.08), (.1, -.3)], n=20)
    q = resample(p, 27)
    m.tube([tuple(v) for v in q], .014, "cream")
    for i, (x, y, z) in enumerate(q):
        m.ball(x, y, .04*math.sin(i*2), .088, T("#A8324A") if i % 7 else "gold")
    m.ball(.0, -.46, .02, .13, "gold"); m.rod((0, -.54, 0), (.1, -.62, 0), .05, "red")
    m.turned((.08, -.6, 0), (.4, -.92, 0), [(.05, 0), (.1, .06), (.08, .12), (.17, .42), (.02, .42)], "red", bevel=.015)
    for i in range(7):
        t = (i-3)/3
        a = np.array((.28+.02*i, -.76-.015*i, .13))
        m.rod((.18-t*.06, -.68-t*.06, .1*math.cos(t)), (.37-t*.1, -.88-t*.1, .15*math.cos(t)), .012, T("#B4281C"), n=8, bevel=0)


@emoji("💄")
def lipstick(c):
    m = Gear(c, 0, -.02, 0, (14, 0, 8), 1)
    m.lathe([(.36, -.94), (.36, -.34)], "dark", bevel=.03)
    m.lathe([(.3, -.36), (.3, .06)], "gold", bevel=.02)
    m.lathe([(.32, -.34), (.32, -.26)], "gold", bevel=.02)

    def f(P):
        d = np.hypot(P[..., 0], P[..., 2])-.24
        d = smax(d, -P[..., 1], .01)
        d = smax(d, (P[..., 1]-.76)*.8 + (P[..., 0])*.62 + np.clip(P[..., 2], 0, 1)*.5, .04)
        return smax(d, P[..., 1]-.94, .06)
    m.clay(f, (-.3, -.05, -.3), (.3, 1.0, .3), "red", .016)


def brilliant(m, x, y, z, s, mat="water", flat=False):
    """Cut stone, table up. Facets stay sharp."""
    n = 8
    a = np.linspace(0, 2*math.pi, n, endpoint=False)
    rg = lambda r, h, o=0: np.c_[r*np.sin(a+o), np.full(n, h), r*np.cos(a+o)]
    o = math.pi/n
    P = [rg(.56, .42), rg(.86, .24, o), rg(1, .05), rg(.62, -.42, o)]
    v = np.r_[P[0], P[1], P[2], P[3], [(0, -.98, 0)]]*s + (x, y, z)
    f = [tuple(range(n))]
    for i in range(n):
        j = (i+1) % n
        f += [(i, n+i, j), (j, n+i, n+j), (n+i, 2*n+i, 2*n+j), (n+i, 2*n+j, n+j), (n+i, 2*n+i, 2*n+j)][:4]
        f += [(2*n+i, 3*n+i, 2*n+j), (2*n+j, 3*n+i, 3*n+j), (3*n+i, 4*n, 3*n+j)]
    me = bpy.data.meshes.new("gem")
    me.from_pydata(v.tolist(), [], f)
    import bmesh
    bm = bmesh.new(); bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me); bm.free()
    ob = m._link(me, [mat, T("#A6E0FC"), T("#4E9EE4"), T("#D6F3FF")])
    for i, q in enumerate(ob.data.polygons):
        nx, ny, nz = q.normal
        q.material_index = 3 if ny > .95 else (i*5+(1 if nx < 0 else 0)) % 4 if ny > 0 else (0, 1, 2, 0, 1)[(i*3) % 5]
    return ob


@emoji("💎")
def gem(c):
    m = Gear(c, 0, .18, 0, (10, 12, 0), .93)
    brilliant(m, 0, 0, 0, 1.0)


@emoji("💍")
def ring_(c):
    m = Gear(c, -.04, -.06, 0, (0, -34, -14), 1.05)
    a = np.linspace(0, 2*math.pi, 90, endpoint=False)
    m.loft([np.c_[r*np.cos(a), -.3+r*np.sin(a), np.full(90, z)] for r, z in ((.5, -.1), (.6, -.12), (.63, 0), (.6, .12), (.5, .1), (.48, 0), (.5, -.1))], "gold", caps=False, sharp=70)
    for t in range(45, 405, 90):
        m.tube([(0, .3, 0), (.16*math.cos(R(t)), .44, .16*math.sin(R(t))), (.23*math.cos(R(t)), .7, .23*math.sin(R(t)))], .04, "gold")
    g = Gear(c, .11, .56, .0, (24, 0, -14), 1)
    brilliant(g, 0, 0, 0, .46)
