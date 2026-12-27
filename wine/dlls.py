"""Icon libraries of Windows that Wine doesn't have: pifmgr.dll and moricons.dll, from which people pick icons for DOS programs, and
imageres.dll. Programs refer to the first two by the position of an icon, so their order is that of the originals.

What a product's logo was in moricons.dll is a picture of what the product was for; none of the logos is copied.
imageres.dll holds only those numbers for which there is a source of what they show.
"""
from emojikit.palette import glass, shiny
from emojikit.kitchen import rich
from icons.files import BLUE, GOLD, GREEN, RED
from icons.kit import *
from . import drawing

DOS = "#10131F"


def screen(word, color="#FFFFFF", back="#2F6FDC"):
    """A program in text mode, with a word on it."""
    return lambda c: window(c, [(rbox(-.84, -.7, .84, .44, .001), back), (text(word, 0, -.13, .74, 1.36, bold=.03), color)], bar="#A9B8DC")


drawing("dos-prompt")(lambda c: window(c, [(rbox(-.84, -.7, .84, .44, .001), DOS), (union(text("C:\\>", -.16, .08, .44, .95, bold=.02), rbox(.42, -.14, .68, -.06, 0)), "#F2F5FF")], bar="#A9B8DC"))
for _n, _w, _k in (("basic", "BAS", "#2F6FDC"), ("c", "C", "#2F6FDC"), ("cpp", "C++", "#1E8A9A"), ("pascal", "PAS", "#8A5CD0")):
    drawing("dos-"+_n)(screen(_w, back=_k))


@drawing("dos-letters")
def letters(c):
    m = Gear(c, 0, 0, 0, (-14, 14, 0), 1)
    for ch, x, y, z, k in (("D", -.6, .06, 0, RED), ("O", 0, -.04, .12, GOLD), ("S", .6, .06, .24, BLUE)):
        m.slab(text(ch, x, y, 1.14, .74, bold=.05), .4, paint(k), z=z, bevel=.08)


@drawing("toy-block")
def block(c):
    m = Gear(c, 0, -.02, 0, (0, 0, 0), .98).pose(("Y", -38), ("X", 26))
    s = .58
    m.box(0, 0, 0, 2*s, 2*s, 2*s, "cream", .07)
    for rot, ch, k in (((0, 0, 0), "A", RED), ((0, 90, 0), "B", BLUE), ((-90, 0, 0), "C", GREEN)):
        q = Model(c, 0, 0, 0, (0, 0, 0), 1)
        f = m.slab(rbox(-s*.8, -s*.8, s*.8, s*.8, .06).difference(rbox(-s*.66, -s*.66, s*.66, s*.66, .04)), .05, paint(k), loc=tuple({"A": (0, 0, s), "B": (s, 0, 0), "C": (0, s, 0)}[ch]), rot=rot, bevel=.015)
        m.slab(text(ch, 0, 0, .72, .8, bold=.03), .06, paint(k), loc=tuple({"A": (0, 0, s), "B": (s, 0, 0), "C": (0, s, 0)}[ch]), rot=rot, bevel=.02)


@drawing("apple-bitten")
def bitten(c):
    """A red apple somebody has started on, bitten down to the core."""
    from emojikit.sculpt import ellipsoid
    m = Gear(c, .02, -.08, 0, (8, 0, -5), 1)
    teeth = [((-.5, .02, .8), .54), ((-.84, .04, .52), .42), ((-.62, .34, .66), .36), ((-.6, -.3, .68), .36), ((-.24, .26, .92), .3), ((-.22, -.22, .92), .3), ((-.92, .26, .3), .26), ((-.9, -.2, .32), .28)]

    def apple(P):
        r = np.hypot(P[..., 0], P[..., 2])
        low = np.clip(-P[..., 1], 0, 1)
        wide = 1+.13*low                                          # narrower below, with a little waist where the lobes meet
        Q = np.stack([P[..., 0]*wide, P[..., 1], P[..., 2]*wide], -1)
        lobes = .012*np.cos(5*np.arctan2(P[..., 2], P[..., 0]))*np.abs(P[..., 1])
        return ellipsoid(Q, (0, 0, 0), (.84, .76, .78)) + lobes + .2*np.exp(-(r/.2)**2)*(P[..., 1] > 0) + .1*np.exp(-(r/.18)**2)*(P[..., 1] < 0)

    def eaten(P, less=0.0):
        return np.min([np.linalg.norm(P-np.array(o), axis=-1)-(r-less) for o, r in teeth], axis=0)
    lo, hi = (-1, -.95, -.95), (1, .95, .95)
    m.clay(lambda P: np.maximum(apple(P), -eaten(P)), lo, hi, rich("#E0291F"), .016)
    m.clay(lambda P: np.maximum(apple(P)+.032, -eaten(P, .012)), lo, hi, paint("#FFF1C4"), .014)
    # the core, on the floor of the deepest bite
    o, r = np.array(teeth[0][0]), teeth[0][1]-.012
    d = -o/np.linalg.norm(o)
    at = o+d*r
    q = Model(c, .02+at[0], -.08+at[1], at[2], (8+np.degrees(np.arctan2(-d[1], -d[2]))*0, -30, -5), 1)
    heart_line = blob((0, .3), (.2, .2), (.25, -.02), (.14, -.22), (0, -.32), (-.14, -.22), (-.25, -.02), (-.2, .2))
    q.slab(heart_line.difference(heart_line.buffer(-.022)), .03, T("#EAD08E"), z=.005, bevel=.008)
    for s in (-1, 1):
        pocket = moved(rotated(blob((0, .17), (.085, .03), (.06, -.13), (0, -.17), (-.06, -.13), (-.085, .03)), s*9), s*.1, 0)
        q.slab(pocket, .04, T("#DDB765"), z=.006, bevel=.012)
        seed = moved(rotated(blob((0, .12), (.045, .0), (.04, -.07), (0, -.1), (-.04, -.07), (-.045, .0)), s*9), s*.1, -.005)
        q.slab(seed, .07, shiny(T("#5A2C12"), .5), z=.03, bevel=.032)
    m.tube([(0, .46, 0), (.02, .72, .0), (.1, .96, .02)], (.045, .042, .062), paint("#6B4422"))
    m.slab(blob((.08, .72), (.3, .94), (.64, .92), (.46, .7), (.2, .63)), .07, rich("#4FAE3A"), z=.06, bevel=.025)


@drawing("tuba")
def tuba(c):
    m = Gear(c, .02, -.02, 0, (8, 0, -10), .95)
    b = shiny("gold", .5)
    bell = [(.11, -.3), (.14, .05), (.22, .4), (.4, .7), (.62, .86), (.6, .87), (.36, .7), (.18, .4), (.09, .06), (.06, -.2)]
    m.lathe(spline(bell, n=5), b, (.22, .06, 0), bevel=.008)
    m.tube([(x, y, 0) for x, y in spline([(.22, -.2), (.2, -.62), (-.1, -.86), (-.44, -.74), (-.56, -.4), (-.56, .3)], n=10)], list(np.linspace(.11, .075, 51)), b)
    m.tube([(x, y, .1) for x, y in spline([(-.56, .3), (-.5, .54), (-.3, .52), (-.24, .3), (-.24, -.4), (-.08, -.56), (.04, -.36), (.04, .0)], n=8)], .06, b)
    for i in range(3):
        x = -.42+i*.16
        m.rod((x, -.36, .2), (x, .1, .2), .062, shiny("steel", .5))
        m.rod((x, .1, .2), (x, .2, .2), .025, b); m.ball(x, .22, .2, (.055, .03, .055), "white")
    m.tube([(x, y, .16) for x, y in spline([(-.24, .3), (-.3, .56), (-.52, .7), (-.7, .68)], n=8)], .036, b)
    m.rod((-.7, .68, .16), (-.82, .67, .16), .06, shiny("steel", .5), .04)


@drawing("beach-ball")
def beach_ball(c):
    m = Gear(c, 0, 0, 0, (28, 0, -24), 1)
    ks = [rich(k) for k in ("#E5322A", "#FFFFFF", "#F7C22E", "#FFFFFF", "#2F6FDC", "#FFFFFF")]
    ob = m.lathe([(.88*np.sin(t), .88*np.cos(t)) for t in np.linspace(.004, np.pi-.004, 48)], ks, bevel=0, n=144, band=lambda t, y: int(t*6) % 6, smooth=180)
    m.lathe([(.14, .866), (.12, .89), (.01, .895)], "white", bevel=.005)


@drawing("column")
def column(c):
    m = Gear(c, 0, 0, 0, (10, -20, 0), 1)
    k = "cream"
    m.box(0, -.86, 0, 1.0, .14, 1.0, k, .025); m.box(0, .86, 0, 1.06, .14, .96, k, .025)
    m.lathe(spline([(.44, -.79), (.47, -.73), (.42, -.67), (.4, -.63), (.36, -.6)], n=4), k, bevel=.004)
    n = 16
    shaft = [(float(r*(1-.07*abs(np.cos(n/2*t)))*np.cos(t)), float(r*(1-.07*abs(np.cos(n/2*t)))*np.sin(t))) for r in (.35,) for t in np.linspace(0, 2*np.pi, 240, endpoint=False)]
    m.slab(Polygon(shaft), 1.24, k, rot=(90, 0, 0), loc=(0, 0, 0), bevel=.01)
    m.lathe([(.36, .6), (.4, .64), (.4, .68)], k, bevel=.01)
    m.box(0, .73, 0, .9, .11, .72, k, .03)
    for x in (-.42, .42):
        for z in (-.0,):
            m.rod((x, .66, -.36), (x, .66, .36), .15, k, .15)
            s = np.sign(x)
            m.tube([(x+s*r*np.cos(t), .66+r*np.sin(t), .37) for t, r in zip(np.linspace(np.pi/2, np.pi*4.6, 40), np.linspace(.13, .02, 40))], .018, T("#C9A777"))


@drawing("pages-clipped")
def clipped(c):
    draw(c, lambda c: page(c), .14, .02, .84, -.3)
    draw(c, lambda c: page(c), -.12, -.06, .84, .1)
    draw(c, "📎", -.34, .56, .5, .7)


def written(tool):
    def fn(c):
        base(c, lambda c: page(c), .98)
        draw(c, tool, .34, -.32, .8, .7)
    return fn


drawing("page-crayon")(written("🖍️"))
drawing("page-pencil")(written("✏️"))


@drawing("window-sky")
def sky_window(c):
    m = Gear(c, 0, 0, 0, (4, -12, 0), 1)
    pane_ = rbox(-.74, -.76, .74, .78, .01)
    ob = m.slab(pane_, .04, "white", z=-.03, bevel=.005)
    puff = lambda x, y, s: moved(union(ell(-.3, 0, .16), ell(0, .1, .26), ell(.3, .02, .18), rbox(-.42, -.16, .46, .03, .09)), x, y, s)
    m.print(ob, [(pane_, "#5FB4F4"), (rbox(-.8, -.8, .8, -.1, 0), "#8CCBF8"), (union(puff(-.3, .36, .8), puff(.36, -.06, .7), puff(-.36, -.46, .62)), "#FFFFFF")])
    m.slab(union(rbox(-.88, -.9, .88, .92, .05).difference(rbox(-.7, -.72, .7, .74, .02)), rbox(-.05, -.8, .05, .8, 0), rbox(-.8, -.04, .8, .06, 0)), .16, "white", z=.04, bevel=.04)
    m.box(0, -.88, .16, 1.96, .13, .3, "white", .035)


@drawing("eye-chart")
def eye_chart(c):
    m = Gear(c, -.1, .04, 0, (0, -8, 0), .98)
    sheet = rbox(-.62, -.92, .62, .92, .03)
    ob = m.slab(sheet, .06, "white", bevel=.02)
    rows = [("E", .56, .46), ("F P", .12, .27), ("T O Z", -.17, .18), ("L P E D", -.4, .13), ("P E C F D", -.58, .095)]
    m.print(ob, [(text(t, 0, y, h, 1.0, bold=.004), "#2A2F45") for t, y, h in rows] + [(rbox(-.5, -.305, .5, -.285, 0), GREEN), (rbox(-.5, -.72, .5, -.7, 0), RED)])
    for y in (-.92, .92):
        m.rod((-.7, y, .02), (.7, y, .02), .055, paint("#8A5630"), .03)
    draw(c, "🔍", .36, -.34, .74, .8)


def domino(m, a, b, x, y, rot, z=0.0):
    k = Model(m.c if hasattr(m, "c") else m, x, y, z, (0, 0, rot), 1)
    k.slab(rbox(-.3, -.62, .3, .62, .08), .2, "white", bevel=.05)
    k.slab(rbox(-.23, -.012, .23, .012, .01), .02, T("#8E9CC2"), z=.1, bevel=.004)
    spots = {1: [(0, 0)], 2: [(-1, 1), (1, -1)], 3: [(-1, 1), (0, 0), (1, -1)], 4: [(-1, 1), (1, 1), (-1, -1), (1, -1)], 5: [(-1, 1), (1, 1), (0, 0), (-1, -1), (1, -1)], 6: [(-1, 1), (1, 1), (-1, 0), (1, 0), (-1, -1), (1, -1)]}
    for n, cy in ((a, .31), (b, -.31)):
        k.slab(union(*[ell(px*.15, cy+py*.16, .055) for px, py in spots[n]]), .03, T(DARK), z=.1, bevel=.01)


@drawing("dominoes")
def dominoes(c):
    domino(c, 5, 3, -.4, .16, 16)
    domino(c, 6, 4, .4, -.14, -18, .3)


@drawing("hand-of-cards")
def cards_in_hand(c):
    from games.faces import face
    import numpy as np
    for i, (rot, suit) in enumerate(((44, "clubs"), (16, "hearts"), (-12, "diamonds"), (-40, "spades"))):
        k = Model(c, .02, -.5, .2+i*.04, (0, 0, rot), 1)
        w, h, y = .37, .5, .72
        ob = k.slab(rbox(-w, y-h, w, y+h, .05), .03, "white", bevel=.012)
        k.print(ob, [(np.asarray(face(suit, "a", .5)), (-w, y-h, w, y+h))], (-w, y-h, w, y+h))
    c.hand("skin0", dict(index=(-8, 4, 8, 8), middle=(-8, 4, 8, 0), ring=(-8, 4, 8, -8), pinky=(-8, 4, 8, -16), thumb=((-.1, .45, .85), (.45, .75, .4), (.6, .7, -.05), 1.15)), -.02, -.52, 0, (0, 0, 0), .62)


@drawing("wizard-hat")
def wizard(c):
    m = Gear(c, -.08, -.02, 0, (14, 0, 6), .98)
    m.lathe(spline([(.86, -.62), (.88, -.58), (.5, -.52), (.46, -.44)], n=5), paint("#4A3FB8"), bevel=.01)
    m.tube([(x, y, 0) for x, y in spline([(0, -.56), (.0, -.1), (-.04, .3), (.08, .62), (.3, .78)], n=12)], list(np.interp(np.linspace(0, 1, 49), (0, .5, .8, 1), (.5, .27, .14, .02))), paint("#4A3FB8"))
    m.lathe([(.475, -.5), (.505, -.5), (.46, -.34), (.43, -.34)], shiny("gold", .4), bevel=.012)
    for x, y, r, z, s in ((-.16, -.1, 14, .34, .13), (.12, -.2, -10, .4, .1), (.0, .2, 0, .24, .09)):
        m.slab(star(0, 0, s, s*.44, 5, soft=.01), .05, "sun", loc=(x, y, z), rot=(-16, 0, r), bevel=.018)
    draw(c, "🪄", .5, -.3, .62, .9)


@drawing("race-car")
def racer(c):
    draw(c, "🏁", .3, .34, .72, -.4)
    draw(c, "🏎️", -.04, -.26, .92, .4)


@drawing("biplane")
def biplane(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0), .98).pose(("Y", 34), ("X", 20), ("Z", 8))
    red = paint(RED)
    m.turned((-.86, .02, 0), (.62, 0, 0), [(.03, 0), (.1, .06), (.2, .5), (.24, 1.0), (.22, 1.4), (.17, 1.48)], red, bevel=.01)
    for y in (-.2, .34):                                             # the wings, across
        m.box(.2, y, 0, .44, .06, 1.9, "sun", .028)
    for z in (-.7, .7, -.3, .3):
        for x in (.06, .34):
            m.rod((x, -.18, z), (x, .32, z), .02, paint("#8A5630"))
    m.box(-.76, .04, 0, .28, .045, .72, "sun", .02)
    m.slab(poly((-.92, .02), (-.56, .06), (-.72, .4), (-.92, .42), r=.05), .05, red, bevel=.018)
    m.ball(-.1, .25, 0, (.13, .13, .12), paint("#8A5630")); m.ball(-.05, .27, 0, (.1, .06, .13), glass("#BFE4FA", .7))
    m.rod((.62, 0, 0), (.72, 0, 0), .06, shiny("steel", .5), .03)
    m.lathe([(.4, 0), (.4, .008), (.01, .01)], glass("#C9D6F0", .5), (.7, 0, 0), (0, 0, -90), bevel=0)
    for z in (-.24, .24):
        m.rod((.3, -.5, z-.04), (.3, -.5, z+.04), .13, T(DARK)); m.rod((.22, -.2, z*.6), (.3, -.5, z), .024, "steel")


@drawing("raft")
def raft(c):
    m = Gear(c, 0, -.04, 0, (0, 0, 0), 1).pose(("Z", 22), ("X", -52))
    pts = [(.86*np.sign(np.cos(t))*abs(np.cos(t))**.72, .52*np.sign(np.sin(t))*abs(np.sin(t))**.72, 0) for t in np.linspace(0, 2*np.pi, 80, endpoint=False)]
    m.slab(Polygon([p[:2] for p in pts]), .08, paint("#F08A3C"), z=-.1, bevel=.02)
    m.tube(pts, .19, paint("#F2B32A"), True)
    for x in (-.34, .34):
        m.rod((x, -.44, .04), (x, .44, .04), .11, paint("#F08A3C"), .11)
    m.tube([(1.0*x, 1.1*y, .1+.03*np.sin(i*1.2)) for i, (x, y, _) in enumerate(pts)], .02, "white", True)
    for s in (-1, 1):
        m.rod((-.5*s, -.86, .34), (.42*s, .5, .24), .03, paint("#8A5630"))
        m.box(-.57*s, -.98, .35, .2, .3, .04, paint("#8A5630"), .02)


@drawing("sword-shield")
def sword_shield(c):
    draw(c, "🗡️", .06, .06, .98, -.4)
    draw(c, "🛡️", -.1, -.12, .78, .5)


@drawing("flail")
def flail(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0), 1)
    m.rod((-.72, -.84, 0), (.06, .44, 0), .085, paint("#8A5630"), .03)
    for t in (.08, .2, .32):
        a, b = np.array((-.72, -.84, 0)), np.array((.06, .44, 0))
        m.rod(tuple(a+(b-a)*t), tuple(a+(b-a)*(t+.05)), .1, T("#5A3A20"), .02)
    m.rod((-.0, .34, 0), (.1, .51, 0), .11, shiny("steel", .5), .03)
    path = spline([(.1, .54), (.3, .74), (.5, .6), (.54, .3)], n=4)
    for i, (x, y) in enumerate(path[1:-1]):
        d = np.degrees(np.arctan2(*(np.array(path[i+2])-np.array(path[i]))[::-1]))
        m.ring(x, y, .02, .055, .02, shiny("steel", .5), (90*(i % 2), 0, d))
    x, y, r = .54, -.06, .28
    m.ball(x, y, .04, (r, r, r), T("#5A6488"))
    for v in [(np.cos(a)*np.cos(b), np.sin(a)*np.cos(b), np.sin(b)) for b, n in ((0, 8), (.75, 5)) for a in np.arange(n)*2*np.pi/n+b] + [(0, 0, 1)]:
        v = np.array(v); o = np.array((x, y, .04))
        m.turned(tuple(o+v*r*.9), tuple(o+v*r*1.42), [(.07, 0), (.004, .16)], shiny("steel", .5), bevel=.002)


@drawing("dynamite-plunger")
def plunger(c):
    m = Gear(c, .3, -.1, 0, (10, -24, 0), .92)
    m.box(0, -.42, 0, .8, .7, .6, paint("#8A5630"), .05)
    m.box(0, -.06, 0, .88, .08, .68, T("#5A3A20"), .02)
    m.rod((0, -.1, 0), (0, .62, 0), .05, shiny("steel", .5))
    m.rod((-.36, .64, 0), (.36, .64, 0), .075, paint(RED), .05)
    m.ball(-.3, -.02, .12, (.05, .05, .05), shiny("gold", .5)); m.ball(.3, -.02, .12, (.05, .05, .05), shiny("gold", .5))
    c.depth += .3
    g = Gear(c, 0, 0, 0, (0, 0, 0), 1)
    for x, y, z in ((-.76, -.5, 0), (-.5, -.5, 0), (-.63, -.5, .2)):
        g.rod((x, y-.36, z), (x, y+.3, z), .125, paint(RED), .03)
        g.rod((x, y+.29, z), (x, y+.34, z), .05, "cream")
    g.box(-.63, -.5, .12, .56, .12, .46, T(DARK), .06)
    g.tube([(x, y, .2) for x, y in spline([(-.63, -.16), (-.66, .2), (-.3, .3), (-.1, .06), (.06, -.06)], n=8)], .02, "sun")
    c.depth -= .3



PIFMGR = """dos-prompt ☂️ toy-block 📰 apple-bitten 🌩️ tuba beach-ball 💡 column 💵 🖥️ ⌨️ 🗄️ 📅 pages-clipped page-crayon ✏️ page-pencil 🎲 window-sky eye-chart
dominoes hand-of-cards ⚽ 👛 wizard-hat race-car 🛳️ biplane raft 🚦 🐇 📡 ⚔️ sword-shield flail dynamite-plunger""".split()

MORICONS = """dos-prompt dos-letters dos-basic dos-c biplane 🎓 x-office-spreadsheet sf:chart.bar.horizontal.page org.byo.DeviceInfo x-office-document 🧰 accessories-text-editor
🎮 🛠️ dos-basic dos-basic dos-basic x-office-presentation sf:square.grid.2x2.fill 📝 utilities-terminal ⏰ 🖍️ dos-cpp x-office-spreadsheet dos-pascal
application-vnd.sqlite3 application-vnd.sqlite3 application-vnd.sqlite3 📊 🧾 🧮 🔌 ☎️ 📞 🗃️ 📡 🛰️ sf:display.2 📧 network-wired
accessories-text-editor utilities-terminal ⚙️ folder-remote defragment 🗂️ 💰 🧠 x-office-spreadsheet x-office-spreadsheet 📔 x-office-presentation 📨 🧭 network-transmit-receive
search-computer 📋 📈 📊 🗺️ 📅 🗓️ ✒️ 🗄️ 📉 💻 🖋️ accessories-calculator x-office-calendar application-vnd.sqlite3 🎨 accessories-text-editor system-file-manager 💌 📬 📓
x-office-spreadsheet 🕰️ 💼 x-office-document 🪞 🪞 🪞 🪞 🪞 📩 🖌️ network-workgroup org.byo.Viewer 🗃️ 📊 📚 🧰 🎼 📈 📇 📫 ✉️ ♿ user-desktop 🧹 network-server utilities-terminal""".split()

IMAGERES = {3: "folder", 18: "folder-saved-search", 25: "globe-computer", 27: "preferences-desktop", 54: "user-trash-full", 55: "user-trash", 108: "folder-music", 109: "computer",
            112: "folder-documents", 113: "folder-pictures", 115: "folder-favorites", 123: "user-home", 181: "folder-contacts", 183: "folder-desktop", 184: "folder-download",
            185: "folder-bookmark", 186: "folder-games", 189: "folder-videos", 198: "model-gltf-binary"}
# The numbers have gaps, as in Windows: pifmgr.dll has no 10. The list of moricons.dll is the one of Windows 3.1, which later versions number like this, with
# a second telephone program at 36, a plain prompt at 99, one more database at 107 and pages of office programs at the end.
_PIF = {i+(i > 9): v for i, v in enumerate(PIFMGR, 1)}
_MORI = {i+(i > 35)+(i > 97): v for i, v in enumerate(MORICONS, 1)}
_MORI |= {36: "📞", 99: "dos-prompt", 107: "application-vnd.sqlite3", 109: "x-office-document", 110: "x-office-spreadsheet", 111: "application-vnd.sqlite3", 112: "x-office-presentation", 113: "pages-clipped"}
LIBRARIES = {"pifmgr": _PIF, "moricons": dict(sorted(_MORI.items())), "imageres": IMAGERES}
