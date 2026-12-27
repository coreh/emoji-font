"""Applications of a desktop that the specification has no name for. "name@small" is the plainer picture for 16 to 24 pixels."""
from emojikit.palette import glass, shiny, tint
from emojikit.places import cloud, globe, sunny
from . import icon
from .files import BLUE, GOLD, GREEN, GREY, RED, cog
from .kit import *


def both(name):
    def deco(fn):
        icon(name)(lambda c: fn(c, False))
        icon(name+"@small")(lambda c: fn(c, True))
        return fn
    return deco


# ---------------------------------------------------------------- the browser

def web(c, lon, small, r=.9, tilt=14):
    """A spider web thrown over the globe: a few thick threads from a hub that leans to the right, and three rounds that sag between them.
    It ends well above the bottom, so that the globe stays in sight."""
    m = globe(c, lon, tilt, land=.008)                              # flat land, that the web can lie close to it
    silk = "white"
    north = np.array((.15, .77, 0))                                # the hub, and two directions across
    north[2] = np.sqrt(1-north@north)
    e1 = np.cross((0, 1, 0), north); e1 /= np.linalg.norm(e1)
    e2 = np.cross(north, e1)
    n = 7 if small else 9
    R0 = r

    def at(d, t):
        """d: angle from the hub, t: direction, both in radians."""
        return R0*(np.cos(d)*north + np.sin(d)*(np.cos(t)*e1 + np.sin(t)*e2))
    turns = np.radians(np.arange(n)*360/n + (270-16 if small else 270-13))
    w = (.062, .05) if small else (.036, .029)

    def thread(pts, wide):
        pts = np.array(pts)
        keep = pts[:, 2] > -.12                                     # what is behind the globe is never seen
        runs = np.split(np.arange(len(pts)), np.where(np.diff(keep.astype(int)) != 0)[0]+1)
        for q in runs:
            if keep[q[0]] and len(q) > 2:
                m.tube([tuple(p) for p in pts[q]], wide, silk).visible_shadow = True
    for t in turns:
        thread([at(d, t) for d in np.linspace(0, np.radians(106), 48)], w[0])
    for d in np.radians((34, 80) if small else (24, 52, 82)):
        for t in turns:
            thread([at(d*(1-.24*np.sin(np.pi*u)**.8), t+2*np.pi/n*u) for u in np.linspace(0, 1, 16)], w[1])
    m.ball(*at(0, 0), (.08 if small else .05), silk)


for _name, _lon in (("web-browser", 17), ("web-browser-americas", -84), ("web-browser-asia-australia", 118)):
    both(_name)(lambda c, small, lon=_lon: web(c, lon, small))


# ---------------------------------------------------------------- the others

def loupe(c, x=.4, y=-.4, s=.62, z=.9):
    draw(c, "🔍", x, y, s, z)


@both("preferences-desktop-icons")
def icon_browser(c, small):
    for x, y, what in ((-.47, .47, "❤️"), (.47, .47, "🎵"), (-.47, -.47, "⭐"), (.47, -.47, "📷")):
        if small or what != "📷":
            draw(c, what, x, y, .46)
        else:
            draw(c, what, x, y, .46); loupe(c, .42, -.42, .66)


@both("org.byo.Notes")
def notes_app(c, small):
    m = Gear(c, 0, 0, 0, (6, -14, 0), 1)
    m.box(0, -.04, -.1, 1.5, 1.68, .2, "cream", .05)
    top = m.slab(rbox(-.75, -.88, .75, .8, .06), .06, paint("#FFDF5E"), z=.03, bevel=.02)
    rows = [.22, -.12, -.46] if small else list(np.arange(.34, -.75, -.2))
    ink = [rbox(-.52, y-(.055 if small else .028), x, y+(.055 if small else .028), .02) for y, x in zip(rows, (.5, .4, .1) if small else (.5, .34, .52, .44, .12, .0))]
    m.print(top, [(union(*[rbox(-.75, y-.075, .75, y-.065, 0) for y in rows]) if not small else rbox(-.75, .48, .75, .5, 0), "#E8B93A"), (union(*ink), "#8A6A20")], (-.75, -.88, .75, .8))
    m.box(0, .72, .02, 1.56, .3, .28, paint("#E8542E"), .06)
    if not small:
        for x in np.linspace(-.6, .6, 7):
            m.box(x, .72, .165, .05, .13, .02, paint("#FFB79E"), .008)
        curl = m.slab(poly((.42, -.88), (.75, -.88), (.75, -.55), r=.02), .05, paint("#FFF0A8"), z=.075, bevel=.018)


@both("org.byo.Viewer")
def viewer(c, small):
    m = Gear(c, -.04, .1, 0, (4, -12, -5), .98)
    m.slab(rbox(-.9, -.7, .9, .7, .05), .1, "white", bevel=.035)
    x, y = .78, .57
    pic = rbox(-x, -y, x, y, .02)
    ob = m.slab(pic, .03, "white", z=.055, bevel=.008)
    hills = lambda pts: Polygon([*spline(pts), (1, -1), (-1, -1)]).intersection(pic)
    m.print(ob, [(pic, "#7FC8F6"), (rbox(-x, -.2, x, .1, 0), "#B8E4FA"), (ell(-.42, .3, .14), "#FFE066"), (hills([(-1, -.2), (-.45, .12), (-.1, -.14), (.3, .2), (1, -.16)]), "#5F9FD0"),
                 (hills([(-1, -.26), (-.4, -.1), (.2, -.32), (1, -.12)]), "#6CBF63"), (hills([(-1, -.5), (-.2, -.36), (.4, -.46), (1, -.34)]), "#3F9A50")])
    loupe(c, .36, -.36, .8 if small else .7)


@both("org.byo.ConfigEditor")
def config(c, small):
    m = page(c, None if small else [(rbox(-.5, .47, .1, .54, .03), GREY)], amount=.6 if small else .5)
    rows = ((.22, .3, RED), (-.3, -.26, BLUE)) if small else ((.2, .22, RED), (-.1, -.28, BLUE), (-.4, .1, GREEN))
    t = .075 if small else .045
    for y, x, k in rows:
        m.slab(rbox(-.52, y-t, .52, y+t, t*.98), .05, paint("#B9C5E2"), z=.05, bevel=.018)
        m.slab(rbox(-.52, y-t, x, y+t, t*.98), .06, paint(k), z=.055, bevel=.02)
        m.slab(ell(x, y, t*2.3), .12, "white", z=.1, bevel=.045)
    draw(c, "🔧", .42, -.42, .66 if small else .58, .5)


@both("org.byo.DeviceInfo")
def device(c, small):
    m = Gear(c, -.1, .1, 0, (8, -14, 0), .96)
    n = 3 if small else 5
    for i in range(n):
        v = (i-(n-1)/2)*(1.1/n)
        q = .09 if small else .055
        for k in (-1, 1):
            m.box(k*.76, v, 0, .3, q*2, .08, shiny("gold", .5), .02); m.box(v, k*.76, 0, q*2, .3, .08, shiny("gold", .5), .02)
    m.box(0, 0, 0, 1.3, 1.3, .22, paint("#3E9B57"), .06)
    m.box(0, 0, .1, .84, .84, .12, T("#4A5274"), .05)
    if not small:
        m.slab(union(*[stroke(p, .02) for a in (0, 90, 180, 270) for p in [np.array([(x*np.cos(np.radians(a))-y*np.sin(np.radians(a)), x*np.sin(np.radians(a))+y*np.cos(np.radians(a))) for x, y in q]) for q in
               (((.42, .3), (.52, .3), (.6, .42)), ((.42, .1), (.6, .1)), ((.42, -.12), (.52, -.12), (.6, -.22)))]]), .02, paint("#9BE0A4"), z=.115, bevel=.005)
        m.slab(moved(cog(1, 8), -.0, .02, .25), .03, paint("#AEBAD8"), z=.165, bevel=.01)
        m.ball(-.32, .32, .16, (.045, .045, .015), "white")
    loupe(c, .4, -.4, .8 if small else .7)


@both("org.byo.Passwords")
def keys(c, small):
    m = Gear(c, 0, .5, 0, (0, 0, 0), 1)
    a = np.linspace(0, 2*np.pi, 60, endpoint=False)
    m.tube([(.3*np.cos(t), .06+.3*np.sin(t), .02+.1*np.sin(2*t)) for t in a], .055 if small else .042, shiny("steel", .6), True)
    fan = ((-30, "steel", -.12), (30, "gold", .1)) if small else ((-40, shiny("steel", .5), -.16), (0, paint(RED), -.02), (40, shiny("gold", .5), .14))
    from emojikit.gear import key_
    for r, mat, z in fan:
        t = np.radians(r)
        s = .86 if small else .8
        d = .66*s                                                     # the hole in the bow hangs on the ring
        x, y = .27*np.sin(t), .06-.27*np.cos(t)
        key_(m, x + d*np.sin(t), y - d*np.cos(t), z, s, mat, r)


@both("org.byo.CharacterMap")
def characters(c, small):
    tiles = (("Ω", BLUE), ("あ", RED), ("é", GREEN), ("★", GOLD))
    m = Gear(c, 0, 0, 0, (10, -10, 0), 1)
    for (ch, k), (x, y) in zip(tiles, ((-.48, .48), (.48, .48), (-.48, -.48), (.48, -.48))):
        m.slab(rbox(x-.45, y-.45, x+.45, y+.45, .12), .2, "white", bevel=.07)
        if not small:
            m.slab(rbox(x-.37, y-.35, x+.37, y+.39, .08), .05, paint("#F3F6FE"), z=.1, bevel=.02)
        m.slab(text(ch, x, y+(.0 if small else .02), .6 if small else .48, .66 if small else .54, bold=.012), .09, paint(k), z=.13, bevel=.03)


icon("x-office-calendar-blank")(lambda c: calendar(c, blank=True))


@icon("bluetooth")
def rune(c):
    """The two runes in one, which are the sign of Bluetooth: SF Symbols has no name for it."""
    sign(c, stroke([(-.32, .3), (.31, -.29), (0, -.6), (0, .6), (.31, .29), (-.32, -.3)], .14), "blue", shape=rbox(-.62, -.92, .62, .92, .6))


# ---------------------------------------------------------------- more programs

def card(c, x, y, rot, suit, rank, s, z):
    from games.faces import face
    m = Model(c, x, y, z, (0, 0, rot), s)
    w, h = .71, .96
    ob = m.slab(rbox(-w, -h, w, h, .09), .06, "white", bevel=.02)
    m.print(ob, [(np.asarray(face(suit, rank, 1.2)), (-w, -h, w, h))], (-w, -h, w, h))


@both("org.byo.Solitaire")
def solitaire(c, small):
    if small:
        for x, rot, suit, z in ((-.3, 14, "heart", 0), (.26, -10, "spade", .3)):
            m = Model(c, x, 0, z, (0, 0, rot), 1)
            m.slab(rbox(-.58, -.82, .58, .82, .1), .1, "white", bevel=.03)
            from sf.marks import MARKS
            m.slab(moved(MARKS["suit."+suit](), 0, 0, .74), .06, paint(RED if suit == "heart" else "#2A2F45"), z=.07, bevel=.025)
        return
    card(c, -.42, .0, 20, "hearts", "k", .82, 0)
    card(c, .04, .08, 2, "clubs", "q", .82, .2)
    card(c, .46, -.06, -17, "spades", "a", .82, .4)


@both("org.byo.Minefield")
def minefield(c, small):
    from games import DRAWN as PIECES
    m = Gear(c, 0, 0, 0, (10, -10, 0), 1)
    n = 2 if small else 3
    q = .9/n
    for i in range(n):
        for j in range(n):
            x, y = (i-(n-1)/2)*2*q, (j-(n-1)/2)*2*q
            flagged = (i, j) == ((0, 1) if small else (0, 2))
            m.box(x, y, 0, 2*q*.95, 2*q*.95, .2, "lavender" if (i+j) % 2 or small else paint("#C4CEE8"), .05)
            if not small and (i, j) in ((2, 2), (1, 1), (0, 0)):
                k, t = {(2, 2): ("2", GREEN), (1, 1): ("3", RED), (0, 0): ("1", BLUE)}[i, j]
                m.slab(text(k, x, y, .36, .4, bold=.02), .06, paint(t), z=.12, bevel=.02)
    draw(c, PIECES["flag"], *((-.36, .4, .62) if small else (-.52, .56, .5)), .4)
    draw(c, PIECES["mine"], *((.4, -.38, .66) if small else (.5, -.46, .6)), .4)


@both("org.byo.Contacts")
def contacts(c, small):
    m = Gear(c, -.04, 0, 0, (6, -18, 0), 1)
    m.box(.02, 0, -.14, 1.36, 1.68, .24, "white", .03)
    m.slab(rbox(-.74, -.92, .72, .92, .1), .1, paint(BLUE), z=.03, bevel=.035)
    m.box(-.72, 0, -.1, .1, 1.84, .34, paint(BLUE), .045)
    for y, k in zip((.6, .2, -.2, -.6), (RED, GOLD, GREEN, "#8A5CD0")):
        m.box(.78, y, -.14, .18, .3, .1, paint(k), .03)
    k = 1.15 if small else 1
    m.slab(ell(0, .24*k, .23*k), .12, "white", z=.1, bevel=.05)
    m.slab(Polygon([*arc(0, -.48*k, .42*k, .44*k, 180, 0)]).buffer(.03), .12, "white", z=.1, bevel=.05)


@both("org.byo.Reminders")
def reminders(c, small):
    m = page(c, [(rbox(-.6, -.8, -.59, -.79, 0), "#FFFFFF")], amount=.6 if small else .5)
    for i, y in enumerate((.3, -.36) if small else (.34, -.08, -.5)):
        s = 1.35 if small else 1
        done = i < (1 if small else 2)
        m.slab(ell(-.38, y, .15*s), .07, paint(BLUE) if done else "lavender", z=.06, bevel=.028)
        m.slab(moved(CHECK, -.38, y, .17*s), .05, "white", z=.1, bevel=.012) if done else m.slab(ell(-.38, y, .1*s), .03, "white", z=.095, bevel=.01)
        m.slab(rbox(-.08, y-.05*s, .5 if i != 1 else .34, y+.05*s, .048*s), .04, paint(GREY if done else "#7383AE"), z=.045, bevel=.015)


@both("org.byo.Screenshot")
def screenshot(c, small):
    draw(c, lambda c: monitor(c), 0, .04, .8)
    m = Model(c, 0, .1, .9)
    k, w = (.86, .2) if small else (.92, .12)
    m.slab(union(*[rotated(stroke([(k-.36, k), (k, k), (k, k-.36)], w), a) for a in range(0, 360, 90)]), .14, paint("#F08A3C"), bevel=.05)
    if not small:
        draw(c, "📷", .44, -.44, .62, 1.2)


@both("org.byo.AudioRecorder")
def recorder(c, small):
    draw(c, "🎤" if small else "🎙️", 0 if small else -.2, .02, .96)
    m = Model(c, .52, -.5, .9, (-5, 8, 0), .52 if small else .44)
    m.slab(ell(0, 0, .92), .3, "white", bevel=.1); m.slab(ell(0, 0, .56), .2, paint(RED), z=.14, bevel=.08)


@both("org.byo.Agents")
def agents(c, small):
    """A little robot that talks out of a terminal."""
    draw(c, lambda c: window(c, [(rbox(-.84, -.7, .84, .44, .001), "#1C2338"), (union(stroke([(-.62, .22), (-.42, .06), (-.62, -.1)], .1), rbox(-.3, -.14, .02, -.05, .02)), "#6FE0B0"),
                                 *([] if small else [(rbox(-.62, -.36, .1, -.29, .03), "#7D8BB8"), (rbox(-.62, -.52, -.12, -.45, .03), "#7D8BB8")])], bar="#7383AE"), -.08, .12, .9)
    draw(c, "🤖", .4, -.36, .66 if small else .6, .9)


def pane_(c, x, y, s, bar, z, small, w=.92, h=.78):
    m = Gear(c, x, y, z, (0, 0, 0), s)
    m.slab(rbox(-w, -h, w, h, .1), .14, "lavender", bevel=.045)
    ob = m.slab(rbox(-w+.07, -h+.07, w-.07, h-.07, .05), .04, "white", z=.07, bevel=.012)
    g = [(rbox(-w+.07, h-.38, w-.07, h-.07, .001), bar)]
    if not small:
        g += [(rbox(-w+.22, y_-.045, x_, y_+.045, .04), "#BCC7E2") for y_, x_ in ((.12, w-.3), (-.12, w-.5), (-.36, w-.36))]
    m.print(ob, g)


@both("org.byo.AllWindows")
def all_windows(c, small):
    for (x, y), k in zip(((-.49, .44), (.49, .44), (-.49, -.44), (.49, -.44)), (BLUE, "#F08A3C", GREEN, "#8A5CD0")):
        pane_(c, x, y, .5, k, 0, small)


@both("org.byo.ShowDesktop")
def show_desktop(c, small):
    """The windows have moved out of the way."""
    draw(c, lambda c: monitor(c), 0, 0, .96)
    m = Model(c, 0, .16, .9)
    for a in ((45, 225) if small else (45, 135, 225, 315)):
        m.slab(rotated(arrow([(.2 if small else .26, 0), (.44 if small else .42, 0)], .14 if small else .1, .4 if small else .28, .26 if small else .19), a), .1, "white", bevel=.035)


@both("org.byo.Mail")
def mail_app(c, small):
    draw(c, mail)


@both("org.byo.Mail-heart")
def mail_heart(c, small):
    draw(c, lambda c: mail(c, "red"))


@both("org.byo.Mail-unread")
def mail_unread(c, small):
    """The same with a number, for when there is new mail."""
    draw(c, mail, -.04, .0, .98)
    m = Model(c, .56, .46, .9, (-5, 8, 0), .46 if small else .38)
    m.slab(ell(0, 0, .9), .32, paint("#F08A3C"), bevel=.11)
    if not small:
        m.slab(text("1", 0, 0, 1.0, bold=.03), .1, "white", z=.17, bevel=.035)


@both("org.byo.Maps")
def maps(c, small):
    draw(c, "🗺️", 0, -.12, .98)
    m = Gear(c, .14, .2, .9, (0, -14, 0), .86 if small else .72)
    pin = Polygon([*arc(0, .3, .5, .5, 208, -28), (0, -.78)]).buffer(.02).difference(ell(0, .3, .2))
    m.slab(pin, .3, paint(RED), bevel=.1)
    m.slab(ell(0, .3, .21), .16, "white", bevel=.05)


@both("org.byo.Clipboard")
def clipboard(c, small):
    draw(c, "📋", -.12, .04, .96)
    m = Gear(c, .42, -.36, .8, (0, 0, -8), .52 if not small else .58)
    m.slab(rbox(-.66, -.82, .66, .82, .08), .14, "white", bevel=.045)
    m.slab(union(*[rbox(-.42, y-t, x, y+t, t*.9) for y, x, t in (((.3, .42, .09), (-.12, .2, .09)) if small else ((.48, .42, .055), (.2, .42, .055), (-.08, .42, .055), (-.36, .1, .055)))]), .05, paint(BLUE), z=.08, bevel=.018)


@both("org.byo.Torrents")
def torrents(c, small):
    m = Model(c, 0, 0, 0, (-8, 12, 0), 1)
    w, hw = (.36, .94) if small else (.32, .84)
    down, up = (arrow(p, w, hw, .46) for p in ([(-.44, .8), (-.44, -.3)], [(.44, -.8), (.44, .3)]))
    m.slab(down, .3, paint(BLUE), bevel=.09)
    m.slab(up, .3, paint("#F08A3C"), bevel=.09)


@both("org.byo.VideoEditor")
def video_editor(c, small):
    m = Gear(c, -.06, .12, 0, (0, 0, 8), 1)
    m.slab(rbox(-.92, -.56, .92, .56, .05), .1, T("#3A4262"), bevel=.03)
    n = 5 if small else 9
    m.slab(union(*[rbox(x-.62/n, y-.075, x+.62/n, y+.075, .025) for x in np.linspace(-.8, .8, n) for y in (-.43, .43)]), .03, "white", z=.05, bevel=.008)
    for x, sky, land in ((-.45, "#7FC8F6", "#5DB45A"), (.45, "#FFC46B", "#C8643C")):
        pic = rbox(x-.4, -.3, x+.4, .3, .03)
        ob = m.slab(pic, .03, "white", z=.05, bevel=.008)
        m.print(ob, [(pic, sky), (ell(x+.17, .12, .08), "#FFF2A8"), (Polygon([*arc(x-.1, -.44, .52, .36, 160, 10), (x+.6, -.6), (x-.6, -.6)]).intersection(pic), land)])
    draw(c, "✂️", .36, -.36, .74 if small else .66, .7)


@both("org.byo.ColorPicker")
def color_picker(c, small):
    """Crayons in a row, some more worn than others."""
    from crayons import crayon
    row = ((-.56, 0, RED, .0), (0, 3, GOLD, .25), (.56, 1, BLUE, .5)) if small else ((-.7, 2, RED, 0), (-.35, 0, "#F08A3C", .1), (0, 5, GOLD, .2), (.35, 1, GREEN, .3), (.7, 3, BLUE, .4))
    for x, stage, k, z in row:
        c.depth += z
        with c.at(x, 0, 1.02 if small else 1.0):
            crayon(c, stage, pigment=k, wide=1.55 if small else 1.0)
        c.depth -= z


@both("org.byo.ColorMeter")
def color_meter(c, small):
    """Pixels of the screen seen large through a lens, and a dropper on the one in the middle."""
    from sf.world import pipette
    m = Gear(c, -.14, -.14, 0, (-4, 6, 0), 1)
    n, R0 = (3, .7) if small else (5, .72)
    # The colours go round; the one in the middle is that of what the dropper holds.
    rows = ("yYg", "obG", "rvt") if small else ("yyYgg", "oyYgG", "oRbGt", "RpPtT", "ppPvT")
    paints = {"y": "#FFD84A", "o": "#FF9F3C", "r": "#F0503C", "R": "#F0503C", "p": "#F48AC0", "P": "#A66BE8", "v": "#7C5BDC", "Y": "#C5DD4F", "b": "#3F9BE8",
              "g": "#62C465", "G": "#3C9E4E", "t": "#2FB5A8", "T": "#3565D8"}
    s = 2*R0/n
    lens = ell(0, 0, R0+.02)
    face = m.slab(lens, .1, "white", bevel=.02)
    cells = [(rbox((i-n/2)*s, (n/2-j-1)*s, (i-n/2+1)*s, (n/2-j)*s, 0).intersection(lens), paints[k]) for j, row in enumerate(rows) for i, k in enumerate(row)]
    m.print(face, cells, (-R0-.02, -R0-.02, R0+.02, R0+.02))
    h, w = s/2, .05 if small else .035
    m.slab(rbox(-h-w, -h-w, h+w, h+w, .03).difference(rbox(-h, -h, h, h, .01)), .06, "white", z=.06, bevel=.015)
    m.ring(0, 0, .06, R0+.07, .12 if small else .1, paint("#4A5478"), (90, 0, 0))
    c.depth += .6
    with c.at(.44, .44, .72 if small else .66):
        pipette(c, .5, fine=True)
    c.depth -= .6


@both("org.byo.Launcher")
def launcher(c, small):
    """Every application at once: nine shapes like sweets in a tray."""
    m = Model(c, 0, 0, 0, (-7, 9, 0), 1)
    R0, rim = .92, .12
    tray = rbox(-R0, -R0, R0, R0, .3)
    m.slab(tray, .2, paint("#EEF3FC"), bevel=.05)
    m.slab(tray.difference(tray.buffer(-rim)), .22, paint(BLUE), z=.12, bevel=.06)
    d, r = (.5, .2) if small else (.5, .185)
    square, disc = rbox(-r, -r, r, r, .07), ell(0, 0, r*1.06)
    if small:
        shapes = [square]*9
    else:
        shapes = [square, disc, star(0, -.01, r*1.32, r*.72, soft=.02), heart(0, 0, r*1.1), square, poly((-r*1.12, -r), (r*1.12, -r), (0, r*1.1), r=.05),
                  disc, poly((0, -r*1.3), (r*1.3, 0), (0, r*1.3), (-r*1.3, 0), r=.05), square]
    colours = (RED, "#F08A3C", GOLD, "#F06BA8", GREEN, "#2FB5C8", BLUE, "#8E62E0", "#4A5478")
    for i, (g, k) in enumerate(zip(shapes, colours)):
        m.slab(moved(g, (i % 3-1)*d, (1-i//3)*d), .16, shiny(k), z=.17, bevel=.06)


@both("org.byo.Weather")
def weather(c, small):
    """The sun behind a cloud. No degrees, as they would never be right."""
    sunny(c, .3, .3, -.7, .7, rays=8 if small else 10, turn=0 if small else 9)
    if not small:
        cloud(c, -.5, .0, -.35, .5, tint("#B9D2F4"))
    cloud(c, -.02, -.36, .2, .98)


# ---------------------------------------------------------------- disks and other computers

def disk_case(c, x=0, y=0, s=1.0, small=False):
    """The case of a hard disk from above, open."""
    m = Gear(c, x, y, 0, (-8, -14, 0), s)
    m.slab(rbox(-.76, -.94, .76, .94, .12), .24, "steel", bevel=.05)
    if not small:
        for i in (-1, 1):
            for j in (-1, 1):
                m.slab(ell(i*.64, j*.82, .055), .04, T("#5A648C"), z=.13, bevel=.012)
    return m


@both("org.byo.DiskUtility")
def disk_utility(c, small):
    m = disk_case(c, -.14, .02, .98, small)
    m.slab(ell(0, .2, .62), .05, T("#5A648C"), z=.12, bevel=.015)
    m.slab(ell(0, .2, .57), .06, T("#B4C1E0"), z=.15, bevel=.02)
    m.slab(ell(0, .2, .2), .06, paint(BLUE), z=.19, bevel=.02)
    m.slab(ell(0, .2, .07), .06, "white", z=.22, bevel=.02)
    m.slab(poly((-.4, -.74), (-.6, -.6), (-.2, -.02), (-.12, -.06), r=.02), .06, "white", z=.22, bevel=.02)
    m.slab(ell(-.48, -.66, .15), .12, paint(RED if small else "#7383AE"), z=.2, bevel=.04)
    draw(c, "🪛", .36, -.3, .84 if small else .78, .8)


@both("org.byo.DiskUsage")
def disk_usage(c, small):
    """What fills a disk, as blocks of its size."""
    m = Gear(c, 0, 0, 0, (-8, -14, 0), 1)
    m.slab(rbox(-.94, -.86, .94, .86, .14), .22, "steel", bevel=.05)
    m.slab(rbox(-.82, -.74, .82, .74, .06), .04, T("#4A5478"), z=.11, bevel=.012)
    blocks = [(-.8, -.72, .02, .72, BLUE, .2), (.02, .06, .8, .72, "#F08A3C", .16), (.02, -.72, .46, .06, GREEN, .13), (.46, -.72, .8, .06, "#8E62E0", .1)] if small else \
             [(-.8, -.16, .06, .72, BLUE, .24), (-.8, -.72, -.3, -.16, "#2FB5C8", .16), (-.3, -.72, .06, -.16, GREEN, .13), (.06, .16, .8, .72, "#F08A3C", .2),
              (.06, -.3, .48, .16, GOLD, .14), (.48, -.08, .8, .16, RED, .1), (.48, -.3, .8, -.08, "#F06BA8", .08), (.06, -.72, .42, -.3, "#8E62E0", .11), (.42, -.72, .8, -.3, GREY, .07)]
    g = .03 if small else .022
    for x0, y0, x1, y1, k, h in blocks:
        m.slab(rbox(x0+g, y0+g, x1-g, y1-g, .035), h, paint(k), z=.13+h/2, bevel=.03)


@both("org.byo.Machines")
def machines(c, small):
    """A computer in a computer."""
    draw(c, lambda c: monitor(c, [(rbox(-.8, -.52, .8, .52, .001), "#24304F")]), 0, 0, 1)
    draw(c, lambda c: monitor(c), .02, .21, .56 if small else .5, .5)


def pointer(c, x, y, s, z=1.0):
    m = Model(c, x, y, z, (-6, 10, 0), s)
    g = poly((-.42, .72), (-.42, -.5), (-.14, -.26), (.04, -.7), (.26, -.6), (.08, -.18), (.46, -.16), r=.02)
    m.slab(g.buffer(.08), .16, paint("#3A4262"), bevel=.05)
    m.slab(g, .1, "white", z=.09, bevel=.035)


@both("org.byo.RemoteDesktop")
def remote_desktop(c, small):
    """The screen of a computer elsewhere, and the hand of who is here."""
    draw(c, lambda c: monitor(c), 0, -.16, .84)
    m = Model(c, 0, .62, -.2)
    w = .12 if small else .08
    m.slab(union(*[stroke(arc(0, -.12, r, r, 38, 142), w) for r in ((.32, .56) if small else (.24, .42, .6))]), .12, paint("#F08A3C"), bevel=.035)
    pointer(c, .4, -.4, .62 if small else .54)


@both("org.byo.RemoteApps")
def remote_apps(c, small):
    """A program's window in front of the computer that runs it."""
    from .desktop import server
    draw(c, lambda c: server(c), -.28, .1, .88)
    k = [(rbox(-.84, -.7, .84, .44, .001), "#EAF1FD")]
    with c.at(.24, -.3, .7 if small else .66):
        c.depth += .9
        m = window(c, k, bar="#4A86E8")
        for g, x, col in ((star(0, 0, .3, .16, soft=.02), -.46, GOLD), (ell(0, 0, .22), .04, RED), (rbox(-.2, -.2, .2, .2, .06), .5, GREEN)) if not small else ((ell(0, 0, .3), -.38, RED), (rbox(-.28, -.28, .28, .28, .06), .38, GREEN)):
            m.slab(moved(g, x, -.14), .14, shiny(col), z=.14, bevel=.05)
        c.depth -= .9


@both("org.byo.Rules")
def rules(c, small):
    """A wall, and a shield that knows who may pass."""
    from sf import SHIELD
    m = Gear(c, 0, .06, 0, (-6, -16, 0), 1)
    W, H, rows = .92, .72, 3 if small else 5
    m.slab(rbox(-W+.02, -H+.02, W-.02, H-.02, .03), .26, T("#E9DCCB"), bevel=.03)
    h, b = 2*H/rows, .92 if small else .62
    for j in range(rows):
        for i in range(-3, 4):
            x = i*b + (b/2 if j % 2 else 0)
            g = rbox(max(x-b/2, -W)+.02, -H+j*h+.02, min(x+b/2, W)-.02, -H+(j+1)*h-.02, .03) if min(x+b/2, W)-max(x-b/2, -W) > .1 else None
            if g is not None:
                m.slab(g, .34, paint(("#D9593F", "#C94A34", "#E26B4C")[(i*2+j) % 3]), bevel=.035)
    m = Model(c, .36, -.34, .7, (-6, 10, 0), .66 if small else .6)
    m.slab(SHIELD, .24, "white", bevel=.08)
    m.slab(SHIELD.buffer(-.13), .1, paint(BLUE), z=.12, bevel=.035)
    m.slab(moved(CHECK, 0, .02, .56), .1, "white", z=.18, bevel=.035)


@both("org.byo.Containers")
def containers(c, small):
    """Freight containers, one on the other."""
    for x, y, z, k, dark in ((-.02, -.4, 0, "#3F7FE8", "#2D62C4"), (.06, .36, 0, "#F08A3C", "#CF6A22")):
        m = Gear(c, x, y, z, (16, -32, 0), .92)
        w, h, d = 1.62, .72, .86
        m.box(0, 0, 0, w, h, d, paint(k), .03)
        n = 5 if small else 10
        for i in range(n):                                          # corrugated sides
            m.box(-w/2+.12+(i+.5)*(w-.24)/n, 0, d/2+.01, (w-.24)/n*.5, h-.2, .05, paint(dark), .015)
        for y_ in (-1, 1):
            m.box(0, y_*(h/2-.045), d/2+.015, w+.02, .09, .06, paint(k), .02)
            for x_ in (-1, 1):
                m.box(x_*(w/2-.05), y_*(h/2-.05), d/2+.02, .13, .13, .08, "steel", .02)
        s = 1                                                       # the doors at the end that is seen
        m.box(s*(w/2+.01), 0, 0, .03, h-.14, .03, paint(dark), .006)
        for z_ in ((-.2, .2) if small else (-.29, -.11, .11, .29)):
            m.rod((s*(w/2+.035), -h/2+.06, z_), (s*(w/2+.035), h/2-.06, z_), .022, "white")


@both("org.byo.Shelf")
def shelf(c, small):
    """Things that wait above a shelf until they are fetched."""
    m = Gear(c, 0, -.62, 0, (18, -14, 0), 1)
    wood = T("#C98F52")
    m.box(0, 0, 0, 1.86, .15, .72, wood, .04)
    for x in (-.6, .6):
        m.slab(Polygon([(-.0, .0), (.42, .0), (0, -.34)]).buffer(.03), .12, "steel", loc=(x, -.1, -.2), rot=(0, -90, 0), bevel=.03)
    for what, x, y, s in ((("🖼️", -.42, .24, .5), ("🎵", .46, .2, .5)) if small else (("🖼️", -.52, .06, .42), ("📄", .06, .3, .46), ("🎵", .6, .0, .38))):
        draw(c, what, x, y, s, .2)


# ---------------------------------------------------------------- help, words, sound and pictures

@both("org.byo.Feedback")
def feedback(c, small):
    """Something to say, and a pencil to write it down."""
    m = Model(c, -.08, .1, 0, (-6, 10, 0), 1)
    bubble = union(rbox(-.86, -.5, .86, .78, .3), poly((-.56, -.3), (-.02, -.4), (-.62, -.92), r=.05))
    m.slab(bubble, .26, paint(BLUE), bevel=.08)
    m.slab(moved(BANG, -.3, .15, .82 if small else .72), .12, "white", z=.16, bevel=.04)
    draw(c, "✏️", .5, -.42, .72 if small else .66, .9)


@both("org.byo.Help")
def help_app(c, small):
    draw(c, "🛟", 0, 0, 1)
    m = Model(c, 0, 0, .1, (-6, 10, 0), 1)
    m.slab(ell(0, 0, .47 if small else .43), .2, paint(BLUE), bevel=.06)
    m.slab(text("?", 0, 0, .66 if small else .56, bold=.02 if small else 0), .1, "white", z=.14, bevel=.03)


@both("org.byo.Dictionary")
def dictionary_app(c, small):
    from .desktop import dictionary
    if not small:
        return dictionary(c)
    m = Gear(c, -.03, 0, 0, (12, -30, 0), 1)
    book(m, "red", marks=[(text("A", .03, 0, .86, bold=.03), "#FFFFFF")])


@both("org.byo.Mixer")
def mixer(c, small):
    """Faders of a mixing desk, one colour each."""
    m = Gear(c, 0, 0, 0, (-8, -14, 0), 1)
    m.slab(rbox(-.92, -.84, .92, .84, .16), .22, paint("#4A5478"), bevel=.06)
    rows = ((-.52, .3, RED), (0, -.3, GOLD), (.52, .08, GREEN)) if small else ((-.63, .22, RED), (-.21, -.32, GOLD), (.21, .4, GREEN), (.63, -.06, "#6AA5FF"))
    w, hw, hh = (.075, .21, .15) if small else (.045, .16, .11)
    for x, y, k in rows:
        m.slab(rbox(x-w, -.64, x+w, .64, w*.98), .05, "#1E2438", z=.11, bevel=.01)
        if not small:
            for i, t in enumerate(np.linspace(-.6, .6, 7)):
                for s in (-1, 1):
                    m.slab(rbox(x+s*.13-.035, t-.011, x+s*.13+.035, t+.011, .01), .012, paint("#8F9BC4"), z=.115, bevel=.003)
        m.slab(rbox(x-hw, y-hh, x+hw, y+hh, .05), .2, paint(k), z=.2, bevel=.05)
        m.slab(rbox(x-hw+.03, y-.022, x+hw-.03, y+.022, .015), .03, "white", z=.31, bevel=.008)


@both("org.byo.Paint")
def paint_app(c, small):
    """The palette, and a brush that has just been in the blue."""
    from emojikit.wardrobe import paintbrush
    draw(c, "🎨", -.06, -.04, 1.02)
    paintbrush(c, .42, -.34, .95, (0, 0, 40), 1.0 if small else .92, paint(BLUE))


@both("org.byo.Photos")
def photos(c, small):
    """Prints on a pile: the sea in front, others below."""
    def print_(m, back):
        m.slab(rbox(-.72, -.78, .72, .72, .05), .07, "white", bevel=.025)
        pic = rbox(-.6, -.48, .6, .6, .02)
        ob = m.slab(pic, .02, "white", z=.04, bevel=.005)
        hills = lambda *p: Polygon([*spline(list(p)), (1, -1), (-1, -1)]).intersection(pic)
        m.print(ob, [(pic, back)] if back else
                [(pic, "#7FC8F6"), (rbox(-.6, -.2, .6, .16, 0), "#BFE7FB"), (ell(.26, .32, .16 if small else .13), "#FFE066"), (rbox(-.6, -.48, .6, -.06, 0), "#2F86D8"),
                 (hills((-1, .3), (-.5, .22), (-.14, -.06), (.02, -.2), (.2, -.6)), "#5FB45C"), (hills((-1, -.3), (-.3, -.28), (.2, -.42), (1, -.4)), "#FFE0A0")])
    for x, y, z, turn, back in ((.12, .08, 0, -15, "#F7A6C4"), (-.1, .08, .14, 10, "#FFC46B"), (0, -.06, .28, -3, None)):
        if small and back == "#FFC46B":
            continue
        print_(Gear(c, x, y, z, (0, -8, turn), 1), back)


@both("org.byo.Stocks")
def stocks(c, small):
    """A course on a dark board, on its way up."""
    m = Gear(c, 0, 0, 0, (-6, -12, 0), 1)
    m.slab(rbox(-.94, -.84, .94, .84, .16), .2, "steel", bevel=.05)
    board = rbox(-.82, -.72, .82, .72, .07)
    ob = m.slab(board, .04, "white", z=.1, bevel=.01)
    line = [(-.7, -.36), (-.34, .02), (-.1, -.2), (.3, .3)] if small else [(-.72, -.4), (-.5, -.12), (-.34, -.26), (-.1, .1), (.08, -.06), (.36, .28)]
    grid = [] if small else [(union(*[rbox(-.82, y-.007, .82, y+.007, 0) for y in (-.42, -.14, .14, .42)], *[rbox(x-.007, -.72, x+.007, .72, 0) for x in (-.55, -.27, 0, .27, .55)]).intersection(board), "#34406A")]
    m.print(ob, [(board, "#1F2847"), (Polygon([*line, (.62, .56), (.62, -.72), (line[0][0], -.72)]).intersection(board), "#1F4B4C"), *grid], (-.82, -.72, .82, .72))
    w = .15 if small else .1
    m.slab(stroke(line+[(.5, .46)], w), .1, paint("#3CCB5A"), z=.15, bevel=.03)
    (x0, y0), k = (.5, .46), .3 if small else .24
    tip = moved(rotated(poly((k, 0), (-k*.55, k*.95), (-k*.55, -k*.95), r=.02), 48), x0, y0)
    m.slab(tip, .11, paint("#3CCB5A"), z=.16, bevel=.03)
