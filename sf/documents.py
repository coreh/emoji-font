"""Pages, clipboards, envelopes, folders, bins, calendars, photos, books, speech bubbles and televisions."""
from .interface import APP, BOTH, TWINKLE
from .ui import *
from . import SHAPES
from .kit import MODE, light

# ---------------------------------------------------------------- pages

BLANK, PALE = rbox(-.68, -.9, .68, .9, .001), "#CFE1FB"             # an empty sheet is light blue, to stand out from the background
L_, R_ = -.48, .48                            # margins of a printed page


def lines_(*ys, last=.1, x0=L_, x1=R_):
    return print_lines(x0, x1, ys, last, .1)


symbol("document")(lambda c: leaf(c, [(BLANK, PALE)], amount=.8))
symbol("document.circle")(lambda c: (sign(c, [], "blue", shape=disc(.9)), leaf(c, [(BLANK, "#FFFFFF")], 0, 0, .64, .5, amount=.8)))
PICTURE = [(rbox(L_, -.62, R_, .06, .05), "#8CCBF8"), (ell(-.24, -.1, .1), "#FFD83A"), (poly((L_, -.6), (L_, -.42), (-.24, -.22), (-.04, -.42), (.18, -.14), (R_, -.38), (R_, -.6)), "#3FA24E")]
for _names, _marks in {
    "text.rectangle.page": lambda: [(lines_(.54, .3, last=.0), INKS["slate"]), (rbox(L_, -.66, R_, .06, .06), INKS["blue"])],
    "richtext.page": lambda: [(text("A", -.32, .46, .38), INKS["royal"]), (lines_(.56, .32, last=.3, x0=-.04, x1=.36), INKS["slate"]), *PICTURE],
    "append.page": lambda: [(text("“", 0, .36, .44), INKS["blue"]), (lines_(-.08, -.32, -.56), INKS["slate"])],
    "questionmark.text.page": lambda: [(text("?", 0, .28, .74), INKS["blue"]), (lines_(-.3, -.56), INKS["slate"])],
    "info.circle.text.page": lambda: [(ell(0, .3, .3), INKS["blue"]), (moved(MARKS["info"](), 0, .3, .34), "#FFFFFF"), (lines_(-.24, -.46, -.68), INKS["slate"])],
    "checkmark.seal.text.page": lambda: [(star(0, .28, .4, .33, 12, soft=.02), INKS["green"]), (moved(TICK, 0, .28, .36), "#FFFFFF"), (lines_(-.32, -.56), INKS["slate"])],
    "chart.bar.horizontal.page": lambda: [(rbox(L_, y-.11, x, y+.11, .03), INKS[k]) for y, x, k in ((.46, .06, "blue"), (.16, .36, "green"), (-.14, .16, "gold"), (-.44, .44, "red"))],
}.items():
    symbol(_names)(lambda c, f=_marks: leaf(c, f()))


def board(c, marks=(), s=1.0):
    """A clipboard with a sheet that shows something."""
    m = Gear(c, 0, -.05, 0, (4, -16, 3), s)
    m.slab(rbox(-.7, -.88, .7, .86, .1), .12, "crust", bevel=.04)
    ob = m.slab(rbox(-.58, -.76, .58, .68, .02), .04, "white", z=.08, bevel=.01)
    m.print(ob, [(rbox(-.58, -.76, .58, .68, .001), "#FFFFFF"), *marks], (-.58, -.76, .58, .68))
    m.slab(union(rbox(-.34, .66, .34, .9, .06), rbox(-.15, .8, .15, 1.02, .07)).difference(ell(0, .92, .05)), .1, "steel", z=.12, bevel=.04)


symbol("clipboard")(board)
symbol("heart.text.clipboard")(lambda c: board(c, [(heart(0, .24, .34), INKS["red"]), (lines_(-.26, -.5, x0=-.42, x1=.42), INKS["slate"])]))
symbol("sparkle.text.clipboard")(lambda c: board(c, [(moved(TWINKLE, 0, .24, .5), INKS["gold"]), (lines_(-.26, -.5, x0=-.42, x1=.42), INKS["slate"])]))
symbol("chart.line.text.clipboard")(lambda c: board(c, [(stroke([(-.42, .0), (-.16, .26), (.08, .08), (.42, .42)], .12), INKS["blue"]), (lines_(-.26, -.5, x0=-.42, x1=.42), INKS["slate"])]))
ARROWS = {"up": rotated(STRAIGHT, 90), "down": rotated(STRAIGHT, -90), "right": STRAIGHT, "forward": STRAIGHT, "left": rotated(STRAIGHT, 180), "backward": rotated(STRAIGHT, 180)}
SPIN2 = union(*[rotated(arrow(arc(0, 0, .52, .52, 8, 128), .2, .56, .38), a) for a in (0, 180)])


def on_front(name):
    """Outline and colour of a sign put on the front of something."""
    if name.startswith("arrow.trianglehead.2"):
        return SPIN2, "blue"
    if name == "arrow.trianglehead.clockwise":
        return MARKS[name](), "blue"
    if name.startswith("arrow."):
        g = ARROWS[name.split(".")[1]]
        return moved(g, -(g.bounds[0]+g.bounds[2])/2, -(g.bounds[1]+g.bounds[3])/2), "blue" if name != "arrow.down" else "blue"
    return {"questionmark": (text("?", 0, 0, 1.24), "blue"), "xmark": (EX, "red")}[name]


FRONT = r"(arrow\.(?:up|down|left|right|forward|backward)|arrow\.trianglehead\.2\.clockwise\.rotate\.90|arrow\.trianglehead\.clockwise|questionmark|xmark)"


@family(FRONT + r"\.document")
def moving_page(c, m):
    g, k = on_front(m[1])
    leaf(c, [(BLANK, PALE), (moved(g, 0, -.14, .72), INKS[k])], amount=.7)


@family(rf"(?:{FRONT}\.page|document)\.on\.clipboard")
def on_board(c, m):
    mini(c, board, .22, .14, .82, -.4)
    g, k = on_front(m[1]) if m[1] else (None, "")
    leaf(c, [(BLANK, PALE)]+([(moved(g, 0, -.1, .74), INKS[k])] if g else []), -.3, -.22, .68, .5, amount=.7)


@family(FRONT + r"\.folder")
def moving_folder(c, m):
    g, k = on_front(m[1])
    draw(c, shut_folder)
    m1 = Gear(c, 0, 0, 0, (8, -20, 0), 1)
    m1.slab(moved(g, 0, -.12, .74), .1, paint(k), z=.14, bevel=.035)


@family(FRONT + r"\.heart")
def moving_heart(c, m):
    g, k = on_front(m[1])
    m1 = Model(c, 0, 0, 0, TILT, 1.03)
    m1.slab(heart(0, -.02, .94), .34, paint("red"), bevel=.13)
    m1.slab(moved(g, 0, .02, .68), .1, white_on("red"), z=.19, bevel=.035)


def bin_(c, mark=None):
    """A tub with a rim, a sign on its front."""
    m = Model(c, 0, 0, 0, (-4, 9, 0), 1.0)
    m.slab(poly((-.72, .6), (.72, .6), (.56, -.9), (-.56, -.9), r=.1), .4, paint("slate"), bevel=.12)
    m.slab(rbox(-.88, .46, .88, .82, .1), .52, paint("slate"), bevel=.12)
    if mark:
        g, k = mark
        m.slab(moved(g, 0, -.2, .74), .1, white_on("slate"), z=.22, bevel=.035)


symbol("arrow.up.bin")(lambda c: bin_(c, on_front("arrow.up")))
symbol("xmark.bin")(lambda c: bin_(c, on_front("xmark")))


@symbol("arrow.up.trash")
def out_of_trash(c):
    resolve("trash")(c)
    lay(Model(c, 0, -.12, 1.0, (0, -4, 0), .74), [(moved(ARROWS["up"], 0, .0), "blue")])


symbol("document.on.trash")(lambda c: (mini(c, resolve("trash"), .2, .12, .84, -.4), leaf(c, [(BLANK, PALE)], -.3, -.26, .62, .9, amount=.7)))


# ---------------------------------------------------------------- envelopes

symbol("envelope")(mail)


@symbol("envelope.front")
def addressed(c):
    m = Gear(c, 0, 0, 0, (-6, -16, -5), .96)
    m.box(0, 0, 0, 1.84, 1.24, .1, "paper", .03)
    ob = m.slab(rbox(-.88, -.58, .88, .58, .03), .03, "white", z=.05, bevel=.01)
    m.print(ob, [(print_lines(-.6, .3, (-.02, -.26), .06, .11), INKS["slate"])])
    st = m.slab(rbox(.4, .12, .74, .5, .02), .03, paint("red"), z=.075, bevel=.008)
    m.print(st, [(rbox(.44, .16, .7, .46, .01), "#FFFFFF"), (heart(.57, .31, .1), INKS["red"])])


@symbol("mail")
def letter_card(c):
    m = Gear(c, 0, 0, 0, (-6, -16, -5), .96)
    m.box(0, 0, 0, 1.84, 1.3, .1, "paper", .03)
    ob = m.slab(rbox(-.88, -.61, .88, .61, .03), .03, "white", z=.05, bevel=.01)
    m.print(ob, [(print_lines(-.66, .06, (.34, .1), -.2, .12), INKS["slate"])])
    m.slab(ell(.48, .22, .22), .06, paint("red"), z=.07, bevel=.02)


symbol("envelope.and.arrow.3.down")(lambda c: (mini(c, mail, 0, .3, .8), lay(Model(c, 0, -.62, .3, TILT, .8), [(moved(arrow([(0, .3), (0, -.02)], .15, .46, .3), 0, 0), "blue"), *[(moved(rotated(arrow([(0, .3), (0, -.02)], .15, .46, .3), k*36), k*.62, .04), "blue") for k in (-1, 1)]])))
symbol("envelope.and.arrow.trianglehead.branch")(lambda c: (mini(c, mail, 0, -.26, .86, -.3), lay(Model(c, 0, 0, .5, TILT, 1), [(union(*[arrow([(0, -.2), (0, .3), (k*.06, .5), (k*.2, .62)], .15, .46, .3) for k in (-1, 1)]), "blue")])))
symbol("envelope.and.hand.raised")(lambda c: (mini(c, mail, -.1, .1, .9, -.2), mini(c, resolve("hand.raised"), .46, -.34, .6, .7)))
symbol("mail.and.text.magnifyingglass")(lambda c: (mini(c, letter_card, .06, .12, .9, -.3), mini(c, resolve("magnifyingglass"), -.22, -.2, .74, .6)))


@family(r"(envelope|photo|mail|film)\.stack")
def in_front_of_more(c, m):
    plates_behind(c, 2, .76, .64, .17, "slate" if m[1] != "mail" else "blue")
    mini(c, {"photo": snap, "film": FILM}.get(m[1]) or resolve(m[1]), 0, -.2, .9, .2)


REEL = lambda: [(rbox(-.5, -.44, .5, .44, .04), "#8CCBF8"), *[(rbox(k*.72-.1, y-.1, k*.72+.1, y+.1, .03), "white") for k in (-1, 1) for y in (-.45, -.15, .15, .45)]]


def FILM(c):
    m = Model(c, 0, 0, 0, TILT, 1.03)
    m.slab(rbox(-.92, -.68, .92, .68, .06), .16, paint("dark"), bevel=.05)
    lay(m, REEL(), .08, .06)


symbol("list.and.film")(lambda c: (lay(Model(c, 0, 0, -.2, TILT, 1), [(bar(-.92, y, .2 if y > .3 else -.3, .15), "slate") for y in (.62, .28, -.06, -.4)]), mini(c, FILM, .3, -.22, .66, .3)))


@symbol("timeline.selection")
def trimmed(c):
    m = Model(c, 0, 0, 0, TILT, 1.0)
    m.slab(rbox(-.62, -.52, .62, .52, .08), .22, paint("gold"), bevel=.06)
    m.slab(rbox(-.38, -.4, .38, .4, .03), .1, paint("#8CCBF8"), z=.1, bevel=.02)
    lay(m, [(rbox(k*.5-.03, -.24, k*.5+.03, .24, .03), "dark") for k in (-1, 1)] + [(rotated(poly((.72, 0), (.96, .2), (.96, -.2), r=.02), a), "slate", -.1) for a in (0, 180)], .12, .1)


def shield_badge(c, layers, x=.54, y=-.5, s=.46, z=.8):
    m = Model(c, x, y, z, (-5, 8, 0), s)
    g = FORMS["shield"]
    m.slab(g.buffer(.1), .3, "white", bevel=.08); m.slab(g.buffer(-.04), .3, paint("blue"), z=.08, bevel=.08)
    lay(m, layers, .27, .12)


@when(r"(.+)\.badge\.shield\.(half\.filled|exclamationmark)", lambda m: resolve(m[1]))
def guarded(c, m):
    base(c, resolve(m[1]))
    shield_badge(c, [(moved(BANG, 0, .02, .9), "white")] if m[2][0] == "e" else [(FORMS["shield"].buffer(-.2).intersection(rbox(0, -1, 1, 1, .001)), "white")])


@when(r"(.+)\.badge\.person\.crop", lambda m: resolve(m[1]))
def for_someone(c, m):
    base(c, resolve(m[1]))
    badge(c, moved(PERSON, 0, -.02, .98), "indigo", z=1.5)


@when(r"(.+)\.badge", lambda m: m[1] in ("app", "calendar", "envelope", "ellipsis.circle") and (m[1] == "app" or resolve(m[1])))
def with_news(c, m):
    """The red spot saying that something new is there."""
    what = resolve(m[1])
    mini(c, what, -.08, -.08, .9)
    g = Model(c, .6, .6, .8, (-5, 8, 0), .3)
    g.slab(ell(0, 0, 1.2), .4, "white", bevel=.1); g.slab(ell(0, 0, .98), .5, paint("red"), z=.1, bevel=.2)


# ---------------------------------------------------------------- photos and televisions

symbol("photo")(snap)
symbol("photo.on.rectangle")(lambda c: (lay(Model(c, -.18, .22, -.3, TILT, .82), [(RECT, "blue")]), mini(c, snap, .15, -.18, .8, .2)))
symbol("photo.on.rectangle.angled")(lambda c: (lay(Model(c, -.14, .2, -.3, (-7, 9, 14), .8), [(RECT, "blue")]), mini(c, snap, .13, -.2, .8, .2)))
WIDE = soft(rbox(-.98, -.74, .98, .74, .04).difference(ell(0, 1.62, 1.6, 1.1)).difference(ell(0, -1.62, 1.6, 1.1)), .05)


@symbol("pano")
def pano(c):
    m = Model(c, 0, 0, 0, TILT, 1.03)
    inner = WIDE.buffer(-.13)
    m.slab(WIDE, .2, "white", bevel=.06); m.slab(inner, .1, paint("#8CCBF8"), z=.08, bevel=.02)
    lay(m, [(inner.intersection(Polygon([(-1, -1), (-1, -.1), (-.62, .14), (-.3, -.16), (.06, .12), (.4, -.14), (.74, .1), (1, -.06), (1, -1)])), "green"), (ell(.36, .26, .1), "yellow")], .12, .08)


PLAY = moved(TRIANGLE, -.08, 0, 1.0)
symbol("play.tv")(lambda c: telly(c, [(moved(PLAY, 0, 0, .66), "blue")]))
symbol("4k.tv")(lambda c: telly(c, [(text("4K", 0, 0, .64, 1.2), "white")], screen="#2F5FC4"))
symbol("photo.tv")(lambda c: telly(c, [(moved(HILLS, 0, -.0, 1.02), "green"), (moved(SUN_, 0, .02), "yellow")]))
symbol("sparkles.tv")(lambda c: telly(c, [(moved(TWINKLE, .16, .06, .58), "gold"), (moved(TWINKLE, -.42, -.2, .36), "gold")], screen="#2F3F8C"))
symbol("inset.filled.tv")(lambda c: telly(c, screen="#3F7BDC"))
SCREEN = [(rbox(-.8, -.52, .8, .52, .01), "#8CCBF8"), (moved(PLAY, .02, 0, .56), "#268A3C")]
symbol("play.display")(lambda c: monitor(c, SCREEN))
symbol("play.desktopcomputer")(lambda c: (draw(c, "🖥️"), lay(Gear(c, .02, 0, 0, (12, -18, 0), .97), [(moved(PLAY, .22, .28, .56), "white")], .26, .1)))
symbol("play.laptopcomputer")(lambda c: (draw(c, "💻"), lay(Gear(c, .02, -.1, 0, (24, -20, 0), .912), [(moved(PLAY, .02, .13, .6), "white")], -.24, .1)))
symbol("play.house")(lambda c: (draw(c, "🏠"), badge(c, moved(TRIANGLE, -.06, 0, .95), "blue", 0, -.16, .4, 1.4)))


# ---------------------------------------------------------------- text beside pictures

UNDER = lambda c: lay(Model(c, 0, 0, 0, TILT, 1), [(bar(-.62, -.6, .62, .15), "slate"), (bar(-.62, -.88, .2, .15), "slate")])
symbol("text.below.folder")(lambda c: (draw(c, shut_folder, 0, .3, .72), UNDER(c)))
symbol("text.below.photo")(lambda c: (mini(c, snap, 0, .3, .8), UNDER(c)))
symbol("text.magnifyingglass")(lambda c: (draw(c, "🔍"), lay(Model(c, -.2, .2, .22, (0, -10, 0), 1), [(bar(-.32, .12, .32, .12), "royal"), (bar(-.32, -.12, .1, .12), "royal")], 0, .1)))
symbol("sparkle.magnifyingglass")(lambda c: (draw(c, "🔍"), lay(Model(c, -.2, .2, .22, (0, -10, 0), 1), [(moved(TWINKLE, 0, 0, .56), "gold")], 0, .14)))
symbol("arrow.up.left.and.down.right.magnifyingglass")(lambda c: (draw(c, "🔍"), lay(Model(c, -.2, .2, .22, (0, -10, 0), 1), [(moved(rotated(BOTH, -45), 0, 0, .62), "blue")], 0, .14)))
symbol("text.viewfinder")(lambda c: (resolve("viewfinder")(c), lay(Model(c, 0, 0, .1, TILT, 1), [(bar(-.46, .3, .46, .15), "blue"), (bar(-.46, 0, .46, .15), "blue"), (bar(-.46, -.3, .1, .15), "blue")])))


@symbol("character.textbox")
def textbox(c):
    lay(Model(c, 0, 0, 0, TILT, 1), [(union(*[affinity.scale(stroke([(-.5, .66), (-.82, .66), (-.9, .56), (-.9, .26)], .14), a, b, origin=(0, 0)) for a in (-1, 1) for b in (-1, 1)], bar(-.5, .66, .5, .14), bar(-.5, -.66, .5, .14)), "slate"),
                                     (ell(-.9, 0, .13), "blue"), (ell(.9, 0, .13), "blue"), (text("A", 0, 0, .74), "royal")])


# ---------------------------------------------------------------- notes, calendars, books

def notes(c, marks, head="#EC4632", w=1.7, h=1.7):
    """A pad with a coloured head."""
    m = Gear(c, 0, 0, 0, (6, -16, 0), 1)
    m.box(0, 0, -.1, w, h, .18, "paper", .04)
    ob = m.slab(rbox(-w/2, -h/2, w/2, h/2, .07), .06, "white", bevel=.02)
    m.print(ob, [(rbox(-w/2, h/2-.5, w/2, h/2, .001), head), *marks], (-w/2, -h/2, w/2, h/2))


symbol("pad.header")(lambda c: notes(c, [], "#F8CC3C"))
symbol("text.pad.header")(lambda c: notes(c, [(print_lines(-.6, .6, (.04, -.24, -.52), .1, .12), INKS["slate"])], "#F8CC3C"))
symbol("ellipsis.calendar")(lambda c: notes(c, [(union(*[ell(x, -.24, .13) for x in (-.42, 0, .42)]), INKS["blue"])]))
symbol("calendar.and.person")(lambda c: (draw(c, "📅", -.08, .08, .9), bust(c, .5, -.42, .56, .7)))


@symbol("note")
def sticky(c):
    m = Gear(c, 0, 0, 0, (4, -14, 4), 1)
    m.slab(rbox(-.82, -.82, .82, .82, .02), .04, T("#F2C22E"), z=-.1, bevel=.01)
    sheet(m, 1.64, 1.64, [(rbox(-.82, -.82, .82, .82, .001), "#FFE061")], mat=T("#FFE061"), curl="br", amount=.5)


@symbol("book.pages")
def loose_pages(c):
    leaf(c, [(BLANK, PALE)], .2, .06, .9, -.4, curl=None)
    leaf(c, [(lines_(.6, .34, .08, -.18, -.44), INKS["slate"])], -.16, -.04, .92, .2, curl="tr", amount=.45)


@symbol("magazine")
def magazine(c):
    m = Gear(c, 0, 0, 0, (6, -26, 4), .96)
    for i in range(4):
        m.box(.02+.012*i, -.012*i, -.05-.04*i, 1.3, 1.72, .03, "white", .006)
    ob = m.slab(rbox(-.66, -.88, .66, .88, .03), .04, "red", bevel=.012)
    m.print(ob, [(rbox(-.66, -.88, .66, .88, .001), "#EC4632"), (text("MAG", 0, .6, .34, 1.12), "#FFFFFF"), (rbox(-.5, -.56, .5, .3, .03), "#8CCBF8"), (ell(.2, .06, .13), "#FFE066"), (poly((-.5, -.55), (-.5, -.3), (-.2, -.04), (.1, -.3), (.26, -.18), (.5, -.36), (.5, -.55)), "#3FA24E"), (bar(-.5, -.72, .1, .08), "#FFFFFF")])


@symbol("menucard")
def menu(c):
    for x, turn, marks in ((.32, 24, [(print_lines(-.3, .3, (.4, .16, -.08, -.32, -.56), .0, .08), INKS["slate"])]), (-.32, -24, [(text("MENU", 0, .5, .2, .66), INKS["red"]), (print_lines(-.3, .3, (.12, -.12, -.36, -.6), .1, .08), INKS["slate"])])):
        m = Gear(c, x*1.15, 0, .0, (4, -turn-10, 0), 1)
        m.slab(rbox(-.42, -.88, .42, .88, .04), .06, "red", z=-.05, bevel=.02)
        ob = m.slab(rbox(-.36, -.8, .36, .8, .02), .03, "white", bevel=.008)
        m.print(ob, [(rbox(-.36, -.8, .36, .8, .001), "#FFFDF4"), *marks])


symbol("book.and.wrench")(lambda c: (draw(c, "📖", -.06, .08, .92), draw(c, "🔧", .48, -.4, .62, .9)))
symbol("a.book.closed")(lambda c: (lambda m: (book(m, "red", marks=[(text("A", .06, .06, .82), "#FFFFFF"), (rbox(-.36, -.62, .46, -.54, .03), "#FFC9BE")])))(Gear(c, .04, 0, 0, (12, -30, 0), 1)))


# ---------------------------------------------------------------- speech

symbol("text.bubble")(lambda c: say(c, [(bar(-.56, .44, .56, .15), "blue"), (bar(-.56, .14, .56, .15), "blue"), (bar(-.56, -.16, .1, .15), "blue")]))
symbol("quote.bubble")(lambda c: say(c, [(text("”", 0, .16, .6), "blue")]))
symbol("captions.bubble")(lambda c: say(c, [(bar(-.62, .18, -.2, .15), "blue"), (bar(.0, .18, .62, .15), "blue"), (bar(-.62, -.14, .24, .15), "grey"), (bar(.42, -.14, .62, .15), "grey")]))


@symbol("translate")
def translate(c):
    mini(c, lambda c: say(c, [(text("A", 0, .15, .84), "royal")]), -.3, .3, .68, -.2)
    mini(c, lambda c: say(c, [(text("文", 0, .15, .92), "white")], "blue", side=1), .3, -.26, .7, .4)


# ---------------------------------------------------------------- persons and cards

CARD = rbox(-.62, -.9, .62, .9, .16)


@family(r"arrow\.up\.and\.person\.rectangle\.(portrait|turn\.left|turn\.right)")
def hold_up(c, m):
    who = moved(PERSON, 0, -.08, .74)
    side = -1 if m[1].endswith("left") else 1
    if m[1] != "portrait":                               # someone seen from the side, looking left or right
        who = affinity.scale(union(ell(0, .24, .22, .25), poly((.17, .26), (.3, .14), (.16, .12), r=.02), rbox(-.34, -.62, .3, -.1, .2), rbox(-.34, -.62, .3, -.4, .05)), side, 1, origin=(0, 0))
    mini(c, lambda c: pane(c, CARD, [(who, "indigo")], "slate"), .28, 0, .96)
    lay(Model(c, -.66, 0, .1, TILT, .72), [(ARROWS["up"], "blue")])


symbol("questionmark.key", "questionmark.key.filled")(lambda c: (draw(c, "🔑", .24, 0, .84), lay(Model(c, -.56, 0, .6, TILT, .9), [(text("?", 0, 0, 1.3), "blue")])))
symbol("plus.rectangle.on.folder")(lambda c: (draw(c, shut_folder, -.06, -.06, .94), lay(Model(c, .48, .4, .7, TILT, .44), [(RECT.buffer(.1), "white"), (RECT, "blue", .06), (moved(MORE, 0, 0, .7), "white", .22)])))


# ---------------------------------------------------------------- car mirrors

HOUSING = soft(union(blob((-.9, .1), (-.72, .5), (0, .58), (.56, .46), (.6, -.1), (.46, -.5), (-.2, -.56), (-.76, -.46))), .02)


@family(r"mirror\.side\.(left|right)(?:\.and\.(arrow\.turn\.down\.(?:left|right)|heat\.waves))?")
def mirror(c, m):
    k = 1 if m[1] == "left" else -1
    q = lambda g: affinity.scale(g, k, 1, origin=(0, 0))
    g = Model(c, 0, .06, 0, TILT, 1.0)
    g.slab(q(poly((.4, -.02), (.94, -.12), (.94, -.62), (.34, -.5), r=.06)), .2, paint("dark"), z=-.08, bevel=.05)
    g.slab(q(HOUSING), .3, paint("red"), bevel=.1)
    g.slab(q(HOUSING.buffer(-.12)), .1, paint("#A6D8FA"), z=.14, bevel=.03)
    if m[2] and m[2][0] == "a":
        a = arrow([(-.5, .4), (-.5, .22), (-.38, .08), (-.06, .08)], .17, .5, .34)
        lay(g, [(q(moved(a, .02, -.08)), "blue")], .22, .1)
    elif m[2]:
        lay(g, [(union(stroke([(x+.05*math.sin(y*9), y) for y in np.linspace(-.36, .14, 20)], .09), poly((x-.12+.05, .12), (x+.12+.05, .12), (x+.05, .34), r=.01)), "orange") for x in (-.46, -.12, .22)], .22, .1)


@family(r"arrowtriangle\.up\.arrowtriangle\.down\.window\.(left|right)")
def window_switch(c, m):
    k = 1 if m[1] == "left" else -1
    q = lambda g: affinity.scale(g, k, 1, origin=(0, 0))
    form = q(poly((-.9, -.84), (.92, -.84), (.92, .0), (.2, .8), (-.9, .8), r=.14))
    lay(pane(c, form, [(form.buffer(-.12).intersection(rbox(-2, -.06, 2, 2, .001)), "#A6D8FA"), (form.buffer(-.12).intersection(rbox(-2, -2, 2, -.14, .001)), "slate")]),
        [(q(poly((-.6, .1), (-.0, .1), (-.3, .54), r=.03)), "blue"), (q(poly((-.6, -.26), (-.0, -.26), (-.3, -.66), r=.03)), "white")], .17, .12)


# ---------------------------------------------------------------- things

@symbol("paperplane")
def plane(c):
    m = Model(c, 0, 0, 0, (0, 0, 0), 1.0)
    N, T1, T2, K = (.92, .88), (-.94, .12), (.18, -.94), (-.2, -.16)
    m.slab(poly(N, (-.32, -.3), (-.3, -.86), (-.02, -.42)).buffer(.03), .1, paint("blue"), z=-.14, bevel=.02)
    m.slab(poly(N, T1, K).buffer(.03), .12, "white", bevel=.03)
    m.slab(poly(N, K, T2).buffer(.03), .12, "water", z=.02, bevel=.03)


@symbol("burst")
def boom(c):
    glyph(c, [(star(0, 0, .96, .56, 10, soft=.03), "orange")])
    Model(c, 0, 0, .14, (-8, 12, 0)).slab(star(0, 0, .6, .36, 10, soft=.02), .2, paint("yellow"), bevel=.05)


@symbol("sparkles.2")
def two_sparks(c):
    lay(Model(c, 0, 0, 0, (-8, 12, 0)), [(moved(TWINKLE, .16, .14, 1.02), "gold"), (moved(TWINKLE, -.58, -.56, .5), "gold")])


@symbol("case")
def case(c):
    m = Gear(c, 0, -.06, 0, (10, -20, 0), .96)
    m.tube([(-.34, .5, 0), (-.34, .72, 0), (-.26, .82, 0), (.26, .82, 0), (.34, .72, 0), (.34, .5, 0)], .07, "coffee")
    m.box(0, -.14, 0, 1.8, 1.32, .44, T("#B8703C"), .12)
    m.box(0, .06, .01, 1.82, .05, .46, "coffee", .015)


@symbol("dumbbell")
def dumbbell(c):
    m = Gear(c, 0, 0, 0, (16, -30, 22), 1.0)
    m.rod((-.96, 0, 0), (.96, 0, 0), .085, "steel")
    for k in (-1, 1):
        m.rod((k*.42, 0, 0), (k*.6, 0, 0), .46, paint("blue"), bevel=.05); m.rod((k*.62, 0, 0), (k*.78, 0, 0), .34, paint("red"), bevel=.05)


@symbol("snowboard")
def snowboard(c):
    m = Gear(c, 0, 0, 0, (0, -14, -42), 1.0)
    g = rbox(-.3, -.98, .3, .98, .3).difference(ell(-1.62, 0, 1.38, 1.6)).difference(ell(1.62, 0, 1.38, 1.6))
    ob = m.slab(g, .1, paint("orange"), bevel=.04)
    m.print(ob, [(g, "#F06C00"), (g.intersection(rbox(-1, .56, 1, .7, .001)), "#FFFFFF"), (g.intersection(rbox(-1, -.7, 1, -.56, .001)), "#FFFFFF"), (star(0, 0, .16, .07), "#FFE066")])
    for y in (-.34, .34):
        m.slab(moved(rotated(rbox(-.27, -.1, .27, .1, .07), 14), 0, y), .12, paint("dark"), z=.1, bevel=.04)


@symbol("av.remote")
def remote(c):
    m = Gear(c, 0, 0, 0, (12, -26, 14), 1.0)
    m.box(0, 0, 0, .74, 1.86, .26, paint("dark"), .1)
    m.ball(-.0, .7, .13, (.1, .1, .05), "red")
    m.lathe([(.22, 0), (.22, .05), (.02, .06)], "steel", (0, .34, .12), (90, 0, 0), bevel=.02)
    for i in range(9):
        m.box(-.2+(i % 3)*.2, -.08-(i//3)*.24, .14, .13, .14, .05, "white", .02)


@symbol("swatchpalette")
def swatches(c):
    for i, (a, ks) in enumerate(((-62, ("#7A3CC2", "#3F7BDC", "#7CC6F6")), (-31, ("#268A3C", "#6DB84A", "#C6E070")), (0, ("#CE1C12", "#F06C00", "#FFCF24")))):
        m = Gear(c, -.56, -.68, i*.12, (0, 0, a), .98)
        m.slab(rbox(-.26, -.24, .26, 1.56, .07), .08, "white", bevel=.025)
        for j, k in enumerate(ks):
            m.slab(rbox(-.2, .12+j*.46, .2, .52+j*.46, .03), .03, T(k), z=.05, bevel=.01)
        m.ball(0, -.06, .05, .07, "steel")


@symbol("deskview")
def desk(c):
    m = Gear(c, 0, 0, 0, (12, -18, 0), 1)
    m.box(0, -.8, 0, 1.84, .14, .8, "crust", .04)
    m.lathe([(.3, 0), (.26, .06), (.08, .1), (.08, .3), (.02, .3)], "steel", (0, -.73, 0), bevel=.02)
    m.box(0, .24, 0, 1.04, 1.16, .2, paint("slate"), .1)
    ob = m.slab(rbox(-.42, -.48, .42, .48, .05), .04, "blue", loc=(0, .24, .1), bevel=.012)
    m.print(ob, screen_picture(.42, .48), (-.42, -.48, .42, .48))


@symbol("arrow.trianglehead.2.clockwise.rotate.90.camera")
def flip_camera(c):
    base(c, resolve("camera"))
    badge(c, SPIN2, "blue")


symbol("placeholdertext")(lambda c: lay(Model(c, 0, 0, 0, (-8, 12, 0)), [(bar(-.8, y, x, .24), "grey") for y, x in ((.5, .8), (0, .5))] + [(bar(-.8, -.5, -.1, .24), "grey"), (rbox(.08, -.84, .22, -.16, .05), "blue")]))
symbol("square.stack.3d.up.badge.automatic")(lambda c: resolve("square.stack.3d.up.badge.a")(c))


@symbol("doc.zipper")
def zipped(c):
    teeth = union(*[rbox(x-.1, y-.04, x+.1, y+.04, .02) for i, y in enumerate(np.arange(.84, -.12, -.13)) for x in ((-.07,) if i % 2 else (.07,))])
    m = page(c, [(BLANK, PALE), (rbox(-.2, -.12, .2, .9, .001), INKS["blue"]), (teeth, "#FFFFFF")], amount=.5)
    m.slab(union(rbox(-.13, -.24, .13, .02, .06), rbox(-.08, -.62, .08, -.2, .06)).difference(ell(0, -.5, .04)), .08, "gold", z=.08, bevel=.03)


# ---------------------------------------------------------------- emoji whose blue (or green and red) differs from that of the icons

for _what, _names in (("➗", "divide"), ("♾️", "infinity"), ("🅿️", "parkingsign.square"), ("🛜", "wifi.router"), ("💤", "zzz"), ("👪", "figure.2.and.child.holdinghands")):
    symbol(*_names.split())(lambda c, w=_what: draw(c, w))
symbol("tray.and.arrow.down")(lambda c: into_tray(c, False))
symbol("tray.and.arrow.up")(lambda c: into_tray(c, True))


# ---------------------------------------------------------------- names that are close to another one

@symbol("exclamationmark.triangle")
def warning_sign(c):
    if MODE[0] == "fill":
        return draw(c, "⚠️")
    m = Model(c, 0, 0, 0, TILT, 1.03)
    form = SHAPES["triangle"][0]
    m.slab(form, .18, "white", bevel=.06)
    m.slab(form.difference(form.buffer(-.1)), .12, light("yellow"), z=.11, bevel=.03)
    m.slab(moved(BANG, 0, -.24, .8), .1, paint("gold"), z=.12, bevel=.035)


@symbol("gear")
def cogwheel(c):
    """With spokes, and more and finer teeth than gearshape."""
    m = Gear(c, 0, 0, 0, (10, -22, 0), 1)
    teeth = union(*[rotated(poly((-.075, .7), (.075, .7), (.05, .93), (-.05, .93), r=.015), a) for a in range(0, 360, 20)])
    rim = union(ell(0, 0, .78), teeth).difference(ell(0, 0, .56))
    m.slab(union(rim, ell(0, 0, .2), *[rotated(rbox(-.06, 0, .06, .62, .01), a) for a in range(0, 360, 60)]).difference(ell(0, 0, .09)), .26, "steel", bevel=.045)


@symbol("externaldrive")
def drive_with_cable(c):
    m = drive(c, .14)
    m.tube([(.56, -.1, -.6), (.86, -.12, -.5), (1.02, -.3, .0), (.86, -.66, .5), (.4, -.78, .76), (.0, -.74, .84)], .055, T(DARK))
    m.box(-.16, -.74, .86, .34, .17, .1, T(DARK), .03); m.box(-.42, -.74, .86, .2, .11, .06, "steel", .01)


@symbol("network")
def joined_up(c):
    """The globe with three places on it that are connected."""
    draw(c, "🌐")
    m = Model(c, 0, 0, 1.0, (0, 0, 0), 1)
    P = [(-.4, .34, .0), (.46, .14, .0), (-.1, -.46, .0)]
    for i in range(3):
        m.rod(P[i], P[(i+1) % 3], .05, "white")
        m.ball(*P[i], .17, "white")


@symbol("sun.horizon")
def half_sun(c):
    m = Gear(c, 0, -.18, 0, (0, 0, 0), 1)
    m.slab(ell(0, 0, .5).intersection(rbox(-1, 0, 1, 1, .001)), .3, "sun", bevel=.08)
    for a in range(0, 181, 30):
        t = math.radians(a)
        if 0 < a < 180:
            m.slab(stroke([(.66*math.cos(t), .66*math.sin(t)), (.9*math.cos(t), .9*math.sin(t))], .15), .16, "orange", bevel=.05)
    m.slab(rbox(-.96, -.26, .96, -.1, .07), .22, paint("blue"), bevel=.06)
    m.slab(rbox(-.56, -.56, .56, -.4, .07), .22, paint("blue"), bevel=.06)
