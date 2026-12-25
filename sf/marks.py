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
CHEVRON = stroke([(-.24, .56), (.3, 0), (-.24, -.56)], .27)
TRIANGLE = poly((-.4, .6), (-.4, -.6), (.62, 0), r=.07)
WALL = rbox(-.1, -.62, .1, .62, .05)
LINE = rbox(-.64, -.1, .64, .1, .05)

for _d, _a in DIRECTIONS.items():
    MARKS[f"arrow.{_d}"] = MARKS[f"arrowshape.{_d}"] = lambda a=_a: rotated(STRAIGHT, a)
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

put("arrow.left.and.right arrow.left.arrow.right.horizontal arrowshape.left.arrowshape.right", lambda: both(0))
put("arrow.up.and.down arrow.up.arrow.down.vertical", lambda: both(90))
put("arrow.up.right.and.arrow.down.left arrow.up.left.and.arrow.down.right.reverse", lambda: both(45))
put("arrow.up.left.and.arrow.down.right", lambda: both(135))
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
put("square.grid.2x2 rectangle.grid.2x2", lambda: union(*[rbox(x-.25, y-.25, x+.25, y+.25, .06) for x in (-.32, .32) for y in (-.32, .32)]))
put("square.grid.3x3 rectangle.grid.3x2", lambda: union(*[rbox(x-.17, y-.17, x+.17, y+.17, .04) for x in (-.46, 0, .46) for y in (-.46, 0, .46)]))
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
put("delete.left", lambda: poly((-.86, 0), (-.36, .5), (.76, .5), (.76, -.5), (-.36, -.5), r=.08).difference(moved(rotated(PLUS, 45), .2, 0, .5)))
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
put("record.circle", lambda: union(ringed(0, 0, .62, .16), ell(0, 0, .36)))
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
put("heart", lambda: heart(0, 0, .66))
put("sparkle", lambda: spark(.74, .3))
put("line.3.horizontal", lambda: union(*[rbox(-.62, y-.09, .62, y+.09, .05) for y in (-.42, 0, .42)]))
put("line.horizontal.3.decrease line.3.horizontal.decrease", lambda: union(*[rbox(-w, y-.09, w, y+.09, .05) for y, w in ((.4, .64), (0, .42), (-.4, .2))]))
put("list.bullet", lambda: union(*[union(ell(-.56, y, .11), rbox(-.32, y-.08, .66, y+.08, .05)) for y in (-.42, 0, .42)]))
put("list.dash", lambda: union(*[union(rbox(-.68, y-.07, -.46, y+.07, .03), rbox(-.32, y-.08, .66, y+.08, .05)) for y in (-.42, 0, .42)]))
put("list.number", lambda: union(*[union(text(str(i+1), -.56, .44-i*.44, .32), rbox(-.3, .36-i*.44, .68, .52-i*.44, .05)) for i in range(3)]))
def para(*spans): return union(*[rbox(a, .43-i*.28, b, .59-i*.28, .05) for i, (a, b) in enumerate(spans)])
put("text.alignleft text.justifyleft text.justify.left text.justify.leading", lambda: para((-.64, .64), (-.64, .2), (-.64, .64), (-.64, .1)))
put("text.aligncenter", lambda: para((-.64, .64), (-.36, .36), (-.64, .64), (-.3, .3)))
put("text.alignright text.justifyright text.justify.right text.justify.trailing", lambda: para((-.64, .64), (-.2, .64), (-.64, .64), (-.1, .64)))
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
put("wave.3.right wave.3.forward dot.radiowaves.right dot.radiowaves.forward", lambda: union(ell(-.62, 0, .13), *[stroke(arc(-.62, 0, r, r, -42, 42), .17) for r in (.42, .78, 1.14)]))
put("cellularbars chart.bar", lambda: union(*[rbox(-.62+i*.34, -.54, -.38+i*.34, -.2+i*.25, .05) for i in range(4)]))
put("waveform", lambda: union(*[rbox(x-.06, -h, x+.06, h, .05) for x, h in zip(np.linspace(-.66, .66, 7), (.14, .36, .62, .3, .52, .26, .12))]))
put("waveform.path.ecg waveform.path", lambda: stroke([(-.74, 0), (-.36, 0), (-.2, .24), (-.02, -.56), (.2, .58), (.36, 0), (.74, 0)], .17))
put("chart.xyaxis.line chart.line.uptrend.xyaxis", lambda: union(stroke([(-.62, .62), (-.62, -.56), (.66, -.56)], .15), stroke([(-.36, -.22), (-.06, .08), (.14, -.08), (.54, .44)], .17)))
put("viewfinder", lambda: union(*[rotated(stroke([(.2, .6), (.6, .6), (.6, .2)], .19), a) for a in range(0, 360, 90)]))
put("scope", lambda: union(ringed(0, 0, .46, .16), *[rotated(rbox(.3, -.075, .76, .075, .04), a) for a in range(0, 360, 90)]))
put("target", lambda: union(ringed(0, 0, .62, .15), ringed(0, 0, .3, .13), ell(0, 0, .11)))
put("hexagon", lambda: Polygon([(.7*math.cos(a), .7*math.sin(a)) for a in np.radians(np.arange(30, 390, 60))]).buffer(-.06).buffer(.1))
put("rays", lambda: union(*[rotated(rbox(.34, -.075, .7, .075, .05), a) for a in range(0, 360, 45)]))
put("asterisk", lambda: union(*[rotated(rbox(-.1, -.62, .1, .62, .05), a) for a in (0, 60, 120)]))
put("staroflife.shield", lambda: MARKS["staroflife"]())
put("sidebar.left sidebar.leading", lambda: rbox(-.7, -.52, .7, .52, .12).difference(rbox(-.16, -.38, .56, .38, .04)))
put("sidebar.right sidebar.trailing", lambda: mirrored(MARKS["sidebar.left"]()))
put("peacesign", lambda: union(ringed(0, 0, .6, .17), rbox(-.08, -.6, .08, .6, .01), *[stroke([(0, 0), (k*.42, -.42)], .16) for k in (-1, 1)]))
