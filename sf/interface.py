"""Signs of user interfaces: arrows between things, lists and paragraphs, panels with parts, layers, pointers, connected points."""
from .ui import *

TWINKLE = spark(.74, .3)


# ---------------------------------------------------------------- old and new names

RENAMED = [(r"cursorarrow", "pointer.arrow"), (r"^cursor\.rays", "pointer.arrow.rays"), (r"^doc\.text\.magnifyingglass", "text.page.badge.magnifyingglass"), (r"^doc\.append", "append.page"),
           (r"^doc\.richtext", "richtext.page"), (r"^doc\.questionmark", "questionmark.text.page"), (r"^doc\.text\.image", "richtext.page"), (r"^doc\.plaintext", "text.page"),
           (r"^doc\.text\.below\.ecg", "ecg.text.page"), (r"^chart\.bar\.doc\.horizontal", "chart.bar.horizontal.page"), (r"^(.+)\.doc\.on\.clipboard", r"\1.page.on.clipboard"), (r"\bdoc\b", "document"),
           (r"square\.(\d)\.stack\.3d(.*?)\.(top|middle|bottom)$", r"square.\1.layers.3d\2.\3.filled"), (r"square\.(\d)\.stack\.3d", r"square.\1.layers.3d"),
           (r"^checkerboard\.(\w+)|^(\w+)\.checker(?:ed|board)", lambda m: f"{m[1] or m[2]}.pattern.checkered"), (r"^circle\.bottomrighthalf\.checkered", "circle.bottomrighthalf.pattern.checkered"),
           (r"^rectangle\.inset\.filled(?!$)", "inset.filled.rectangle"), (r"^rectangle\.inset\.(\w+?)(?:\.filled)?$", r"rectangle.\1.inset.filled"),
           (r"^rectangle\.3\.offgrid\.bubble\.left", "rectangle.3.offgrid.bubble"), (r"^rectangle\.3\.group\.bubble\.left", "rectangle.3.group.bubble"),
           (r"arrow\.triangle\.2\.circlepath", "arrow.trianglehead.2.clockwise.rotate.90"), (r"^arrow\.clockwise\.heart", "arrow.trianglehead.clockwise.heart"),
           (r"^envelope\.arrow\.triangle\.branch", "envelope.and.arrow.trianglehead.branch"), (r"shield\.(leading|trailing)half", "shield.half.filled"), (r"filled\.and\.hand", "and.hand"), (r"up\.left\.filled$", "up.left"),
           (r"curvedto\.point(\.filled)?\.bottomright\.up", r"to.point.bottomright\1.curvepath"), (r"point\.filled\.topleft\.down", "point.topleft.filled.down"),
           (r"arrowtriangle\.uturn", "arrow.triangle.uturn"), (r"^square\.on\.square\.intersection", "square.on.square.intersection"), (r"^squareshape\.dotted\.split\.2x2", "squareshape.split.2x2.dotted"),
           (r"^squareshape\.dashed\.squareshape", "squareshape.dotted.squareshape"), (r"^square\.and\.line\.vertical\.square", "square.and.line.vertical.and.square"),
           (r"^inset\.filled\.(circle|square)\.dashed", r"\1.dashed.inset.filled"), (r"^star\.(?:lefthalf|leadinghalf)$", "star.leadinghalf.filled"), (r"stack\.person\.crop", "stack.badge.person.crop"),
           (r"^text\.cursor$|^textbox$", "character.cursor.ibeam"), (r"^flip\.horizontal", "arrow.trianglehead.left.and.right.righttriangle.left.righttriangle.right"),
           (r"^arrow\.left\.and\.right\.righttriangle", "arrow.trianglehead.left.and.right.righttriangle"), (r"^arrow\.up\.and\.down\.righttriangle", "arrow.trianglehead.up.and.down.righttriangle"),
           (r"^fiberchannel", "fibrechannel"), (r"^textformat\.abc", "textformat.characters")]


def renamed(name):
    """The first other spelling of a name that has a picture."""
    for pattern, new in RENAMED:
        other = re.sub(pattern, new, name)
        if other != name and resolve(other):
            return other


@when(r"(.+)", lambda m: renamed(m[0]))
def under_its_new_name(c, m):
    resolve(renamed(m[0]))(c)


under_its_new_name.alias = renamed


# ---------------------------------------------------------------- arrows and lines

OUT = arrow([(.2, 0), (.5, 0)], .2, .62, .38)
IN = moved(rotated(OUT, 180), 1.08)
WEDGE = poly((.2, .36), (.2, -.36), (.8, 0), r=.05)
POST = rbox(-.07, -.7, .07, .7, .05)
for _n, _g, _a in (("arrow.left.and.line.vertical.and.arrow.right", OUT, 0), ("arrow.right.and.line.vertical.and.arrow.left", IN, 0), ("arrow.up.and.line.horizontal.and.arrow.down", OUT, 90),
                   ("arrow.down.and.line.horizontal.and.arrow.up", IN, 90), ("arrowtriangle.left.and.line.vertical.and.arrowtriangle.right", WEDGE, 0),
                   ("arrowtriangle.right.and.line.vertical.and.arrowtriangle.left", moved(rotated(WEDGE, 180), 1.0), 0)):
    duo(_n, lambda g=_g, a=_a: [(rotated(POST, a), "red"), (rotated(union(g, rotated(g, 180)), a), "blue")])

HALF = poly((.1, -.62), (.1, .22), (.62, -.62), r=.04)
FLIP = lambda: [(arrow([(-.18, 0), (.18, 0)], .15, .42, .3, both=True), "green"), (moved(HALF, .02, -.42, 1.1), "blue"), (mirrored(moved(HALF, .02, -.42, 1.1)), "grey")]
duo("arrow.trianglehead.left.and.right.righttriangle.left.righttriangle.right", FLIP)
duo("arrow.trianglehead.up.and.down.righttriangle.up.righttriangle.down", lambda: [(rotated(g, 90), k) for g, k in FLIP()])

BOTH = arrow([(-.36, 0), (.36, 0)], .17, .46, .32, both=True)
duo("arrow.left.and.right.text.vertical", lambda: [(moved(BOTH, 0, .5), "blue")] + [(rbox(x-.08, -.74 if x < .4 else -.3, x+.08, .1, .06), "slate") for x in (-.57, -.19, .19, .57)])
duo("arrow.up.and.down.text.horizontal", lambda: [(moved(rotated(BOTH, 90), -.54, 0), "blue")] + [(bar(-.1, y, .8 if y > -.5 else .4, .16), "slate") for y in (.57, .19, -.19, -.57)])
duo("arrow.right.filled.filter.arrow.right", lambda: [(moved(STRAIGHT, -.92, 0, .62), "blue"), (moved(STRAIGHT, .92, 0, .62), "green"), *[(bar(-.3, y, .3, .1), "slate") for y in (-.52, .52)],
                                                      *[(ell(x, y, .055), "slate") for x in (-.16, .0, .16) for y in np.linspace(-.34, .34, 5)]])
duo("arrow.up.and.down.and.sparkles", lambda: [(moved(rotated(BOTH, 90), -.5, 0, 1.0), "blue"), (moved(TWINKLE, .22, .22, .66), "gold"), (moved(TWINKLE, -.02, -.46, .36), "gold")])
duo("arrowshape.bounce.right arrowshape.bounce.forward", lambda: [(arrow([(-.84, .5), *spline([(-.72, .1), (-.5, -.24), (-.34, -.4)]), (-.3, -.42), *spline([(-.22, -.2), (-.02, .06), (.24, .12), (.3, .12)])], .3, .86, .52), "blue")])
duo("arrowshape.zigzag.right arrowshape.zigzag.forward", lambda: [(arrow([(-.82, -.44), (-.06, -.44), (-.42, .12), (.22, .12)], .28, .9, .56), "blue")])
duo("arrow.3.trianglepath", lambda: [(moved(rotated(arrow([(-.36, -.62), (-.66, -.62), (-.8, -.4), (-.5, .12)], .2, .56, .36), 120*k), 0, -.07), "green") for k in range(3)])
duo("fibrechannel", lambda: [(bar(-.8, y, .8, .14), "slate") for y in (-.62, .62)] + [(moved(SLIM, .12, -.2, .8), "blue"), (moved(rotated(SLIM, 180), -.12, .2, .8), "green")])
duo("forward.end.alt", lambda: [(union(moved(TRIANGLE, -.5, 0, .8), moved(TRIANGLE, .22, 0, .8), rbox(.74, -.5, .9, .5, .05)), "green")], mark=True)
duo("backward.end.alt", lambda: [(rotated(union(moved(TRIANGLE, -.5, 0, .8), moved(TRIANGLE, .22, 0, .8), rbox(.74, -.5, .9, .5, .05)), 180), "green")], mark=True)
duo("badge.plus.radiowaves.right badge.plus.radiowaves.forward", lambda: [(ell(-.5, 0, .4).difference(moved(MORE, -.5, 0, .4)), "green")] + [(stroke(arc(-.5, 0, r, r, -44, 44), .13), "blue") for r in (.62, .88, 1.14)])
duo("pointer.arrow.resize.north.east.south.east", lambda: [(rotated(arrow([(0, 0), (.42, 0)], .18, .5, .36), a), "blue") for a in (45, -45)] + [(ell(0, 0, .16), "slate")])
duo("strikethrough.double", lambda: [(text("S", 0, 0, 1.3), "royal"), (union(rbox(-.7, .05, .7, .15, .04), rbox(-.7, -.15, .7, -.05, .04)), "red", .06)])

ANG = [(-.26, .6), (.32, 0), (-.26, -.6)]
for _n, _a in (("chevron.right.dotted.chevron.right chevron.forward.dotted.chevron.forward", 0), ("chevron.left.chevron.left.dotted chevron.backward.chevron.backward.dotted", 180)):
    duo(_n, lambda a=_a: [(rotated(moved(CHEVRON, .32), a), "blue"), (rotated(moved(dots(ANG), -.34), a), "slate")])

ANGLES = {"up.left": 135, "up.right": 45, "down.left": 225, "down.right": -45, "up.backward": 135, "up.forward": 45, "down.backward": 225, "down.forward": -45}


@family(r"arrow\.((?:up|down)\.(?:left|right|backward|forward))\.(top|bottom)(left|right|leading|trailing)\.rectangle")
def corner_arrow(c, m):
    x, y = (.5 if m[3] in ("right", "trailing") else -.5), (.24 if m[2] == "top" else -.24)
    lay(pane(c, RECT, [], "slate"), [(moved(rotated(STRAIGHT, ANGLES[m[1]]), x, y, .52), "blue")], .13, .14)


@family(r"arrowkeys(?:\.(up|down|left|right)\.filled)?")
def arrow_keys(c, m):
    g = Model(c, 0, 0, 0, (-7, 9, 0), 1)
    for d, x, y, a in (("up", 0, .34, 90), ("left", -.65, -.32, 180), ("down", 0, -.32, -90), ("right", .65, -.32, 0)):
        hot = m[1] == d
        g.slab(moved(rbox(-.3, -.3, .3, .3, .09), x, y), .3, paint("blue") if hot else "white", bevel=.08)
        g.slab(moved(rotated(poly((-.13, .17), (-.13, -.17), (.17, 0), r=.03), a), x, y), .08, white_on("blue") if hot else paint("slate"), z=.16, bevel=.025)


# ---------------------------------------------------------------- lists and paragraphs

FOUR = (.57, .19, -.19, -.57)


def paragraph(short=2):
    """Four lines of text; the first ones make room on the left."""
    return [(bar(.1 if i < short else -.76, y, .76 if i < 3 else .44, .16), "slate") for i, y in enumerate(FOUR)]


for _n, _g, _k in (("checkmark", TICK, "green"), ("minus", LESS, "red"), ("plus", MORE, "green"), ("star", star(0, -.04, .84, .38, soft=.03), "gold"), ("xmark", EX, "red")):
    duo(f"text.badge.{_n}", lambda g=_g, k=_k: [*paragraph(), (ell(-.42, .42, .4), k), (moved(g, -.42, .42, .4), "white", .1)])
duo("text.quote", lambda: [*paragraph(), (text("“", -.42, .4, .5), "blue")])
duo("text.square.filled", lambda: [*paragraph(), (rbox(-.76, .06, -.12, .7, .08), "blue")])
duo("text.insert", lambda: [*paragraph(1), (moved(arrow([(-.3, -.3), (-.3, .14), (.06, .14)], .2, .6, .4), -.44, .36, .86), "green")])
duo("text.append", lambda: [(bar(-.76, .57, .76, .16), "slate"), (bar(-.76, .19, .76, .16), "slate"), (bar(.2, -.19, .76, .16), "slate"), (bar(.2, -.57, .76, .16), "slate"),
                            (moved(arrow([(-.3, .3), (-.3, -.14), (.06, -.14)], .2, .6, .4), -.44, -.3, .86), "green")])
duo("text.redaction", lambda: [(bar(-.76, .57, .76, .16), "slate"), (rbox(-.76, .06, .76, .34, .04), "dark"), (rbox(-.76, -.34, .1, -.06, .04), "dark"), (bar(.24, -.2, .76, .16), "slate"), (bar(-.76, -.59, .44, .16), "slate")])
duo("text.word.spacing", lambda: [(union(bar(-.76, .57, -.3, .16), bar(.0, .57, .76, .16), bar(-.76, .19, .1, .16), bar(.42, .19, .76, .16), bar(-.76, -.19, -.4, .16), bar(-.08, -.19, .76, .16), bar(-.76, -.57, .1, .16)), "slate"),
                                  *[(bar(a+.06, y, b-.06, .07), "red") for a, y, b in ((-.3, .57, .0), (.1, .19, .42), (-.4, -.19, -.08))]])
duo("text.line.first.and.arrowtriangle.forward", lambda: [(bar(-.5, y, .8, .24 if i == 0 else .15), "blue" if i == 0 else "slate") for i, y in enumerate(FOUR)] + [(poly((-.94, .82), (-.94, .32), (-.6, .57), r=.03), "green")])
duo("text.line.last.and.arrowtriangle.forward", lambda: [(bar(-.5, y, .8, .24 if i == 3 else .15), "blue" if i == 3 else "slate") for i, y in enumerate(FOUR)] + [(poly((-.94, -.32), (-.94, -.82), (-.6, -.57), r=.03), "green")])
duo("text.line.magnify", lambda: [(bar(-.7, .7, .7, .14), "slate"), (rbox(-.86, .08, .86, .5, .2).difference(rbox(-.74, .2, .74, .38, .08)), "blue"), (bar(-.6, .29, .6, .12), "blue"), (bar(-.7, -.14, .7, .14), "slate"), (bar(-.7, -.46, .7, .14), "slate")])
SUMMARY = lambda n: [(arrow([(-.72, .7), (-.72, -.18), (-.62, -.42), (-.4, -.52), (.3, -.52)], .17, .52, .4), "green"), *[(bar(-.4, .62-i*(.84/n), .72 if i < n-1 else .3, .16), "slate") for i in range(n)]]
duo("text.line.2.summary", lambda: SUMMARY(2))
duo("text.line.3.summary", lambda: SUMMARY(3))
duo("increase.indent", lambda: [*[(bar(-.16, y, .76 if i < 3 else .4, .16), "slate") for i, y in enumerate(FOUR)], (poly((-.82, .3), (-.82, -.3), (-.38, 0), r=.04), "green")])
duo("decrease.indent", lambda: [*[(bar(-.76, y, .16 if i < 3 else -.2, .16), "slate") for i, y in enumerate(FOUR)], (poly((.82, .3), (.82, -.3), (.38, 0), r=.04), "red")])
duo("increase.quotelevel", lambda: [*[(rbox(x-.075, -.7, x+.075, .7, .06), "slate") for x in (-.66, -.3, .06)], (poly((.32, .32), (.32, -.32), (.78, 0), r=.04), "green")])
duo("decrease.quotelevel", lambda: [(rbox(-.4, -.7, -.24, .7, .06), "slate"), (poly((.5, .32), (.5, -.32), (.04, 0), r=.04), "red")])
duo("quotelevel", lambda: [*[(rbox(x-.075, -.7, x+.075, .7, .06), "slate") for x in (-.2, .2)], (moved(WEDGE, .26, 0, .9), "blue"), (moved(rotated(WEDGE, 180), -.26, 0, .9), "blue")])


def listed(sign, inks=("blue",)*3, n=3):
    ys = np.linspace(.54, -.54, n)
    return [(moved(sign, -.6, y), k) for y, k in zip(ys, inks)] + [(bar(-.24, y, .8, .16), "slate") for y in ys]


duo("list.star", lambda: listed(star(0, 0, .24, .11, soft=.02), ("gold",)*3))
duo("list.triangle", lambda: listed(poly((-.15, .2), (-.15, -.2), (.2, 0), r=.03)))
duo("list.bullet.indent", lambda: [(ell(x, y, .12), "blue") for x, y in ((-.7, .54), (-.4, 0), (-.1, -.54))] + [(bar(x+.3, y, .82, .16), "slate") for x, y in ((-.7, .54), (-.4, 0), (-.1, -.54))])
duo("line.horizontal.star.line.horizontal", lambda: [(star(0, -.02, .34, .15, soft=.03), "gold"), (bar(-.9, 0, -.46, .16), "slate"), (bar(.46, 0, .9, .16), "slate")])


@family(r"checklist(?:\.(checked|unchecked))?")
def checklist(c, m):
    g = Model(c, 0, 0, 0, (-8, 12, 0))
    for y, on in ((.42, m[1] != "unchecked"), (-.42, m[1] == "checked")):
        g.slab(ell(-.52, y, .36), .26, paint("green" if on else "slate"), bevel=.07)
        g.slab(ell(-.52, y, .36 if on else .24), .1, paint("green") if on else "white", z=.1, bevel=.04)
        if on:
            g.slab(moved(TICK, -.52, y, .36), .12, white_on("green"), z=.18, bevel=.03)
        g.slab(bar(.04, y, .88, .19), .24, paint("slate"), bevel=.06)


duo("lines.measurement.horizontal", lambda: [(rbox(x-.075, -h, x+.075, h, .06), "blue" if h > .6 else "slate") for x, h in zip(np.linspace(-.72, .72, 5), (.24, .44, .8, .44, .24))])
duo("lines.measurement.vertical", lambda: [(rbox(-h, x-.075, h, x+.075, .06), "blue" if h > .6 else "slate") for x, h in zip(np.linspace(-.72, .72, 5), (.24, .44, .8, .44, .24))])
RULES = [(rbox(x-.075, -.6, x+.075, -.6+h, .06), "blue" if h > .8 else "slate") for x, h in zip(np.linspace(-.72, .72, 5), (.9, .5, .7, .5, .9))]
duo("lines.measurement.horizontal.aligned.bottom", lambda: RULES)
duo("minus.plus.lines.measurement.horizontal.aligned.bottom", lambda: [(affinity.scale(g, 1, .86, origin=(0, -.6)), k) for g, k in RULES] + [(moved(LESS, -.46, .6, .44), "red"), (moved(MORE, .46, .6, .44), "green")])
duo("lineweight", lambda: [(rbox(-.8, .56, .8, .66, .04), "slate"), (rbox(-.8, .12, .8, .36, .05), "slate"), (rbox(-.8, -.62, .8, -.12, .06), "slate")])
duo("character.cursor.ibeam", lambda: [(text("A", -.42, 0, 1.0), "royal"), (union(rbox(.32, -.8, .46, .8, .03), rbox(.14, .7, .64, .84, .06), rbox(.14, -.84, .64, -.7, .06)), "red")])
duo("character.text.justify", lambda: [(text("A", -.42, .32, .78), "royal"), *[(bar(.14, y, .78, .15), "slate") for y in (.6, .2)], *[(bar(-.78, y, .78, .15), "slate") for y in (-.24, -.6)]])
duo("a.magnify character.magnify", lambda: [(text("a", 0, -.12, .74), "royal"), (ringed(0, -.06, .66, .13), "slate"), (stroke([(.5, -.54), (.82, -.86)], .22), "red")])
duo("textformat.characters.arrow.left.and.right", lambda: [(text("Abc", 0, .24, .74, 1.5), "royal"), (moved(BOTH, 0, -.5, 1.08), "green")])
duo("textformat.characters.dottedunderline", lambda: [(text("Abc", 0, .2, .74, 1.5), "royal")] + [(ell(x, -.46, .08), "red") for x in np.linspace(-.68, .68, 6)])
duo("fleuron", lambda: [(heart(.12, -.16, .5, -160), "green"), (stroke(spline([(.04, .34), (-.1, .56), (-.4, .52), (-.5, .24), (-.3, .14), (-.2, .3)]), .12), "green"), (stroke(spline([(.04, .3), (.26, .62), (.58, .5)]), .12), "green")])
duo("shadow", lambda: [(moved(text("H", 0, 0, 1.3), .2, -.12), "grey", -.2), (text("H", 0, 0, 1.3), "indigo")])


# ---------------------------------------------------------------- charts and mathematics

duo("chart.bar.xaxis.ascending", lambda: [(rbox(-.8+i*.42, -.56, -.48+i*.42, -.14+i*.32, .05), k) for i, k in enumerate(("blue", "green", "gold", "red"))] + [(bar(-.92, -.74, .92, .15), "slate")])
duo("chart.bar.xaxis.descending", lambda: [(rbox(-.8+i*.42, -.56, -.48+i*.42, .82-i*.32, .05), k) for i, k in enumerate(("blue", "green", "gold", "red"))] + [(bar(-.92, -.74, .92, .15), "slate")])
duo("chart.bar.yaxis", lambda: [(rbox(-.6, y-.16, x, y+.16, .05), k) for y, x, k in ((.6, .3, "blue"), (.2, .86, "green"), (-.2, .56, "gold"), (-.6, .02, "red"))] + [(rbox(-.86, -.86, -.71, .86, .06), "slate")])
AXES = (stroke([(-.76, .78), (-.76, -.74), (.84, -.74)], .15), "slate")
duo("chart.dots.scatter", lambda: [AXES, *[(ell(x, y, .13), k) for x, y, k in ((-.42, -.36, "blue"), (-.1, .16, "red"), (.16, -.3, "green"), (.5, .0, "gold"), (.62, .56, "blue"))]])
duo("chart.line.flattrend.xyaxis", lambda: [AXES, (moved(STRAIGHT, .02, .06, .78), "blue")])


@symbol("chart.pie")
def pie(c):
    g = Model(c, 0, 0, 0, (-12, 16, 0), 1)
    wedge = lambda a, b: Polygon([(0, 0), *arc(0, 0, .84, .84, a, b, 40)]).buffer(-.02)
    g.slab(wedge(90, 315), .32, paint("blue"), bevel=.05); g.slab(moved(wedge(-45, 0), .05, -.03), .32, paint("green"), bevel=.05); g.slab(moved(wedge(0, 90), .08, .08), .32, paint("gold"), bevel=.05)


duo("graph.2d", lambda: [(rbox(-.05, -.82, .05, .82, .03), "grey"), (rbox(-.82, -.05, .82, .05, .03), "grey"), (stroke([(x, .66*math.tanh(x*3.2)) for x in np.linspace(-.78, .78, 40)], .17), "red", .08)])


@symbol("graph.3d")
def graph3(c):
    g = Gear(c, 0, -.12, 0, (34, -42, 0), 1)
    hill = lambda x, z: .72*math.exp(-(x*x+z*z)*5)-.26
    U = np.linspace(-.64, .64, 34)
    g.surface(np.array([[(x, hill(x, z), z) for x in U] for z in U[::-1]]), paint("blue"), .06)
    for t in np.linspace(-.64, .64, 5):
        g.tube([(x, hill(x, t)+.04, t) for x in U], .024, "white"); g.tube([(t, hill(t, z)+.04, z) for z in U], .024, "white")
    o = (-.8, -.32, -.8)
    for e in ((.8, -.32, -.8), (-.8, -.32, .8), (-.8, .76, -.8)):
        g.rod(o, e, .04, paint("red"))


NODE = ell(0, 0, .15)
duo("beziercurve", lambda: [(stroke([(-.76, .1), (.66, .76)], .08), "slate"), (stroke(spline([(-.66, -.78), (-.5, -.02), (-.04, .42), (.76, .52)]), .15), "red"),
                            (moved(NODE, -.04, .43, 1.25), "blue", .06), (moved(NODE, -.76, .1, .9), "slate"), (moved(NODE, .66, .76, .9), "slate"), (moved(NODE, -.66, -.78, .9), "blue", .06)])
duo("skew", lambda: [(poly((-.36, .74), (.56, .56), (.8, -.62), (-.76, -.44)).buffer(.06).difference(poly((-.36, .74), (.56, .56), (.8, -.62), (-.76, -.44)).buffer(-.06)), "slate"),
                     *[(moved(NODE, x, y), "blue", .05) for x, y in ((-.36, .74), (.56, .56), (.8, -.62), (-.76, -.44))]])
SOLE = poly((-.6, .38), (.56, .66), (.56, -.66), (-.6, -.38), r=.04)
duo("perspective", lambda: [(SOLE.difference(SOLE.buffer(-.13)), "blue"), (rbox(-.05, -.86, .05, .86, .03), "red"), (rbox(-.86, -.05, .86, .05, .03), "red")])
TRAP = poly((-.56, .34), (.62, .66), (.62, -.66), (-.56, -.34), r=.06)
duo("trapezoid.and.line.horizontal", lambda: [(TRAP, "blue"), (rbox(-.88, -.055, .88, .055, .04), "red", .08)])
duo("trapezoid.and.line.vertical", lambda: [(rotated(TRAP, -90), "blue"), (rbox(-.055, -.88, .055, .88, .04), "red", .08)])
duo("triangleshape", lambda: [(FORMS["triangle"], "blue")])
AXIS = [(90, "green"), (210, "blue"), (-30, "red")]
duo("move.3d", lambda: [(rotated(arrow([(.0, 0), (.52, 0)], .17, .5, .38), a), k) for a, k in AXIS])
CUBE = Polygon([(.24*math.cos(R(a)), .24*math.sin(R(a))) for a in range(30, 390, 60)])
duo("scale.3d", lambda: [(rotated(rbox(0, -.085, .6, .085, .02), a), k) for a, k in AXIS] + [(moved(CUBE, .68*math.cos(R(a)), .68*math.sin(R(a))), k) for a, k in AXIS] + [(ell(0, 0, .16), "slate", .06)])


@symbol("rotate.3d")
def turning(c):
    g = Gear(c, 0, 0, 0, (0, 0, 0), .98)
    g.ball(0, 0, 0, .8, "white")
    g.tube([(.84*math.cos(t), .3*math.sin(t), .84*abs(math.sin(t))+.02) for t in np.linspace(math.pi, 2*math.pi, 50)], .06, paint("red"))
    g.tube([(.3*math.sin(t), .84*math.cos(t), .84*abs(math.sin(t))+.02) for t in np.linspace(0, math.pi, 50)], .06, paint("green"))
    g.ring(0, 0, 0, .84, .06, paint("blue"), (90, 0, 0))


# ---------------------------------------------------------------- rings, dials and dots

def cross_grid(hot):
    return [(ell(x, y, .3), "blue" if hot in (None, d) else "grey") for d, x, y in (("up", 0, .56), ("down", 0, -.56), ("left", -.56, 0), ("right", .56, 0))]


for _d in (None, "up", "down", "left", "right"):
    duo("circle.grid.cross" if _d is None else f"circle.grid.cross.{_d}.filled circle.grid.cross.{_d}", lambda d=_d: cross_grid(d))
duo("circle.grid.2x2.topleft.checkmark.filled", lambda: [(ell(-.44, .44, .42), "green"), (moved(TICK, -.44, .44, .42), "white", .1), *[(ell(x, y, .36), "grey") for x, y in ((.44, .44), (-.44, -.44), (.44, -.44))]])


def ringy(c, r1, inner, color="blue", hole=None):
    g = Model(c, 0, 0, 0, TILT, 1.03)
    g.slab(ell(0, 0, .9), .26, paint(color), bevel=.08); g.slab(ell(0, 0, r1), .12, "white", z=.1, bevel=.03)
    if inner:
        g.slab(ell(0, 0, inner), .16, paint(color), z=.16, bevel=.05)
    if hole:
        g.slab(ell(0, 0, hole), .1, "white", z=.22, bevel=.03)


symbol("smallcircle.circle")(lambda c: ringy(c, .72, .32, hole=.16))
symbol("smallcircle.filled.circle")(lambda c: ringy(c, .72, .3))
symbol("largecircle.circle")(lambda c: ringy(c, .74, .54))
symbol("circlebadge")(lambda c: (lambda g: (g.slab(ell(0, 0, .92), .26, "white", bevel=.08), g.slab(ell(0, 0, .74), .16, paint("blue"), z=.12, bevel=.06)))(Model(c, 0, 0, 0, TILT, 1.03)))
symbol("circlebadge.2")(lambda c: (mini(c, "circlebadge", .24, 0, .78, -.3), mini(c, "circlebadge", -.24, 0, .78, .2)))
duo("circle.dotted.and.circle", lambda: [(dots(ell(-.34, 0, .52).exterior.coords, .24, .075, True), "slate"), (ringed(.34, 0, .52, .16), "blue", .05)])
duo("circle.and.line.horizontal", lambda: [(ringed(0, 0, .6, .17), "blue"), (rbox(-.92, -.075, .92, .075, .05), "red", .05)])


@family(r"dial(?:\.(min|low|medium|high|max))?")
def dial(c, m):
    a = math.radians({"min": 225, "low": 215, "medium": 90, "high": -35, "max": -45}.get(m[1], 135))
    g = Gear(c, 0, -.02, 0, (-10, 10, 0), 1.04)
    for t in range(-45, 226, 45):
        on = math.radians(t) >= a-.2 and m[1]
        g.slab(ell(.8*math.cos(R(t)), .8*math.sin(R(t)), .085), .16, paint("green" if on else "grey"), bevel=.05)
    g.slab(ell(0, 0, .6), .3, "white", bevel=.1); g.slab(ell(0, 0, .46), .3, paint("blue"), z=.1, bevel=.09)
    g.slab(stroke([(.12*math.cos(a), .12*math.sin(a)), (.36*math.cos(a), .36*math.sin(a))], .12), .1, white_on("blue"), z=.26, bevel=.03)


def air(r):
    """Dots of dust, thinning out towards the edge."""
    out = []
    for j in range(-3, 4):
        for i in range(-3, 4):
            x, y = (i+(j % 2)/2)*.25, j*.23
            d = math.hypot(x, y)
            if d < .84:
                out.append(ell(x, y, r*(1.15-.55*d)))
    return union(*out)


duo("aqi.low", lambda: [(air(.058), "green")])
duo("aqi.medium", lambda: [(air(.085), "gold")])


def open_gauge(c, layers):
    g = Model(c, 0, 0, 0, (-8, 12, 0))
    g.slab(stroke(arc(0, 0, .8, .8, -50, 230, 60), .15), .26, paint("slate"), bevel=.06)
    lay(g, layers)


symbol("aqi.high")(lambda c: (lay(Model(c, -.05, .05, 0, (-8, 12, 0)), [(air(.108), "red")]), mini(c, "exclamationmark.triangle", .52, -.52, .42, .5)))
symbol("aqi.medium.gauge.open")(lambda c: open_gauge(c, [(moved(air(.095), 0, 0, .66), "gold")]))
symbol("heart.gauge.open")(lambda c: open_gauge(c, [(heart(0, -.02, .46), "red")]))
duo("timelapse", lambda: [(rotated(rbox(.52, -.045, .84, .045, .04), a), "blue" if a > 270 or a <= 90 else "grey") for a in range(0, 360, 15)])
STRIPES = lambda: union(*[rbox(0, y-.05, 1, y+.05, .001) for y in np.linspace(-.7, .7, 8)])


@family(r"circle\.lefthalf(\.filled\.right)?(?:half)?\.striped\.horizontal(\.inverse)?")
def striped(c, m):
    f = ROUND.buffer(-.13)
    left = f.intersection(rbox(-1, -1, 0, 1, .001))
    bars_ = f.intersection(STRIPES())
    if m[1]:                                              # filled left, striped right; the inverse leaves the left white
        marks = [(bars_, "blue")] + ([] if m[2] else [(left, "blue")])
    else:
        marks = [(mirrored(bars_), "blue")] + ([(mirrored(left), "blue")] if m[2] else [])
    pane(c, ROUND, marks, "blue")


CHECKS = union(*[rbox(i*.2, j*.2, i*.2+.2, j*.2+.2, .001) for i in range(-6, 6) for j in range(-6, 6) if (i+j) % 2 == 0])
LOWER = poly((-1.2, -1.2), (1.2, 1.2), (1.2, -1.2))
panel("circle.bottomrighthalf.pattern.checkered", ROUND, lambda: [(ROUND.buffer(-.13).intersection(LOWER).intersection(CHECKS), "blue")], color="blue")
panel("circle.bottomthird.split", ROUND, lambda: [(ROUND.buffer(-.14).intersection(rbox(-1, -1, 1, -.34, .001)), "blue")], color="blue")
panel("rectangle.pattern.checkered", RECT, lambda: [(RECT.buffer(-.12).intersection(union(*[rbox(-.86+i*.344, -.58+j*.29, -.516+i*.344, -.29+j*.29, .001) for i in range(5) for j in range(4) if (i+j) % 2 == 0])), "blue")])
panel("shield.pattern.checkered", FORMS["shield"], lambda: [(soft(FORMS["shield"].buffer(-.13).intersection(q), .02), "blue") for q in (rbox(-1, 0, 0, 1, .001), rbox(0, -1, 1, 0, .001))], color="blue")
SWIRL = union(Polygon([*arc(0, 0, .77, .77, 90, -90, 60)]), ell(0, .385, .385)).difference(ell(0, -.385, .385))
panel("swirl.circle.righthalf.filled", ROUND, lambda: [(soft(SWIRL, .01), "blue")], color="blue")
panel("swirl.circle.righthalf.filled.inverse", ROUND, lambda: [(soft(rotated(SWIRL, 180), .01), "blue")], color="blue")
SLANTS = union(*[stroke([(x-1.4, -1.4), (x+1.4, 1.4)], .13) for x in np.arange(-2, 2.1, .36)])
panel("circle.filled.pattern.diagonalline.rectangle", RECT, lambda: [(ell(0, 0, .44).intersection(SLANTS), "blue"), (ringed(0, 0, .44, .08), "blue")])
panel("circle.rectangle.filled.pattern.diagonalline", RECT, lambda: [(RECT.buffer(-.13).difference(ell(0, 0, .44)).intersection(SLANTS), "blue"), (ringed(0, 0, .44, .08), "blue")])
panel("line.3.crossed.swirl.circle", ROUND, lambda: [(rotated(swoosh([(.06, .02), (.36, .2), (.74, .14)], (.2, .16, .05)), a), "blue") for a in range(0, 360, 60)]+[(ell(0, 0, .15), "blue", .05)], color="slate")
panel("star.leadinghalf.filled", star(0, -.07, 1.02, .52, soft=.06), lambda: [(star(0, -.07, .84, .42, soft=.03).intersection(rbox(-2, -2, 0, 2, .001)), "gold")], color="gold")


# ---------------------------------------------------------------- panels with parts

for _n, _w, _h in (("16.to.9", .98, .56), ("4.to.3", .92, .69), ("3.to.4", .69, .92), ("9.to.16", .54, .96)):
    panel(f"rectangle.ratio.{_n}", rbox(-_w, -_h, _w, _h, .14), lambda n=_n: [(text(n.replace(".to.", ":"), 0, 0, .4, .66 if n == "9.to.16" else .8), "blue")])
FOOT = lambda k="blue": (rbox(-.62, -.46, .62, -.24, .07), k)
HEAD = lambda k="blue": (RECT.buffer(-.11).intersection(rbox(-1, .32, 1, 1, .001)), k)
SMALL = {"up": moved(rotated(STRAIGHT, 90), 0, .1, .56), "down": moved(rotated(STRAIGHT, -90), 0, .1, .56)}
panel("dock.rectangle rectangle.dock", RECT, lambda: [FOOT()])
panel("menubar.rectangle", RECT, lambda: [HEAD()])
panel("menubar.dock.rectangle", RECT, lambda: [HEAD(), FOOT()])
for _d in ("up", "down"):
    panel(f"dock.arrow.{_d}.rectangle", RECT, lambda d=_d: [FOOT(), (moved(SMALL[d], 0, .1, 1.05), "red")])
    panel(f"menubar.arrow.{_d}.rectangle", RECT, lambda d=_d: [HEAD(), (moved(SMALL[d], 0, -.24, 1.05), "red")])
for _n, _k in (("left leading", -1), ("right trailing", 1)):
    panel(" ".join(f"sidebar.squares.{s}" for s in _n.split()), RECT, lambda k=_k: [*[(rbox(k*.68-.12, y-.12, k*.68+.12, y+.12, .03), "blue") for y in (-.36, 0, .36)], (rbox(k*.42-.04, -.58, k*.42+.04, .58, .001), "slate")])
panel("rectangle.roundedbottom", union(rbox(-.96, -.7, .96, .7, .5), rbox(-.96, 0, .96, .7, .1)), color="blue")
panel("rectangle.roundedtop", union(rbox(-.96, -.7, .96, .7, .5), rbox(-.96, -.7, .96, 0, .1)), color="blue")
ANGLED = lambda k: affinity.scale(union(poly((-.72, .9), (.12, .9), (.72, .3), (.72, -.9), (-.72, -.9), r=.16)), k, 1, origin=(0, 0))
panel("line.3.horizontal.button.angledtop.vertical.right", ANGLED(1), lambda: [(bar(-.4, y, .4, .15), "blue") for y in (.16, -.16, -.48)])
panel("rectangle.on.rectangle.button.angledtop.vertical.left", ANGLED(-1), lambda: [(rbox(-.42, -.18, .22, .28, .07), "grey"), (rbox(-.18, -.5, .46, -.02, .07), "blue", .06)])
panel("uiwindow.split.2x1", RECT, lambda: [HEAD(), (rbox(-.86, -.56, -.06, .22, .05), "grey"), (rbox(.06, -.56, .86, .22, .05), "grey")])
panel("mosaic", SQ, lambda: [(rbox(*b, .03), k) for b, k in (((-.72, .06, -.28, .72), "blue"), ((-.72, -.72, -.28, -.06), "green"), ((-.16, .32, .24, .72), "gold"), ((.36, .32, .72, .72), "red"), ((-.16, -.32, .72, .2), "blue"), ((-.16, -.72, .24, -.44), "red"), ((.36, -.72, .72, -.44), "green"))])
panel("aspectratio", RECT, lambda: [(rbox(-.82, -.54, .3, .2, .05), "blue"), (bar(-.82, .42, .82, .1), "grey"), (rbox(.56, -.54, .66, .28, .04), "grey")])
panel("appwindow.swipe.rectangle", RECT, lambda: [(rbox(-.82, -.54, .26, .54, .05), "blue"), (rbox(.4, -.54, .84, .54, .05), "grey")])
panel("filemenu.and.selection", RECT, lambda: [(bar(-.7, .38, .1), "grey"), (rbox(-.82, -.14, .82, .16, .05), "blue"), (bar(-.7, -.38, .4), "grey")])
panel("list.dash.header.rectangle", RECT, lambda: [HEAD(), *[(bar(-.72, y, -.56), "red") for y in (.1, -.18, -.46)], *[(bar(-.4, y, .7), "slate") for y in (.1, -.18, -.46)]])
panel("text.rectangle", RECT, lambda: [(bar(-.7, .3, .7, .15), "blue"), (bar(-.7, 0, .7, .15), "slate"), (bar(-.7, -.3, .2, .15), "slate")])
panel("square.text.square", SQ, lambda: [(rbox(-.6, .12, -.08, .62, .07), "blue"), (bar(.08, .5, .62), "slate"), (bar(.08, .22, .62), "slate"), (bar(-.6, -.16, .62), "slate"), (bar(-.6, -.46, .3), "slate")])
panel("heart.text.square", SQ, lambda: [(heart(-.3, .3, .34), "red"), (bar(.16, .42, .62), "slate"), (bar(.16, .16, .62), "slate"), (bar(-.6, -.2, .62), "slate"), (bar(-.6, -.5, .3), "slate")])
panel("tablecells", RECT, lambda: [(rbox(x-.38, y-.14, x+.38, y+.14, .03), "blue" if y > .2 else "grey") for x in (-.43, .43) for y in (.38, .0, -.38)])
panel("square.split.bottomrightquarter", SQ, lambda: [(rbox(.0, -.7, .7, .0, .08), "blue")])
TRI = poly((-.7, -.7), (.7, -.7), (.7, .7), r=.05)
panel("square.split.diagonal", SQ, lambda: [(moved(TRI, .04, -.04, .94), "blue"), (rotated(moved(TRI, .04, -.04, .94), 180), "grey")])
panel("square.split.diagonal.2x2", SQ, lambda: [(rotated(poly((-.56, -.68), (.56, -.68), (0, -.12), r=.04), a), "blue" if a % 180 == 0 else "grey") for a in range(0, 360, 90)])
RT = FORMS["righttriangle"]
panel("righttriangle.split.diagonal", mirrored(RT), lambda: [(soft(mirrored(RT).buffer(-.13).intersection(q)), k) for q, k in ((poly((.86, -.82), (-.2, .24), (-2, -2), (.86, -2)).buffer(-.03), "blue"), (poly((.86, -.82), (-.2, .24), (0, 2), (2, 2)).buffer(-.03), "grey"))])
panel("inset.filled.pano", soft(union(rbox(-.98, -.72, .98, .72, .04)).difference(ell(0, 1.62, 1.6, 1.1)).difference(ell(0, -1.62, 1.6, 1.1)), .05), lambda: [(rbox(-.8, -.54, .8, .54, .04).difference(ell(0, 1.44, 1.6, 1.1)).difference(ell(0, -1.44, 1.6, 1.1)), "blue")])
SHOT = lambda c: pane(c, RECT, [(RECT.buffer(-.24), "blue")])
symbol("inset.filled.rectangle.and.pointer.arrow")(lambda c: (mini(c, SHOT, -.06, .1, .92), cursor(c, .48, -.4, .66, .5)))
symbol("inset.filled.rectangle.and.person")(lambda c: (mini(c, SHOT, -.06, .1, .92), bust(c, .46, -.36, .6)))


@when(r"inset\.filled\.rectangle\.and\.person\.filled(\.circle)?", lambda m: True)
def presenter(c, m):
    if m[1]:
        sign(c, [], SKY, shape=disc(.9)); c.depth += .2
    mini(c, "inset.filled.rectangle.and.person", 0, 0, .66 if m[1] else 1)


symbol("inset.filled.rectangle.on.rectangle")(lambda c: (mini(c, lambda c: pane(c, RECT), -.16, .24, .8, -.3), mini(c, SHOT, .16, -.24, .8, .3)))
symbol("rectangle.on.rectangle.angled")(lambda c: (lay(Model(c, -.12, .2, -.3, (-7, 9, 14), .8), [(RECT, "grey")]), mini(c, lambda c: pane(c, RECT, (), "blue"), .12, -.2, .8, .3)))
symbol("rectangle.portrait.on.rectangle.portrait.angled")(lambda c: (lay(Model(c, -.18, .1, -.3, (-7, 9, 12), .84), [(TALL, "grey")]), mini(c, lambda c: pane(c, TALL, (), "blue"), .16, -.12, .82, .3)))


def ghosted(c, form, d=.2, s=.78, front=None):
    """A dashed outline behind a solid panel."""
    lay(Model(c, -d, d, -.3, TILT, s), [(dashes(form, 14, .16, .62), "slate")], 0, .2)
    mini(c, front or (lambda c: pane(c, form, (), "blue")), d, -d, s, .3)


symbol("rectangle.on.rectangle.dashed")(lambda c: ghosted(c, RECT))
symbol("square.on.square.dashed")(lambda c: ghosted(c, SQ))
symbol("pointer.arrow.and.square.on.square.dashed")(lambda c: (mini(c, lambda c: ghosted(c, SQ), -.1, .1, .86), cursor(c, .56, -.4, .62, .9)))


def both_shapes(back, front, what):
    a, b = moved(back, -.3, .3, .64), moved(front, .3, -.3, .64)
    if what == "merge":
        return [(soft(union(a, b), .02), "blue")]
    line = lambda g: g.difference(g.buffer(-.13))
    inner = a.buffer(-.02).intersection(b.buffer(-.02))
    dot = dots(inner.exterior.coords, .2, .06, True) if what == "dotted" else dashes(inner.buffer(.04), 8, .1, .6)
    return [(line(a).difference(b), "slate"), (line(b).difference(a), "blue"), (dot, "red")]


duo("circle.on.square.merge", lambda: both_shapes(SQ, ROUND, "merge"))
duo("circle.on.square.intersection.dotted", lambda: both_shapes(SQ, ROUND, "dotted"))
duo("square.on.square.intersection.dashed", lambda: both_shapes(SQ, SQ, "dashed"))


def handles(s=1.0, x=0.0, y=0.0, k="blue", r=.62):
    """A square outline with grips on its corners."""
    g = rbox(-r, -r, r, r, .03)
    return [(moved(g.difference(g.buffer(-.12)), x, y, s), "slate"), *[(moved(rbox(a*r-.16, b*r-.16, a*r+.16, b*r+.16, .06), x, y, s), k, .06) for a in (-1, 1) for b in (-1, 1)]]


duo("square.on.square.squareshape.controlhandles", lambda: [*handles(1.1), (moved(SQ, -.1, .1, .36), "grey"), (moved(SQ, .1, -.1, .36), "gold", .08)])
duo("squareshape.controlhandles.on.squareshape.controlhandles", lambda: [*[(g, "grey", *r) for g, _, *r in handles(.8, -.3, .3)], *[(g, k, *([.2] if not r else [.26])) for g, k, *r in handles(.8, .3, -.3)]])

FRAME_ = lambda: SQ_(.72).difference(SQ_(.57))
def SQ_(r): return rbox(-r, -r, r, r, .03)
PIPS_ = lambda: dots([(-.65, -.65), (.65, -.65), (.65, .65), (-.65, .65)] + [(-.65, -.65)], .217, .07, True)
MID = lambda: union(dots([(-.43, 0), (.43, 0)], .217, .07), dots([(0, -.43), (0, .43)], .217, .07))
BARS_ = lambda: union(rbox(-.5, -.075, .5, .075, .01), rbox(-.075, -.5, .075, .5, .01))
duo("squareshape.dotted.squareshape", lambda: [(FRAME_(), "slate"), (dots([(-.38, -.38), (.38, -.38), (.38, .38), (-.38, .38), (-.38, -.38)], .19, .06, True), "blue")])
duo("squareshape.split.2x2.dotted.inside", lambda: [(FRAME_(), "blue"), (MID(), "slate")])
duo("squareshape.split.2x2.dotted.inside.and.outside squareshape.split.2x2.dotted", lambda: [(PIPS_(), "slate"), (MID(), "slate")])
duo("squareshape.split.2x2.dotted.outside", lambda: [(PIPS_(), "slate"), (BARS_(), "blue")])

CELL2 = rbox(-.36, -.36, .36, .36, .1)
for _n, _l, _r in (("square.and.line.vertical.and.square", "blue", "blue"), ("square.and.line.vertical.and.square.filled", "grey", "blue"), ("square.filled.and.line.vertical.and.square", "blue", "grey")):
    duo(_n, lambda l=_l, r=_r: [(moved(CELL2, -.58), l), (moved(CELL2, .58), r), (rbox(-.055, -.6, .055, .6, .04), "red")])
panel("square.and.at.rectangle", RECT, lambda: [(rbox(-.72, -.32, -.1, .3, .09), "blue"), (text("@", .4, 0, .66), "slate")])
duo("square.arrowtriangle.4.outward", lambda: [(rbox(-.44, -.44, .44, .44, .14), "blue"), *[(rotated(poly((.4, .8), (.8, .8), (.8, .4), r=.03), a), "red") for a in range(0, 360, 90)]])
RESIZE = lambda: dots([(-.7, .7), (.7, .7), (.7, -.7), (-.7, -.7), (-.7, .7)], .233, .075, True)
duo("square.resize", lambda: [(RESIZE(), "slate"), (rotated(moved(BOTH, 0, 0, .92), 45), "blue")])
duo("square.resize.up", lambda: [(RESIZE().difference(rbox(-.9, -.9, .1, .1, .001)), "slate"), (rbox(-.78, -.78, -.02, -.02, .1), "blue"), (moved(rotated(STRAIGHT, 45), .32, .32, .5), "red")])
duo("square.resize.down", lambda: [(union(stroke([(-.7, .7), (.7, .7), (.7, -.7)], .15), stroke([(-.7, .7), (-.7, .2)], .15), stroke([(.2, -.7), (.7, -.7)], .15)), "slate"), (rbox(-.78, -.78, -.02, -.02, .1), "blue"), (moved(rotated(STRAIGHT, 225), .3, .3, .5), "red")])
TILE = rbox(-.23, -.23, .23, .23, .06)
duo("square.grid.3x1.below.line.grid.1x2", lambda: [(bar(-.86, .7, .86, .14), "slate"), (bar(-.86, 0, .86, .14), "slate"), *[(rbox(x-.23, y-.17, x+.23, y+.17, .05), "blue") for x in (-.6, 0, .6) for y in (.35, -.35)]])
duo("square.text.grid.1x2", lambda: [(rbox(-.8, y-.3, -.2, y+.3, .08), "blue") for y in (.4, -.4)] + [(bar(.0, y+d, .8 if d > 0 else .5, .15), "slate") for y in (.4, -.4) for d in (.16, -.16)])
symbol("squares.below.rectangle")(lambda c: (mini(c, lambda c: pane(c, RECT, (), "blue"), 0, .28, .88), lay(Model(c, 0, -.7, 0, TILT, 1), [(moved(rbox(-.15, -.15, .15, .15, .04), x), "slate") for x in np.linspace(-.76, .76, 5)])))
symbol("squares.leading.rectangle")(lambda c: (mini(c, lambda c: pane(c, RECT, (), "blue"), .26, 0, .72), lay(Model(c, -.76, 0, 0, TILT, 1), [(moved(rbox(-.16, -.16, .16, .16, .04), 0, y), "slate") for y in (-.42, 0, .42)])))
symbol("list.bullet.below.rectangle")(lambda c: (mini(c, lambda c: pane(c, RECT, (), "blue"), 0, .38, .78), lay(Model(c, 0, 0, 0, TILT, 1), [(ell(-.62, y, .1), "red") for y in (-.44, -.78)] + [(bar(-.4, y, .7, .15), "slate") for y in (-.44, -.78)])))
duo("rectangle.2.swap", lambda: [(rbox(-.86, .14, -.02, .74, .12), "blue"), (rbox(.02, -.74, .86, -.14, .12), "green"), (arrow(arc(.0, 0, .56, .56, 74, 26), .13, .4, .28), "slate"), (rotated(arrow(arc(.0, 0, .56, .56, 74, 26), .13, .4, .28), 180), "slate")])
GROUP = [rbox(-.92, .06, .12, .62, .12), rbox(-.66, -.62, .12, -.08, .12), rbox(.26, -.62, .92, .62, .12)]
OFFGRID = [rbox(-.92, .06, -.04, .62, .1), rbox(.1, -.1, .92, .5, .1), rbox(-.6, -.7, .24, -.24, .1)]
duo("rectangle.3.group", lambda: list(zip(GROUP, ("blue", "green", "gold"))))
duo("rectangle.3.offgrid", lambda: list(zip(OFFGRID, ("blue", "green", "gold"))))
duo("rectangle.3.group.dashed", lambda: [(dashes(g, 12, .12, .62), k) for g, k in zip(GROUP, ("blue", "green", "gold"))])
symbol("rectangle.3.group.bubble")(lambda c: say(c, [(moved(g, 0, .15, .62), k) for g, k in zip(GROUP, ("blue", "green", "gold"))]))
symbol("rectangle.3.offgrid.bubble")(lambda c: say(c, [(moved(g, 0, .15, .62), k) for g, k in zip(OFFGRID, ("blue", "green", "gold"))]))


# ---------------------------------------------------------------- panels with arrows and tools

TIP = poly((-.18, .26), (-.18, -.26), (.24, 0), r=.03)


@family(r"rectangle(\.portrait)?\.arrowtriangle\.2\.(inward|outward)")
def squeezed(c, m):
    a = 0 if m[1] else 90
    mini(c, lambda c: pane(c, TALL if m[1] else RECT, (), "blue"), 0, 0, .74 if m[1] else .66)
    g = moved(rotated(TIP, 180 if m[2] == "inward" else 0), .78)
    lay(Model(c, 0, 0, .1, TILT, 1.05), [(rotated(g, a+t), "red") for t in (0, 180)])


@family(r"rectangle\.(portrait|landscape)\.rotate")
def turned(c, m):
    mini(c, lambda c: pane(c, TALL if m[1] == "portrait" else RECT, (), "blue"), 0, 0, .64)
    g = arrow(arc(0, 0, .82, .82, 84, 30), .14, .42, .3) if m[1] == "portrait" else arrow(arc(0, 0, .84, .84, 14, 68), .14, .42, .3)
    lay(Model(c, 0, 0, .1, TILT, 1.05), [(rotated(g, t), "green") for t in (0, 180)])


for _n, _k in (("left", 1), ("right", -1)):
    symbol(f"rotate.{_n}")(lambda c, k=_k: (mini(c, lambda c: pane(c, SQ, (), "blue"), -.14*k, -.22, .7), lay(Model(c, 0, 0, .1, TILT, 1), [(affinity.scale(arrow(arc(0, -.1, .82, .8, 6, 72), .17, .5, .34), k, 1, origin=(0, 0)), "green")])))


def square_u(x=0, y=0, s=1.0):
    return moved(union(stroke([(-.3, .36), (-.52, .36), (-.66, .22), (-.66, -.62), (-.52, -.76), (.52, -.76), (.66, -.62), (.66, .22), (.52, .36), (.3, .36)], .17)), x, y, s)


BIG = arrow([(0, -.34), (0, .5)], .19, .62, .42)
for _d, _g, _k in (("up", BIG, "blue"), ("down", moved(mirrored(BIG, 1, -1), 0, .54), "green")):
    duo(f"square.and.arrow.{_d}", lambda g=_g, k=_k: [(square_u(), "slate"), (g, k, .06)])
    duo(f"square.and.arrow.{_d}.on.square", lambda g=_g, k=_k: [(square_u(-.1, .1, .86), "slate"), (moved(g, -.1, .1, .86), k, .06), (stroke([(.7, .2), (.82, .1), (.82, -.78), (.7, -.9), (-.28, -.9), (-.4, -.8)], .15), "grey")])
duo("rectangle.expand.vertical", lambda: [(union(*[stroke([(k*.3, .4), (k*.74, .4), (k*.84, .3), (k*.84, -.3), (k*.74, -.4), (k*.3, -.4)], .16) for k in (-1, 1)]), "slate"), (arrow([(0, .2), (0, .56)], .17, .5, .34), "blue"), (arrow([(0, -.2), (0, -.56)], .17, .5, .34), "blue")])
duo("rectangle.compress.vertical", lambda: [(rbox(-.84, -.16, .84, .16, .1), "slate"), (arrow([(0, .92), (0, .58)], .17, .5, .32), "blue"), (arrow([(0, -.92), (0, -.58)], .17, .5, .32), "blue")])
duo("rectangle.expand.diagonal", lambda: [(union(stroke([(-.1, .66), (.8, .66), (.9, .56), (.9, -.12)], .15), stroke([(.1, -.66), (-.8, -.66), (-.9, -.56), (-.9, .12)], .15)), "slate"),
                                          (moved(rotated(STRAIGHT, 135), -.58, .38, .6), "blue"), (moved(rotated(STRAIGHT, -45), .58, -.38, .6), "blue")])
duo("rectangle.and.arrow.up.right.and.arrow.down.left", lambda: [(union(stroke([(-.1, .84), (-.5, .84), (-.62, .72), (-.62, .0)], .15), stroke([(.1, -.84), (.5, -.84), (.62, -.72), (.62, .0)], .15)), "slate"),
                                                                 (moved(rotated(STRAIGHT, 45), .36, .44, .56), "blue"), (moved(rotated(STRAIGHT, 225), -.36, -.44, .56), "blue")])
symbol("rectangle.portrait.and.arrow.right", "rectangle.portrait.and.arrow.forward")(lambda c: (mini(c, lambda c: pane(c, TALL), -.26, 0, .92), lay(Model(c, .3, 0, .4, TILT, .84), [(STRAIGHT, "green")])))
symbol("rectangle.connected.to.line.below")(lambda c: (lay(Model(c, 0, 0, -.1, TILT, 1), [(rbox(-.06, -.8, .06, .2, .02), "slate"), (bar(-.86, -.76, .86, .14), "slate"), (ell(0, -.76, .17), "red", .05)]), mini(c, lambda c: pane(c, RECT, (), "blue"), 0, .32, .74)))
symbol("rectangle.and.hand.point.up.left")(lambda c: (mini(c, lambda c: pane(c, RECT, (), "blue"), -.12, .3, .8, -.3), mini(c, resolve("hand.point.up"), .26, -.34, .62, .6)))
symbol("rectangle.and.paperclip")(lambda c: (mini(c, lambda c: pane(c, RECT, (), "blue"), -.08, -.1, .88, -.2), mini(c, resolve("paperclip"), .5, .28, .58, .5)))
symbol("rectangle.dashed.and.paperclip")(lambda c: (lay(Model(c, -.08, -.1, -.1, TILT, .9), [(dashes(RECT, 14, .14, .62), "blue")]), mini(c, resolve("paperclip"), .5, .28, .58, .5)))
symbol("rectangle.and.pencil.and.ellipsis")(lambda c: (mini(c, lambda c: pane(c, rbox(-.98, -.52, .98, .52, .16), [(ell(x, 0, .12), "blue") for x in (-.6, -.2, .2)]), -.04, -.2, .92), pencil(Gear(c, .52, .24, .7, (0, 0, -38), .66), -.98, .86, .2)))
symbol("rectangle.and.text.magnifyingglass")(lambda c: (mini(c, lambda c: pane(c, RECT, [(bar(-.7, .3, .1, .14), "slate"), (bar(-.7, 0, -.1, .14), "slate"), (bar(-.7, -.3, .0, .14), "slate")], "blue"), -.1, .1, .86, -.3), mini(c, resolve("magnifyingglass"), .3, -.24, .72, .6)))
panel("rectangle.inset", RECT, lambda: [(RECT.buffer(-.26).difference(RECT.buffer(-.36)), "blue")])
symbol("viewfinder.rectangular")(lambda c: glyph(c, union(*[affinity.scale(stroke([(.48, .64), (.8, .64), (.9, .54), (.9, .24)], .16), a, b, origin=(0, 0)) for a in (-1, 1) for b in (-1, 1)]), "slate", depth=.22))


def pip(c, layers=(), inner="blue"):
    lay(pane(c, moved(RECT, -.06, .1, .92)), [(rbox(-.06, -.8, .94, -.08, .14), inner, .1), *layers], .12, .14)


symbol("pip")(lambda c: pip(c))
INTO, AWAY = moved(rotated(STRAIGHT, -45), -.56, .36, .4), moved(rotated(STRAIGHT, 135), -.56, .36, .4)
symbol("pip.enter")(lambda c: pip(c, [(INTO, "green")]))
symbol("pip.exit")(lambda c: pip(c, [(AWAY, "red")]))
symbol("pip.remove")(lambda c: pip(c, [(moved(EX, .44, -.44, .42), "white", .2)], "red"))
symbol("pip.swap")(lambda c: pip(c, [(INTO, "green"), (moved(rotated(STRAIGHT, 135), .44, -.44, .42), "white", .2)]))


# ---------------------------------------------------------------- app tiles

APP = FORMS["app"]
CUT = lambda *r: APP.intersection(rbox(*r, .001))
symbol("app.shadow")(lambda c: (lay(Model(c, .18, -.18, -.4, TILT, .84), [(APP, "dark")]), lay(Model(c, -.1, .1, .1, TILT, .84), [(APP, "blue")])))
panel("app.grid", APP, lambda: [(union(ringed(0, 0, .62, .06), ringed(0, 0, .34, .06), *[rotated(rbox(-.9, -.03, .9, .03, .001), a) for a in (0, 45, 90, 135)]).intersection(APP.buffer(-.1)), "blue")])
symbol("app.translucent")(lambda c: lay(Model(c, 0, 0, 0, TILT, 1.05), [(CUT(-1, .02, 1, 1), "blue"), (CUT(-1, -.32, 1, -.1), "#6FA2EA"), (CUT(-1, -.58, 1, -.44), "#A4C6F4"), (CUT(-1, -.8, 1, -.7), "#CFE0FA")]))
symbol("app.gift")(lambda c: (lambda m: (m.slab(APP, .3, paint("blue"), bevel=.09), lay(m, [(rbox(-.12, -.86, .12, .86, .02), "red"), (rbox(-.86, -.12, .86, .12, .02), "red"),
                                                                                         *[(stroke([(0, 0), *spline([(k*.2, .4), (k*.5, .5), (k*.56, .2)]), (0, 0)], .15), "red", .1) for k in (-1, 1)], (ell(0, 0, .17), "red", .14)], .13, .12)))(Model(c, 0, 0, 0, TILT, 1.05)))
RIMS = [(APP.buffer(-.09).difference(moved(APP.buffer(-.09), k*.16, -k*.16)).buffer(-.02).buffer(.02), "white") for k in (1, -1)]
RIMS = [(g.difference(stroke([(-1, -1), (1, 1)], .8)), k) for g, k in RIMS]
symbol("app.specular")(lambda c: (lambda m: (m.slab(APP, .3, paint("blue"), bevel=.09), lay(m, RIMS, .13, .08)))(Model(c, 0, 0, 0, TILT, 1.05)))
symbol("app.background.dotted")(lambda c: (lay(Model(c, 0, 0, -.2, TILT, 1), [(ell(x, y, .07), "grey") for x in np.linspace(-.84, .84, 7) for y in np.linspace(-.84, .84, 7) if abs(x)+abs(y) < 1.6], 0, .14), lay(Model(c, 0, 0, .2, TILT, .56), [(APP, "blue")])))
symbol("app.connected.to.app.below")(lambda c: lay(Model(c, 0, 0, 0, TILT, 1), [(stroke([(-.1, .46), (.52, .46), (.62, .36), (.62, -.1)], .13), "slate"), (moved(APP, -.4, .46, .5), "blue", .06), (moved(APP, .36, -.46, .5), "green", .06)]))

for _n, _f, _k in (("small", APP, 1), ("medium", RECT, 1), ("large", rbox(-.86, -.86, .86, .86, .2), 2), ("extralarge", rbox(-.98, -.86, .98, .86, .2), 3)):
    panel(f"widget.{_n}", _f, lambda f=_f, n=_k: (lambda x0, y0, x1, y1: [(rbox(x0+.24, y1-.7, x0+.7, y1-.24, .08), "blue")] + [(bar(x0+.24, y0+.28+i*.27, x1-.24, .13), "slate") for i in range(n)])(*f.bounds))


# ---------------------------------------------------------------- layers

HEIGHTS = {2: (-.32, .32), 3: (-.46, 0, .46)}


def layers(c, n, hot=None, turn=None, color="blue"):
    """Tiles lying above each other; turn ("left" or "right") stands them up in a row instead."""
    g = Gear(c, 0, 0, 0, (32, -45, 0), .92 if n == 3 else 1)
    for i, y in enumerate(HEIGHTS[n]):
        k = paint(color) if hot is None or hot == i else "white"
        if turn:
            q = [paint("grey"), paint("#8DB4F0"), paint(color)][i] if hot is None else k
            at, size = ((y, 0, 0), (.12, 1.08, 1.0)) if turn == "right" else ((0, 0, y), (1.0, 1.08, .12))
            g.box(*at, *size, q, .05)
        else:
            q = [paint("grey"), paint("#8DB4F0"), paint(color)][i+3-n] if hot is None else k
            g.box(0, y, 0, 1.16, .13, 1.16, q, .05)


@family(r"square\.([23])\.layers\.3d(?:\.(top|middle|bottom)\.filled)?")
def tiles(c, m):
    n = int(m[1])
    layers(c, n, {"top": n-1, "middle": 1, "bottom": 0}.get(m[2]))


symbol("square.stack.3d.up")(lambda c: layers(c, 3))
symbol("square.3.layers.3d.down.right", "square.3.layers.3d.down.forward")(lambda c: layers(c, 3, None, "right"))
symbol("square.3.layers.3d.down.left", "square.3.layers.3d.down.backward")(lambda c: layers(c, 3, None, "left"))
symbol("square.stack.3d.down.right", "square.stack.3d.down.forward")(lambda c: layers(c, 3, 2, "right"))


def dotted_layers(c, flat_):
    layers(c, 3, 2, None if flat_ else "right")
    g = Gear(c, 0, 0, 0, (32, -45, 0), .92)
    for y in np.linspace(-.46, .3, 6):
        for a in (-1, 1):
            g.ball(*((a*.58, y, a*-.58) if flat_ else (y, .54*a, -.5*a)), .05, paint("red"))


symbol("square.stack.3d.down.dottedline")(lambda c: dotted_layers(c, True))
symbol("square.stack.3d.forward.dottedline")(lambda c: dotted_layers(c, False))


# ---------------------------------------------------------------- the pointer

symbol("pointer.arrow")(lambda c: cursor(c, .02, 0, 1.12))
symbol("pointer.arrow.rays")(lambda c: (lay(Model(c, 0, 0, -.1, TILT, 1), [(rotated(rbox(.52, -.07, .9, .07, .06), a), "gold") for a in range(0, 360, 45) if a != 315]), cursor(c, .14, -.2, .86, .3)))


@family(r"pointer\.arrow\.(click|click\.2|motionlines|motionlines\.click)")
def clicking(c, m):
    at = Model(c, 0, 0, -.1, TILT, 1)
    ringlet = lambda r: stroke(arc(0, .06, r, r, -20, 250, 50), .13)
    if "click" in m[1]:
        lay(at, [(ringlet(.8), "blue")] + ([(ringlet(.5), "blue")] if m[1][-1] == "2" else []))
    if "motion" in m[1]:
        s = .8 if "click" in m[1] else 1
        lay(at, [(bar(x, y, x+w, .12), "gold") for x, y, w in ((.12*s-.08, .5*s, .5), (.28*s, .24*s, .56), (.4*s, -.02*s, .5))] if s == 1 else [(bar(.34, y, .34+w, .1), "gold") for y, w in ((-.02, .4), (-.22, .5), (-.42, .4))])
        cursor(c, -.24 if s == 1 else .08, -.02 if s == 1 else -.3, 1.0 if s == 1 else .8, .3)
    else:
        cursor(c, .18, -.24, .84, .3)


MENU = lambda c: pane(c, rbox(-.7, -.84, .7, .84, .12), [(bar(-.48, y, .48 if y != -.5 else .1, .14), "blue" if y > .3 else "slate") for y in (.5, .17, -.17, -.5)])
symbol("contextualmenu.and.pointer.arrow")(lambda c: (mini(c, MENU, .22, -.16, .86, -.2), cursor(c, -.5, .5, .62, .5)))
symbol("filemenu.and.pointer.arrow")(lambda c: (mini(c, lambda c: pane(c, RECT, [(rbox(-.84, .22, .84, .54, .04), "blue"), (bar(-.7, 0, .4, .14), "slate"), (bar(-.7, -.32, .1, .14), "slate")]), -.06, .12, .92, -.2), cursor(c, .48, -.38, .7, .5)))
symbol("dots.and.line.vertical.and.pointer.arrow.rectangle")(lambda c: (pane(c, RECT, [(rbox(-.05, -.6, .05, .6, .01), "slate"), *[(ell(x, 0, .1), "blue") for x in (-.66, -.36)]]), cursor(c, .5, -.02, .6, .3)))


# ---------------------------------------------------------------- points and paths

def route(kind, a, b):
    """A path between two ends. Ends: "o" an open point, "x" a filled one, ">" an arrow head, "u" a hook with an arrow head."""
    if kind == "s":
        p = [(-.6, -.72), (.36, -.72), *arc(.42, -.36, .3, .36, -90, 90, 20), (-.36, 0), *arc(-.42, .36, .3, .36, 270, 90, 20), (.6, .72)]
    else:
        p = [(-.6, .66), *spline([(-.5, .3), (-.3, .06), (0, 0), (.3, -.06), (.5, -.3)]), (.6, -.66)]
    p = [tuple(q) for q in p]
    out = []
    if b == ">":
        out.append((arrow(p[:-1]+[(.4, .72)], .16, .5, .36), "slate"))
    elif b == "u":
        q = [(-.6, -.72), (.36, -.72), *arc(.4, -.46, .26, .26, -90, 90, 20), (-.3, -.2), *arc(-.34, .04, .24, .24, 270, 90, 20), (.4, .28), *arc(.44, .51, .23, .23, -90, 90, 20), (.14, .74)]
        out.append((arrow(q, .16, .44, .3), "slate"))
    elif a == ">":
        out.append((arrow(p[::-1][:-1]+[(-.04, -.72)], .16, .48, .32), "slate"))
    else:
        out.append((stroke(p, .16), "slate"))
    return out, p


def ends(c, kind, a, b, spots):
    path, _ = route(kind, a, b)
    m = lay(Model(c, 0, 0, 0, (-8, 12, 0)), path, 0, .18)
    for (x, y), e in zip(spots, (a if a in "ox" else ("x" if a == "X" else "o"), b)):
        if e in "ox":
            m.slab(ell(x, y, .21), .3, paint("blue"), z=.03, bevel=.09)
            if e == "o":
                m.slab(ell(x, y, .11), .06, "white", z=.17, bevel=.02)


@family(r"point\.bottomleft(\.filled)?\.forward\.to\.(?:point\.topright(\.filled)?|arrow\.triangle(\.uturn)?)\.scurvepath")
def s_curve(c, m):
    b = ("u" if m[3] else ">") if "arrow.triangle" in m[0] else "x" if m[2] else "o"
    ends(c, "s", "x" if m[1] else "o", b, ((-.68, -.72), (.68, .72)))


@family(r"point\.topright(\.filled)?\.arrow\.triangle\.backward\.to\.point\.bottomleft(\.filled)?\.scurvepath")
def s_curve_back(c, m):
    m1 = lay(Model(c, 0, 0, 0, (-8, 12, 0)), route("s", ">", "o")[0], 0, .18)
    for x, y, on in ((-.7, -.72, m[2]), (.68, .72, m[1])):
        m1.slab(ell(x, y, .21), .3, paint("blue"), z=.03, bevel=.09)
        if not on:
            m1.slab(ell(x, y, .11), .06, "white", z=.17, bevel=.02)


@family(r"point\.topleft(\.filled)?\.down\.to\.point\.bottomright(\.filled)?\.curvepath")
def curve(c, m):
    ends(c, "c", "x" if m[1] else "o", "x" if m[2] else "o", ((-.62, .7), (.62, -.7)))


CAPS = rbox(-.92, -.62, .92, .42, .5)
duo("point.forward.to.point.capsulepath", lambda: [(CAPS.difference(CAPS.buffer(-.16)), "slate"), (ell(0, .34, .24), "blue", .06), (ell(0, .34, .12), "white", .1)])
TRI3 = [(-.62, .56), (.62, .56), (0, -.58)]
duo("point.3.filled.connected.trianglepath.dotted", lambda: [(dots(TRI3+TRI3[:1], .2, .06, True), "slate"), *[(ell(x, y, .26), "blue", .06) for x, y in TRI3]])
GUIDE = [(rbox(-.07, -.6, .07, .6, .01), "slate"), (ell(0, .66, .24), "blue"), (ell(0, -.66, .24), "blue")]
duo("guidepoint.vertical", lambda: GUIDE)
duo("guidepoint.horizontal", lambda: [(rotated(g, 90), k) for g, k in GUIDE])
duo("guidepoint.vertical.arrowtriangle.forward", lambda: [*[(moved(g, -.4), k) for g, k in GUIDE], (moved(TRIANGLE, .3, 0, .7), "green")])
duo("guidepoint.vertical.numbers", lambda: [*[(moved(g, -.7), k) for g, k in GUIDE], (text("123", .3, 0, .56, 1.1), "royal"), *[(dots([(-.3, y), (.86, y)], .2, .06), "slate") for y in (-.66, .66)]])
duo("selection.pin.in.out", lambda: [(stroke([(-.4, .6), (-.4, -.5), (.4, -.5)], .15), "slate"), (stroke([(-.4, .5), (.4, .5), (.4, -.6)], .15), "slate"), (ell(-.4, .72, .19), "blue", .05), (ell(.4, -.72, .19), "blue", .05)])
duo("crop", lambda: [(stroke([(-.4, .84), (-.4, -.44), (.84, -.44)], .2), "blue"), (stroke([(-.84, .44), (.4, .44), (.4, -.84)], .2), "slate")])
duo("crop.rotate", lambda: [(stroke([(-.28, .6), (-.28, -.3), (.6, -.3)], .16), "blue"), (stroke([(-.6, .3), (.28, .3), (.28, -.6)], .16), "slate"), *[(rotated(arrow(arc(0, 0, .8, .8, 12, 62), .13, .4, .28), a), "green") for a in (0, 180)]])
duo("flowchart", lambda: [(rbox(-.07, -.4, .07, .6, .01), "slate"), (rbox(-.7, .4, .7, .86, .12), "blue"), (rbox(-.7, -.28, .7, .18, .12), "gold"), (poly((-.26, -.5), (.26, -.5), (0, -.88), r=.03), "red")])


# ---------------------------------------------------------------- sliders

def slid(c, layers_, over=None):
    """Something above a slider."""
    m = lay(Model(c, 0, 0, 0, (-7, 10, 0), 1.02), [(rbox(-.88, -.74, .88, -.6, .07), "slate"), *layers_])
    m.slab(rbox(-.88, -.74, .3, -.6, .07), .26, paint("blue"), bevel=.05); m.slab(ell(.3, -.67, .19), .32, "white", z=.02, bevel=.09)
    if over:
        over(c)


@family(r"slider\.horizontal\.below\.circle\.(left|right)half\.filled(\.inverse)?")
def contrast(c, m):
    k = -1 if m[1] == "left" else 1
    k = -k if m[2] else k
    slid(c, [], lambda c: mini(c, lambda c: pane(c, ROUND, [(ROUND.buffer(-.12).intersection(rbox(min(0, k), -1, max(0, k), 1, .001)), "blue")], "blue"), 0, .3, .66))


TWO = rbox(-.38, -.36, .38, .36, .1)
symbol("slider.horizontal.below.rectangle")(lambda c: slid(c, [], lambda c: mini(c, lambda c: pane(c, RECT, (), "blue"), 0, .32, .74)))
for _n, _l, _r in (("and.square", "blue", "blue"), ("and.square.filled", "grey", "blue"), ("filled.and.square", "blue", "grey")):
    symbol("slider.horizontal.below.square."+_n)(lambda c, l=_l, r=_r: slid(c, [(moved(TWO, -.46, .3), l), (moved(TWO, .46, .3), r)]))
symbol("slider.horizontal.below.sun.max")(lambda c: slid(c, [], lambda c: mini(c, resolve("sun.max"), 0, .3, .64)))
SPINS = lambda: moved(union(*[rotated(arrow(arc(0, 0, .5, .5, 8, 128), .2, .56, .38), a) for a in (0, 180)]), 0, 0, 1.0)
KNOBS = lambda c: pane(c, RECT, [g for y, x in ((.24, .3), (-.24, -.3)) for g in ((bar(-.7, y, .7, .12), "slate"), (ell(x, y, .17), "blue", .06))])
symbol("slider.horizontal.2.rectangle.and.arrow.trianglehead.2.clockwise.rotate.90")(lambda c: (base(c, KNOBS), badge(c, SPINS(), "green")))
symbol("slider.horizontal.2.gobackward")(lambda c: (base(c, resolve("slider.horizontal.2")), badge(c, MARKS["gobackward"](), "orange")))


# ---------------------------------------------------------------- codes, waves and odds and ends

BARCODE = [(-.78, .1), (-.6, .05), (-.48, .14), (-.24, .05), (-.1, .1), (.08, .16), (.32, .05), (.44, .1), (.62, .05), (.73, .09)]
symbol("barcode")(lambda c: (lambda m: (m.slab(rbox(-.96, -.72, .96, .72, .08), .16, "white", bevel=.05), [m.slab(rbox(x, -.54, x+w, .54, .008), .06, paint("dark"), z=.08, bevel=.012) for x, w in BARCODE]))(Model(c, 0, 0, 0, TILT, 1.03)))


def qr():
    out = []
    for x, y in ((-.42, .42), (.42, .42), (-.42, -.42)):
        out += [rbox(x-.3, y-.3, x+.3, y+.3, .03).difference(rbox(x-.19, y-.19, x+.19, y+.19, .01)), rbox(x-.1, y-.1, x+.1, y+.1, .01)]
    u = .2
    out += [rbox(.12+i*u, -.72+j*u, .12+i*u+u, -.72+j*u+u, .005) for i, j in ((0, 2), (2, 2), (1, 1), (0, 0), (2, 0))]
    return union(*out)


symbol("qrcode")(lambda c: (lambda m: (m.slab(rbox(-.9, -.9, .9, .9, .1), .16, "white", bevel=.05), m.slab(qr(), .06, paint("dark"), z=.08, bevel=.012)))(Model(c, 0, 0, 0, TILT, 1.03)))
FAN = lambda a, r=1.16: Polygon([(0, -.62), *arc(0, -.62, r, r, 90-a, 90+a, 40)])
symbol("field.of.view.wide")(lambda c: lay(Model(c, 0, 0, 0, (-8, 12, 0)), fit([(soft(FAN(42, 1.3), .06), "blue"), (FAN(34, 1.12).buffer(-.03), "#A9D4FA", .08)])))
symbol("field.of.view.ultrawide")(lambda c: lay(Model(c, 0, 0, 0, (-8, 12, 0)), fit([(soft(FAN(62, 1.2), .06), "blue"), (FAN(53, 1.04).buffer(-.03), "#A9D4FA", .08)], 1.86)))
WIND = soft(Polygon([*arc(0, -1.3, 2.1, 2.1, 62, 118, 40), *arc(0, -1.3, 1.0, 1.0, 118, 62, 30)]), .08)
symbol("info.windshield")(lambda c: lay(Model(c, 0, 0, 0, (-8, 12, 0)), fit([(WIND, "slate"), (WIND.buffer(-.12), "#BFE0FB", .08), (moved(MARKS["info"](), 0, .28, .46), "blue", .16)], 1.86)))
duo("kashida.arabic", lambda: [(stroke(spline([(-.92, -.1), (-.86, .34), (-.6, .3), (-.3, .28), (.0, .3), (.3, .28), (.6, .3), (.86, .5), (.7, .72), (.54, .5), (.7, .3), (.94, .3)]), .15), "royal"),
                               (ringed(-.6, .46, .15, .13), "royal"), (moved(BOTH, 0, -.4, 1.05), "green")])
duo("signature", lambda: [(stroke(spline([(-.44, -.16), (-.1, .5), (.1, .66), (.02, .1), (-.2, -.36), (-.34, -.14), (.0, .1), (.22, .08), (.16, -.12), (.34, .1), (.44, -.1), (.6, .08), (.86, .06)]), .11), "royal"),
                          (moved(EX, -.74, -.2, .2), "red"), (bar(-.92, -.52, .92, .1), "slate")])
duo("eye.half.closed", lambda: [(ell(0, -.44, .98).intersection(ell(0, .44, .98)).difference(rbox(-1, .08, 1, 1, .001)), "white"), (ell(0, 0, .3).difference(rbox(-1, .08, 1, 1, .001)), "blue", .08), (ell(0, 0, .13).difference(rbox(-1, .06, 1, 1, .001)), "dark", .14),
                                (ell(0, -.44, .98).intersection(ell(0, .44, .98)).buffer(.05).intersection(rbox(-1.1, .04, 1.1, 1, .001)), "slate", .06), (stroke(arc(0, .44, .98, .98, 207, 333, 40), .11), "slate", .06)], size=1.86)


@symbol("memories")
def memories(c):
    lay(Model(c, 0, 0, 0, (-8, 12, 0)), [(mirrored(arrow(arc(0, 0, .74, .74, 334, 42, 60), .17, .52, .36)), "blue"), (moved(TRIANGLE, .02, 0, .62), "green")])


@symbol("environments")
def environments(c):
    m = Model(c, 0, 0, 0, (-8, 12, 0), 1.0)
    lay(m, [(poly((-.0, -.62), (.94, -.62), (.48, .22), r=.05), "green"), (poly((-.94, -.62), (.46, -.62), (-.24, .5), r=.05), "blue", .1), (moved(TWINKLE, .5, .58, .46), "gold")])

