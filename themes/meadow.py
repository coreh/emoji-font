"""Meadow: a glossy, rounded desktop theme in the spirit of the early 2000s. All parts are drawn here; nothing is taken from another system."""
from .kit import Art, dk, lt, mix

SCHEMES = {
    "blue": dict(frame="#1C5FE0", idle="#8DA5E0", bar="#2A62DC", start="#3F9E3C", menu="#4A86E6", tray="#1AA0EA", face="#EEEBE1", select="#2F6AC8", link="#0B45C4", edge="#24538A", side="#6F93E0",
                 panel="#D5E1F8", panel_text="#24489C", close="#DE4A28"),
    "olive": dict(frame="#90A064", idle="#C5CDA8", bar="#98A66C", start="#CE7434", menu="#9CAC74", tray="#B0BC8A", face="#EEEBE0", select="#6C7D42", link="#4C661C", edge="#5A6A3C", side="#A3B07E",
                  panel="#EEF1DE", panel_text="#4E5C2C", close="#D2603A"),
    "silver": dict(frame="#A4A7C2", idle="#CFD0DE", bar="#A9ACC6", start="#58A658", menu="#A6AAC4", tray="#BFC2D6", face="#E6E6EC", select="#6A6E94", link="#3C4270", edge="#5C607E", side="#AEB2CA",
                   panel="#EEEFF6", panel_text="#3C4060", close="#D9573A"),
}
HOT, HOT2 = "#F6A92C", "#FFD98A"                          # what lies below the pointer
TICK = "#27A027"
FADES = {"sidebox-header-normal", "sidebox-header-primary"}   # run from one colour to another from left to right, also when stretched
PARTS = {}                                                # name -> (width, height, slice, drawing)


def part(name, w, h, cut, states=("",)):
    def deco(fn):
        for s in states:
            PARTS[f"{name}-{s}" if s else name] = (w, h, cut, lambda a, p, s=s: fn(a, p, s))
        return fn
    return deco


def colors(p):
    return {"window-background": p["face"], "field-background": "#FFFFFF", "text": "#101418", "text-disabled": "#A3A196", "selection": p["select"], "selection-text": "#FFFFFF",
            "link": p["link"], "title-text-active": "#FFFFFF", "title-text-inactive": lt(p["idle"], .75), "title-text-shadow": dk(p["frame"], .55), "border": p["edge"],
            "tooltip": "#FFFFE4", "tooltip-text": "#101418", "sidebar-top": lt(p["side"], .12), "sidebar-bottom": p["side"], "panel": p["panel"], "panel-text": p["panel_text"],
            "start-menu-right": lt(p["menu"], .72), "start-menu-right-text": dk(p["frame"], .5), "taskbar-text": "#FFFFFF", "desktop": mix(p["frame"], "#3A6EA5", .5)}


# ---------------------------------------------------------------- 1 windows

def gloss(c, dim=0.0):
    """The bands of a title bar, top to bottom."""
    c = lt(c, dim)
    return ((0, dk(c, .22)), (.035, lt(c, .58)), (.10, lt(c, .34)), (.2, lt(c, .05)), (.34, dk(c, .1)), (.6, lt(c, .02)), (.84, lt(c, .18)), (.93, lt(c, .08)), (.965, dk(c, .14)), (1, dk(c, .3)))


def frame(top, side, r):
    def draw(a, p, s):
        c = p["frame"] if s == "active" else p["idle"]
        body = a.rr(0, 0, a.w, a.h, (r, r, 0, 0))
        a.put(body, c)
        a.put(a.rr(0, 0, side, a.h, (r, 0, 0, 0)), a.across(0, side, dk(c, .3), lt(c, .16), c, dk(c, .08)))
        a.put(a.rr(a.w-side, 0, a.w, a.h, (0, r, 0, 0)), a.across(a.w-side, a.w, dk(c, .02), c, dk(c, .16), dk(c, .42)))
        a.put(a.poly((0, a.h), (side, a.h-side), (a.w-side, a.h-side), (a.w, a.h)), a.down(a.h-side, a.h, dk(c, .02), c, dk(c, .16), dk(c, .42)))
        a.put(a.rr(0, 0, a.w, top, (r, r, 0, 0)), a.down(0, top, *gloss(c)))
        a.put(a.ring(0, 0, a.w, a.h+r, (r, r, 0, 0), 1)*(a.Y < top), dk(c, .34), .55)
        a.cut(a.rr(side, top, a.w-side, a.h-side))
    return draw


part("window", 40, 60, (30, 8, 4, 8), ("active", "inactive"))(frame(30, 4, 8))
part("dialog", 40, 56, (26, 6, 3, 6), ("active", "inactive"))(frame(26, 3, 6))


# ---------------------------------------------------------------- 2 the buttons of windows

def signs(a, what, col, op=1.0, dx=0, dy=0):
    def put(m): a.put(m, col, op)
    R = lambda x0, y0, x1, y1: a.rr(x0+dx, y0+dy, x1+dx, y1+dy)
    if what == "minimize":
        put(R(5, 13, 12, 16))
    if what == "maximize":
        put(R(5, 5, 16, 16)-R(6, 8, 15, 15))
    if what == "restore":
        back, front = R(8, 4, 17, 13)-R(9, 6, 16, 12), R(4, 8, 13, 17)-R(5, 11, 12, 16)
        put(back*(1-R(3, 7, 14, 18))); put(front)
    if what == "close":
        put(((a.line([(6+dx, 6+dy), (15+dx, 15+dy)], 2.5) + a.line([(15+dx, 6+dy), (6+dx, 15+dy)], 2.5)) > 0).astype(float))
    if what == "help":
        put(((a.line([(7.2+dx, 7.6+dy), (8+dx, 6+dy), (10.5+dx, 5.2+dy), (13+dx, 6.2+dy), (13.4+dx, 8+dy), (12+dx, 9.8+dy), (10.5+dx, 11+dy), (10.5+dx, 12.3+dy)], 2.1)
              + a.disc(10.5+dx, 15.3+dy, 1.4)) > 0).astype(float))


def caption(what):
    @part(what, 21, 21, (0, 0, 0, 0), ("normal", "hover", "pressed", "inactive"))
    def draw(a, p, s):
        c = p["close"] if what == "close" else p["frame"]
        if s == "inactive":
            c = mix(c, p["idle"], .62 if what == "close" else .8)
        if s == "hover":
            c = lt(c, .2)
        if s == "pressed":
            c = dk(c, .28)
        a.put(a.rr(0, 0, 21, 21, 4), "#FFFFFF", .55 if s == "inactive" else .95)
        a.put(a.rr(1, 1, 20, 20, 3), a.slant(lt(c, .42), lt(c, .08), c, dk(c, .16)) if s != "pressed" else a.slant(dk(c, .2), c, lt(c, .1)))
        if s != "pressed":
            a.put(a.rr(1, 1, 20, 20, 3)*a.glow(6, 4, 13, 10), "#FFFFFF", .5)
            a.put(a.ring(1, 1, 20, 20, 3, 1)*(a.X+a.Y > 21), dk(c, .3), .45)
        signs(a, what, dk(c, .5), .4, .6, .7)
        signs(a, what, "#FFFFFF", .7 if s == "inactive" else .8 if s == "pressed" else 1)


for _w in ("minimize", "maximize", "restore", "close", "help"):
    caption(_w)


# ---------------------------------------------------------------- 3 buttons and boxes

def shell(a, p, s, r=3, box=None):
    """The body all small controls share."""
    x0, y0, x1, y1 = box or (0, 0, a.w, a.h)
    if s == "disabled":
        a.put(a.rr(x0, y0, x1, y1, r), "#CBC8BA"); a.put(a.rr(x0+1, y0+1, x1-1, y1-1, r-1), "#F5F3EC")
        return
    a.put(a.rr(x0, y0, x1, y1, r), p["edge"])
    inner = a.rr(x0+1, y0+1, x1-1, y1-1, r-1)
    if s == "pressed":
        a.put(inner, a.down(y0, y1, "#CFCCC0", "#E2DFD4", "#E9E7DE", "#F3F1EA"))
        return
    a.put(inner, a.down(y0, y1, (0, "#FFFFFF"), (.5, "#F8F7F3"), (.82, "#EEECE4"), (1, "#D6D1C2")))
    if s in ("hover", "default"):
        ring = a.ring(x0+1, y0+1, x1-1, y1-1, r-1, 2)
        a.put(ring, a.down(y0, y1, HOT2, HOT, "#E8901A") if s == "hover" else a.down(y0, y1, lt(p["select"], .72), lt(p["select"], .5), lt(p["select"], .22)))


part("button", 24, 23, (5, 5, 5, 5), ("normal", "hover", "default", "pressed", "disabled"))(lambda a, p, s: shell(a, p, s))


@part("focus", 12, 12, (3, 3, 3, 3))
def focus(a, p, s):
    a.put(a.ring(0, 0, 12, 12, 2, 1), dk(p["select"], .1), .55)


BOXES = [f"{v}-{s}" for v in ("off", "on", "mixed") for s in ("normal", "hover", "pressed", "disabled")]


def box_or_round(round_):
    def draw(a, p, s):
        value, state = s.split("-")
        shape = (lambda i: a.disc(6.5, 6.5, 6.5-i)) if round_ else (lambda i: a.rr(i, i, 13-i, 13-i, 1 if i == 0 else 0))
        off = state == "disabled"
        a.put(shape(0), "#CBC8BA" if off else p["edge"])
        a.put(shape(1), "#FBFAF6" if off else a.slant("#B9B7AC", "#DAD8CF", "#F0EFE9") if state == "pressed" else a.slant("#D9D8D1", "#F4F3EF", "#FFFFFF"))
        if state == "hover":
            a.put(shape(1)-shape(3), a.slant(HOT2, HOT, "#EE9A20"))
        k = "#C6C3B6" if off else TICK
        if value == "on" and round_:
            a.put(a.disc(6.5, 6.5, 2.9), k)
            if not off: a.put(a.disc(5.8, 5.7, 1.3), "#FFFFFF", .55)
        elif value == "on":
            a.put(a.line([(3.4, 6.3), (5.5, 8.6), (9.7, 3.9)], 2.1), k)
        elif value == "mixed" and round_:
            a.put(a.rr(3.5, 5.5, 9.5, 7.5, 1), k)
        elif value == "mixed":
            a.put(a.rr(3, 3, 10, 10), k if off else a.slant(lt(k, .4), k), 1)
    return draw


part("checkbox", 13, 13, (0, 0, 0, 0), BOXES)(box_or_round(False))
part("radio", 13, 13, (0, 0, 0, 0), BOXES)(box_or_round(True))


# ---------------------------------------------------------------- 4 the taskbar

def band(a, c, y0=0, y1=None):
    return a.down(y0, y1 or a.h, (0, dk(c, .16)), (.04, lt(c, .42)), (.12, lt(c, .2)), (.24, c), (.7, dk(c, .04)), (.9, dk(c, .1)), (1, dk(c, .34)))


@part("taskbar", 16, 30, (0, 0, 0, 0))
def taskbar(a, p, s):
    a.put(a.rr(0, 0, 16, 30), band(a, p["bar"]))


@part("start", 60, 30, (0, 18, 0, 6), ("normal", "hover", "pressed"))
def start(a, p, s):
    c = p["start"]
    c = lt(c, .1) if s == "hover" else dk(c, .2) if s == "pressed" else c
    r = (0, 13, 13, 0)
    a.put(a.rr(0, 0, 58.6, 30, r), dk(c, .45), .55)                                              # shade on the bar
    a.put(a.rr(0, 0, 57, 30, r), a.down(0, 30, (0, dk(c, .1)), (.06, lt(c, .5)), (.16, lt(c, .18)), (.36, c), (.72, dk(c, .06)), (.9, dk(c, .2)), (1, dk(c, .42))))
    a.put(a.rr(0, 0, 57, 30, r)*a.across(43, 57, "#000000", "#FFFFFF")[..., 0], dk(c, .4), .4)
    if s != "pressed":
        a.put(a.rr(3, 2, 52, 11, (3, 9, 9, 3)), "#FFFFFF", .16)


@part("task", 32, 24, (4, 5, 4, 5), ("normal", "hover", "pressed", "flashing"))
def task(a, p, s):
    c = {"normal": lt(p["bar"], .2), "hover": lt(p["bar"], .36), "pressed": dk(p["bar"], .24), "flashing": "#F08A24"}[s]
    a.put(a.rr(0, 0, 32, 24, 4), dk(p["bar"], .42), .8)
    a.put(a.rr(1, 1, 31, 23, 3), a.down(0, 24, dk(c, .22), c, lt(c, .06)) if s == "pressed" else a.down(0, 24, (0, lt(c, .5)), (.14, lt(c, .16)), (.5, c), (1, dk(c, .1))))


@part("tray", 24, 30, (0, 4, 0, 6))
def tray(a, p, s):
    a.put(a.rr(0, 0, 24, 30), band(a, p["tray"]))
    a.put(a.rr(0, 0, 1, 30), dk(p["bar"], .5), .8); a.put(a.rr(1, 1, 2, 29), "#FFFFFF", .35)


# ---------------------------------------------------------------- 5 the other controls

RIM = "#A9B4BC"


@part("tab", 28, 21, (5, 5, 3, 5), ("active", "normal", "hover"))
def tab(a, p, s):
    y = 0 if s == "active" else 2
    k = RIM
    a.put(a.rr(0, y, 28, 21, (3, 3, 0, 0)), k)
    a.put(a.rr(1, y+1, 27, 21, (2, 2, 0, 0)), "#FCFCFA" if s == "active" else a.down(y, 21, "#FFFFFF", "#F4F3EE", "#E6E4DA"))
    if s != "normal":
        a.put(a.rr(0, y, 28, y+3, (3, 3, 0, 0)), a.down(y, y+3, "#E08A1C", HOT, HOT2))
    if s != "active":
        a.put(a.rr(0, 20, 28, 21), k)


@part("tab-page", 16, 16, (2, 2, 2, 2))
def tab_page(a, p, s):
    a.put(a.rr(0, 0, 16, 16), RIM); a.put(a.rr(1, 1, 15, 15), "#FCFCFA")


@part("group", 16, 16, (5, 5, 5, 5))
def group(a, p, s):
    a.put(a.ring(0, 0, 16, 16, 4, 1), "#D2D0BE")


@part("field", 16, 16, (2, 2, 2, 2), ("normal", "disabled"))
def field(a, p, s):
    a.put(a.rr(0, 0, 16, 16), mix(p["select"], "#B8C4D0", .55) if s == "normal" else "#CBC8BA"); a.put(a.rr(1, 1, 15, 15), "#FFFFFF" if s == "normal" else "#F5F3EC")


@part("progress", 20, 16, (4, 4, 4, 4))
def progress(a, p, s):
    a.put(a.rr(0, 0, 20, 16, 3), "#76766E"); a.put(a.rr(1, 1, 19, 15, 2), a.down(1, 15, "#CFCFC8", "#F8F8F5", "#FFFFFF"))


@part("progress-block", 8, 10, (0, 0, 0, 0))
def block(a, p, s):
    k = "#35C235" if p is not SCHEMES["silver"] else "#46B84A"
    a.put(a.rr(0, 0, 8, 10), a.down(0, 10, lt(k, .72), lt(k, .3), k, lt(k, .22), lt(k, .66)))


SC = ("normal", "hover", "pressed", "disabled")


def grip_colors(p, s):
    c = mix(p["side"], "#B9CCFB", .72) if p is SCHEMES["blue"] else lt(p["side"], .35)
    return {"normal": c, "hover": lt(c, .38), "pressed": dk(c, .16), "disabled": "#ECEAE2"}[s]


def small(a, p, s, upright=None):
    """A square button of a scroll bar and the like; upright: a thumb, which may be stretched along its length."""
    c = grip_colors(p, s)
    a.put(a.rr(0, 0, a.w, a.h, 3), "#FFFFFF")
    a.put(a.rr(1, 1, a.w-1, a.h-1, 2), dk(c, .16) if s != "disabled" else "#DAD7CB")
    blend = {None: a.slant, True: lambda *k: a.across(2, a.w-2, *k), False: lambda *k: a.down(2, a.h-2, *k)}[upright]
    a.put(a.rr(2, 2, a.w-2, a.h-2, 1.4), blend(lt(c, .5), lt(c, .1), c, dk(c, .03)) if s != "pressed" else blend(dk(c, .06), c, lt(c, .12)))


def chevron(a, d, cx, cy, col, r=3.2, w=2):
    pts = {"up": [(-r, r/2), (0, -r/2), (r, r/2)], "down": [(-r, -r/2), (0, r/2), (r, -r/2)], "left": [(r/2, -r), (-r/2, 0), (r/2, r)], "right": [(-r/2, -r), (r/2, 0), (-r/2, r)]}[d]
    a.put(a.line([(cx+x, cy+y) for x, y in pts], w), col)


def ink(p, s): return "#C4C1B4" if s == "disabled" else dk(p["frame"], .4)


for _d in ("up", "down", "left", "right"):
    @part(f"scroll-{_d}", 17, 17, (0, 0, 0, 0), SC)
    def scroll_button(a, p, s, d=_d):
        small(a, p, s); chevron(a, d, 8.5, 8.5, ink(p, s))


part("scroll-thumb-vertical", 17, 24, (4, 0, 4, 0), SC[:3])(lambda a, p, s: small(a, p, s, True))
part("scroll-thumb-horizontal", 24, 17, (0, 4, 0, 4), SC[:3])(lambda a, p, s: small(a, p, s, False))


@part("scroll-grip-vertical", 7, 8, (0, 0, 0, 0))
def grip_v(a, p, s):
    c = grip_colors(p, "normal")
    for i in range(4):
        a.put(a.rr(0, 2*i, 6, 2*i+1), lt(c, .7)); a.put(a.rr(1, 2*i+1, 7, 2*i+2), dk(c, .28))


@part("scroll-grip-horizontal", 8, 7, (0, 0, 0, 0))
def grip_h(a, p, s):
    c = grip_colors(p, "normal")
    for i in range(4):
        a.put(a.rr(2*i, 0, 2*i+1, 6), lt(c, .7)); a.put(a.rr(2*i+1, 1, 2*i+2, 7), dk(c, .28))


part("scroll-track-vertical", 17, 8, (0, 0, 0, 0))(lambda a, p, s: a.put(a.rr(0, 0, 17, 8), a.across(0, 17, "#E9E8E2", "#F6F5F1", "#FCFCFA")))
part("scroll-track-horizontal", 8, 17, (0, 0, 0, 0))(lambda a, p, s: a.put(a.rr(0, 0, 8, 17), a.down(0, 17, "#E9E8E2", "#F6F5F1", "#FCFCFA")))


@part("dropdown", 17, 19, (0, 0, 0, 0), SC)
def dropdown(a, p, s):
    small(a, p, s); chevron(a, "down", 8.5, 9.8, ink(p, s))


for _d in ("up", "down"):
    @part(f"spin-{_d}", 16, 10, (0, 0, 0, 0), SC)
    def spin(a, p, s, d=_d):
        small(a, p, s)
        y = 5
        a.put(a.poly((8, y-1.8), (11, y+1.5), (5, y+1.5)) if d == "up" else a.poly((5, y-1.5), (11, y-1.5), (8, y+1.8)), ink(p, s))


@part("slider-track", 12, 4, (0, 2, 0, 2))
def slider_track(a, p, s):
    a.put(a.rr(0, 0, 12, 4, 1.5), "#A6A498"); a.put(a.rr(1, 1, 11, 4, .8), "#F2F1EA")


@part("slider-thumb", 11, 21, (0, 0, 0, 0), SC)
def slider_thumb(a, p, s):
    def shape(i):
        return ((a.rr(i, i, 11-i, 15.6, (2, 2, 0, 0)) + a.poly((i, 15.4), (11-i, 15.4), (5.5, 21-1.4*i))) > 0).astype(float)
    off = s == "disabled"
    a.put(shape(0), "#CBC8BA" if off else mix(p["edge"], "#8896A4", .5))
    a.put(shape(1), "#F5F3EC" if off else a.across(0, 11, "#FFFFFF", "#F4F3EE", "#D9D6CA") if s != "pressed" else a.across(0, 11, "#DAD8CE", "#EFEEE8"))
    if not off:
        k = HOT if s in ("hover", "pressed") else TICK
        a.put(shape(1)*(a.Y < 4), a.down(1, 4, lt(k, .5), k)); a.put(shape(1)*(a.Y > 15), a.down(15, 20, lt(k, .3), k))


@part("header", 20, 20, (5, 3, 5, 2), ("normal", "hover", "pressed"))
def header(a, p, s):
    a.put(a.rr(0, 0, 20, 20), "#FAF9F5" if s == "hover" else "#DEDCCF" if s == "pressed" else "#EFEDE2")
    if s != "pressed":
        a.put(a.rr(0, 17, 20, 20), a.down(17, 20, HOT2, HOT, "#E08A1C") if s == "hover" else a.down(17, 20, "#E4E1D3", "#D6D2C2", "#C8C4B2"))
    a.put(a.rr(18, 4, 19, 15), "#C8C4B2"); a.put(a.rr(19, 4, 20, 15), "#FFFFFF")


@part("toolbar", 8, 32, (0, 0, 0, 0))
def toolbar(a, p, s):
    a.put(a.rr(0, 0, 8, 32), a.down(0, 32, (0, lt(p["face"], .5)), (.6, p["face"]), (.95, dk(p["face"], .04)), (1, dk(p["face"], .16))))


@part("toolbutton", 24, 24, (4, 4, 4, 4), ("hover", "pressed"))
def toolbutton(a, p, s):
    a.put(a.rr(0, 0, 24, 24, 3), "#CFCCBE" if s == "hover" else "#A9A698")
    a.put(a.rr(1, 1, 23, 23, 2), a.down(0, 24, "#FFFFFF", "#F6F5F0", "#E6E3D8") if s == "hover" else a.down(0, 24, "#D9D6CA", "#E8E6DD"))


part("menu", 12, 12, (3, 3, 3, 3))(lambda a, p, s: a.put(a.rr(0, 0, 12, 12), "#ACA899").put(a.rr(1, 1, 11, 11), "#FFFFFF"))
part("menu-highlight", 12, 18, (0, 0, 0, 0))(lambda a, p, s: a.put(a.rr(0, 0, 12, 18), a.down(0, 18, lt(p["select"], .12), p["select"])))
part("tooltip", 12, 12, (3, 3, 3, 3))(lambda a, p, s: a.put(a.rr(0, 0, 12, 12, 2), "#3A3C40").put(a.rr(1, 1, 11, 11, 1), "#FFFFE4"))


# ---------------------------------------------------------------- 6 the start menu and folder windows

@part("start-menu-header", 40, 62, (12, 12, 8, 12))
def menu_header(a, p, s):
    c = p["menu"]
    a.put(a.rr(0, 0, 40, 62, (8, 8, 0, 0)), dk(c, .5))
    a.put(a.rr(1, 1, 39, 62, (7, 7, 0, 0)), a.down(0, 62, (0, lt(c, .5)), (.06, lt(c, .22)), (.2, c), (.6, dk(c, .06)), (.92, lt(c, .12)), (1, lt(c, .2))))
    a.put(a.rr(1, 60, 39, 62), a.down(60, 62, "#F7B45A", "#EE9426"))


@part("start-menu-left", 16, 16, (0, 1, 0, 1))
def menu_left(a, p, s):
    a.put(a.rr(0, 0, 16, 16), "#FFFFFF"); a.put(a.rr(0, 0, 1, 16), dk(p["menu"], .5))


@part("start-menu-right", 16, 16, (0, 1, 0, 1))
def menu_right(a, p, s):
    a.put(a.rr(0, 0, 16, 16), lt(p["menu"], .72)); a.put(a.rr(0, 0, 1, 16), lt(p["menu"], .42)); a.put(a.rr(15, 0, 16, 16), dk(p["menu"], .5))


@part("start-menu-footer", 24, 40, (4, 4, 4, 4))
def menu_footer(a, p, s):
    c = p["menu"]
    a.put(a.rr(0, 0, 24, 40), dk(c, .5))
    a.put(a.rr(1, 0, 23, 39), a.down(0, 40, (0, dk(c, .1)), (.05, lt(c, .3)), (.2, c), (.8, dk(c, .08)), (1, dk(c, .2))))


@part("sidebox-header", 30, 25, (5, 5, 1, 5), ("normal", "primary"))
def sidebox_header(a, p, s):
    d = dk(p["frame"], .16)
    a.put(a.rr(0, 0, 30, 25, (4, 4, 0, 0)), a.across(0, 30, "#FFFFFF", lt(p["panel"], .35), p["panel"]) if s == "normal" else a.across(0, 30, dk(d, .1), d, lt(d, .16)))


@part("sidebox-body", 16, 16, (1, 1, 1, 1))
def sidebox_body(a, p, s):
    a.put(a.rr(0, 0, 16, 16), "#FFFFFF"); a.put(a.rr(1, 0, 15, 15), p["panel"])


@part("sidebox-toggle", 19, 19, (0, 0, 0, 0), ("open", "closed", "open-hover", "closed-hover"))
def toggle(a, p, s):
    k = p["panel_text"]
    a.put(a.disc(9.5, 10, 8.4), dk(k, .3), .22)
    a.put(a.disc(9.5, 9.5, 8.4), mix(k, "#FFFFFF", .55)); a.put(a.disc(9.5, 9.5, 7.5), "#FFFFFF")
    for y in (7.4, 11.4):
        chevron(a, "up" if s.startswith("open") else "down", 9.5, y, lt(k, .35) if s.endswith("hover") else k, 2.8, 1.6)
