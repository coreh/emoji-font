"""Drawings that only the names of Material Symbols and Segoe Fluent Icons need; other-names.txt says which. Their own names follow the same pattern."""
from . import family, resolve, symbol
from .documents import notes
from .kit import light
from .marks import ARCS, fan, lettered, mark, put, written
from .ui import *

GREY, BLUE = "grey", "blue"


# ---------------------------------------------------------------- arrows

BRACKET = stroke([(-.62, -.22), (-.62, -.62), (.62, -.62), (.62, -.22)], .2)
DROP = arrow([(0, .66), (0, -.02)], .22, .66, .42)
TO_TRAY = {"arrow.down.tray": DROP, "arrow.up.tray": moved(rotated(DROP, 180), 0, .4)}
for _n, _g in TO_TRAY.items():
    duo(_n, lambda g=_g: [(BRACKET, GREY), (g, BLUE)], mark=True)
duo("checkmark.tray", lambda: [(BRACKET, GREY), (moved(TICK, 0, .16, .8), "green")], mark=True)
DOOR = stroke([(-.02, .7), (.62, .7), (.62, -.7), (-.02, -.7)], .2)
duo("arrow.right.to.door", lambda: [(DOOR, GREY), (moved(STRAIGHT, -.24, 0, .82), BLUE)], mark=True)
put("chevron.down.chevron.up", lambda: union(moved(rotated(CHEVRON, -90), 0, .44, .72), moved(rotated(CHEVRON, 90), 0, -.44, .72)))
put("checkmark.2", lambda: union(moved(TICK, -.26, 0, .84), moved(TICK, .3, 0, .84).difference(moved(TICK, -.26, 0, .84).buffer(.1))))
CORNER = union(stroke([(-.12, .6), (-.6, .6), (-.6, .12)], .19))
put("corners.out", lambda: union(CORNER, rotated(CORNER, 180)))
put("corners.in", lambda: union(moved(rotated(CORNER, 180), -.68, .68, .8), moved(CORNER, .68, -.68, .8)))
duo("text.wrap", lambda: [(bar(-.76, .56, .76, .16), GREY), (bar(-.76, -.56, -.2, .16), GREY), (arrow([(-.76, 0), (.44, 0), *arc(.44, -.28, .28, .28, 90, -90), (.3, -.56)], .16, .52, .36), BLUE)])
duo("arrow.bent.missed", lambda: [(arrow([(-.76, .34), (-.1, -.3), (.34, .14)], .2, .6, .4), "red")], mark=True)
duo("arrow.right.cloverleaf", lambda: [(arrow([(-.1, -.7), (-.1, -.1), *arc(-.34, .1, .3, .3, -40, -320), (.3, .1)], .2, .6, .4), BLUE)])
duo("line.3.decrease.leading", lambda: [(bar(-.76, .5, .76, .2), BLUE), (bar(-.76, 0, .3, .2), BLUE), (bar(-.76, -.5, -.16, .2), BLUE)], mark=True)
duo("line.2.horizontal", lambda: [(bar(-.76, .2, .76, .2), BLUE), (bar(-.76, -.2, .76, .2), BLUE)], mark=True)
put("grip.vertical", lambda: union(*[ell(x, y, .14) for x in (-.22, .22) for y in (-.5, 0, .5)]))
put("grip.horizontal", lambda: union(*[ell(y, x, .14) for x in (-.22, .22) for y in (-.5, 0, .5)]))
duo("line.style", lambda: [(bar(-.8, .56, .8, .17), BLUE), *[(bar(x, .0, x+.42, .17), BLUE) for x in (-.8, -.21, .38)], *[(ell(x, -.56, .1), BLUE) for x in np.linspace(-.7, .7, 5)]])
duo("polyline", lambda: [(stroke([(-.74, -.4), (-.24, .2), (.2, -.12), (.74, .5)], .15), GREY), *[(ell(x, y, .17), BLUE) for x, y in ((-.74, -.4), (-.24, .2), (.2, -.12), (.74, .5))]])


# ---------------------------------------------------------------- letters and short words

WORDS = {"10k": "10K", "gif": "GIF", "lte": "LTE", "lte.plus": "LTE+", "hplus": "H+", "4gplus": "4G+", "hdr": "HDR", "raw": "RAW", "html": "HTML", "css": "CSS", "php": "PHP", "sql": "SQL", "http": "HTTP", "json": "JSON",
         "rtt": "RTT", "tty": "TTY", "atm": "ATM", "az": "AZ", "brackets": "[ ]", "ad": "Ad", "new": "NEW", "cc": "CC", "av1": "AV1", "avc": "AVC", "hevc": "HEVC", "nat": "NAT", "ios": "iOS", "md": "M↓",
         **{f"{n}g": f"{n}G" for n in range(3, 6)}, **{f"{n}k": f"{n}K" for n in range(1, 10)}, **{f"{n}k.plus": f"{n}K+" for n in range(1, 10)}, **{f"h{n}": f"H{n}" for n in range(1, 7)},
         **{f"{n}mp": f"{n}MP" for n in (2, 3, 5, 7, 8, 9, *range(10, 25), 50)}, **{f"{n}x": f"{n}×" for n in ("1", "2", "0.5", "1.5", "0.2", "0.7", "1.2", "1.7", "0.25", "0.75", "1.25", "1.75")},
         "aminus": "A−", "aplus": "A+", "minus1": "−1", "minus2": "−2", "plus1": "+1", "plus2": "+2"}
for _n, _t in WORDS.items():
    put(f"letters.{_n}", lambda t=_t: text(t, 0, 0, .96 if len(t) == 2 else .8, 1.56))
LETTER_A = text("A", 0, .22, 1.0)
duo("a.bar", lambda: [(LETTER_A, "royal"), (bar(-.6, -.68, .6, .26), "red")])
duo("a.slash", lambda: [(text("T", 0, 0, 1.3), "royal"), (stroke([(-.66, .66), (.66, -.66)], .15), "red", .08)])
duo("abc.letterspacing", lambda: [(text("AB", 0, .24, .86, 1.5), "royal"), (arrow([(-.36, -.58), (.36, -.58)], .15, .44, .32, both=True), BLUE)])
duo("a.overline", lambda: [(text("O", 0, -.16, 1.06), "royal"), (bar(-.5, .76, .5, .15), BLUE)])
duo("a.squiggle", lambda: [(text("U", 0, .16, 1.0), "royal"), (stroke([(x, -.68+.08*math.sin(x*16)) for x in np.linspace(-.6, .6, 60)], .12), "red")])
duo("az.arrow.down", lambda: [(text("A", -.44, .44, .72), "royal"), (text("Z", -.44, -.44, .72), "royal"), (arrow([(.44, .74), (.44, -.4)], .17, .56, .4), BLUE)])
duo("text.append.heading", lambda: [(rbox(-.8, .34, .8, .7, .07), BLUE), (bar(-.8, 0, .8, .16), GREY), (bar(-.8, -.34, .8, .16), GREY), (bar(-.8, -.68, .2, .16), GREY)])
duo("password", lambda: [*[(moved(MARKS["asterisk"](), x, .14, .44), "dark") for x in (-.64, 0, .64)], (bar(-.94, -.5, .94, .17), BLUE)])
duo("password.dots", lambda: [*[(ell(x, .1, .17), "dark") for x in (-.66, -.22, .22, .66)], (bar(-.94, -.44, .94, .15), BLUE)])
duo("highlighted.word", lambda: [(rbox(-.94, -.44, .94, .44, .1), "gold"), (text("ab", 0, .02, .7, 1.3), "dark", .1)])


# ---------------------------------------------------------------- borders of a table cell

def border(solid):
    """A window of four cells; the named lines are drawn through, the others dotted."""
    at = {"left": (-.7, 1), "center": (0, 1), "right": (.7, 1), "top": (.7, 0), "middle": (0, 0), "bottom": (-.7, 0)}
    spots = {(round(x, 2), round(y, 2)) for x in np.linspace(-.7, .7, 7) for y in (-.7, 0, .7)} | {(round(y, 2), round(x, 2)) for x in np.linspace(-.7, .7, 7) for y in (-.7, 0, .7)}
    lines_ = [rbox(p-.09, -.79, p+.09, .79, .05) if up else rbox(-.79, p-.09, .79, p+.09, .05) for p, up in (at[k] for k in solid)]
    full = union(*lines_) if lines_ else None
    rest = [ell(x, y, .07) for x, y in spots if full is None or not full.buffer(.03).intersects(ell(x, y, .07))]
    return [(full, BLUE)]*bool(lines_) + [(union(*rest), GREY)]*bool(rest)


OUTER = ("left", "right", "top", "bottom")
for _n, _s in {"none": (), "all": (*OUTER, "center", "middle"), "outer": OUTER, "inner": ("center", "middle"), "horizontal": ("middle",), "vertical": ("center",), **{k: (k,) for k in OUTER}}.items():
    duo(f"border.{_n}", lambda s=_s: border(s))


# ---------------------------------------------------------------- controls, windows, panels

def toggle(c, on):
    m = Model(c, 0, 0, 0, TILT, 1)
    m.slab(rbox(-1, -.56, 1, .56, .56), .26, paint(BLUE if on else "slate"), bevel=.08)
    if not on:
        m.slab(rbox(-.87, -.43, .87, .43, .43), .1, "white", z=.11, bevel=.03)
    m.slab(ell(.44 if on else -.44, 0, .4 if on else .3), .22, "white" if on else paint("slate"), z=.14, bevel=.06)


symbol("toggle.on")(lambda c: toggle(c, True))
symbol("toggle.off")(lambda c: toggle(c, False))
TRIO = lambda: [(moved(poly((0, .46), (.5, -.4), (-.5, -.4), r=.05), 0, .46, .92), BLUE), (rbox(-.84, -.84, -.1, -.1, .08), "green"), (ell(.47, -.47, .39), "red")]
duo("triangle.square.circle", TRIO)
TILES = lambda: [(rbox(-.84, -.06, -.08, .84, .1), BLUE), (rbox(-.84, -.84, -.08, -.22, .1), BLUE), (rbox(.08, .22, .84, .84, .1), BLUE), (rbox(.08, -.84, .84, .06, .1), BLUE)]
duo("tiles", TILES, mark=True)
duo("tiles.plus", lambda: [*TILES()[:3], (moved(MORE, .46, -.4, .6), "green")])
duo("rows.3", lambda: [(rbox(-.84, y-.2, .84, y+.2, .09), BLUE) for y in (.58, 0, -.58)], mark=True)
duo("rows.bullets", lambda: [(rbox(-.84, y-.18, -.48, y+.18, .07), BLUE) for y in (.56, 0, -.56)] + [(rbox(-.32, y-.18, .84, y+.18, .07), GREY) for y in (.56, 0, -.56)])
duo("carousel", lambda: [(rbox(-.46, -.6, .46, .6, .09), BLUE), (rbox(-.94, -.42, -.6, .42, .07), GREY), (rbox(.6, -.42, .94, .42, .07), GREY)])
duo("kanban", lambda: [(rbox(-.84, -.84, -.34, .84, .08), BLUE), (rbox(-.25, -.1, .25, .84, .08), "green"), (rbox(.34, -.44, .84, .84, .08), "gold")])
duo("quilt", lambda: [(rbox(-.9, -.66, -.38, .66, .08), BLUE), (rbox(-.28, .06, .9, .66, .08), "green"), (rbox(-.28, -.66, .26, -.06, .08), "gold"), (rbox(.36, -.66, .9, -.06, .08), "red")])
panel("window.page", RECT, lambda: [(rbox(-.78, .2, .78, .5, .04), BLUE), (rbox(-.78, -.5, .1, .08, .04), GREY), (rbox(.22, -.5, .78, .08, .04), GREY)])
panel("window.tab", RECT, lambda: [(rbox(.0, .2, .8, .54, .05), BLUE)])
panel("bottom.panel.open", RECT, lambda: [(rbox(-.8, -.54, .8, -.14, .05), BLUE)])
panel("top.panel.open", RECT, lambda: [(rbox(-.8, .14, .8, .54, .05), BLUE)])


# ---------------------------------------------------------------- funnel, file operations

FUNNEL = poly((-.78, .72), (.78, .72), (.17, -.08), (.17, -.62), (-.17, -.82), (-.17, -.08), r=.05)
put("funnel", lambda: FUNNEL)


def page_with(c, layers):
    draw(c, resolve("document"), 0, 0, 1)
    lay(Model(c, -.02, -.16, .34, TILT, .5), layers, 0, .12)


symbol("doc.music")(lambda c: page_with(c, [(text("♪", 0, 0, 1.3), BLUE)]))
symbol("doc.video")(lambda c: page_with(c, [(moved(TRIANGLE, 0, 0, 1.1), BLUE)]))
symbol("doc.photo")(lambda c: page_with(c, [(moved(HILLS, 0, -.1, 1.0), "green"), (ell(.3, .5, .18), "gold")]))
symbol("doc.person")(lambda c: page_with(c, [(moved(PERSON, 0, 0, 1.0), BLUE)]))
symbol("doc.list")(lambda c: page_with(c, listed_small()))


def listed_small():
    return [(ell(-.62, y, .12), BLUE) for y in (.5, 0, -.5)] + [(bar(-.34, y, .74, .17), GREY) for y in (.5, 0, -.5)]


symbol("folder.stack")(lambda c: (draw(c, resolve("folder"), .16, .2, .84, -.6), draw(c, resolve("folder"), -.12, -.14, .84, .5)))


# ---------------------------------------------------------------- calendars

HEAD = "#EC4632"
CELLS = [(x, y) for y in (.12, -.2, -.52) for x in (-.51, -.17, .17, .51)]
for _n, _m in {"day": [(rbox(-.62, -.64, .62, .2, .05), INKS["blue"])],
               "week": [(rbox(x-.14, -.64, x+.14, .2, .04), INKS["blue"]) for x in (-.5, -.165, .165, .5)],
               "month": [(rbox(x-.11, y-.1, x+.11, y+.1, .03), INKS["blue"]) for x, y in CELLS],
               "single": [(rbox(.1, -.6, .56, -.14, .05), INKS["blue"])],
               "list": [(print_lines(-.56, .56, (.08, -.22, -.52), .1, .13), INKS["blue"])]}.items():
    symbol(f"calendar.{_n}")(lambda c, g=_m: notes(c, g))


# ---------------------------------------------------------------- radio, batteries

panel("cast", RECT, over=lambda: [(moved(union(*[stroke(arc(0, 0, r, r, 0, 90), .15) for r in (.3, .58)], ell(0, 0, .14)), -.84, -.58), BLUE)])
put("rss", lambda: union(ell(-.48, -.48, .18), *[stroke(arc(-.6, -.6, r, r, 2, 88), .22) for r in (.66, 1.12)]))


@family(r"wifi\.bars\.([0-3])")
def wifi_bars(c, m):
    n = int(m[1])
    at = lambda g: moved(g, 0, 0, 1.1)
    k = union(*[stroke(arc(0, -.44, r, r, 45, 135), .19) for r in (.44, .78, 1.1)[n:]]) if n < 3 else None
    glyph(c, [(at(fan(n)), BLUE)] + ([(at(k), GREY)] if k else []))


@family(r"signal\.bars\.([0-5])")
def signal_bars(c, m):
    lay(Model(c, 0, 0, 0, (-8, 12, 0)), [(rbox(-.9+i*.38, -.72, -.62+i*.38, -.36+i*.28, .05), BLUE if i < int(m[1]) else GREY) for i in range(5)])


@family(r"battery\.vertical\.(\d+)(\.bolt)?")
def battery_upright(c, m):
    q = int(m[1])/100
    cell(c, q, "red" if q <= .25 else "orange" if q <= .5 else "green")
    if m[2]:
        Model(c, 0, -.06, .62, TILT, .62).slab(MARKS["bolt"](), .16, paint("gold"), bevel=.05)


# ---------------------------------------------------------------- charts

AXES = (stroke([(-.8, .8), (-.8, -.76), (.86, -.76)], .15), "slate")
duo("chart.area", lambda: [(poly((-.8, -.7), (-.8, .0), (-.3, .46), (.1, .06), (.8, .7), (.8, -.7), r=.02), BLUE), (bar(-.9, -.78, .9, .15), "slate")])
duo("chart.candlestick", lambda: [(union(rbox(-.68, -.5, -.3, .34, .05), rbox(-.55, -.84, -.43, .7, .04)), "green"), (union(rbox(.3, -.16, .68, .56, .05), rbox(.43, -.6, .55, .88, .04)), "red")])
duo("chart.bubble", lambda: [(ell(.24, .34, .5), BLUE), (ell(-.5, -.34, .36), "green"), (ell(.26, -.6, .24), "gold")])
duo("chart.line.stacked", lambda: [(stroke([(-.84, -.1), (-.3, .46), (.14, .06), (.84, .7)], .17), BLUE), (stroke([(-.84, -.7), (-.3, -.16), (.14, -.54), (.84, .06)], .17), "gold")])
duo("chart.line", lambda: [(stroke([(-.84, -.46), (-.3, .14), (.14, -.24), (.84, .54)], .2), BLUE)], mark=True)
duo("chart.bar.stacked", lambda: [(rbox(x-.2, y0, x+.2, y1, .04), k) for x, a, b in ((-.58, -.3, .1), (0, .0, .74), (.58, -.4, .3)) for y0, y1, k in ((-.8, a-.03, BLUE), (a+.03, b, "gold"))])
duo("chart.waterfall", lambda: [(rbox(x-.17, a, x+.17, b, .04), k) for x, a, b, k in ((-.69, -.8, -.1, BLUE), (-.23, -.1, .4, "green"), (.23, .0, .4, "red"), (.69, 0, .8, "green"))])
for _n, _r in (("large", .36), ("small", .56)):
    duo(f"donut.{_n}", lambda r=_r: [(ell(0, 0, .9).difference(ell(0, 0, r)).difference(rotated(rbox(0, -.05, 1, .05, .001), a) .union(rotated(rbox(0, -.05, 1, .05, .001), b))).intersection(wedge(a, b)), k)
                                     for a, b, k in ((90, 330, BLUE), (-30, 90, "gold"))])


def wedge(a, b):
    return Polygon([(0, 0), *[(2*math.cos(t), 2*math.sin(t)) for t in np.radians(np.linspace(a, b, 40))]])


duo("tree.boxes", lambda: [(stroke([(-.4, .0), (.1, 0)], .12), GREY), (stroke([(.5, .56), (.1, .56), (.1, -.56), (.5, -.56)], .12), GREY), (rbox(-.92, -.26, -.36, .26, .07), BLUE), (rbox(.38, .3, .92, .82, .07), BLUE), (rbox(.38, -.82, .92, -.3, .07), BLUE)])
duo("hub", lambda: [(union(*[stroke([(0, 0), (.68*math.cos(a), .68*math.sin(a))], .11) for a in np.radians(range(90, 450, 72))]), GREY), (ell(0, 0, .28), BLUE), *[(ell(.72*math.cos(a), .72*math.sin(a), .19), BLUE) for a in np.radians(range(90, 450, 72))]])
duo("vertical.timeline", lambda: [(rbox(-.56, -.8, -.44, .8, .05), GREY)] + [(ell(-.5, y, .17), BLUE) for y in (.6, 0, -.6)] + [(bar(-.1, y, .8, .18), GREY) for y in (.6, 0, -.6)])


# ---------------------------------------------------------------- pictures

@symbol("photos.grid")
def quarters(c):
    lay(pane(c, SQ, []), [(rbox(-.66, .06, -.06, .66, .05), BLUE), (rbox(.06, .06, .66, .66, .05), "green"), (rbox(-.66, -.66, -.06, -.06, .05), "gold"), (rbox(.06, -.66, .66, -.06, .05), "red")], .13, .1)


duo("dots.blur", lambda: [(ell(x*.36, y*.36, .15-.032*math.hypot(x, y)), BLUE) for x in range(-2, 3) for y in range(-2, 3)])
