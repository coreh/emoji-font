"""Applications, categories, devices, emblems, documents and places."""
from . import DRAWN, FRAMES, icon
from .kit import *


# ---------------------------------------------------------------- spinner

for _i in range(FRAMES):
    @icon(f"process-working-{_i}")
    def spinner(c, i=_i):
        m = Model(c)
        for j in range(8):
            a, k = R(90 - j*45), ((j - i) % 8)/7
            m.ball(.68*math.cos(a), .68*math.sin(a), 0, .12+.1*k, tint(["#D5DDF2", "#C3D0EF", "#AEC2EC", "#97B3E8", "#7FA3E5", "#6592E2", "#4A82E0", "#2F6FDC"][round(k*7)]))


# ---------------------------------------------------------------- applications

@icon("accessories-calculator")
def calculator(c):
    m = Gear(c, 0, 0, 0, (10, -18, 3), 1)
    m.slab(rbox(-.66, -.92, .66, .92, .12), .26, "indigo", bevel=.07)
    ob = m.slab(rbox(-.52, .42, .52, .78, .04), .04, T("#CFE6C8"), z=.13, bevel=.012)
    m.print(ob, [(text("1984", .14, .6, .22, .66), INK)])
    for j in range(4):
        for i in range(4):
            mat = "orange" if i == 3 else "white"
            m.box(-.4+i*.267, .22-j*.3, .15, .2, .22, .1, "red" if (i, j) == (0, 0) else mat, .035)

@icon("accessories-dictionary")
def dictionary(c):
    m = Gear(c, -.03, 0, 0, (12, -30, 0), 1)
    book(m, "red", marks=[(rbox(-.42, -.66, .48, .66, .04).difference(rbox(-.37, -.61, .43, .61, .03)), "#FFD98A"), (text("A", .03, .24, .5), "#FFFFFF"), (text("Z", .03, -.3, .5), "#FFFFFF")])

@icon("preferences-desktop-font")
def fonts(c):
    m = Model(c, 0, 0, 0, (-8, 12, 0))
    m.slab(text("A", -.36, .06, 1.44), .26, paint("royal"), bevel=.06)
    m.slab(text("a", .56, -.24, .84), .26, paint("orange"), z=.06, bevel=.06)

NIGHT = [(rbox(-.8, -.5, .8, .5, .01), "#1E2658"), (union(*[ell(x, y, r) for x, y, r in ((-.52, .24, .022), (-.24, -.26, .018), (.52, .3, .02), (.42, -.24, .024), (-.6, -.2, .016), (.02, .36, .016))]), "#FFFFFF"),
         (ell(0, .02, .27).difference(ell(.14, .1, .23)), "#FFE27A")]
LAND = [(rbox(-.8, -.5, .8, .5, .01), "#8CCBF8"), (ell(.42, .22, .12), "#FFE066"), (union(ell(-.4, -.62, .62, .5)), "#6CBF63"), (ell(.42, -.68, .76, .46), "#4FA55A")]
PULSE = [(rbox(-.8, -.5, .8, .5, .01), "#14361F"), (union(*[rbox(x-.004, -.5, x+.004, .5, .001) for x in np.arange(-.6, .7, .2)], *[rbox(-.8, y-.004, .8, y+.004, .001) for y in (-.3, -.1, .1, .3)]), "#24573A"),
         (stroke([(-.78, -.1), (-.4, -.1), (-.28, .1), (-.12, -.36), (.08, .36), (.24, -.1), (.42, -.1), (.52, .04), (.78, .04)], .055), "#7CF08A")]

icon("preferences-desktop-screensaver")(lambda c: monitor(c, NIGHT))
icon("utilities-system-monitor")(lambda c: monitor(c, PULSE))
icon("user-desktop")(lambda c: monitor(c, [*LAND, (rbox(-.8, -.5, .8, -.38, .001), "#2F5FC0"), (rbox(-.74, -.48, -.5, -.4, .02), "#FFFFFF"),
                                           *[(rbox(-.68, y, -.52, y+.14, .02), "#FFFFFF") for y in (.26, .02)]]))
icon("video-display")(lambda c: monitor(c))

@icon("utilities-terminal")
def terminal(c):
    window(c, [(stroke([(-.62, .22), (-.36, .02), (-.62, -.18)], .11), "#7CF08A"), (rbox(-.24, -.24, .2, -.13, .03), "#FFFFFF")], "#23263A", "#5A648C")

@icon("system-software-install")
def install(c):
    base(c, "📦"); badge(c, DOWN)

@icon("system-software-update", "software-update-available")
def update(c):
    base(c, "📦"); badge(c, moved(spin_arrows(), 0, 0, 1.12), "blue")

@icon("software-update-urgent")
def urgent(c):
    base(c, "📦"); badge(c, BANG, "red")

@icon("applications-development")
def development(c):
    angle = stroke([(-.4, .16), (-.62, -.12), (-.4, -.4)], .1)
    window(c, [(angle, "#2F6FDC"), (affinity.scale(angle, -1, 1, origin=(0, 0)), "#2F6FDC"), (stroke([(.12, .2), (-.12, -.44)], .1), "#EC4632")])


# ---------------------------------------------------------------- devices

@icon("audio-card")
def loudspeaker_box(c):
    m = Gear(c, 0, 0, 0, (8, -22, 0), 1)
    m.box(0, 0, 0, 1.24, 1.84, .8, T("#A8623A"), .06)
    m.box(0, 0, .39, 1.08, 1.68, .06, T(DARK), .03)
    for y, r in ((-.32, .44), (.5, .24)):
        m.lathe([(r, 0), (r, .05), (r*.88, .07), (r*.8, .03), (r*.36, -.06), (.01, -.06)], "steel", (0, y, .42), (90, 0, 0), bevel=.01)
        m.ball(0, y, .4, r*.34, T(DARK))

@icon("camera-web")
def webcam(c):
    """MSN's webcam: an eye on a round foot."""
    m = Gear(c, 0, 0, 0, (10, -14, 0), 1)
    m.lathe([(.6, -.94), (.62, -.88), (.5, -.8), (.16, -.72), (.12, -.5)], "lavender", bevel=.02)
    m.ball(0, .2, 0, .74, "lavender")
    m.lathe([(.5, 0), (.52, .1), (.44, .14), (.4, .06), (.01, .06)], "steel", (0, .2, .56), (90, 0, 0), bevel=.015)
    m.ball(0, .2, .6, (.4, .4, .14), T("#27407E"))
    m.ball(0, .2, .68, (.18, .18, .08), "dark")
    m.ball(-.13, .33, .735, (.07, .07, .02), "#FFFFFF")
    m.ball(.46, .62, .5, .05, "green")

icon("drive-harddisk")(lambda c: drive(c, .0))

@icon("drive-optical")
def optical(c):
    drive(c, -.42, "steel", True)
    draw(c, "💿", .08, .3, .62, -.2)

@icon("drive-removable-media")
def usb_stick(c):
    m = Gear(c, 0, 0, 0, (0, -16, -42), 1)
    m.box(0, .72, 0, .42, .46, .16, "steel", .02)
    for x in (-.1, .1):
        m.box(x, .8, .08, .09, .1, .02, T(DARK), .004)
    m.box(0, -.18, 0, .64, 1.4, .3, "blue", .1)
    m.box(0, .46, .0, .66, .1, .32, "steel", .03)
    m.ball(0, .24, .15, .05, "green")
    m.slab(rbox(-.2, -.66, .2, .04, .05), .03, "white", z=.15, bevel=.01)

@icon("input-tablet")
def tablet(c):
    m = Gear(c, 0, 0, 0, (-34, 0, 0), 1).pose(("Z", 14), ("X", -34))
    m.slab(rbox(-.94, -.72, .94, .72, .1), .12, T(DARK), bevel=.04)
    ob = m.slab(rbox(-.68, -.56, .8, .56, .03), .03, "steel", z=.06, bevel=.01)
    m.print(ob, [(stroke(spline([(-.5, -.2), (-.2, .24), (.06, -.16), (.3, .12)]), .07), "#2F6FDC")])
    for y in (.34, .1, -.14):
        m.box(-.81, y, .07, .12, .16, .04, "lavender", .02)
    p = Gear(c, .42, .34, .7, (0, 0, -34), .62)
    p.lathe([(.004, -.96), (.05, -.82), (.13, -.6), (.14, .8), (.1, .92), (.01, .94)], T("#3A3F58"), bevel=.01)
    p.box(0, -.2, .13, .08, .34, .05, "steel", .02)

@icon("media-flash")
def memory_card(c):
    m = Gear(c, 0, 0, 0, (6, -18, 4), 1)
    m.slab(poly((-.66, .9), (.34, .9), (.66, .58), (.66, -.9), (-.66, -.9), r=.05), .14, "blue", bevel=.04)
    for i in range(6):
        m.box(-.5+i*.16, .66, .075, .1, .3, .02, "gold", .008)
    ob = m.slab(rbox(-.52, -.76, .52, .36, .05), .03, "white", z=.07, bevel=.01)
    m.print(ob, [(rbox(-.52, .1, .52, .36, .001), "#EC4632"), (text("64", 0, -.32, .5, .8), INK)])

@icon("modem")
def modem(c):
    m = Gear(c, 0, -.3, 0, (20, -20, 0), .98)
    m.box(0, 0, 0, 1.8, .44, 1.0, "lavender", .08)
    for i, k in enumerate(("green", "green", "sun", "red")):
        m.ball(-.6+i*.24, 0, .5, .06, k)
    m.box(.52, 0, .5, .4, .1, .03, T(DARK), .01)
    for x in (-.7, .7):
        m.rod((x, .2, -.4), (x*1.05, 1.12, -.4), .05, T(DARK), .04)
        m.ball(x*1.05, 1.12, -.4, .07, T(DARK))

@icon("multimedia-player")
def player(c):
    m = Gear(c, 0, 0, 0, (8, -18, 0), 1)
    m.slab(rbox(-.94, -.6, .94, .6, .2), .3, "purple", bevel=.09)
    ob = m.slab(rbox(-.76, -.14, .76, .46, .05), .04, T("#2A2E52"), z=.15, bevel=.012)
    m.print(ob, [(union(ell(-.55, .02, .08, .06), ell(-.29, .08, .08, .06), rbox(-.505, .02, -.47, .33, .005), rbox(-.245, .08, -.21, .37, .005), poly((-.505, .24), (-.21, .3), (-.21, .38), (-.505, .32))), "#FFE066"),
                 *[(rbox(x-.045, -.04, x+.045, h, .02), k) for x, h, k in ((.04, .14, "#7CF08A"), (.18, .3, "#7CF08A"), (.32, .2, "#7CF08A"), (.46, .36, "#FFD24A"), (.6, .1, "#7CF08A"))]])
    for x, g in ((-.44, poly((.07, .08), (.07, -.08), (-.08, 0), r=.01)), (0, poly((-.07, .1), (-.07, -.1), (.1, 0), r=.01)), (.44, poly((-.07, .08), (-.07, -.08), (.08, 0), r=.01))):
        r = .2 if x == 0 else .15
        m.lathe([(r, 0), (r, .05), (r*.8, .07), (.01, .07)], "white", (x, -.37, .15), (90, 0, 0), bevel=.012)
        m.slab(g, .03, paint("purple"), loc=(x, -.37, .225), bevel=.008)
    m.rod((.62, .56, 0), (.62, .74, 0), .08, "steel")

@icon("network-wired")
def ethernet(c):
    m = Gear(c, 0, 0, 0, (14, -24, 24), 1)
    m.box(0, .2, 0, .84, .96, .6, glass("#CFE0F6", .55), .05)
    m.box(0, .1, 0, .7, .7, .46, "white", .05)
    for i in range(6):
        m.box(-.27+i*.108, .5, .28, .06, .34, .05, "gold", .01)
    m.box(0, -.36, 0, .66, .4, .5, "blue", .08)
    m.tube(spline([(0, -.5, 0), (0, -.8, 0), (.1, -1.0, 0), (.4, -1.1, 0)]), .16, "blue")
    m.box(0, .24, -.34, .24, .7, .06, "white", .02)

@icon("pda")
def pda(c):
    m = Gear(c, -.1, 0, 0, (6, -18, 3), 1)
    m.slab(rbox(-.6, -.92, .6, .92, .12), .2, "steel", bevel=.06)
    ob = m.slab(rbox(-.48, -.36, .48, .76, .03), .03, T("#CFE6C8"), z=.1, bevel=.01)
    m.print(ob, [(rbox(-.48, .6, .48, .76, .001), "#3D62A8"), *[(rbox(x-.1, y-.1, x+.1, y+.1, .03), k) for x, y, k in ((-.28, .36, "#EC4632"), (0, .36, "#F2B01C"), (.28, .36, "#4FA55A"),
                 (-.28, .04, "#5558B4"), (0, .04, "#78A8E2"), (.28, .04, "#A678DC"))]])
    for x in (-.36, -.14, .14, .36):
        m.ball(x, -.62, .1, (.085, .085, .04), "blue")
    p = Gear(c, .66, -.04, .5, (0, 0, -14), .8)
    p.lathe([(.004, -.96), (.04, -.84), (.075, -.76), (.08, .8), (.05, .86), (.01, .87)], T(DARK), bevel=.01)

@icon("scanner")
def scanner(c):
    m = Gear(c, 0, -.14, 0, (26, -22, 0), .96)
    m.box(0, -.2, 0, 1.8, .3, 1.3, "lavender", .07)
    ob = m.slab(rbox(-.76, -.5, .76, .5, .02), .03, "water", loc=(0, -.04, 0), rot=(-90, 0, 0), bevel=.01)
    m.print(ob, [(rbox(-.2, -.5, .0, .5, .01), "#FFFFFF")])
    m.box(0, .42, -.5, 1.8, .12, 1.3, "lavender", .05, (52, 0, 0))
    for x in (.5, .66):
        m.ball(x, -.2, .65, .05, "green" if x < .6 else "sun")


# ---------------------------------------------------------------- emblems

@icon("emblem-shared")
def shared(c):
    m = Model(c, 0, 0, 0, (-8, 12, 0))
    p = ((-.56, 0, 0), (.5, .56, 0), (.5, -.56, 0))
    for q in p[1:]:
        m.tube([p[0], q], .1, "steel")
    for q in p:
        m.ball(*q, .32, paint("blue"))

icon("emblem-downloads")(lambda c: into_tray(c, False))
icon("accessories-character-map")(lambda c: draw(c, "🔣"))
icon("preferences-desktop-accessibility")(lambda c: draw(c, "♿"))
icon("network-wireless", "preferences-system-network")(lambda c: draw(c, "🛜"))

icon("emblem-symbolic-link")(lambda c: sign(c, moved(arrow([(-.5, -.56), *arc(.06, -.5, .56, .6, 175, 90), (.12, .1)], .28, .84, .5), 0, .04), "white", "blue"))


# ---------------------------------------------------------------- documents

W, HH = .68, .9

def frame_lines(n=3, y0=-.3):
    return stripes(-.5, y0, .5, n, .17, .06, color="#98A4C6")

@icon("application-x-executable")
def program(c):
    draw(c, lambda c: window(c), -.06, .06, .94); draw(c, "⚙️", .46, -.42, .56, .7)

icon("text-x-generic", "emblem-documents")(page)
icon("folder")(shut_folder)
icon("folder-open", "document-open")(open_folder)

@icon("font-x-generic")
def font_file(c):
    page(c, [(text("Aa", -.02, .06, .62, 1.0), "#2F6FDC"), *frame_lines(2, -.42)])

@icon("text-html")
def web_page(c):
    base(c, page); draw(c, "🌐", .46, -.44, .5, .8)

@icon("text-x-generic-template")
def template(c):
    dash = [rbox(x, y-.018, x+.09, y+.018, .01) for y in (.5, -.66) for x in np.arange(-.5, .46, .15)] + [rbox(x-.018, y, x+.018, y+.09, .01) for x in (-.5, .5) for y in np.arange(-.62, .44, .15)]
    base(c, lambda c: page(c, [(union(*dash), "#5F92E0"), (union(rbox(-.36, .22, .1, .3, .03), rbox(-.36, .0, .36, .06, .02), rbox(-.36, -.16, .36, -.1, .02)), "#C6D2EC")]))
    m = Model(c, .44, -.5, .6, (0, 10, 0), .5)
    m.slab(poly((-.9, .9), (-.9, -.9), (.9, -.9), r=.06).difference(poly((-.58, .1), (-.58, -.58), (.1, -.58), r=.04)), .2, "orange", bevel=.05)

@icon("text-x-script")
def script(c):
    page(c, [(stroke([(-.44, .34), (-.16, .1), (-.44, -.14)], .12), "#2F6FDC"), (rbox(-.02, -.2, .42, -.08, .03), "#3A4060"), *frame_lines(2, -.46)])

@icon("x-office-document")
def office_document(c):
    page(c, [(rbox(-.5, .1, .06, .56, .02), "#8CCBF8"), (ell(-.08, .43, .06), "#FFE066"), (poly((-.5, .1), (-.5, .24), (-.32, .38), (-.14, .22), (-.04, .3), (.06, .2), (.06, .1)), "#4FA55A"),
             *stripes(.16, .3, .5, 2, .15, .06, (1, .8), "#98A4C6"), *frame_lines(4, -.1)])

@icon("x-office-spreadsheet")
def spreadsheet(c):
    grid = union(*[rbox(x-.012, -.7, x+.012, .5, .001) for x in (-.54, -.18, .18, .54)], *[rbox(-.55, y-.012, .55, y+.012, .001) for y in np.linspace(-.7, .5, 7)])
    page(c, [(rbox(-.54, .3, .54, .5, .001), "#4FA55A"), (rbox(-.54, -.7, -.18, .3, .001), "#DCF0DC"), (rbox(-.18, -.3, .18, -.1, .001), "#FFE9A0"), (grid, "#7FA08A")])

@icon("x-office-presentation")
def presentation(c):
    m = Gear(c, 0, 0, 0, (4, -16, 0), 1)
    for k in (-1, 1):
        m.rod((k*.1, -.3, -.1), (k*.5, -.96, .0), .045, T("#A8623A"))
    m.box(0, .22, 0, 1.76, 1.2, .08, "white", .03)
    m.rod((-.96, .86, 0), (.96, .86, 0), .07, "steel")
    ob = m.slab(rbox(-.8, -.52, .8, .52, .01), .02, "white", loc=(0, .22, .04), bevel=.004)
    m.print(ob, [(rbox(-.62, -.4, .62, -.35, .02), "#6A749A"), *[(rbox(x-.12, -.34, x+.12, h, .02), k) for x, h, k in ((-.44, -.04, "#3F7BDC"), (-.12, .16, "#F2B01C"), (.2, .02, "#EC4632"), (.5, .4, "#4FA55A"))]])


# ---------------------------------------------------------------- places

def folder_with(name, what, s=.52, x=.42, y=-.36):
    @icon(name)
    def fn(c):
        base(c, shut_folder, .94); draw(c, what, x, y, s, .8)

def triangle(c):
    Model(c, 0, 0, 0, (0, 10, 0), .96).slab(poly((-.9, .9), (-.9, -.9), (.9, -.9), r=.06).difference(poly((-.58, .1), (-.58, -.58), (.1, -.58), r=.04)), .2, "orange", bevel=.05)

CODE = union(*[stroke([(k*.46, .5), (k*.86, 0), (k*.46, -.5)], .24) for k in (-1, 1)], stroke([(.16, .62), (-.16, -.62)], .22))
PROMPT = union(stroke([(-.76, .5), (-.24, 0), (-.76, -.5)], .26), rbox(-.02, -.62, .8, -.36, .06))

def mark(g, color="blue"):
    """A sign with a white edge, to stand in front of something."""
    def fn(c):
        m = Model(c, 0, 0, 0, (-5, 8, 0), 1)
        m.slab(g.buffer(.15), .3, "white", bevel=.08); m.slab(g, .2, paint(color), z=.2, bevel=.06)
    return fn

for _n, _what, *_at in (("folder-remote", "🌐"), ("folder-documents", page, .5), ("folder-download", mark(moved(DOWN, 0, 0, 1.2))), ("folder-music", "🎵", .6), ("folder-pictures", "🖼️", .54),
                        ("folder-videos", "🎬", .56), ("folder-publicshare", lambda c: DRAWN["emblem-shared"](c), .54), ("folder-templates", triangle, .5), ("folder-desktop", monitor, .54),
                        ("folder-recent", lambda c: clock(c, 0, 0, .9, 0)), ("folder-favorites", "⭐", .56), ("folder-games", "🎮", .58), ("folder-development", mark(CODE), .5),
                        ("folder-scripts", mark(PROMPT), .5), ("folder-projects", "📐", .54), ("folder-cloud", "☁️", .6), ("folder-locked", "🔒", .54), ("folder-mail", mail, .54), ("folder-print", "🖨️", .56),
                        ("folder-system", "⚙️", .56), ("folder-temp", "⏳", .56), ("folder-important", "❗", .54), ("folder-books", "📚", .56), ("folder-calendar", "📅", .54), ("folder-photos", "📷", .56),
                        ("folder-fonts", mark(text("Aa", 0, 0, 1.3, 1.9)), .5), ("folder-archive", "📦", .56), ("folder-contacts", "👤", .54), ("folder-notes", "📝", .54), ("folder-saved-search", "🔍", .56)):
    folder_with(_n, _what, *_at)
folder_with("user-home", "🏠", .56)

@icon("folder-visiting")
def visiting(c):
    base(c, open_folder, .94); draw(c, "🔍", .46, -.42, .52, 1.0)

@icon("folder-drag-accept")
def accept(c):
    draw(c, open_folder, 0, -.16, .9); arrow_out(c, DOWN, "blue", 0, .4, .6, 1.0)

@icon("network-server")
def server(c, x=0.0, s=1.0):
    m = Gear(c, x, 0, 0, (14, -26, 0), s)
    for i, y in enumerate((.6, 0, -.6)):
        m.box(0, y, 0, 1.4, .54, .96, "lavender", .06)
        for j in range(4):
            m.box(-.5+j*.13, y, .485, .06, .28, .02, T(DARK), .008)
        m.ball(.52, y+.07, .48, .055, "green" if i != 2 else "sun")
        m.box(.22, y-.0, .485, .26, .06, .02, "white", .01)

@icon("network-workgroup")
def workgroup(c):
    draw(c, lambda c: monitor(c), -.0, .46, .5, -.8)
    draw(c, lambda c: monitor(c), -.5, -.4, .5, .2); draw(c, lambda c: monitor(c), .5, -.4, .5, .2)
    m = Model(c, 0, 0, -1.2)
    m.tube([(-.5, -.2, 0), (0, .4, 0), (.5, -.2, 0)], .05, "orange")

@icon("user-trash")
def empty_bin(c):
    m = Gear(c, 0, -.02, 0, (16, 0, 0), 1)
    m.ring(0, .74, 0, .7, .05, "steel"); m.ring(0, -.84, 0, .5, .055, "steel"); m.ring(0, .5, 0, .665, .022, "steel")
    r = lambda y: .5+.2*(y+.84)/1.58
    for i in range(14):
        for s in (-1, 1):
            a = lambda y: 2*math.pi*i/14 + s*(y+.84)/1.58*1.5
            m.tube([(r(y)*math.sin(a(y)), y, r(y)*math.cos(a(y))) for y in np.linspace(-.84, .74, 16)], .018, "steel")
