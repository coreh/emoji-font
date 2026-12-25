from emojikit.palette import tint
from emojikit.palette import INK, LINES, WHITE
from emojikit.parts import *
from emojikit.shapes import *
from emojikit import props
from emojikit.gear import *
from emojikit.gear import T
from . import emoji

for _ch, _mat in {"❤": "red", "🧡": "orange", "💛": "gold", "💚": "green", "💙": tint("#3F78EA"), "💜": "purple", "🖤": "dark", "🤍": "white"}.items():
    emoji(_ch)(lambda c, m=_mat: heart_shape(c, 0, -.02, .9, mat=m))

@emoji("💔")
def broken_heart(c):
    crack = [(.04, 1.2), (.04, .62), (-.1, .3), (.1, .08), (-.08, -.2), (.06, -.42), (0, -1.2)]
    h = heart(0, 0, .86)
    left = poly((-2, 1.2), *crack, (-2, -1.2)); right = poly((2, 1.2), *crack, (2, -1.2))
    for half, x, rot in ((left, -.08, 7), (right, .08, -7)):
        with c.at(x, 0, 1, rot):
            c.puff(h.intersection(half), "red", .75)
    c.soft(-.5, .4, .22, .17, WHITE, .75)

@emoji("❤‍🔥")
def heart_on_fire(c):
    with c.at(.06, .08):
        flame(c, "flame", "sun")
    heart_shape(c, 0, -.36, .56)

@emoji("🔥")
def fire(c): flame(c)

@emoji("⭐")
def star_(c): star_shape(c, 0, -.04, .95)

@emoji("🌙")
def moon(c):
    m = ell(-.06, 0, .86).difference(ell(.36, .24, .74)).buffer(-.02).buffer(.02)
    c.puff(m, "lavender", .9)
    c.line(arc(-.5, .04, .07, .06, 195, 345), LINES["lavender"], .045, .4)
    c.line(arc(-.38, -.28, .14, .1, 200, 320), LINES["lavender"], .045, .4)

@emoji("☀")
def sun(c): props.sun(c)

@emoji("💡")
def bulb(c): props.bulb(c)

@emoji("🎁")
def gift(c): props.gift(c)

@emoji("☕")
def coffee(c): props.cup(c)

@emoji("🌹")
def rose(c): props.rose(c)

@emoji("✉")
def envelope(c): props.envelope(c)

@emoji("🎵")
def note(c): props.note(c)

@emoji("🐱")
def cat(c):
    for s in (-1, 1):
        c.puff(poly((s*.78, .92), (s*.18, .6), (s*.74, .1), r=.05), "dark", .8)
        c.puff(poly((s*.66, .74), (s*.36, .56), (s*.64, .32), r=.03), "pink", .6)
    face = blob((-.42, .62), (0, .56), (.42, .62), (.78, .2), (.74, -.36), (.4, -.74), (0, -.82), (-.4, -.74), (-.74, -.36), (-.78, .2))
    c.puff(face, "fur", .9)
    for s in (-1, 1):
        c.flat(blob((s*.05, .62), (s*.42, .66), (s*.8, .3), (s*.72, -.1), (s*.44, -.08), (s*.14, .2)).intersection(face), "#1E1E26")
    with c.at(0, -.08, 1.08):
        eyes(c, (0, -.6), h=.95)
    c.puff(poly((-.1, -.2), (.1, -.2), (0, -.32), r=.025), "pink")
    c.line(arc(-.12, -.38, .12, .11, 190, 360), INK, .042); c.line(arc(.12, -.38, .12, .11, 180, 350), INK, .042)
    for s in (-1, 1):
        for y0, y1 in ((-.26, -.18), (-.36, -.4)):
            c.line([(s*.42, y0), (s*.92, y1)], "#30303C", .028, .5)

@emoji("🎂")
def cake(c): props.cake(c)

@emoji("🍕")
def pizza(c): props.pizza(c)


# ---------------------------------------------------------------- computers

DARK = "#484C66"


@emoji("🔋")
def battery(c): cell(c, 1.0, "green")

@emoji("🪫")
def low_battery(c): cell(c, .24, "red")


def cell(c, level, mat):
    m = Gear(c, 0, -.02, 0, (16, 0, -14), .95)
    m.lathe([(.18, .74), (.18, .9), (.15, .93), (.02, .93)], "steel", bevel=.02)
    m.lathe([(.44, .7), (.42, .78), (.02, .78)], "steel", bevel=.02)
    m.lathe([(.44, -.9), (.44, -.8)], "steel", bevel=.02)
    top = -.78+1.46*level
    if level < 1:
        m.lathe([(.45, -.82), (.45, top)], mat, bevel=.02)
        m.lathe([(.45, top+.01), (.45, .7)], T("#EDF1FC"), bevel=.02)
    else:
        m.lathe([(.45, -.82), (.45, .7)], mat, bevel=.02)
    for y in (-.8, .68):
        m.lathe([(.455, y-.045), (.47, y-.03), (.47, y+.03), (.455, y+.045)], T(DARK), bevel=.01)
    bolt = poly((.08, .36), (-.24, -.06), (-.03, -.06), (-.08, -.36), (.24, .06), (.03, .06), r=.012)
    m.slab(affinity.scale(bolt, 1.1, 1.1, origin=(0, 0)), .06, "sun" if level == 1 else "red", loc=(0, .1 if level < 1 else 0, .46), bevel=.02)


@emoji("🔌")
def plug(c):
    m = Gear(c, 0, 0, 0, (8, -24, 40), 1)
    k = T(DARK)
    for x in (-.17, .17):
        m.box(x, .74, 0, .1, .5, .05, "gold", .015)
    m.carve(k, front=blob((-.4, .5), (0, .54), (.4, .5), (.38, .1), (.2, -.2), (0, -.24), (-.2, -.2), (-.38, .1)), side=blob((-.26, .52), (.26, .52), (.24, .0), (.14, -.24), (-.14, -.24), (-.24, .0)), r=.08)
    for i, y in enumerate((-.24, -.34, -.44, -.54)):
        m.lathe([(.15-.012*i, y-.035), (.15-.012*i, y+.035)], k, bevel=.02)
    m.tube(spline([(0, -.5, 0), (.02, -.84, 0), (.24, -.98, 0), (.42, -.8, 0), (.34, -.5, 0), (.52, -.3, 0)]), .065, k)


def screen_picture(w, h):
    """Blue desktop with a few windows, as in the MSN computer."""
    k = rbox(-w, -h, w, h, .03)
    return [(k, "#4F86E0"), (blob((-w*1.2, -h*1.2), (-w*.6, -h*.1), (w*.2, -h*.45), (w*1.3, h*.1), (w*1.3, -h*1.4)).intersection(k), "#5FB868"), (union(ell(-w*.5, h*.5, w*.2, h*.13), ell(-w*.3, h*.58, w*.16, h*.16)), "#FFFFFF")]


@emoji("💻")
def laptop(c):
    m = Gear(c, 0.02, -0.1, 0, (24, -20, 0), 0.912)
    m.box(0, -.52, .3, 1.8, .1, 1.16, "steel", .035)
    ob = m.slab(rbox(-.8, -.36, .8, .3, .03), .02, "paper", loc=(0, -.465, .2), rot=(-90, 0, 0), bevel=.005)
    rows = [[1]*12, [1.4]+[1]*10+[1.4], [1.8]+[1]*9+[1.8], [2.4]+[1]*8+[2.4], [1.4, 1.2, 1.2, 5, 1.2, 1.2, 1.4]]
    m.print(ob, [(keys(rows, -.78, -.34, .78, .28, .025), "#5A6286")])
    m.slab(rbox(-.26, -.14, .26, .14, .03), .02, "white", loc=(0, -.465, .72), rot=(-90, 0, 0), bevel=.005)
    s = Gear(c, 0.02, -0.1, 0, (24, -20, 0), 0.912)
    e = (-12, 0, 0)
    m.box(0, .1, -.4, 1.8, 1.24, .08, "steel", .035, e)
    ob = m.slab(rbox(-.82, -.54, .82, .54, .03), .03, "dark", loc=(0, .11, -.35), rot=e, bevel=.008)
    m.print(ob, [(rbox(-.82, -.54, .82, .54, .03), "#2A2E48"), *[(affinity.scale(g, .92, .9, origin=(0, 0)), k) for g, k in screen_picture(.82, .54)]])


@emoji("🖥️")
def desktop(c):
    m = Gear(c, .02, 0, 0, (12, -18, 0), .97)
    k = "lavender"
    m.box(.2, .26, .1, 1.48, 1.12, .16, k, .06); m.box(.2, .26, -.04, 1.1, .8, .24, k, .08)
    ob = m.slab(rbox(-.64, -.45, .64, .45, .04), .03, "blue", loc=(.2, .28, .185), bevel=.01)
    m.print(ob, screen_picture(.64, .45))
    m.box(.2, -.4, .02, .24, .3, .14, k, .03); m.box(.2, -.56, .1, .8, .08, .5, k, .03)
    m.box(-.76, .02, -.1, .4, 1.3, .8, k, .05)
    m.box(-.76, .46, .31, .28, .06, .03, "white", .01); m.box(-.76, .32, .31, .28, .06, .03, "white", .01); m.ball(-.76, .0, .31, .05, "green")
    ob = m.box(.1, -.74, .62, 1.3, .09, .44, k, .03, (14, 0, 0))
    ob = m.slab(rbox(-.6, -.17, .6, .17, .02), .02, "white", loc=(.1, -.69, .63), rot=(-76, 0, 0), bevel=.005)
    m.print(ob, [(keys([[1]*11, [1.5]+[1]*8+[1.5], [1.5, 1, 5, 1, 1.5]], -.6, -.17, .6, .17, .03), "#7C86C8")])


@emoji("🖨️")
def printer(c):
    m = Gear(c, 0, -.06, 0, (22, -20, 0), .97)
    m.slab(rbox(-.56, 0, .56, .84, .02), .03, "white", loc=(0, .12, -.3), rot=(-10, 0, 0), bevel=.005)
    m.box(0, -.12, 0, 1.76, .62, .92, "lavender", .1)
    m.box(0, .19, .08, 1.5, .06, .5, T(DARK), .02)
    m.box(0, -.26, .46, 1.3, .16, .06, "dark", .02)
    m.box(.66, .06, .47, .2, .06, .03, "green", .01)
    ob = m.slab(rbox(-.54, -.62, .54, .0, .02), .03, "white", loc=(0, -.26, .5), rot=(-52, 0, 0), bevel=.005)
    m.print(ob, [(rbox(-.42, -.3, -.02, -.1, .03), "#5FB868"), *stripes(.08, -.13, .44, 2, .12, .05, color="#8E9AC0"), *stripes(-.42, -.4, .44, 2, .1, .05, color="#8E9AC0")])
    m.box(0, -.58, .3, 1.4, .08, .6, T(DARK), .03)


@emoji("⌨️")
def keyboard_(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0), .97).pose(("X", -52), ("Y", 0), ("Z", 0))
    m.pose(("Z", 12), ("X", -44))
    m.slab(rbox(-.96, -.42, .96, .42, .06), .14, "steel", bevel=.045)
    rows = [[1]*11, [1.4]+[1]*8+[1.6], [1.8]+[1]*7+[2.2], [1.3, 1.2, 5, 1.2, 1.3]]
    for g in keys(rows, -.9, -.36, .9, .36, .03).geoms:
        x0, y0, x1, y1 = g.bounds
        m.box((x0+x1)/2, (y0+y1)/2, .09, x1-x0, y1-y0, .08, "white", .02)


@emoji("🖱️")
def mouse(c):
    m = Gear(c, -.02, -.14, 0, s=1.14).pose(("Z", 24), ("X", -44))
    top = blob((0, .74), (.4, .6), (.5, .1), (.46, -.5), (.24, -.76), (-.24, -.76), (-.46, -.5), (-.5, .1), (-.4, .6))
    m.carve("white", front=top, side=blob((-.02, .74), (.26, .5), (.42, -.1), (.32, -.6), (0, -.78), (-.04, 0)), r=.14)
    m.tube(spline([(0, .73, .08), (0, .5, .275), (0, .2, .39), (0, .06, .415)]), .014, "#7E88AC")
    m.tube(spline([(-.49, .06, .12), (-.3, .06, .36), (0, .06, .415), (.3, .06, .36), (.49, .06, .12)]), .014, "#7E88AC")
    m.ball(0, .34, .34, (.05, .13, .1), "blue")
    m.tube(spline([(0, .72, .06), (.02, 1.0, .02), (.3, 1.16, .0), (.5, 1.04, 0), (.8, 1.1, 0)]), .035, T(DARK))


@emoji("🖲️")
def trackball(c):
    m = Gear(c, 0, -.04, 0, (38, 0, 0), 1)
    k = T(DARK)
    m.lathe([(.8, -.5), (.92, -.42), (.9, -.1), (.62, .16), (.52, .2), (.02, .14)], k, bevel=.03, smooth=50, n=96)
    m.ring(0, .19, 0, .53, .05, "steel")
    m.ball(0, .2, 0, .5, "red")
    for a in (-34, 34):
        m.box(.8*math.sin(R(a)), .02, .8*math.cos(R(a)), .46, .1, .2, "steel", .04, (40, a, 0))


def rainbow_disc(base, k=500, inner=.17):
    y, x = np.mgrid[1:-1:k*1j, -1:1:k*1j]
    r, a = np.hypot(x, y), np.arctan2(y, x)
    import colorsys
    out = np.tile(rgba(base)[:3].astype(float), (k, k, 1))
    for c0, w, col in ((60, 10, "#FF9AB4"), (75, 8, "#FFE27A"), (89, 8, "#9AF0A4"), (103, 9, "#7CC6F6"), (119, 10, "#B49AF4")):
        for s in (0, 180):
            d = (np.degrees(a)-c0-s+180) % 360-180
            q = (.85*np.exp(-(d/w)**2))[..., None]
            out = out*(1-q)+rgba(col)[:3]*q
    for c0, w in ((150, 16), (-30, 16)):
        d = (np.degrees(a)-c0+180) % 360-180
        q = (.8*np.exp(-(d/w)**2))[..., None]
        out = out*(1-q)+255*q
    return np.dstack([out, np.full((k, k), 255)]).clip(0, 255).astype(np.uint8)


def disc_(m, base, x=0, y=0, z=0, r=.92):
    g = ell(0, 0, r).difference(ell(0, 0, r*.1))
    ob = m.slab(g, .05, T(base), loc=(x, y, z), bevel=.015)
    m.print(ob, [(rainbow_disc(base), (-r, -r, r, r)), (ell(0, 0, r*.38), "#DCE2F2"), (ell(0, 0, r*.3).difference(ell(0, 0, r*.27)), "#98A4C6"), (ell(0, 0, r*.2), "#F2F5FF")], (-r, -r, r, r))


@emoji("💿")
def optical_disc(c): disc_(Gear(c, 0, 0, 0, (6, -18, 0), 1), "#C4CEE6")

@emoji("📀")
def dvd(c): disc_(Gear(c, 0, 0, 0, (6, -18, 0), 1), "#F0CC5A")


@emoji("💽")
def minidisc(c):
    m = Gear(c, 0, 0, 0, (6, -18, 4), 1)
    body = rbox(-.88, -.84, .88, .84, .08)
    m.slab(body.difference(ell(-.06, .02, .74)), .16, "indigo", bevel=.04)
    m.slab(rbox(-.84, -.8, .84, .8, .06), .06, T("#3A3C70"), z=-.05, bevel=.01)
    disc_(m, "#F0CC5A", -.06, .02, .02, .68)
    m.slab(union(rbox(.2, -.42, .94, .46, .04)), .22, "steel", bevel=.04)
    m.slab(rbox(.34, -.3, .5, .34, .03), .02, T(DARK), z=.115, bevel=.005)


@emoji("💾")
def floppy(c):
    m = Gear(c, 0, 0, 0, (6, -18, 4), 1)
    m.slab(poly((-.86, .88), (.72, .88), (.88, .72), (.88, -.88), (-.86, -.88), r=.05), .14, "indigo", bevel=.04)
    m.slab(rbox(-.46, .28, .5, .89, .03), .06, "steel", z=.06, bevel=.02)
    m.slab(rbox(.14, .36, .34, .82, .02), .02, "indigo", z=.092, bevel=.005)
    ob = m.slab(rbox(-.64, -.86, .66, .1, .04), .04, "white", z=.07, bevel=.01)
    m.print(ob, [(rbox(-.64, -.1, .66, .1, .001), "#EC4632"), *stripes(-.5, -.3, .52, 3, .19, .05, color="#8E9AC0")])


@emoji("🧮")
def abacus(c):
    m = Gear(c, 0, 0, 0, (6, -18, 0), .98)
    k = T("#A8683A")
    for x in (-.84, .84):
        m.box(x, 0, 0, .16, 1.8, .24, k, .04)
    for y in (-.82, .34, .82):
        m.box(0, y, 0, 1.8, .15, .24, k, .04)
    for i, (up, dn) in enumerate(((1, 2), (0, 3), (1, 1), (0, 4))):
        x = -.54+i*.36
        m.rod((x, -.8, 0), (x, .8, 0), .022, "steel")
        m.ball(x, .5 if up else .66, 0, (.155, .085, .14), "sun")
        for j in range(4):
            y = -.68+j*.172+(.16 if j >= 4-dn else 0)
            m.ball(x, y, 0, (.155, .085, .14), "red")


# ---------------------------------------------------------------- light and video

def film_reel(m, x, y, z, r, mat, hole="#FFFFFF"):
    """Spool with round windows, facing the viewer."""
    g = ell(0, 0, r).difference(union(*[ell(r*.56*math.cos(R(a)), r*.56*math.sin(R(a)), r*.235) for a in range(90, 450, 72)], ell(0, 0, r*.09)))
    for q in (-.09, .09):
        m.slab(g, .05, mat, loc=(x, y, z+q), bevel=.018)
    m.rod((x, y, z-.08), (x, y, z+.08), r*.8 if hole is None else r*.24, T(DARK))


@emoji("🎥")
def movie_camera(c):
    m = Gear(c, -.04, -.06, 0, (8, -24, 0), .98)
    k = T("#565C7A")
    for x, y in ((-.42, .56), (.26, .6)):
        m.lathe([(.36, -.1), (.36, .1)], k, (x, y, 0), (90, 0, 0), bevel=.04, n=80)
        m.lathe([(.27, .1), (.25, .125), (.02, .125)], "steel", (x, y, 0), (90, 0, 0), bevel=.01)
        m.lathe([(.08, .12), (.07, .16), (.02, .16)], "red", (x, y, 0), (90, 0, 0), bevel=.01)
    m.box(-.1, -.12, 0, 1.24, .72, .56, k, .1)
    m.lathe([(.2, .0), (.2, .2), (.34, .46), (.36, .48), (.3, .48), (.1, .2), (.02, .2)], T(DARK), (.46, -.12, 0), (0, 0, -90), bevel=.01, smooth=40)
    m.box(-.3, -.12, .29, .5, .34, .05, "steel", .03); m.ball(-.42, -.12, .31, .07, "red"); m.ball(-.2, -.12, .31, .07, "sun")
    m.box(-.1, -.56, 0, .5, .2, .4, "dark", .04)
    for dx, dz in ((-.42, .2), (.42, .2), (0, -.3)):
        m.rod((-.1, -.6, 0), (-.1+dx, -.96, dz), .05, "dark")


@emoji("🎞️")
def film_frames(c):
    """MSN's film reel with its strip running out."""
    m = Gear(c, -.12, .12, 0, (8, -20, 0), 1)
    m.lathe([(.5, -.09), (.5, .09)], T(DARK), rot=(90, 0, 0), bevel=.005, n=90)
    film_reel(m, 0, 0, 0, .78, "steel", hole=1)
    m.rod((0, 0, .1), (0, 0, .16), .15, "blue")
    n, w = 60, 1.5
    marks = [(rbox(0, 0, w, .3, .001), "#2A2C3A")]
    for i in range(5):
        marks.append((rbox(.04+i*.3, .07, .28+i*.3, .23, .02), ("#FFE27A", "#8FC4F6", "#FFE27A", "#8FC4F6", "#FFE27A")[i]))
    for i in range(16):
        for y in (.018, .245):
            marks.append((rbox(.02+i*.094, y, .07+i*.094, y+.036, .008), "#FFFFFF"))
    p = resample([(*q, 0) for q in spline([(-.1, -.66), (.3, -.74), (.62, -.68), (.86, -.8), (1.1, -.72)])], n)
    s = Gear(c, -.12, .04, .2, (8, -20, 0), 1)
    P = np.stack([p + (0, v, .1*math.sin(1)) for v in np.linspace(-.17, .17, 6)])
    s.surface(P, T(DARK), .03, picture(marks, (0, 0, w, .3), 400))


@emoji("📽️")
def film_projector(c):
    m = Gear(c, -.02, -.04, 0, (10, -28, 0), .97)
    k = "blue"
    m.box(-.1, -.3, 0, 1.0, .74, .56, k, .08); m.box(-.1, -.78, 0, 1.24, .16, .7, T(DARK), .04)
    film_reel(m, -.52, .48, 0, .42, "steel", None); film_reel(m, .34, .56, 0, .34, "steel", None)
    m.tube([(-.4, .1, 0), (-.5, .46, -.14)], .06, T(DARK)); m.tube([(.2, .06, 0), (.34, .54, -.14)], .06, T(DARK))
    m.lathe([(.15, 0), (.15, .16), (.2, .18), (.2, .4), (.15, .41), (.02, .3)], "steel", (.38, -.2, 0), (0, 0, -90), bevel=.02)
    m.lathe([(.15, .39), (.02, .4)], "sun", (.38, -.2, 0), (0, 0, -90), bevel=.002)
    m.lathe([(.12, 0), (.11, .05), (.02, .06)], "red", (-.36, -.32, .28), (90, 0, 0), bevel=.015)
    for x in (-.06, .06, .18):
        m.box(x, -.34, .285, .05, .3, .03, "indigo", .01)


@emoji("🎬")
def clapper(c):
    m = Gear(c, -.02, -.08, 0, (8, -20, 0), .98)
    k = T("#3A3C4C")
    ob = m.slab(rbox(-.86, -.78, .86, .3, .05), .14, k, bevel=.03)
    m.print(ob, [(union(rbox(-.76, -.18, .76, -.155, .002), rbox(-.76, -.46, .76, -.435, .002), rbox(-.26, -.68, -.235, -.17, .002), rbox(.26, -.68, .285, -.17, .002)), "#C8D0EC"), (text("SCENE", -.5, -.31, .1, .4), "#FFFFFF"), (text("TAKE", .0, -.31, .1, .3), "#FFFFFF"), (text("1", .54, -.31, .15), "#FFFFFF"), (rbox(-.7, -.64, .1, -.57, .02), "#8E9AC0")])
    bar = rbox(0, -.12, 1.74, .12, .04)
    st = lambda d: [(union(*[poly((x, -.12), (x+.18, -.12), (x+.18-d, .12), (x-d, .12)) for x in np.arange(-.06, 1.8, .36)]).intersection(bar.buffer(-.006)), "#FFFFFF")]
    ob = m.slab(bar, .16, k, loc=(-.87, .2, .01), bevel=.03); m.print(ob, st(.14))
    ob = m.slab(bar, .16, k, loc=(-.87, .42, .01), rot=(0, 0, 17), bevel=.03); m.print(ob, st(-.14))
    m.rod((-.78, .34, .06), (-.78, .34, .13), .08, "steel")


@emoji("📺")
def television(c):
    m = Gear(c, 0, -.1, 0, (10, -20, 0), .97)
    k = T("#B8703C")
    for s in (-1, 1):
        m.tube([(0, .6, 0), (s*.42, 1.02, 0)], .025, "steel"); m.ball(s*.42, 1.02, 0, .05, "red")
        m.rod((s*.56, -.62, .1), (s*.66, -.86, .16), .06, "hair", .045)
    m.ball(0, .6, 0, (.2, .1, .14), T(DARK))
    m.box(0, 0, 0, 1.8, 1.24, .64, k, .12)
    m.box(0, 0, .3, 1.66, 1.1, .08, "cream", .05)
    g = blob((-.7, .4), (-.24, .46), (.24, .4), (.29, 0), (.24, -.4), (-.24, -.46), (-.7, -.4), (-.76, 0))
    m.slab(g.buffer(.05), .06, T(DARK), z=.33, bevel=.02)
    ob = m.pillow(g, T("#8FD0D8"), .12, loc=(0, 0, .35))
    for y in (.32, .06):
        m.lathe([(.12, 0), (.11, .08), (.02, .09)], "red" if y > .2 else "sun", (.58, y, .33), (90, 0, 0), bevel=.02)
    for y in (-.18, -.28, -.38):
        m.box(.58, y, .345, .26, .045, .03, "coffee", .01)


def camera(c, dy=0):
    m = Gear(c, 0, -.06+dy, 0, (10, -20, 0), .98)
    k = T(DARK)
    m.box(-.52, .54, 0, .3, .14, .3, "steel", .04); m.box(.06, .56, 0, .56, .26, .44, "steel", .05)
    m.rod((.62, .44, 0), (.62, .6, 0), .12, "red")
    m.box(0, -.08, 0, 1.84, 1.1, .48, "steel", .1)
    m.box(0, -.1, .01, 1.86, .7, .5, k, .04)
    m.lathe([(.5, 0), (.5, .1), (.44, .12), (.44, .3), (.38, .34), (.3, .32), (.02, .22)], "steel", (0, -.1, .24), (90, 0, 0), bevel=.015, n=96)
    m.lathe([(.36, .0), (.36, .34), (.31, .35), (.02, .26)], "dark", (0, -.1, .24), (90, 0, 0), bevel=.01, n=96)
    m.ball(0, -.1, .46, (.27, .27, .12), "indigo"); m.ball(-.09, 0, .56, (.07, .06, .03), "water")
    m.box(.06, .57, .23, .36, .13, .04, "bulb", .02)
    return m


emoji("📷")(lambda c: camera(c))

@emoji("📸")
def camera_flash(c):
    camera(c, -.12)
    g = Gear(c, .06, .5, .9)
    burst(g, 0, 0, 0, .48, 10, 6)


@emoji("📹")
def video_camera(c):
    m = Gear(c, .02, -.02, 0, (12, 28, 0), .98)
    k = T("#7C88AE")
    m.box(.1, 0, 0, 1.3, .84, .64, k, .1)
    m.lathe([(.32, 0), (.32, .14), (.27, .16), (.27, .36), (.24, .38), (.02, .3)], T(DARK), (-.5, .02, 0), (0, 0, 90), bevel=.02)
    m.ball(-.79, .02, 0, (.05, .2, .2), "blue")
    m.tube(spline([(-.38, .4, 0), (-.34, .66, 0), (.1, .72, 0), (.5, .66, 0), (.56, .4, 0)]), .07, T(DARK))
    m.box(.1, .0, .33, .94, .58, .05, T(DARK), .04)
    m.box(-.05, .02, .36, .54, .42, .03, "water", .02)
    for y in (.14, -.1):
        m.lathe([(.06, 0), (.05, .03), (.01, .04)], "red" if y > 0 else "sun", (.42, y, .355), (90, 0, 0), bevel=.01)
    m.rod((.74, .1, 0), (.98, .22, 0), .14, "dark", .19); m.box(.44, -.5, 0, .5, .2, .4, T(DARK), .05)


@emoji("📼")
def videocassette(c):
    m = Gear(c, 0, 0, 0, (12, -20, 4), 1)
    m.slab(rbox(-.94, -.6, .94, .6, .06), .3, T(DARK), bevel=.05)
    ob = m.slab(rbox(-.8, -.46, .8, .46, .05), .04, "white", z=.15, bevel=.012)
    m.print(ob, [(rbox(-.8, .26, .8, .46, .001), "#EC4632"), (rbox(-.8, .2, .8, .26, .001), "#FFCF24"), (rbox(-.62, -.3, .62, .1, .1), "#26262F"),
                 (union(ell(-.38, -.1, .17), ell(.38, -.1, .17)), "#F4F6FF"), (union(ell(-.38, -.1, .07), ell(.38, -.1, .07)), "#26262F"), (union(ell(-.38, -.1, .2).difference(ell(-.38, -.1, .17)), rbox(-.16, -.2, .16, 0, .02)), "#6A4A3A")])


def magnifier(c, k):
    m = Gear(c, -k*.2, .2, 0, (0, k*-10, k*45), 1.02)
    m.ring(0, 0, 0, .6, .075, "steel", (90, 0, 0))
    m.ball(0, 0, 0, (.56, .56, .1), glass("#B8E0FA", .42))
    m.rod((0, -.64, 0), (0, -.82, 0), .07, "steel")
    m.lathe([(.1, -1.34), (.125, -1.3), (.13, -.86), (.1, -.8)], "red", bevel=.03)


emoji("🔍")(lambda c: magnifier(c, 1))
emoji("🔎")(lambda c: magnifier(c, -1))


def flame3(m, x, y, z, s):
    p = np.maximum(spline([(.004, 0), (.15, .1), (.2, .24), (.12, .46), (.004, .74)]), (.003, -9))
    m.lathe(p, "flame", (x, y, z), scale=(s, s, s), smooth=180, bevel=0)
    m.lathe(p*(.6, .55), "sun", (x, y+.03*s, z+.13*s), scale=(s, s, s), smooth=180, bevel=0)


@emoji("🕯️")
def candle(c):
    m = Gear(c, -.04, -.02, 0, (18, 0, 0), .97)
    m.lathe([(.4, -.9), (.62, -.82), (.68, -.7), (.64, -.68), (.52, -.78), (.02, -.8)], "gold", bevel=.015, smooth=60)
    m.ring(.74, -.74, 0, .13, .05, "gold", (90, 0, 0))
    m.lathe([(.27, -.8), (.27, .3), (.22, .34), (.02, .3)], "white", bevel=.03)
    for a, L in ((-60, .34), (-10, .56), (40, .3), (86, .46)):
        t = R(a)
        m.tube([(.255*math.sin(t), .3, .255*math.cos(t)), (.275*math.sin(t), .2, .275*math.cos(t)), (.28*math.sin(t), .3-L, .28*math.cos(t))], [.06, .06, .075], "white")
    m.tube([(0, .28, 0), (.01, .46, 0)], .025, "dark")
    flame3(m, 0, .4, 0, .86)


@emoji("🔦")
def flashlight(c):
    m = Gear(c, -.02, 0, 0, (0, 0, 0), 1)
    a, b = np.array((.66, .7, -.4)), np.array((-.46, -.44, .36))
    L = np.linalg.norm(b-a)
    k = "red"
    m.turned(a, b, [(.2, 0), (.24, .04), (.24, L*.52), (.27, L*.56), (.42, L*.78), (.44, L), (.38, L*1.01), (.02, L*.95)], [k], smooth=40, bevel=.015)
    for t in (.1, .16, .5):
        m.turned(a, b, [(.245, L*t-.02), (.262, L*t-.01), (.262, L*t+.02), (.245, L*t+.03)], "steel", bevel=.005)
    m.turned(a, b, [(.43, L*.93), (.465, L*.95), (.465, L*1.02), (.42, L*1.03), (.36, L*.98), (.02, L*.98)], "steel", bevel=.01)
    m.turned(a, b, [(.37, L*.98), (.35, L*1.0), (.02, L*1.04)], "bulb", bevel=0, smooth=80)
    m.box(.26, .3, .2, .13, .26, .1, "sun", .04, (0, 0, -44))


@emoji("🏮")
def lantern(c):
    m = Gear(c, 0, 0, 0, (10, 0, 0), 1)
    k = T("#3A3C4C")
    p = [(.3, -.58)] + [(.36+.28*math.sin(math.pi*t)**.7, -.56+1.12*t) for t in np.linspace(0, 1, 40)] + [(.3, .58)]
    m.lathe(p, "red", bevel=0, smooth=180, n=96)
    for t in np.linspace(.08, .92, 9):
        m.ring(0, -.56+1.12*t, 0, .362+.28*math.sin(math.pi*t)**.7, .014, T("#C8301E"))
    for y in (-.66, .66):
        m.lathe([(.38, y-.09), (.38, y+.09)], k, bevel=.03)
        m.lathe([(.386, y-.03), (.386, y+.03)], "gold", bevel=.005)
    m.tube([(.22*math.cos(t), .74+.2*math.sin(t), 0) for t in np.linspace(0, math.pi, 20)], .03, k)
    m.rod((0, -.74, 0), (0, -.82, 0), .03, "gold"); m.lathe([(.05, -.8), (.075, -.98), (.02, -.98)][::-1], "gold", bevel=.01)


@emoji("🪔")
def diya(c):
    m = Gear(c, .06, -.24, 0, (24, 0, 0), 1)
    k = T("#C8643C")

    def f(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        q = np.where(x < 0, 1+.32*np.clip(-x, 0, 1)**2, 1)
        lift = .14*np.clip(-x-.4, 0, 1)
        Q = np.stack([x/q, y-lift, z*np.where(x < 0, 1+.5*np.clip(-x, 0, 1)**2, 1)], -1)
        o = ellipsoid(Q, (0, .18, 0), (.78, .66, .62))
        d = smax(o, Q[..., 1]-.12, .03)
        d = smax(d, -.42-y, .03)
        return smax(d, -ellipsoid(Q, (0, .22, 0), (.68, .54, .52)), .03)*.8
    m.clay(f, (-1.05, -.5, -.7), (.85, .4, .7), k)
    m.ball(-.04, -.02, 0, (.6, .05, .44), "cheese")
    for t in range(-60, 70, 24):
        a = R(t)
        m.ball(.73*math.sin(a)*.98, -.1, .58*math.cos(a), .055, "sun")
    m.tube(spline([(-.3, .03, .06), (-.6, .14, .05), (-.86, .3, .04)]), .045, "cream")
    flame3(m, -.86, .3, .04, 1.05)
