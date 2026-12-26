"""Books and paper, money, mail, writing tools, office supplies and locks."""
from emojikit.gear import *
from emojikit.gear import T
from . import emoji

DARK = "#484C66"
STEEL = "steel"


# ---------------------------------------------------------------- books

def volume(c, mat, marks, spine=None):
    m = Gear(c, -.03, 0, 0, (12, -30, 0), 1)
    book(m, mat, marks=marks, spine=spine)
    return m


def label(ink="#5A3A1A", word="Notes"):
    return [(rbox(-.36, .18, .4, .52, .06), "#FFFFFF"), (text(word, .02, .35, .17, .6), ink)]


for _ch, _mat, _n, _ink in (("📕", "red", "1", "#8E140C"), ("📗", "green", "2", "#174A28"), ("📘", "blue", "3", "#24427E"), ("📙", "orange", "4", "#9A3C08")):
    emoji(_ch)(lambda c, k=_mat, n=_n, ink=_ink: volume(c, k, [
        (rbox(-.44, -.68, .5, .68, .03).difference(rbox(-.41, -.65, .47, .65, .015)), ink), (text("VOL", .03, .34, .2, .56), ink), (text(n, .03, -.08, .4), ink), (rbox(-.2, -.48, .26, -.42, .02), ink)]))


@emoji("📔")
def decorated_notebook(c):
    petals = union(*[ell(.03+.17*math.cos(R(t)), -.24+.17*math.sin(R(t)), .11) for t in range(0, 360, 60)])
    volume(c, T("#F2B84A"), [(rbox(-.44, -.68, .5, .68, .03).difference(rbox(-.41, -.65, .47, .65, .015)), "#A8661A"), (petals, "#EC4632"), (ell(.03, -.24, .1), "#FFF2C0"), *label()])


@emoji("📓")
def composition_notebook(c):
    rng = np.random.default_rng(7)
    k = rbox(-.44, -.8, .6, .8, .03)
    dots = union(*[ell(rng.uniform(-.44, .6), rng.uniform(-.8, .8), rng.uniform(.02, .05), rng.uniform(.012, .03), rng.uniform(0, 180)) for _ in range(150)]).intersection(k)
    volume(c, T("#3A3C4C"), [(dots, "#D8DEF0"), *label("#26262F")], "dark")


@emoji("📒")
def ledger(c):
    m = Gear(c, .04, 0, 0, (12, -30, 0), 1)
    book(m, "sun", marks=[(rbox(-.36, .2, .46, .5, .04), "#FFFFFF"), (union(rbox(-.26, .37, .36, .41, .01), rbox(-.26, .28, .2, .32, .01)), "#C98A12")], spine="sun")
    spiral(m, np.linspace(-.66, .66, 8), -.6, .1, .11, w=.026, vertical=True)


@emoji("📚")
def books(c):
    for x, y, a, mat in ((.02, -.4, 24, "indigo"), (-.03, .0, 40, "red"), (.02, .4, 26, "green")):
        m = Gear(c, x, y+.03, y, s=.93).pose(("X", -90), ("Y", a), ("X", 32))
        book(m, mat, 1.12, 1.46, .4)


def open_book(m, w=.92, h=1.16, cover="blue", marks=True):
    u = np.linspace(0, 1, 26)
    for k in (-1, 1):
        prof = [(k*w*q, .17*math.sin(min(1, q*1.5)*math.pi/2)*(1-.55*q)-.0) for q in u]
        P = np.array([[(x, y, z+.05) for x, z in prof] for y in np.linspace(-h/2, h/2, 6)])
        for i in range(3):
            Q = P*(1+.012*i, 1, 1) - (0, .012*i, .045*(i+1))
            m.surface(Q if k > 0 else Q[:, ::-1], "paper", .02)
        image = picture([(rbox(-.5, -.5, .5, .5, .0005), "#FFFFFF"), *lines_of_print(1, 1, 8, .16, .13, weight=.042, title=None if k < 0 else "#5F92E0")], (-.5, -.5, .5, .5), 300)
        m.surface(P if k > 0 else P[:, ::-1], "white", .03, image)
        m.box(k*w*.52, 0, -.12, w*1.08, h*1.08, .05, cover, .02)


@emoji("📖")
def reading(c):
    m = Gear(c, 0, -.02, 0, (-34, 0, 0), .94)
    open_book(m)
    m.band([(.12, .5, .22), (.14, .2, .24), (.13, -.4, .24), (.16, -.72, .1), (.12, -.86, .05)], .09, "red", .02, up=(1, 0, 0))


# ---------------------------------------------------------------- paper

@emoji("📄")
def page_facing_up(c):
    m = Gear(c, 0, 0, 0, (4, -14, 4), 1)
    sheet(m, 1.36, 1.8, lines_of_print(1.36, 1.8, 8, .3, .13, weight=.06, title="#5F92E0"), curl="tr", amount=.62)


@emoji("📃")
def page_with_curl(c):
    m = Gear(c, 0, -.2, 0, (4, -14, 4), 1)
    sheet(m, 1.4, 2.3, lines_of_print(1.4, 2.3, 11, .1, .13, weight=.06, title="#5F92E0"), curl="b", amount=.48, r=.15)


@emoji("📑")
def bookmark_tabs(c):
    m = Gear(c, -.02, 0, 0, (4, -14, 4), 1)
    m.slab(rbox(-.42, -.94, .74, .7, .02), .04, "paper", z=-.16, bevel=.01)
    for y, k in ((.36, "red"), (.02, "sun"), (-.32, "green")):
        m.slab(rbox(.56, y-.13, .96, y+.13, .05), .05, k, z=-.1, bevel=.02)
    sheet(m, 1.36, 1.74, lines_of_print(1.36, 1.74, 8, .28, .13, weight=.06, title="#5F92E0"), x=-.14, y=.05, curl="tr", amount=.55)


def scroll_end(m, y, w, r, mat):
    m.rod((-w/2, y, 0), (w/2, y, 0), r, mat, bevel=.02)
    for k in (-1, 1):
        for q in (.72, .4):
            m.ring(k*w/2+k*.004, y, 0, r*q, .012, "crust", (0, 0, 90))


@emoji("📜")
def scroll(c):
    m = Gear(c, 0, 0, 0, (6, -14, 4), 1)
    k = "cream"
    marks = [(rbox(-.7, -.8, .7, .8, .001), "#FBE4AC"), *[(stroke([(x, y+.022*math.sin(x*22+y*9)) for x in np.linspace(-.46, e, 40)], .05), "#A8763A") for y, e in zip(np.linspace(.42, -.36, 5), (.46, .4, .46, .3, .1))]]
    sheet(m, 1.36, 1.5, marks, mat=k)
    scroll_end(m, .74, 1.6, .17, k)
    scroll_end(m, -.74, 1.6, .17, k)


def newsprint(w, h):
    ink = "#4A5272"
    pic = rbox(-w*.42, -h*.3, w*.02, h*.12, .01)
    out = [(rbox(-w/2, -h/2, w/2, h/2, .001), "#EDF0FA"), (text("NEWS", 0, h*.36, h*.16, w*.7), ink), (rbox(-w*.44, h*.225, w*.44, h*.245, .002), ink), (rbox(-w*.42, h*.15, w*.42, h*.2, .01), "#8E9AC0"), (pic, "#8FC4F0"),
           (ell(w*-.08, h*.02, w*.05), "#FFE27A"), (Polygon([(-w*.42, -h*.3), (-w*.42, -h*.16), (-w*.28, h*.02), (-w*.16, -h*.12), (-w*.08, -h*.06), (w*.02, -h*.2), (w*.02, -h*.3)]), "#4FA55A")]
    out += stripes(w*.08, h*.09, w*.42, 7, h*.075, h*.03, color="#7D88A6") + stripes(-w*.42, -h*.37, w*.42, 2, h*.07, h*.03, color="#7D88A6")
    return out


@emoji("📰")
def newspaper(c):
    m = Gear(c, 0, 0, 0, (8, -16, 4), 1)
    m.box(.03, -.04, -.1, 1.72, 1.6, .1, "paper", .03)
    m.box(.015, -.02, -.0, 1.72, 1.6, .05, "white", .015)
    ob = m.slab(rbox(-.87, -.81, .87, .81, .02), .06, "white", z=.07, bevel=.02)
    m.print(ob, newsprint(1.74, 1.62), (-.87, -.81, .87, .81))


@emoji("🗞️")
def rolled_newspaper(c):
    m = Gear(c, 0, 0, 0, (0, -22, -40), 1)
    ob = m.rod((0, -.92, 0), (0, .92, 0), .34, "paper")
    marks = [(union(*[rbox(-.3+(j*.32), y-.018, -.3+(j*.32)+.26, y+.018, .01) for j in (0, 1) for y in np.linspace(-.8, .8, 21) if abs(y) > .14 and not (j == 0 and y > .3)]), "#8E9AC0"), (affinity.rotate(text("NEWS", 0, 0, .2), 90, origin=(0, 0)), "#4A5272")]
    ob2 = m.lathe([(.342, 0), (.342, 1.8)], "paper", (0, -.9, 0), bevel=0)
    m.print(ob2, [(affinity.translate(g, 0, .9), k) for g, k in marks[:1]] + [(affinity.translate(marks[1][0], -.15, 1.42), marks[1][1])])
    t = np.linspace(0, 5*math.pi, 90)
    m.tube([((.05+.018*q)*math.cos(q), .925, (.05+.018*q)*math.sin(q)) for q in t], .014, T("#8E9AC0"))
    m.lathe([(.35, -.09), (.37, -.07), (.37, .07), (.35, .09)], "red", bevel=.01)


@emoji("🔖")
def bookmark(c):
    m = Gear(c, -.04, -.08, 0, (4, -16, -32), 1)
    g = rbox(-.34, -.92, .34, .74, .08).difference(ell(0, .56, .075))
    ob = m.slab(g, .07, "cream", bevel=.025)
    petals = union(*[affinity.rotate(ell(0, .14, .055, .13), t, origin=(0, 0)) for t in range(0, 360, 45)])
    m.print(ob, [(rbox(-.27, -.85, .27, .42, .05).difference(rbox(-.24, -.82, .24, .39, .03)), "#D89A48"), (affinity.translate(petals, 0, -.22), "#EC4632"), (ell(0, -.22, .07), "#F8CC3C")])
    m.tube(spline([(0, .56, -.05), (-.05, .7, .06), (0, .84, .08), (.1, .74, .06), (0, .54, .07)]), .035, "red")
    for a, b in ((.0, 1.12), (.16, 1.04)):
        m.band(spline([(0, .82, .08), ((a)*.6, .94, .1), (a, b, .1)]), .09, "red", .03, up=(1, -.4, .2))


@emoji("🏷️")
def tag(c):
    m = Gear(c, .02, 0, 0, (6, -14, -10), 1)
    g = poly((-.5, .46), (.86, .46), (.86, -.46), (-.5, -.46), (-.86, -.14), (-.86, .14), r=.06).difference(ell(-.6, 0, .085))
    m.slab(g, .1, "cheese", bevel=.035)
    m.ring(-.6, 0, .04, .11, .032, "red", (90, 0, 0))
    m.tube(spline([(-.6, .0, -.06), (-.8, .3, -.1), (-.96, .56, .0), (-.72, .62, .1), (-.62, .2, .1), (-.6, .02, .06)]), .024, "white")


# ---------------------------------------------------------------- money

@emoji("🪙")
def coin_(c):
    m = Gear(c, 0, 0, 0, (4, -24, 0), 1)
    coin(m, 0, 0, 0, .9, star(0, -.02, .5, .22, soft=.02), "gold", depth=.22)


@emoji("💰")
def money_bag(c):
    m = Gear(c, 0, -.02, 0, (6, 0, 0), 1)

    def f(P):
        a = np.arctan2(P[..., 0], P[..., 2])
        r = np.hypot(P[..., 0], P[..., 2])
        d = smin(ellipsoid(P, (0, -.36, 0), (.74, .56, .62)), ellipsoid(P, (0, .1, 0), (.42, .46, .36)), .2)
        neck = r - np.interp(P[..., 1], [.3, .5, .62, .92], [.32, .2, .24, .46]) - .035*np.cos(a*9)*np.clip((P[..., 1]-.3)*4, 0, 1)
        neck = smax(smax(neck, .3-P[..., 1], .05), P[..., 1]-.86-.03*np.cos(a*9), .03)
        return smin(d, neck, .08)
    m.clay(f, (-.85, -1, -.75), (.85, 1.0, .75), T("#E0A83E"), .022)
    m.ring(0, .5, 0, .235, .055, "red")
    g = Gear(c, 0, -.02, .56, (0, 0, 0))
    g.slab(text("$", 0, -.34, .72), .1, "coffee", bevel=.03)


@emoji("🪎")
def treasure_chest(c):
    m = Gear(c, 0, -0.08, 0, (20, -26, 0), 0.931)
    k = T("#B06A34")
    m.box(0, -.38, 0, 1.6, .74, .96, k, .04)
    for y in (-.24, -.5):
        m.box(0, y, .482, 1.56, .02, .02, "hair", .003)
    # the lid, tipped back
    a = np.linspace(0, math.pi, 20)
    e = Matrix.Rotation(R(-62), 3, "X")
    ring = lambda x, r: [tuple(Vector((0, 0, -.48)) + e@Vector((x, r*.95*math.sin(t), .48-r*math.cos(t)+0))) for t in a]
    P = lambda r: np.array([ring(x, r) for x in np.linspace(-.8, .8, 8)])
    m.loft([ring(x, .48) + [tuple(Vector((0, 0, -.48)) + e@Vector((x, .43*.95*math.sin(t), .48-.43*math.cos(t)))) for t in a[::-1]] for x in np.linspace(-.8, .8, 4)], k, sharp=40)
    for x in (-.8, .8):
        m.loft([ring(q, .47) for q in (x-.03, x+.03)], k, sharp=40)
    for x in (-.62, .62):
        m.loft([ring(q, .5) for q in (x-.07, x+.07)], "gold", sharp=40)
        m.box(x, -.38, .0, .14, .76, .99, "gold", .02)
    m.box(0, -.72, 0, 1.64, .08, 1.0, "gold", .02); m.box(0, -.05, 0, 1.64, .08, 1.0, "gold", .02)
    rng = np.random.default_rng(3)
    m.ball(0, -.12, 0, (.74, .34, .42), "gold")
    for i in range(34):
        x, z = rng.uniform(-.66, .66), rng.uniform(-.3, .4)
        y = -.12+.34*math.sqrt(max(0, 1-(x/.74)**2-(z/.42)**2))+.03
        m.lathe([(.12, 0), (.12, .035), (.09, .035), (.01, .03)], "gold" if i % 3 else "sun", (x, y, z), (rng.uniform(10, 70), rng.uniform(-60, 60), 0), bevel=.006, n=32)
    m.ball(-.3, .2, .24, .1, "red"); m.ball(.34, .18, .28, .09, "blue"); m.ball(.08, .26, .1, .08, "green")
    m.box(0, -.12, .52, .28, .3, .08, "gold", .03); m.slab(union(ell(0, -.08, .045), rbox(-.022, -.2, .022, -.08, .01)), .03, "coffee", z=.57, bevel=.006)


def note_print(w, h, body, ink, light, sym):
    return [(rbox(-w/2, -h/2, w/2, h/2, .001), body), (rbox(-w*.46, -h*.42, w*.46, h*.42, .03).difference(rbox(-w*.44, -h*.385, w*.44, h*.385, .02)), ink),
            (ell(0, 0, h*.3, h*.34), light), (text("100", -w*.34, h*.24, h*.16), ink), (text("100", w*.34, -h*.24, h*.16), ink), (ell(-w*.34, -h*.12, h*.13), light), (ell(w*.34, h*.12, h*.13), light)] \
        + ([(text(sym, 0, 0, h*.42), ink)] if sym else [])


def cash(m, body, ink, light, band, sym, w=1.84, h=1.06, d=.46):
    k = T(body)
    m.box(0, 0, 0, w, h, d, k, .03)
    for i in range(5):
        m.box(0, 0, -d/2+d*(i+.7)/5.4, w+.012, h+.012, .012, T(light), .003)
    ob = m.box(0, 0, d/2, w, h, .03, k, .012)
    m.print(ob, note_print(w, h, body, ink, light, None), (-w/2, -h/2, w/2, h/2))
    b = m.box(0, 0, .02, .52, h+.05, d+.06, "white", .02)
    b = m.slab(rbox(-.25, -h/2, .25, h/2, .02), .03, "white", z=d/2+.05, bevel=.008)
    m.print(b, [(rbox(-.2, -h, .2, h, .001), band)], (-.25, -h/2, .25, h/2))
    m.slab(text(sym, 0, 0, .56), .05, "white", z=d/2+.08, bevel=.015)


for _ch, _sym, _c in (("💴", "¥", ("#D9BE8A", "#7A5A2C", "#F2E2BC", "#C8783A")), ("💵", "$", ("#9ACB8E", "#2E6B3C", "#D4EFC8", "#3E9A52")),
                      ("💶", "€", ("#9CC4EE", "#2C508E", "#DCECFC", "#3E72C8")), ("💷", "£", ("#C8A8E0", "#5E3488", "#EBDCF8", "#C8405E"))):
    emoji(_ch)(lambda c, s=_sym, k=_c: cash(Gear(c, 0, 0, 0, (24, -24, 0), 1), *k, s))


def wing(m, k, x, y, z, s=1.0, rot=0):
    """Feathered wing pointing up and outwards."""
    for i, (a, L) in enumerate(((78, .5), (58, .62), (38, .66), (18, .58))):
        d = np.array((math.cos(R(a))*k, math.sin(R(a))))*L*s
        m.pillow(capsule((x, y), (x+d[0], y+d[1]), .1*s, .085*s), "white", .5, loc=(0, 0, z+.05*i))
    m.pillow(ell(x+.06*k*s, y+.06*s, .19*s, .15*s, 30*k), "white", .7, loc=(0, 0, z+.18))


@emoji("💸")
def money_with_wings(c):
    m = Gear(c, 0, -.24, 0, (28, -26, 14), .84)
    g = Gear(c, 0, 0, -.5)
    wing(g, -1, -.3, -.06, 0, 1.0); wing(g, 1, .28, .06, 0, 1.0)
    cash(m, "#9ACB8E", "#2E6B3C", "#D4EFC8", "#3E9A52", "$", 1.5, .9, .3)


@emoji("💳")
def credit_card(c):
    m = Gear(c, 0, 0, 0, (10, -22, 6), 1)
    ob = m.slab(rbox(-.94, -.6, .94, .6, .12), .07, "blue", bevel=.025)
    m.print(ob, [(blob((-.94, -.7), (-.3, -.1), (.4, .05), (1.1, .5), (1.2, -.8)).intersection(rbox(-.93, -.59, .93, .59, .11)), "#5F8CD6"),
                 (union(*[rbox(-.76+i*.4, -.16, -.46+i*.4, -.06, .02) for i in range(4)]), "#FFFFFF"), (rbox(-.76, -.4, -.1, -.32, .03), "#DCEBFF"),
                 (ell(.52, -.36, .13), "#EC4632"), (ell(.68, -.36, .13), "#FFCF24")])
    m.slab(rbox(-.76, .08, -.42, .34, .05), .03, "gold", z=.045, bevel=.01)
    m.tube([(-.76, .21, .062), (-.42, .21, .062)], .008, "crust"); m.tube([(-.59, .08, .062), (-.59, .34, .062)], .008, "crust")


@emoji("🧾")
def receipt(c):
    m = Gear(c, 0, 0, 0, (4, -16, 3), 1)
    zig = [(-.62+1.24*i/12, -.92+(.07 if i % 2 else 0)) for i in range(13)]
    g = Polygon([(-.62, .92), *zig, (.62, .92)])
    ob = m.slab(g, .045, "white", bevel=.012)
    ink = "#5A648A"
    marks = [(text("RECEIPT", 0, .7, .18, .96), "#3A4060"), (rbox(-.5, .5, .5, .53, .01), ink)]
    for i, w in enumerate((.42, .3, .48, .36)):
        y = .34-i*.2
        marks += [(rbox(-.5, y-.035, -.5+w, y+.035, .03), ink), (rbox(.26, y-.035, .5, y+.035, .03), ink)]
    marks += [(rbox(-.5, -.42, .5, -.39, .01), ink), (rbox(-.5, -.62, -.2, -.52, .03), "#3A4060"), (rbox(.1, -.63, .5, -.51, .03), "#EC4632")]
    m.print(ob, marks)


@emoji("💹")
def yen_chart(c):
    m = Gear(c, 0, 0, 0, (-7, 9, 0), 1)
    m.slab(rbox(-.88, -.88, .88, .88, .24), .22, "green", bevel=.075)
    m.slab(text("¥", -.38, .38, .62), .07, "white", z=.12, bevel=.03)
    m.slab(union(stroke([(-.62, -.6), (-.24, -.24), (.06, -.42), (.5, .3)], .14), poly((.2, .28), (.7, .06), (.66, .68), r=.03)), .07, "white", z=.12, bevel=.03)


# ---------------------------------------------------------------- mail

@emoji("📧")
def e_mail(c):
    m = Gear(c, 0, 0, 0, (-6, -16, -5), .96)
    letter(m, 1.84, 1.24)
    m.slab(text("@", 0, -.06, .74), .12, "blue", z=.13, bevel=.035)


def tray(c, y=-.3):
    m = Gear(c, 0, y+.04, 0, (28, -18, 0), .95)
    k = "paper"
    m.box(0, -.44, 0, 1.76, .08, 1.02, "blue", .02)
    m.box(0, -.12, -.5, 1.8, .7, .08, k, .03); m.box(0, -.12, -.45, 1.66, .62, .04, "blue", .01)
    for s in (-1, 1):
        m.box(s*.88, -.12, 0, .08, .7, 1.04, k, .03); m.box(s*.83, -.12, 0, .04, .62, .94, "blue", .01)
    front = poly((-.92, .23), (-.4, .23), (-.28, -.06), (.28, -.06), (.4, .23), (.92, .23), (.92, -.48), (-.92, -.48), r=.05)
    m.slab(front, .1, k, z=.52, bevel=.035)
    return m


@emoji("📤")
def outbox(c):
    tray(c)
    arrow_solid(Gear(c, 0, 0, .3, (0, -16, 0)), 0, .4, 0, 1.12, True, "red")


@emoji("📥")
def inbox(c):
    tray(c)
    arrow_solid(Gear(c, 0, 0, .3, (0, -16, 0)), 0, .4, 0, 1.12, False, "green")


@emoji("📨")
def incoming_envelope(c):
    tray(c, -.29)
    g = Gear(c, .02, .36, -.08, (0, -14, 14), .8)
    letter(g, 1.6, 1.08, seal="red")


@emoji("📩")
def envelope_with_arrow(c):
    m = Gear(c, 0, -.24, 0, (-6, -16, -4), .96)
    letter(m, 1.8, 1.2)
    arrow_solid(Gear(c, 0, 0, .6, (0, -12, 0)), .0, .42, 0, 1.12, False, "red")


@emoji("📦")
def package(c):
    m = Gear(c, 0, -.02, 0, (26, -36, 0), .98)
    k = T("#C98F52")
    m.box(0, 0, 0, 1.24, 1.06, 1.24, k, .03)
    m.box(0, .02, 0, .26, 1.07, 1.26, "cream", .01)
    m.box(0, .535, 0, .02, .012, 1.262, "crust", .002)
    ob = m.slab(rbox(-.2, -.14, .2, .14, .02), .02, "white", loc=(-.36, -.26, .625), bevel=.005)
    m.print(ob, stripes(-.14, .07, .14, 3, .07, .03, color="#6A749A"))
    ob = m.slab(union(poly((-.08, 0), (.08, 0), (0, .12), r=.01), rbox(-.03, -.12, .03, .02, .005)), .015, "coffee", loc=(.4, -.3, .625), bevel=.004)


def mailbox(c, open, flag_up, mail=False):
    m = Gear(c, .12 if open else 0, .08, 0, (12, -46, 0), .9 if open else .96)
    m.box(-.0, -.8, .0, .22, .7, .22, "crust", .03)
    prof = Polygon(np.r_[[(-.4, -.44), (.4, -.44)], arc(0, .3, .4, .4, 0, 180)])
    k = "blue"
    m.slab(prof, 1.36, k, bevel=.05)
    if open:
        m.slab(prof.buffer(-.05), .04, T("#33405E"), z=.68, bevel=.01)
        m.slab(affinity.scale(affinity.translate(prof, 0, .44), 1, .8, origin=(0, 0)), .06, k, loc=(0, -.46, .72), rot=(94, 0, 0), bevel=.025)
        if mail:
            m.box(-.06, -.08, .7, .5, .62, .06, "white", .02, (0, 0, 0))
            m.box(.05, -.1, .6, .5, .6, .05, "cream", .02)
            m.slab(poly((-.29, .21), (.17, .21), (-.06, -.02), r=.02), .03, "paper", z=.745, bevel=.01)
    else:
        m.slab(prof.buffer(-.03), .05, k, z=.7, bevel=.02); m.box(0, .5, .74, .14, .08, .06, "steel", .02)
    if flag_up:
        m.box(.45, .32, .1, .07, .96, .14, "red", .025); m.box(.45, .66, -.12, .07, .3, .42, "red", .025)
    else:
        m.box(.45, -.12, -.24, .07, .14, .84, "red", .025); m.box(.45, -.24, -.54, .07, .38, .26, "red", .025)
    m.lathe([(.07, 0), (.06, .04), (.01, .05)], "steel", (.48, -.12, .1), (0, 0, -90), bevel=.01)


emoji("📫")(lambda c: mailbox(c, False, True))
emoji("📪")(lambda c: mailbox(c, False, False))
emoji("📬")(lambda c: mailbox(c, True, True, True))
emoji("📭")(lambda c: mailbox(c, True, False))


@emoji("📮")
def postbox(c):
    m = Gear(c, 0, .02, 0, (12, -20, 0), 1)
    m.rod((0, -.98, 0), (0, -.4, 0), .16, "red")
    m.box(0, .18, 0, 1.04, 1.2, .72, "red", .1); m.box(0, .82, 0, 1.18, .16, .86, "red", .06)
    m.box(0, .46, .36, .72, .12, .06, "dark", .02)
    m.box(0, .6, .4, .84, .08, .16, "red", .03)
    g = Gear(c, 0, .02, 0, (12, -20, 0), 1)
    g.box(0, .3, .42, .56, .42, .04, "white", .015)
    g.slab(poly((-.27, .5), (.27, .5), (0, .27), r=.015), .02, "paper", z=.45, bevel=.006)
    ob = m.slab(rbox(-.28, -.3, .28, -.06, .03), .03, "white", z=.37, bevel=.01)
    m.print(ob, stripes(-.2, -.13, .2, 2, .1, .04, color="#8E140C"))


@emoji("🗳️")
def ballot_box(c):
    m = Gear(c, 0, -0.16, 0, (26, -32, 0), 0.931)
    m.box(0, -.2, 0, 1.36, .94, 1.0, "blue", .04); m.box(0, .3, 0, 1.46, .14, 1.1, "blue", .04)
    m.box(0, .375, 0, .84, .012, .12, "dark", .003)
    ob = m.slab(rbox(-.3, 0, .3, .72, .02), .035, "white", loc=(0, .16, 0), rot=(0, 8, 4), bevel=.01)
    m.print(ob, [(rbox(-.2, .28, .2, .62, .03).difference(rbox(-.16, .32, .16, .58, .02)), "#6A749A"), (stroke([(-.12, .46), (-.02, .36), (.2, .66)], .07), "#EC4632")])
    ob = m.slab(rbox(-.36, -.26, .36, .26, .05), .03, "white", loc=(0, -.2, .505), bevel=.01)
    m.print(ob, [(text("VOTE", 0, 0, .26, .6), "#3E66C8")])


# ---------------------------------------------------------------- writing

@emoji("✏️")
def pencil_(c):
    pencil(Gear(c, 0, 0, 0, (0, 0, 45), 1.08), -1.02, 1.0, .25)


def nib(m, y0=-1.1, L=.5):
    ob = m.pillow(Polygon([tuple(p) for p in spline([(0, y0), (-.1, y0+.24), (-.15, y0+L)])] + [tuple(p) for p in spline([(.15, y0+L), (.1, y0+.24), (0, y0)])]).buffer(0), "gold", .5)
    m.print(ob, [(union(ell(0, y0+.3, .035), rbox(-.008, y0, .008, y0+.3, .002)), "#5A3A0A")])


def fountain_pen(c, roll, mat):
    m = Gear(c, 0, 0, 0, (0, 0, roll), 1.04)
    nib(m, -1.14, .5)
    m.lathe([(.13, -.68), (.17, -.6), (.2, -.36)], T(DARK), bevel=.01, smooth=60)
    m.lathe([(.205, -.36), (.205, -.28)], "gold", bevel=.01)
    m.lathe([(.2, -.28), (.22, .3), (.18, .86), (.1, 1.06), (.02, 1.1)], mat, bevel=0, smooth=60)
    m.lathe([(.225, .22), (.225, .3)], "gold", bevel=.01)


emoji("✒️")(lambda c: fountain_pen(c, 45, T("#3A3C4C")))
emoji("🖋️")(lambda c: fountain_pen(c, -45, "indigo"))


@emoji("🖊️")
def pen(c):
    m = Gear(c, 0, 0, 0, (0, -20, -45), 1.04)
    m.lathe([(.02, -1.12), (.04, -1.1), (.06, -.98)], "steel", bevel=0)
    m.lathe([(.06, -.98), (.17, -.66), (.18, -.6)], "steel", bevel=.01)
    m.lathe([(.18, -.6), (.2, .1), (.2, .18)], "blue", bevel=.01); m.lathe([(.206, .16), (.206, .22)], "gold", bevel=.008)
    m.lathe([(.2, .22), (.19, .84), (.15, .9)], "blue", bevel=.02); m.rod((0, .88, 0), (0, 1.1, 0), .08, "steel", bevel=.03)
    m.box(0, .56, .24, .09, .6, .05, "steel", .02); m.box(0, .82, .2, .09, .08, .12, "steel", .02)
    for y in (-.5, -.42, -.34, -.26):
        m.ring(0, y, 0, .186, .014, "indigo")


@emoji("🖌️")
def paintbrush(c):
    m = Gear(c, 0, 0, 0, (0, 0, -45), 1.04)
    p = spline([(.09, -.34), (.16, .0), (.12, .5), (.05, 1.0), (.02, 1.14)])
    m.lathe(np.maximum(p, (.01, -9)), "blue", bevel=0, smooth=80)
    m.lathe([(.16, -.56), (.17, -.52), (.13, -.3), (.1, -.26)], "steel", bevel=.01)
    m.ring(0, -.44, 0, .16, .02, "steel")

    def f(P):
        y = P[..., 1]
        r = np.interp(y, [-1.16, -1.0, -.8, -.55], [.01, .1, .2, .15])
        cx = -.08*np.clip((-.8-y)/.35, 0, 1)**1.5
        a = np.arctan2(P[..., 0]-cx, P[..., 2])
        return smax((np.hypot(P[..., 0]-cx, P[..., 2])-r*(1+.05*np.cos(a*9)))*.7, y+.52, .02)
    m.clay(f, (-.35, -1.2, -.3), (.3, -.48, .3), "orange", .016)


@emoji("🖍️")
def crayon(c):
    m = Gear(c, 0, 0, 0, (0, 0, -45), 1.04)
    m.lathe([(.05, -1.1), (.08, -1.08), (.16, -.76), (.24, -.74), (.24, -.7)], "red", bevel=.02, smooth=50)
    ob = m.lathe([(.25, -.72), (.25, .92)], T("#F2604C"), bevel=.01)
    m.lathe([(.23, .9), (.23, 1.04), (.02, 1.05)], "red", bevel=.03)
    for y in (-.56, .76):
        m.lathe([(.256, y-.045), (.256, y+.045)], "dark", bevel=.004)
    m.lathe([(.255, -.42), (.255, .62)], "cream", bevel=.004)
    for y in (.5, -.3):
        m.tube([(.258*math.sin(t), y+.03*math.sin(t*8), .258*math.cos(t)) for t in np.linspace(-1.6, 1.6, 50)], .016, "red")


@emoji("📝")
def memo(c):
    m = Gear(c, -.08, .02, 0, (4, -12, 3), 1)
    sheet(m, 1.4, 1.8, lines_of_print(1.4, 1.8, 8, .12, .13, weight=.055, title="#5F92E0"), curl="bl", amount=.22)
    pencil(Gear(c, .4, -.32, .4, (0, 0, -38), .78), -.86, .82, .2)


@emoji("🪌")
def eraser(c):
    m = Gear(c, .02, .06, 0, (30, -30, 16), 1)
    m.box(-.44, 0, 0, .8, .46, .66, "pink", .09)
    m.box(.38, 0, 0, 1.0, .5, .7, "blue", .035)
    for x in (.0, .76):
        m.box(x+0, 0, 0, .1, .508, .708, "white", .035)
    ob = m.slab(text("ERASER", .38, 0, .15, .52), .014, "white", z=.352, bevel=.004)
    g = Gear(c, 0, 0, .1)
    for x, y, r, a in ((-.7, -.66, .1, 10), (-.42, -.8, .08, 60), (-.86, -.42, .06, 30), (-.14, -.78, .06, 120), (-.6, -.88, .05, 80)):
        g.tube([(x+r*math.cos(R(a+t*70))*(.5+t*.5), y+r*.6*math.sin(R(a+t*70)), 0) for t in np.linspace(0, 1, 8)], .034, "pink")


# ---------------------------------------------------------------- office

@emoji("💼")
def briefcase(c):
    m = Gear(c, 0, -.08, 0, (14, -22, 0), .98)
    k, dk = T("#A8683A"), T("#7E4A24")
    m.box(0, -.16, 0, 1.76, 1.16, .5, k, .1)
    m.carve(dk, front=Polygon([(-.89, .44), (.89, .44), (.89, .0)] + [tuple(p) for p in spline([(.88, -.06), (.5, -.2), (0, -.24), (-.5, -.2), (-.88, -.06)])]).buffer(0), depth=.6, r=.05)
    m.tube([(-.34, .4, 0), (-.34, .62, 0), (-.26, .72, 0), (.26, .72, 0), (.34, .62, 0), (.34, .4, 0)], .06, "coffee")
    m.box(0, -.18, .3, .26, .26, .1, "gold", .03); m.slab(union(ell(0, -.16, .035), rbox(-.016, -.24, .016, -.16, .005)), .02, "coffee", z=.355, bevel=.004)
    for x in (-.62, .62):
        m.box(x, -.1, .0, .1, .92, .63, "coffee", .02)


def folder(c, open, tilt=(8, -20, 0)):
    m = Gear(c, -.06 if open else 0, 0, 0, tilt, 1)
    k = "cheese"
    back = union(rbox(-.88, -.7, .88, .56, .06), poly((-.88, .3), (-.88, .76), (-.28, .76), (-.14, .56), (-.14, .3), r=.05))
    m.slab(back, .07, k, z=-.12, bevel=.025)
    m.box(.02, .02, -.04, 1.62, 1.2, .06, "white", .015)
    if open:
        m.slab(poly((-.88, 0), (.8, 0), (1.12, 1.0), (-.56, 1.0), r=.06), .08, "gold", loc=(0, -.7, .1), rot=(10, 0, 0), bevel=.03)
    else:
        m.slab(rbox(-.88, -.7, .88, .46, .06), .09, "gold", z=.06, bevel=.03)


emoji("📁")(lambda c: folder(c, False))
emoji("📂")(lambda c: folder(c, True))


@emoji("🗂️")
def card_dividers(c):
    m = Gear(c, 0, -.04, 0, (16, -18, 0), .98)
    for i, (x, k) in enumerate(((-.5, "red"), (.02, "sun"), (.52, "blue"), (-.28, "green"), (.28, "orange"))):
        z, y = -.36+i*.16, .56-i*.075
        m.slab(union(rbox(-.84, -.7, .84, y, .03), rbox(x-.24, y-.1, x+.24, y+.2, .05)), .06, "cream", z=z, bevel=.02)
        m.slab(rbox(x-.22, y+.0, x+.22, y+.19, .04), .075, k, z=z, bevel=.02)
    m.slab(rbox(-.88, -.76, .88, .16, .05), .1, "crust", z=.48, bevel=.035)


def calendar(c, curl=None, rings=False, blank=False):
    m = Gear(c, 0, -.02 if rings else 0, 0, (6, -16, 0), 1)
    w, h = 1.6, 1.62
    m.box(.0, -.0, -.1, w, h, .16, "paper", .03)
    head = h/2-.46
    marks = [(rbox(-w/2, head, w/2, h/2, .001), "#EC4632"), (text("JUL", 0, h/2-.23, .25, .8), "#FFFFFF"), (text("17", 0, -.22, .74), "#3A3F58")]
    if blank:                                              # for programs that write the date on it themselves
        marks = marks[:1]
    if curl:
        sheet(m, w, h, marks, z=.03, curl=curl, amount=.34)
    else:
        ob = m.slab(rbox(-w/2, -h/2, w/2, h/2, .05), .06, "white", z=.0, bevel=.02)
        m.print(ob, [(rbox(-w/2, head, w/2, h/2, .001), "#EC4632"), *marks[1:]], (-w/2, -h/2, w/2, h/2))
    for x in ((-.44, .44) if not rings else (-.5, 0, .5)):
        m.tube([(x, h/2+.09*math.sin(t)+.0, .0+.13*math.cos(t)) for t in np.linspace(0, 2*math.pi, 30, endpoint=False)], .04, "steel", True)


emoji("📅")(lambda c: calendar(c))
emoji("📆")(lambda c: calendar(c, "br", True))


def notepad(c, marks, curl="br"):
    m = Gear(c, 0, -.05, 0, (6, -16, 0), 1)
    w, h = 1.5, 1.66
    m.box(0, 0, -.1, w, h, .14, "paper", .03)
    sheet(m, w, h, marks(w, h), z=.02, curl=curl, amount=.36)
    spiral(m, np.linspace(-.62, .62, 8), h/2-.02, -.02, .1, w=.024)


emoji("🗒️")(lambda c: notepad(c, lambda w, h: [(union(*[rbox(-w/2, y-.012, w/2, y+.012, .001) for y in np.linspace(h/2-.3, -h/2+.12, 8)]), "#8FB6E8"), (rbox(-w/2+.2, -h/2, -w/2+.225, h/2, .001), "#F08A80")]))
emoji("🗓️")(lambda c: notepad(c, lambda w, h: [(rbox(-w/2, h/2-.42, w/2, h/2, .001), "#EC4632"), (text("JUL", 0, h/2-.25, .2), "#FFFFFF"),
                                            (union(*[rbox(-.58+i*.2+.0-.06, .2-j*.22-.06, -.58+i*.2+.06, .2-j*.22+.06, .015) for i in range(7) for j in range(4) if (i, j) not in ((3, 2),)]), "#B4BEDC"), (ell(.02, -.24, .1), "#EC4632")]))


@emoji("📇")
def card_index(c):
    m = Gear(c, 0, -.04, 0, (16, -20, 0), .98)
    for k in (-1, 1):
        m.slab(poly((-.16, 0), (.16, 0), (.42, -.82), (.3, -.82), (.0, -.12), (-.3, -.82), (-.42, -.82), r=.03), .09, T(DARK), loc=(k*.8, -.06, 0), rot=(0, 90, 0), bevel=.03)
    m.rod((-.84, -.1, 0), (.84, -.1, 0), .1, T(DARK))
    for k in (-1, 1):
        m.lathe([(.2, 0), (.2, .12), (.1, .14), (.02, .15)], T(DARK), (k*.84, -.1, 0), (0, 0, -k*90), bevel=.02)
    for a in range(75, 290, 18):
        t = R(a)
        m.box(0, -.1+.34*math.sin(t), .0+.34*math.cos(t)-.02, 1.2, .44, .03, "paper" if a % 4 else "white", .008, (-a+90, 0, 0))
    ob = m.slab(rbox(-.64, 0, .64, .92, .04), .05, "white", loc=(0, .06, .06), rot=(-6, 0, 0), bevel=.015)
    m.print(ob, [(rbox(-.52, .28, -.1, .76, .04), "#BFE0F8"), (union(ell(-.31, .58, .1), Polygon(np.r_[arc(-.31, .28, .19, .2, 0, 180)])), "#F2B01C"),
                 (union(rbox(.02, .62, .5, .7, .03)), "#3A4060"), (union(rbox(.02, .48, .42, .53, .02), rbox(.02, .36, .48, .41, .02)), "#98A4C6")])
    m.slab(rbox(.2, .9, .5, 1.04, .04), .06, "red", z=-.03, bevel=.02)


def graph(c, draw):
    m = Gear(c, 0, 0, 0, (4, -14, 3), 1)
    ob = m.slab(rbox(-.88, -.88, .88, .88, .05), .08, "white", bevel=.025)
    grid = union(*[rbox(-.88, q-.007, .88, q+.007, .001) for q in np.linspace(-.66, .66, 7)], *[rbox(q-.007, -.88, q+.007, .88, .001) for q in np.linspace(-.66, .66, 7)])
    m.print(ob, [(grid, "#AFC6EA")], (-.88, -.88, .88, .88))
    draw(m)


def trend(m, pts, mat):
    a, b = np.array(pts[-2]), np.array(pts[-1])
    d = (b-a)/np.linalg.norm(b-a)
    n = np.array((-d[1], d[0]))
    m.slab(union(stroke(pts[:-1]+[tuple(b-d*.2)], .15), poly(b, b-d*.4+n*.26, b-d*.4-n*.26, r=.02)), .1, mat, z=.08, bevel=.04)


emoji("📈")(lambda c: graph(c, lambda m: trend(m, [(-.68, -.6), (-.3, -.16), (.08, -.34), (.7, .72)], "red")))
emoji("📉")(lambda c: graph(c, lambda m: trend(m, [(-.68, .66), (-.3, .2), (.08, .36), (.7, -.7)], "blue")))
emoji("📊")(lambda c: graph(c, lambda m: [m.box(x, -.72+h/2, .1, .36, h, .16, k, .035) for x, h, k in ((-.52, .92, "green"), (0, .6, "red"), (.52, 1.4, "blue"))]))


@emoji("📋")
def clipboard(c):
    m = Gear(c, 0, -.05, 0, (4, -16, 3), 1)
    m.slab(rbox(-.7, -.88, .7, .86, .1), .12, "crust", bevel=.04)
    ob = m.slab(rbox(-.58, -.76, .58, .68, .02), .04, "white", z=.08, bevel=.01)
    m.print(ob, stripes(-.44, .36, .44, 6, .19, .055, color="#98A4C6"))
    m.slab(union(rbox(-.34, .66, .34, .9, .06), rbox(-.15, .8, .15, 1.02, .07)).difference(ell(0, .92, .05)), .1, "steel", z=.12, bevel=.04)


@emoji("📌")
def pushpin(c):
    m = Gear(c, .06, .04, 0, (18, -16, -40), 1.14)
    m.lathe([(.03, -.3), (.028, -.94), (.003, -1.08)][::-1], "steel", bevel=0)
    m.lathe([(.12, -.34), (.4, -.3), (.42, -.22), (.38, -.18), (.2, -.12), (.17, .1), (.2, .44), (.38, .52), (.42, .6), (.4, .76), (.34, .8), (.02, .8)], "red", bevel=.02, smooth=50)


@emoji("📍")
def round_pushpin(c):
    m = Gear(c, 0, 0, 0, (10, 0, 0), 1)
    m.lathe([(.004, -.98), (.05, -.8), (.055, .2)], "steel", bevel=0)
    m.ball(0, .4, 0, .54, "red")


def clip(m, z=0, mat="steel", r=.055):
    p = [(-.2, -.3), (-.2, .5)] + [tuple(q) for q in arc(.03, .5, .23, .3, 180, 0, 16)] + [(.26, -.56)] + [tuple(q) for q in arc(-.04, -.56, .3, .34, 0, -180, 18)] + [(-.34, .56)] \
        + [tuple(q) for q in arc(.03, .58, .37, .36, 180, 0, 18)] + [(.4, -.2)]
    m.tube([(a, b, z) for a, b in p], r, mat)


emoji("📎")(lambda c: clip(Gear(c, 0, 0, 0, (0, -16, 38), .98), mat="blue", r=.062))

@emoji("🖇️")
def linked_paperclips(c):
    clip(Gear(c, .24, -.02, -.1, (0, 0, 26), .92), mat="blue", r=.062)
    clip(Gear(c, -.24, -.02, .1, (0, 0, -26), .92), mat="steel", r=.062)


def ticks(x0, x1, y, n, up=.1):
    return union(*[rbox(x-.009, y-(up if i % 5 else up*1.8), x+.009, y, .001) for i, x in enumerate(np.linspace(x0, x1, n))])


@emoji("📏")
def straight_ruler(c):
    m = Gear(c, 0, 0, 0, (10, -10, -45), 1)
    ob = m.slab(rbox(-1.12, -.24, 1.12, .24, .04), .08, "sun", bevel=.03)
    m.print(ob, [(ticks(-1.02, 1.02, .24, 26), "#8A5A10"), (union(*[text(str(i+1), x, -.08, .14) for i, x in enumerate(np.linspace(-.612, 1.02, 5)[:4])]), "#8A5A10")])


@emoji("📐")
def triangular_ruler(c):
    m = Gear(c, 0, 0, 0, (4, -12, 0), 1)
    g = poly((-.8, .92), (-.8, -.84), (.9, -.84), r=.04).difference(poly((-.5, .22), (-.5, -.54), (.24, -.54), r=.03))
    ob = m.slab(g, .09, "blue", bevel=.03)
    m.print(ob, [(union(*[rbox(x-.009, -.84, x+.009, -.84+(.1 if i % 5 else .17), .001) for i, x in enumerate(np.linspace(-.7, .66, 21))]), "#2A4C86"),
                 (union(*[rbox(-.8, y-.009, -.8+(.1 if i % 5 else .17), y+.009, .001) for i, y in enumerate(np.linspace(-.74, .7, 21))]), "#2A4C86")])


@emoji("✂️")
def scissors(c):
    for k, z in ((-1, 0), (1, .1)):
        m = Gear(c, 0, -.02, z, (0, 0, k*27), 1)
        blade = Polygon([(-.12*k, .02), (.12*k, .02)] + [tuple(p) for p in spline([(.13*k, -.2), (.1*k, -.7), (-.04*k, -1.02)])] + [(-.12*k, -.9)]).buffer(0).buffer(-.01).buffer(.02)
        m.slab(blade, .08, "steel", bevel=.03)
        m.tube([(0, .0, 0), (-.04*k, .24, 0)], .09, "red")
        g = affinity.rotate(ell(-.12*k, .6, .27, .34), k*-6, origin=(0, .5))
        xy = np.array(g.exterior.coords)[:-1:2]
        m.tube([(a, b, 0) for a, b in xy], .09, "red", True)
    Gear(c, 0, -.02, .16).lathe([(.08, 0), (.07, .04), (.02, .05)], "steel", rot=(90, 0, 0), bevel=.01)


@emoji("🗃️")
def card_file_box(c):
    m = Gear(c, -0.05, -0.12, 0, (24, -30, 0), 0.902)
    k = "blue"
    m.box(0, -.36, 0, 1.5, .8, 1.0, k, .05)
    m.box(0, .02, 0, 1.4, .1, .9, "dark", .02)
    for i, (x, q) in enumerate(((-.4, "red"), (.1, "green"), (.46, "sun"), (-.2, "orange"))):
        m.slab(union(rbox(-.64, -.3, .64, .22-i*.02, .03), rbox(x-.2, .1, x+.2, .38-i*.03, .04)), .05, "cream", z=-.26+i*.17, bevel=.015)
        m.slab(rbox(x-.18, .2-i*.02, x+.18, .37-i*.03, .03), .065, q, z=-.26+i*.17, bevel=.015)
    m.box(0, .4, -.72, 1.54, .9, .12, k, .04, (-24, 0, 0))
    m.box(0, -.3, .52, .5, .26, .06, "steel", .02); m.box(0, -.28, .55, .4, .15, .03, "white", .01)


@emoji("🗄️")
def file_cabinet(c):
    m = Gear(c, 0, 0, 0, (12, -28, 0), .98)
    k = T("#9AA6C8")
    m.box(0, 0, 0, 1.2, 1.78, 1.0, k, .05)
    for y in (.42, -.42):
        m.box(0, y, .5, 1.04, .74, .1, k, .04)
        m.box(0, y+.16, .56, .4, .2, .05, "steel", .02); m.box(0, y+.16, .59, .31, .12, .02, "white", .005)
        m.tube([(-.18, y-.08, .54), (-.18, y-.1, .66), (.18, y-.1, .66), (.18, y-.08, .54)], .035, "steel")


@emoji("🗑️")
def wastebasket(c):
    m = Gear(c, 0, -.02, 0, (16, 0, 0), 1)
    m.ring(0, .74, 0, .7, .05, "steel"); m.ring(0, -.84, 0, .5, .055, "steel"); m.ring(0, .5, 0, .665, .022, "steel")
    r = lambda y: .5+.2*(y+.84)/1.58
    n = 14
    for i in range(n):
        for s in (-1, 1):
            m.tube([(r(y)*math.sin(2*math.pi*i/n+s*(y+.84)/1.58*1.5), y, r(y)*math.cos(2*math.pi*i/n+s*(y+.84)/1.58*1.5)) for y in np.linspace(-.84, .74, 16)], .018, "steel")
    rng = np.random.default_rng(1)

    def f(P):
        d = 9
        for x, y, z, q in ((-.2, -.5, .1, .26), (.2, -.52, .0, .25), (0, -.24, -.05, .26)):
            e = np.linalg.norm(P-(x, y, z), axis=-1)-q
            e += .03*np.sin(P[..., 0]*17+x*9)*np.sin(P[..., 1]*15+2)*np.sin(P[..., 2]*16)
            d = np.minimum(d, e)
        return d
    m.clay(f, (-.55, -.85, -.4), (.55, .1, .45), "cream", .024)


# ---------------------------------------------------------------- locks and keys

def lock(c, open=False, x=0, y=-.34, s=1.18):
    m = Gear(c, x, y, 0, (8, -20, 0), s)
    padlock(m, open=open)
    return m


emoji("🔒")(lambda c: lock(c))
emoji("🔓")(lambda c: lock(c, True, y=-.42, s=1.12))


@emoji("🔏")
def locked_with_pen(c):
    lock(c, x=.14, s=1.1)
    m = Gear(c, -.26, -.22, .9, (0, 0, -38), .86)
    nib(m, -.94, .46)
    m.lathe([(.13, -.5), (.18, -.42), (.2, -.2)], T(DARK), bevel=.01, smooth=60)
    m.lathe([(.205, -.2), (.205, -.12)], "gold", bevel=.01)
    m.lathe([(.2, -.12), (.22, .3), (.18, .8), (.1, .98), (.02, 1.0)], "indigo", bevel=0, smooth=60)


@emoji("🔐")
def locked_with_key(c):
    lock(c, x=-.2, s=1.06)
    key_(Gear(c, .56, -.14, .6, (0, -10, -8), .84), mat=T("#F2A52C"))


@emoji("🔑")
def key(c):
    key_(Gear(c, -.02, -.02, 0, (0, -14, -45), 1.12))


@emoji("🗝️")
def old_key(c):
    m = Gear(c, -.02, -.02, 0, (0, -14, -45), 1.1)
    k = T("#B8864A")
    for a in (90, 210, 330):
        m.ring(.19*math.cos(R(a)), .62+.19*math.sin(R(a)), 0, .19, .07, k, (90, 0, 0))
    m.rod((0, .3, 0), (0, -.98, 0), .075, k)
    for y in (.32, .2, -.52):
        m.lathe([(.08, y-.04), (.13, y-.02), (.13, y+.02), (.08, y+.04)], k, bevel=.01)
    m.slab(poly((.04, -.62), (.4, -.62), (.4, -.74), (.28, -.74), (.28, -.82), (.4, -.82), (.4, -.94), (.04, -.94), r=.012), .1, k, bevel=.03)
