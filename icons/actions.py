"""Things one can do: files, mail, text, windows, views."""
from . import icon
from .kit import *


def plated(name, mark, color="blue", ink="white"):
    icon(name)(lambda c: sign(c, mark() if callable(mark) else mark, color, ink))


# ---------------------------------------------------------------- moving about

BAR = rbox(-.1, -.64, .1, .64, .04)
TO_END = union(moved(RIGHT, -.14, 0, .92), moved(BAR, .56, 0))
plated("go-last", TO_END)
plated("go-first", rotated(TO_END, 180))
plated("go-top", rotated(TO_END, 90))
plated("go-bottom", rotated(TO_END, -90))
plated("go-jump", union(arrow([(-.5, -.1), *arc(-.04, -.1, .46, .46, 170, 10), (.42, -.12)], .24, .7, .44), ell(-.5, -.4, .14)))


icon("list-add")(lambda c: draw(c, "➕"))
icon("list-remove")(lambda c: draw(c, "➖"))
icon("help-about", "dialog-information")(lambda c: draw(c, "ℹ️"))
icon("help-faq", "dialog-question")(lambda c: glyph(c, text("?", 0, 0, 1.76), "blue"))


# ---------------------------------------------------------------- making and saving

for _n, _what in (("address-book-new", "📇"), ("appointment-new", "📅"), ("contact-new", "👤"), ("folder-new", shut_folder)):
    @icon(_n)
    def new_thing(c, what=_what):
        base(c, what); badge(c, PLUS)

@icon("bookmark-new")
def new_bookmark(c):
    from sf.marks import MARKS
    base(c, lambda c: glyph(c, moved(MARKS["bookmark"](), 0, 0, 1.36), "blue"), 1); badge(c, PLUS)

@icon("document-new")
def new_page(c):
    base(c, lambda c: page(c, [])); badge(c, PLUS)

@icon("window-new")
def new_window(c):
    base(c, window); badge(c, PLUS)

@icon("mail-message-new")
def new_mail(c):
    draw(c, mail, -.06, -.08, .94)
    pencil(Gear(c, .42, .1, .5, (0, 0, -38), .62), -.86, .82, .2)

@icon("document-open-recent")
def open_recent(c):
    base(c, open_folder); clock(c)

@icon("document-page-setup")
def page_setup(c):
    base(c, page)
    m = Model(c, .44, -.5, .6, (0, 10, 0), .5)
    m.slab(poly((-.9, .9), (-.9, -.9), (.9, -.9), r=.06).difference(poly((-.58, .1), (-.58, -.58), (.1, -.58), r=.04)), .2, "orange", bevel=.05)

@icon("document-print-preview")
def print_preview(c):
    draw(c, "🖨️", -.1, .06, .9); draw(c, "🔍", .5, -.46, .56, 1.0)

@icon("document-properties")
def properties(c):
    base(c, page); draw(c, "🔧", .5, -.46, .56, .7)

@icon("document-revert")
def revert(c):
    base(c, page); badge(c, BACK)

def saving(c, up):
    drive(c, -.42)
    arrow_out(c, UP if up else DOWN, "blue", -.02, .46, .66)

icon("document-save")(lambda c: saving(c, False))
icon("document-send")(lambda c: saving(c, True))

@icon("document-save-as")
def save_as(c):
    saving(c, False)
    pencil(Gear(c, .6, .04, 1.2, (0, 0, -36), .6), -.9, .8, .2)

@icon("edit-copy")
def copy(c):
    draw(c, page, -.24, .16, .76, -.5); draw(c, page, .26, -.16, .76, .4)

@icon("edit-find-replace")
def find_replace(c):
    draw(c, "🔍", -.08, .08, .92)
    pencil(Gear(c, .5, .3, .7, (0, 0, -30), .62), -.9, .8, .2)

@icon("edit-select-all")
def select_all(c):
    m = Gear(c, 0, 0, 0, (4, -14, 0), 1)
    ob = m.slab(rbox(-.64, -.64, .64, .64, .06), .08, "white", bevel=.03)
    lines_ = ((.42, .5), (.14, .4), (-.14, .5), (-.42, .22))
    m.print(ob, [(union(*[rbox(-.52, y-.09, x, y+.09, .02) for y, x in lines_]), "#A8CDF8"),
                 (union(*[rbox(-.46, y-.035, x-.06, y+.035, .03) for y, x in lines_]), "#3D62A8")])
    for i in range(6):
        t = -.76 + i*.3
        for x, y, w, h in ((t, .86, .19, .09), (t, -.86, .19, .09), (.86, t, .09, .19), (-.86, t, .09, .19)):
            m.box(x, y, 0, w, h, .1, "blue", .025)


# ---------------------------------------------------------------- calls

def receiver():
    """An old telephone handset, lying on its back."""
    ear = rotated(rbox(-.2, -.24, .2, .2, .1), 16)
    return soften(union(stroke(arc(0, -.5, .74, .84, 22, 158), .28), moved(ear, -.64, -.1), affinity.scale(moved(ear, -.64, -.1), -1, 1, origin=(0, 0))), .05)

plated("call-start", lambda: rotated(moved(receiver(), 0, -.04, .84), 128), "green")
plated("call-stop", lambda: moved(receiver(), 0, -.04, .86), "red")


# ---------------------------------------------------------------- text

def rows(*spans):
    return union(*[rbox(a, .435-i*.25, b, .565-i*.25, .05) for i, (a, b) in enumerate(spans)])

def text_plate(name, mark):
    plated(name, mark, "white", "blue")

L, H = -.6, .6
text_plate("format-justify-left", rows((L, H), (L, .1), (L, H), (L, -.04), (L, .34)))
text_plate("format-justify-right", rows((L, H), (-.1, H), (L, H), (.04, H), (-.34, H)))
text_plate("format-justify-center", rows((L, H), (-.34, .34), (L, H), (-.26, .26), (-.46, .46)))
text_plate("format-justify-fill", rows(*[(L, H)]*5))
DENTED = rows((L, H), (.02, H), (.02, H), (.02, H), (L, H))
WEDGE = poly((-.6, .24), (-.6, -.24), (-.2, 0), r=.03)
text_plate("format-indent-more", [(DENTED, "blue"), (WEDGE, "blue")])
text_plate("format-indent-less", [(DENTED, "blue"), (moved(rotated(WEDGE, 180), -.8, 0), "blue")])
text_plate("format-text-bold", lambda: text("B", 0, 0, 1.1, bold=.05))
text_plate("format-text-italic", affinity.skew(union(rbox(-.11, -.5, .11, .5, .02), rbox(-.32, .4, .32, .56, .03), rbox(-.32, -.56, .32, -.4, .03)), 14, origin=(0, 0)))
text_plate("format-text-underline", lambda: [(text("U", 0, .14, .86), "blue"), (rbox(-.52, -.62, .52, -.48, .05), "blue")])
@icon("format-text-strikethrough")
def struck(c):
    m = sign(c, text("S", 0, 0, 1.08), "white", "blue")
    m.slab(rbox(-.64, -.08, .64, .08, .05), .08, paint("blue"), z=.2, bevel=.03)

PILCROW = union(ell(-.12, .34, .26), rbox(-.12, .08, .08, .6, .01), rbox(-.04, -.1, .08, .6, .02), rbox(.18, -.1, .3, .6, .02), rbox(-.12, .47, .38, .6, .03))
text_plate("format-text-direction-ltr", [(PILCROW, "blue"), (moved(RIGHT, 0, -.44, .54), "blue")])
text_plate("format-text-direction-rtl", [(PILCROW, "blue"), (moved(LEFT, 0, -.44, .54), "blue")])

@icon("insert-text")
def insert_text(c):
    m = Gear(c, 0, 0, 0, (4, -14, 0), 1)
    m.slab(rbox(-.9, -.6, .9, .6, .1), .16, "white", bevel=.05)
    m.slab(text("A", -.42, 0, .74), .1, "blue", z=.1, bevel=.03)
    m.slab(union(rbox(.28, -.84, .4, .84, .03), rbox(.12, .74, .56, .88, .04), rbox(.12, -.88, .56, -.74, .04)), .16, T(INK), z=.16, bevel=.03)

@icon("tools-check-spelling")
def spelling(c):
    glyph(c, moved(text("ABC", 0, 0, .74, 1.8), 0, .4), "indigo")
    arrow_out(c, moved(CHECK, 0, .06, 1.5), "green", .16, -.42, .62)


# ---------------------------------------------------------------- objects

TRIANGLE = poly((-.86, -.56), (-.14, -.56), (-.14, .72), r=.05)

def flip(c, turn=0):
    m = Model(c, 0, 0, 0, (-8, 12, 0))
    m.slab(rotated(TRIANGLE, turn), .26, paint("blue"), bevel=.07)
    m.slab(rotated(affinity.scale(TRIANGLE, -1, 1, origin=(0, 0)), turn), .26, "lavender", bevel=.07)
    for y in (-.76, -.38, 0, .38, .76):
        m.slab(rotated(rbox(-.045, y-.12, .045, y+.12, .03), turn), .14, paint("grey"), bevel=.03)

icon("object-flip-horizontal")(flip)
icon("object-flip-vertical")(lambda c: flip(c, -90))

def rotate(c, k):
    m = Model(c, 0, 0, 0, (-8, 12, 0))
    m.slab(moved(rotated(rbox(-.46, -.46, .46, .46, .06), k*14), 0, -.36), .26, "lavender", bevel=.07)
    g = arrow(arc(0, -.3, .86, .86, 14, 112), .22, .6, .4)
    m.slab(g if k > 0 else affinity.scale(g, -1, 1, origin=(0, 0)), .26, paint("blue"), z=.1, bevel=.07)

icon("object-rotate-left")(lambda c: rotate(c, 1))
icon("object-rotate-right")(lambda c: rotate(c, -1))


# ---------------------------------------------------------------- mail

def mail_with(name, mark, color, what=mail, **kw):
    @icon(name)
    def fn(c):
        base(c, what, .94); badge(c, mark, color, **kw)

mail_with("mail-forward", RIGHT, "blue")
mail_with("mail-mark-important", BANG, "red")
mail_with("mail-mark-junk", CROSS, "red")
mail_with("mail-mark-notjunk", CHECK, "green")
mail_with("mail-mark-unread", star(0, 0, .74, .32, soft=.03), "orange", x=.62, y=.42, r=.36)
mail_with("mail-reply-sender", BACK, "blue")
mail_with("mail-replied", BACK, "blue", open_mail)
mail_with("mail-send-receive", moved(spin_arrows(), 0, 0, 1.12), "blue")
icon("mail-mark-read", "mail-read")(open_mail)

@icon("mail-reply-all")
def reply_all(c):
    draw(c, mail, -.18, .24, .76, -.6); draw(c, mail, .04, -.04, .8, .2); badge(c, BACK, "blue", z=1.2)

@icon("mail-send")
def send(c):
    draw(c, mail, .24, 0, .76)
    m = Model(c, 0, 0, 0)
    for y, a, b in ((.3, -.92, -.56), (0, -.98, -.6), (-.3, -.86, -.54)):
        m.tube([(a, y, .1), (b, y, .1)], .055, "blue")


# ---------------------------------------------------------------- the session

plated("system-shutdown", union(ringed(0, -.06, .46, .2).difference(rbox(-.22, .1, .22, .8, .001)), rbox(-.1, -.02, .1, .66, .06)), "red")
plated("system-reboot", union(arrow(arc(0, -.06, .47, .47, 58, -208), .2, .54, .32), rbox(-.1, .0, .1, .68, .06)), "orange")

@icon("system-log-out")
def log_out(c):
    draw(c, "🚪", -.2, .04, .92); arrow_out(c, RIGHT, "blue", .46, -.16, .52, .9)

@icon("application-exit")
def leave(c):
    base(c, window, .94); badge(c, moved(RIGHT, .02, 0, 1.05))

@icon("system-lock-screen")
def lock_screen(c):
    base(c, lambda c: monitor(c, [(rbox(-.8, -.5, .8, .5, .01), "#2C3A78")]), .96)
    padlock(Gear(c, .46, -.42, .8, (4, -14, 0), 1), 0, 0, 0, .56)

@icon("system-run")
def run(c):
    base(c, "⚙️", .94); badge(c, poly((-.34, .54), (-.34, -.54), (.58, 0), r=.05))


# ---------------------------------------------------------------- windows and views

CORNER = arrow([(.02, .02), (.3, .3)], .2, .56, .36)
plated("view-fullscreen", union(*[rotated(moved(CORNER, .06, .06), a) for a in range(0, 360, 90)]))
plated("view-restore", union(*[rotated(moved(rotated(CORNER, 180, (.33, .33)), .06, .06), a) for a in range(0, 360, 90)]))

def bars(widths):
    return union(*[rbox(-.66, .415-i*.3, -.66+w, .585-i*.3, .05) for i, w in enumerate(widths)])

plated("view-sort-ascending", union(bars((.24, .4, .56, .72)), moved(DOWN, .42, .04, .76)), "blue")
plated("view-sort-descending", union(bars((.72, .56, .4, .24)), moved(DOWN, .42, .04, .76)), "blue")
plated("window-close", CROSS, "red")


def zoom(name, mark, color):
    @icon(name)
    def fn(c):
        magnifier(c, 1)
        Gear(c, -.2, .2, .22, (0, -10, 0), .52).slab(mark() if callable(mark) else mark, .2, paint(color), bevel=.06)

zoom("zoom-in", PLUS, "blue")
zoom("zoom-out", MINUS, "blue")
zoom("zoom-original", lambda: text("1:1", 0, 0, .72, 1.5), "blue")
zoom("zoom-fit-best", union(*[rotated(union(rbox(.26, .56, .74, .74, .05), rbox(.56, .26, .74, .74, .05)), a) for a in range(0, 360, 90)]), "blue")
