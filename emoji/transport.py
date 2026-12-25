"""Vehicles, boats, aircraft and the things beside the road."""
import math

import numpy as np

from emojikit.canvas import linear
from emojikit.lettering import text
from emojikit.palette import glass, tint
from emojikit.places import *
from emojikit.props import Model
from emojikit.shapes import *
from emojikit.signs import cloth, disc, plate
from emojikit.vehicles import *
from emojikit import people
from . import emoji

NAVY = tint("#3C4C9C", "#232A66", "#8090DC")
CREAM = "cream"
IVORY = tint("#F4EEDC", "#C0B08C", "#FFFFFF")
TEAL = tint("#3FA39A", "#1F6A6C", "#94DCD0")
DEEP = tint("#3E78D2", "#24459A", "#94BEF6")

# ---------------------------------------------------------------- cars

@emoji("🚗")
def car(c): car_side(c, "red", y=-.04, s=.9)

@emoji("🚙")
def suv(c): car_side(c, DEEP, "suv", lower=SLATE, y=-.08, s=.9)

@emoji("🛻")
def pickup(c): car_side(c, TEAL, "pickup", y=-.06, s=.9)

def _check(x0, x1, y, q=.07):
    return union(*[rbox(x0+i*q, y+(j-.5)*q-q/2, x0+(i+1)*q, y+(j-.5)*q+q/2, .001) for i in range(round((x1-x0)/q)) for j in range(2) if (i+j) % 2])

@emoji("🚕")
def taxi(c):
    ink = "#2A2A34"
    m, w = car_side(c, "sun", roof=None, y=-.1, s=.9,
                    marks=[(_check(-.8, -.3, .02), ink), (_check(.42, .9, .02), ink), (text("TAXI", .06, .02, .2, .66), ink)])
    m.slab(rbox(-.16, .69, .36, .88, .05), .26, "bulb", bevel=.05)

@emoji("🚓")
def police(c):
    shield = blob((0, -.3), (-.17, -.16), (-.19, .06), (0, .12), (.19, .06), (.17, -.16))
    m, w = car_side(c, NAVY, roof="white", y=-.1, s=.9, marks=[(affinity.translate(shield, .02, .0), "#F4F6FF"), (star(.02, -.06, .1, .045), "#F8C020")])
    beacon(m, .12, .66, 0, "red", .3)

@emoji("🚘")
def car_front_(c): car_front(c, "red", y=-.02)

@emoji("🚖")
def taxi_front(c):
    m = car_front(c, "sun", y=-.1)
    m.slab(rbox(-.36, .74, .36, .98, .06), .2, "bulb", bevel=.06)
    m.slab(text("TAXI", 0, .86, .13, .5), .03, CHARCOAL, z=.11, bevel=.008)

@emoji("🚔")
def police_front(c):
    m = car_front(c, "white", y=-.08, lower=NAVY, grille=None)
    m.slab(rbox(-.42, .74, .42, .8, .02), .22, CHARCOAL, bevel=.02)
    for q, k in ((-1, "red"), (1, DEEP)):
        m.slab(rbox(min(0, q*.44)+.01, .79, max(0, q*.44)-.01, .97, .07), .24, k, bevel=.07)
    m.slab(rbox(-.36, -.24, .36, -.04, .05), .08, CHARCOAL, z=.58, bevel=.02)
    for q, k in ((-1, "red"), (1, "water")): m.ball(q*.2, -.14, .63, (.09, .05, .03), k)

# ---------------------------------------------------------------- buses, vans, trucks

@emoji("🚌")
def bus(c):
    g = poly((-.96, -.56), (-.98, -.1), (-.84, .74), (.94, .74), (.96, -.56), r=.12)
    m, ob, tp = box_vehicle(c, g, CREAM, [(rbox(-1.1, -.7, 1.1, -.04, 0), "#F98F2C"), (rbox(-1.1, -.7, 1.1, -.3, 0), "#EC5A2C")], y=.02, s=.9)
    for a, b in ((-.62, -.24), (-.18, .2), (.26, .56), (.62, .86)): shell(m, rbox(a, .08, b, .56, .05), .875, PANE, tp, .02)
    shell(m, stroke([(-.95, .1), (-.875, .56)], .07), .68, PANE, tp, .03)
    for q in (-1, 1): lamp(m, -.96, -.2, q*.3, .09, LAMP, .9)
    shell(m, rbox(-1.02, -.56, -.8, -.42, .05), .82, CHARCOAL, tp, .05)

@emoji("🚎")
def trolley(c):
    g = poly((-.96, -.56), (-.98, -.1), (-.84, .6), (.94, .6), (.96, -.56), r=.12)
    m, ob, tp = box_vehicle(c, g, IVORY, [(rbox(-1.1, -.7, 1.1, -.08, 0), "#4E86E0")], y=-.1, s=.9)
    for a, b in ((-.62, -.24), (-.18, .2), (.26, .56), (.62, .86)): shell(m, rbox(a, .04, b, .46, .05), .875, PANE, tp, .02)
    shell(m, stroke([(-.95, .06), (-.885, .46)], .07), .68, PANE, tp, .03)
    for q in (-1, 1): lamp(m, -.96, -.24, q*.3, .09, LAMP, .9)
    m.box(-.1, .64, 0, .5, .1, .3, SLATE)
    for q in (-1, 1): m.tube([(-.1, .7, q*.07), (.98, 1.08, q*.16)], .025, CHARCOAL)

@emoji("🚍")
def bus_front_(c): bus_front(c, CREAM, "orange", text("24", 0, .75, .12))

@emoji("🚐")
def minibus(c):
    g = poly((-.96, -.5), (-.98, -.14), (-.86, .02), (-.52, .62), (-.36, .68), (.9, .68), (.95, .4), (.96, -.5), r=.1)
    m, ob, tp = box_vehicle(c, g, IVORY, [(rbox(-1.1, -.2, 1.1, -.08, 0), "#5B8FE0"), (rbox(-1.1, -.28, 1.1, -.24, 0), "#5B8FE0")], y=.0, s=.9, wy=-.5)
    for a, b in ((-.12, .32), (.38, .82)): shell(m, rbox(a, .1, b, .5, .05), .875, PANE, tp, .02)
    shell(m, poly((-.62, .1), (-.38, .5), (-.18, .5), (-.18, .1), r=.04), .875, PANE, tp, .02)
    shell(m, stroke([(-.8, .16), (-.6, .52)], .07), .68, PANE, tp, .03)
    for q in (-1, 1): lamp(m, -.93, -.14, q*.29, .1, LAMP, .9)
    shell(m, rbox(-1.02, -.5, -.8, -.36, .05), .82, "steel", tp, .05)

def _cab(m, color, x0=-.96, x1=-.2, top=.42, W=.84, lower=None, wy=-.56, wx=-.56, r=.24, y0=-.5):
    """Lorry cab with windscreen, side window, lamps and bumper."""
    g = poly((x0, y0), (x0-.02, -.12), (x0+.18, top), (x1, top), (x1, y0), r=.09).difference(ell(wx, wy, r+.05))
    tp = lambda X, Y: tumble(X, Y, .0, .06, .1, 0)
    shell(m, g, W, color, tp, .08)
    if lower:
        shell(m, rbox(x0-.03, y0-.02, x1, -.18, .05).difference(ell(wx, wy, r+.05)), W+.03, lower, tp, .05)
    shell(m, poly((x0+.2, -.04), (x0+.3, top-.12), (x1-.1, top-.12), (x1-.1, -.04), r=.04), W+.015, PANE, tp, .02)
    shell(m, stroke([(x0+.03, .0), (x0+.13, top-.12)], .07), W*.8, PANE, tp, .03)
    for q in (-1, 1): lamp(m, x0-.0, -.26, q*W*.36, .085, LAMP, .9)
    return tp

def lorry(c, cab, lower, box, x0=-.12, wheels=(-.56, .56), y1=.7, y=0, s=.9, W=.86, ribs=3, seam="#B06A10"):
    m = Model(c, 0, y, 0, SIDE, s)
    m.box(.1, -.44, 0, 1.7, .16, .6, lower)
    _cab(m, cab, x1=x0-.08, lower=lower)
    ob = m.box((x0+.98)/2, (y1-.34)/2, 0, .98-x0, y1+.34, W, box, .035)
    for i in range(1, ribs+1):
        yy = -.34 + (y1+.34)*i/(ribs+1)
        m.box((x0+.98)/2, yy, 0, .98-x0+.03, .045, W+.03, box, .015)
    shell(m, rbox(x0, -.5, .98, -.34, .04).difference(union(*[ell(x, -.56, .27) for x in wheels])), W, lower, None, .03)
    for x in wheels:
        for q in (-1, 1): wheel(m, x, -.56, q*(W/2-.09), .23, .18, rot=(90 if q > 0 else -90, 0, 0))
    return m

@emoji("🚚")
def truck(c): lorry(c, CREAM, "red", "orange", y=-.02)

@emoji("🚛")
def articulated(c): lorry(c, IVORY, CHARCOAL, "green", x0=-.2, wheels=(-.64, .3, .74), y1=.86, y=-.1)

@emoji("🚑")
def ambulance(c):
    m = Model(c, 0, -.08, 0, SIDE, .9)
    _cab(m, "white", x1=-.1, top=.4)
    ob = shell(m, rbox(-.24, -.5, .97, .84, .08).difference(ell(.54, -.56, .29)), .9, "white", None, .06)
    band = rbox(-.98, -.3, .98, -.16, .02)
    m.print(ob, [(rbox(-2, -.32, 2, -.17, 0), "#EC4632")])
    shell(m, rbox(-.97, -.32, -.1, -.17, .03).difference(ell(-.56, -.56, .29)), .86, "red", lambda X, Y: tumble(X, Y, .0, .06, .1, 0), .02)
    aster = union(*[affinity.rotate(rbox(-.075, -.28, .075, .28, .02), a, origin=(0, 0)) for a in (0, 60, 120)])
    m.slab(affinity.translate(aster, .4, .32), .05, DEEP, z=.46, bevel=.015)
    for x in (-.12, .82):
        m.slab(rbox(x-.02, .68, x+.12, .8, .03), .05, "red", z=.45, bevel=.02)
    m.box(-.05, .88, .1, .28, .1, .5, "red", .04)
    shell(m, rbox(-.3, -.52, .5, -.38, .02), .6, CHARCOAL)
    for x in (-.56, .54):
        for q in (-1, 1): wheel(m, x, -.56, q*.35, .24, .18, rot=(90 if q > 0 else -90, 0, 0))

@emoji("🚒")
def fire_engine(c):
    m = Model(c, 0, -.1, 0, SIDE, .9)
    _cab(m, "red", x1=-.12, top=.56)
    shell(m, rbox(-.18, -.5, .97, .56, .06).difference(ell(.54, -.56, .29)), .88, "red", None, .06)
    shell(m, rbox(-.98, -.26, .985, -.12, .03), .9, "white", lambda X, Y: tumble(X, Y, .0, .06, .1, 0), .02)
    shell(m, rbox(-.06, -.04, .3, .44, .04), .9, "steel", None, .02)
    for i in range(3): m.box(.12, .08+i*.13, .45, .3, .03, .04, SLATE, .01)
    m.lathe([(.01, 0), (.15, 0), (.15, .06), (.08, .08), (.01, .08)], "gold", (.62, .22, .44), (90, 0, 0), bevel=.02)
    for q in (-1, 1): m.tube([(-.5, .82, .16+q*.12), (.98, .74, .16+q*.12)], .032, "steel")
    for i in range(7): m.tube([(-.36+i*.2, .81-i*.011, .04), (-.36+i*.2, .81-i*.011, .28)], .024, "steel")
    m.box(.7, .64, .16, .1, .2, .3, SLATE)
    beacon(m, -.62, .54, 0, DEEP, .24)
    for x in (-.56, .54):
        for q in (-1, 1): wheel(m, x, -.56, q*.34, .24, .18, rot=(90 if q > 0 else -90, 0, 0))

@emoji("🚜")
def tractor(c):
    m = Model(c, 0, -.04, 0, SIDE, .92)
    shell(m, poly((-.92, -.34), (-.94, .06), (-.8, .16), (.1, .2), (.1, -.34), r=.06), .46, "sun", None, .08)
    shell(m, rbox(-.7, -.42, .8, -.2, .04), .4, CHARCOAL, None, .04)
    shell(m, poly((-.02, -.3), (-.02, .2), (.1, .82), (.66, .82), (.76, -.3), r=.05), .6, PANE, None, .05)
    shell(m, poly((-.04, .76), (.74, .76), (.7, .92), (.04, .92), r=.04), .7, "sun", None, .05)
    for x0, x1 in ((-.01, .1), (.74, .68)):
        for q in (-1, 1): m.tube([(x0, -.1, q*.3), (x0, .2, q*.3), (x1, .8, q*.3)], .035, "sun")
    for i in range(3): shell(m, rbox(-.82, -.02-i*.1, -.42, .02-i*.1, .015), .48, CHARCOAL, None, .01)
    m.lathe([(.035, .1), (.035, .62), (.05, .64), (.05, .7)], CHARCOAL, (-.42, 0, .1), bevel=.01)
    lamp(m, -.93, -.0, .13, .07, LAMP, .9); lamp(m, -.93, -.0, -.13, .07, LAMP, .9)
    for q in (-1, 1):
        rr = (90 if q > 0 else -90, 0, 0)
        wheel(m, .46, -.36, q*.42, .52, .26, "sun", rot=rr, rim=.55)
        wheel(m, -.62, -.58, q*.34, .3, .2, "sun", rot=rr, rim=.55)
        shell(m, stroke(arc(.46, -.36, .6, .6, 20, 150), .08), .3, "sun", None, .03, loc=(0, 0, q*.4))

@emoji("🏎")
def racing(c):
    m = Model(c, 0, .0, 0, view(12, 26), .92)
    body = poly((-1.0, -.3), (-1.0, -.2), (-.4, .02), (-.1, .12), (.1, .3), (.36, .36), (.9, .06), (.92, -.3), r=.03)
    shell(m, body, .44, "red", lambda X, Y: .45+.55*ramp(X, -1.0, -.1) - .25*ramp(Y, .1, .4), .08)
    shell(m, poly((-.1, -.3), (-.1, -.02), (.1, .06), (.72, .02), (.8, -.3), r=.05), .78, "red", lambda X, Y: 1-.4*ramp(X, .3, .9), .08)
    m.box(-.98, -.32, 0, .24, .06, 1.0, "white", .02)
    for q in (-1, 1): m.box(-.98, -.24, q*.5, .28, .18, .05, "red", .02)
    m.box(.94, .34, 0, .26, .07, .8, "white", .02)
    for q in (-1, 1): m.box(.94, .22, q*.4, .32, .38, .05, "red", .02)
    m.ball(-.02, .24, 0, (.15, .16, .15), "sun")
    m.ball(-.09, .24, 0, (.11, .07, .13), CHARCOAL)
    m.lathe([(.01, 0), (.13, 0), (.13, .02), (.01, .02)], "white", (.36, -.13, .39), (90, 0, 0))
    m.slab(text("7", .36, -.13, .16), .02, CHARCOAL, z=.42, bevel=.005)
    for x, r in ((-.56, .25), (.62, .29)):
        for q in (-1, 1):
            wheel(m, x, -.26, q*.46, r, .27, "sun", rot=(90 if q > 0 else -90, 0, 0), rim=.5)
            m.tube([(x, -.22, 0), (x, -.26, q*.4)], .03, SLATE)

# ---------------------------------------------------------------- two wheels and small wheels

BIKE = view(4, 20)

@emoji("🚲")
def bicycle(c):
    m = Model(c, 0, -.08, 0, BIKE, .96)
    a, b = (-.6, -.34), (.6, -.34)
    for x, y in (a, b): spoked(m, x, y, 0, .41, .038, spokes=9)
    crank, seat, head = (.08, -.36), (.26, .3), (-.38, .32)
    for p, q in ((crank, seat), (crank, head), (seat, head), (seat, b), (crank, b)): m.tube([(*p, 0), (*q, 0)], .042, DEEP)
    m.tube([(*a, 0), (-.38, .32, 0), (-.32, .54, 0)], .04, DEEP)
    m.tube([(*seat, 0), (.31, .46, 0)], .032, "steel")
    m.ball(.33, .5, 0, (.2, .06, .1), WOOD)
    m.tube([(-.3, .54, -.3), (-.32, .56, 0), (-.3, .54, .3), (-.44, .5, .33)], .035, CHARCOAL)
    m.lathe([(.01, -.03), (.13, -.03), (.13, .03), (.01, .03)], "steel", (*crank, .05), (90, 0, 0))
    m.tube([(*crank, .09), (.0, -.6, .1)], .025, "steel"); m.box(-.02, -.62, .15, .16, .04, .12, CHARCOAL, .015)

@emoji("🛴")
def scooter(c):
    m = Model(c, .02, -.02, 0, view(12, 28), .98)
    for x in (-.52, .72): wheel(m, x, -.76, 0, .17, .14, "steel", rim=.5)
    m.slab(rbox(-.42, -.7, .7, -.58, .05), .26, DEEP, bevel=.04)
    m.tube([(-.52, -.76, 0), (-.5, -.52, 0), (-.42, -.4, 0)], .06, DEEP)
    m.tube([(-.38, -.62, 0), (-.46, -.44, 0)], .08, DEEP)
    m.tube([(-.46, -.5, 0), (-.18, .8, 0)], .06, "steel")
    m.tube([(-.46, -.5, 0), (-.34, .06, 0)], .085, DEEP)
    m.tube([(-.18, .8, -.42), (-.18, .8, .42)], .05, "steel")
    for q in (-1, 1): m.tube([(-.18, .8, q*.22), (-.18, .8, q*.5)], .085, CHARCOAL)
    shell(m, stroke(arc(.72, -.76, .22, .22, 20, 140), .05), .16, DEEP, None, .02)

@emoji("🛵")
def moped(c):
    m = Model(c, .0, -.04, 0, view(6, 26), .94)
    for x in (-.62, .58): wheel(m, x, -.66, 0, .28, .2, "steel", rim=.55)
    y = "sun"
    f = lambda P: melt([ellipsoid(P, (.52, -.28, 0), (.42, .34, .26)), sculpt.capsule3(P, (-.3, -.62, 0), (.4, -.58, 0), .13), roundbox(P, (.38, -.02, 0), (.34, .12, .16), .08)], .1)
    solid(m, f, (-.6, -.85, -.4), (1.05, .2, .4), y, .022)
    shell(m, stroke([(-.28, -.62), (-.42, -.2), (-.36, .36)], .13), .56, y, lambda X, Y: 1-.35*ramp(Y, .0, .4), .06)
    shell(m, stroke(arc(-.62, -.66, .33, .33, 30, 160), .09), .28, y, None, .04)
    m.tube([(-.62, -.66, .14), (-.44, -.1, .08)], .05, "steel")
    m.tube([(-.36, .3, 0), (-.32, .6, 0)], .07, y)
    m.ball(-.38, .62, 0, (.17, .14, .16), y); lamp(m, -.52, .64, 0, .1, LAMP, 1)
    m.tube([(-.28, .68, -.42), (-.32, .68, 0), (-.28, .68, .42)], .045, "steel")
    for q in (-1, 1):
        m.tube([(-.29, .68, q*.3), (-.27, .68, q*.46)], .065, CHARCOAL)
    shell(m, poly((.02, .1), (.04, .2), (.5, .28), (.84, .2), (.82, .08), r=.05), .34, WOOD, None, .08)
    lamp(m, .95, -.18, 0, .08, "red", 1)

@emoji("🏍")
def motorcycle(c):
    m = Model(c, 0, .02, 0, view(6, 26), .95)
    for x in (-.6, .62):
        wheel(m, x, -.4, 0, .37, .19, "steel", rim=.6)
    m.ball(-.02, -.28, 0, (.25, .22, .17), "steel"); m.ball(.0, -.05, 0, (.17, .16, .13), SLATE)
    for i in range(3): m.box(-.0, .0-i*.07, 0, .36, .03, .3, "steel", .01)
    m.tube([(-.6, -.4, .13), (-.34, .36, .1)], .045, "steel"); m.tube([(-.6, -.4, -.13), (-.34, .36, -.1)], .045, "steel")
    m.tube([(-.34, .2, 0), (.1, -.42, 0), (.62, -.4, .0)], .05, "red"); m.tube([(-.3, .2, 0), (.3, .1, 0), (.62, -.4, .1)], .045, "red")
    f = lambda P: smin(ellipsoid(P, (-.1, .22, 0), (.34, .19, .18)), ellipsoid(P, (.66, .26, 0), (.34, .11, .13)), .12)
    solid(m, f, (-.6, -.1, -.3), (1.1, .55, .3), "red", .02)
    shell(m, poly((.12, .2), (.14, .3), (.42, .3), (.72, .38), (.74, .28), (.4, .16), r=.04), .3, CHARCOAL, None, .07)
    shell(m, stroke(arc(-.6, -.4, .42, .42, 40, 150), .06), .2, "red", None, .02)
    shell(m, blob((-.62, .14), (-.68, .36), (-.5, .6), (-.36, .5), (-.38, .2)), .36, "red", lambda X, Y: .55+.45*ramp(X, -.68, -.4), .08)
    shell(m, stroke([(-.62, .5), (-.42, .74)], .05), .26, PANE, None, .02)
    lamp(m, -.66, .32, 0, .11, LAMP, 1)
    m.tube([(-.24, .5, -.4), (-.34, .48, 0), (-.24, .5, .4)], .035, "steel")
    for q in (-1, 1): m.tube([(-.25, .5, q*.26), (-.22, .5, q*.42)], .055, CHARCOAL)
    m.tube([(-.16, -.34, .16), (.1, -.52, .2), (.5, -.52, .22)], .05, "steel"); m.tube([(.5, -.52, .22), (.96, -.44, .24)], .075, "steel")
    lamp(m, .98, .28, 0, .06, "red", 1)

@emoji("🛺")
def autorickshaw(c):
    m = Model(c, .02, -.02, 0, SIDE, .92)
    for q in (-1, 1): wheel(m, .56, -.64, q*.34, .25, .16, rot=(90 if q > 0 else -90, 0, 0))
    wheel(m, -.68, -.66, 0, .23, .16)
    low = poly((-.5, -.62), (-.6, -.12), (-.4, .1), (-.26, -.36), (.18, -.36), (.18, -.06), (.92, -.02), (.92, -.62), r=.07)
    shell(m, low.difference(ell(.56, -.64, .3)), .84, "green", lambda X, Y: .55+.45*ramp(X, -.7, -.1), .08)
    m.ball(-.7, -.36, 0, (.24, .2, .22), "green"); lamp(m, -.88, -.3, 0, .1, LAMP, 1)
    shell(m, blob((-.5, .56), (-.42, .82), (.2, .92), (.82, .84), (.94, .56), (.94, .0), (.76, .0), (.74, .52), (.1, .6)), .86, "sun", lambda X, Y: 1-.12*ramp(Y, .6, .95), .1)
    shell(m, poly((-.56, .04), (-.5, .6), (-.4, .6), (-.4, .04), r=.02), .7, PANE, None, .03)
    for q in (-1, 1):
        m.tube([(-.46, .02, q*.35), (-.44, .66, q*.36)], .035, "sun")
        m.tube([(.2, -.1, q*.37), (.2, .7, q*.37)], .035, "sun")
    shell(m, rbox(.26, -.12, .78, .06, .05), .62, WOOD, None, .06); shell(m, rbox(.64, -.0, .8, .4, .05), .62, WOOD, None, .06)
    shell(m, rbox(-.12, -.3, .14, -.12, .05), .4, WOOD, None, .05)

@emoji("🛹")
def skateboard(c):
    m = Model(c, 0, .02, 0, view(30, -24, 12), .95)
    t = np.linspace(-1, 1, 40)
    prof = np.c_[t, .16*np.clip(np.abs(t)-.62, 0, 1)**1.3*4*.38]
    tp = lambda X, Y: np.sqrt(np.clip(1-np.clip((np.abs(X)-.62)/.4, 0, 1)**2, .0025, 1))
    shell(m, stroke(prof, .07), .56, "red", tp, .03)
    shell(m, stroke(np.c_[prof[:, 0]*.985, prof[:, 1]+.03], .04), .53, CHARCOAL, tp, .015)
    for x in (-.5, .5):
        m.box(x, -.1, 0, .16, .12, .2, "steel", .03); m.tube([(x, -.16, -.24), (x, -.16, .24)], .03, "steel")
        for q in (-1, 1): wheel(m, x, -.18, q*.24, .13, .14, "white", "sun", rim=.45)

@emoji("🛼")
def roller_skate(c):
    m = Model(c, 0, 0, 0, view(6, 22), .95)
    body = tint("#5CC8D8", "#2A88A4", "#BEF2F6")
    sh = blob((-.84, .02), (-.82, -.22), (.52, -.22), (.6, .1), (.54, .5), (.62, .88), (.1, .92), (.06, .56), (-.06, .3), (-.42, .2))
    sh = affinity.scale(sh, 1, 1)
    shell(m, affinity.scale(sh, -1, 1, origin=(0, 0)) if False else sh, .5, body, lambda X, Y: 1-.2*ramp(-X, .3, .9)-.1*ramp(Y, .2, .7), .14)
    shell(m, rbox(-.88, -.34, .62, -.2, .06), .5, WOOD, lambda X, Y: 1-.2*ramp(-X, .3, .9), .05)
    shell(m, rbox(.26, -.42, .62, -.26, .05), .46, WOOD, None, .05)
    for i in range(4):
        x, y = .0-.11*(i > 2)-.02*i, .72-i*.15
        x = (.05, .05, -.0, -.16)[i]
        m.tube([(x-.03, y, -.14), (x-.06, y+.02, .0), (x+.1, y-.02, .235)], .032, "pink")
    shell(m, rbox(.06, .82, .66, .94, .05), .5, "white", None, .05)
    m.box(-.12, -.42, 0, 1.0, .07, .2, "steel", .02)
    for x in (-.52, .4):
        m.box(x, -.5, 0, .12, .16, .16, "steel", .02)
        for q in (-1, 1): wheel(m, x, -.66, q*.2, .23, .18, "white", "pink", rot=(90 if q > 0 else -90, 0, 0), rim=.42)
    m.lathe([(.1, -.62), (.12, -.44), (.06, -.4)], body, (-.94, .0, 0), (0, 0, 0), bevel=.03)

@emoji("🦽")
def wheelchair(c):
    m = Model(c, .06, 0, 0, view(8, 32), .95)
    for q in (-1, 1):
        spoked(m, .16, -.34, q*.4, .54, .045, spokes=8)
        m.ring(.16, -.34, q*.48, .42, .022, "steel", (90, 0, 0))
        wheel(m, -.66, -.74, q*.3, .14, .08, "steel", rim=.5)
        m.tube([(.44, .8, q*.32), (.3, .66, q*.32), (.22, -.1, q*.32), (-.44, -.1, q*.32), (-.6, -.62, q*.32)], .04, DEEP)
        m.tube([(.28, .28, q*.34), (-.3, .28, q*.34), (-.34, -.1, q*.34)], .036, DEEP); m.tube([(.2, .3, q*.34), (-.26, .3, q*.34)], .06, CHARCOAL)
        m.tube([(.38, .74, q*.32), (.56, .86, q*.32)], .055, CHARCOAL)
        m.box(-.76, -.78, q*.16, .3, .05, .24, SLATE, .02)
    m.box(-.1, -.06, 0, .66, .12, .56, NAVY, .05); m.slab(rbox(-.29, -.06, .29, .66, .06), .1, NAVY, loc=(.24, .02, 0), rot=(0, 90, 0), bevel=.04)

@emoji("🦼")
def power_chair(c):
    m = Model(c, .06, 0, 0, view(8, 32), .95)
    shell(m, rbox(-.5, -.66, .5, -.3, .1), .5, "red", None, .08)
    for q in (-1, 1):
        wheel(m, .06, -.62, q*.36, .3, .18, "red", rot=(90 if q > 0 else -90, 0, 0), rim=.5)
        wheel(m, -.6, -.76, q*.3, .15, .12, "steel", rot=(90 if q > 0 else -90, 0, 0), rim=.5)
        wheel(m, .66, -.76, q*.3, .15, .12, "steel", rot=(90 if q > 0 else -90, 0, 0), rim=.5)
        m.tube([(.3, .22, q*.36), (-.3, .22, q*.36)], .055, CHARCOAL); m.tube([(.24, .2, q*.36), (.24, -.1, q*.34)], .035, "steel")
    m.box(0, -.22, 0, .2, .2, .2, SLATE)
    m.box(-.06, -.06, 0, .74, .2, .62, NAVY, .08)
    m.slab(rbox(-.3, 0, .3, .74, .12), .16, NAVY, loc=(.34, -.04, 0), rot=(0, 90, 0), bevel=.06)
    m.tube([(.36, .66, 0), (.38, .84, 0)], .035, "steel"); m.box(.36, .88, 0, .12, .2, .34, NAVY, .05)
    m.tube([(-.3, .24, .36), (-.32, .38, .36)], .025, "steel"); m.ball(-.32, .4, .36, .055, "red")
    m.tube([(-.4, -.1, 0), (-.72, -.56, 0)], .05, "steel"); m.box(-.8, -.6, 0, .3, .06, .46, SLATE, .02)

# ---------------------------------------------------------------- trains

@emoji("🚂")
def steam_engine(c):
    m = Model(c, 0, -.06, 0, SIDE, .9)
    L = CHARCOAL
    m.lathe([(.01, -.96), (.24, -.95), (.27, -.9), (.27, .2), (.01, .2)], L, (0, .02, 0), (0, 0, -90), bevel=.02, smooth=50)
    for x in (-.86, -.42, .0): m.lathe([(.275, -.03), (.285, 0), (.275, .03)], "gold", (x, .02, 0), (0, 0, -90), bevel=.01)
    m.lathe([(.1, .24), (.1, .48), (.19, .68), (.19, .74), (.13, .74), (.08, .5)], L, (-.68, 0, 0), bevel=.01, smooth=60)
    m.lathe([(.12, .24), (.13, .36), (.08, .42), (.01, .44)], "gold", (-.2, 0, 0), bevel=.01, smooth=60)
    shell(m, rbox(.16, -.36, .9, .62, .04), .72, "red", None, .04)
    shell(m, rbox(.32, .14, .74, .5, .04), .735, PANE, None, .02)
    shell(m, rbox(.06, .6, 1.0, .72, .05), .84, L, None, .05)
    shell(m, rbox(-.92, -.42, .94, -.28, .04), .56, "red", None, .04)
    shell(m, poly((-1.02, -.74), (-.76, -.36), (-.7, -.74), r=.02), .6, "red", lambda X, Y: .5+.5*ramp(X, -1.02, -.76), .04)
    lamp(m, -.96, .3, 0, .1, LAMP, 1); m.lathe([(.01, .0), (.18, 0), (.14, .05), (.01, .06)], "red", (-.96, .02, 0), (0, 0, 90), bevel=.01)
    for q in (-1, 1):
        r_ = (90 if q > 0 else -90, 0, 0)
        for x, r in ((-.56, .17), (-.2, .17), (.2, .25), (.68, .25)): wheel(m, x, -.86+r, q*.32, r, .1, "gold", "red", rot=r_, rim=.5)
        m.box(-.0, -.66, q*.4, .9, .05, .04, "steel", .015)
    for x, y, r in ((-.5, .86, .13), (-.24, .92, .16), (.08, .88, .13)): m.ball(x, y+.02, -.1, (r*1.2, r, r), "white")

@emoji("🚃")
def railway_car(c):
    m = rail_car(c, CREAM, "orange", "green", y=-.08)
    pantograph(m, -.0, .68, 1.0)

@emoji("🚋")
def tram_car(c):
    m = Model(c, 0, -.1, 0, SIDE, .92)
    ob = shell(m, rbox(-.96, -.46, .96, .5, .05), .62, IVORY, None, .05)
    shell(m, rbox(-.97, -.46, .97, -.2, .02), .65, "green", None, .02)
    shell(m, poly((-1.04, .46), (1.04, .46), (.9, .64), (-.9, .64), r=.05), .74, "green", None, .06)
    for a, b, y0 in ((-.88, -.6, -.4), (-.48, .48, .04), (.6, .88, -.4)): shell(m, rbox(a, y0, b, .38, .04), .655, PANE, None, .02)
    shell(m, rbox(-.99, .02, -.94, .38, .02), .44, PANE, None, .02)
    lamp(m, -.98, -.1, 0, .09, LAMP, .9)
    shell(m, rbox(-.62, -.62, .62, -.5, .03), .4, CHARCOAL, None, .03)
    for x in (-.36, .36): wheel(m, x, -.62, .22, .17, .1)
    m.box(-.98, -.52, 0, .1, .12, .5, CHARCOAL, .03)
    pantograph(m, .0, .62, 1.0)

@emoji("🚞")
def mountain_railway(c):
    m = Model(c, 0, 0, -1.2)
    m.slab(poly((-.98, -.4), (-.62, .5), (-.4, .2), (.02, .94), (.36, .46), (.54, .7), (.96, -.4), r=.04), .5, ROCK, bevel=.12)
    m.slab(poly((-.2, .56), (.02, .94), (.24, .64), (.14, .54), (.04, .64), (-.08, .5), r=.03), .56, "white", bevel=.1)
    r = rail_car(c, CREAM, "orange", "green", y=-.34, s=.84, windows=4)
    ground_rail(r, -.78, -1.1, 1.1, 7, .25)

def bullet(c, body, band, y=0, glass_=None, nose=.35, band2=None):
    """High-speed train: a long sloping nose, cropped only by its own tail."""
    m = Model(c, .0, y, 0, view(10, 34), .92)
    g = blob((-1.02, -.42), (-.94, -.18), (-.6, .06), (-.2, .36), (.2, .5), (.6, .54), (1.3, .54), (1.3, -.5), (.2, -.5), (-.6, -.5))
    g = g.intersection(rbox(-2, -2, .98, 2, .001))
    tp = lambda X, Y: (.22+.78*np.sqrt(np.clip(1-np.clip((.1-X)/1.12, 0, 1)**2, 0, 1)))*(1-.35*ramp(Y, .1, .56))
    ob = shell(m, g, .8, body, tp, .14)
    return m, ob, tp, g

@emoji("🚄")
def high_speed(c):
    m, ob, tp, g = bullet(c, "white", "blue", .06)
    shell(m, g.intersection(rbox(-2, -.3, 2, -.12, .001)), .83, DEEP, tp, .02)
    shell(m, g.buffer(.012).intersection(poly((-.52, .06), (-.02, .7), (.3, .7), (.1, .22), r=.02)), .62, PANE, tp, .05)
    shell(m, rbox(.3, .06, .98, .3, .05), .83, PANE, tp, .02)
    shell(m, g.intersection(rbox(-2, -.6, 2, -.38, .001)), .82, SLATE, tp, .03)
    for q in (-1, 1): m.ball(-.72, -.06, q*.2, (.13, .06, .06), LAMP, (0, 0, 24))
    ground_rail(m, -.62, -1.0, 1.0, 6, .25)

@emoji("🚅")
def bullet_train(c):
    m, ob, tp, g = bullet(c, IVORY, "blue", .06)
    shell(m, g.buffer(.012).intersection(rbox(-2, -2, -.72, 2, .001)), .84, NAVY, tp, .05)
    shell(m, rbox(-.2, -.08, .98, .3, .05), .83, NAVY, tp, .02)
    for i in range(3): shell(m, rbox(.12+i*.28, .02, .33+i*.28, .22, .04), .855, PANE, tp, .02)
    shell(m, g.buffer(.012).intersection(poly((-.46, .1), (-.08, .7), (.22, .7), (.06, .3), r=.02)), .6, PANE, tp, .05)
    shell(m, g.intersection(rbox(-2, -.6, 2, -.4, .001)), .82, DEEP, tp, .03)
    ground_rail(m, -.62, -1.0, 1.0, 6, .25)

@emoji("🚈")
def light_rail(c):
    m = Model(c, .0, .02, 0, view(9, 36), .94)
    g = poly((-.94, -.52), (-.96, -.1), (-.7, .56), (.98, .56), (.98, -.52), r=.1)
    tp = lambda X, Y: 1-.12*ramp(Y, .1, .6)-.1*np.clip((-X-.5)/.45, 0, 1)**2
    shell(m, g, .84, "steel", tp, .1)
    shell(m, g.intersection(rbox(-2, -.56, 2, -.24, .001)).buffer(.01), .85, DEEP, tp, .06)
    shell(m, g.intersection(rbox(-2, .42, 2, .6, .001)).buffer(.01), .85, DEEP, tp, .06)
    shell(m, stroke([(-.9, .0), (-.745, .38)], .09), .66, PANE, tp, .03)
    for a, b, y0 in ((-.58, -.18, -.08), (-.08, .22, -.42), (.32, .86, -.08)): shell(m, rbox(a, y0, b, .34, .05), .865, PANE, tp, .02)
    for q in (-1, 1): lamp(m, -.95, -.26, q*.28, .08, LAMP, .9)
    ground_rail(m, -.64, -1.0, 1.0, 6, .25)

@emoji("🚝")
def monorail(c):
    m = Model(c, .0, .14, 0, view(9, 32), .92)
    g = blob((-1.0, -.24), (-.86, .1), (-.5, .42), (.0, .56), (1.4, .56), (1.4, -.4), (-.7, -.4)).intersection(rbox(-2, -2, .98, 2, .001))
    tp = lambda X, Y: (.45+.55*np.sqrt(np.clip(1-np.clip((-.2-X)/.82, 0, 1)**2, 0, 1)))*(1-.2*ramp(Y, .1, .56))
    shell(m, g, .74, "white", tp, .12)
    shell(m, g.intersection(rbox(-2, -.42, 2, -.1, .001)).buffer(.01), .755, "red", tp, .05)
    shell(m, g.buffer(.012).intersection(poly((-.86, .08), (-.4, .6), (-.1, .7), (-.2, .08), r=.02)), .76, PANE, tp, .06)
    for i in range(3): shell(m, rbox(-.06+i*.35, .08, .24+i*.35, .4, .05), .765, PANE, tp, .02)
    m.box(0, -.52, 0, 2.04, .28, .34, GREY, .03)
    m.box(.2, -.86, 0, .4, .5, .4, STONE, .04)

@emoji("🚆")
def train(c):
    m = Model(c, 0, .08, 0, FRONT, .98)
    track(m)
    g = blob((-.6, -.58), (.6, -.58), (.72, -.2), (.6, .4), (.3, .84), (0, .9), (-.3, .84), (-.6, .4), (-.72, -.2))
    f = lambda P: smax(ellipsoid(P*np.array((1, 1, 1)), (0, -.02, -.3), (.86, 1.06, .95)), sculpt.slab(g, 1.5, .1)(P), .1)
    solid(m, f, (-.8, -.65, -.6), (.8, .95, .7), "white", .024)
    cut = lambda q, h: (lambda P: smax(smax(ellipsoid(P, (0, -.02, -.3), (.86+h, 1.06+h, .95+h)), sculpt.slab(g.buffer(h*.6), 1.6, .1)(P), .05), sculpt.slab(q, 3, .02)(P), .03))
    solid(m, cut(blob((-.5, .06), (.5, .06), (.5, .3), (.34, .6), (0, .68), (-.34, .6), (-.5, .3)), .02), (-.7, 0, .0), (.7, .75, .75), PANE, .022)
    solid(m, cut(union(rbox(-1, -.26, 1, -.04, .001)), .016), (-.85, -.3, -.6), (.85, .02, .75), DEEP, .022)
    for q in (-1, 1): m.ball(q*.44, -.4, .52, (.1, .07, .06), LAMP)
    m.slab(rbox(-.2, -.46, .2, -.36, .04), .1, CHARCOAL, z=.6, bevel=.03)

@emoji("🚇")
def metro(c):
    m = Model(c)
    m.lathe([(.01, -.3), (.94, -.3), (.94, .1), (.82, .16), (.8, -.1), (.01, -.12)], [GREY, CHARCOAL], rot=(90, 0, 0), bevel=.01, smooth=50,
            band=lambda a, y: 0)
    m.lathe([(.01, 0), (.8, 0)], CHARCOAL, (0, 0, -.1), (90, 0, 0))
    m.slab(ell(0, 0, .81).intersection(rbox(-1, -1, 1, -.52, .001)), .3, SLATE, z=.0, bevel=.02)
    t = Model(c, 0, .0, .1, FRONT, .74)
    track(t, -.56, -.92, 3, .3, .52)
    t.slab(rbox(-.62, -.56, .62, .66, .2), .6, "white", z=-.1, bevel=.12)
    t.slab(rbox(-.625, -.36, .625, -.1, .03), .62, "red", z=-.09, bevel=.05)
    for a, b in ((-.5, -.06), (.06, .5)): t.slab(rbox(a, .0, b, .4, .06), .08, PANE, z=.2, bevel=.03)
    t.slab(rbox(-.3, .46, .3, .6, .04), .06, CHARCOAL, z=.2, bevel=.02); t.slab(text("M2", 0, .53, .09), .02, "sun", z=.24, bevel=.006)
    for q in (-1, 1): t.ball(q*.42, -.23, .24, (.12, .08, .05), LAMP)

@emoji("🚉")
def station(c):
    m = tram_front(c, "steel", "green", y=-.06, s=.92)
    m.root.location.x -= .24
    track(m)
    pantograph(m, 0, .7, 1.0, True)
    s = Model(c, 0, 0, -.2, FRONT)
    s.slab(poly((.44, -.96), (.36, -.5), (.96, -.5), (.96, -.96), r=.03), .5, STONE, bevel=.04)
    s.slab(poly((.42, -.98), (.35, -.56), (.47, -.56), (.56, -.98), r=.02), .1, "sun", z=.24, bevel=.02)
    s.tube([(.74, -.5, 0), (.74, .84, 0)], .04, SLATE)
    s.slab(rbox(.4, .4, .98, .84, .07), .12, DEEP, z=.06, bevel=.04)
    s.slab(union(rbox(.5, .62, .88, .7, .03), rbox(.56, .5, .82, .56, .02)), .04, "white", z=.13, bevel=.01)

@emoji("🚊")
def tram(c):
    m = tram_front(c, "green", "white", y=.02, s=.98)
    track(m)
    pantograph(m, 0, .7, 1.1, True)

# ---------------------------------------------------------------- roadside

@emoji("🚏")
def bus_stop(c):
    m = Model(c, 0, 0, 0, (0, -10, 0))
    m.lathe([(.055, -.96), (.055, .96)], "steel", (.02, 0, 0), bevel=.03)
    m.lathe([(.24, -.98), (.24, -.9), (.08, -.86)], SLATE, (.02, 0, 0), bevel=.03)
    m.slab(rbox(.0, .1, .84, .94, .1), .1, DEEP, z=.1, bevel=.04)
    b = lambda g: affinity.translate(g, .42, .52)
    m.slab(b(rbox(-.26, -.22, .26, .28, .09).difference(union(rbox(-.18, .0, .18, .16, .03), ell(-.15, -.11, .045), ell(.15, -.11, .045)))), .05, "white", z=.17, bevel=.015)
    m.slab(b(union(rbox(-.2, -.3, -.1, -.18, .02), rbox(.1, -.3, .2, -.18, .02), rbox(-.34, -.02, -.29, .14, .02), rbox(.29, -.02, .34, .14, .02))), .05, "white", z=.17, bevel=.015)
    m.slab(rbox(-.8, .34, -.06, .92, .08), .1, "sun", z=.1, bevel=.04)
    m.slab(text("24", -.43, .63, .32), .04, CHARCOAL, z=.16, bevel=.012)
    m.slab(rbox(-.52, -.44, -.06, .16, .06), .08, "white", z=.1, bevel=.03)
    for i in range(4): m.slab(rbox(-.44, .02-i*.12, -.14, .07-i*.12, .02), .03, SLATE, z=.145, bevel=.008)

@emoji("🛣")
def motorway(c):
    m = Model(c, 0, 0, 0, (4, 0, 0))
    m.slab(blob((-.98, -.12), (-.7, .1), (-.36, .0), (.1, .16), (.5, .02), (.8, .12), (.98, -.1), (.9, -.4), (-.9, -.4)), .2, tint("#8FC4D8"), z=-.4, bevel=.06)
    m.slab(rbox(-.96, -.92, .96, -.08, .08), .3, GRASS, z=-.1, bevel=.08)
    m.slab(poly((-.16, -.08), (.16, -.08), (.8, -.94), (-.8, -.94), r=.02), .14, SLATE, z=.06, bevel=.03)
    for q in (-1, 1): m.slab(poly((q*.13, -.1), (q*.15, -.1), (q*.74, -.92), (q*.66, -.92), r=.004), .04, "white", z=.13, bevel=.008)
    for a, b, w in ((-.14, -.24, .02), (-.32, -.5, .032), (-.6, -.88, .05)): m.slab(poly((-w*.7, a), (w*.7, a), (w*1.2, b), (-w*1.2, b)), .04, "sun", z=.13, bevel=.008)
    for q in (-1, 1): m.tube([(q*.72, -.36, .1), (q*.72, .84, .1)], .045, "steel")
    for y in (.74, .3): m.tube([(-.72, y, .06), (.72, y, .06)], .03, "steel")
    m.slab(rbox(-.6, .2, .6, .84, .08), .1, "green", z=.16, bevel=.04)
    m.slab(rbox(-.54, .26, .54, .78, .05).difference(rbox(-.505, .295, .505, .745, .03)), .03, "white", z=.215, bevel=.008)
    m.slab(affinity.translate(union(stroke([(0, -.14), (0, .12)], .075), poly((-.14, .02), (0, .18), (.14, .02), r=.015)), -.28, .52), .04, "white", z=.22, bevel=.012)
    m.slab(text("A1", .18, .52, .26), .04, "white", z=.22, bevel=.012)

@emoji("🛤")
def railway_track(c):
    m = Model(c, 0, 0, 0, (4, 0, 0))
    m.slab(blob((-.98, .1), (-.74, .46), (-.4, .24), (-.1, .54), (.22, .3), (.62, .62), (.98, .2), (.9, -.3), (-.9, -.3)), .3, PINE, z=-.45, bevel=.1)
    m.slab(rbox(-.96, -.9, .96, .24, .1), .3, GRASS, z=-.1, bevel=.08)
    m.slab(poly((-.16, .22), (.16, .22), (.8, -.92), (-.8, -.92), r=.03), .1, GREY, z=.06, bevel=.03)
    n = 6
    for i in range(n):
        t = ((i+.25)/n)**1.5
        y, w, h = .16-1.04*t, .15+.56*t, .025+.055*t
        m.slab(rbox(-w, y-h, w, y+h, .015), .08, WOOD, z=.12, bevel=.02)
    for q in (-1, 1): m.slab(poly((q*.075, .22), (q*.105, .22), (q*.56, -.92), (q*.44, -.92), r=.004), .1, "steel", z=.18, bevel=.02)
    for x, y, r in ((-.72, -.1, .13), (-.82, -.5, .16), (.74, -.06, .13), (.84, -.46, .17), (-.5, .12, .09), (.5, .14, .09)):
        m.ball(x, y, .12, (r, r*.85, r*.7), PINE)

@emoji("🛢")
def barrel(c):
    m = Model(c, 0, -.03, 0, view(20, -10), .98)
    p = [(.01, -.8), (.56, -.8), (.6, -.77), (.6, -.72), (.57, -.68)]
    for y in (-.27, .27): p += [(.57, y-.1), (.6, y-.06), (.6, y+.06), (.57, y+.1)]
    p += [(.57, .68), (.6, .72), (.6, .79), (.56, .8), (.55, .74), (.01, .74)]
    ob = m.lathe(p, "red", bevel=.012, smooth=50)
    m.lathe([(.1, .74), (.1, .8), (.01, .8)], "steel", (.28, 0, -.1), bevel=.015)
    m.print(ob, [(affinity.translate(affinity.scale(drop(0, 0, 1), .15, .17, origin=(0, 0)), 0, .0), "#2A2A34")])

@emoji("⛽")
def fuel(c):
    m = Model(c, -.12, 0, 0, view(6, 14), .96)
    m.box(0, -.88, 0, 1.24, .16, .62, SLATE, .05)
    m.box(0, -.22, 0, 1.06, 1.24, .5, "red", .07)
    m.box(0, .62, 0, 1.12, .56, .54, "white", .07)
    m.box(0, .88, 0, 1.16, .14, .58, "red", .05)
    m.slab(rbox(-.36, .42, .36, .72, .05), .04, CHARCOAL, z=.275, bevel=.015); m.slab(text("0322", 0, .57, .16, .56), .02, "sun", z=.3, bevel=.006)
    m.slab(ell(0, -.24, .3), .05, "white", z=.26, bevel=.02); m.slab(drop(0, -.26, .2), .05, CHARCOAL, z=.29, bevel=.02)
    m.tube([(a, b, .0) for a, b in spline([(.5, -.5), (.74, -.62), (.9, -.4), (.82, .1), (.9, .4), (.8, .62)])], .05, CHARCOAL)
    m.slab(poly((.66, .42), (.64, .74), (.76, .9), (.94, .8), (.98, .5), (.84, .4), r=.04), .16, "red", bevel=.05)
    m.tube([(.72, .82, 0), (.6, .82, 0), (.52, .72, 0)], .04, "steel")

@emoji("🛞")
def wheel_(c):
    m = Model(c, 0, 0, 0, view(-4, 16))
    m.lathe([(.56, -.25), (.8, -.25), (.89, -.17), (.92, -.1), (.92, .1), (.89, .17), (.8, .25), (.56, .25), (.55, -.25)], CHARCOAL, rot=(90, 0, 0), bevel=.015, smooth=60, n=96)
    for i in range(36): m.lathe([(.01, 0), (.045, 0), (.045, .2), (.01, .2)], CHARCOAL, (.905*math.cos(i*math.pi/18), .905*math.sin(i*math.pi/18), -.1), (90, 0, 0), n=6)
    m.lathe([(.5, -.2), (.57, -.2), (.57, .22), (.52, .24), (.49, .16)], "steel", rot=(90, 0, 0), bevel=.01, smooth=60)
    m.lathe([(.01, -.1), (.52, -.1), (.52, -.05), (.01, -.05)], SLATE, rot=(90, 0, 0))
    g = union(ell(0, 0, .2), *[affinity.rotate(poly((-.07, 0), (.07, 0), (.075, .54), (-.075, .54)), 72*i, origin=(0, 0)) for i in range(5)]).buffer(.04).buffer(-.04)
    m.slab(g, .16, "steel", z=.1, bevel=.05)
    m.ball(0, 0, .18, (.1, .1, .05), SLATE)
    for i in range(5): m.ball(.15*math.sin(i*2*math.pi/5+.63), .15*math.cos(i*2*math.pi/5+.63), .185, .025, SLATE)

@emoji("🚨")
def siren(c):
    m = Model(c, 0, -.02, 0, (14, 0, 0), .98)
    m.lathe([(.01, -.92), (.74, -.92), (.78, -.86), (.78, -.72), (.72, -.64), (.01, -.64)], "steel", bevel=.02, smooth=60)
    m.lathe([(.64, -.66), (.6, .5), (.55, .7), (.43, .81), (.01, .84)], "red", bevel=.02, smooth=60)
    g = union(*[affinity.rotate(poly((-.07, 0), (0, .46 if i % 2 == 0 else .3), (.07, 0)), 45*i, origin=(0, 0)) for i in range(8)], ell(0, 0, .13)).buffer(.02)
    m.slab(affinity.translate(g, 0, -.06), .06, "bulb", z=.62, bevel=.025)

def traffic(c, horizontal):
    m = Model(c, 0, 0, 0, view(-4, 12) if not horizontal else view(6, 8))
    g = rbox(-.42, -.94, .42, .94, .4)
    if horizontal: g = affinity.rotate(g, 90, origin=(0, 0))
    m.slab(g, .3, "steel", z=-.04, bevel=.08); m.slab(g.buffer(-.09), .3, CHARCOAL, z=.02, bevel=.05)
    for i, k in enumerate(("red", "sun", "green")):
        x, y = ((i-1)*.54, 0) if horizontal else (0, (1-i)*.54)
        m.lathe([(.27, 0), (.27, .1), (.23, .12), (.21, .02)], SLATE, (x, y, .16), (90, 0, 0), bevel=.01, smooth=60)
        m.ball(x, y, .17, (.215, .215, .12), k)

@emoji("🚥")
def lights_h(c): traffic(c, True)

@emoji("🚦")
def lights_v(c): traffic(c, False)

@emoji("🛑")
def stop(c):
    m = Model(c, 0, 0, 0, view(-6, 10))
    o = lambda r: poly(*[(r*math.cos(math.radians(22.5+45*i)), r*math.sin(math.radians(22.5+45*i))) for i in range(8)], r=.05)
    m.slab(o(.98), .16, "white", bevel=.05); m.slab(o(.86), .1, "red", z=.06, bevel=.03)
    m.slab(text("STOP", 0, 0, .44, 1.34), .06, "white", z=.12, bevel=.02)

@emoji("🚧")
def barrier(c):
    m = Model(c, 0, -.04, 0, view(4, 12), .96)
    for x in (-.62, .62):
        m.box(x, -.3, -.02, .13, 1.3, .12, "steel", .03)
        m.box(x, -.92, 0, .2, .08, .56, "steel", .03)
        m.lathe([(.1, .5), (.1, .58), (.01, .58)], CHARCOAL, (x, 0, 0), bevel=.01)
        m.ball(x, .76, 0, (.19, .19, .16), "orange")
    for y in (.24, -.3):
        ob = m.slab(rbox(-.96, y-.2, .96, y+.2, .05), .14, "sun", z=.12, bevel=.03)
        m.print(ob, [(poly((x, y-.3), (x+.2, y-.3), (x+.5, y+.3), (x+.3, y+.3)), "#2A2A34") for x in np.arange(-1.4, 1.2, .4)])

# ---------------------------------------------------------------- water

@emoji("⚓")
def anchor(c):
    m, k = Model(c, 0, 0, 0, (0, -14, 0)), GREY
    m.ring(0, .74, 0, .15, .055, k, (90, 0, 0))
    m.lathe([(.09, -.8), (.075, .6)], k, bevel=.02)
    m.tube([(-.42, .4, 0), (.42, .4, 0)], .07, k)
    for q in (-1, 1): m.ball(q*.45, .4, 0, .1, k)
    p = [(x, y, 0) for x, y in arc(0, -.04, .74, .78, 200, 340, 40)]
    m.tube(p, list(np.interp(np.linspace(0, 1, 40), [0, .5, 1], [.075, .125, .075])), k)
    for q in (-1, 1): m.slab(poly((q*.95, -.34), (q*.76, .06), (q*.44, -.3), (q*.68, -.34), r=.02), .16, k, bevel=.06)

@emoji("🛟")
def lifebuoy(c):
    m = Model(c, 0, 0, 0, (0, 14, 0))
    m.ring(0, 0, 0, .62, .26, "white", (90, 0, 0))
    for i in range(4):
        t = np.radians(np.linspace(-17, 17, 12)+90*i)
        P = [[((.62+.28*math.cos(u))*math.cos(w), (.62+.28*math.cos(u))*math.sin(w), .28*math.sin(u)) for u in np.linspace(0, 2*math.pi, 40, endpoint=False)] for w in t]
        surface(m, P, "red", closed=True)
        t = np.radians(np.linspace(14, 76, 18)+90*i)
        r = .92+.06*np.sin(np.linspace(0, math.pi, 18))
        m.tube([(x*k, y*k, .05) for x, y, k in zip(np.cos(t), np.sin(t), r)], .028, "gold")

@emoji("⛵")
def sailboat(c):
    m = Model(c, 0, 0, 0, view(8, 18), .96)
    shell(m, poly((-.92, -.5), (-.62, -.88), (.6, -.88), (.86, -.5), r=.05), .56, WOOD, bow(.94, .45, .3, -.9, -.5), .06)
    m.tube([(-.04, -.56, 0), (-.04, .9, 0)], .04, BARK)
    big = Polygon(np.r_[[(.05, .84), (.05, -.38)], spline([(.8, -.34), (.68, .1), (.42, .5), (.05, .84)])])
    small = Polygon(np.r_[[(-.14, .52), (-.14, -.38)], spline([(-.72, -.38), (-.56, -.06), (-.36, .24), (-.14, .52)])])
    for g, off in ((big, 0), (small, -.1)):
        ob = m.slab(g.buffer(-.02).buffer(.02), .1, "red", z=off*0+.02, bevel=.04)
        m.print(ob, [(rbox(-1, y, 1, y+.2, 0), k) for y, k in ((-.6, "#EC4632"), (-.2, "#FFD21E"), (.2, "#FFD21E"))][1:] + [(rbox(-1, .56, 1, .7, 0), "#FFD21E")] if g is big else [(rbox(-1, -.2, 1, .0, 0), "#FFD21E"), (rbox(-1, .2, 1, .32, 0), "#FFD21E")])
    waterline(m, -.84, -.98, .98, .1)

@emoji("🛶")
def canoe(c):
    m = Model(c, 0, 0, 0, view(30, -6), .98)

    def hull(P, w, h, dy):
        x = np.clip(P[..., 0]/.95, -1, 1)
        k = np.sqrt(np.clip(1-x*x, 0, 1))
        rise = .16*np.abs(x)**2.6
        q = np.stack([P[..., 0]/.95, (P[..., 1]-rise-dy)/h, P[..., 2]/w], -1)
        return (np.linalg.norm(q, axis=-1)-1)*.24, P[..., 1]-rise-dy
    def f(P):
        a, top = hull(P, .36, .42, .08)
        b, _ = hull(P, .3, .34, .08)
        return smax(smax(a, top, .03), -(b), .02)
    solid(m, f, (-1, -.45, -.45), (1, .35, .45), "green", .02)
    rim = [(.95*math.cos(t), .09+.16*abs(math.cos(t))**2.6, .345*math.sin(t)) for t in np.linspace(0, 2*math.pi, 80, endpoint=False)]
    m.tube(rim, .035, "gold", True)
    for x in (-.4, .4): m.box(x, .05, 0, .14, .05, .56, WOOD, .02)
    p = Model(c, .04, 0, .7, (0, -12, -32))
    p.lathe([(.035, -.6), (.035, .74)], "red", bevel=.01); p.tube([(-.09, .8, 0), (.09, .8, 0)], .055, "red")
    p.slab(blob((-.06, -.42), (.06, -.42), (.15, -.62), (.14, -.94), (0, -1.0), (-.14, -.94), (-.15, -.62)), .08, "red", bevel=.035)

@emoji("🚤")
def speedboat(c):
    m = Model(c, 0, -.02, 0, view(12, 24), .95)
    tp = bow(.98, .5, .3, -.5, .05, .06)
    shell(m, poly((-1.0, .04), (-.6, -.46), (.86, -.46), (.94, -.02), (.2, .0), r=.05), .76, "white", tp, .07)
    shell(m, poly((-1.0, .05), (-.88, -.12), (.92, -.14), (.94, .0), (.2, .02), r=.02), .78, "red", tp, .04)
    shell(m, poly((-1.0, .05), (-.3, .2), (.1, .2), (.94, .08), (.94, -.02), (-.4, -.02), r=.03), .72, "sun", tp, .06)
    shell(m, poly((-.38, .16), (.0, .52), (.12, .52), (.3, .16), r=.03), .5, PANE, lambda X, Y: 1-.25*ramp(Y, .1, .5), .05)
    shell(m, rbox(.26, .12, .5, .32, .06), .5, "red", None, .06)
    shell(m, poly((.62, .06), (.78, .56), (.96, .56), (.92, .06), r=.03), .08, "blue", None, .03)
    waterline(m, -.5, -1.0, 1.0, .1)

def ship(c, hull, stripe, s=.92, y=0, keel=None):
    m = Model(c, 0, y, 0, view(9, 26), s)
    tp = bow(1.0, .42, .25, -.7, .0, .16)
    shell(m, poly((-1.0, .04), (-.78, -.66), (.88, -.66), (.96, -.04), (-.2, -.04), r=.05), .7, hull, tp, .06)
    if keel: shell(m, poly((-.9, -.32), (-.78, -.67), (.89, -.67), (.93, -.32), r=.02), .72, keel, tp, .04)
    if stripe: shell(m, poly((-1.0, .06), (-.97, -.06), (-.2, -.12), (.96, -.12), (.97, -.02), (-.2, -.02), r=.02), .73, stripe, tp, .03)
    return m, tp

def _ports(m, xs, y, z, r=.04, mat=NAVY):
    for x in xs: m.lathe([(.01, 0), (r, 0), (r, .02), (.01, .02)], mat, (x, y, z), (90, 0, 0), bevel=.005, n=24)

@emoji("🚢")
def liner(c):
    m, tp = ship(c, IVORY, None, keel="red", y=-.06)
    for (a, b, y0, y1, w) in ((-.5, .84, -.06, .16, .52), (-.4, .74, .16, .36, .44)):
        shell(m, rbox(a, y0, b, y1, .03), w, "white", None, .03)
        shell(m, rbox(a-.04, y1-.03, b+.04, y1+.02, .02), w+.06, WOOD, None, .02)
    _ports(m, np.arange(-.4, .8, .17), .04, .265); _ports(m, np.arange(-.3, .7, .17), .25, .225)
    _ports(m, np.arange(-.5, .8, .2), -.2, .33, .05)
    for x in (-.14, .24, .62): m.lathe([(.12, .36), (.11, .74)], "red", (x, 0, 0), (0, 0, -4)); m.lathe([(.115, .7), (.112, .86), (.08, .86), (.08, .8)], CHARCOAL, (x, 0, 0), (0, 0, -4), bevel=.01)
    m.tube([(-.72, -.02, 0), (-.72, .5, 0)], .022, SLATE)
    waterline(m, -.7, -1.02, 1.0, .1)

@emoji("🛳")
def cruise(c):
    m, tp = ship(c, "white", DEEP, y=-.08)
    for i, (a, b) in enumerate(((-.52, .9), (-.42, .84), (-.3, .76))):
        y0 = -.04+i*.2
        shell(m, poly((a, y0), (a+.1, y0+.2), (b, y0+.2), (b, y0), r=.02), .58-.06*i, "white", None, .03)
        shell(m, rbox(a+.14, y0+.06, b-.06, y0+.14, .03), .6-.06*i, NAVY, None, .02)
    shell(m, poly((.36, .54), (.44, .9), (.86, .92), (.68, .54), r=.03), .24, "red", None, .06)
    m.ball(-.06, .66, 0, .09, "white"); m.tube([(-.14, .54, 0), (-.14, .8, 0)], .02, SLATE)
    _ports(m, np.arange(-.5, .8, .2), -.32, .32, .05)
    waterline(m, -.7, -1.02, 1.0, .1)

@emoji("⛴")
def ferry(c):
    m, tp = ship(c, DEEP, "white", y=-.06)
    for a, b, y0, y1, w in ((-.62, .92, -.06, .28, .6), (-.42, .7, .28, .6, .5)):
        shell(m, rbox(a, y0, b, y1, .04), w, IVORY, None, .04)
        shell(m, rbox(a-.05, y1-.03, b+.05, y1+.03, .02), w+.06, DEEP, None, .02)
        n = 6 if y0 < 0 else 4
        for i in range(n): shell(m, rbox(a+.1+(b-a-.12)*i/n, y0+.08, a+.02+(b-a-.12)*(i+1)/n, y1-.09, .03), w+.015, PANE, None, .01)
    m.lathe([(.11, .6), (.1, .86)], "red", (.36, 0, 0)); m.tube([(-.24, .6, 0), (-.24, .92, 0)], .025, SLATE)
    waterline(m, -.7, -1.02, 1.0, .1)

@emoji("🛥")
def motor_boat(c):
    m, tp = ship(c, "white", None, y=-.06)
    shell(m, poly((-.98, -.12), (-.93, -.26), (.95, -.26), (.96, -.16), r=.01), .72, DEEP, tp, .02)
    shell(m, poly((-.5, -.06), (-.14, .24), (.66, .24), (.86, -.06), r=.04), .54, "white", lambda X, Y: 1-.15*ramp(Y, 0, .3)-.3*np.clip((-X-.0)/.5, 0, 1), .07)
    shell(m, poly((-.36, .0), (-.12, .18), (.56, .18), (.56, .0), r=.03), .56, NAVY, lambda X, Y: 1-.15*ramp(Y, 0, .3)-.3*np.clip((-X-.0)/.5, 0, 1), .03)
    shell(m, poly((-.0, .22), (.18, .48), (.54, .48), (.6, .22), r=.03), .4, NAVY, None, .06)
    shell(m, poly((.02, .5), (.1, .58), (.74, .58), (.74, .5), r=.02), .52, "white", None, .04)
    for q in (-1, 1): m.tube([(.68, .54, q*.2), (.76, .1, q*.24)], .025, "steel")
    m.tube([(.4, .58, 0), (.46, .92, 0)], .025, "steel"); m.ball(.34, .64, 0, (.13, .08, .13), "white")
    r = [(-.94, .2, .02), (-.7, .2, .18), (-.4, .18, .27), (-.1, .16, .31)]
    m.tube(r, .018, "steel")
    for x, y, z in r[::1]: m.tube([(x, y, z), (x+.0, -.02, z)], .016, "steel")
    waterline(m, -.7, -1.02, 1.0, .1)

@emoji("🛙")
def lighthouse(c):
    m = Model(c, 0, 0, 0, (10, 0, 0), .97)
    solid(m, lambda P: melt([ellipsoid(P, (x, y, z), (r, r*.7, r)) for x, y, z, r in ((-.3, -.82, .1, .34), (.2, -.84, .16, .4), (.48, -.9, 0, .28), (0, -.72, 0, .34), (-.56, -.92, .06, .2))], .06),
          (-.85, -1.05, -.45), (.85, -.4, .65), ROCK, .024)
    ys = np.linspace(-.66, .42, 60)
    m.lathe([(np.interp(y, [-.66, -.4, .42], [.35, .3, .205]), y) for y in ys], ["red", "white"], bevel=0, smooth=50, band=lambda a, y: int((y+.66)/.216) % 2)
    m.lathe([(.01, .42), (.31, .42), (.31, .48), (.01, .48)], CHARCOAL, bevel=.015)
    m.ring(0, .6, 0, .29, .015, SLATE)
    for i in range(8): m.tube([(.29*math.cos(i*math.pi/4), .48, .29*math.sin(i*math.pi/4)), (.29*math.cos(i*math.pi/4), .6, .29*math.sin(i*math.pi/4))], .013, SLATE)
    m.lathe([(.01, .48), (.17, .48), (.17, .72), (.01, .72)], "sun", bevel=.01)
    m.lathe([(.23, .7), (.23, .74), (.12, .88), (.03, .92), (.01, .97)], "red", bevel=.01, smooth=50)
    m.slab(rbox(-.09, -.66, .09, -.4, .08), .1, WOOD, z=.32, bevel=.03)
    for y in (-.12, .16): m.slab(rbox(-.05, y-.07, .05, y+.07, .04), .06, NAVY, z=.25 if y < 0 else .225, bevel=.02)
    for q in (-1, 1): m.slab(poly((q*.26, .64), (q*.26, .56), (q*.96, .4), (q*.96, .82), r=.02), .04, "bulb", z=-.1, bevel=.015)

# ---------------------------------------------------------------- air

@emoji("✈")
def plane(c):
    airliner(Model(c, .0, .0, 0, (-20, 16, -45), 1.0), wing=DEEP, tail=DEEP, jets=4, stripe=None, fat=.18)

@emoji("🛩")
def small_plane(c):
    m = Model(c, -.02, 0, 0, pose(("Z", 128), ("X", -56), ("Z", 8)), 1.0)
    airliner(m, "white", "steel", "red", "red", 0, .2)
    for q in (-1, 1): m.lathe([(.01, -.3), (.08, -.3), (.11, -.1), (.115, .1), (.08, .13), (.06, .05), (.01, .05)], "red", (q*.3, -.46, .1), bevel=.01, smooth=60)
    for i in range(4):
        for q in (-1, 1): m.ball(q*.17, .5-i*.16, .1, (.03, .05, .05), NAVY)

def _runway(c, right):
    m = Model(c, 0, -.82, 0, (4, 0, 0))
    m.slab(poly((-.86, -.12), (-.74, .14), (.74, .14), (.86, -.12), r=.02), .16, SLATE, bevel=.04)
    for x in np.arange(-.6, .7, .3): m.slab(poly((x-.09, -.035), (x-.08, .035), (x+.08, .035), (x+.09, -.035)), .03, "white", z=.085, bevel=.01)

def _flight(c, climb, gear):
    m = Model(c, 0, .16, .2, pose(("Z", -112), ("X", -66), ("Z", climb+6)), 1.0)
    airliner(m, "white", DEEP, DEEP, DEEP, 2, .165)
    if gear:
        for x, y in ((0, .6), (-.12, .02), (.12, .02)):
            m.tube([(x, y, -.1), (x, y, -.27)], .025, SLATE); m.lathe([(.01, -.04), (.07, -.04), (.07, .04), (.01, .04)], CHARCOAL, (x, y, -.3), (0, 0, 90), bevel=.015)

@emoji("🛫")
def departure(c): _flight(c, 18, False); _runway(c, False)

@emoji("🛬")
def arrival(c): _flight(c, -20, True); _runway(c, True)

@emoji("🪂")
def parachute(c):
    m = Model(c, 0, .0, 0, (10, 0, 0), .97)
    n = 7
    A = np.radians(np.linspace(168, 12, n+1))
    pts = [(.92*math.cos(a), .34+.5*math.sin(a)) for a in A]
    for i in range(n):
        t = np.linspace(A[i], A[i+1], 12)
        b = np.sin(np.linspace(0, math.pi, 12))
        P = np.stack([np.stack([(.92+.03*b)*np.cos(t)*k, .34+(.5+.05*b)*np.sin(t)*k + 0*t, np.full(12, z)], -1)
                      for k, z in [(.8, -.34), (.96, -.36), (1.03, -.22), (1.05, 0), (1.02, .24), (.95, .37), (.8, .35), (.76, .1), (.76, -.2), (.8, -.34)]])
        surface(m, P, "red" if i % 2 == 0 else "sun")
    for i in range(0, n+1):
        x, y = .85*math.cos(A[i]), .34+.4*math.sin(A[i])
        m.tube([(x, y, .1), (.09*(1 if x > 0 else -1), -.38, .05)], .008, SLATE)
    b = "indigo"
    m.ball(0, -.3, .05, .11, "red"); m.slab(ell(0, -.31, .07, .055), .04, PANE, z=.15, bevel=.015)
    m.tube([(0, -.45, .04), (0, -.6, .04)], .1, b)
    for q in (-1, 1):
        m.tube([(q*.1, -.45, .05), (q*.19, -.4, .06), (q*.12, -.26, .05)], .045, b); m.ball(q*.115, -.23, .05, .05, "skin0")
        m.tube([(q*.05, -.62, .04), (q*.11, -.78, .1), (q*.12, -.92, .02)], .055, b); m.ball(q*.12, -.94, .05, (.06, .045, .09), CHARCOAL)

@emoji("🚁")
def helicopter(c):
    m = Model(c, 0, -.04, 0, view(8, 24), .95)
    f = lambda P: melt([ellipsoid(P, (-.34, -.12, 0), (.5, .38, .34)), sculpt.capsule3(P, (-.1, .02, 0), (.86, .16, 0), .19, .05), ellipsoid(P, (-.14, .26, 0), (.26, .12, .16))], .1)
    solid(m, f, (-1, -.6, -.45), (1.05, .5, .45), "red", .02)
    gl = lambda P: smax(ellipsoid(P, (-.34, -.12, 0), (.52, .395, .355)), sculpt.slab(poly((-1, .2), (-.36, .2), (-.3, -.1), (-.5, -.28), (-1, -.28), r=.05), 2, .02)(P), .03)
    solid(m, gl, (-1, -.6, -.45), (0, .5, .45), PANE, .02)
    m.box(-.62, -.05, 0, .05, .7, .02, "red", .01)
    gl2 = lambda P: smax(ellipsoid(P, (-.34, -.12, 0), (.52, .395, .355)), sculpt.slab(rbox(-.2, -.18, .0, .12, .05), 2, .02)(P), .03)
    solid(m, gl2, (-.3, -.3, -.45), (.1, .3, .45), PANE, .02)
    m.tube([(-.14, .3, 0), (-.14, .52, 0)], .045, SLATE); m.ball(-.14, .54, 0, (.09, .06, .09), SLATE)
    m.slab(rbox(-.96, -.05, .96, .05, .045), .025, SLATE, loc=(-.14, .57, 0), rot=(-90, 0, 0) if False else (90, 0, 14), bevel=.01)
    shell(m, poly((.78, .1), (.9, .5), (1.04, .5), (1.0, .02), r=.03), .07, "red", None, .03)
    spin = Model(c, .0, .0, .0, view(8, 24), .95)
    for a in (35, 125): m.slab(rbox(-.2, -.025, .2, .025, .02), .02, SLATE, loc=(.9, .2, .09), rot=(0, 0, a), bevel=.006)
    for q in (-1, 1):
        m.tube([(a, b, q*.3) for a, b in spline([(-.98, -.66), (-.86, -.76), (-.6, -.78), (.34, -.78)])], .038, SLATE)
        for x in (-.52, -.08): m.tube([(x, -.42, q*.16), (x, -.78, q*.3)], .032, SLATE)

def cabin(c, body, band, x=0, y=-.3, s=.8, w=.96, windows=3, W=.6, rot=view(9, 26), h=.5):
    m = Model(c, x, y, 0, rot, s)
    shell(m, rbox(-w, -h, w, h, .14), W, body, None, .12)
    shell(m, rbox(-w-.005, -h*.6, w+.005, -h*.2, .02), W+.02, band, None, .03)
    for i in range(windows):
        a = -w+.1+(2*w-.2)*(i+.5)/windows; q = (2*w-.2)/windows*.42
        shell(m, rbox(a-q, -.02, a+q, h-.12, .06), W+.03, PANE, None, .02)
    shell(m, rbox(-w-.015, -.02, -w+.04, h-.12, .02), W*.66, PANE, None, .02)
    return m

def _cable(c, slope, y, n=2, x=0):
    m = Model(c, x, y, 0, (0, 0, 0))
    k = math.tan(math.radians(slope))
    m.tube([(-.95-x, -(.95+x)*k*1 if False else (-.95-x)*k, 0), (.95-x, (.95-x)*k, 0)], .03, SLATE)
    for i in range(n):
        u = (i-(n-1)/2)*.26
        m.lathe([(.01, -.05), (.09, -.05), (.075, 0), (.09, .05), (.01, .05)], "steel", (u, u*k+.07, .02), (90, 0, 0), bevel=.01)
    m.slab(affinity.rotate(rbox(-.26, -.07, .26, .03, .03), slope, origin=(0, 0)), .16, GREY, z=.06, bevel=.03)
    return m

@emoji("🚟")
def suspension(c):
    m = Model(c, 0, .74, 0, view(9, 26), .88)
    m.box(0, .14, 0, 2.1, .08, .34, SLATE, .02); m.box(0, -.06, 0, 2.1, .06, .34, SLATE, .02)
    for i in range(8):
        x = -1.05+i*2.1/8
        m.tube([(x, -.04, .15), (x+.13, .12, .15), (x+.26, -.04, .15)], .022, SLATE)
    for x in (-.5, .5):
        m.box(x, -.2, 0, .3, .2, .22, GREY, .04); m.box(x, -.44, 0, .16, .5, .16, GREY, .03)
        for q in (-1, 1): m.lathe([(.01, -.04), (.08, -.04), (.08, .04), (.01, .04)], "steel", (x+q*.1, -.12, .13), (90, 0, 0), bevel=.01)
    cabin(c, "sun", DEEP, 0, -.3, .92, .98, 4, .62, h=.5)

@emoji("🚠")
def cableway(c):
    _cable(c, -14, .74, 3, .0)
    m = Model(c, .0, 0, -.05)
    for q in (-1, 1): m.tube([(q*.08, .7, 0), (q*.3, .08, 0)], .035, SLATE)
    m.tube([(-.2, .36, 0), (.2, .36, 0)], .03, SLATE)
    cabin(c, IVORY, "red", 0, -.44, .84, .94, 3, .62, h=.56)

@emoji("🚡")
def gondola(c):
    _cable(c, -10, .76, 2, 0)
    m = Model(c, 0, 0, -.05)
    m.tube([(0, .72, 0), (0, .2, 0)], .05, SLATE)
    m = cabin(c, "sun", "orange", 0, -.36, .98, .52, 2, .6, h=.58)

@emoji("🛰")
def satellite(c):
    m = Model(c, 0, .02, 0, view(-10, 24, -28), .96)
    m.box(0, 0, 0, .4, .5, .4, "gold", .05)
    for y in (-.12, .12): m.box(0, y, 0, .42, .04, .42, "orange", .01)
    for q in (-1, 1):
        m.tube([(q*.2, 0, 0), (q*.36, 0, 0)], .04, "steel")
        ob = m.box(q*.66, 0, 0, .6, .52, .06, DEEP, .02)
        for i in range(1, 4): m.box(q*.66-.3+i*.15, 0, .032, .02, .5, .02, "blue", .004)
        for y in (-.13, 0, .13): m.box(q*.66, y, .032, .58, .02, .02, "blue", .004)
    m.tube([(0, -.24, 0), (0, -.42, .1)], .05, "steel")
    m.lathe([(.01, 0), (.16, .04), (.3, .15), (.34, .22), (.32, .23), (.28, .18), (.15, .08), (.01, .05)], "white", (0, -.42, .12), (125, 0, 0), bevel=.005, smooth=80)
    m.tube([(0, -.46, .15), (0, -.62, .4)], .02, "steel"); m.ball(0, -.63, .42, .05, "red")
    m.lathe([(.12, .24), (.12, .34), (.05, .4), (.02, .62)], "steel", bevel=.02); m.ball(0, .64, 0, .05, "red")

@emoji("🚀")
def rocket(c):
    m = Model(c, .1, .1, 0, (-10, 12, -45), 1.0)
    p = np.maximum(spline([(.2, -.56), (.29, -.3), (.32, .05), (.27, .4), (.15, .7), (.012, .94)]), [.01, -9])
    m.lathe(p, ["white", "red"], bevel=0, smooth=180, band=lambda a, y: int(y > .5))
    m.lathe([(.325, -.02), (.335, 0), (.33, .06), (.32, .08)], "blue", bevel=.005); m.lathe([(.27, -.38), (.285, -.36), (.295, -.3), (.285, -.29)], "blue", bevel=.005)
    m.lathe([(.12, -.6), (.2, -.62), (.21, -.54)], SLATE, bevel=.01)
    m.lathe([(.13, 0), (.17, 0), (.17, .06), (.13, .07)], "red", (0, .28, .245), (82, 0, 0), bevel=.015, smooth=60); m.ball(0, .28, .29, (.135, .135, .05), PANE)
    for a in (-90, 90, 0):
        f = poly((.24, -.04), (.6, -.44), (.62, -.8), (.24, -.48), r=.03)
        m.slab(f, .09, "red", rot=(0, a+(0 if a else -90), 0) if a == 0 else (0, 0 if a > 0 else 180, 0), bevel=.035)
    for r, y, k, z in ((.25, -1.34, "red", 0), (.18, -1.14, "orange", .1), (.1, -.96, "sun", .2)):
        q = np.maximum(spline([(.6*r, -.6), (r, -.72), (r*.7, (y-.72)/2), (.01, y)]), [.008, -9])
        m.lathe(q[::-1], k, (0, 0, z), bevel=0, smooth=180)

@emoji("🛸")
def saucer(c):
    m = Model(c, 0, -.02, 0, (22, 0, 12), .98)
    m.lathe([(.01, -.24), (.3, -.24), (.5, -.16), (.9, .0), (.94, .04), (.9, .09), (.5, .2), (.36, .24), (.01, .24)], "steel", bevel=.02, smooth=70)
    m.lathe([(.93, .0), (.965, .04), (.93, .08)], SLATE, bevel=.005)
    t = np.linspace(0, math.pi/2, 20)
    m.lathe([(.37*math.cos(a)+.004, .2+.38*math.sin(a)) for a in t], TEAL, bevel=0, smooth=180)
    m.lathe([(.36, .2), (.42, .2), (.42, .26), (.36, .28)], "red", bevel=.015)
    for i in range(10):
        a = i*math.pi/5+.3
        m.ball(.68*math.cos(a), .14, .68*math.sin(a), (.07, .045, .07), "sun" if i % 2 else TEAL)

@emoji("💺")
def seat(c):
    m = Model(c, .02, 0, 0, view(14, -34), .95)
    m.box(0, -.74, -.04, .62, .3, .5, SLATE, .05)
    m.box(0, -.4, .1, .84, .26, .84, DEEP, .1)
    m.slab(rbox(-.42, -.4, .42, .92, .16), .26, DEEP, loc=(0, 0, -.32), rot=(-8, 0, 0), bevel=.1)
    m.slab(rbox(-.3, .5, .3, .86, .08), .06, "white", loc=(0, 0, -.16), rot=(-8, 0, 0), bevel=.025)
    for q in (-1, 1):
        m.box(q*.5, -.02, .1, .16, .1, .78, "steel", .04); m.box(q*.5, -.34, .0, .12, .6, .5, "steel", .04)

# ---------------------------------------------------------------- hotel

@emoji("🛎")
def bell(c):
    m = Model(c, 0, .0, 0, (12, 0, 0), .98)
    m.lathe([(.01, -.84), (.86, -.84), (.9, -.78), (.9, -.66), (.84, -.6), (.01, -.6)], WOOD, bevel=.02, smooth=60)
    p = [(.8, -.58), (.84, -.54), (.8, -.48)] + [(.74*math.cos(t)+.004, -.46+.92*math.sin(t)) for t in np.linspace(.02, math.pi/2, 26)]
    m.lathe(p, "gold", bevel=.006, smooth=50)
    m.lathe([(.07, .44), (.07, .62)], "gold"); m.ball(0, .7, 0, (.15, .11, .15), "gold")

@emoji("🧳")
def luggage(c):
    m = Model(c, 0, -.06, 0, view(10, -24), .95)
    m.box(0, -.12, 0, 1.56, 1.24, .5, WOOD, .1)
    for x in (-.48, .48): m.box(x, -.12, 0, .13, 1.27, .53, CREAM, .03); m.box(x, .24, .27, .2, .15, .05, "gold", .02)
    for x in (-.74, .74):
        for y in (-.68, .44): m.box(x, y, 0, .18, .18, .54, BARK, .05)
    m.tube([(a, b, 0) for a, b in spline([(-.24, .48), (-.24, .74), (-.12, .84), (.12, .84), (.24, .74), (.24, .48)])], .065, BARK)
    m.lathe([(.01, 0), (.15, 0), (.15, .02), (.01, .02)], DEEP, (.02, .16, .25), (90, 0, 0)); m.slab(star(.02, .16, .1, .045, soft=.01), .02, "sun", z=.28, bevel=.006)
    m.slab(affinity.rotate(rbox(-.24, -.5, .1, -.24, .03), 10), .03, "red", z=.26, bevel=.01); m.slab(heart(-.07, -.37, .09, 10), .02, "white", z=.28, bevel=.006)
