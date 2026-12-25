"""Events, medals, sports, games and crafts."""
from emojikit.gear import *
from emojikit.gear import T
from emojikit.palette import INK
from emojikit.parts import heart_shape
from . import emoji


# ---------------------------------------------------------------- events

@emoji("🎃")
def pumpkin(c):
    m = Gear(c, 0, -.1, 0, (8, 0, 0))

    def f(P):
        a = np.arctan2(P[..., 0], P[..., 2])
        r = np.hypot(P[..., 0], P[..., 2])
        groove = .075*np.abs(np.sin(a*5))**.6*np.clip(r/.35, 0, 1)
        d = ellipsoid(P, (0, -.02, 0), (.84, .7, .72)) - groove + .02
        return smax(d, -ellipsoid(P, (0, .72, 0), (.3, .16, .3)), .12)
    ob = m.clay(f, (-1, -.95, -.9), (1, .9, .9), "orange", .024)
    eye = poly((-.52, .06), (-.2, .06), (-.3, .4), r=.03)
    face = union(eye, affinity.scale(eye, -1, 1, origin=(0, 0)), poly((-.1, -.1), (.1, -.1), (0, .09), r=.02))
    grin = Polygon(np.r_[arc(0, .02, .64, .56, 200, 340), arc(0, .06, .62, .34, 335, 205)])
    grin = grin.difference(union(rbox(-.28, -.36, -.12, -.16, .01), rbox(.12, -.36, .28, -.16, .01), rbox(-.09, -.7, .09, -.42, .01)))
    m.print(ob, [(union(face, grin).buffer(.045), "#8E3606"), (union(face, grin), "#FFE24A")])
    p = spline([(0, .5), (.01, .72), (.1, .9), (.2, .98)])
    m.tube([(a, b, 0) for a, b in p], list(np.linspace(.13, .085, len(p))), "green")


def tree_tier(m, y, r, h, mat="green", waves=9, lift=.05, phase=0):
    a = np.linspace(0, 2*math.pi, 108, endpoint=False)
    w = np.abs(np.sin(a*waves/2+phase))
    rings = []
    for t in (0, .02, .1, .3, .6, .85, 1):
        q = r*(1-t)**.92*(1+.13*w*(1-t)) + .015
        rings.append(np.c_[q*np.sin(a), y + h*t - lift*w*(1-t)**3*1.4, q*np.cos(a)])
    inner = np.c_[rings[0][:, 0]*.5, np.full(len(a), y+h*.16), rings[0][:, 2]*.5]
    return m.loft([inner]+rings, mat, sharp=70)


@emoji("🎄")
def christmas_tree(c):
    m = Gear(c, 0, -.02, 0, (12, 10, 0), .97)
    m.rod((0, -.95, 0), (0, -.6, 0), .13, "hair")
    for i, (y, r, h) in enumerate(((-.74, .72, .62), (-.38, .57, .56), (-.02, .42, .5), (.3, .28, .42))):
        tree_tier(m, y, r, h, phase=i*.9)
    for i, (y, a, r) in enumerate(((-.63, -38, .62), (-.66, 4, .67), (-.62, 44, .62), (-.27, -20, .5), (-.28, 25, .5), (.07, -34, .36),
                                   (.06, 12, .37), (.38, -8, .22))):
        m.ball(r*math.sin(R(a)), y, r*math.cos(R(a)), .078, ("red", "sun", "blue")[i % 3])
    m.slab(star(0, 0, .22, .1, soft=.015), .1, "sun", loc=(0, .78, .02), rot=(0, 0, 0), bevel=.04)


def night_glow(inner, mid, sky, k=300):
    """Round glow of light on a dark sky as a picture."""
    y, x = np.mgrid[1:-1:k*1j, -1:1:k*1j]
    r = np.hypot(x, y)[..., None]
    col = lambda h: rgba(h)[:3].astype(float)
    im = col(sky) + (col(mid)-col(sky))*np.exp(-(r/.62)**2) + (col(inner)-col(mid))*np.exp(-(r/.24)**2)
    return np.dstack([np.clip(im, 0, 255), np.full((k, k), 255)]).astype(np.uint8)


def fireworks(cols, glow, streaks=22, seed=3, sparks=False):
    rng = np.random.default_rng(seed)
    marks = [(night_glow(*glow), (-.78, -.78, .78, .78))]
    for i in range(streaks):
        a = 2*math.pi*(i+rng.uniform(-.2, .2))/streaks
        r1 = rng.uniform(.6, .73) if i % 2 else rng.uniform(.42, .56)
        d = np.array([math.cos(a), math.sin(a)])
        n = np.array([-d[1], d[0]])
        w = .022
        marks.append((poly(d*.05-n*w*.3, d*.05+n*w*.3, d*r1+n*w, d*r1-n*w), cols[i % len(cols)]))
        marks.append((ell(*(d*r1), w*1.3), cols[(i+1) % len(cols)]))
        if sparks:
            for q in (.6, .92):
                e = d*r1*q
                marks.append((stroke([e, e+(d*.6+n*rng.choice((-1, 1))*.8)*.15], .024), cols[(i+1) % len(cols)]))
    return marks


@emoji("🎆")
def fireworks_(c):
    m = photo(c, fireworks(("#FF8AD0", "#FFD8F6", "#C08CFF", "#FFFFFF"), ("#FFC0F0", "#A03CA8", "#1C1A4C")), sky="#1C1A4C")
    m.slab(spark(.2, .3, 6), .08, "white", z=.1, bevel=.03)


@emoji("🎇")
def sparkler(c):
    m = photo(c, fireworks(("#FFC83C", "#FFF6C0", "#FFA436"), ("#FFE890", "#D8640C", "#2A1A2C"), 24, 5, True), sky="#2A1A2C")
    m.rod((0, -.8, .1), (0, -.05, .1), .025, "dark")
    m.slab(spark(.22, .3, 6), .08, "bulb", z=.13, bevel=.03)


@emoji("🧨")
def firecracker(c):
    m = Gear(c, -.24, -.24, 0, (16, 0, 22), 1.02)
    m.lathe([(.38, -.64), (.38, .6)], "red", bevel=.03)
    for y in (-.5, .47):
        m.lathe([(.392, y-.055), (.392, y+.055)], "gold")
    m.lathe([(.3, .58), (.3, .612)], "crust")
    g = Gear(c)
    p = spline([(-.42, .43), (-.38, .72), (-.1, .84), (.16, .62), (.36, .5), (.56, .46)])
    g.rope([(a, b, .12) for a, b in p], .05, "cream", 12)
    burst(g, .62, .42, .2, .36, 9)


@emoji("✨")
def sparkles(c):
    for x, y, s in ((.2, -.08, .8), (-.6, .56, .4), (-.52, -.6, .42)):
        m = Gear(c, x, y, 0, (0, 0, 0), s)
        m.pillow(spark(1.05, .3), "gold", .8)


def balloon(c, x, y, s, mat="red", string=((0, -.72), (.05, -.95), (-.06, -1.2), (.1, -1.5))):
    m = Gear(c, x, y, 0, (0, 0, 0), s)
    g = spline([(.004, -.8), (.12, -.74), (.42, -.42), (.68, .1), (.6, .56), (.32, .84), (.004, .92)])
    m.lathe(np.maximum(g, (.004, -9)), mat, smooth=180, bevel=0)
    m.lathe([(.02, -.76), (.05, -.8), (.12, -.9), (.09, -.91), (.02, -.86)], mat, smooth=80)
    m.tube([(a, b, 0) for a, b in spline(string)], .018, "steel")


@emoji("🎈")
def red_balloon(c): balloon(c, 0, .12, .93, string=((0, -.88), (.05, -.96), (-.05, -1.03), (.04, -1.13)))


@emoji("🎉")
def party_popper(c):
    m = Gear(c, -.34, -.32, 0, (34, 0, -42), 1.16)
    ys = np.linspace(-.72, .5, 90)
    m.lathe([(.02+.44*(t+.72)/1.22, t) for t in ys], ["sun", "purple"], n=120, bevel=0, band=lambda a, t: int((t*2.4 + a) % 1 < .3))
    m.lathe([(.03, .3), (.42, .5), (.475, .5), (.475, .56), (.43, .56), (.05, .34)], "gold", bevel=.01)
    m.lathe([(.02, .2), (.425, .553), (.43, .566), (.02, .26)], "flame", bevel=0)
    g = Gear(c)
    streamer(g, (.0, .08, .25), (.2, .9, .1), "pink", .08, 2)
    streamer(g, (.12, .0, .3), (.86, .78, .1), "blue", .09, 2.6)
    streamer(g, (.16, -.1, .3), (.92, .08, .1), "red", .08, 2)
    confetti(c, ((-.32, .74), (-.12, .5), (.46, .92), (.3, .5), (.62, .34), (.86, .42), (.68, -.12), (.42, -.4), (.9, -.24), (-.5, .42), (.56, .66)), .11)


@emoji("🎊")
def confetti_ball(c):
    p = np.r_[[(.5*math.sin(t)+1e-3, -.5*math.cos(t)) for t in np.linspace(0, math.pi/2, 24)],
              [(.44*math.cos(t)+1e-3, -.44*math.sin(t)) for t in np.linspace(0, math.pi/2, 20)]]
    for k in (-1, 1):
        m = Gear(c, k*.43, .37, 0, (14, 0, 180-k*32), 1.04)
        m.lathe(p, "gold", bevel=0, smooth=60)
        m.ring(0, 0, 0, .485, .03, "sun")
    g = Gear(c, 0, 0, .1)
    g.ball(0, .8, .1, .1, "red")
    for x, y, mat, t in ((-.44, -.7, "red", 2.4), (-.16, -.92, "blue", 2.8), (.16, -.8, "sun", 2.6), (.44, -.92, "pink", 2.6)):
        streamer(g, (x*.8, .3, 0), (x, y, .1), mat, .075, t, .085)
    confetti(c, ((-.72, -.12), (-.8, -.52), (-.6, -.84), (.72, -.2), (.82, -.6), (.66, .02), (.3, -.02), (-.3, -.1), (-.02, .25), (.02, -.4), (.7, -.88)), .12)


def bamboo(m, a, b, r, mat="green", nodes=(.3, .65), cut=False):
    """Stalk with raised joints; cut shows a slanted open top."""
    a, b = np.array(a, float), np.array(b, float)
    L = np.linalg.norm(b-a)
    prof = [(r, 0)]
    for t in nodes:
        y = L*t
        prof += [(r*.98, y-r*.22), (r*1.14, y-r*.08), (r*1.14, y+r*.08), (r*.98, y+r*.22)]
    m.turned(a, b, prof + [(r, L)], mat, bevel=0, smooth=60)


def bamboo_leaf(m, x, y, z, rot, L=.55, mat="green", turn=0):
    g = Polygon(np.r_[arc(L/2, -.14*L*2.2, L*.52, L*.42, 150, 30), arc(L/2, .14*L*2.2, L*.52, L*.42, -30, -150)]).buffer(.004)
    m.pillow(g, mat, .28, loc=(x, y, z), rot=(0, turn, rot))


@emoji("🎋")
def tanabata(c):
    m = Gear(c, 0, 0, 0, (0, 0, -7))
    bamboo(m, (-.45, -.97, 0), (-.45, .95, 0), .17, nodes=(.24, .56, .86))
    m.tube([(x, y, .05) for x, y in spline([(-.42, .62), (-.05, .8), (.3, .74), (.62, .52)])], .03, "green")
    for x, y, r, L in ((-.1, .8, 40, .5), (.16, .78, -78, .62), (.36, .7, 20, .56), (.6, .54, -58, .5), (-.32, .22, -30, .42), (-.32, .22, 22, .42)):
        bamboo_leaf(m, x, y, .1, r, L)
    s = Gear(c, .3, -.28, .1, (0, 14, 8))
    flat_box(s, -.16, .0, 0, .3, .86, .035, "red", [(ell(0, .36, .035), "#8E140C")], .02)
    flat_box(s, .3, -.1, .06, .3, .86, .035, "sun", [(ell(0, .36, .035), "#B07A10"), (star(0, -.02, .12, .055), "#EC4632")], .02)
    m.tube([(.22, .72, .1), (.2, .3, .12), (.18, .12, .1)], .01, "cream")


@emoji("🎍")
def kadomatsu(c):
    m = Gear(c, 0, -.02, 0, (12, 0, 0))
    for x, z, top, r in ((-.22, .02, .56, .17), (.22, .02, .4, .17), (0, -.12, .86, .18)):
        def f(P, x=x, z=z, top=top, r=r):
            d = np.hypot(P[..., 0]-x, P[..., 2]-z)
            j = .018*np.exp(-((P[..., 1]-(top-.42))/.03)**2)
            q = smax(d - r - j, -(P[..., 1]+.4), .02)
            slope = (P[..., 1]-top) + (P[..., 2]-z)*1.1
            q = smax(q, slope, .012)
            return smax(q, -np.maximum(d-r*.62, (top-.5)-P[..., 1]), .01)
        ob = m.clay(f, (x-.24, -.42, z-.24), (x+.24, top+.26, z+.24), "green", .02)
        lip = ell(x, top, r*.9, r*.78)
    for k in (-1, 1):
        for a in (20, 45, 70, 95, 118):
            t = R(90-k*a)
            m.rod((k*.3, -.32, .1), (k*.3+.46*math.cos(t), -.3+.4*math.sin(t), .12), .022, "green", .008)
        m.ball(k*.42, -.14, .3, .07, "red"); m.ball(k*.3, -.06, .32, .06, "red")
    m.lathe([(.46, -.9), (.47, -.3)], "crust", bevel=.04)
    m.lathe([(.5, -.97), (.62, -.94), (.62, -.86), (.48, -.82)], "cream", bevel=.03)
    for y in (-.42, -.62):
        m.rope([(.475*math.cos(t), y, .475*math.sin(t)) for t in np.linspace(0, 2*math.pi, 90)], .045, "cream", 22)


def hina(m, x, robe, under, lady):
    """Seated court doll."""
    def f(P):
        Q = P-(x, 0, 0)
        y = Q[..., 1]
        w = np.interp(y, [-.95, -.7, -.2, .1, .22], [.46, .42, .26, .2, .1])
        d = np.sqrt((Q[..., 0]/w)**2 + (Q[..., 2]/(w*.8))**2)*w - w
        d = smax(smax(d*.8, -.92-y, .04), y-.24, .06)
        for k in (-1, 1):
            d = smin(d, capsule3(Q, (k*.2, .06, .05), (k*.32, -.28, .2), .11, .17), .05)
        return d
    ob = m.clay(f, (x-.56, -1, -.5), (x+.56, .32, .5), robe, .022)
    v = poly((x-.13, .22), (x+.13, .22), (x, -.12))
    m.print(ob, [(v.buffer(.1).intersection(rbox(x-.5, -.5, x+.5, .5, .01)), under[0]), (v.buffer(.05), under[1]), (v, "#FFFFFF"),
                 (rbox(x-.5, -.74, x+.5, -.66, .01), under[0]), (union(*[ell(x+a, b, .055) for a, b in ((-.26, -.5), (.27, -.52), (0, -.56), (-.14, -.84), (.16, -.84))]), under[1])])
    hd = m.ball(x, .42, .08, (.21, .23, .2), "cream" if False else T("#FBE3D0"))
    m.print(hd, [(union(ell(-.36, -.05, .1, .13), ell(.36, -.05, .1, .13)), INK), (ell(0, -.5, .13, .1), "#D8402E")])
    m.ball(x, .5, -.02, (.25, .24, .22), "hairdark")
    if lady:
        m.ball(x, .34, -.12, (.33, .28, .1), "hairdark")
        for i in (-1, 0, 1):
            m.lathe([(.03, 0), (.045, .06), (.01, .2)], "gold", (x+i*.1, .7, .06), (0, 0, -i*18))
        m.ring(x, .7, .02, .15, .03, "gold")
        g = Polygon([(0, 0)] + [(math.cos(R(t))*.3, math.sin(R(t))*.3) for t in range(40, 141, 10)])
        m.slab(g, .04, "sun", loc=(x, -.34, .4), bevel=.012)
    else:
        m.lathe([(.13, .66), (.11, .84), (.02, .87)], "dark", (x, 0, .0), bevel=.02)
        m.slab(rbox(-.055, 0, .055, .3, .05), .04, "dark", loc=(x+.03, .8, -.06), bevel=.015)
        m.slab(rbox(-.04, -.02, .04, .34, .02), .03, "crust", loc=(x, -.34, .42), bevel=.01)


@emoji("🎎")
def dolls(c):
    m = Gear(c, 0, 0, 0, (6, 0, 0), .96)
    hina(m, -.47, "indigo", ("#F2C230", "#8FC4F6"), False)
    hina(m, .47, "red", ("#F2C230", "#7ABF6A"), True)


def koi(m, x, y, mat, accent, L=1.3, h=.4):
    """Windsock carp swimming to the right end of its line, mouth at the pole."""
    a = np.linspace(0, 2*math.pi, 40, endpoint=False)
    rings = []
    for t in np.linspace(0, 1, 26):
        q = h*np.interp(t, [0, .08, .3, .7, 1], [.42, .5, .52, .36, .24])
        cy = .05*math.sin(t*5)
        rings.append(np.c_[np.full(40, t*L), cy + q*np.cos(a), q*.72*np.sin(a)])
    ob = m.loft(rings, mat, loc=(x, y, 0), sharp=70)
    marks = [(ell(.0, 0, .24, h*.8), "#FFFFFF")]
    for i in range(5):
        for j in range(-2, 3):
            cx, cy = .42+i*.17, j*.15+(.075 if i % 2 else 0)
            marks += [(stroke(arc(cx, cy, .085, .085, -80, 80), .032), accent)]
    marks += [(ell(.15, .06, .085), "#FFFFFF"), (ell(.16, .06, .055), "#26232E"), (stroke(arc(.22, 0, .06, .3, -70, 70), .035), accent)]
    m.print(ob, marks)
    tail = blob((L-.06, .05), (L+.18, .22), (L+.34, .3), (L+.24, .02), (L+.34, -.26), (L+.16, -.16), (L-.06, -.06))
    m.pillow(affinity.translate(tail, x, y+.02), mat, .35)
    m.ring(x+.01, y, 0, h*.4, .035, "white", (0, 0, 90))
    m.pillow(poly((x+.5, y+.17), (x+.72, y+.36), (x+.86, y+.13), r=.03), mat, .3)
    m.pillow(poly((x+.46, y-.17), (x+.66, y-.36), (x+.76, y-.13), r=.03), mat, .3)


@emoji("🎏")
def carp_streamer(c):
    m = Gear(c, 0, 0, 0, (0, -6, 0))
    m.rod((-.8, -.97, 0), (-.8, .8, 0), .05, "gold")
    m.ball(-.8, .86, 0, .1, "sun")
    koi(m, -.7, .4, "blue", "#2E4FA8", 1.26, .46)
    koi(m, -.7, -.4, "red", "#FFD24A", 1.26, .46)


@emoji("🎐")
def wind_chime(c):
    m = Gear(c, -.1, .28, 0, (10, 0, -6))
    m.ring(0, .68, 0, .07, .022, "red", (90, 0, 0))
    g = glass("#A8D4F6", .3)
    pr = [(.02, .58)] + [(.56*math.sin(t), .02+.56*math.cos(t)) for t in np.linspace(.1, 2.0, 30)]
    m.lathe(pr, g, bevel=0, smooth=180)
    m.ring(0, -.21, 0, .51, .028, "water")
    ob = m.slab(union(*[ell(.13*math.cos(R(t)), .13*math.sin(R(t)), .075) for t in range(18, 378, 72)]), .03, "indigo", loc=(-.2, .1, .5), rot=(0, -20, 0), bevel=.012)
    m.slab(union(*[ell(.1*math.cos(R(t)), .1*math.sin(R(t)), .06) for t in range(18, 378, 72)]), .03, "purple", loc=(.24, .3, .4), rot=(-30, 30, 0), bevel=.012)
    m.rod((0, .5, 0), (0, -.66, 0), .014, "dark")
    m.ball(0, -.3, 0, .085, "steel")
    P = np.array([[(.04+(u-.5)*.42+.05*math.sin(v*4), -.62-v*.62, .1*math.sin(v*4+.6)) for u in np.linspace(0, 1, 6)] for v in np.linspace(1, 0, 24)])
    marks = [(union(*[ell(x+.07*math.cos(R(t)), y+.07*math.sin(R(t)), .045) for t in range(18, 378, 72)]), "#F47E94") for x, y in ((.13, .47), (.3, .2))]
    m.surface(P, "paper", .03, picture([(rbox(0, 0, .42, .62, .001), "#FFFFFF"), *marks], (0, 0, .42, .62)))


@emoji("🎑")
def moon_viewing(c):
    m = photo(c, [(rbox(-.8, -.8, .8, -.42, .001), "#2F6B4C"), (rbox(-.8, -.42, .8, -.1, .001), "#5558B4"),
                  (union(*[ell(x, y, .02) for x, y in ((-.1, .6), (-.3, .3), (.1, .2), (-.6, .55), (.0, -.02))]), "#FFFFFF")], sky="#33357E")
    m.ball(.36, .36, .06, (.3, .3, .09), "sun")
    m.box(.24, -.62, .2, .82, .1, .3, "crust")
    m.box(.24, -.72, .2, .5, .14, .26, "crust")
    for x, y in ((-.02, -.45), (.24, -.45), (.5, -.45), (.11, -.23), (.37, -.23), (.24, -.02)):
        m.ball(x, y, .24, .14, "white")
    for x, y, b in ((-.62, .42, .34), (-.44, .16, .36), (-.72, .0, .2)):
        p = spline([(-.62, -.74), (-.62+(x+.62)*.3, -.3), (x-.02, y), (x+b, y-.02)])
        m.tube([(u, v, .14) for u, v in p], .018, "green")
        q = p[-16:]
        for u, v in q[::2]:
            m.ball(u, v, .15, (.05, .085, .03), "cream", (0, 0, 40))


@emoji("🧧")
def red_envelope(c):
    m = Gear(c, 0, 0, 0, (5, -16, 4), 1)
    m.slab(rbox(-.6, -.92, .6, .92, .06), .09, "red", bevel=.03)
    flap = Polygon(np.r_[[(-.6, .92), (-.6, .62)], arc(0, .62, .6, .46, 180, 360), [(.6, .92)]]).buffer(-.05).buffer(.05)
    m.slab(flap, .06, "red", z=.06, bevel=.02)
    m.lathe([(.01, 0), (.3, 0), (.3, .05), (.01, .06)], "gold", (0, .2, .08), (90, 0, 0), bevel=.015)
    m.slab(text("福", 0, .2, .36), .03, "red", z=.15, bevel=.008)
    for y in (-.62, -.72):
        m.slab(rbox(-.42, y-.02, .42, y+.02, .02), .03, "gold", z=.05, bevel=.01)


def bow(m, mat="pink", s=1.0, tails=True):
    """Soft bow, knot at the origin."""
    for k in (-1, 1):
        w = lambda g: affinity.scale(g, k*s, s, origin=(0, 0))
        if tails:
            m.pillow(w(poly((.02, -.02), (.2, -.08), (.62, -.7), (.38, -.68), (.24, -.86), r=.04)), mat, .32, rot=(0, k*10, 0))
        loop = blob((.0, .0), (.16, .2), (.56, .5), (.84, .46), (.88, .1), (.84, -.24), (.56, -.24), (.18, -.1))
        m.pillow(w(loop), mat, .5, loc=(0, 0, .1*s), rot=(0, k*-12, 0))
        m.pillow(w(blob((.3, .12), (.62, .2), (.74, .1), (.62, .0))), T("#C9486A") if mat == "pink" else mat, .2, loc=(0, 0, .42*s), rot=(0, k*-12, 0))
    m.pillow(rbox(-.17*s, -.2*s, .17*s, .2*s, .1*s), mat, .8, loc=(0, 0, .28*s))


@emoji("🎀")
def ribbon(c):
    bow(Gear(c, 0, .14, 0, (0, 0, 0), 1.02))


@emoji("🎗️")
def reminder_ribbon(c):
    m = Gear(c, 0, 0, 0, (0, -8, 0))
    p = spline([(-.46, -.96), (-.08, -.3), (.24, .3), (.27, .62), (0, .8), (-.27, .62), (-.24, .3), (.08, -.3), (.46, -.96)], n=12)
    t = np.gradient(p, axis=0)
    t /= np.linalg.norm(t, axis=1)[:, None]
    z = .12*np.tanh(np.linspace(3, -3, len(p)))
    m.band(np.c_[p, z], .27, T("#F6C024"), .05, up=np.c_[-t[:, 1], t[:, 0], np.zeros(len(p))])


# ---------------------------------------------------------------- tickets, medals

def ticket_shape(w, h, r=.13, teeth=0):
    g = rbox(-w, -h, w, h, .05)
    return g.difference(union(*[ell(x, y, r) for x in (-w, w) for y in ((0,) if not teeth else np.linspace(-h, h, teeth))]))


@emoji("🎟️")
def admission_tickets(c):
    m = Gear(c, 0, 0, 0, (6, -14, 8), 1)
    ob = m.slab(ticket_shape(.92, .5, .15), .09, T("#F2657A"), bevel=.03)
    ink = "#8E2238"
    m.print(ob, [(rbox(-.7, -.4, .7, .4, .04).difference(rbox(-.665, -.365, .665, .365, .02)), ink), (text("ADMIT", 0, .16, .24, .84), ink), (text("ONE", 0, -.17, .24, .6), ink),
                 (union(*[rbox(k*.58-.012, y-.05, k*.58+.012, y+.05, .01) for k in (-1, 1) for y in np.linspace(-.27, .27, 4)]), ink)])


@emoji("🎫")
def ticket(c):
    m = Gear(c, 0, 0, 0, (6, -14, 8), 1)
    ob = m.slab(ticket_shape(.92, .5, .05, 9), .09, T("#FFE25A"), bevel=.03)
    ink = "#3A3226"
    m.print(ob, [(text("LIVE", -.38, .24, .22, .62), ink), (text("SHOW", -.38, -.05, .22, .66), ink), (rbox(-.7, -.34, -.06, -.27, .03), "#EC4632"),
                 (union(*[rbox(.25, y-.035, .28, y+.035, .01) for y in np.linspace(-.42, .42, 7)]), ink),
                 (rbox(.38, -.02, .76, .38, .05), ink), (text("A", .57, .18, .28), "#FFE25A"), (rbox(.38, -.32, .76, -.25, .03), ink), (rbox(.38, -.18, .66, -.11, .03), ink)])


for _ch, _n, _mat in (("🥇", "1", "gold"), ("🥈", "2", T("#BCC6DC")), ("🥉", "3", T("#D08848"))):
    emoji(_ch)(lambda c, n=_n, m=_mat: medal(c, text(n, 0, 0, .56), m))

@emoji("🏅")
def sports_medal(c): medal(c, star(0, -.02, .42, .19, soft=.02))


@emoji("🎖️")
def military_medal(c):
    m = Gear(c, 0, 0, 0, (0, -10, 0), 1)
    for i, col in enumerate(("#EC4632", "#FFFFFF", "#3E66C8", "#FFFFFF", "#EC4632")):
        x, w = (-.31, -.15, 0, .15, .31)[i], (.2, .1, .2, .1, .2)[i]
        m.slab(rbox(x-w/2-.005, .3, x+w/2+.005, .94, .01), .07, T(col), bevel=.01)
    m.slab(rbox(-.46, .84, .46, .96, .05), .14, "gold", bevel=.04)
    m.slab(poly((-.41, .32), (.41, .32), (.08, .1), (-.08, .1), r=.02), .09, "gold", bevel=.03)
    m.ring(0, .06, 0, .09, .032, "gold", (90, 0, 0))
    m.pillow(star(0, -.42, .6, .26, soft=.02), "gold", .55, loc=(0, 0, .02))
    m.lathe([(.01, 0), (.17, 0), (.15, .05), (.01, .06)], "red", (0, -.41, .2), (90, 0, 0), bevel=.02)


@emoji("🏆")
def trophy(c):
    m = Gear(c, 0, .02, 0, (12, -16, 0), 1)
    m.lathe([(.03, -.32), (.2, -.2), (.4, .06), (.52, .5), (.55, .84), (.58, .9), (.54, .9), (.48, .5), (.02, .2)], "gold", bevel=.015, smooth=60)
    m.lathe([(.3, -.62), (.28, -.56), (.09, -.46), (.075, -.38), (.13, -.34), (.13, -.29), (.05, -.26)], "gold", smooth=50)
    m.lathe([(.45, -.94), (.45, -.76), (.36, -.72), (.36, -.61)], "hair", bevel=.03)
    for k in (-1, 1):
        p = spline([(k*.5, .72), (k*.78, .76), (k*.86, .5), (k*.66, .2), (k*.32, .02)])
        m.tube([(a, b, 0) for a, b in p], .055, "gold")
    m.pillow(star(0, .42, .22, .1, soft=.015), "red", .4, loc=(0, 0, .52), rot=(-6, 0, 0))
    ob = m.slab(rbox(-.2, -.9, .2, -.79, .02), .03, "gold", z=.45, bevel=.01)


# ---------------------------------------------------------------- balls

def ico():
    g = (1+5**.5)/2
    v = np.array([(0, a, b*g) for a in (-1, 1) for b in (-1, 1)])
    v = np.r_[v, v[:, [2, 0, 1]], v[:, [1, 2, 0]]]
    return v/np.linalg.norm(v[0])


def soccer(P):
    v = ico()
    n = [w for w in v]
    h = [.9393]*12
    for i in range(12):
        for j in range(i):
            for k in range(j):
                if v[i]@v[j] > .4 and v[j]@v[k] > .4 and v[i]@v[k] > .4:
                    s = v[i]+v[j]+v[k]
                    n.append(s/np.linalg.norm(s))
                    h.append(.9149)
    q = np.sort(P@np.array(n).T/np.array(h), axis=1)
    which = (P@np.array(n).T/np.array(h)).argmax(1)
    seam = np.clip((.022-(q[:, -1]-q[:, -2]))/.006+.5, 0, 1)
    return paint("#F4F6FF", (which < 12, "#26262F"), (seam, "#4A5068"))


def seam_curve(a=.44, n=700):
    t = np.linspace(0, 2*math.pi, n)
    q = np.c_[np.cos(t)*(1-a/2)+a/2*np.cos(3*t)*1.0, np.sin(t)*(1-a/2)-a/2*np.sin(3*t)*1.0, 1.05*a**.5*1.35*np.sin(2*t)*.75]
    return q/np.linalg.norm(q, axis=1)[:, None]


def stitched(base, ink, line):
    k = seam_curve()
    t = np.gradient(k, axis=0)
    t /= np.linalg.norm(t, axis=1)[:, None]
    b = np.cross(k, t)
    s = [k[i] + b[i]*q*u*.11 + t[i]*u*.045 for i in range(0, len(k), 13) for q in (-1, 1) for u in np.linspace(.0, 1, 14)]
    s = np.array(s)
    s /= np.linalg.norm(s, axis=1)[:, None]
    return lambda P: paint(base, (near(P, k, .013), line), (near(P, s, .02), ink))


def great(n, m=720):
    n = np.array(n, float)/np.linalg.norm(n)
    a = np.cross(n, (.3, .5, .8)); a /= np.linalg.norm(a)
    b = np.cross(n, a)
    t = np.linspace(0, 2*math.pi, m)[:, None]
    return a*np.cos(t)+b*np.sin(t)


def small(n, h, m=720):
    n = np.array(n, float)/np.linalg.norm(n)
    return great(n, m)*math.sqrt(1-h*h) + n*h


def ball(c, mat, pattern, turn, x=0, y=0, r=.9, z=0):
    Gear(c).painted_ball(x, y, z, r, mat, pattern, turn)


def basketball(P):
    lines = np.vstack([great((1, 0, 0)), great((0, 1, 0)), small((1, 0, 0), .62), small((1, 0, 0), -.62)])
    return paint("#F4872C", (near(P, lines, .028), "#4A2414"))


def volleyball(P):
    ax = np.abs(P).argmax(1)
    top = np.abs(P).max(1)
    Q = P/top[:, None]
    u = np.where(ax == 0, Q[:, 1], np.where(ax == 1, Q[:, 2], Q[:, 0]))       # strips on each face run at right angles to its neighbours'
    w = np.where(ax == 0, Q[:, 2], np.where(ax == 1, Q[:, 0], Q[:, 1]))
    edge = 1-np.maximum(np.abs(u), np.abs(w))
    line = np.minimum(edge, np.abs(np.abs(u)-.34))
    tone = np.where(np.abs(u) < .34, 1, 0)
    return paint("#F6F8FF", (tone*(ax == 0), "#8FB6EE"), (tone*(ax == 1), "#FFD95A"), (tone*(ax == 2), "#8FB6EE"), (np.clip((.03-line)/.012+.5, 0, 1), "#6A749A"))


emoji("⚽")(lambda c: ball(c, "white", soccer, (18, -14, 6)))
emoji("⚾")(lambda c: ball(c, "white", stitched("#F4F6FF", "#E03A2C", "#A8B0CC"), (-6, 8, 62)))
emoji("🥎")(lambda c: ball(c, T("#E2EE3C"), stitched("#E2EE3C", "#E03A2C", "#A6B01C"), (-6, 8, 62)))
emoji("🏀")(lambda c: ball(c, "orange", basketball, (-24, 28, -24)))
emoji("🏐")(lambda c: ball(c, "white", volleyball, (24, -34, 12)))
emoji("🎾")(lambda c: ball(c, T("#CBE63A"), lambda P: paint("#CBE63A", (near(P, seam_curve(), .055), "#F8FBEA")), (-6, 8, 68)))


def oval_ball(c, mat, L=.98, r=.6, stripes=True):
    m = Gear(c, 0, 0, 0, (0, -24, -44), 1)
    y = np.linspace(-1, 1, 60)
    prof = [(r*max(1e-3, (1-abs(t)**2.1))**.62, L*t) for t in y]
    band = (lambda a, t: int(.5 < abs(t)/L < .68)) if stripes else None
    m.lathe(prof, [mat, "white"], bevel=0, smooth=180, band=band)
    z = lambda t, a=0: r*(1-abs(t/L)**2.1)**.62
    lace = "white" if stripes else "dark"
    m.tube([(0, t, z(t)+.012) for t in np.linspace(-.42, .42, 20)], .026, lace)
    for t in np.linspace(-.34, .34, 6):
        q = z(t)
        m.tube([(q*math.sin(a), t, q*math.cos(a)+.012) for a in np.linspace(-.27, .27, 9)], .034, lace)
    for a in (-52, 52):
        m.tube([(z(t)*math.sin(R(a)), t, z(t)*math.cos(R(a))) for t in np.linspace(-.93, .93, 50)], .009, "hair")


emoji("🏈")(lambda c: oval_ball(c, T("#A2512A"), .98, .66))
emoji("🏉")(lambda c: oval_ball(c, T("#D9954A"), .95, .66, False))


@emoji("🥏")
def frisbee(c):
    m = Gear(c, 0, 0, 0, (52, 0, 40), 1)
    m.lathe([(.7, -.13), (.88, -.1), (.92, 0), (.86, .1), (.66, .15), (.62, .135), (.01, .15)], "blue", smooth=50, bevel=.01, n=110)
    for r in (.3, .5):
        m.ring(0, .148, 0, r, .022, "white" if r < .4 else "blue")
    m.slab(star(0, 0, .2, .09, soft=.01), .03, "white", loc=(0, .16, 0), rot=(-90, 0, 0), bevel=.01)


def pin(m, x, y, z, s):
    g = [(.1, 0), (.14, .03), (.2, .22), (.19, .4), (.1, .62), (.075, .74), (.11, .9), (.1, .99), (.06, 1.05), (.004, 1.07)]
    p = spline(g, n=8)
    m.lathe(np.maximum(p, (.004, 0)), ["white", "red"], (x, y, z), scale=(s,)*3, smooth=180, bevel=0, band=lambda a, t: int(.63 < t < .69 or .74 < t < .8))


@emoji("🎳")
def bowling(c):
    m = Gear(c, 0, 0, 0, (6, 0, 0))
    pin(m, .22, -.32, -.5, 1.1); pin(m, .68, -.52, -.1, 1.34)
    pin(m, -.1, -.12, -.7, .98) if False else None
    m.ball(-.3, -.32, .3, .6, "indigo")
    for x, y in ((-.42, .02), (-.22, .06), (-.36, -.16)):
        d = Vector((x+.3, y+.32, 0)); d.z = math.sqrt(.36-d.x**2-d.y**2)
        q = Vector((-.3, -.32, .3)) + d*.99
        m.rod(q, q+d*.02, .055, "dark", bevel=.003)


# ---------------------------------------------------------------- bats, sticks, rackets

def grip(m, y0, y1, r, mat="dark", n=6):
    m.lathe([(r, y0), (r, y1)], mat, bevel=.02)
    m.ball(0, y0, 0, (r*1.12, r*.7, r*1.12), mat)
    for t in np.linspace(y0+.06, y1-.04, n):
        m.ring(0, t, 0, r, .012, mat, (0, 0, 14))


@emoji("🏏")
def cricket(c):
    m = Gear(c, -.12, .06, 0, (0, -22, -42), .98)
    m.box(0, -.42, 0, .42, 1.18, .16, "crust", .06)
    m.slab(poly((-.21, -.02), (.21, -.02), (.21, .16), (.07, .36), (-.07, .36), (-.21, .16), r=.03), .15, "crust", bevel=.05)
    m.slab(poly((-.13, -.04), (.13, -.04), (0, .34), r=.01), .04, "cream", z=.085, bevel=.012)
    grip(m, .98, .3, .075, T("#4A5A94"))
    m.ball(0, .98, 0, .085, T("#4A5A94"))
    g = Gear(c, .54, -.5, .4, (0, 0, 20))
    g.ball(0, 0, 0, .36, "red")
    for q in (-.03, .03):
        g.tube([(.36*math.sin(t)*math.cos(q*3), q+.0, .36*math.cos(t)*1.0) for t in np.linspace(-1.5, 1.5, 40)], .012, "cream")


@emoji("🏑")
def field_hockey(c):
    m = Gear(c, -.08, .06, 0, (0, -14, -40), 1)
    p = spline([(0, .1), (0, -.5), (-.04, -.78), (-.22, -.95), (-.42, -.86), (-.48, -.62)], n=12)
    m.tube([(a, b, 0) for a, b in p], list(np.linspace(.075, .115, len(p))), T("#EFA63A"))
    m.lathe([(.08, -.02), (.08, .1)], "red"); m.lathe([(.081, .1), (.081, .2)], "white")
    grip(m, 1.02, .2, .08, "dark")
    Gear(c, .5, -.5, .3).ball(0, 0, 0, .3, "white")


@emoji("🏒")
def ice_hockey(c):
    m = Gear(c, -.06, .04, 0, (0, -14, -34), 1)
    m.box(0, .22, 0, .13, 1.62, .09, "red", .035)
    m.box(0, .86, 0, .145, .42, .105, "white", .035)
    b = Gear(c, 0, 0, .04, (0, -8, 0))
    g = poly((-.42, -.28), (-.26, -.38), (-.38, -.76), (-.94, -.78), (-.97, -.58), (-.58, -.5), r=.04)
    b.slab(g, .11, "crust", bevel=.035)
    for x in (-.86, -.74, -.62):
        b.slab(stroke([(x-.03, -.84), (x+.05, -.44)], .06).intersection(g.buffer(.008)), .13, "white", bevel=.02)
    k = Gear(c, .48, -.6, .3, (26, 0, 0))
    k.lathe([(.34, -.1), (.34, .1)], T("#3A3C4C"), bevel=.03)


@emoji("🥍")
def lacrosse(c):
    m = Gear(c, -.02, .0, 0, (0, -12, -42), 1)
    m.rod((0, -1.0, 0), (0, .1, 0), .055, "steel")
    m.rod((0, -1.08, 0), (0, -.98, 0), .075, "dark"); m.rod((0, -.05, 0), (0, .2, 0), .08, "blue")
    g = blob((0, .16), (.14, .3), (.3, .62), (.32, .9), (.2, 1.06), (0, 1.1), (-.2, 1.06), (-.32, .9), (-.3, .62), (-.14, .3))
    xy = np.array(g.exterior.coords)[::3]
    m.tube([(a, b, 0) for a, b in xy[:-1]], .055, "blue", True)
    net = g.buffer(-.02)
    for q in np.arange(-1.6, 2, .15):
        for k in (-1, 1):
            l = LineString([(-1, q-k), (1, q+k)]).intersection(net)
            for s in getattr(l, "geoms", [l]):
                if s.length > .05:
                    a, b = s.interpolate(0), s.interpolate(1, normalized=True)
                    m.tube([(a.x+(b.x-a.x)*t, a.y+(b.y-a.y)*t, -.1*math.sin(math.pi*t)) for t in np.linspace(0, 1, 8)], .015, "white")
    Gear(c, .54, -.42, .3).ball(0, 0, 0, .25, "orange")


@emoji("🏓")
def ping_pong(c):
    m = Gear(c, -.08, .1, 0, (0, -20, -38), 1.12)
    face = ell(0, .22, .66, .7).difference(rbox(-1, -1, 1, -.34, .001)).buffer(-.03).buffer(.03)
    m.slab(face, .13, "crust", bevel=.03)
    m.slab(union(face.intersection(rbox(-1, -.26, 1, 2, .01)), Polygon()).buffer(-.012), .06, "red", z=.08, bevel=.02)
    m.slab(poly((-.3, -.32), (.3, -.32), (.12, -.5), (.13, -.98), (-.13, -.98), (-.12, -.5), r=.04), .18, "crust", bevel=.06)
    Gear(c, .52, -.5, .3).ball(0, 0, 0, .27, "white")


def strings(m, g, gap, r, mat, z=0, diag=False):
    x0, y0, x1, y1 = g.bounds
    for k in range(2):
        lo, hi = ((x0, x1), (y0, y1))[k]
        for q in np.arange(lo+gap*.7, hi-gap*.3, gap):
            l = LineString([(q, y0), (q, y1)] if k == 0 else [(x0, q), (x1, q)]).intersection(g)
            if l.length > .05:
                a, b = l.interpolate(0), l.interpolate(1, normalized=True)
                m.rod((a.x, a.y, z), (b.x, b.y, z), r, mat, n=12, bevel=0)


@emoji("🏸")
def badminton(c):
    m = Gear(c, .0, .02, 0, (0, -14, -40), 1)
    g = ell(0, .56, .38, .48)
    strings(m, g, .11, .013, "white")
    m.tube([(a, b, 0) for a, b in arc(0, .56, .38, .48, 0, 354, 60)], .05, "sun", True)
    m.rod((0, .1, 0), (0, -.45, 0), .038, "steel")
    grip(m, -1.04, -.42, .075, "indigo")
    s = Gear(c, .48, -.5, .3, (-16, 0, 14), .95)
    a = np.linspace(0, 2*math.pi, 96, endpoint=False)
    w = .055*np.abs(np.sin(a*5))
    rings = [np.c_[r*np.sin(a), np.full(96, y)+w*k, r*np.cos(a)] for r, y, k in ((.12, -.2, 0), (.2, .02, 0), (.34, .34, -1), (.31, .34, -1), (.1, -.1, 0))]
    s.loft(rings, "white", sharp=70)
    s.ring(0, .06, 0, .22, .018, "blue")
    s.ball(0, -.24, 0, (.15, .15, .15), "red")


@emoji("🥊")
def boxing_glove(c):
    m = Gear(c, -.04, 0, 0, (4, -14, 8), 1)

    def f(P):
        d = smin(ellipsoid(P, (-.3, .14, 0), (.56, .56, .42)), ellipsoid(P, (-.38, -.22, .04), (.46, .4, .4)), .12)
        d = smin(d, capsule3(P, (-.1, 0, 0), (.5, -.02, 0), .4, .3), .16)
        t = smin(capsule3(P, (-.4, -.34, .42), (-.04, -.22, .47), .15, .175), capsule3(P, (-.04, -.22, .47), (.24, -.06, .22), .175, .15), .05)
        return smin(d, t, .012)
    m.clay(f, (-1, -.8, -.6), (.6, .85, .7), "red", .024)
    a = np.linspace(0, 2*math.pi, 48, endpoint=False)
    m.loft([np.c_[np.full(48, x), -.02+r*np.sin(a), r*.86*np.cos(a)] for x, r in ((.44, .3), (.46, .36), (.52, .38), (.8, .42), (.86, .4), (.86, .3))], "red", sharp=60)
    m.loft([np.c_[np.full(48, x), -.02+r*np.sin(a), r*.86*np.cos(a)] for x, r in ((.42, .3), (.43, .385), (.47, .4), (.52, .4), (.55, .385), (.56, .3))], "white", sharp=60)


def seam(c, pts, color, w=.022):
    c.line(spline(pts), color, w)


@emoji("🥋")
def martial_arts(c):
    line = "#8E98BC"
    for k in (-1, 1):
        with c.at(sx=k):
            c.puff(poly((.3, .82), (.52, .7), (.94, -.02), (.66, -.2), (.4, .18), r=.05), "white", .4)
            c.line([(.71, -.07), (.88, .03)], line, .02)
    c.puff(blob((-.3, .86), (0, .74), (.3, .86), (.54, .6), (.48, .1), (.52, -.5), (.6, -.88), (0, -.92), (-.6, -.88), (-.52, -.5), (-.48, .1), (-.54, .6)), "white", .3)
    c.line([(.06, -.3), (.12, -.88)], line, .022)
    c.puff(poly((-.24, .9), (-.1, .9), (.2, .1), (.2, -.16), (.06, -.16), (.0, .1), r=.02), "white", .5)
    c.puff(poly((.24, .9), (.1, .9), (-.2, .1), (-.2, -.16), (-.06, -.16), (-.0, .1), r=.02), "white", .5)
    c.puff(rbox(-.52, -.24, .52, -.07, .05), "dark", .5)
    c.puff(poly((-.08, -.12), (.03, -.18), (-.1, -.62), (-.26, -.56), r=.02), "dark", .5)
    c.puff(poly((.08, -.12), (-.03, -.18), (.12, -.68), (.28, -.6), r=.02), "dark", .5)
    c.puff(rbox(-.11, -.26, .11, -.05, .06), "dark", .8)


@emoji("🥅")
def goal(c):
    m = Gear(c, 0, .04, 0, (14, -16, 0), .92)
    W, H, D = .92, .62, -.62
    for t in np.linspace(-1, 1, 11):
        m.tube([(t*W, H, 0), (t*W, H-.04, D*.45), (t*W, -H, D)], .014, "steel")
    for t in np.linspace(0, 1, 8):
        y = H-.04-(2*H-.04)*t
        z = D*(.45+.55*t)
        m.tube([(-W, y, 0), (-W, y, z), (W, y, z), (W, y, 0)], .014, "steel")
    for k in (-1, 1):
        m.tube([(k*W, -H, 0), (k*W, -H, D), (k*W, H-.04, D*.45), (k*W, H, 0)], .035, "white")
    m.tube([(-W, -H, D), (W, -H, D)], .035, "white")
    m.tube([(-W, -H-.04, 0), (-W, H-.08, 0), (-W+.08, H, 0), (W-.08, H, 0), (W, H-.08, 0), (W, -H-.04, 0)], .075, "red")


@emoji("⛳")
def golf(c):
    m = Gear(c, 0, -.06, 0, (22, 0, 0), 1)
    m.ball(0, -.72, 0, (.92, .24, .66), "green")
    m.lathe([(.12, 0), (.12, .012)], "dark", (-.02, -.49, .1), bevel=.003)
    m.rod((-.02, -.5, .1), (-.02, 1.0, .1), .04, "sun")
    P = np.array([[(.02+u*.72, .74+(v-.5)*.5*(1-u*.86)-.06*u, .1+.07*math.sin(u*6)) for u in np.linspace(0, 1, 30)] for v in np.linspace(0, 1, 8)])
    m.surface(P, "red", .04)
    m.ball(.5, -.52, .3, .1, "white")


def boot(m, g, depth, mat, **kw):
    """Footwear seen from the side: a thick outline with very round edges."""
    return m.slab(g, depth, mat, bevel=kw.pop("bevel", depth*.42), **kw)


def laces(m, pts, w, mat, z, r=.028):
    """Short bars across the front of a boot, at (x, y, angle)."""
    for x, y, a in pts:
        d = np.array([math.cos(R(a)), math.sin(R(a))])*w/2
        m.tube([(x-d[0], y-d[1], z*.7), (x, y, z), (x+d[0], y+d[1], z*.7)], r, mat)


@emoji("⛸️")
def ice_skate(c):
    m = Gear(c, -.04, 0, 0, (6, -24, 0), .98)
    g = blob((-.52, .84), (-.1, .92), (.08, .8), (.12, .34), (.34, .06), (.68, -.08), (.82, -.3), (.76, -.48), (.2, -.5), (-.4, -.5), (-.6, -.42), (-.58, 0), (-.5, .4))
    boot(m, g, .5, "white")
    boot(m, poly((-.62, -.4), (-.24, -.42), (.2, -.44), (.78, -.42), (.8, -.54), (-.2, -.56), (-.24, -.66), (-.62, -.66), r=.03), .44, "hair", bevel=.05)
    laces(m, ((.0, .56, 14), (.02, .38, 14), (.09, .2, 22), (.22, .05, 38), (.38, -.05, 52)), .26, "indigo", .25)
    m.slab(union(blob((-.68, -.8), (-.6, -.9), (.0, -.92), (.7, -.92), (.92, -.78), (.8, -.76), (.0, -.8)), rbox(-.5, -.86, -.32, -.6, .02), rbox(.3, -.86, .5, -.5, .02)), .08, "steel", bevel=.03)
    m.tube([(-.5, .82, .16), (-.3, .88, .22), (-.05, .85, .16)], .05, "steel")


@emoji("🎣")
def fishing(c):
    m = Gear(c, 0, 0, 0, (0, -10, 0), 1)
    p = spline([(-.8, -.92), (-.56, .0), (-.28, .6), (.1, .88), (.42, .84), (.56, .7)], n=14)
    m.tube([(a, b, 0) for a, b in p], list(np.linspace(.05, .018, len(p))), "dark")
    m.turned((-.86, -1.0, 0), (-.68, -.36, 0), [(.07, 0), (.085, .05), (.085, .5), (.06, .56)], "hair", bevel=.02)
    m.rod((-.62, -.3, -.02), (-.62, -.3, .2), .2, "steel"); m.rod((-.62, -.3, .2), (-.62, -.3, .25), .13, "red")
    m.tube([(-.62, -.3, .27), (-.4, -.36, .28)], .025, "dark"); m.ball(-.4, -.36, .3, .05, "dark")
    m.rod((.56, .7, 0), (.56, .34, 0), .012, "steel")
    f = Gear(c, .5, -.24, .1, (0, 0, 0), 1)
    body = blob((.06, .56), (.24, .4), (.36, .08), (.26, -.28), (.1, -.46), (-.06, -.46), (-.24, -.2), (-.28, .1), (-.16, .42))
    tail = blob((.0, -.36), (.16, -.42), (.34, -.72), (.02, -.6), (-.26, -.74), (-.12, -.44))
    f.pillow(tail, "blue", .35)
    f.pillow(poly((.24, .16), (.46, -.02), (.4, -.24), (.24, -.2), r=.03), "blue", .3); f.pillow(poly((-.2, .14), (-.4, -.04), (-.2, -.16), r=.03), "blue", .3)
    ob = f.pillow(body, "blue", .6)
    f.print(ob, [(blob((-.3, .4), (-.12, .3), (-.1, 0), (-.06, -.4), (-.4, -.4)), "#DDEBFC"), (stroke(arc(.0, .36, .3, .22, 200, 340), .03), "#3E64A8"),
                 (union(*[stroke(arc(x, y, .06, .05, 200, 340), .028) for x, y in ((.1, -.02), (.22, .04), (.14, -.18), (.02, -.14), (.06, -.3))]), "#3E64A8"),
                 (ell(.1, .36, .085), "#FFFFFF"), (ell(.09, .36, .05), "#26232E")])


@emoji("🤿")
def diving_mask(c):
    m = Gear(c, -.1, .06, 0, (4, -14, 0), 1)
    g = blob((-.62, .4), (0, .44), (.62, .4), (.74, .1), (.62, -.24), (.3, -.36), (.12, -.08), (-.12, -.08), (-.3, -.36), (-.62, -.24), (-.74, .1))
    m.tube([(.8*math.sin(t), .1+.06*math.cos(t), -.7*math.cos(t)-.1) for t in np.linspace(-1.5, 1.5, 40)], .06, "dark")
    m.slab(g.buffer(.08).difference(g.buffer(-.06)), .34, "dark", z=-.12, bevel=.06)
    m.slab(g.buffer(.05).difference(g.buffer(-.07)), .16, "orange", z=.1, bevel=.06)
    m.slab(g.buffer(-.05), .05, T("#BFE4FA"), z=.05, bevel=.01)
    m.pillow(blob((-.12, -.02), (.12, -.02), (.2, -.36), (0, -.44), (-.2, -.36)), "dark", .6, loc=(0, 0, .06))
    p = spline([(.12, -.84), (.42, -.86), (.8, -.72), (.92, -.36), (.92, .3), (.9, .72)], n=12)
    s = Gear(c, 0, 0, .1)
    s.tube([(a, b, 0) for a, b in p], .085, "dark")
    s.rod((.905, .46, 0), (.9, .9, 0), .1, "orange"); s.rod((.902, .62, 0), (.9, .72, 0), .104, "white")
    s.ball(.06, -.82, .02, (.16, .12, .1), "dark")


def tank_top(c, mat, trim=None):
    g = rbox(-.74, -.88, .74, .9, .08).difference(union(ell(0, .92, .32, .5), ell(-.86, .72, .3, .55), ell(.86, .72, .3, .55))).buffer(-.03).buffer(.03)
    c.puff(g, mat, .3)
    return g


@emoji("🎽")
def running_shirt(c):
    g = tank_top(c, "water")
    c.puff(poly((-.76, .3), (-.76, -.12), (.4, -.88), (.73, -.88), (.73, -.7), r=.01).intersection(g.buffer(.012)), "indigo", .32)
    c.line(arc(0, .92, .37, .55, 188, 352), "#2A6CB4", .024)


@emoji("🎿")
def skis(c):
    m = Gear(c, .24, .04, -.4, (0, 0, 0), 1)
    for a, z in ((20, 0), (-24, .14)):
        g = Polygon(np.r_[[(-.1, -1.0), (.1, -1.0), (.12, .6)], arc(0, .6, .12, .36, 0, 180), ])
        ob = m.slab(g, .07, "blue", rot=(0, 0, a), loc=(0, .0, z), bevel=.025)
        m.print(ob, [(rbox(-.13, .2, .13, .32, .01), "#FFFFFF"), (rbox(-.13, .4, .13, .46, .01), "#FFFFFF"), (rbox(-.13, -.86, .13, -.74, .01), "#FFFFFF")])
    b = Gear(c, -.3, -.32, .3, (6, -22, 0), .84)
    g = poly((-.56, .84), (.06, .92), (.14, .3), (.56, .02), (.82, -.16), (.84, -.56), (-.62, -.56), (-.62, .1), r=.12)
    boot(b, g, .56, "sun", bevel=.14)
    b.slab(poly((-.66, -.5), (.88, -.5), (.88, -.72), (-.66, -.72), r=.04), .52, "dark", bevel=.04)
    b.slab(rbox(-.6, .72, .1, .96, .08), .5, "dark", bevel=.1)
    for x0, x1, y in ((-.5, .1, .5), (-.5, .16, .22), (-.1, .56, -.16)):
        b.slab(rbox(x0, y-.05, x1, y+.05, .03), .08, "dark", z=.28, bevel=.03)
        b.box(x1-.14, y, .33, .13, .17, .06, "steel")


@emoji("🛷")
def sled(c):
    m = Gear(c, 0, .02, 0, (24, -34, 0), .92)
    for z in (-.34, .34):
        p = spline([(1.0, -.5), (-.5, -.5), (-.92, -.42), (-1.06, -.12), (-.92, .16), (-.7, .2)], n=12)
        m.tube([(a, b, z) for a, b in p], .05, "steel")
        for x in (-.5, .1, .7):
            m.tube([(x, -.5, z), (x, .1, z)], .045, "steel")
        m.box(.1, .12, z, 1.7, .1, .1, "red")
    for z in (-.42, -.21, 0, .21, .42):
        m.box(.1, .2, z, 1.84, .07, .16, "red", .025)
    m.tube([(-.92, .16, -.34), (-.92, .16, .34)], .045, "red")
    p = spline([(-.92, .16, .3), (-1.0, -.1, .5), (-.7, -.34, .7), (-.2, -.3, .74)]) if False else None


@emoji("🥌")
def curling(c):
    m = Gear(c, 0, -.12, 0, (16, -24, 0), 1)
    k = T("#8E9ABC")
    m.lathe([(.7, -.56), (.86, -.42), (.91, -.2), (.91, .02), (.86, .22), (.7, .36), (.01, .4)], k, bevel=0, smooth=80)
    m.lathe([(.915, -.2), (.928, -.18), (.928, .0), (.915, .02)], "steel", bevel=.005)
    m.lathe([(.5, .34), (.48, .42), (.01, .45)], "red", bevel=.02)
    m.tube([(a, b, 0) for a, b in spline([(-.24, .4), (-.24, .66), (-.1, .74), (.3, .75), (.68, .74)])], .1, "red")


# ---------------------------------------------------------------- games

@emoji("🎯")
def bullseye(c):
    m = Gear(c, -.08, -.06, 0, (8, -24, 0), 1)
    for i, (r, k) in enumerate(((.84, "red"), (.66, "white"), (.48, "red"), (.3, "white"), (.14, "red"))):
        m.lathe([(r, 0), (r, .16+i*.018)], k, rot=(90, 0, 0), bevel=.012, n=110)
    a, b = np.array((0, 0, .2)), np.array((.8, .74, .74))
    m.rod(a, a+(b-a)*.3, .028, "steel"); m.rod(a+(b-a)*.26, a+(b-a)*.62, .07, "sun")
    m.rod(a+(b-a)*.6, a+(b-a)*.75, .035, "steel")
    for t in (0, 90):
        g = poly((0, .0), (.24, .16), (.24, .54), (0, .4), (-.24, .54), (-.24, .16), r=.015)
        ob = m.slab(g, .035, "blue", bevel=.01)
        d = Vector(b-a).normalized()
        q = Vector((0, 1, 0)).rotation_difference(d).to_matrix()@Matrix.Rotation(R(t+30), 3, "Y")
        ob.rotation_euler, ob.location = q.to_euler("YXZ"), a+(b-a)*.62


@emoji("🪀")
def yo_yo(c):
    m = Gear(c, .02, .12, 0, (8, -40, 6), 1)
    for z in (-.17, .17):
        s = 1 if z > 0 else -1
        m.lathe([(.3, 0), (.7, .02), (.78, .1), (.76, .2), (.6, .28), (.02, .3)], "green", (0, 0, s*.05), (90*s, 0, 0), bevel=.01, n=110, smooth=50)
    m.lathe([(.4, 0), (.4, .02), (.02, .03)], "sun", (0, 0, .34), (90, 0, 0), bevel=.01)
    m.rod((0, 0, -.06), (0, 0, .06), .34, "cream")
    g = Gear(c)
    g.rope([(a, b, .05) for a, b in spline([(-.18, -.5), (-.5, -.78), (-.2, -.92), (.3, -.86), (.66, -.84), (.82, -.7), (.7, -.58), (.58, -.7), (.7, -.82)])], .028, "cream", 30)


@emoji("🪁")
def kite(c):
    m = Gear(c, .06, .02, 0, (0, -14, -24), 1.06)
    top, bot, l, r_ = (0, .96), (0, -.62), (-.6, .34), (.6, .34)
    o = (0, .34)
    for tri, k in (((top, l, o), "blue"), ((top, r_, o), "indigo"), ((bot, l, o), "purple"), ((bot, r_, o), "blue")):
        m.slab(Polygon(tri).buffer(.004), .05, k, bevel=.012)
    m.tube([(0, .94, .04), (0, -.6, .04)], .022, "crust"); m.tube([(-.58, .34, .04), (.58, .34, .04)], .022, "crust")
    p = spline([(0, -.6), (-.12, -.78), (.12, -.92), (-.02, -1.06), (.3, -1.14)], n=16)
    m.band([(a, b, .05*math.sin(i*.4)) for i, (a, b) in enumerate(p)], .09, "red", .02, up=(.5, .4, .7))
    g = Gear(c)
    g.tube([(-.13, .3, .1), (-.5, -.1, .2), (-.94, -.5, .2)], .012, "steel")


@emoji("🔫")
def water_pistol(c):
    m = Gear(c, 0, -.02, 0, (6, 20, -4), .98)
    g = union(rbox(-.72, .12, .86, .5, .1), poly((.24, .3), (.8, .3), (.92, -.76), (.46, -.8), r=.08), rbox(-.3, .02, .5, .3, .08))
    m.slab(g.buffer(-.02).buffer(.02), .3, "green", bevel=.1)
    m.slab(blob((-.34, .44), (-.1, .72), (.42, .74), (.62, .5), (.4, .4)), .26, "water", bevel=.1)
    m.rod((.36, .7, 0), (.36, .84, 0), .09, "orange")
    m.rod((-.7, .31, 0), (-.94, .31, 0), .13, "orange"); m.rod((-.94, .31, 0), (-.98, .31, 0), .07, "white")
    m.tube([(a, b, 0) for a, b in spline([(-.12, .06), (-.14, -.22), (.12, -.32), (.42, -.24)])], .055, "green")
    m.tube([(a, b, 0) for a, b in spline([(.2, .06), (.12, -.08), (.18, -.2)])], .05, "orange")
    for y in (-.3, -.44, -.58):
        m.box(.66+(-y-.4)*.12, y, .15, .22, .045, .05, "sun", .015, (0, 0, -5))
    m.box(.2, .27, .15, .44, .1, .05, "sun", .02)


@emoji("🎱")
def pool_8(c):
    m = Gear(c)
    m.ball(0, 0, 0, .9, "dark")
    g = Gear(c, -.24, .22, .82, (-15, -16, 0))
    ob = g.ball(0, 0, 0, (.4, .4, .06), "white")
    g.print(ob, [(text("8", 0, 0, 1.15), "#1A1A22")])


@emoji("🔮")
def crystal_ball(c):
    m = Gear(c, 0, 0, 0, (14, 0, 0), 1)
    m.lathe([(.66, -.92), (.7, -.86), (.56, -.76), (.44, -.68), (.54, -.52), (.5, -.5), (.02, -.6)], "gold", bevel=.02, smooth=50)
    for a in range(-60, 61, 30):
        m.ball(.6*math.sin(R(a)), -.79, .6*math.cos(R(a)), .055, "red")
    m.painted_ball(0, .16, 0, .76, "purple", lambda P: np.c_[paint("#A678DC", (np.exp(-((P[:, 0]*1.3+.1*np.sin(P[:, 1]*7))**2+(P[:, 1]+.25)**2*1.6)/.18), "#F2C4FF"),
                   (np.exp(-((P[:, 0]-.45+.2*np.sin(P[:, 1]*5))**2)/.02)*(P[:, 2] > 0)*.5, "#D89AF6"))[:, :3], np.full(len(P), 255)].astype(np.uint8))
    g = Gear(c, 0, 0, .9)
    g.pillow(affinity.translate(spark(.2, .3), -.3, .52), "white", .4); g.pillow(affinity.translate(spark(.13, .3), .22, .3), "white", .4)


@emoji("🪄")
def magic_wand(c):
    m = Gear(c, -.12, -.12, 0, (0, -10, -45), 1)
    m.rod((0, -1.06, 0), (0, .6, 0), .1, "dark", .085)
    m.rod((0, .5, 0), (0, .82, 0), .092, "white"); m.rod((0, -1.1, 0), (0, -.8, 0), .108, "white")
    for x, y, s in ((.62, .6, .34), (.12, .74, .2), (.76, .1, .2)):
        Gear(c, x, y, .3).pillow(spark(s), "gold", .7)


@emoji("🎮")
def game_controller(c):
    m = Gear(c, 0, 0, 0, (10, 0, 0), 1)
    k = T("#565C7A")
    g = blob((-.34, .44), (0, .4), (.34, .44), (.66, .48), (.86, .1), (.94, -.46), (.76, -.68), (.5, -.46), (.3, -.22), (0, -.2), (-.3, -.22), (-.5, -.46), (-.76, -.68), (-.94, -.46), (-.86, .1), (-.66, .48))
    for q in (-1, 1):
        m.box(q*.54, .5, -.08, .42, .16, .2, "dark", .06, (0, 0, -q*4))
    m.pillow(g, k, .42)
    z = .36
    m.slab(union(rbox(-.72, .1, -.36, .22, .03), rbox(-.6, -.02, -.48, .34, .03)), .1, "white", z=z-.02, bevel=.03)
    for x, y, mat in ((.54, .32, "sun"), (.69, .16, "red"), (.39, .16, "blue"), (.54, .0, "green")):
        m.lathe([(.082, 0), (.082, .08), (.02, .1)], mat, (x, y, z-.02), (90, 0, 0), bevel=.02)
    for x in (-.24, .24):
        m.lathe([(.16, -.05), (.16, .02), (.02, .02)], "dark", (x, -.08, z), (90, 0, 0), bevel=.01)
        m.lathe([(.08, 0), (.08, .1), (.13, .12), (.12, .18), (.02, .15)], "steel", (x, -.08, z), (90, 0, 0), bevel=.01)
    m.lathe([(.075, 0), (.07, .05), (.01, .06)], "water", (0, .24, z-.02), (90, 0, 0), bevel=.01)


@emoji("🕹️")
def joystick(c):
    m = Gear(c, 0, -.01, 0, (24, -26, 0), .97)
    m.box(0, -.72, 0, 1.36, .34, 1.2, T("#4A4E68"), .07)
    m.box(0, -.51, 0, 1.14, .12, .98, "dark", .04)
    m.lathe([(.32, -.46), (.28, -.36), (.16, -.28), (.09, -.22), (.02, -.2)], "dark", bevel=0, smooth=60)
    m.rod((0, -.3, 0), (0, .5, 0), .075, "steel")
    m.ball(0, .6, 0, .32, "red")
    m.rod((-.4, -.46, .3), (-.4, -.38, .3), .12, "red", bevel=.03)


@emoji("🎰")
def slot_machine(c):
    m = Gear(c, -.06, 0, 0, (10, -18, 0), .96)
    m.box(0, -.06, 0, 1.4, 1.2, .7, "red", .08)
    m.box(0, -.78, .06, 1.56, .34, .86, "indigo", .06)
    g = Polygon(np.r_[[(-.7, .5), (.7, .5)], arc(0, .5, .7, .42, 0, 180)])
    m.slab(g, .6, "sun", bevel=.06)
    ob = m.slab(text("777", 0, .7, .24), .06, "red", z=.32, bevel=.02)
    m.box(0, .04, .34, 1.2, .66, .08, "gold", .03)
    for x in (-.37, 0, .37):
        ob = m.pillow(rbox(x-.165, -.22, x+.165, .3, .03), "white", .25, loc=(0, 0, .38))
        m.print(ob, [(text("7", x, .04, .38), "#D8301E")])
    m.box(0, -.78, .5, .8, .14, .1, "dark", .03)
    m.rod((.7, -.1, 0), (.86, -.1, 0), .12, "steel"); m.tube([(.86, -.1, 0), (.9, .1, .06), (.9, .42, .1)], .04, "steel"); m.ball(.9, .5, .1, .13, "red")


@emoji("🎲")
def die(c):
    m = Gear(c, 0, 0, 0, (28, -36, 0), 1.07)
    m.box(0, 0, 0, 1.16, 1.16, 1.16, "white", .13)
    pips = {1: [(0, 0)], 5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 3: [(-1, 1), (0, 0), (1, -1)]}
    q, r = .32, .115
    for a, b in pips[5]:
        m.ball(a*q, b*q, .575, (r, r, .03), "dark")
    for a, b in pips[3]:
        m.ball(.575, b*q, a*q, (.03, r, r), "dark")
    m.ball(0, .575, 0, (.19, .03, .19), "red")


@emoji("🧩")
def puzzle(c):
    k = .56
    tab = lambda x, y: ell(x, y, .21)
    g = rbox(-k, -k, k, k, .04)
    g = union(g, tab(k+.13, .02), tab(.02, k+.13), rbox(k-.05, -.1, k+.1, .12, .01), rbox(-.1, k-.05, .12, k+.1, .01))
    g = g.difference(union(tab(-k+.12, .0), tab(0, -k+.12), rbox(-k-.1, -.1, -k+.05, .1, .01), rbox(-.1, -k-.1, .1, -k+.05, .01)))
    m = Gear(c, -.08, -.1, 0, (12, -16, -14), 1.14)
    m.slab(g.buffer(-.035).buffer(.07).buffer(-.035), .26, "green", bevel=.07)


@emoji("🧸")
def teddy(c):
    m = Gear(c, 0, -.02, 0, (0, 0, 0), .98)

    def f(P):
        d = ellipsoid(P, (0, .4, .06), (.47, .42, .4))
        for k in (-1, 1):
            d = smin(d, ellipsoid(P, (k*.4, .76, 0), (.18, .18, .1)), .04)
        b = ellipsoid(P, (0, -.36, 0), (.46, .5, .4))
        d = smin(d, b, .05)
        for k in (-1, 1):
            d = smin(d, capsule3(P, (k*.36, -.06, .1), (k*.66, -.4, .22), .15, .16), .05)
            d = smin(d, capsule3(P, (k*.3, -.68, .16), (k*.6, -.74, .46), .2, .2), .05)
        return d
    m.clay(f, (-.98, -1.0, -.45), (.98, 1.0, .75), T("#A8703E"), .022)
    m.ball(0, .27, .42, (.23, .18, .16), "crust")
    m.ball(0, .37, .57, (.085, .06, .05), "dark")
    m.tube([(0, .32, .595), (0, .24, .6)], .014, "dark"); m.tube([(a, b, .575) for a, b in arc(0, .25, .09, .06, 200, 340)], .014, "dark")
    m.ball(0, -.34, .24, (.3, .34, .18), "crust")
    for k in (-1, 1):
        m.ball(k*.19, .47, .41, .058, "dark")
        m.ball(k*.4, .76, .08, (.1, .1, .05), "crust")
        m.ball(k*.63, -.75, .6, (.13, .14, .09), "crust", (0, k*24, 0))
    b = Gear(c, 0, -.02, .5)
    bow(b, "red", .3, False)


@emoji("🪅")
def pinata(c):
    m = Gear(c, 0, .02, 0, (0, 0, 0), .93)
    cols = ["pink", "sun", "blue", "green", "orange", "purple"]
    m.ball(0, 0, 0, .42, "purple")
    dirs = [(math.cos(R(90+i*60+0)), math.sin(R(90+i*60)), .0) for i in range(6)] + [(.0, .0, 1)]
    for i, d in enumerate(dirs):
        d = np.array(d)
        L, y = .92 if i < 6 else .78, np.linspace(.2, .92 if i < 6 else .78, 16)
        prof = []
        for j in range(8):
            y0 = .22+(L-.22)*j/8
            y1 = .22+(L-.22)*(j+1)/8
            q = lambda t: .33*(L-t)/(L-.22)+.012
            prof += [(q(y0)+.012, y0), (q(y1)+.012, y1)]
        m.turned((0, 0, 0), d, prof, cols, bevel=0, smooth=25, band=lambda a, t, L=L, i=i: (int((t-.22)/(L-.22)*7.999)+i) % 6)
        if i < 6:
            for k in (-1, 0, 1):
                p = d*L
                m.tube([p, p+(k*.05, -.09, .03), p+(k*.07+.02*k, -.2, .03)], .018, cols[(i+k) % 6])


@emoji("🪩")
def mirror_ball(c):
    m = Gear(c, 0, -.08, 0)
    rng = np.random.default_rng(4)
    tone = rng.random((40, 80))

    def f(P):
        P = P@np.array(turned_matrix((16, 0, 0)))
        lat = np.degrees(np.arcsin(np.clip(P[:, 1], -1, 1)))
        row = np.floor((lat+90)/15).astype(int).clip(0, 11)
        n = np.maximum(4, np.round(24*np.cos(R(1)*((row+.5)*15-90)))).astype(int)
        lon = (np.degrees(np.arctan2(P[:, 0], P[:, 2]))+180)/360*n
        col = np.floor(lon).astype(int)
        t = tone[row, col % n]
        fr = np.abs(lon-np.round(lon))*360/n*np.cos(np.radians(lat))
        fl = np.abs((lat+90)/15-np.round((lat+90)/15))*15
        line = np.clip((1.1-np.minimum(fr, fl))/.5+.5, 0, 1)
        lit = np.clip(.5+.5*(P@np.array([-.46, .56, .69])), 0, 1)
        out = paint("#B8C4E2", (t > .62, "#EEF2FF"), (t < .3, "#8290BC"), ((t > .42) & (t < .47), "#F4A8D8"), ((t > .5) & (t < .56), "#8FD8F4"), ((t > .9), "#FFF2A8"), (line, "#5E6A94"))
        return out
    m.painted_ball(0, 0, 0, .86, "steel", f)
    m.rod((0, .84, 0), (0, .94, 0), .12, "steel"); m.ring(0, .98, 0, .05, .018, "steel", (90, 0, 0))
    Gear(c, -.36, .36, .95).pillow(spark(.22), "white", .4)


@emoji("🪆")
def matryoshka(c):
    m = Gear(c, 0, -.04, 0, (4, 0, 0), 1)
    p = spline([(.36, -.92), (.48, -.7), (.56, -.3), (.48, .08), (.37, .24), (.4, .44), (.36, .72), (.18, .9), (.004, .95)], n=10)
    ob = m.lathe(np.r_[[(.3, -.95)], np.maximum(p, (.004, -9))], "red", smooth=180, bevel=0)
    face = ell(0, .47, .265, .29)
    apron = blob((0, .06), (.3, -.06), (.38, -.42), (.26, -.8), (0, -.86), (-.26, -.8), (-.38, -.42), (-.3, -.06))
    fl = lambda x, y, r, k: [(union(*[ell(x+r*math.cos(R(t)), y+r*math.sin(R(t)), r*.72) for t in range(18, 378, 72)]), k), (ell(x, y, r*.55), "#FFD83A")]
    hair = face.difference(union(ell(-.16, .3, .22, .34), ell(.16, .3, .22, .34)))
    m.print(ob, [(face.buffer(.035), "#FFD24A"), (face, "#FCE0C8"), (hair, "#6A3A1E"),
                 (union(ell(-.1, .46, .034, .042), ell(.1, .46, .034, .042)), INK), (union(ell(-.16, .36, .055), ell(.16, .36, .055)), "#F79A8E"),
                 (stroke(arc(0, .37, .07, .06, 200, 340), .028), "#C8301E"),
                 (apron, "#FFE9A0"), (union(ell(-.17, -.5, .15, .07, 40), ell(.17, -.5, .15, .07, -40), ell(0, -.66, .06, .14)), "#4FA55A"),
                 *fl(0, -.34, .13, "#EC4632"), *fl(-.18, -.2, .07, "#5F92E0"), *fl(.18, -.2, .07, "#5F92E0"),
                 (stroke([(-.6, .17), (.6, .17)], .05), "#FFD24A")])


SUITS = {
    "spade": lambda: union(affinity.scale(heart(0, 0, 1), 1, -1, origin=(0, 0)).buffer(0), poly((-.05, -.3), (.05, -.3), (.3, -1.02), (-.3, -1.02), r=.04)),
    "heart": lambda: heart(0, 0, 1),
    "diamond": lambda: poly((0, 1.02), (.72, 0), (0, -1.02), (-.72, 0), r=.03),
    "club": lambda: union(ell(0, .46, .47), ell(-.5, -.22, .47), ell(.5, -.22, .47), poly((-.12, .2), (.12, .2), (.34, -1.0), (-.34, -1.0), r=.04), ell(0, 0, .3)),
}

emoji("♠️")(lambda c: c.puff(affinity.scale(SUITS["spade"](), .9, .9, origin=(0, 0)), "dark", .55))
emoji("♥️")(lambda c: heart_shape(c, 0, -.02, .9))
emoji("♦️")(lambda c: c.puff(affinity.scale(SUITS["diamond"](), .9, .9, origin=(0, 0)), "red", .6))
emoji("♣️")(lambda c: c.puff(affinity.scale(SUITS["club"](), .9, .9, origin=(0, 0)), "dark", .55))


@emoji("♟️")
def pawn(c):
    m = Gear(c, 0, -.02, 0, (14, 0, 0), 1)
    k = T("#3A3C4C")
    m.lathe([(.56, -.94), (.58, -.8), (.5, -.7), (.44, -.68), (.42, -.58), (.26, -.4), (.17, -.1), (.17, .1), (.34, .18), (.34, .26), (.18, .32), (.02, .34)], k, bevel=.025, smooth=40, n=96)
    m.ball(0, .58, 0, .35, k)


def card(c, w=.66, h=.94, mat="white", depth=.07, tilt=(4, -14, 5), marks=(), s=1.0):
    m = Gear(c, 0, 0, 0, tilt, s)
    ob = m.slab(rbox(-w, -h, w, h, .1), depth, mat, bevel=.028)
    if marks:
        m.print(ob, marks, (-w, -h, w, h))
    return m


@emoji("🃏")
def joker(c):
    head = ell(0, -.12, .2, .24)
    hat = lambda k: blob((0, .02), (k*.2, .06), (k*.4, .3), (k*.6, .22), (k*.5, .5), (k*.2, .5), (0, .3))
    hat = lambda k: Polygon(spline([(0, .0), (k*.23, -.02), (k*.34, .12), (k*.5, .02), (k*.46, .34), (k*.24, .46), (0, .3)], closed=True)).buffer(0)
    top = blob((-.16, .1), (-.15, .4), (.04, .66), (.14, .4), (.16, .1))
    collar = poly((-.42, -.5), (-.2, -.36), (0, -.48), (.2, -.36), (.42, -.5), (.2, -.62), (0, -.54), (-.2, -.62), r=.01)
    bells = union(ell(.5, -.02, .055), ell(-.5, -.02, .055), ell(.05, .7, .055), ell(-.42, -.52, .05), ell(.42, -.52, .05))
    marks = [(text("J", -.48, .74, .22), "#26262F"), (text("J", .48, -.74, .22), "#26262F"),
             (collar, "#F2C230"), (hat(-1), "#EC4632"), (hat(1), "#4A7ED8"), (top, "#4FA55A"), (head, "#FBE3D0"), (rbox(-.23, .02, .23, .12, .04), "#F2C230"),
             (union(ell(-.08, -.07, .03, .045), ell(.08, -.07, .03, .045)), "#26262F"), (ell(0, -.15, .045), "#EC4632"), (stroke(arc(0, -.18, .11, .1, 200, 340), .03), "#26262F"), (bells, "#D89A18")]
    card(c, marks=marks)


@emoji("🀄")
def mahjong(c):
    m = Gear(c, 0, 0, 0, (8, -22, 0), 1)
    m.slab(rbox(-.64, -.88, .64, .88, .1), .2, "green", z=-.2, bevel=.05)
    ob = m.slab(rbox(-.64, -.88, .64, .88, .1), .28, "white", z=.02, bevel=.06)
    m.slab(text("中", 0, 0, 1.12), .035, "red", z=.165, bevel=.012)


@emoji("🎴")
def flower_cards(c):
    m = Gear(c, 0, 0, 0, (4, -14, 5), 1)
    m.slab(rbox(-.64, -.94, .64, .94, .07), .09, "dark", bevel=.03)
    ob = m.slab(rbox(-.54, -.84, .54, .84, .03), .03, "red", z=.05, bevel=.01)
    m.print(ob, [(ell(0, .36, .36), "#FFF6E0"), (Polygon(np.r_[[(-.54, -.84)], arc(0, -1.1, .84, 1.0, 130, 50), [(.54, -.84)]]).intersection(rbox(-.54, -.84, .54, .84, .03)), "#26262F"),
                 (union(*[stroke(arc(x, -.84, .3, r, 20, 160), .025).intersection(rbox(-.54, -.84, .54, .84, .03)) for x in (-.3, .3) for r in (.3, .42)]), "#5C6078")])


# ---------------------------------------------------------------- arts & crafts

def mask(m, mat, happy, x, y, z, rot, s):
    e = lambda g: affinity.scale(g, s, s, origin=(0, 0))
    g = blob((-.6, .6), (0, .5), (.6, .6), (.62, .1), (.4, -.52), (0, -.78), (-.4, -.52), (-.62, .1))
    ob = m.pillow(e(g), mat, .42, loc=(x, y, z), rot=rot)
    if happy:
        eyes = [Polygon(np.r_[arc(k*.28, .08, .19, .2, 10, 170), arc(k*.28, .06, .13, .1, 170, 10)]) for k in (-1, 1)]
        mouth = Polygon(np.r_[arc(0, -.12, .4, .4, 190, 350), arc(0, -.16, .3, .16, 350, 190)])
        brow = [stroke(arc(k*.28, .2, .2, .16, 30, 150), .05) for k in (-1, 1)]
    else:
        eyes = [Polygon(np.r_[arc(k*.28, .2, .18, .2, 190-k*14, 350-k*14), arc(k*.28, .18, .14, .08, 350-k*14, 190-k*14)]) for k in (-1, 1)]
        mouth = Polygon(np.r_[arc(0, -.54, .36, .34, 10, 170), arc(0, -.52, .26, .14, 170, 10)])
        brow = [stroke([(k*.12, .4), (k*.3, .36), (k*.46, .24)], .05) for k in (-1, 1)]
    m.print(ob, [(e(union(*brow)), LINES[mat]), (e(union(*eyes, mouth).buffer(.012)), "#2E1A14")])


from emojikit.palette import LINES


@emoji("🎭")
def masks(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0), 1)
    for p, mat in (([(-.82, .3), (-.94, .0), (-.76, -.24), (-.88, -.56), (-.7, -.86)], "red"), ([(.86, .08), (.96, -.2), (.8, -.44), (.92, -.7), (.78, -.92)], "red"), ([(.1, .72), (.34, .86), (.52, .7), (.72, .84), (.9, .62)], "red")):
        p = spline(p)
        m.band([(a, b, -.12+.04*math.sin(i*.35)) for i, (a, b) in enumerate(p)], .1, mat, .02, up=(.8, .4, .5))
    mask(m, "gold", False, .34, -.26, 0, (0, 14, -8), .84)
    mask(m, "blue", True, -.36, .28, .34, (0, -12, 10), .88)


def landscape(w, h):
    k = rbox(-w, -h, w, h, .001)
    hill = lambda pts: Polygon([(-w, -h)]+[tuple(p) for p in spline(pts)]+[(w, -h)]).intersection(k)
    return [(k, "#8FD0F8"), (ell(.5*w, .58*h, .13), "#FFDE3A"), (union(ell(-.5*w, .5*h, .13, .07), ell(-.36*w, .6*h, .12, .1), ell(-.2*w, .5*h, .13, .07)), "#FFFFFF"),
            (hill([(-w, .1*h), (-.4*w, .3*h), (.2*w, -.1*h), (w, .2*h)]), "#8CCB7A"), (hill([(-w, -.4*h), (-.2*w, -.35*h), (.4*w, -.05*h), (w, -.3*h)]), "#4FA55A")]


@emoji("🖼️")
def framed_picture(c):
    m = Gear(c, 0, 0, 0, (4, -12, 0), .98)
    f = rbox(-.92, -.8, .92, .8, .05).difference(rbox(-.68, -.56, .68, .56, .02))
    m.slab(f, .2, "gold", bevel=.07)
    m.slab(rbox(-.74, -.62, .74, .62, .03).difference(rbox(-.62, -.5, .62, .5, .02)), .14, "crust", bevel=.03)
    ob = m.box(0, 0, -.03, 1.36, 1.12, .08, "paper", .01)
    m.print(ob, landscape(.68, .56), (-.68, -.56, .68, .56))
    for x in (-.81, .81):
        for y in (-.69, .69):
            m.ball(x, y, .1, .085, "gold")


@emoji("🎨")
def palette_(c):
    m = Gear(c, 0, 0, 0, (28, -8, 10), 1.02)
    g = blob((-.5, .6), (.2, .7), (.78, .46), (.92, .04), (.74, -.26), (.42, -.24), (.24, -.44), (.0, -.7), (-.54, -.64), (-.9, -.2), (-.84, .3)).difference(ell(.5, .02, .12, .1))
    m.slab(g, .1, T("#C98E52"), bevel=.035)
    for i, (x, y, k) in enumerate(((-.56, .32, "blue"), (-.12, .46, "green"), (.3, .44, "sun"), (.66, .3, "orange"), (-.66, -.1, "purple"), (-.34, -.42, "red"))):
        a = np.linspace(0, 2*math.pi, 9)[:-1]
        r = .15*(1+.16*np.sin(a*3+i*2))
        m.pillow(blob(*[(x+q*math.cos(t), y+q*.92*math.sin(t)) for q, t in zip(r, a)]), k, .5, loc=(0, 0, .05))


@emoji("🧵")
def thread(c):
    m = Gear(c, 0, 0, 0, (20, 0, -8), 1)
    for y in (-.76, .76):
        m.lathe([(.5, y-.09), (.5, y+.09)], "crust", bevel=.04)
    m.lathe([(.16, .845), (.16, .855)], "coffee", bevel=.002)
    m.rod((0, -.7, 0), (0, .7, 0), .3, "blue")
    y = np.linspace(-.62, .62, 14)
    for i, t in enumerate(y):
        m.ring(0, t, 0, .4+.03*math.cos(t*2), .054, "blue", (0, 0, 5 if i % 2 else 2))
    p = spline([(.34, -.5, .26), (.5, -.62, .3), (.6, -.84, .24), (.76, -.72, .2), (.72, -.9, .2)] ) if False else [(a, b, .3) for a, b in spline([(.3, -.56), (.52, -.6), (.6, -.84), (.76, -.7), (.92, -.84)])]
    m.tube(p, .03, "blue")


@emoji("🪡")
def sewing_needle(c):
    m = Gear(c, -.06, .04, 0, (0, 0, -40), 1)
    m.turned((0, -1.16, 0), (0, .5, 0), [(.004, 0), (.045, .5), (.055, 1.5), (.06, 1.62)], "steel", bevel=0, smooth=60)
    m.slab(ell(0, .7, .085, .3).difference(ell(0, .74, .035, .19)), .1, "steel", bevel=.04)
    g = Gear(c, 0, 0, 0)
    p = spline([(-.1, .9), (.1, .94), (.38, .7), (.5, .56), (.74, .4), (.78, .1), (.4, -.06), (.12, -.22), (.16, -.52), (.56, -.5), (.86, -.66), (.66, -.9), (.3, -.84)])
    z = np.where(np.arange(len(p)) < 44, -.12, .12)
    z = np.interp(np.arange(len(p)), [0, 36, 46, len(p)], [-.14, -.14, .12, .12])
    m2 = [(a, b, q) for (a, b), q in zip(p, z)]
    g.tube(m2, .04, "red")


@emoji("🧶")
def yarn(c):
    m = Gear(c, 0, .08, 0, (0, 0, 0), .98)
    m.ball(0, 0, 0, .7, "orange")
    rng = np.random.default_rng(2)
    for ax, n, sp in (((.9, .5, .3), 7, .135), ((-.6, .8, .5), 6, .13), ((.2, -.5, .85), 5, .13), ((.75, -.65, .35), 5, .12)):
        ax = np.array(ax)/np.linalg.norm(ax)
        for i in range(n):
            h = (i-(n-1)/2)*sp
            p = small(ax, h, 72)*(.735+.02*math.sin(i*3)+.012*n % .04)
            m.tube(p[p[:, 2] > -.35] if False else p, .052, "orange", True)
    g = Gear(c, 0, 0, .3)
    g.rope([(a, b, 0) for a, b in spline([(-.5, -.5), (-.76, -.78), (-.4, -.9), (.1, -.84), (.5, -.88), (.86, -.74)])], .062, "orange", 16)


@emoji("🪢")
def knot(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0), 1)
    n = 14
    p = spline([(-1.12, .2, 0), (-.62, .17, 0), (-.2, .22, 0), (.1, .44, 0), (.42, .4, 0), (.56, 0, 0)][:6] and [(-1.12, .2), (-.62, .17), (-.2, .22), (.1, .44), (.42, .4), (.58, 0), (.42, -.4), (.1, -.44), (-.2, -.22), (-.62, -.17), (-1.12, -.2)], n=n)
    s = np.linspace(-1, 1, len(p))
    for k, mat in ((1, "blue"), (-1, "red")):
        x = p[:, 0]
        z = .14*np.clip(x/.4, -1, 1) if k == 1 else .14*np.clip(x/.4, -1, 1)
        zz = z + .1*np.exp(-(x/.2)**2)*np.sign(p[:, 1])
        q = np.c_[p[:, 0]*k, p[:, 1], zz]
        m.rope(q, .15, mat, 18, 3)
