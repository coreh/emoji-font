"""Pictures of toolbars. Wine keeps them side by side in bitmaps that are built into its libraries: 16, 24 or 32 pixels each.

The drawings here are for these few sizes only: seen straight from the front, with strokes of two pixels or more of the smallest.
STRIPS maps a path in Wine's source tree to its size and pictures, from left to right; "." is an empty place.
"""
from icons.kit import *
from icons.files import cog
from . import drawing



DEEP, SOFT, RIM = "#56607F", "#8E98B6", "#93A3CB"        # dark parts, lines of text, the edge of white paper on a light toolbar


def flat(c, x=0, y=0, z=0.0, s=1.0):
    return Gear(c, x, y, z, (0, 0, 0), s)


def solid(name, g, color="blue"):
    drawing(name)(lambda c: flat(c).slab(g, .3, paint(color), bevel=.09))


# ---------------------------------------------------------------- arrows

FORTH = poly((-.92, .27), (.02, .27), (.02, .8), (.94, 0), (.02, -.8), (.02, -.27), (-.92, -.27), r=.05)
TURN = union(stroke([(-.3, .36), (.2, .36), *arc(.2, -.14, .5, .5, 90, -90), (-.42, -.64)], .36), poly((-.24, .98), (-.24, -.26), (-.98, .36), r=.05))

solid("bar-forward", FORTH)
solid("bar-back", rotated(FORTH, 180))
solid("bar-up", rotated(FORTH, 90))
solid("bar-undo", TURN)
solid("bar-redo", affinity.scale(TURN, -1, 1, origin=(0, 0)))
solid("bar-link", moved(FORTH, 0, 0, .84))
solid("bar-link-off", moved(FORTH, 0, 0, .84), "#B4BBD0")


def round_arrows(r=.62, w=.3):
    out = []
    for a in (0, 180):
        tip = np.radians(26)
        out.append(rotated(union(stroke(arc(0, 0, r, r, 160, 52), w), moved(rotated(poly((-.4, 0), (.4, 0), (0, .5), r=.03), 222), r*np.cos(tip+.42), r*np.sin(tip+.42))), a))
    return union(*out)


solid("bar-refresh", round_arrows())


@drawing("bar-sync")
def sync(c):
    """The help viewer looks up its page in the table of contents."""
    m = flat(c)
    m.slab(moved(FORTH, -.42, .5, .56), .3, paint("blue"), bevel=.08)
    m.slab(moved(rotated(FORTH, 180), .42, -.5, .56), .3, paint("blue"), bevel=.08)


@drawing("bar-stop")
def stop(c):
    m = flat(c)
    m.slab(rotated(poly(*[(.96*np.cos(a), .96*np.sin(a)) for a in np.radians(np.arange(0, 360, 45))], r=.03), 22.5), .3, paint("red"), bevel=.08)
    m.slab(moved(CROSS, 0, 0, .82), .16, white_on("red"), z=.16, bevel=.05)


# ---------------------------------------------------------------- pages and tools

def lens(c, x=0.0, y=0.0, s=1.0, z=0.0, turn=0):
    m = Gear(c, x, y, z, (0, 0, turn), s)
    m.slab(stroke([(.3, -.3), (.78, -.78)], .34), .3, "red", z=-.04, bevel=.1)
    m.slab(ell(-.2, .2, .7), .24, "steel", bevel=.08)
    m.slab(ell(-.2, .2, .46), .12, T("#BFE0FA"), z=.1, bevel=.04)


drawing("bar-find")(lens)


@drawing("bar-replace")
def replace(c):
    """The handle points the other way, to leave a place for the arrows."""
    lens(c, .04, .1, .9, turn=-90)
    draw(c, lambda c: flat(c).slab(round_arrows(.6, .36), .3, paint("blue"), bevel=.08), .5, -.48, .6, .9)


def paper(m, x0, y0, x1, y1, z=0.0, lines=()):
    """A white sheet with an edge that shows on a light toolbar; lines are (x0, y, x1)."""
    m.slab(rbox(x0, y0, x1, y1, .1), .18, T(RIM), z=z, bevel=.04)
    m.slab(rbox(x0+.1, y0+.1, x1-.1, y1-.1, .04), .12, "white", z=z+.06, bevel=.02)
    if lines:
        m.slab(union(*[rbox(a, y-.07, b, y+.07, .03) for a, y, b in lines]), .06, paint("blue"), z=z+.13, bevel=.02)


@drawing("bar-document")
def document(c):
    paper(flat(c), -.74, -.94, .74, .94, lines=[(-.42, .5, .1), (-.42, .14, .42), (-.42, -.22, .42), (-.42, -.58, .2)])


@drawing("bar-new")
def new(c):
    paper(flat(c, -.12, .04), -.74, -.92, .74, .92)
    badge(c, PLUS, "blue", x=.52, y=-.5, r=.48, z=.8)


@drawing("bar-copy")
def copy(c):
    m = flat(c)
    paper(m, -.94, -.4, .26, .94, lines=[(-.66, .62, -.02)])
    paper(m, -.3, -.94, .94, .5, z=.3, lines=[(-.02, .14, .64), (-.02, -.22, .64), (-.02, -.58, .3)])


@drawing("bar-preview")
def preview(c):
    paper(flat(c, -.18, 0), -.74, -.94, .74, .94, lines=[(-.42, .5, .2), (-.42, .14, .0)])
    draw(c, lens, .38, -.32, .72, .9)


@drawing("bar-properties")
def properties(c):
    paper(flat(c, -.18, 0), -.74, -.94, .74, .94, lines=[(-.42, .5, .2), (-.42, .14, .0)])
    draw(c, lambda c: flat(c).slab(cog(1.0), .3, paint("slate"), bevel=.07), .46, -.42, .6, .9)


@drawing("bar-help")
def whats_this(c):
    """The pointer that asks what a thing is."""
    m = flat(c)
    m.slab(poly((-.96, .9), (-.96, -.62), (-.62, -.32), (-.4, -.84), (-.12, -.72), (-.34, -.2), (.1, -.2), r=.03), .24, T(DEEP), bevel=.06)
    m.slab(text("?", .56, .06, 1.6, bold=.05), .3, paint("blue"), z=.1, bevel=.08)


# ---------------------------------------------------------------- how a folder is shown

def tiles(c, places, s):
    """Small pages, each on its label."""
    m = flat(c)
    for x, y in places:
        m.slab(moved(rbox(-.5, -.5, .5, .5, .12), x, y, s), .24, paint("blue"), bevel=.06)


@drawing("bar-large-icons")
def large(c):
    tiles(c, [(x, y) for x in (-.5, .5) for y in (-.5, .5)], .78)


def rows(c, places, dot, long, w=.2):
    m = flat(c)
    for x, y in places:
        m.slab(moved(rbox(-.5, -.5, .5, .5, .12), x, y, dot), .24, paint("blue"), bevel=.06)
        m.slab(rbox(x+dot/2+.1, y-w/2, x+dot/2+.1+long, y+w/2, .05), .2, T(SOFT), bevel=.05)


drawing("bar-small-icons")(lambda c: rows(c, [(-.76, .56), (.2, .56), (-.76, 0), (.2, 0), (-.76, -.56), (.2, -.56)], .34, .4))
drawing("bar-list")(lambda c: rows(c, [(-.74, .6), (-.74, 0), (-.74, -.6)], .4, 1.34))


@drawing("bar-details")
def details(c):
    m = flat(c)
    m.slab(rbox(-.94, -.88, .94, .88, .08), .16, "white", bevel=.04)
    m.slab(rbox(-.94, .44, .94, .88, .08), .22, paint("blue"), z=.03, bevel=.05)
    for y in (.13, -.27, -.67):
        m.slab(rbox(-.76, y-.07, -.3, y+.07, .03), .06, paint("blue"), z=.09, bevel=.02)
        m.slab(rbox(-.14, y-.07, .76, y+.07, .03), .06, T(SOFT), z=.09, bevel=.02)



def falling(c):
    flat(c).slab(rotated(poly((-.92, .16), (.3, .16), (.3, .42), (.92, 0), (.3, -.42), (.3, -.16), (-.92, -.16), r=.03), -90).buffer(0), .28, paint("blue"), loc=(.62, 0, 0), bevel=.07)


@drawing("bar-sort-name")
def by_name(c):
    falling(c)
    m = flat(c)
    m.slab(text("A", -.44, .54, .72, bold=.03), .28, paint("blue"), bevel=.06)
    m.slab(text("Z", -.44, -.54, .72, bold=.03), .28, T(DEEP), bevel=.06)


@drawing("bar-sort-size")
def by_size(c):
    falling(c)
    m = flat(c)
    m.slab(rbox(-.66, .5, -.22, .92, .06), .26, paint("gold"), bevel=.06)
    m.slab(rbox(-.94, -.92, .06, .26, .1), .26, paint("gold"), bevel=.08)


@drawing("bar-sort-date")
def by_date(c):
    falling(c)
    m = flat(c, -.4, 0)
    paper(m, -.56, -.62, .56, .62)
    m.slab(rbox(-.56, .2, .56, .62, .08), .24, paint("red"), z=.03, bevel=.05)
    m.slab(union(*[rbox(x-.1, y-.1, x+.1, y+.1, .02) for x in (-.2, .2) for y in (-.02, -.32)]), .06, T(DEEP), z=.14, bevel=.02)


@drawing("bar-sort-type")
def by_type(c):
    """A picture and a text."""
    falling(c)
    m = flat(c, -.42, 0)
    paper(m, -.52, .06, .52, .92)
    m.slab(rbox(-.38, .2, .38, .78, .03), .06, T("#8CC8F8"), z=.13, bevel=.02)
    m.slab(poly((-.38, .2), (-.1, .56), (.08, .36), (.2, .46), (.38, .2), r=.01), .06, "green", z=.16, bevel=.02)
    paper(m, -.52, -.92, .52, -.08)
    m.slab(union(rbox(-.36, -.38, .36, -.24, .03), rbox(-.36, -.72, .2, -.58, .03)), .06, T(DEEP), z=.13, bevel=.02)


def shared_drive(c):
    """A drive on a cable."""
    m = flat(c)
    m.slab(rbox(-.94, -.14, .94, .66, .12), .4, "steel", bevel=.1)
    m.slab(rbox(-.74, .06, .1, .26, .04), .08, T(DARK), z=.2, bevel=.02)
    m.slab(ell(.62, .16, .13), .08, "green", z=.2, bevel=.03)
    m.slab(union(rbox(-.94, -.8, .94, -.58, .06), rbox(-.11, -.7, .11, -.1, .02)), .2, paint("slate"), z=-.06, bevel=.05)
    m.slab(rbox(-.3, -.92, .3, -.46, .08), .28, paint("blue"), bevel=.06)


@drawing("bar-connect")
def connect(c):
    shared_drive(c)
    badge(c, PLUS, "blue", x=.56, y=-.48, r=.48, z=1.0)


@drawing("bar-disconnect")
def disconnect(c):
    shared_drive(c)
    badge(c, CROSS, "red", x=.56, y=-.48, r=.48, z=1.0)


# ---------------------------------------------------------------- places, panels

STAR = poly(*[((.98 if i % 2 == 0 else .46)*np.sin(i*np.pi/5), (.98 if i % 2 == 0 else .46)*np.cos(i*np.pi/5)-.06) for i in range(10)], r=.05)
solid("bar-favorites", STAR, "gold")


@drawing("bar-favorites-add")
def add_favorite(c):
    draw(c, lambda c: flat(c).slab(STAR, .3, paint("gold"), bevel=.09), -.1, .1, .92)
    badge(c, PLUS, "blue", x=.54, y=-.5, r=.46, z=.8)


def panel(c, mark=None):
    m = flat(c)
    m.slab(rbox(-.94, -.8, .94, .8, .1), .24, paint("blue"), bevel=.07)
    m.slab(rbox(-.1, -.56, .72, .56, .04), .08, "white", z=.1, bevel=.02)
    m.slab(rbox(-.72, -.56, -.32, .56, .04), .08, T("#CFE2FB"), z=.1, bevel=.02)


drawing("bar-panel")(panel)


def panel_moves(c, show):
    m = flat(c)
    m.slab(rbox(-.94, -.8, .94, .8, .1), .2, paint("blue"), bevel=.07)
    m.slab(rbox(-.3, -.56, .72, .56, .04), .08, "white", z=.08, bevel=.02)
    m.slab(rbox(-.72, -.56, -.5, .56, .04), .08, T("#CFE2FB"), z=.08, bevel=.02)
    m.slab(moved(FORTH if show else rotated(FORTH, 180), .16, 0, .52), .2, paint("blue"), z=.2, bevel=.05)


drawing("bar-panel-show")(lambda c: panel_moves(c, True))
drawing("bar-panel-hide")(lambda c: panel_moves(c, False))


# ---------------------------------------------------------------- text

solid("bar-bold", text("B", 0, 0, 1.7, bold=.1))
solid("bar-italic", union(rbox(-.12, .56, .82, .86, .05), rbox(-.82, -.86, .12, -.56, .05), poly((.14, .7), (.54, .7), (-.14, -.7), (-.54, -.7), r=.02)))


@drawing("bar-underline")
def underline(c):
    m = flat(c)
    m.slab(text("U", 0, .26, 1.32, bold=.06), .3, paint("blue"), bevel=.08)
    m.slab(rbox(-.8, -.94, .8, -.7, .05), .3, paint("blue"), bevel=.07)


@drawing("bar-text-color")
def text_color(c):
    m = flat(c)
    m.slab(text("A", 0, .32, 1.24, bold=.05), .3, paint("blue"), bevel=.08)
    for i, k in enumerate(("red", "gold", "green")):
        m.slab(rbox(-.87+i*.6, -.94, -.87+i*.6+.54, -.54, .05), .3, paint(k), bevel=.07)


def lines(side):
    g = []
    for i, w in enumerate((1.8, 1.14, 1.8, 1.14)):
        x = {"left": -.9, "center": -w/2, "right": .9-w}[side]
        g.append(rbox(x, .68-i*.46-.13, x+w, .68-i*.46+.13, .05))
    return union(*g)


for _side in ("left", "center", "right"):
    solid(f"bar-align-{_side}", lines(_side))

STD = ["edit-cut", "bar-copy", "edit-paste", "bar-undo", "bar-redo", "edit-delete", "bar-new", "document-open", "document-save", "bar-preview",
       "bar-properties", "bar-help", "bar-find", "bar-replace", "document-print"]
VIEW = ["bar-large-icons", "bar-small-icons", "bar-list", "bar-details", "bar-sort-name", "bar-sort-size", "bar-sort-date", "bar-sort-type", "bar-up",
        "bar-connect", "bar-disconnect", "folder-new"]
HIST = ["bar-back", "bar-forward", "bar-favorites", "bar-favorites-add", "bar-panel"]
SHELL_BAR = HIST + STD + VIEW[:2] + [".", "bar-details"] + VIEW[4:] + ["bar-list"] + ["."]*4 + ["bar-large-icons", "bar-small-icons", ".", "bar-details"] + ["."]*6

STRIPS = {
    "dlls/comctl32/idb_std_small.bmp": (16, STD), "dlls/comctl32/idb_std_large.bmp": (24, STD),
    "dlls/comctl32/idb_view_small.bmp": (16, VIEW), "dlls/comctl32/idb_view_large.bmp": (24, VIEW),
    "dlls/comctl32/idb_hist_small.bmp": (16, HIST), "dlls/comctl32/idb_hist_large.bmp": (24, HIST),
    "dlls/comctl32/idb_cmdlink.bmp": (17, ["bar-link", "bar-link", "bar-link-off"]),
    "dlls/shell32/resources/idb_tb_small.bmp": (16, SHELL_BAR), "dlls/shell32/resources/idb_tb_large.bmp": (24, SHELL_BAR),
    "dlls/ieframe/ietoolbar.bmp": (32, ["bar-back", "bar-forward", "bar-stop", "bar-refresh", "go-home", "document-print"]),
    "dlls/hhctrl.ocx/hhtoolbar.bmp": (24, ["bar-stop", "bar-refresh", "go-home", "bar-sync", "bar-panel-hide", "bar-panel-show"]),
    "dlls/hhctrl.ocx/hhtreeview.bmp": (16, ["bar-document", "folder", "folder-open"]),
    "programs/wordpad/toolbar.bmp": (16, ["x-office-calendar"]),
    "programs/wordpad/formatbar.bmp": (16, ["bar-bold", "bar-italic", "bar-underline", "bar-text-color", "bar-align-left", "bar-align-center", "bar-align-right", "bar-list"]),
}
GREY = {"dlls/shell32/resources/idb_tb_small.bmp", "dlls/shell32/resources/idb_tb_large.bmp"}      # on the grey of old toolbars, without transparency
