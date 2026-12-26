"""Flat signs as outlines in the unit square: they stand alone as solids or sit on a plate. MARKS maps a name to a function."""
import math
import re

from emojikit.gear import spark
from emojikit.lettering import text
from emojikit.shapes import *
from emojikit.signs import arrow, lines, mirrored, moved, ringed, rotated, sixpoint, soften

W = .24                                   # stroke width of line signs
MARKS = {}


def mark(*names):
    def deco(fn):
        for n in names:
            MARKS[n] = fn
        return fn
    return deco


def put(names, fn):
    mark(*names.split())(fn)


# ---------------------------------------------------------------- letters, numbers, currency

SYMBOL = dict(australsign="₳", bahtsign="฿", cedisign="₵", centsign="¢", coloncurrencysign="₡", dollarsign="$", dongsign="₫", eurosign="€",
              florinsign="ƒ", francsign="₣", guaranisign="₲", kipsign="₭", nairasign="₦", pesosign="₱", sterlingsign="£", wonsign="₩", yensign="¥",
              shekelsign="₪", sheqelsign="₪", numbersign="#", paragraphsign="¶", degreesign="°", chineseyuanrenminbisign="¥", cruzeirosign="₢",
              australiandollarsign="A$", singaporedollarsign="S$", brazilianrealsign="R$", malaysianringgitsign="RM", peruviansolessign="S/",
              danishkronesign="kr", norwegiankronesign="kr", swedishkronasign="kr", polishzlotysign="zł", parkingsign="P", at="@", percent="%", number="#",
              asterisk="*", ampersand="&", exclamationmark="!", questionmark="?", exclamationmark_2="!!", exclamationmark_questionmark="!?")


def written(s):
    return text(s, 0, 0, 1.16 if len(s) == 1 else .96 if len(s) == 2 else .72, 1.5)


def crossed(letter, *bars, h=1.16):
    """A letter with bars through it: most currency signs."""
    return union(text(letter, 0, 0, h), *[stroke(b, .13) for b in bars])


SIGNS = {
    "bitcoinsign": lambda: union(text("B", .02, 0, .98), *[rbox(x-.06, y-.1, x+.06, y+.1, .02) for x in (-.14, .1) for y in (-.56, .56)]),
    "rublesign": lambda: crossed("P", [(-.46, -.1), (.2, -.1)], [(-.46, -.33), (.2, -.33)]),
    "indianrupeesign": lambda: union(stroke([(-.4, .54), (.42, .54)], .15), stroke([(-.4, .24), (.42, .24)], .15), stroke([(-.4, .54), (-.1, .54), *arc(-.08, .24, .3, .3, 90, -90), (-.38, -.06), (.26, -.62)], .17)),
    "turkishlirasign": lambda: union(stroke([(-.14, .62), (-.14, -.56), *arc(-.14, .02, .58, .58, -88, -4)], .17), stroke([(-.46, .06), (.3, .34)], .13), stroke([(-.46, -.2), (.3, .08)], .13)),
    "larisign": lambda: union(stroke([*arc(0, -.02, .44, .44, 0, 270)], .17), stroke([(-.44, -.5), (.44, -.5)], .17), stroke([(-.12, .1), (-.12, .66)], .13), stroke([(.12, .1), (.12, .66)], .13)),
    "manatsign": lambda: union(stroke([(-.44, -.5), *arc(0, -.02, .44, .46, 180, 0), (.44, -.5)], .17), stroke([(0, .62), (0, -.5)], .15)),
    "tengesign": lambda: union(stroke([(-.44, .56), (.44, .56)], .15), stroke([(-.44, .26), (.44, .26)], .15), stroke([(0, .26), (0, -.58)], .18)),
    "tugriksign": lambda: crossed("T", [(-.3, -.12), (.3, .1)], [(-.3, -.36), (.3, -.14)]),
    "hryvniasign": lambda: union(stroke(spline([(-.36, .34), (-.1, .56), (.3, .42), (.22, .12), (-.22, -.12), (-.3, -.42), (.1, -.56), (.36, -.34)]), .17), stroke([(-.5, .12), (.5, .12)], .11), stroke([(-.5, -.12), (.5, -.12)], .11)),
    "millsign": lambda: union(text("m", 0, 0, .8), stroke([(-.42, -.62), (.42, .62)], .11)),
    "lirasign": lambda: union(text("£", 0, 0, 1.16), stroke([(-.4, .1), (.24, .1)], .1)),
    "pesetasign": lambda: written("Pt"),
    "cruzeirosign": lambda: union(text("C", 0, 0, 1.1), stroke([(.06, -.5), (.06, .2)], .12)),
    "eurozonesign": lambda: written("€"),
    "rupeesign": lambda: written("Rs"),
}


def lettered(n):
    """Outline for a name that is a letter, a number or a currency sign, else None."""
    if n in SIGNS:
        return SIGNS[n]()
    if n in SYMBOL:
        return written(SYMBOL[n])
    if re.fullmatch(r"[a-z]|\d+|[lr][1-4]|z[lr]|[lr][bstcm]\d?|2h|4[ahkl]|abc|abs|ac|hd|sos|fn|kph|mph|tsa|fx|fps", n):
        return written(n.upper() if n not in ("abc", "kph", "mph", "fx", "fn") else n)
    return None


# ---------------------------------------------------------------- arrows

DIRECTIONS = {"right": 0, "up.right": 45, "up": 90, "up.left": 135, "left": 180, "down.left": 225, "down": 270, "down.right": 315,
              "forward": 0, "up.forward": 45, "up.backward": 135, "backward": 180, "down.backward": 225, "down.forward": 315}
STRAIGHT = arrow([(-.66, 0), (.1, 0)], .3, .94, .56)
FAT = arrow([(-.72, 0), (.0, 0)], .56, 1.32, .72, r=.05)
CHEVRON = stroke([(-.24, .56), (.3, 0), (-.24, -.56)], .27)
TRIANGLE = poly((-.4, .6), (-.4, -.6), (.62, 0), r=.07)
WALL = rbox(-.1, -.62, .1, .62, .05)
LINE = rbox(-.64, -.1, .64, .1, .05)

for _d, _a in DIRECTIONS.items():
    MARKS[f"arrow.{_d}"] = lambda a=_a: rotated(STRAIGHT, a)
    MARKS[f"arrowshape.{_d}"] = lambda a=_a: rotated(FAT, a)
    MARKS[f"arrow.{_d}.to.line"] = MARKS[f"arrow.{_d}.to.line.compact"] = lambda a=_a: rotated(union(moved(STRAIGHT, -.16, 0, .88), moved(WALL, .56)), a)
    MARKS[f"arrow.{_d}.to.line.alt"] = MARKS[f"arrow.{_d}.from.line"] = lambda a=_a: rotated(union(moved(STRAIGHT, .16, 0, .88), moved(WALL, -.62)), a)
    if "." not in _d:
        MARKS[f"chevron.{_d}"] = lambda a=_a: rotated(CHEVRON, a)
        MARKS[f"chevron.{_d}.2"] = lambda a=_a: rotated(union(moved(CHEVRON, -.28), moved(CHEVRON, .26)), a)
        MARKS[f"chevron.{_d}.to.line"] = lambda a=_a: rotated(union(moved(CHEVRON, -.14), moved(WALL, .5)), a)
        MARKS[f"chevron.compact.{_d}"] = lambda a=_a: rotated(stroke([(-.1, .7), (.16, 0), (-.1, -.7)], .22), a)
        MARKS[f"arrowtriangle.{_d}"] = lambda a=_a: rotated(TRIANGLE, a)

def both(a):
    return rotated(arrow([(-.17, 0), (.17, 0)], .28, .8, .5, both=True), a)

put("arrow.left.and.right arrow.left.arrow.right.horizontal", lambda: both(0))
put("arrowshape.left.arrowshape.right", lambda: arrow([(-.2, 0), (.2, 0)], .44, 1.1, .56, both=True))
put("arrow.up.and.down arrow.up.arrow.down.vertical", lambda: both(90))
put("arrow.up.and.down.and.arrow.left.and.right arrow.4", lambda: soften(union(*[rotated(arrow([(0, 0), (.36, 0)], .2, .5, .34), a) for a in range(0, 360, 90)]), .02))
SLIM = arrow([(-.62, 0), (.16, 0)], .22, .56, .42)
put("arrow.left.arrow.right", lambda: union(moved(rotated(SLIM, 180), 0, .32), moved(SLIM, 0, -.32)))
put("arrow.right.arrow.left", lambda: union(moved(SLIM, 0, .32), moved(rotated(SLIM, 180), 0, -.32)))
put("arrow.up.arrow.down", lambda: union(moved(rotated(SLIM, 90), -.32), moved(rotated(SLIM, -90), .32)))
put("chevron.left.forwardslash.chevron.right", lambda: union(moved(rotated(CHEVRON, 180), -.52, 0, .66), moved(CHEVRON, .52, 0, .66), stroke([(-.12, -.5), (.12, .5)], .15)))
put("chevron.up.chevron.down", lambda: union(moved(rotated(CHEVRON, 90), 0, .4, .72), moved(rotated(CHEVRON, -90), 0, -.4, .72)))
put("chevron.up.forward.2", lambda: rotated(union(moved(CHEVRON, -.28), moved(CHEVRON, .26)), 45))
CURL = arrow(arc(0, -.04, .5, .5, 62, -210), .22, .58, .38)
put("arrow.clockwise arrow.trianglehead.clockwise goforward", lambda: CURL)
put("arrow.counterclockwise arrow.trianglehead.counterclockwise gobackward", lambda: mirrored(CURL))
RETURN = arrow([(.56, .5), (.56, -.1), (-.1, -.1)], .24, .74, .5)
put("return return.left arrow.turn.down.left", lambda: RETURN)
put("return.right arrow.turn.down.right", lambda: mirrored(RETURN))
put("arrow.turn.up.left", lambda: mirrored(RETURN, 1, -1))
put("arrow.turn.up.right", lambda: rotated(RETURN, 180))
HOOK = arrow([(-.3, .4), *arc(.2, .08, .32, .32, 90, -90), (-.1, -.24)], .24, .72, .46)
put("arrow.uturn.backward arrow.uturn.left", lambda: mirrored(HOOK, 1, -1))
put("arrow.uturn.forward arrow.uturn.right", lambda: rotated(HOOK, 180))
put("arrow.uturn.down", lambda: rotated(HOOK, 90))
put("arrow.uturn.up", lambda: mirrored(rotated(HOOK, 90), 1, -1))
REPLY = soften(union(poly((-.72, .1), (-.02, .66), (-.02, -.46), r=.04), stroke(spline([(-.1, .1), (.36, .02), (.62, -.5)]), .3)), .04)
put("arrowshape.turn.up.left arrowshape.turn.up.backward", lambda: REPLY)
put("arrowshape.turn.up.right arrowshape.turn.up.forward", lambda: mirrored(REPLY))
put("arrowshape.turn.up.left.2 arrowshape.turn.up.backward.2", lambda: union(moved(REPLY, .14, 0, .86), stroke([(-.3, .56), (-.76, .09), (-.3, -.4)], .17)))
put("arrow.triangle.branch arrow.branch arrow.trianglehead.branch", lambda: union(arrow([(-.36, -.7), (-.36, .28)], .2, .52, .4), stroke(spline([(-.36, -.34), (-.2, -.1), (.2, .02), (.38, .3)]), .18), ell(.42, .42, .22)))


# ---------------------------------------------------------------- signs

PLUS = union(rbox(-.62, -.15, .62, .15, .06), rbox(-.15, -.62, .15, .62, .06))
MINUS = rbox(-.62, -.15, .62, .15, .06)
CROSS = rotated(PLUS, 45)
CHECK = stroke([(-.54, -.04), (-.16, -.44), (.56, .46)], .28)
put("plus", lambda: PLUS)
put("minus", lambda: MINUS)
put("xmark multiply clear", lambda: CROSS)
put("checkmark", lambda: CHECK)
put("divide", lambda: union(MINUS, ell(0, .44, .17), ell(0, -.44, .17)))
put("equal", lambda: union(moved(MINUS, 0, .24), moved(MINUS, 0, -.24)))
put("notequal", lambda: union(moved(MINUS, 0, .24), moved(MINUS, 0, -.24), stroke([(-.26, -.62), (.26, .62)], .18)))
put("lessthan", lambda: moved(rotated(CHEVRON, 180), 0, 0, 1.0))
put("greaterthan", lambda: CHEVRON)
put("lessthanorequalto", lambda: union(moved(rotated(CHEVRON, 180), 0, .2, .78), moved(MINUS, 0, -.52, .8)))
put("greaterthanorequalto", lambda: union(moved(CHEVRON, 0, .2, .78), moved(MINUS, 0, -.52, .8)))
put("plusminus", lambda: union(moved(PLUS, 0, .22, .76), moved(MINUS, 0, -.52, .8)))
put("plus.forwardslash.minus", lambda: union(moved(PLUS, -.36, .34, .5), moved(MINUS, .36, -.34, .5), stroke([(-.42, -.52), (.42, .52)], .15)))
put("percent", lambda: union(ringed(-.36, .36, .19, .16), ringed(.36, -.36, .19, .16), stroke([(-.44, -.56), (.44, .56)], .17)))
put("sum", lambda: stroke([(.46, .44), (.46, .6), (-.46, .6), (.06, 0), (-.46, -.6), (.46, -.6), (.46, -.44)], .2))
put("squareroot x.squareroot", lambda: stroke([(-.72, 0), (-.5, .06), (-.24, -.52), (.06, .54), (.7, .54)], .2))
put("function", lambda: text("f", 0, 0, 1.2))
put("infinity", lambda: LineString([(.66*math.sin(t), .36*math.sin(2*t)) for t in np.linspace(0, 2*math.pi, 80)]).buffer(.12))
put("ellipsis", lambda: union(*[ell(x, 0, .17) for x in (-.5, 0, .5)]))
put("slash", lambda: stroke([(-.42, -.6), (.42, .6)], .24))
put("ellipsis.vertical", lambda: union(*[ell(0, x, .17) for x in (-.5, 0, .5)]))
put("circle.grid.2x1", lambda: union(ell(-.36, 0, .27), ell(.36, 0, .27)))
put("circle.grid.2x2", lambda: union(*[ell(x, y, .24) for x in (-.32, .32) for y in (-.32, .32)]))
put("circle.grid.3x3", lambda: union(*[ell(x, y, .16) for x in (-.46, 0, .46) for y in (-.46, 0, .46)]))
put("square.grid.2x2", lambda: union(*[rbox(x-.25, y-.25, x+.25, y+.25, .06) for x in (-.32, .32) for y in (-.32, .32)]))
put("square.grid.3x3", lambda: union(*[rbox(x-.17, y-.17, x+.17, y+.17, .04) for x in (-.46, 0, .46) for y in (-.46, 0, .46)]))
put("curlybraces", lambda: union(text("{", -.34, 0, 1.24), text("}", .34, 0, 1.24)))
put("parentheses", lambda: union(text("(", -.36, 0, 1.24), text(")", .36, 0, 1.24)))
put("quote.opening", lambda: text("“", 0, 0, .7))
put("quote.closing", lambda: text("”", 0, 0, .7))
put("command", lambda: union(*[ringed(x, y, .2, .17) for x in (-.44, .44) for y in (-.44, .44)],
                                stroke([(-.24, .44), (-.24, -.44)], .17), stroke([(.24, .44), (.24, -.44)], .17), stroke([(-.44, .24), (.44, .24)], .17), stroke([(-.44, -.24), (.44, -.24)], .17)))
put("option alt", lambda: union(stroke([(-.62, .42), (-.26, .42), (.22, -.44), (.62, -.44)], .2), stroke([(.16, .42), (.62, .42)], .2)))
put("control", lambda: moved(rotated(CHEVRON, 90), 0, 0, 1.0))
UPARROW = Polygon([(0, .68), (.62, .04), (.28, .04), (.28, -.52), (-.28, -.52), (-.28, .04), (-.62, .04)])
put("shift", lambda: soften(UPARROW, .05))
put("capslock", lambda: union(moved(soften(UPARROW, .05), 0, .14, .86), rbox(-.24, -.62, .24, -.44, .04)))
put("escape", lambda: union(arrow([(.08, -.08), (-.3, .3)], .18, .5, .36), stroke(arc(.06, -.06, .52, .52, 100, -190), .18)))
put("delete.left delete.backward", lambda: poly((-.86, 0), (-.36, .5), (.76, .5), (.76, -.5), (-.36, -.5), r=.08).difference(moved(rotated(PLUS, 45), .2, 0, .5)))
put("delete.right delete.forward", lambda: mirrored(MARKS["delete.left"]()))
BOLT = poly((.16, .72), (-.46, -.1), (-.06, -.1), (-.16, -.72), (.46, .12), (.06, .12), r=.03)
put("bolt", lambda: BOLT)
put("bolt.horizontal", lambda: rotated(BOLT, 90))
put("power", lambda: union(ringed(0, -.06, .48, .2).difference(rbox(-.24, .1, .24, .8, .001)), rbox(-.1, -.02, .1, .66, .06)))
put("poweron", lambda: rbox(-.12, -.6, .12, .6, .06))
put("poweroff", lambda: ringed(0, 0, .48, .2))
put("powersleep", lambda: ell(0, 0, .6).difference(ell(.3, .22, .5)))
put("play", lambda: TRIANGLE)
put("pause", lambda: union(rbox(-.46, -.56, -.14, .56, .06), rbox(.14, -.56, .46, .56, .06)))
put("stop", lambda: rbox(-.5, -.5, .5, .5, .1))
put("playpause", lambda: union(moved(TRIANGLE, -.36, 0, .76), rbox(.2, -.46, .38, .46, .04), rbox(.52, -.46, .7, .46, .04)))
PAIR = lambda: union(moved(TRIANGLE, -.38, 0, .7), moved(TRIANGLE, .24, 0, .7))
put("forward", PAIR)
put("backward", lambda: rotated(PAIR(), 180))
END = lambda: union(moved(TRIANGLE, -.42, 0, .62), moved(TRIANGLE, .1, 0, .62), rbox(.54, -.38, .72, .38, .04))
put("forward.end", END)
put("backward.end", lambda: rotated(END(), 180))
FRAME = lambda: union(rbox(-.56, -.5, -.34, .5, .05), moved(TRIANGLE, .12, 0, .8))
put("forward.frame", FRAME)
put("backward.frame", lambda: rotated(FRAME(), 180))
put("eject", lambda: union(poly((-.62, -.1), (.62, -.1), (0, .58), r=.06), rbox(-.62, -.5, .62, -.28, .05)))
put("repeat", lambda: union(*[rotated(arrow([(-.62, -.06), (-.62, .14), (-.42, .34), (.26, .34)], .19, .5, .36, r=.02), a) for a in (0, 180)]))
put("info", lambda: union(ell(0, .5, .15), rbox(-.13, -.6, .13, .22, .05)))
put("circle", lambda: ringed(0, 0, .6, .2))
put("square", lambda: rbox(-.66, -.66, .66, .66, .16).difference(rbox(-.46, -.46, .46, .46, .06)))
put("staroflife", lambda: soften(union(*[rotated(rbox(-.18, -.7, .18, .7, .03), a) for a in (0, 60, 120)]), .02))
put("cross", lambda: union(rbox(-.64, -.22, .64, .22, .06), rbox(-.22, -.64, .22, .64, .06)))
put("star", lambda: star(0, -.04, .72, .32, soft=.04))
def lobed(half=34, width=.86, tip=-.82):
    """A heart whose two round lobes cross at a real angle, so that a border inside it has an even width."""
    t = math.tan(math.radians(half)); a = width/(1+math.hypot(1, t)); r = width-a; cy = .72-r; end = math.radians(-28)
    top = [(a+r*math.cos(q), cy+r*math.sin(q)) for q in np.linspace(math.atan2(a*t, -a), end, 70)]
    p0, p3 = np.array(top[-1]), np.array([0, tip])
    p1, p2 = p0+np.array([math.sin(end), -math.cos(end)])*.315, p3+.269
    side = top+[tuple((1-u)**3*p0+3*(1-u)**2*u*p1+3*(1-u)*u*u*p2+u**3*p3) for u in np.linspace(0, 1, 50)[1:]]
    return Polygon(side+[(-x, y) for x, y in side[::-1][1:-1]]).buffer(0).buffer(-.03).buffer(.03)
put("heart", lambda: moved(lobed(), 0, 0, .8))
put("suit.heart", lobed)
for _s in ("diamond", "club", "spade"):
    MARKS[f"suit.{_s}"] = lambda s=_s: __import__("emoji.activities", fromlist=["SUITS"]).SUITS[s]()
put("sparkle", lambda: spark(.74, .3))
put("line.3.horizontal", lambda: union(*[rbox(-.62, y-.09, .62, y+.09, .05) for y in (-.42, 0, .42)]))
put("line.horizontal.3.decrease line.3.horizontal.decrease", lambda: union(*[rbox(-w, y-.09, w, y+.09, .05) for y, w in ((.4, .64), (0, .42), (-.4, .2))]))
put("list.bullet", lambda: union(*[union(ell(-.56, y, .11), rbox(-.32, y-.08, .66, y+.08, .05)) for y in (-.42, 0, .42)]))
put("list.dash", lambda: union(*[union(rbox(-.68, y-.07, -.46, y+.07, .03), rbox(-.32, y-.08, .66, y+.08, .05)) for y in (-.42, 0, .42)]))
put("list.number", lambda: union(*[union(text(str(i+1), -.56, .44-i*.44, .32), rbox(-.3, .36-i*.44, .68, .52-i*.44, .05)) for i in range(3)]))
def para(*spans): return union(*[rbox(a, .43-i*.28, b, .59-i*.28, .05) for i, (a, b) in enumerate(spans)])
put("text.alignleft", lambda: para((-.64, .64), (-.64, .2), (-.64, .64), (-.64, .1)))
put("text.aligncenter", lambda: para((-.64, .64), (-.36, .36), (-.64, .64), (-.3, .3)))
put("text.alignright", lambda: para((-.64, .64), (-.2, .64), (-.64, .64), (-.1, .64)))
put("text.justifyleft text.justify.left text.justify.leading", lambda: para((-.64, .64), (-.64, .64), (-.64, .64), (-.64, .1)))
put("text.justifyright text.justify.right text.justify.trailing", lambda: para((-.64, .64), (-.64, .64), (-.64, .64), (-.1, .64)))
put("rectangle.grid.2x2", lambda: union(*[rbox(x-.36, y-.25, x+.36, y+.25, .06) for x in (-.42, .42) for y in (-.31, .31)]))
put("rectangle.grid.3x2", lambda: union(*[rbox(x-.23, y-.25, x+.23, y+.25, .05) for x in (-.55, 0, .55) for y in (-.31, .31)]))
put("text.justify", lambda: para(*[(-.64, .64)]*4))
put("bold", lambda: text("B", 0, 0, 1.16, bold=.05))
put("italic", lambda: affinity.skew(union(rbox(-.11, -.5, .11, .5, .02), rbox(-.32, .4, .32, .56, .03), rbox(-.32, -.56, .32, -.4, .03)), 14, origin=(0, 0)))
put("underline", lambda: union(text("U", 0, .14, .86), rbox(-.5, -.62, .5, -.47, .05)))
put("strikethrough", lambda: union(text("S", 0, 0, 1.12), rbox(-.62, -.075, .62, .075, .05)))
put("textformat characters", lambda: union(text("A", -.28, .02, 1.0), text("a", .46, -.2, .58)))
put("textformat.size", lambda: union(text("A", -.42, -.12, .62), text("A", .3, .06, .98)))
put("textformat.abc", lambda: written("abc"))
put("textformat.123 numbers", lambda: written("123"))
put("textformat.superscript", lambda: union(text("A", -.2, -.14, .9), text("1", .5, .44, .46)))
put("textformat.subscript", lambda: union(text("A", -.2, .14, .9), text("1", .5, -.42, .46)))
def fan(n): return union(ell(0, -.44, .16), *[stroke(arc(0, -.44, r, r, 45, 135), .19) for r in (.44, .78, 1.1)[:n]])
put("wifi", lambda: moved(fan(3), 0, .0, .92))
put("dot.radiowaves.left.and.right radiowaves.left.and.right", lambda: union(ell(0, 0, .16), *[stroke(arc(0, 0, r, r, a-42, a+42), .15) for r in (.4, .68) for a in (0, 180)]))
put("dot.radiowaves.right dot.radiowaves.forward", lambda: union(ell(-.62, 0, .13), *[stroke(arc(-.62, 0, r, r, -42, 42), .17) for r in (.42, .78, 1.14)]))
put("cellularbars chart.bar", lambda: union(*[rbox(-.62+i*.34, -.54, -.38+i*.34, -.2+i*.25, .05) for i in range(4)]))
put("waveform", lambda: union(*[rbox(x-.06, -h, x+.06, h, .05) for x, h in zip(np.linspace(-.66, .66, 7), (.14, .36, .62, .3, .52, .26, .12))]))
put("waveform.path", lambda: stroke([(x, .6*math.sin(x*11)*math.exp(-(x*1.9)**2)) for x in np.linspace(-.76, .76, 90)], .15))
put("waveform.path.ecg", lambda: stroke([(-.74, 0), (-.36, 0), (-.2, .24), (-.02, -.56), (.2, .58), (.36, 0), (.74, 0)], .17))
put("chart.xyaxis.line chart.line.uptrend.xyaxis", lambda: union(stroke([(-.62, .62), (-.62, -.56), (.66, -.56)], .15), stroke([(-.36, -.22), (-.06, .08), (.14, -.08), (.54, .44)], .17)))
put("viewfinder", lambda: union(*[rotated(stroke([(.2, .6), (.6, .6), (.6, .2)], .19), a) for a in range(0, 360, 90)]))
put("scope", lambda: union(ringed(0, 0, .46, .16), *[rotated(rbox(.3, -.075, .76, .075, .04), a) for a in range(0, 360, 90)]))
put("target", lambda: union(ringed(0, 0, .62, .15), ringed(0, 0, .3, .13), ell(0, 0, .11)))
put("hexagon", lambda: Polygon([(.7*math.cos(a), .7*math.sin(a)) for a in np.radians(np.arange(30, 390, 60))]).buffer(-.06).buffer(.1))
put("rays", lambda: union(*[rotated(rbox(.34, -.075, .7, .075, .05), a) for a in range(0, 360, 45)]))
put("asterisk", lambda: union(*[rotated(rbox(-.1, -.62, .1, .62, .05), a) for a in (0, 60, 120)]))
put("sidebar.left sidebar.leading", lambda: rbox(-.7, -.52, .7, .52, .12).difference(rbox(-.16, -.38, .56, .38, .04)))
put("sidebar.right sidebar.trailing", lambda: mirrored(MARKS["sidebar.left"]()))
put("peacesign", lambda: union(ringed(0, 0, .6, .17), rbox(-.08, -.6, .08, .6, .01), *[stroke([(0, 0), (k*.42, -.42)], .16) for k in (-1, 1)]))


# ---------------------------------------------------------------- two arrows

def pair(a, inward=False):
    """Arrows on one line, pointing away from each other along the direction a, or towards each other."""
    g = arrow([(.1, 0), (.46, 0)], .2, .56, .38)
    g = moved(rotated(g, 180), .96) if inward else g
    return union(rotated(g, a), rotated(g, a+180))


def beside(a, side):
    """Two opposite arrows side by side, the one pointing to a on its right (-1) or left (1)."""
    g = moved(SLIM, .02, side*.26)
    return union(rotated(g, a), rotated(g, a+180))


for _v, _w in (("up", "down"), ("down", "up")):
    for _l, _r in (("left", "right"), ("backward", "forward")):
        _a = DIRECTIONS[f"{_v}.{_l}"]
        put(f"arrow.{_v}.{_l}.and.arrow.{_w}.{_r}", lambda a=_a: pair(a))
        put(f"arrow.{_w}.{_r}.and.arrow.{_v}.{_l}", lambda a=_a: pair(a, True))
        put(f"arrow.{_v}.{_l}.arrow.{_w}.{_r}", lambda a=_a, k=1 if _v == "up" else -1: beside(a, k))

put("arrow.up.left.and.down.right.and.arrow.up.right.and.down.left", lambda: union(pair(45), pair(135), rbox(-.12, -.12, .12, .12, .02)))
put("arrow.circlepath", lambda: mirrored(CURL))
SPIN = lambda: union(*[rotated(arrow(arc(0, 0, .54, .54, 170, 52), .18, .5, .34), a) for a in (0, 180)])
put("arrow.trianglehead.2.clockwise", lambda: rotated(SPIN(), 90))
put("arrow.trianglehead.2.counterclockwise.rotate.90", lambda: mirrored(SPIN()))
put("arrow.trianglehead.clockwise.rotate.90", lambda: rotated(CURL, -112, (0, -.04)))
put("arrow.trianglehead.counterclockwise.rotate.90", lambda: mirrored(rotated(CURL, -112, (0, -.04))))
put("arrow.2.squarepath", lambda: union(*[rotated(arrow([(.1, -.5), (-.44, -.5), (-.44, .2)], .19, .56, .36), a) for a in (0, 180)]))
TURN = arrow([(-.46, -.62), (-.46, .02), (-.3, .28), (.12, .28)], .22, .66, .46)
put("arrow.trianglehead.turn.up.right arrow.triangle.turn.up.right", lambda: moved(TURN, 0, .06))
BEND = lambda: arrow([(.44, .56), (.2, .52), (.0, .34), (-.04, .1), (-.04, -.2)], .22, .74, .46)
put("arrow.turn.left.down", lambda: moved(BEND(), -.12))
put("arrow.turn.right.down", lambda: mirrored(moved(BEND(), -.12)))
put("arrow.turn.left.up", lambda: mirrored(moved(BEND(), -.12), 1, -1))
put("arrow.turn.right.up", lambda: mirrored(moved(BEND(), -.12), -1, -1))
LOOP = lambda: arrow([*arc(0, .3, .38, .34, 176, 0, 24), *arc(0, -.32, .38, .34, 0, -180, 24), (-.38, -.28)], .19, .54, .36)
put("arrow.trianglehead.topright.capsulepath.clockwise", lambda: rotated(LOOP(), 180))
put("arrow.trianglehead.bottomleft.capsulepath.clockwise arrow.triangle.capsulepath", lambda: rotated(LOOP(), 0))
put("arrow.trianglehead.rectanglepath arrow.rectanglepath", lambda: union(arrow([(-.1, .42), (.12, .42)], .19, .56, .36), stroke([(-.12, .42), (-.56, .42), (-.66, .32), (-.66, -.4), (-.56, -.5), (.56, -.5), (.66, -.4), (.66, .32), (.62, .4)], .19)))
put("arrow.trianglehead.merge arrow.triangle.merge arrow.merge", lambda: union(arrow([(0, -.1), (0, .3)], .2, .58, .38), *[stroke(spline([(k*.42, -.62), (k*.36, -.34), (k*.08, -.12), (0, .16)]), .2) for k in (-1, 1)]))
put("arrow.trianglehead.pull arrow.triangle.pull", lambda: union(arrow([(-.24, -.68), (-.24, .28)], .2, .58, .4), stroke(spline([(.42, -.6), (.32, -.36), (-.06, -.2), (-.22, .12)]), .2)))
put("arrow.trianglehead.swap arrow.triangle.swap arrow.swap", lambda: union(arrow([(-.54, .5), (-.54, -.22)], .18, .48, .34), arrow([(.54, -.5), (.54, .22)], .18, .48, .34),
                                                                          stroke([(-.54, .5), *arc(-.27, .42, .27, .24, 180, 0), *arc(.27, -.42, .27, .24, 180, 360), (.54, -.4)], .18)))
put("line.diagonal stroke.line.diagonal", lambda: stroke([(-.52, -.52), (.52, .52)], .2))
put("line.diagonal.arrow line.diagonal.trianglehead.up.right", lambda: rotated(arrow([(-.8, 0), (.3, 0)], .2, .62, .5), 45))
put("line.diagonal.trianglehead.up.right.left.down", lambda: rotated(arrow([(-.3, 0), (.3, 0)], .2, .6, .5, both=True), 45))


# ---------------------------------------------------------------- chevrons

def dots(pts, gap=.21, r=.085, closed=False):
    """Dots along a line."""
    L = LineString(pts)
    n = max(2, round(L.length/gap)+(not closed))
    return union(*[ell(*L.interpolate(i/(n-(not closed)), normalized=True).coords[0], r) for i in range(n)])


ANGLE = [(-.26, .6), (.32, 0), (-.26, -.6)]
put("chevron.left.chevron.right", lambda: union(moved(rotated(CHEVRON, 180), -.44, 0, .9), moved(CHEVRON, .44, 0, .9)))
put("chevron.compact.left.chevron.compact.right", lambda: union(*[stroke([(k*.18, .66), (k*.44, 0), (k*.18, -.66)], .2) for k in (-1, 1)]))
put("chevron.compact.up.chevron.compact.down", lambda: rotated(MARKS["chevron.compact.left.chevron.compact.right"](), 90))
put("chevron.up.chevron.right.chevron.down.chevron.left", lambda: union(*[rotated(stroke([(.42, .24), (.66, 0), (.42, -.24)], .19), a) for a in range(0, 360, 90)]))
put("chevron.compact.up.chevron.compact.right.chevron.compact.down.chevron.compact.left", lambda: union(*[rotated(stroke([(.54, .24), (.64, 0), (.54, -.24)], .18), a) for a in range(0, 360, 90)]))
put("chevron.left.slash.chevron.right", lambda: MARKS["chevron.left.forwardslash.chevron.right"]())
for _d in ("up.right", "down.right", "up.forward", "down.forward"):
    put(f"chevron.{_d}.2", lambda a=DIRECTIONS[_d]: rotated(union(moved(CHEVRON, -.3), moved(CHEVRON, .24)), a))
for _d in ("up", "down", "up.right", "down.right", "up.forward", "down.forward"):
    put(f"chevron.{_d}.dotted.2", lambda a=DIRECTIONS[_d]: rotated(union(moved(dots(ANGLE), -.32), moved(dots(ANGLE), .26)), a))


# ---------------------------------------------------------------- letters and words

for _n in "469":
    put(f"{_n}.alt", lambda n=_n: written(n))
put("character", lambda: text("A", 0, 0, 1.16))
put("textformat.size.larger", lambda: text("A", 0, 0, 1.2))
put("textformat.size.smaller", lambda: text("A", 0, 0, .8))
put("textformat.12 textformat.numbers", lambda: written("12"))
put("textformat.alt", lambda: written("Aa"))
put("textformat.characters", lambda: written("Abc"))
put("characters.lowercase", lambda: written("abc"))
put("characters.uppercase", lambda: written("ABC"))
put("character.phonetic", lambda: text("æ", 0, 0, .84, 1.5))
put("character.duployan", lambda: union(ringed(0, -.06, .52, .18), ringed(0, .24, .22, .16)))
put("character.sutton", lambda: union(ringed(-.12, -.3, .3, .18), stroke([(.2, -.3), (.2, .56)], .18), ell(.3, .56, .17)))
put("hydrogen", lambda: union(text("H", -.24, .08, .96), text("2", .5, -.34, .52)))
put("left", lambda: text("L", 0, 0, 1.16))
put("right", lambda: text("R", 0, 0, 1.16))
put("pi", lambda: union(stroke([(-.56, .42), (-.44, .5), (.58, .5)], .2), stroke([(-.24, .5), (-.28, -.1), (-.4, -.54)], .2), stroke([(.24, .5), (.22, -.36), (.32, -.54), (.5, -.52)], .2)))
put("paragraph", lambda: written("¶"))
put("view.2d", lambda: written("2D"))
put("view.3d", lambda: written("3D"))
put("bold.italic.underline", lambda: union(text("B", -.52, .1, .7), moved(MARKS["italic"](), .02, .1, .62), text("U", .52, .1, .7), rbox(.26, -.54, .78, -.4, .05)))
put("bold.underline", lambda: union(text("B", -.36, .1, .86), text("U", .36, .1, .86), rbox(.06, -.62, .66, -.46, .05)))
put("strikethrough.double", lambda: union(text("S", 0, 0, 1.2), rbox(-.62, .06, .62, .17, .05), rbox(-.62, -.17, .62, -.06, .05)))
put("underline.double", lambda: union(text("U", 0, .2, .78), rbox(-.46, -.44, .46, -.32, .05), rbox(-.46, -.68, .46, -.56, .05)))
put("fleuron", lambda: union(heart(.12, -.16, .5, -160), stroke(spline([(.04, .34), (-.1, .56), (-.4, .52), (-.5, .24), (-.3, .14), (-.2, .3)]), .12), stroke(spline([(.04, .3), (.26, .62), (.58, .5)]), .12)))


# ---------------------------------------------------------------- mathematics and electricity

put("alternatingcurrent", lambda: LineString([(x, .24*math.sin(x*4.6)) for x in np.linspace(-.7, .7, 40)]).buffer(.11))
put("directcurrent", lambda: union(rbox(-.68, .12, .68, .32, .08), *[rbox(-.68+i*.49, -.32, -.3+i*.49, -.12, .08) for i in range(3)]))
put("angle", lambda: union(stroke([(.4, .56), (-.6, -.48), (.66, -.48)], .18), stroke(arc(-.6, -.48, .74, .74, 4, 42), .15)))
put("minus.forwardslash.plus minus.slash.plus", lambda: union(moved(MINUS, -.36, .34, .5), moved(PLUS, .36, -.34, .5), stroke([(-.42, -.52), (.42, .52)], .15)))
put("plus.slash.minus", lambda: MARKS["plus.forwardslash.minus"]())
put("plus.minus", lambda: union(moved(PLUS, -.36, 0, .5), moved(MINUS, .36, 0, .5)))
put("goforward.plus", lambda: union(moved(CURL, 0, 0, 1.1), moved(PLUS, 0, -.06, .42)))
put("gobackward.minus", lambda: union(mirrored(moved(CURL, 0, 0, 1.1)), moved(MINUS, 0, -.06, .42)))
put("checkmark.gobackward", lambda: union(mirrored(moved(CURL, 0, 0, 1.1)), moved(CHECK, 0, -.06, .5)))
put("base.unit", lambda: union(rbox(-.72, -.46, -.56, .46, .05), rbox(.56, -.46, .72, .46, .05), rbox(-.6, -.08, .6, .08, .03)))
put("space", lambda: stroke([(-.62, .16), (-.62, -.2), (.62, -.2), (.62, .16)], .2))
put("grid", lambda: union(*[g for x in (-.24, .24) for g in (rbox(x-.075, -.66, x+.075, .66, .05), rbox(-.66, x-.075, .66, x+.075, .05))]))
put("projective", lambda: union(rbox(-.62, .4, .62, .56, .05), stroke([(-.52, -.52), (0, .4), (.52, -.52)], .17)))
put("ellipsis.curlybraces", lambda: union(text("{", -.56, 0, 1.24), text("}", .56, 0, 1.24), *[ell(x, 0, .095) for x in (-.25, 0, .25)]))


# ---------------------------------------------------------------- lines, waves, dots

def rows(ws, x=-.62, gap=.36, h=.16):
    """Bars of the given ends below each other: (from, to) pairs or right ends."""
    n = len(ws)
    out = []
    for i, w in enumerate(ws):
        a, b = w if isinstance(w, tuple) else (x, w)
        y = ((n-1)/2-i)*gap
        out.append(rbox(a, y-h/2, b, y+h/2, .05))
    return union(*out)


put("line.horizontal.3", lambda: MARKS["line.3.horizontal"]())
put("line.2.horizontal.decrease line.horizontal.2.decrease", lambda: union(rbox(-.54, .1, .54, .28, .06), rbox(-.32, -.28, .32, -.1, .06)))
ARCS = lambda: union(*[stroke(arc(-.62, 0, r, r, -44, 44), .18) for r in (.38, .78, 1.18)])
for _d, _a in (("right", 0), ("forward", 0), ("left", 180), ("backward", 180), ("up", 90), ("down", -90)):
    put(f"wave.3.{_d}", lambda a=_a: rotated(ARCS(), a))
put("circle.hexagongrid circle.grid.hex circles.hexagongrid", lambda: union(ell(0, 0, .2), *[ell(.5*math.cos(a), .5*math.sin(a), .2) for a in np.radians(range(0, 360, 60))]))
put("circle.hexagonpath circles.hexagonpath", lambda: union(*[ell(.5*math.cos(a), .5*math.sin(a), .22) for a in np.radians(range(0, 360, 60))]))
def spokes(n, a=.34, b=.66, w=.15): return union(*[rotated(rbox(a, -w/2, b, w/2, w*.45), i*360/n) for i in range(n)])
put("progress.indicator", lambda: spokes(8))
put("slowmo", lambda: spokes(14, .4, .68, .1))
put("power.dotted", lambda: union(*[ell(.56*math.cos(a), .56*math.sin(a), .085) for a in np.radians(range(-60, 241, 30))], *[ell(0, y, .085) for y in (.1, .34, .6)]))
put("restart", lambda: rotated(TRIANGLE, 180).difference(moved(rotated(TRIANGLE, 180), -.02, 0, .46)))
put("record", lambda: ell(0, 0, .5))
put("wake", lambda: union(ringed(0, 0, .56, .17), rbox(-.5, .14, .5, .3, .02)))
put("ring", lambda: ringed(0, 0, .56, .26))
put("ring.dashed", lambda: ringed(0, 0, .56, .28).difference(union(*[rotated(rbox(0, -.035, 1, .035, .001), a) for a in range(15, 375, 30)])))
put("rotate.3d", lambda: union(ringed(0, 0, .58, .15), stroke(arc(0, .06, .56, .3, 180, 360), .12), stroke(arc(-.06, 0, .3, .56, -90, 90), .12)))
SCRAWL = spline([(-.66, .02), (-.2, .56), (-.44, -.34), (.3, .56), (-.02, -.54), (.4, -.02), (.62, -.12)])
put("scribble", lambda: stroke(SCRAWL, .13))
put("scribble.variable", lambda: union(*[capsule(p, q, .04+.04*(1-math.cos(i*.075))) for i, (p, q) in enumerate(zip(SCRAWL, SCRAWL[1:]))]))
put("chart.line.flattrend.xyaxis", lambda: union(stroke([(-.6, .56), (-.6, -.56), (.64, -.56)], .15), arrow([(-.5, 0), (.2, 0)], .17, .5, .4)))
put("pointer.arrow cursorarrow", lambda: POINTER)
POINTER = moved(poly((-.42, .86), (-.42, -.56), (-.1, -.26), (.1, -.76), (.36, -.65), (.16, -.16), (.58, -.14), r=.03), -.04, -.04, .82)
TRAY = lambda: stroke([(-.24, .22), (-.42, .22), (-.5, .14), (-.5, -.52), (-.42, -.6), (.42, -.6), (.5, -.52), (.5, .14), (.42, .22), (.24, .22)], .16)
put("square.and.arrow.up", lambda: union(TRAY(), arrow([(0, -.2), (0, .38)], .17, .52, .34)))
put("square.and.arrow.down", lambda: union(TRAY(), arrow([(0, .72), (0, .04)], .17, .52, .34)))


# ---------------------------------------------------------------- a day's timeline: hours beside appointments

def timeline(k):
    g = union(rbox(-.34, .16, .6, .56, .1), rbox(-.34, -.56, .6, -.16, .1), rbox(-.42, -.06, .7, .06, .03), *[ell(-.6, y, .08) for y in (-.5, -.25, 0, .25, .5)])
    return g if k < 0 else mirrored(g)


put("calendar.day.timeline.left calendar.day.timeline.leading", lambda: timeline(-1))
put("calendar.day.timeline.right calendar.day.timeline.trailing", lambda: timeline(1))


# ---------------------------------------------------------------- sending sound and pictures, live photos, faces

put("airplay.video", lambda: union(rbox(-.78, -.38, .78, .64, .15).difference(rbox(-.62, -.22, .62, .48, .05)).difference(poly((-.58, -.76), (.58, -.76), (0, .06))), poly((-.44, -.7), (.44, -.7), (0, -.12), r=.04)))
put("airplay.audio", lambda: union(*[stroke(arc(0, .08, r, r, -36, 216), .12) for r in (.3, .53, .76)], poly((-.39, -.76), (.39, -.76), (0, -.2), r=.04)))
put("livephoto", lambda: union(ell(0, 0, .2), ringed(0, 0, .44, .12), *[ell(.74*math.cos(a), .74*math.sin(a), .055) for a in np.arange(24)*math.tau/24]))
put("f.cursive", lambda: moved(union(stroke(spline([(.5, .72), (.26, .84), (.08, .5), (-.1, -.5), (-.28, -.86), (-.52, -.72)]), .17), stroke([(-.3, .12), (.34, .12)], .15)), 0, 0, .84))
put("faceid", lambda: union(*[rotated(stroke([(.26, .72), (.58, .72), (.72, .58), (.72, .26)], .14), a) for a in range(0, 360, 90)], rbox(-.34, .1, -.21, .36, .064), rbox(.21, .1, .34, .36, .064),
                            stroke(arc(0, -.12, .32, .27, 208, 332), .12), stroke([(.03, .33), (.03, -.05), (-.07, -.07)], .1)))
