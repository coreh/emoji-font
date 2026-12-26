"""The backs: the twelve of the old Windows Solitaire, a lattice, and the spider of Spider. Each is a small scene, modelled anew after the same idea.

A scene fills the canvas past the edges of the card; build_games.py prints it on the paper.
"""
from emojikit import parts
from emojikit.creatures import Creature, Shape, above, below, both, drawn, oval
from emojikit.kitchen import bloom, clay, curve, foliage, leaf, rich, rods, stem, sweep
from emojikit.palette import glass, shiny
from emojikit.places import cloud
from emojikit.sculpt import capsule3, ellipsoid, smax, smin
from . import *
from . import CARD, piece

W, H = 1.0, 1.05                                       # half size of the ground
PX = 420
RNG = np.random.default_rng
rgb = lambda h: np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], float)


def grid():
    n, m = round(2*H*PX), round(2*W*PX)
    return np.meshgrid(np.linspace(-W, W, m), np.linspace(H, -H, n))


def sky(stops):
    """Vertical gradient from (y, "#hex") pairs, bottom first."""
    _, Y = grid()
    y, c = [s[0] for s in stops], np.array([rgb(s[1]) for s in stops])
    return np.dstack([np.interp(Y, y, c[:, i]) for i in range(3)])


def light(im, color, k):
    """Mix a colour in by the weight k, an array between 0 and 1."""
    k = np.clip(k, 0, 1)[..., None]
    return im*(1-k) + rgb(color)*k


def glow(im, x, y, r, color, strength=1.0):
    X, Y = grid()
    return light(im, color, strength*np.exp(-((X-x)**2 + (Y-y)**2)/r**2))


def rays(im, x, y, color, strength, n=9, seed=1, soft=.012):
    """Shafts of light fanning out from a point."""
    X, Y = grid()
    a, k = np.arctan2(X-x, y-Y), 0
    rng = RNG(seed)
    for c, w in zip(np.linspace(-1.1, 1.1, n) + rng.uniform(-.05, .05, n), rng.uniform(.025, .06, n)):
        k = k + 1/(1+np.exp((np.abs(a-c)-w)/soft))
    return light(im, color, strength*np.clip(k, 0, 1)*np.clip(1-np.hypot(X-x, Y-y)/2.4, 0, 1))


def ground(c, im):
    m = Model(c, 0, 0, -.6)
    ob = m.slab(rbox(-W, -H, W, H, .01), .08, "white", bevel=.01)
    m.print(ob, [(np.dstack([im, np.full(im.shape[:2], 255.)]).round().astype(np.uint8), (-W, -H, W, H))], (-W, -H, W, H))
    return Model(c)


def put(c, what, x, y, s, z=0.0, rot=0, flip=False):
    keep, c.depth = c.depth, c.depth + z
    c.h[:] = 0
    with c.at(x, y, s, rot, sx=-1 if flip else 1):
        (REGISTRY[key(what)] if isinstance(what, str) else what)(c)
    c.depth = keep


# ---------------------------------------------------------------- woven

def weave(c, q, angle, color, base, n=4):
    """Bands of thread that pass over and under each other. color(i, j, flat) names the material of one crossing."""
    m = ground(c, sky([(-1, base), (1, base)]))
    k = Model(c, 0, 0, 0, (0, 0, angle))
    strips, reach = {}, int(1.5/q)
    arch = [(t*q*.66, 0, .16*q*np.cos(t*np.pi/2*1.15) - .02) for t in np.linspace(-1, 1, 15)]
    ridges = lambda u, a: 1 - .13*np.abs(np.sin(a*n))**.5
    for i in range(-reach, reach+1):
        for j in range(-reach, reach+1):
            flat = (i+j) % 2 == 0
            a = np.radians(angle)
            x, y = q*(i*np.cos(a)-j*np.sin(a)), q*(i*np.sin(a)+j*np.cos(a))
            if abs(x) > .8 or abs(y) > 1.04:
                continue
            mat = color(i, j, flat)
            if mat not in strips:
                strips[mat] = sweep(k, arch, .4*q, mat, n=64, flat=.3, section=ridges, k=14, ends=(0, 0), smooth=180)
                ob = strips[mat]
            else:
                ob = strips[mat].copy()
                c.col.objects.link(ob)
            ob.location = (i*q, j*q, 0)
            ob.rotation_euler = (0, 0, 0 if flat else np.pi/2)


@piece("back-weave-1", CARD)
def weave_red_blue(c):
    weave(c, .125, 45, lambda i, j, flat: rich("#EE4232") if flat else rich("#3E78DE"), "#18204E")


@piece("back-weave-2", CARD)
def weave_green_yellow(c):
    weave(c, .142, 0, lambda i, j, flat: (rich("#46B04E") if j % 5 == 2 else rich("#FBD03A")) if flat else rich("#46B04E") if i % 4 == 1 else rich("#3E78DE"), "#18204E")


@piece("back-lattice", CARD)
def lattice(c):
    """The plain blue back of countless decks: a lattice in a frame around a rosette."""
    im = glow(sky([(-1, "#2A5CC4"), (1, "#3F7BDC")]), 0, 0, .7, "#5C9AF4", .8)
    m = ground(c, im)
    q = .118
    keep = rbox(-.6, -.85, .6, .85, .03).difference(ell(0, 0, .36))
    lines = union(*[rotated(rbox(-2, i*q-.009, 2, i*q+.009, .004), a) for i in range(-13, 14) for a in (45, -45)])
    m.slab(lines.intersection(keep), .05, "white", bevel=.014)
    r = q*2**.5
    dots = [ell(x, y, .02) for i in range(-6, 7) for j in range(-9, 10) for x, y in ((i*r/1, j*r/1), ((i+.5)*r, (j+.5)*r)) if keep.buffer(-.02).contains(Point(x, y+r/2))]
    m.slab(affinity.translate(union(*dots), 0, r/2), .05, shiny("gold", .5), z=.01, bevel=.018)
    for a, w, mat in ((.0, .035, "white"), (.055, .014, shiny("gold", .5))):
        for g in (rbox(-.66+a, -.91+a, .66-a, .91-a, .05), ):
            m.slab(g.difference(g.buffer(-w)), .08, mat, bevel=.014)
    m.slab(ell(0, 0, .36).difference(ell(0, 0, .325)), .09, "white", bevel=.016)
    for n, d, s, mat, z, o in ((12, .215, .1, "white", .0, 0), (12, .2, .07, rich("#2F66CE"), .04, 0), (8, .11, .075, shiny("gold", .5), .07, 22), (8, .1, .045, "white", .1, 22)):
        for i in range(n):
            a = 360/n*i + o
            petal = blob((0, -1), (.42, -.2), (.36, .5), (0, 1), (-.36, .5), (-.42, -.2))
            m.slab(moved(rotated(moved(petal, 0, 0, s), a), -d*np.sin(np.radians(a)), d*np.cos(np.radians(a))), .06, mat, z=z, bevel=.022)
    m.ball(0, 0, .13, .05, shiny("red", .6))
    for sx in (-1, 1):
        for sy in (-1, 1):
            for a, l in ((45, .15), (15, .11), (75, .11)):
                t = np.radians(a)
                p = np.array((sx*.545, sy*.795))
                q_ = p - np.array((sx*np.cos(t), sy*np.sin(t)))*l
                m.slab(stroke([p, q_], .055, .8), .08, "white", z=.04, bevel=.02)
            m.ball(sx*.545, sy*.795, .08, .035, shiny("gold", .5))


# ---------------------------------------------------------------- fish

BUBBLE = glass("#DDF6FF", .12)


def bubbles(m, pts):
    for x, y, r in pts:
        m.ball(x, y, .3, r, BUBBLE)
        m.ball(x-r*.35, y+r*.4, .3+r*.8, r*.17, "white")


def clownfish(right):
    def fn(c):
        b, sh = Creature(c, (5, 162 if right else 18, 0)), Shape("z", .06)
        orange, ink, white, deep = rich("#FF6A24"), tint("#2B2433"), "white", rich("#E8461A")
        sh.ell((-.06, 0, 0), (.62, .41, .25)).cap((-.42, -.02, 0), (-.6, -.03, 0), .2, .12, k=.12, wide=.75).cap((.36, 0, 0), (.62, 0, 0), .19, .13, k=.1, wide=.5)
        bend = lambda P, k: P[..., 0] + k*P[..., 1]**2
        band = lambda a, w, k, bulge=0.0: (lambda P: np.abs(bend(P, k) - a + bulge*np.exp(-(P[..., 1]/.13)**2)) - w)
        marks = [(both(above(.2)), deep)]
        for a, w, k, g in ((-.3, .085, .5, 0), (.14, .09, .2, .09), (.55, .045, .3, 0)):
            marks += [(band(a, w+.03, k, g), ink), (band(a, w, k, g), white)]
        b.add(sh, orange, marks, step=.012)

        def fin(g, at=(0, 0, 0), rot=(0, 0, 0), root=(0, 0), thick=.07, sides=False):
            f = Shape("z", .015)
            f.plate(g, thick, at, rot, both=sides)
            if sides:
                b.add(f, orange)
                return
            inner = g.buffer(-.045)
            ray = lambda P: np.sin(np.arctan2(P[..., 1]-root[1], P[..., 0]-root[0])*34) - .1
            edge = lambda P: -drawn(inner)(P)
            b.add(f, orange, [(ray, deep), (edge, ink)], step=.012)
        fin(blob((-.36, .26), (-.3, .5), (-.12, .6), (.08, .54), (.16, .47), (.3, .6), (.46, .54), (.48, .3), (.4, .1), (0, .2)), root=(.05, -.3))
        fin(blob((.04, -.24), (.08, -.48), (.24, -.6), (.42, -.5), (.42, -.24), (.3, -.1)), root=(.1, .2))
        fin(blob((-.34, -.26), (-.32, -.52), (-.18, -.66), (-.06, -.54), (-.08, -.28)), root=(-.2, .1))
        fin(blob((.6, .1), (.74, .3), (.92, .34), (1.03, .16), (1.05, 0), (1.03, -.16), (.92, -.34), (.74, -.3), (.6, -.1)), root=(.4, 0))
        fin(blob((-.08, .07), (.12, .18), (.28, .1), (.28, -.08), (.14, -.2), (-.06, -.1)), (-.04, -.07, .23), (0, -30, -14), sides=True)
        b.eye(sh, (-.47, .1, .17), .085, style="msn")
        b.tube([sh.snap(q)[0] for q in ((-.74, -.06, .04), (-.67, -.12, .1), (-.58, -.12, .16))], .015, ink, step=.01)
        b.done()
    return fn


def anemone(m, x, y, n, h, colors, seed, spread=.5):
    rng = RNG(seed)
    for i in range(n):
        a = (i-(n-1)/2)/n*spread*2 + rng.uniform(-.06, .06)
        l = h*rng.uniform(.78, 1.05)*(1-.3*abs(a))
        z = -.1 + .22*(i % 3)/2
        p = [(x+a*.5, y, z), (x+a*.8+.03*np.sin(i), y+l*.5, z), (x+a*1.15+.06*np.sin(i*2.3), y+l, z+.03)]
        sweep(m, spline(p, n=10), lambda u: .036*(1-.25*u), colors[i % len(colors)], n=16)
        m.ball(*p[-1], .042, colors[-1])


def coral(m, x, y, s, mat, seed, turns=4):
    rng = RNG(seed)

    def grow(p, a, l, r, k):
        q = p + np.array((np.sin(a), np.cos(a), rng.uniform(-.1, .1)))*l
        sweep(m, [p, q], [r, r*.85], mat, n=14)
        if k:
            for d in (-1, 1):
                grow(q, a+d*rng.uniform(.3, .6), l*.78, r*.82, k-1)
        else:
            m.ball(*q, r*1.05, mat)
    grow(np.array((x, y, -.1)), rng.uniform(-.1, .1), .16*s, .04*s, turns)


def sea_floor(m, y, mat, seed, rough=.05):
    rng = RNG(seed)
    a = rng.uniform(0, 6, 4)

    def f(P):
        x, Y, z = P[..., 0], P[..., 1], P[..., 2]
        top = y + rough*(np.sin(x*4+a[0]) + .5*np.sin(x*9+a[1])) - .35*z + .012*np.sin(x*38 + 9*np.sin(z*7+a[2]) + 3*np.sin(x*5))
        return smax((Y-top)*.8, np.abs(z)-.42, .1)
    clay(m, f, (-.95, -1.1, -.45), (.95, y+.25, .45), mat, .016)


@piece("back-fish-1", CARD)
def fish_light(c):
    im = rays(sky([(-1, "#1B9AD0"), (0, "#35CBE6"), (1, "#A6F5F6")]), -.25, 1.5, "#F2FFFF", .55, 9, 3)
    m = ground(c, im)
    sea_floor(m, -.9, rich("#F3D58C"), 2)
    coral(m, .52, -.95, 1.0, rich("#F0508C"), 4)
    coral(m, -.6, -.93, .8, rich("#F79A2E"), 9, 3)
    anemone(m, -.1, -.92, 12, .3, (rich("#B97BE8"), rich("#D79BF2"), rich("#FFC4F0")), 2, .42)
    bubbles(m, [(.5, .84, .055), (.41, .7, .03), (.56, .67, .02), (-.57, .33, .05), (-.49, .21, .026), (.57, -.2, .045), (.5, -.08, .022), (-.56, -.6, .035), (-.02, .93, .03)])
    for x, y, r in ((-.24, .72, True), (.22, .28, False), (-.22, -.16, True), (.24, -.58, False)):
        put(c, clownfish(r), x, y, .345, .35)


@piece("back-fish-2", CARD)
def fish_deep(c):
    im = rays(sky([(-1, "#0C1450"), (0, "#2143C2"), (1, "#4E86F4")]), .3, 1.5, "#BFD8FF", .4, 8, 7)
    m = ground(c, im)
    sea_floor(m, -.86, tint("#5468C8"), 5, .06)
    for x, h, k, col in ((-.6, .62, 1, "#2FA05A"), (-.44, .4, -1, "#58C26A"), (.2, .34, 1, "#58C26A"), (.36, .66, -1, "#2FA05A"), (.52, .95, 1, "#46B062"), (.66, .6, -1, "#2FA05A")):
        t = np.linspace(0, 1, 26)
        p = np.c_[x + k*.05*np.sin(t*8), -.95 + t*h, -.12 + .08*np.sin(t*5+k)]
        leaf(m, p, .055, rich(col), "blade", fold=.25, ruffle=.02, waves=7, vein="#A6E890", nu=60)
        for u in (6, 11, 16):
            d = 1 if u % 2 else -1
            leaf(m, curve(p[u], p[u]+(d*.13, .13, .05), (d*.03, -.01, 0)), .034, rich(col), "leaf", fold=.3)
    for x, y, r, mat in ((-.2, -.9, .13, "#6C78B8"), (-.03, -.94, .1, "#8792CC"), (.62, -.95, .15, "#6C78B8")):
        clay(m, lambda P, x=x, y=y, r=r: ellipsoid(P, (x, y, .15), (r*1.2, r*.8, r)) + .012*np.sin(P[..., 0]*31)*np.sin(P[..., 1]*27+x*9), (x-r*1.5, y-r, .15-r*1.2), (x+r*1.5, y+r, .15+r*1.2), tint(mat), .014)
    k = Model(c, -.36, -.88, .35, (-20, 0, 12), .11)
    k.slab(star(0, 0, 1, .42, 5, soft=.12), .3, rich("#FF7A3A"), bevel=.14)
    bubbles(m, [(.44, .52, .055), (.53, .65, .03), (.46, .74, .02), (-.46, .24, .045), (-.53, .35, .026), (-.5, -.34, .045), (-.42, -.23, .024), (.56, -.02, .03)])
    put(c, clownfish(True), -.22, .66, .4, .35)
    put(c, clownfish(False), .22, .1, .4, .35, -4)
    put(c, clownfish(False), -.16, -.46, .4, .35, 5)


# ---------------------------------------------------------------- plants

def bud(m, x, y, z, a, s=1.0):
    k = Model(m.c, x, y, z, (12, 0, a), s*.1)
    k.lathe(spline([(.02, -.9), (.36, -.55), (.5, 0), (.34, .5), (.06, .8)], n=8), rich("#FFE7A6"), bevel=0, smooth=180)
    k.lathe(spline([(.54, -.1), (.56, .1), (.42, .55), (.1, .92), (.02, 1.0)], n=8), rich("#EE3A2C"), bevel=0, smooth=180)
    k.ball(0, 1.02, 0, .1, "coffee")


def vines(c, im, seed, stems, greens, vein):
    m = ground(c, im)
    rng = RNG(seed)
    paths = []
    for i, x in enumerate((-.52, -.08, .38)):
        y = np.linspace(-1.12, 1.12, 9)
        paths.append(spline([(x + .12*np.sin(v*4.2 + i*2.1), v, .03*np.sin(v*7+i)) for v in y], n=10))
        sweep(m, paths[-1], .019, stems, n=14, k=90)
    spots = []
    for i, p in enumerate(paths):
        for j, u in enumerate(range(3, len(p)-3, 6)):
            side = 1 if (i+j) % 2 else -1
            q = p[u]
            t = p[u+2]-p[u-2]
            base = np.degrees(np.arctan2(t[1], t[0]))
            a = np.radians(base - side*rng.uniform(48, 72))
            d = np.array((np.cos(a), np.sin(a), 0))
            tip = q + d*.09
            stem(m, [q, (q+tip)/2 + (0, 0, .02), tip + (0, 0, .03)], .01, stems)
            if j % 4 == 2:
                bud(m, *(tip + d*.075 + (0, 0, .08)), np.degrees(a)-90, 1.0)
                continue
            l = rng.uniform(.25, .3)
            leaf(m, curve(tip + (0, 0, .03), tip + d*l + (0, 0, .02), (-d[1]*.025*side, d[0]*.025*side, .06)), .088, greens[(i+j) % len(greens)], "leaf", fold=.32, teeth=5, tooth=.3, vein=vein, sides=4, nu=60)
            spots.append(tip+d*l)
        for u in range(9, len(p)-14, 23):                                    # tendrils
            s = -1 if i == 2 else 1
            r = np.linspace(.085, .012, 40)
            a = np.linspace(0, 3.2*np.pi, 40)
            o = p[u] + (s*.1, .03, .05)
            sweep(m, np.c_[o[0] - s*r*np.cos(a), o[1] + r*np.sin(a), np.full(40, .05)], .0075, stems, n=10, k=60)


@piece("back-vine-1", CARD)
def vine_dark(c):
    im = glow(sky([(-1, "#0C1413"), (1, "#16211F")]), 0, .1, .7, "#26403A", .9)
    vines(c, im, 3, rich("#3F8E3A"), (rich("#3C9C44"), rich("#58B548"), rich("#2E8240")), "#B4EC86")


@piece("back-vine-2", CARD)
def vine_blue(c):
    im = glow(sky([(-1, "#1F3FA8"), (1, "#2C5AD6")]), 0, .1, .7, "#4A80F0", .9)
    vines(c, im, 8, rich("#A9C4FF"), (rich("#3C9C44"), rich("#58B548"), rich("#6CC552")), "#C8F49C")


def rose_head(c, x, y, z, s, a, tilt=58, mat="#D8202A"):
    """A bloom seen from above, with its sepals."""
    k = Model(c, x, y, z, (tilt, 0, a), s)
    for i in range(5):
        t = np.radians(i*72+20)
        leaf(k, curve((0, 0, 0), (.62*np.sin(t), .12, .62*np.cos(t)), (0, .08, 0)), .1, rich("#3E9A3A"), up=(0, 1, 0))
    bloom(k, .46, .72, rich(mat), y=.02)


@piece("back-roses", CARD)
def roses(c):
    im = glow(sky([(-1, "#0B1210"), (1, "#141E1A")]), .1, .05, .75, "#2C4A38", .9)
    m = ground(c, im)
    rng = RNG(5)
    greens = [rich(h) for h in ("#2C7A3C", "#3C9444", "#4FAE4C", "#256A38")]
    for i in range(46):
        x, y = rng.uniform(-.75, .75), -1 + 2*(i+.5)/46 + rng.uniform(-.05, .05)
        a, l = rng.uniform(0, 2*np.pi), rng.uniform(.3, .44)
        d = np.array((np.cos(a), np.sin(a), 0))
        z = -.42 + .34*rng.random()
        leaf(m, curve((x, y, z), np.array((x, y, z+.04)) + d*l, (0, 0, .07)), l*.3, greens[i % 4], "leaf", fold=.3, teeth=7, tooth=.16, vein="#9ADF7C", sides=5, nu=56)
    for p in (((-.75, -.2, -.2), (-.3, .3, -.1), (-.45, 1.1, -.2)), ((.7, -1.1, -.2), (.25, -.55, -.1), (.2, .1, -.1)), ((-.7, -1.0, -.2), (-.4, -.7, -.1), (-.4, -.3, -.1))):
        stem(m, p, .024, rich("#4C8A3A"))
    for x, y, s, a, z in ((.2, .02, .92, 8, .3), (-.46, .68, .7, -30, .2), (-.42, -.42, .72, 40, .2), (.46, .74, .46, 60, .1), (.46, -.74, .62, -20, .2)):
        rose_head(c, x, y, z, s, a, 60, "#D8202A" if s > .5 else "#EE4A4A")
    drop_ = glass("#F2FBFF", .15)
    for x, y, r in ((.0, .2, .02), (.38, .14, .024), (.32, -.14, .017), (-.6, .55, .018), (-.3, -.3, .018), (.02, -.5, .02), (.5, .4, .022), (-.1, .72, .018)):
        m.ball(x, y, .72, r, drop_)
        m.ball(x-r*.3, y+r*.35, .72+r*.8, r*.25, "white")


# ---------------------------------------------------------------- the toy robot

def robot(c, needle, lit):
    im = glow(sky([(-1, "#1F3FB4"), (1, "#2F62DC")]), 0, .05, .75, "#6A9CFF", .95)
    X, Y = grid()
    a = np.arctan2(X, Y-.05)
    im = light(im, "#8DB4FF", .22*(np.sin(a*18) > 0)*np.clip(np.hypot(X, Y)-.25, 0, 1))
    m = ground(c, im)
    red, dark, tin, gold = shiny(rich("#E83A2C"), .5), shiny(rich("#A8201C"), .4), shiny("steel", .6), shiny("gold", .6)
    box = lambda x0, y0, x1, y1, d, mat, z=0.0, b=.04: m.box((x0+x1)/2, (y0+y1)/2, z, x1-x0, y1-y0, d, mat, b)
    lathe = lambda pts, mat, at=(0, 0, 0), **k: m.lathe(pts, mat, at, bevel=.006, **k)
    # aerial, head
    lathe([(.055, .74), (.055, .765), (.018, .775), (.018, .86)], tin)
    for y in (.79, .815, .84):
        lathe([(.034, y-.006), (.034, y+.006)], tin)
    m.ball(0, .888, 0, .04, shiny("sun" if 0 in lit else rich("#FF7A5C"), .7))
    box(-.215, .42, .215, .745, .34, red, b=.05)
    for k in (-1, 1):
        for x, r, mat in ((.235, .075, tin), (.262, .05, dark), (.285, .03, gold)):
            m.lathe([(r, -.016), (r, .016)], mat, (k*x, .585, 0), (0, 0, 90), bevel=.006)
        m.lathe([(.088, 0), (.088, .03), (.07, .035)], tin, (k*.1, .625, .165), (90, 0, 0), bevel=.006)
        m.ball(k*.1, .625, .175, (.066, .066, .04), shiny("bulb" if 1 in lit else "white", .5))
        m.ball(k*.1 + .008, .62, .205, (.03, .03, .02), "dark")
        m.ball(k*.1 - .008, .637, .225, .009, "white")
        m.slab(stroke([(k*.05, .715), (k*.145, .705)], .02), .03, dark, z=.175, bevel=.006)
    m.slab(poly((-.022, .53), (.022, .53), (0, .575)), .05, gold, z=.185, bevel=.012)
    m.slab(rbox(-.125, .455, .125, .515, .015), .03, tin, z=.175, bevel=.008)
    for i in range(8):
        m.slab(rbox(-.112+i*.029, .464, -.093+i*.029, .506, .003), .03, "dark" if i % 2 else "white", z=.187, bevel=.004)
    for y in (.385, .41):                                                  # neck
        lathe([(.075, y-.011), (.075, y+.011)], tin)
    # body
    box(-.37, -.26, .37, .37, .42, red, b=.05)
    front = .215
    m.slab(rbox(-.315, -.205, .315, .315, .03).difference(rbox(-.29, -.18, .29, .29, .02)), .03, tin, z=front, bevel=.008)
    m.slab(rbox(-.29, -.18, .29, .29, .02), .012, dark, z=front, bevel=.004)
    for x in (-.342, .342):
        for y in (-.22, -.04, .14, .335):
            m.ball(x, y, front, (.014, .014, .01), tin)
    # gauge
    gx, gy = -.145, .165
    m.lathe([(.118, 0), (.118, .028), (.1, .034)], tin, (gx, gy, front), (90, 0, 0), bevel=.006)
    m.slab(ell(gx, gy, .1), .02, "white", z=front+.022, bevel=.004)
    m.slab(union(*[rotated(rbox(.066, -.005, .09, .005, .001), t) for t in range(-20, 201, 22)]), .01, "dark", loc=(gx, gy, front+.034), bevel=.002)
    m.slab(Polygon([*arc(gx, gy, .09, .09, -20, 35, 10), *arc(gx, gy, .072, .072, 35, -20, 10)]), .01, "red", z=front+.033, bevel=.002)
    t = np.radians(needle)
    m.slab(stroke([(gx-.02*np.cos(t), gy-.02*np.sin(t)), (gx+.078*np.cos(t), gy+.078*np.sin(t))], .013, .5), .012, "red", z=front+.045, bevel=.003)
    m.ball(gx, gy, front+.045, .014, "dark")
    # lamps, switches, dials
    lamps = ("#FF5A46", "#FFD23A", "#5ED06A")
    for i in range(3):
        x = .04 + i*.088
        m.lathe([(.034, 0), (.034, .014)], tin, (x, .235, front), (90, 0, 0), bevel=.004)
        m.ball(x, .235, front+.012, (.026, .026, .02), shiny(tint(lamps[i], light="#FFFFFF") if i in lit else tint("#5A2A2C"), .6))
        m.slab(rbox(x-.028, .135, x+.028, .185, .008), .016, tin, z=front+.006, bevel=.004)
        m.slab(rbox(x-.012, .14 if i in lit else .16, x+.012, .16 if i in lit else .18, .004), .03, gold, z=front+.02, bevel=.005)
    for i, x in enumerate((.06, .195)):
        m.lathe([(.04, 0), (.036, .03), (.01, .033)], tin, (x, .07, front), (90, 0, 0), bevel=.004)
        m.slab(rotated(rbox(-.005, 0, .005, .034, .001), 40-i*85-needle*.3), .01, "red", loc=(x, .07, front+.036), bevel=.002)
    strip = m.slab(rbox(-.265, -.155, .265, .0, .015), .02, "cream", z=front+.008, bevel=.005)          # printed strip with a graph
    g = np.linspace(-.24, .24, 90)
    m.print(strip, [(union(*[rbox(-.255, y-.0025, .255, y+.0025, 0) for y in (-.115, -.078, -.04)], *[rbox(x-.0025, -.14, x+.0025, -.015, 0) for x in np.arange(-.24, .25, .06)]), "#E0B85C"),
                    (stroke(np.c_[g, -.078+.05*np.sin(g*38+needle)*np.exp(-(g*4.2)**2) + .012*np.sin(g*90)], .013), "#D8281C")])
    m.slab(union(*[rbox(-.2+i*.1-.028, -.243, -.2+i*.1+.028, -.222, .006) for i in range(5)]), .02, "dark", z=front, bevel=.004)
    # arms
    for k in (-1, 1):
        x = k*.475
        m.lathe([(.085, -.05), (.085, .05)], tin, (k*.395, .24, 0), (0, 0, 90), bevel=.012)
        box(x-.07, .13, x+.07, .32, .2, red, b=.045)
        for i in range(5):
            lathe([(.052, .105-i*.032), (.052, .125-i*.032)], tin if i % 2 else dark, (x, 0, 0))
        lathe([(.06, -.27), (.068, -.25), (.062, -.03), (.05, -.02)], red, (x, 0, 0))
        lathe([(.074, -.285), (.074, -.255)], tin, (x, 0, 0)); lathe([(.071, -.14), (.071, -.12)], gold, (x, 0, 0))
        for d in (-1, 1):
            m.tube([(x+d*q, y, z) for q, y, z in ((.02, -.29, 0), (.066, -.335, .02), (.062, -.395, .03), (.022, -.425, .03))], .021, tin)
    # legs
    box(-.24, -.31, .24, -.25, .3, dark, b=.02)
    for k in (-1, 1):
        x = k*.145
        lathe([(.088, -.5), (.092, -.32)], red, (x, 0, 0))
        for i in range(4):
            lathe([(.074, -.6+i*.026), (.074, -.583+i*.026)], tin if i % 2 else dark, (x, 0, 0))
        lathe([(.1, -.78), (.096, -.61)], red, (x, 0, 0)); lathe([(.106, -.7), (.106, -.68)], gold, (x, 0, 0)); lathe([(.106, -.735), (.106, -.715)], gold, (x, 0, 0))
        box(x-.13+k*.02, -.9, x+.13+k*.02, -.78, .4, red, .06, .04)
        box(x-.14+k*.02, -.925, x+.14+k*.02, -.885, .44, tin, .06, .015)
        for d in (-1, 1):
            m.ball(x+k*.02+d*.085, -.835, .262, .014, tin)
    m.slab(union(*[ell(0, -.955, .5, .045)]), .02, tint("#1C3796"), z=-.3, bevel=.005)


piece("back-robot", CARD)(lambda c: robot(c, 128, (1, 2)))
piece("back-robot-2", CARD)(lambda c: robot(c, 42, (0,)))


# ---------------------------------------------------------------- the shell

@piece("back-shell", CARD)
def shell(c):
    X, Y = grid()
    dx, dy = X-.05, Y+.05
    r, a = np.hypot(dx, dy), np.arctan2(dy, dx)
    hue = (a/(2*np.pi) + .55*np.log(r+.18) + .06*np.sin(r*9)) % 1
    wheel = np.array([rgb(h) for h in ("#F0402E", "#FF8A2A", "#FFDB3A", "#54C24E", "#2EB4E0", "#3560E0", "#B04CD8", "#F0402E")])
    im = np.dstack([np.interp(hue, np.linspace(0, 1, 8), wheel[:, i]) for i in range(3)])
    im = light(im, "#FFFFFF", .22*np.clip(np.sin((a + 3.2*np.log(r+.18))*7), 0, 1)**3)
    im = glow(im, 0, .1, .55, "#FFF2C8", .35)
    m = ground(c, im)
    k = Model(c, 0, .04, .1, (0, 0, 11), 1.06)
    lean = np.radians(-13)
    whorls = [(-.8, .05), (-.725, .078), (-.63, .108), (-.515, .142), (-.375, .182), (-.205, .228), (0, .28), (.24, .35), (.5, .41)]
    ca, sa = np.cos(lean), np.sin(lean)

    def body(P):
        d = capsule3(P, (0, -.86, 0), (0, .45, 0), .01, .17)
        for y, w in whorls:                                                 # each turn is a tilted, bulging ring
            Q = np.stack([P[..., 0]*ca + (P[..., 1]-y)*sa, -P[..., 0]*sa + (P[..., 1]-y)*ca, P[..., 2]], -1)
            e = ellipsoid(Q, (0, 0, 0), (w, w*.52, w*.9)) - w*.016*np.sin(Q[..., 1]/w*26)
            d = smin(d, e, w*.05)
        return d
    ob = clay(k, body, (-.55, -.94, -.5), (.55, .8, .5), shiny("white", .45), .0095)
    x = np.linspace(-1, 1, 480)
    XX, YY = np.meshgrid(x*.48, np.linspace(.75, -.95, 900))
    stops = ([-.4, -.2, .0, .18, .34], ("#D8388E", "#F4709A", "#FF9C6A", "#FFC850", "#FFE88A"))
    col = np.dstack([np.interp(XX, stops[0], [rgb(h)[i] for h in stops[1]]) for i in range(3)])
    lines = np.sin(YY*150*(1+.0*XX) - XX*34)                                  # fine spiral threads
    col = col*(1-.07*np.clip(lines, 0, 1))[..., None]
    shade, shine = np.full(XX.shape, .55), np.zeros(XX.shape)
    across = np.full(XX.shape, 9.)
    for y, w in whorls:                                                       # each turn: dark in the seams, a pearly gleam on its shoulder
        t = (-XX*sa + (YY-y)*ca)/(w*.52)
        near = np.abs(t) < across
        across = np.where(near, np.abs(t), across)
        dark = np.clip(np.abs(t), 0, 1.15)
        shade = np.where(near, 1.04 - .5*dark**3.2 - .16*np.clip(-t, 0, 1), shade)
        shine = np.where(near, np.exp(-((t-.36)/.2)**2)*np.exp(-((XX+w*.28)/(w*.5))**2), shine)
    flame = np.clip(np.sin(XX*30 + 6*np.sin(YY*7)) - .35, 0, 1)*np.exp(-((across-.35)/.35)**2)
    col = col*(1-.42*flame[..., None]) + rgb("#C22E6E")*.42*flame[..., None]     # wavy growth marks
    warm = shade[..., None]
    col = col*np.clip(warm, 0, 1) + rgb("#7A1650")*(1-np.clip(warm, 0, 1))*.55
    col = np.clip(col*(1-.8*shine[..., None]) + 255*.8*shine[..., None], 0, 255)
    pic = (np.dstack([col, np.full(col.shape[:2], 255.)]).round().astype(np.uint8), (-.48, -.95, .48, .75))
    k.print(ob, [pic], (-.48, -.95, .48, .75))
    for x, y, s, z in ((-.5, -.74, .1, 20), (.52, .8, .085, -10), (.53, -.55, .07, 40), (-.58, .14, .065, 0)):
        Model(c, x, y, 0, (0, 0, z), s).slab(star(0, 0, 1, .42, 5, soft=.12), .4, rich("#FFD9A0"), bevel=.16)


# ---------------------------------------------------------------- the castle

def castle(c, bats):
    im = sky([(-1, "#3B3E9A"), (-.3, "#5A56C0"), (.2, "#3048B8"), (1, "#0C1450")])
    mx, my = .36, .66
    im = glow(im, mx, my, .5, "#8FA6FF", .55); im = glow(im, mx, my, .26, "#FFF3C4", .6)
    X, Y = grid()
    rng = RNG(11)
    for x, y, r in zip(rng.uniform(-.75, .75, 70), rng.uniform(-.1, 1, 70), rng.uniform(.004, .011, 70)):
        im = glow(im, x, y, r, "#FFFFFF", 1)
    for y0, k, s in ((.42, .5, 2.0), (.2, .6, 5.0), (-.05, .5, 8.0)):                     # banks of cloud
        f = y0 + .05*np.sin(X*6+s) + .03*np.sin(X*13+s*2) - Y
        im = light(im, "#8C8CE0", k*np.exp(-(f/.055)**2)*np.clip(np.sin(X*3+s)*.8 + .4, 0, 1)*.8)
    m = ground(c, im)
    m.ball(mx, my, -.52, (.17, .17, .05), rich("#FFEFB4"))
    for x, y, r in ((-.05, .05, .036), (.06, -.03, .046), (.0, -.09, .022), (.075, .07, .02), (-.09, -.04, .018)):
        m.slab(ell(mx+x, my+y, r), .02, tint("#E8CB86"), z=-.465, bevel=.006)
    stone, slate, glowing = tint("#6E72AE", "#3E4080", "#A9B0E6"), rich("#8A4FC8"), tint("#FFD84A", "#FFB02A", "#FFF4B0")

    def bricks(ob, x0, y0, x1, y1, turnover=.05):
        rows = []
        for i, yy in enumerate(np.arange(y0, y1, .042)):
            rows += [rbox(x0, yy-.002, x1, yy+.002, 0)] + [rbox(xx-.002, yy, xx+.002, yy+.042, 0) for xx in np.arange(x0 + (i % 2)*turnover/2, x1, turnover)]
        m.print(ob, [(union(*rows), "#4A4C8C")], (x0-.01, y0-.01, x1+.01, y1+.01))

    def tower(x, y0, y1, r, roof, z=0.0, flag=False):
        ob = m.lathe([(r*1.1, y0), (r, y0+.06), (r, y1-.05), (r*1.25, y1-.02), (r*1.25, y1+.03)], stone, (x, 0, z), bevel=.004)
        bricks(ob, -r, y0, r, y1-.06)
        for i in range(12):
            a = i*np.pi/6
            m.box(x+r*1.15*np.sin(a), y1+.045, z+r*1.15*np.cos(a), r*.36, .035, r*.24, stone, .004, (0, i*30, 0))
        m.lathe([(r*1.32, y1+.05), (r*.62, y1+.05+roof*.5), (.006, y1+.05+roof)], slate, (x, 0, z), bevel=.003, smooth=70)
        for j, f in enumerate((.16, .34, .52, .7)):
            m.ring(x, y1+.05+roof*f, z, r*1.32*(1-f)*1.03, .005, tint("#5E3494"))
        if flag:
            m.tube([(x, y1+roof+.04, z), (x, y1+roof+.14, z)], .005, "steel")
            m.slab(blob((x, y1+roof+.14), (x+.05, y1+roof+.13), (x+.1, y1+roof+.12), (x+.05, y1+roof+.1), (x, y1+roof+.09)), .012, "red", z=z, bevel=.004)

    def lit(x, y, z, s=1.0):
        g = union(rbox(-.016, -.03, .016, .012, .002), ell(0, .012, .016))
        m.slab(affinity.scale(g, 1.45*s, 1.35*s, origin=(0, 0)), .012, tint("#34346E"), loc=(x, y, z), bevel=.003)
        m.slab(affinity.scale(g, s, s, origin=(0, 0)), .02, glowing, loc=(x, y, z+.004), bevel=.004)
        m.slab(union(rbox(-.0016, -.03, .0016, .026, 0), rbox(-.016, -.002, .016, .0016, 0)), .01, tint("#34346E"), loc=(x, y, z+.015), bevel=.001)
    tower(-.3, -.1, .42, .062, .24, -.12, True)
    tower(-.5, -.15, .3, .07, .2, .02)
    tower(-.09, -.15, .24, .066, .2, .02, True)
    wall = m.box(-.3, .0, 0, .4, .36, .14, stone, .008); bricks(wall, -.2, -.18, .2, .18)
    for i in range(7):
        m.box(-.46+i*.053, .195, .05, .03, .034, .03, stone, .004)
    tower(-.38, -.15, .14, .05, .15, .12); tower(-.215, -.15, .14, .05, .15, .12)
    m.slab(union(rbox(-.345, -.16, -.25, -.05, .004), ell(-.2975, -.05, .0475)), .03, tint("#2A2A5E"), z=.085, bevel=.006)
    m.slab(union(rbox(-.332, -.16, -.263, -.055, .004), ell(-.2975, -.055, .0345)), .03, glowing, z=.093, bevel=.006)
    m.slab(union(*[rbox(-.327+i*.0145-.0017, -.16, -.327+i*.0145+.0017, -.03, 0) for i in range(1, 5)], *[rbox(-.332, y, -.263, y+.003, 0) for y in (-.13, -.1, -.07)]), .012, tint("#2A2A5E"), z=.11, bevel=.001)
    for x, y, z in ((-.5, .2, .092), (-.5, .06, .092), (-.09, .15, .088), (-.09, .02, .088), (-.3, .33, -.056), (-.3, .23, -.056), (-.38, .08, .172), (-.215, .08, .172)):
        lit(x, y, z, .95)
    # the hill, its road and trees
    top = lambda x: np.interp(x, [-1, -.62, -.3, .0, .2, .5, 1], [-.12, -.14, -.12, -.2, -.42, -.62, -.72])
    side = lambda x, y: .02 + .5*np.clip((top(x)-y), 0, 1.2)**.8

    def hill(P):
        x, Yy, z = P[..., 0], P[..., 1], P[..., 2]
        t = top(x)
        d = z - (.02 + .5*np.clip(t-Yy, 0, 1.2)**.8)
        return smax(smax(d, Yy-t, .05)*.7, -.5-z, .02) + .006*np.sin(x*24+Yy*9)*np.sin(Yy*31)
    clay(m, hill, (-.98, -1.1, -.5), (.98, .02, .62), tint("#46508E", "#262A5C", "#7E8CD0"), .016)
    road = spline([(-.298, -.16), (-.29, -.23), (-.14, -.3), (.05, -.38), (.02, -.47), (-.2, -.53), (-.34, -.62), (-.2, -.73), (.12, -.8), (.32, -.9), (.36, -1.06)], n=12)
    w = np.linspace(.022, .085, len(road))
    P3 = np.array([(x, y, side(x, y)+.004) for x, y in road])
    sweep(m, P3, lambda u: np.interp(u, np.linspace(0, 1, len(w)), w), tint("#D9C7A2", "#9A86B0", "#FFF0CC"), n=24, flat=.12, k=200)
    rs = RNG(3)
    pebbles = []
    for i in range(4, len(road)-2):
        for _ in range(2 + i//30):
            o = rs.uniform(-.75, .75)*w[i]
            T = road[i+1]-road[i]; T = T/np.linalg.norm(T)
            x, y = road[i] + np.array((-T[1], T[0]))*o
            pebbles.append((x, y, w[i]*rs.uniform(.1, .17)))
    for x, y, r in pebbles:
        m.ball(x, y, side(x, y)+.012, (r*1.2, r*.8, r*.5), tint("#B8A48E"))
    for x, y, s in ((-.62, -.3, .13), (-.5, -.4, .16), (-.64, -.56, .2), (.2, -.52, .12), (.36, -.62, .15), (.52, -.72, .19), (-.5, -.84, .26), (.0, -.64, .13), (.62, -.92, .25), (-.05, -.96, .2)):
        put(c, night_pine, x, y+s*.8, s, side(x, y)+.12)
    for x, y, s, a in bats:
        put(c, "🦇", x, y, s, .4, a)


def night_pine(c):
    m = Model(c, 0, 0, 0, (10, 0, 0))
    m.lathe([(.14, -1), (.12, -.5)], tint("#4A3A5E"), bevel=.02)
    for i, (y0, y1, r) in enumerate(((-.7, -.0, .72), (-.34, .34, .58), (0, .66, .44), (.34, 1.0, .29))):
        m.lathe([(.01, y0+.08), (r, y0), (r*.55, y0+(y1-y0)*.45), (.012, y1)], tint("#2F6A74", "#1B3558", "#6FB0A8"), bevel=.01, smooth=50, n=40)


piece("back-castle", CARD)(lambda c: castle(c, ()))
piece("back-castle-2", CARD)(lambda c: castle(c, ((.1, .5, .13, -12), (.5, .34, .1, 14), (-.52, .78, .09, 8))))


# ---------------------------------------------------------------- the beach

def island(c, cheeky=False):
    im = sky([(-1, "#A8F0F4"), (.05, "#A8F0F4"), (.45, "#5CD6F2"), (1, "#2AA6EA")])
    im = rays(glow(im, .32, .66, .4, "#FFF6B8", .75), .32, .66, "#FFFBE0", .4, 11, 6)
    m = ground(c, im)
    if cheeky:
        def sun(c):
            Model(c, 0, 0, -.4).slab(star(0, 0, 1.5, 1.02, 14, soft=.02), .24, rich("#FF9A2A"), bevel=.08)
            parts.head(c); parts.eyes(c); parts.smile(c); parts.tongue(c)
        put(c, sun, .32, .66, .17, -.2)
    else:
        put(c, lambda c: (Model(c, 0, 0, -.4).slab(star(0, 0, 1.5, 1.02, 14, soft=.02), .24, rich("#FF9A2A"), bevel=.08), Model(c).ball(0, 0, 0, .92, "sun")), .32, .66, .17, -.2)
    cloud(c, -.45, .82, -.3, .24); cloud(c, .0, .44, -.35, .17); cloud(c, .1, .36, -.4, .13)
    # sea: rows of swell, darker towards the horizon
    rows = [(.12, "#1E6ED6"), (.055, "#2580E0"), (-.02, "#2F95E8"), (-.1, "#3FAEEE"), (-.185, "#58C8F2")]
    for i, (y, col) in enumerate(rows):
        x = np.linspace(-1, 1, 90)
        amp, f = .006 + .004*i, 26 - 3.4*i
        edge = np.c_[x, y + amp*np.abs(np.sin(x*f*.5 + i*1.7))*1.8]
        m.slab(Polygon([*edge, (1, -.6), (-1, -.6)]), .1, rich(col), z=-.34+i*.05, bevel=.02)
        if i:
            m.slab(union(*[stroke(arc(a, y-.012-.006*i, .035+.012*i, .008+.002*i, 200, 340, 12), .007+.0015*i, .7) for a in np.arange(-.75 + .07*i, .8, .21-.012*i)]), .02, "white", z=-.28+i*.05, bevel=.004)
    put(c, "⛵", .44, .21, .15, -.12)

    def sand(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        t = -.29 + .035*np.sin(x*3.2+.6) + .12*np.exp(-((x+.42)/.3)**2)
        d = z - (-.06 + .42*np.clip(t-y, 0, 1)**.75)
        ripple = .0045*np.sin(y*70 + 5*np.sin(x*6) + 2*np.sin(x*17))*np.clip((t-y)*5, 0, 1)
        return smax(smax(d, y-t, .04)*.75, -.4-z, .02) + ripple
    clay(m, sand, (-.98, -1.1, -.42), (.98, -.08, .42), tint("#F7DB96", "#DDA95A", "#FFF4CE"), .014)
    x = np.linspace(-1, 1, 120)
    base = -.29 + .035*np.sin(x*3.2+.6) + .12*np.exp(-((x+.42)/.3)**2)
    foam = base + .014 + .012*np.sin(x*21) + .008*np.sin(x*37+1)
    m.slab(Polygon([*np.c_[x, foam], *np.c_[x, base-.02-.01*np.sin(x*17)][::-1]]), .06, "white", z=-.04, bevel=.018)
    put(c, "🌴", -.27, .02, .47, .28)
    put(c, "🦀", .34, -.62, .16, .4)
    Model(c, -.02, -.8, .4, (-25, 0, 15), .1).slab(star(0, 0, 1, .42, 5, soft=.12), .3, rich("#F2603A"), bevel=.14)
    put(c, "🐚", .52, -.84, .13, .4)
    put(c, "🥥", -.52, -.78, .11, .4)
    rng = RNG(2)
    for x, y in zip(rng.uniform(-.7, .7, 26), rng.uniform(-.95, -.45, 26)):
        m.ball(x, y, -.06+.42*max(-.29-y, 0)**.75+.004, (.009, .006, .006), tint("#C99652") if rng.random() < .6 else "white")
    for x, y, s in ((-.06, .74, .05), (.03, .68, .035), (.1, .8, .03)):                        # gulls
        m.slab(moved(union(stroke(arc(-.5, 0, .5, .36, 20, 160), .16, .7), stroke(arc(.5, 0, .5, .36, 20, 160), .16, .7)), x, y, s), .02, "white", z=.0, bevel=.006)


piece("back-island", CARD)(lambda c: island(c))
piece("back-island-2", CARD)(lambda c: island(c, True))


# ---------------------------------------------------------------- the ace up the sleeve

def sleeve(c, tone=0, out=0.0):
    from .faces import face
    X, Y = grid()
    a = np.arctan2(Y+.25, X+.15)
    im = glow(sky([(-1, "#FFC21E"), (1, "#FFDE2E")]), .12, .2, .6, "#FFF59A", .9)
    im = light(im, "#FFF6AE", .5*(np.sin(a*15 + 1.1) > 0)*np.clip(np.hypot(X+.15, Y+.25)-.1, 0, 1))
    m = ground(c, im)
    T = -36
    turn = lambda x, y: np.array((np.cos(np.radians(T))*x - np.sin(np.radians(T))*y, np.sin(np.radians(T))*x + np.cos(np.radians(T))*y))
    O = np.array((-.33, -.44))
    # the arm: cloth with stripes, slightly creased, and a starched cuff
    s = Model(c, *O, 0, (0, 0, T))
    n = 26
    arm = s.lathe([(.27, -.12), (.275, -.2), (.3, -.45), (.33, -.8), (.36, -1.4)], ["white", tint("#2C3C94")], bevel=0, n=n*8, band=lambda t, y: int(t*n*2) % 2, smooth=180)
    me = arm.data
    for v in me.vertices:
        x, y, z = v.co
        k = 1 + .035*np.sin(y*17 + np.arctan2(x, z)*1.6) + .02*np.sin(y*31 - x*6)
        v.co = (x*k, y, z*k)
    s.lathe([(.25, -.16), (.3, -.155), (.305, .07), (.29, .085), (.25, .085), (.24, .0)], "white", bevel=.01, n=96)
    s.ring(0, .058, 0, .303, .004, "lavender"); s.ring(0, -.13, 0, .303, .004, "lavender")
    s.slab(rbox(.09, -.155, .1, .08, .002), .02, "lavender", z=.285, bevel=.004)
    for y in (.01, -.08):
        s.lathe([(.034, 0), (.034, .016), (.024, .024)], shiny("gold", .7), (.15, y, .262), (90, 24, 0), bevel=.005)
        s.ball(.16, y, .287, (.014, .014, .01), shiny("red", .7))
    # three aces, fanned
    palm, grip = O + turn(-.02, .36), O + turn(.03, .52)
    for i, (rot, suit, lift) in enumerate(((-36, "clubs", .0), (-10, "hearts", .0), (16, "spades", out))):
        k = Model(c, *grip, .19+i*.026, (0, 0, T+rot), 1.08)
        w, h, y = .235, .317, .335+lift
        ob = k.slab(rbox(-w, y-h, w, y+h, .03), .018, "white", bevel=.007)
        k.print(ob, [(np.asarray(face(suit, "a", .8)), (-w, y-h, w, y+h))], (-w, y-h, w, y+h))
    # palm and fingers behind the fan, the tips folding round its far edge, the thumb holding it down in front
    hold = dict(index=(-8, 4, 8, 8), middle=(-8, 4, 8, 0), ring=(-8, 4, 8, -8), pinky=(-8, 4, 8, -16),
                thumb=((-.35, .35, .87), (.3, .8, .5), (.42, .9, -.05), 1.15))
    c.hand(f"skin{tone}", hold, *palm, .0, (0, 0, T-4), .56)


for _i, _tone in enumerate(("", "-light", "-medium-light", "-medium", "-medium-dark", "-dark")):
    piece("back-sleeve"+_tone, CARD)(lambda c, i=_i: sleeve(c, i))
    piece(f"back-sleeve{_tone}-2", CARD)(lambda c, i=_i: sleeve(c, i, .14))


# ---------------------------------------------------------------- Spider

@piece("back-spider", CARD)
def spider(c):
    im = glow(sky([(-1, "#1C1452"), (0, "#4A34A8"), (1, "#241A66")]), 0, .05, .6, "#8E6CF0", .95)
    X, Y = grid()
    im = light(im, "#B39CFF", .13*((np.abs((X*7) % 1-.5) + np.abs((Y*7) % 1-.5)) < .32))
    m = ground(c, im)
    silk = shiny("lavender", .5)
    hub = np.array((0, .1))
    rng = RNG(4)
    ang = np.radians(np.arange(0, 360, 22.5) + rng.uniform(-3, 3, 16))
    P = lambda a, r: hub + r*np.array((np.cos(a), np.sin(a)))
    for a in ang:
        m.tube([(*P(a, .02), -.3), (*P(a, 1.5), -.3)], .0055, silk)
    drops = []
    for i, r in enumerate((.1, .17, .25, .34, .44, .55, .67, .8, .94, 1.09)):
        for a, b in zip(ang, np.r_[ang[1:], ang[0]+2*np.pi]):
            r2 = r*(1+.03*np.sin(a*3+i))
            p, q = P(a, r2), P(b, r2)
            mid = (p+q)/2*.86 + hub*.14
            m.tube([(x, y, -.3) for x, y in spline([p, mid, q], n=6)], .0042, silk)
            if rng.random() < .22 and i > 2:
                drops.append(mid)
    dew = glass("#EAF4FF", .2)
    for x, y in drops:
        m.ball(x, y, -.27, .014, dew); m.ball(x-.004, y+.005, -.257, .004, "white")
    frame_ = rbox(-.665, -.915, .665, .915, .05)
    m.slab(frame_.difference(frame_.buffer(-.022)), .06, shiny("gold", .6), z=-.2, bevel=.012)
    m.slab(frame_.buffer(-.038).difference(frame_.buffer(-.046)), .05, shiny("gold", .6), z=-.2, bevel=.004)
    from .faces import SHAPE
    for (sx, sy), g in zip(((-1, 1), (1, 1), (-1, -1), (1, -1)), ("spades", "hearts", "diamonds", "clubs")):
        m.slab(moved(rotated(SHAPE[g], 0 if sy > 0 else 180), sx*.56, sy*.81, .055), .06, shiny("gold", .6), z=-.18, bevel=.02)
    m.tube([(0, 1.1, -.05), (0, .3, -.05)], .008, silk)
    put(c, "🕷️", 0, .02, .56, .25)
