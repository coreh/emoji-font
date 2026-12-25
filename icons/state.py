"""Status icons: mail, network, power, security, people and weather."""
from . import icon
from .kit import *


@icon("appointment-missed")
def missed(c):
    base(c, "📅"); badge(c, CROSS, "red")

@icon("task-due")
def due(c):
    base(c, "📋"); clock(c)

@icon("task-past-due")
def past_due(c):
    base(c, "📋"); badge(c, BANG, "red")

icon("battery-caution")(lambda c: cell(c, .46, "orange"))


# ---------------------------------------------------------------- pictures

@icon("image-loading")
def loading(c):
    base(c, "🖼️"); draw(c, "⏳", .54, -.42, .52, .8)

@icon("image-missing")
def missing(c):
    m = Gear(c, 0, 0, 0, (4, -14, 0), 1)
    tear = [(.02, 1), (-.12, .62), (.1, .3), (-.1, -.06), (.12, -.4), (-.06, -.7), (.04, -1)]
    for k in (-1, 1):
        half = Polygon(tear + [(k*2, -1), (k*2, 1)]).buffer(0)
        at = dict(loc=(k*.09, k*-.04, 0), rot=(0, 0, k*-5))
        m.slab(rbox(-.84, -.72, .84, .72, .05).intersection(half), .1, "white", bevel=.03, **at)
        ob = m.slab(rbox(-.7, -.58, .7, .58, .02).intersection(half), .04, "blue", bevel=.01, loc=(k*.09, k*-.04, .05), rot=(0, 0, k*-5))
        m.print(ob, [(rbox(-.7, -.58, .7, .58, .001), "#8CCBF8"), (ell(-.36, .26, .13), "#FFE066"), (poly((-.7, -.58), (-.7, -.2), (-.4, .06), (-.1, -.24), (.24, .16), (.7, -.26), (.7, -.58)), "#4FA55A")],
                (-.7, -.58, .7, .58))


# ---------------------------------------------------------------- signed mail

def seal(c, x=.44, y=-.4, r=.44, mat="red", mark=None):
    m = Model(c, x, y, .8, (-5, 8, 0), r)
    for k in (-1, 1):
        m.slab(poly((k*.1, -.4), (k*.62, -.4), (k*.74, -1.36), (k*.42, -1.14), (k*.16, -1.36), r=.03), .14, "gold", z=-.1, bevel=.04)
    m.slab(star(0, 0, 1, .86, 14, soft=.05), .26, mat, bevel=.08)
    m.slab(ell(0, 0, .66), .2, mat, z=.1, bevel=.06)
    m.slab(mark if mark is not None else star(0, 0, .5, .22, soft=.03), .14, white_on("red" if mat == "red" else "green"), z=.24, bevel=.04)

@icon("mail-signed")
def signed(c):
    base(c, mail, .94); seal(c)

@icon("mail-signed-verified")
def verified(c):
    base(c, mail, .94); seal(c, mat="green", mark=moved(CHECK, 0, 0, .86))


# ---------------------------------------------------------------- network

def pair(c, lit=("#8CCBF8", "#8CCBF8")):
    """Two computers, one behind the other."""
    for (x, y, z), k in (((.3, .34, -.6), lit[0]), ((-.3, -.24, .2), lit[1])):
        draw(c, lambda c, k=k: monitor(c, [(rbox(-.8, -.5, .8, .5, .01), k)]), x, y, .66, z)

OFF, ON = "#4A5478", "#7FE08A"
icon("network-idle")(lambda c: pair(c))

def network(name, lit, mark, color, **kw):
    @icon(name)
    def fn(c):
        pair(c, lit); badge(c, mark, color, x=.58, y=-.56, r=.4, z=1.2)

network("network-receive", (ON, "#8CCBF8"), DOWN, "green")
network("network-transmit", ("#8CCBF8", ON), UP, "blue")
network("network-transmit-receive", (ON, ON), union(moved(UP, -.4, .06, .72), moved(DOWN, .4, -.06, .72)), "orange")
network("network-error", (OFF, OFF), BANG, "red")
network("network-offline", (OFF, OFF), CROSS, "red")

@icon("printer-error")
def printer_error(c):
    base(c, "🖨️"); badge(c, BANG, "red")

@icon("printer-printing")
def printing(c):
    base(c, "🖨️"); badge(c, RIGHT, "green")

@icon("sync-error")
def sync_error(c):
    base(c, "🔄"); badge(c, BANG, "red")


# ---------------------------------------------------------------- security

def shield(c, mat, mark):
    m = Gear(c, 0, -.02, 0, (4, -14, 0), 1)
    side = spline([(.78, .74), (.76, .2), (.58, -.38), (.0, -.96)])
    g = soften(Polygon([(0, .92), (.4, .84)] + [tuple(p) for p in side] + [(-x, y) for x, y in side[::-1]] + [(-.4, .84)]).buffer(0), .03)
    m.pillow(g, "steel", .3)
    m.pillow(affinity.scale(g, .84, .84, origin=(0, 0)), mat, .3, loc=(0, 0, .09))
    m.slab(moved(mark, 0, .04, .86), .16, "white", z=.4, bevel=.05)

icon("security-high")(lambda c: shield(c, "green", CHECK))
icon("security-medium")(lambda c: shield(c, "orange", BANG))
icon("security-low")(lambda c: shield(c, "red", CROSS))


# ---------------------------------------------------------------- people, after MSN's buddy icon

def buddy(c, mat):
    c.puff(blob((0, .06), (.42, -.02), (.62, -.34), (.66, -.8), (.36, -.92), (0, -.94), (-.36, -.92), (-.66, -.8), (-.62, -.34), (-.42, -.02)), mat, .9)
    keep, c.depth = c.depth, c.depth + .3
    c.puff(ell(0, .42, .47), mat, .95)
    c.depth = keep

icon("user-available")(lambda c: buddy(c, "green"))

@icon("user-away")
def away(c):
    base(c, lambda c: buddy(c, "green"), .94); clock(c, rim="orange")

@icon("user-idle")
def idle(c):
    base(c, lambda c: buddy(c, "sun"), .94)
    m = Model(c, 0, 0, 1.0)
    for x, y, s in ((.5, .3, .24), (.68, .56, .3), (.86, .84, .36)):
        m.slab(text("Z", x-.06, y-.06, s), .1, "indigo", bevel=.03)

@icon("user-offline")
def offline(c):
    base(c, lambda c: buddy(c, "steel"), .94); badge(c, CROSS, "red")


@icon("weather-few-clouds-night")
def cloudy_night(c):
    draw(c, "🌙", -.24, .26, .72, -.5); draw(c, "☁️", .14, -.36, .8, .5)
