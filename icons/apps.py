"""Applications of a desktop that the specification has no name for. "name@small" is the plainer picture for 16 to 24 pixels."""
from emojikit.palette import glass, shiny
from emojikit.places import globe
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

def web(c, lon, small, r=.9, tilt=14, hub=64):
    """A spider web around the globe. Its hub lies near the north pole; the rounds sag between the threads that run down from there."""
    globe(c, lon, tilt)
    m = Model(c)
    silk = glass("#F7FAFF", .74)
    a = np.radians(90-hub)
    north = np.array((0, np.cos(a), np.sin(a)))                     # the hub, and two directions across
    e1, e2 = np.array((1., 0, 0)), np.array((0, -np.sin(a), np.cos(a)))
    n = 10 if small else 16
    R0 = r + (.045 if small else .034)

    def at(d, t):
        """d: angle from the hub, t: direction, both in radians."""
        return R0*(np.cos(d)*north + np.sin(d)*(np.cos(t)*e1 + np.sin(t)*e2))
    turns = np.radians(np.arange(n)*360/n + (0 if small else 5))
    w = (.03, .022) if small else (.0145, .0095)

    def thread(pts, wide):
        pts = np.array(pts)
        keep = pts[:, 2] > -.12                                     # what is behind the globe is never seen
        runs = np.split(np.arange(len(pts)), np.where(np.diff(keep.astype(int)) != 0)[0]+1)
        for q in runs:
            if keep[q[0]] and len(q) > 2:
                m.tube([tuple(p) for p in pts[q]], wide, silk).visible_shadow = True
    for t in turns:
        thread([at(d, t) for d in np.linspace(0, np.radians(150), 60)], w[0])
    rounds = (24, 50, 80, 112) if small else (9, 18, 28.5, 40, 53, 67, 82, 98, 115)
    for d in np.radians(rounds):
        for i, t in enumerate(turns):
            step = 2*np.pi/n
            thread([at(d*(1-(.13 if small else .115)*np.sin(np.pi*u)), t+step*u) for u in np.linspace(0, 1, 12)], w[1])
    m.ball(*at(0, 0), (.05 if small else .03), silk)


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
