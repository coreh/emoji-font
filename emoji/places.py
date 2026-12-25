"""Maps, landscape, buildings, religious places, amusement parks and framed scenes."""
import math

import numpy as np
from shapely.geometry import Polygon

from emojikit.lettering import text
from emojikit.palette import tint
from emojikit.places import *
from emojikit.props import Model
from emojikit.shapes import *
from . import emoji

DEEP = tint("#3E78D2", "#24459A", "#94BEF6")
NAVY = tint("#3C4C9C", "#232A66", "#8090DC")
IVORY = tint("#F4EEDC", "#C0B08C", "#FFFFFF")
MARBLE = tint("#EDE8DC", "#B4AC9C", "#FFFFFF")
TILE = tint("#4656A8", "#262E72", "#8E9CE4")
COPPER = tint("#63B8A4", "#2C7A74", "#B0E8D4")

# ---------------------------------------------------------------- maps

emoji("🌍")(lambda c: globe(c, 17, 14))
emoji("🌎")(lambda c: globe(c, -84, 14))
emoji("🌏")(lambda c: globe(c, 118, 14))

@emoji("🌐")
def meridians(c):
    m = Model(c, 0, 0, 0, (0, 0, 0))
    r, w, k = .86, .052, DEEP
    m.ring(0, 0, 0, r, w, k, (90, 0, 0))
    a = np.linspace(-90, 90, 40)
    for lon in (-52, 0, 52):
        m.tube([(r*math.cos(math.radians(t))*math.sin(math.radians(lon)), r*math.sin(math.radians(t)), r*math.cos(math.radians(t))*math.cos(math.radians(lon))) for t in a], w*.85, k)
    for lat in (-38, 0, 38):
        q = r*math.cos(math.radians(lat))
        m.tube([(q*math.sin(math.radians(t)), r*math.sin(math.radians(lat)), q*math.cos(math.radians(t))) for t in a], w*.85, k)
    m.ball(0, 0, -.5, (.8, .8, .3), "water")

@emoji("🗺")
def world_map(c):
    m = Model(c, 0, 0, 0, view(-6, 8), 1)
    xs = np.linspace(-.93, .93, 73)
    fold = lambda x: .13*(2*np.abs(((x+.93)/.93) % 1 - .5) - .5)*2
    ys = np.linspace(-.66, .66, 5)
    P = np.array([[(x, y+.35*fold(np.array(x)), fold(np.array(x))) for x in xs] for y in ys])
    ob = surface(m, P, "paper", thick=.03)
    P2 = P.copy(); P2[..., 2] += .02
    P2[..., 0] *= .94; P2[..., 1] *= .91
    sea = surface(m, P2, "water", thick=.02)
    marks = []
    for ring in land()["land"]:
        g = Polygon(ring)
        if g.centroid.y < -60: continue
        g = affinity.scale(g, .87/180, .565/72, origin=(0, 0)).buffer(.012).buffer(-.012)
        marks.append((affinity.translate(g, 0, -.1), "#6CB748"))
    marks.append((rbox(-.9, -.7, .9, -.55, .001), "#F4F8FF"))
    for x in (-.465, 0, .465): marks.append((rbox(x*.94-.004, -.7, x*.94+.004, .7, 0), "#5CA6DC"))
    m.print(sea, marks)

@emoji("🗾")
def japan(c):
    m, win = card(c, "#6CB8F0", "#4E98E4", "#3A78D0")
    polys = []
    for ring in land()["japan"]:
        p = np.array(ring)
        polys.append(Polygon(np.c_[(p[:, 0]-137.6)*math.cos(math.radians(37)), p[:, 1]-38.3]*.095))
    g = affinity.rotate(union(*polys), 0, origin=(0, 0)).buffer(.028).buffer(-.008)
    relief(m, win, g, GRASS, 1.2, .1, .035)

@emoji("🧭")
def compass(c):
    m = Model(c, -.03, -.07, 0, view(-6, 12))
    m.lathe([(.09, .84), (.09, .95)], "gold", rot=(0, 0, -35), bevel=.02)
    m.ring(.63, .82, 0, .1, .035, "gold", (90, 0, 0))
    round_case(m, .88, "gold", .16, .34)
    dial(m, 0, 0, .73, .02, long=0, short=0, hub=False, ticks=8, tick="#5A66A8")
    m.slab(text("N", 0, .45, .17), .02, "red", z=.03, bevel=.006)
    for r_, k in ((-38, "red"), (142, NAVY)):
        g = affinity.rotate(poly((-.13, 0), (.13, 0), (0, .62), r=.01), r_, origin=(0, 0))
        m.slab(g, .07, k, z=.1, bevel=.03)
    m.ball(0, 0, .15, (.07, .07, .04), "gold")

# ---------------------------------------------------------------- geography

ALP = [(-.04, -.05, 1.66, 63, 6, 3), (-.56, .0, .98, 60, 5, 1), (.54, .05, 1.1, 61, 5, 8)]
FOOT = [(-.55, .3, .34, 45, 6, 4), (.05, .42, .26, 40, 6, 5), (.6, .34, .32, 45, 6, 6)]

def alps(c, snow):
    m = Model(c, 0, .0, 0, (10, 0, 0), .97)
    caps = [(zigzag(-.5, .5, .24, .09, 3), .022, "white"), (zigzag(.24, .8, .02, .05, 2, .4), .022, "white")] if snow else []
    mountain(m, ALP, ROCK if snow else tint("#B08C6A", "#6A4A48", "#ECD0A4"), -.86, caps, .02, field=facets)
    mountain(m, FOOT, "green", -.88, (), .022, field=facets)
    for x, z, s in ((-.78, .5, .24), (-.56, .62, .28), (.74, .5, .26), (.5, .66, .22)): pine(m, x, -.88, z, s, PINE, 3)

@emoji("🏔")
def snowy_mountain(c): alps(c, True)

@emoji("⛰")
def mountain_(c): alps(c, False)

@emoji("🗻")
def fuji(c):
    m = Model(c, 0, .16, 0, (8, 0, 0), .98)
    f = [(0, 0, 1.3, .98, 9, .3, .16)]
    mountain(m, f, TILE, -.8, [(zigzag(-.8, .8, .04, .13, 5), .025, "white")], .02, field=lambda P, k, b: ridge(P, k, b, .05))
    for x, z, r in ((-.7, .5, .14), (-.42, .66, .16), (-.1, .72, .15), (.22, .72, .17), (.52, .62, .15), (.76, .46, .13)): bush(m, x, -.74, z, r, PINE)

@emoji("🌋")
def volcano(c):
    m = Model(c, 0, .0, 0, (12, 0, 0), .97)
    lava = union(blob((-.2, .6), (.2, .6), (.17, .22), (.26, -.1), (.2, -.34), (.12, -.08), (.05, -.2), (.06, -.56), (-.05, -.62), (-.08, -.2), (-.16, .06), (-.3, -.14), (-.34, -.4), (-.42, -.36), (-.34, -.02), (-.2, .28)))
    mountain(m, [(0, 0, 1.12, .92, 7, .3, .24)], tint("#6A5A70", "#38304A", "#A898B0"), -.9, [(lava, .03, "orange")], .02)
    m.ball(0, .22, 0, (.21, .06, .21), "sun")
    for q in (-1, 1): m.tube([(q*.05, .2, .05), (q*.2, .5, .1), (q*.34, .56, .12), (q*.44, .42, .14)], [.05, .05, .045, .05], "red")
    m.tube([(0, .2, .1), (.02, .56, .1)], [.08, .03], "sun")
    solid(m, lambda P: melt([ellipsoid(P, (x, y, -.12), (r, r, r*.8)) for x, y, r in ((0, .5, .14), (-.12, .66, .18), (.14, .74, .2), (-.14, .88, .17), (.12, .94, .13), (-.38, .9, .14))], .05), (-.62, .3, -.4), (.42, 1.08, .15), "lavender", .02)
    for x, y in ((-.42, .3), (.46, .72), (-.3, .46)): m.ball(x, y, .2, .05, "orange")

@emoji("🛘")
def landslide(c):
    m = Model(c, 0, 0, 0, view(10, -14), .96)
    slope = Polygon([(-.95, -.9), (.95, -.9), *spline([(.95, -.72), (.5, -.62), (.1, -.36), (-.18, .1), (-.38, .56), (-.95, .72)])])
    m.slab(slope.buffer(-.03).buffer(.03), .95, EARTH, bevel=.06)
    turf = Polygon([*spline([(-.98, .72), (-.7, .84), (-.38, .74), (-.34, .62)]), (-.5, .5), (-.98, .5)])
    m.slab(turf.buffer(.02), 1.0, "green", bevel=.07)
    pine(m, -.76, .7, .1, .3, PINE, 3)
    solid(m, lambda P: melt([ellipsoid(P, (x, y, z), (r, r*.7, r)) for x, y, z, r in ((-.24, .3, .1, .16), (-.04, .0, .2, .22), (.16, -.26, .2, .28), (.42, -.5, .25, .34), (.74, -.62, .25, .28), (.1, -.5, .45, .26), (.2, -.3, -.2, .3))], .08), (-.5, -.95, -.6), (1.05, .5, .8), tint("#C08A56"), .022)
    for i, (x, y, z, r) in enumerate(((-.1, .34, .3, .13), (.2, .16, .3, .17), (.02, -.2, .55, .13), (.46, -.12, .3, .13), (.4, -.46, .62, .19), (.76, -.34, .4, .16), (.84, -.68, .6, .12), (.1, -.62, .75, .13))):
        boulder(m, x, y, z, r, i)
    t = Model(c, .3, .34, .6, (0, 0, -52), .34); pine(t, 0, -.6, 0, 1, PINE, 3)

def boulder(m, x, y, z, r, seed=0, mat=ROCK, step=None, sy=.85):
    """Rounded, facetted rock."""
    rng = np.random.default_rng(seed)
    n = rng.normal(size=(16, 3)); n /= np.linalg.norm(n, axis=1)[:, None]
    h = rng.uniform(.72, .95, 16)
    def f(P):
        q = (P-np.array((x, y, z)))/r; q = q/np.array((1, sy, 1))
        d = np.linalg.norm(q, axis=-1)-1
        for a, b in zip(n, h): d = smax(d, q@a-b, .08)
        return d*r*.85
    solid(m, f, (x-r*1.1, y-r*1.1, z-r*1.1), (x+r*1.1, y+r*1.1, z+r*1.1), mat, step or max(.014, r/12))

@emoji("🏕")
def camping(c):
    m = Model(c, 0, -.04, 0, (14, 0, 0), .97)
    m.lathe([(.01, -.14), (.9, -.14), (.96, -.04), (.9, .04), (.01, .05)], GRASS, (0, -.74, 0), scale=(1, 1, .8), bevel=.02, smooth=60)
    pine(m, .52, -.7, -.3, 1.08, PINE, 4)
    t = Model(c, -.24, -.08, .3, view(14, 28), .78); tent(t, 0, -.72, 0, .92)
    for x, z in ((.5, .5), (.62, .56), (.56, .42)): m.ball(x, -.68, z, (.07, .05, .06), ROCK)
    m.lathe([(.075, 0), (.06, .1), (.004, .2)], "orange", (.56, -.66, .5), bevel=0, smooth=80)

@emoji("⛺")
def tent_(c):
    m = Model(c, .02, 0, 0, view(10, 30), .98); tent(m, 0, -.7, 0, 1.0)

@emoji("🏖")
def beach(c):
    m = Model(c, 0, 0, 0, (16, 0, 0), .97); island(m, -.64, .74)
    u = Model(c, -.2, .22, .1, (24, 0, 18), .74)
    canopy(u, .92, .54, ("red", "cream"), 8, scallop=.1); u.tube([(0, .5, 0), (0, -.98, 0)], .05, WOOD); u.ball(0, .57, 0, .05, "red")
    b = Model(c, .42, -.34, .5, (0, 0, 0), .15); b.lathe([(math.cos(t)+1e-3, math.sin(t)) for t in np.linspace(-math.pi/2, math.pi/2, 24)], ["white", "red", "blue", "sun"], rot=(20, 0, 24), bevel=0, smooth=180, band=lambda a, y: int(a*8) % 4 if int(a*8) % 2 else 0)

@emoji("🏝")
def desert_island(c):
    m = Model(c, 0, 0, 0, (14, 0, 0), .97); island(m, -.7, .7)
    palm(m, -.1, -.56, 0, 1.12, .08, 8); palm(m, .24, -.56, .16, .62, .26, 7, .5)

@emoji("🏜")
def desert(c):
    m = Model(c, 0, 0, 0, (10, 0, 0), .97)
    m.ball(-.52, .5, -.6, .3, "sun")
    red = tint("#D8683A", "#8C3428", "#F8B07A")
    solid(m, lambda P: melt([roundbox(P, (.0, -.3, -.1), (.52, .42, .3), .1), roundbox(P, (-.2, .22, -.1), (.26, .4, .22), .06), roundbox(P, (.3, .12, -.1), (.1, .44, .14), .05), roundbox(P, (.12, -.02, -.05), (.1, .2, .16), .05), roundbox(P, (.02, -.62, -.05), (.7, .16, .42), .1)], .06)
          + .007*np.sin(P[..., 1]*22), (-.85, -.85, -.6), (.85, .7, .5), red, .02)
    m.lathe([(.01, -.1), (.92, -.1), (.97, 0), (.86, .08), (.01, .16)], SAND, (0, -.78, 0), scale=(1, 1, .7), bevel=.02, smooth=60)
    cactus(m, .62, -.74, .42, .82); cactus(m, -.64, -.74, .45, .46)

@emoji("🏞")
def park(c):
    m, win = card(c, "#58B8F2", "#A8E0FA", "#DDF4FC")
    m.ball(.44, .46, -.03, .15, "sun")
    relief(m, win, poly((-.9, -.4), (-.9, .3), (-.62, .5), (-.36, .22), (-.1, .56), (.24, .02), (.5, .2), (.9, -.1), (.9, -.4), r=.02), TILE, .4)
    relief(m, win, poly((-.24, .4), (-.1, .56), (.04, .34), (-.05, .28), (-.1, .34), (-.17, .3), r=.012), "white", .8, .06)
    trees = union(*[poly((x-.13, -.4), (x+.13, -.4), (x, .02+.08*(i % 2)), r=.015) for i, x in enumerate(np.arange(-.76, .8, .19))])
    relief(m, win, trees, PINE, 1.2)
    relief(m, win, rbox(-1, -1, 1, -.32, .02), GRASS, 1.8)
    relief(m, win, blob((.2, -.32), (.34, -.32), (.1, -.44), (.42, -.58), (.5, -.9), (-.5, -.9), (-.26, -.62), (-.06, -.44)), SEA, 2.4, .06)

# ---------------------------------------------------------------- materials and structures

@emoji("🧱")
def bricks(c):
    m = Model(c, 0, -.02, 0, view(24, -30), .95)
    m.box(-.0, -.42, 0, 1.6, .52, .78, BRICK, .05)
    b = Model(c, -.02, .36, 0, view(24, -30, 16), .95)
    b.box(0, 0, 0, 1.6, .52, .78, BRICK, .05)
    for x in (-.46, 0, .46): b.lathe([(.01, 0), (.13, 0), (.13, .012), (.01, .012)], tint("#8E3524"), (x, .255, 0), n=32)

@emoji("🪨")
def rock(c):
    m = Model(c, 0, 0, 0, (10, 0, 0))
    def f(P):
        q = P-np.array((0, -.1, 0))
        d = ellipsoid(q, (0, 0, 0), (1.0, .92, .8))
        for n, h in (((-.6, .7, .4), .66), ((.55, .75, .35), .62), ((-.8, .1, .6), .74), ((.35, .1, .93), .66), ((-.15, .5, .85), .66), ((.92, .1, .4), .76), ((0, 1, .1), .74), ((.0, -1, 0), .66), ((-.3, -.4, .87), .7), ((.6, -.5, .6), .8)):
            n = np.array(n)/np.linalg.norm(n); d = smax(d, q@n-h, .05)
        return d + .008*np.sin(P[..., 0]*13+P[..., 1]*7)*np.sin(P[..., 1]*11+1)
    solid(m, f, (-1, -.95, -.9), (1, .85, .9), tint("#8E92AC", "#535878", "#D4D8EA"), .022)

def log(m, x, y, z, r, L):
    m.lathe([(r*.98, -L/2), (r, -L/2+.04), (r, L/2-.04), (r*.98, L/2)], BARK, (x, y, z), (90, 0, 0), bevel=0, n=40)
    m.lathe([(.01, 0), (r*.88, 0), (r*.88, .03), (.01, .03)], tint("#EFC588", "#C08848", "#FFE8C0"), (x, y, z+L/2-.005), (90, 0, 0), bevel=.01)
    for k in (.62, .36): m.ring(x, y, z+L/2+.024, r*k, .014, tint("#C98E50"), (90, 0, 0))
    for a in (20, 75, 130, 190): m.tube([(x+r*math.cos(math.radians(a)), y+r*math.sin(math.radians(a)), z-L*.4), (x+r*math.cos(math.radians(a+6)), y+r*math.sin(math.radians(a+6)), z+L*.4)], .018, BARK)

@emoji("🪵")
def wood(c):
    m = Model(c, .02, .02, 0, view(18, -38), .92)
    log(m, -.44, -.42, 0, .4, 1.3); log(m, .44, -.42, 0, .4, 1.3); log(m, .0, .3, 0, .4, 1.3)
    m.tube([(.3, .5, .1), (.56, .78, .16)], [.11, .09], BARK); m.ball(.58, .8, .16, (.075, .075, .075), tint("#EFC588", "#C08848", "#FFE8C0"))

@emoji("🛖")
def hut(c):
    m = Model(c, 0, -.02, 0, (10, 0, 0), .98)
    m.lathe([(.6, -.86), (.62, -.1)], tint("#E8B878"), bevel=.02)
    straw = tint("#C89A50", "#8A5C28", "#F4D48C")
    n = 72
    for r0, r1, y0, y1 in ((.94, .6, -.22, .24), (.7, .34, .12, .56), (.44, .03, .46, .92)):
        a = np.linspace(0, 2*math.pi, n, endpoint=False); w = lambda k: 1+.03*np.cos(18*a)*k
        P = [np.c_[r*w(k)*np.sin(a), np.full(n, y)-.03*np.cos(18*a)*k, r*w(k)*np.cos(a)] for r, y, k in ((.05, y0+.04, 0), (r0*.96, y0, 1), (r0, y0+.03, 1), (r0*.96, y0+.09, .7), ((r0+r1)/2+.03, (y0+y1)/2+.05, .4), (r1, y1, 0), (.01, y1+.01, 0))]
        surface(m, P, straw, closed=True)
    m.slab(rbox(-.2, -.86, .2, -.2, .03), .06, BARK, z=.6, bevel=.02); m.slab(rbox(-.15, -.86, .15, -.2, .02), .06, WOOD, z=.625, bevel=.02)
    for q in (-1, 1): m.slab(rbox(q*.42-.09, -.56, q*.42+.09, -.38, .03), .06, tint("#7A4A2C"), z=.47, bevel=.02, rot=(0, 0, 0))

@emoji("🏗")
def crane(c):
    m = Model(c, 0, 0, 0, view(4, 16), .97)
    k, w = "sun", .13
    def truss(a, b, side, n, r=.028):
        a, b, side = map(np.array, (a, b, side)); d = (b-a)/n
        for q in (-1, 1): m.tube([tuple(a+side*q), tuple(b+side*q)], r, k)
        for i in range(n): m.tube([tuple(a+d*i+side*(1 if i % 2 else -1)), tuple(a+d*(i+1)-side*(1 if i % 2 else -1))], r*.75, k)
    for z in (-w, w): truss((-.52, -.94, z), (-.52, .5, z), (w, 0, 0), 7); truss((-.96, .52, z), (.96, .52, z), (0, .085, 0), 11)
    m.box(-.52, .66, 0, .34, .3, .36, "orange", .04); m.box(-.42, .68, .17, .16, .16, .05, PANE, .015)
    m.tube([(-.52, .78, 0), (-.52, .94, 0)], .04, k); m.tube([(-.52, .93, 0), (.8, .6, 0)], .016, SLATE); m.tube([(-.52, .93, 0), (-.92, .6, 0)], .016, SLATE)
    m.box(-.86, .38, 0, .2, .26, .36, GREY, .03); m.box(-.52, -.92, 0, .6, .12, .5, SLATE, .03)
    m.box(.52, .4, 0, .2, .08, .3, SLATE, .02); m.tube([(.52, .4, 0), (.52, -.12, 0)], .018, SLATE)
    m.ring(.52, -.17, 0, .055, .022, SLATE, (90, 0, 0))
    for q in (-1, 1): m.tube([(.52, -.22, 0), (.52+q*.3, -.46, 0)], .014, SLATE)
    for y, h, d in ((-.48, .05, .26), (-.68, .05, .26), (-.58, .2, .06)): m.box(.52, y, 0, .86, h, d, "red", .015)

@emoji("🏛")
def classical(c):
    m = Model(c, 0, -.02, 0, view(9, -18), .9)
    for i in range(3): m.box(0, -.86+.09*i, 0, 1.9-.12*i, .1, 1.0-.12*i, MARBLE, .015)
    m.box(0, -.16, -.1, 1.36, 1.0, .5, tint("#8C7C86"), .02)
    for x in (-.66, -.22, .22, .66): column(m, x, -.62, .3, .28, .115, MARBLE)
    m.box(0, .38, 0, 1.68, .18, .84, MARBLE, .02)
    pediment(m, 0, .48, 0, 1.84, .44, .92, MARBLE, tint("#C8BEAE"))

@emoji("🏟")
def stadium(c):
    m = Model(c, 0, -.08, 0, (38, 0, 0), .97)
    sc = (1, 1, .84)
    m.lathe([(.01, -.42), (.8, -.42), (.92, .08), (.95, .1), (.95, .18), (.92, .2), (.89, .1), (.52, -.24), (.01, -.24)], [STONE, "red"], scale=sc, bevel=.012, smooth=40, n=96)
    for r0, y0, r1, y1, k in ((.9, .19, .73, .03, "red"), (.71, .02, .54, -.15, DEEP)):
        hoop(m, [(r0, y0), (r1, y1), (r1, y1-.05), (r0, y0-.05)], k, sc)
    m.lathe([(.01, 0), (.56, 0), (.56, .02), (.01, .02)], GRASS, (0, -.2, 0), scale=sc, bevel=0)
    f = [rbox(-.36, -.2, .36, .2, .01).difference(rbox(-.335, -.175, .335, .175, .01)), rbox(-.012, -.2, .012, .2, 0), ell(0, 0, .09).difference(ell(0, 0, .066))]
    m.slab(union(*f), .015, "white", loc=(0, -.17, 0), rot=(-90, 0, 0), bevel=.004)
    for i in range(9):
        a = math.radians(-64+16*i)
        x, z = .86*math.sin(a), .72*math.cos(a)
        m.slab(union(rbox(-.05, -.16, .05, .03, .005), ell(0, .03, .05)), .05, SLATE, loc=(x, -.2, z), rot=(8, math.degrees(a), 0), bevel=.012)
    for i in range(6):
        a = math.radians(-75+30*i); p = Model(c, .92*.97*math.sin(a), .1+.42*math.cos(a), -.3+.0*i, (0, 0, 0), .72); pennant(p, 0, 0, 0, .9, ("sun", "blue")[i % 2])

# ---------------------------------------------------------------- houses

@emoji("🏠")
def house(c):
    m = Model(c, 0, .0, 0, TOWN, .9); f = cottage(m, 0, -.86, 0, 1.12)
    bush(m, .8, -.76, f+.0, .15); bush(m, -.82, -.78, f+.0, .13)

@emoji("🏡")
def garden_house(c):
    t = Model(c, -.36, 0, -.8, (8, 0, 0)); tree(t, 0, -.88, 0, 1.06)
    m = Model(c, .22, -.04, 0, TOWN, .92); f = cottage(m, 0, -.86, 0, .9)
    bush(m, .62, -.78, f+.05, .16); bush(m, -.76, -.8, f+.1, .13)

@emoji("🏘")
def houses(c):
    for x, y, z, s, w, r in ((-.36, .3, -1.6, .5, tint("#F4B0B8"), "purple"), (.44, .12, -.9, .62, tint("#A8CCF4"), DEEP), (-.3, -.24, 0, .78, WALL, "red")):
        m = Model(c, x, y, z, TOWN, 1); cottage(m, 0, -.82*s, 0, s, w, r)
    g = Model(c, 0, 0, 0, (0, 0, 0)); bush(g, .5, -.72, .5, .17); bush(g, .82, -.62, .3, .13)

@emoji("🏚")
def derelict(c):
    m = Model(c, 0, -.02, 0, TOWN, .91)
    w = tint("#C8B8A0", "#806C60", "#ECE0CC")
    f = gable(m, 0, -.82, 0, 1.56, .9, 1.1, .64, w, tint("#7A5A6C"), .11, .11)
    chimney(m, -.47, .32, -.05, .3, BRICK, .24)
    m.slab(poly((.2, .3), (.34, .46), (.56, .22), (.42, .1), r=.01), .06, CHARCOAL, z=f+.0, bevel=.01)
    m.box(-.36, -.47, f, .44, .72, .05, BARK, .012); m.box(-.36, -.48, f+.01, .36, .66, .05, CHARCOAL, .01)
    m.box(.34, -.34, f, .56, .5, .05, BARK, .012); m.box(.34, -.34, f+.01, .47, .41, .05, CHARCOAL, .01)
    for x, y, L, a in ((-.36, -.3, .66, 14), (-.36, -.56, .64, -12), (.34, -.24, .74, -13), (.34, -.42, .72, 11)): m.box(x, y, f+.06, L, .1, .05, WOOD, .012, (0, 0, a))
    m.slab(stroke([(-.1, .42), (-.02, .24), (-.12, .12), (-.02, -.04)], .035), .02, CHARCOAL, z=f+.005, bevel=.005)
    for x, h in ((-.72, .16), (-.64, .22), (.7, .2), (.78, .13), (.62, .14)): m.tube([(x, -.84, f+.12), (x+.03, -.84+h, f+.14)], [.025, .006], GRASS)

# ---------------------------------------------------------------- town buildings

def tower(c, wall, cap, w=.62, wings=.0, y=-.02, s=.94):
    return Model(c, 0, y, 0, TOWN, s)

def winged(c, wall, roof, mid=.56, mid_top=.74, wing_top=.42, d=.7, pane=PANE, awning=SLATE, rows=3, gab=0, s=.91, door_w=.4, pitched=False):
    """Civic building: tall centre with a sign space, window wings either side, glass doors. Returns (model, front z)."""
    m = Model(c, 0, -.02, 0, TOWN, s)
    f = block(m, -.92, .92, -.86, wing_top, d, wall, roof)
    for q in (-1, 1): windows(m, *sorted((q*mid, q*.9)), -.8, wing_top-.06, f, 2 if .9-mid > .3 else 1, rows, pane, .6, .62)
    windows_side(m, .92, -.8, wing_top-.06, d, 2, rows, pane)
    g = block(m, -mid, mid, -.86, mid_top, d+.2, wall, None if gab else roof)
    if gab: gable(m, 0, mid_top-.14, 0, 2*mid, .12, d+.2, gab, wall, roof, .07, .09)
    glass_doors(m, 0, -.86, g, door_w, .36, SLATE, awning)
    m.box(0, -.9, g-.35, 1.9, .08, 1.0, STONE, .02)
    return m, g

def windows_side(m, x, y0, y1, d, nz, ny, mat=PANE):
    dz, dy = d/nz, (y1-y0)/ny
    for i in range(nz):
        for j in range(ny): m.box(x, y0+(j+.5)*dy, -d/2+(i+.5)*dz, .035, dy*.62, dz*.6, mat, .008)

@emoji("🏢")
def office(c):
    m = Model(c, 0, -.02, 0, TOWN, .91)
    f = block(m, -.72, .72, -.88, .84, .9, tint("#A9B6D8", "#6272A4", "#E0E8FA"), SLATE)
    windows(m, -.66, .66, -.4, .8, f, 5, 5, PANE, .66, .64); windows_side(m, .72, -.8, .8, .9, 3, 7)
    windows(m, -.66, -.26, -.84, -.42, f, 1, 1, PANE, .7, .6); windows(m, .26, .66, -.84, -.42, f, 1, 1, PANE, .7, .6)
    glass_doors(m, 0, -.88, f+.0, .44, .34, SLATE, SLATE)
    m.box(-.3, .94, -.1, .4, .16, .3, GREY, .02); m.box(0, -.91, .1, 1.7, .06, 1.2, STONE, .02)

@emoji("🏣")
def japanese_post(c):
    m, f = winged(c, WALL, "orange", .5, .62, .3, gab=.3)
    m.slab(union(rbox(-.28, .4, .28, .5, .01), rbox(-.28, .22, .28, .32, .01), rbox(-.05, -.12, .05, .3, .01)), .07, "red", z=f+.03, bevel=.02)

@emoji("🏤")
def post_office(c):
    m, f = winged(c, WALL, tint("#B4583C"), .54, .8, .4)
    m.lathe([(.01, 0), (.42, 0), (.42, .05), (.01, .05)], "red", (0, .27, f), (90, 0, 0), bevel=.02)
    z = f+.1
    m.tube([(.05+.17*math.cos(t), .29+.17*math.sin(t), z) for t in np.linspace(0, 2*math.pi, 40, endpoint=False)], .045, "sun", True)
    m.tube([(.03, .46, z), (.3, .42, z)], .035, "sun")
    m.lathe([(.045, 0), (.05, .12), (.075, .2), (.15, .27), (.13, .28), (.01, .22)], "sun", (.05, .12, z), (0, 0, 97), bevel=.008, smooth=60)

@emoji("🏥")
def hospital(c):
    m, f = winged(c, "white", tint("#9CC4E8"), .5, .8, .42)
    m.slab(union(rbox(-.12, -.12, .12, .58, .02), rbox(-.35, .11, .35, .35, .02)), .08, "red", z=f+.03, bevel=.025)

@emoji("🏦")
def bank(c):
    m = Model(c, 0, -.02, 0, view(9, -18), .9)
    B = tint("#A9BCDC", "#6478A8", "#E4EEFC")
    for i in range(2): m.box(0, -.86+.09*i, 0, 1.9-.12*i, .1, 1.0-.12*i, STONE, .015)
    m.box(0, -.2, -.1, 1.5, 1.1, .5, B, .02)
    for x in (-.68, -.42, .42, .68): column(m, x, -.72, .22, .28, .095, "white")
    door(m, 0, -.72, .17, .36, .56, PANE, "gold", False)
    m.box(0, .3, 0, 1.68, .18, .84, B, .02); pediment(m, 0, .4, 0, 1.84, .46, .92, B)
    m.lathe([(.01, 0), (.4, 0), (.4, .08), (.01, .08)], "gold", (0, .3, .46), (90, 0, 0), bevel=.03); m.lathe([(.32, .08), (.335, .1), (.35, .08)], "orange", (0, .3, .46), (90, 0, 0), bevel=0)
    m.slab(text("$", 0, .3, .48), .05, tint("#A8641C"), z=.555, bevel=.015)

def hotel(c, wall, roof, sign):
    m, f = winged(c, wall, roof, .52, .8, .42, awning=roof)
    m.slab(union(ell(0, .82, .3).intersection(rbox(-1, .8, 1, 2, .001))), .5, roof, z=f-.3, bevel=.03)
    sign(m, f)

@emoji("🏨")
def hotel_(c):
    hotel(c, WALL, "orange", lambda m, f: m.slab(text("H", 0, .24, .62, .56), .09, "red", z=f+.03, bevel=.025))

@emoji("🏩")
def love_hotel(c):
    def s(m, f):
        m.slab(heart(0, .2, .38), .1, "red", z=f+.03, bevel=.04); m.slab(text("H", 0, .24, .28), .04, "white", z=f+.1, bevel=.012)
    hotel(c, tint("#FBC8D8", "#D0789C", "#FFF0F4"), "pink", s)

@emoji("🏪")
def convenience(c):
    m = Model(c, 0, -.06, 0, TOWN, .91)
    f = block(m, -.92, .92, -.86, .12, .8, "white", None)
    for y, k in ((.02, "green"), (.12, "orange"), (.22, "red")): m.box(0, y, 0, 1.92, .1, .9, k, .02)
    windows(m, -.9, -.24, -.84, -.06, f, 1, 1, PANE, .86, .78); windows(m, .24, .9, -.84, -.06, f, 1, 1, PANE, .86, .78)
    glass_doors(m, 0, -.86, f+.01, .4, .62, SLATE)
    m.box(-.57, -.6, f+.03, .5, .1, .04, "sun", .01); m.box(.57, -.6, f+.03, .5, .1, .04, "pink", .01)
    m.box(0, -.9, .06, 1.88, .08, 1.02, STONE, .02)
    m.lathe([(.01, -.07), (.44, -.07), (.47, 0), (.44, .07), (.01, .07)], "green", (0, .5, .42), (90, 0, 0), bevel=.02); m.lathe([(.01, .07), (.37, .07), (.37, .09), (.01, .09)], "white", (0, .5, .42), (90, 0, 0), bevel=.01)
    m.slab(text("24", 0, .5, .36), .04, DEEP, z=.52, bevel=.012)

@emoji("🏫")
def school(c):
    m, f = winged(c, WALL, "red", .46, .52, .24, gab=.34)
    d = Model(c, 0, 0, 0, TOWN, .91)
    m.lathe([(.01, 0), (.28, 0), (.28, .06), (.01, .06)], "gold", (0, .36, f), (90, 0, 0), bevel=.02)
    m.lathe([(.01, .05), (.225, .05), (.225, .075), (.01, .075)], "white", (0, .36, f), (90, 0, 0), bevel=.005)
    m.slab(affinity.translate(union(stroke([(0, 0), (-.15, .06)], .045), stroke([(0, 0), (.02, .17)], .035)), 0, .36), .03, NAVY, z=f+.09, bevel=.01)
    windows(m, -.4, .4, -.36, .0, f, 3, 1, PANE, .6, .6)

@emoji("🏬")
def department(c):
    m = Model(c, 0, -.04, 0, TOWN, .91)
    a = tint("#C2CCE6", "#7482B0", "#F0F4FF")
    f = block(m, -.92, .06, -.86, .34, .8, a, SLATE); g = block(m, .02, .92, -.86, .86, .9, a, SLATE)
    windows(m, -.88, .0, -.42, .3, f, 3, 2, PANE, .7, .66); windows(m, .06, .88, -.42, .82, g, 3, 4, PANE, .7, .66); windows_side(m, .92, -.42, .82, .9, 2, 4)
    glass_doors(m, -.45, -.86, f, .6, .32, SLATE, "red"); glass_doors(m, .47, -.86, g, .56, .32, SLATE, "red")
    for i, k in enumerate(("red", "white", "red", "white", "red")): m.box(-.45+(i-2)*.14, .64, .1, .14, .38, .1, k, .015)
    for x in (-.7, -.2): m.box(x, .4, .1, .05, .14, .05, SLATE, .01)
    m.box(0, -.9, .06, 1.88, .08, 1.02, STONE, .02)

@emoji("🏭")
def factory(c):
    m = Model(c, 0, -.04, 0, TOWN, .91)
    w = tint("#D8A878", "#94644C", "#F8DCB4")
    for x in (-.62, -.02, .58):
        for i in range(4): m.lathe([(.125-.008*i, 0), (.12-.008*i, .2)], "white" if i % 2 else "red", (x, .16+.2*i, -.2), bevel=.01, n=40)
    g = poly((-.92, -.86), (.92, -.86), (.92, .12), (.32, .5), (.32, .12), (-.28, .5), (-.28, .12), (-.88, .5), (-.92, .5), r=.01)
    m.slab(g, .8, w, bevel=.02)
    for i in range(3): m.box(-.58+.6*i+.02, .315, 0, .74, .05, .86, SLATE, .015, (0, 0, -32.5))
    windows(m, -.86, .3, -.36, -.06, .4, 4, 1, PANE, .66, .7)
    glass_doors(m, -.5, -.86, .4, .44, .34, SLATE, SLATE); m.box(.6, -.6, .41, .46, .5, .05, "red", .015)
    for i in range(4): m.box(.6, -.76+i*.11, .435, .46, .02, .03, tint("#B83020"), .004)
    m.box(0, -.9, .06, 1.88, .08, 1.02, STONE, .02)

@emoji("🏯")
def japanese_castle(c):
    m = Model(c, 0, 0, 0, view(10, -20), .95)
    m.lathe([(1.1, -.96), (.98, -.62), (.01, -.62)], ROCK, rot=(0, 45, 0), n=4, bevel=.03)
    for y, w, h, rw, rh in ((-.62, 1.16, .34, 1.62, .34), (-.1, .84, .28, 1.24, .32), (.36, .54, .24, .88, .36)):
        m.box(0, y+h/2, 0, w, h, w, "white", .015); n = 3 if w > .7 else 2
        for i in range(n): m.box((i-(n-1)/2)*w/n, y+h*.42, w/2, .09, .15, .04, NAVY, .008); m.box(w/2, y+h*.42, (i-(n-1)/2)*w/n, .04, .15, .09, NAVY, .008)
        pagoda_roof(m, 0, y+h-.04, 0, rw, rh, TILE, .48)
    m.slab(poly((-.3, .06), (.3, .06), (0, .3), r=.01), .2, TILE, z=.5, bevel=.03, loc=(0, -.34, .12)); m.slab(poly((-.17, .09), (.17, .09), (0, .23), r=.01), .03, "white", loc=(0, -.34, .73), bevel=.01)
    for q in (-1, 1): m.tube([(q*.2, .86, 0), (q*.27, .92, 0), (q*.25, 1.0, 0)], [.05, .04, .015], "gold")
    m.box(0, .87, 0, .5, .07, .1, TILE, .02)

def crenels(m, x0, x1, y, z, d, n, mat, h=.1):
    for i in range(n): m.box(x0+(i+.5)*(x1-x0)/n, y+h/2, z, (x1-x0)/n*.58, h, d, mat, .015)

@emoji("🏰")
def castle(c):
    m = Model(c, 0, -.06, 0, (8, 0, 0), .96)
    S = tint("#C6CCE2", "#7E88B0", "#F6F8FF")
    m.box(0, -.02, -.4, .7, 1.2, .5, S, .02); m.lathe([(.24, .4), (.24, .62), (.29, .64), (.29, .72), (.01, .72)], S, (0, 0, -.35), bevel=.01); crenels(m, -.36, .36, .56, -.16, .08, 4, S)
    m.lathe([(.31, .7), (.16, .96), (.012, 1.12)], "red", (0, 0, -.35), bevel=.005, smooth=60)
    m.slab(union(rbox(-.05, .28, .05, .4, .01), ell(0, .4, .05)), .05, NAVY, z=-.13, bevel=.015)
    m.box(0, -.52, 0, 1.3, .7, .4, S, .02); crenels(m, -.5, .5, -.18, .12, .12, 5, S, .12)
    door(m, 0, -.87, .2, .4, .52, WOOD, GREY, arch=True)
    for i in (-1, 0, 1): m.box(i*.11, -.68, .245, .02, .36, .03, BARK, .005)
    for q in (-1, 1):
        m.lathe([(.26, -.88), (.23, -.7), (.23, .2), (.29, .26), (.29, .4), (.01, .4)], S, (q*.66, 0, .1), bevel=.012)
        for i in range(10): m.box(q*.66+.25*math.sin(i*math.pi/5), .44, .1+.25*math.cos(i*math.pi/5), .1, .1, .08, S, .012, (0, i*36, 0))
        m.lathe([(.27, .44), (.14, .7), (.012, .86)], "red", (q*.66, 0, .1), bevel=.005, smooth=60); pennant(m, q*.66, .84, .1, .5, "sun")
        for y in (.02, -.45): m.slab(union(rbox(q*.66-.045, y-.08, q*.66+.045, y+.05, .01), ell(q*.66, y+.05, .045)), .05, NAVY, z=.325, bevel=.015)

def cross(m, x, y, z, s, mat):
    m.box(x, y+.25*s, z, .1*s, .5*s, .1*s, mat, .015); m.box(x, y+.32*s, z, .34*s, .1*s, .1*s, mat, .015)

def church(c, wall, roof, crs, emblem, pane):
    m = Model(c, 0, -.1, 0, TOWN, .91)
    f = block(m, -.9, .9, -.8, -.12, .7, wall, None)
    m.slab(poly((-.45, -.14), (.45, -.14), (.36, .16), (-.36, .16), r=.01), 2.0, roof, rot=(0, 90, 0), bevel=.02)
    g = gable(m, 0, -.8, .05, 1.04, .96, .95, .42, wall, roof, .08, .1)
    for x in (-.74, .74): window(m, x, -.52, f, .15, .32, crs, pane, False, True)
    for z in (-.18, .16): m.box(.91, -.48, z, .04, .4, .13, pane, .01)
    door(m, 0, -.8, g, .4, .52, WOOD, "white", False, True); m.box(0, -.56, g+.04, .02, .44, .03, BARK, .004)
    m.box(0, -.84, .1, 1.88, .08, 1.1, STONE, .02); m.box(0, -.78, g+.12, .6, .07, .24, STONE, .015)
    cross(m, 0, .6, .3, .84, crs); emblem(m, g)

@emoji("⛪")
def church_(c):
    def rose(m, g):
        m.lathe([(.01, 0), (.2, 0), (.2, .05), (.01, .05)], "gold", (0, .1, g-.01), (90, 0, 0), bevel=.015)
        for i in range(6): m.lathe([(.01, .05), (.055, .05), (.055, .07), (.01, .07)], (PANE, "red", "sun")[i % 3], (.11*math.cos(i*math.pi/3), .1+.11*math.sin(i*math.pi/3), g-.01), (90, 0, 0), bevel=.005, n=24)
        m.ball(0, .1, g+.05, .045, "purple")
    church(c, "white", tint("#B4583C"), "gold", rose, "purple")

@emoji("💒")
def wedding(c):
    church(c, tint("#FFE2EA", "#D898B4", "#FFFFFF"), "pink", "white", lambda m, g: m.slab(heart(0, .1, .27), .09, "red", z=g+.02, bevel=.035), PANE)
    for x, y, s in ((-.7, .6, .13), (.66, .66, .16), (.86, .34, .1)):
        h = Model(c, x, y, .4, (0, 14, 10 if x > 0 else -10)); h.slab(heart(0, 0, s), .08, "pink", bevel=.03)

@emoji("🗼")
def tokyo_tower(c):
    m = Model(c, 0, -.04, 0, view(6, 24), .97)
    prof = lambda y: np.interp(y, [-.9, -.5, 0, .4, .62], [.52, .33, .17, .095, .06])
    ys = np.linspace(-.9, .62, 14)
    def seg(a, b, k, r):
        m.tube([a, b], r, k)
    for i, (a, b) in enumerate(zip(ys, ys[1:])):
        k = "red" if b < .1 or i % 2 else "white"
        p = [(q*prof(a), a, w*prof(a)) for q, w in ((1, 1), (1, -1), (-1, -1), (-1, 1))]; t = [(q*prof(b), b, w*prof(b)) for q, w in ((1, 1), (1, -1), (-1, -1), (-1, 1))]
        for j in range(4):
            seg(p[j], t[j], k, .045); n = (j+1) % 4
            if i > 1: seg(p[j], t[n], k, .026); seg(p[n], t[j], k, .026)
            if i % 2 == 0 and i > 1: seg(p[j], p[n], k, .032)
    for j, (a, w) in enumerate(((0, 1), (90, 1), (180, 1), (270, 1))):
        t = np.linspace(0, math.pi, 14); e = [(.34*math.cos(u), -.86+.42*math.sin(u), .44-.12*math.sin(u)) for u in t]; q = math.radians(a)
        m.tube([(x*math.cos(q)+z*math.sin(q), y, -x*math.sin(q)+z*math.cos(q)) for x, y, z in e], .036, "red")
    m.box(0, -.12, 0, .56, .16, .56, "white", .03); m.box(0, -.11, 0, .57, .06, .57, NAVY, .01); m.box(0, .36, 0, .3, .1, .3, "white", .025)
    m.tube([(0, .6, 0), (0, .8, 0)], .04, "white"); m.tube([(0, .78, 0), (0, .97, 0)], .025, "red")

@emoji("🗽")
def liberty(c):
    m = Model(c, .06, -.04, 0, view(4, 14), .97)
    C = COPPER
    cap3 = sculpt.capsule3
    def f(P):
        body = smin(ellipsoid(P, (.08, -.62, 0), (.42, .62, .3)), cap3(P, (-.12, -.16, 0), (.28, -.18, 0), .17), .1)
        folds = .018*np.sin(P[..., 0]*30 + P[..., 1]*9)*np.clip((-.1-P[..., 1])/.2, 0, 1)
        arm = smin(cap3(P, (-.2, -.1, .02), (-.42, .2, .02), .15, .12), cap3(P, (-.42, .2, .02), (-.42, .5, .02), .095, .07), .05)
        d = smin(smin(body+folds, arm, .06), cap3(P, (.08, .0, 0), (.08, .12, .02), .1), .06)
        arm2 = smin(cap3(P, (.34, -.2, .04), (.52, -.5, .16), .12), cap3(P, (.52, -.5, .16), (.3, -.56, .32), .09), .05)
        return smax(smin(d, arm2, .05), -.96-P[..., 1], .03)
    solid(m, f, (-.7, -1.0, -.45), (.75, .7, .55), C, .02)
    solid(m, lambda P: smin(smin(ellipsoid(P, (.08, .26, .04), (.165, .21, .18)), ellipsoid(P, (.08, .3, -.06), (.2, .2, .18)), .03), ellipsoid(P, (.07, .24, .22), (.03, .05, .04)), .03), (-.2, 0, -.35), (.4, .55, .35), C, .016)
    m.tube([(.08+.2*math.cos(t), .37+.02*math.sin(t), .02+.2*math.sin(t)) for t in np.linspace(0, 2*math.pi, 40, endpoint=False)], .035, C, True)
    for i in range(7):
        a = math.radians(170-26.7*i)
        m.tube([(.08+.17*math.cos(a), .4+.12*math.sin(a), 0), (.08+.42*math.cos(a), .42+.38*math.sin(a), 0)], [.036, .01], C)
    m.lathe([(.05, .44), (.06, .56), (.13, .62), (.13, .66), (.01, .66)], C, (-.42, 0, .02), bevel=.01, smooth=60)
    for r, h, k in ((.1, .3, "orange"), (.065, .2, "sun")): m.lathe(np.maximum(spline([(.02, .64), (r, .7), (r*.7, .64+h*.6), (.004, .64+h)]), [.003, -9]), k, (-.42, 0, .02 if k == "orange" else .07), bevel=0, smooth=180)
    m.box(.36, -.36, .34, .24, .36, .07, C, .02, (0, -10, -14))

# ---------------------------------------------------------------- religious places

def crescent(m, x, y, z, s, mat="gold"):
    m.slab(affinity.translate(affinity.rotate(ell(0, 0, .5*s).difference(ell(.2*s, .08*s, .42*s)), 60, origin=(0, 0)), x, y), .05, mat, z=z, bevel=.015)

def onion(m, x, y, z, r, h, mat):
    p = spline([(.86, 0), (1.0, .28), (.93, .55), (.55, .82), (.16, .98), (.02, 1.12)])
    m.lathe([(max(a*r, .004), y+b*h) for a, b in p], mat, (x, 0, z), bevel=0, smooth=180)

@emoji("🕌")
def mosque(c):
    m = Model(c, 0, -.06, 0, view(8, -14), .95)
    W = tint("#FBEBCB", "#D0A878", "#FFFFFF")
    f = block(m, -.6, .92, -.86, -.12, .9, W, "gold", h=.1)
    m.lathe([(.56, -.06), (.56, .08), (.01, .08)], W, (.16, 0, 0), bevel=.015); onion(m, .16, .06, 0, .62, .72, TEALISH)
    m.tube([(.16, .82, 0), (.16, .92, 0)], .022, "gold"); crescent(m, .16, 1.0, 0, .2)
    for x, w in ((-.32, .24), (.16, .36), (.64, .24)): door(m, x, -.86, f, w, .5 if w < .3 else .62, NAVY, "gold", arch=True)
    m.box(.1, -.9, .06, 1.86, .08, 1.02, STONE, .02)
    m.lathe([(.16, -.88), (.12, .3), (.2, .36), (.2, .42), (.12, .44), (.11, .64), (.01, .64)], W, (-.78, 0, .1), bevel=.01); m.lathe([(.15, .62), (.09, .8), (.01, .98)], TEALISH, (-.78, 0, .1), bevel=.005, smooth=70)
    m.ball(-.78, .98, .1, .03, "gold")

TEALISH = tint("#3FA8A0", "#1C6C74", "#98E4D4")

@emoji("🛕")
def hindu_temple(c):
    m = Model(c, 0, -.04, 0, view(9, -20), .96)
    O = tint("#F2985A", "#B4552E", "#FFD0A0")
    for i in range(2): m.box(0, -.88+i*.1, 0, 1.8-i*.2, .11, 1.3-i*.16, O, .015)
    m.box(0, -.48, 0, 1.3, .56, .9, O, .02); m.box(0, -.18, 0, 1.44, .09, 1.02, "gold", .02)
    n = 7
    for i in range(n):
        t = i/n; w = 1.12*(1-t**1.5*.78); y = -.12+.125*i
        m.box(0, y+.05, 0, w, .115, w*.86, O, .03)
        for q in (-1, 0, 1): m.box(q*w*.32, y+.05, w*.43, w*.13, .09, .07, "gold" if q == 0 else O, .012)
    m.lathe([(.18, .74), (.2, .79), (.12, .84), (.01, .92)], "gold", bevel=.01, smooth=60); pennant(m, 0, .86, 0, .55, "red")
    for q in (-1, 1): m.lathe([(.16, -.14), (.18, -.02), (.12, .14), (.01, .24)], O, (q*.56, 0, .3), bevel=.01, smooth=60); m.ball(q*.56, .24, .3, .035, "gold")
    door(m, 0, -.74, .45, .34, .5, tint("#7A3420"), "gold", arch=True)
    for q in (-1, 1): column(m, q*.34, -.74, -.2, .48, .055, "gold"); m.box(q*.55, -.46, .45, .14, .2, .04, tint("#7A3420"), .01)

@emoji("🕍")
def synagogue(c):
    m = Model(c, 0, -.04, 0, TOWN, .91)
    W = tint("#F6DDB0", "#BE8C58", "#FFF4DC")
    g = gable(m, 0, -.84, 0, 1.12, 1.1, .9, .4, W, DEEP, .06, .09)
    for q in (-1, 1):
        f = block(m, *sorted((q*.52, q*.9)), -.84, .36, .8, W, None); m.box(q*.71, .4, 0, .46, .08, .86, W, .02)
        onion(m, q*.71, .42, .0, .19, .36, DEEP); window(m, q*.72, -.44, f, .14, .3, "white", PANE, False, True); window(m, q*.72, .1, f, .12, .16, "white", PANE, False, True)
    m.box(.91, -.4, .0, .04, .4, .2, PANE, .01)
    m.lathe([(.01, 0), (.3, 0), (.3, .05), (.01, .05)], DEEP, (0, .22, g-.01), (90, 0, 0), bevel=.02)
    tr = lambda a: affinity.rotate(poly(*[(.23*math.cos(math.radians(90+120*i)), .23*math.sin(math.radians(90+120*i))) for i in range(3)]), a, origin=(0, 0))
    s = union(*[tr(a).difference(tr(a).buffer(-.042)) for a in (0, 180)])
    m.slab(affinity.translate(s, 0, .22), .05, "gold", z=g+.05, bevel=.012)
    door(m, 0, -.84, g, .4, .62, WOOD, "white", False, True); m.box(0, -.88, .06, 1.88, .08, 1.04, STONE, .02)

@emoji("⛩")
def torii(c):
    m = Model(c, 0, 0, 0, view(4, -16), .95)
    for q in (-1, 1): m.lathe([(.115, -.7), (.1, .6)], "red", (q*.58, 0, 0), bevel=0); m.lathe([(.14, -.94), (.14, -.7), (.01, -.7)], CHARCOAL, (q*.58, 0, 0), bevel=.015)
    m.box(0, .28, 0, 1.72, .17, .14, "red", .025); m.box(0, .46, 0, .14, .22, .1, "red", .015)
    t = np.linspace(-1, 1, 30)
    m.slab(Polygon(np.r_[np.c_[t*.88, .56+.09*t**2], np.c_[t*.94, .74+.1*t**2][::-1]]), .2, "red", bevel=.025); m.slab(Polygon(np.r_[np.c_[t*.94, .73+.1*t**2], np.c_[t*1.0, .86+.12*t**2][::-1]]), .3, CHARCOAL, bevel=.04)

@emoji("🕋")
def kaaba(c):
    m = Model(c, 0, 0, 0, view(20, -38), .93)
    K = tint("#2C2C3C", "#12121C", "#64688C")
    m.box(0, .04, 0, 1.28, 1.36, 1.28, K, .035); m.box(0, -.68, 0, 1.4, .12, 1.4, STONE, .03)
    m.box(0, .38, 0, 1.3, .2, 1.3, "gold", .015)
    for q in np.arange(-.48, .5, .19): m.box(q, .38, .655, .1, .09, .02, K, .008, (0, 0, 45)); m.box(.655, .38, q, .02, .09, .1, K, .008, (45, 0, 0))
    m.box(.2, -.34, .64, .34, .54, .06, "gold", .02); m.box(.2, -.34, .655, .24, .44, .06, tint("#D8941C"), .015)

# ---------------------------------------------------------------- fountains, fairs

@emoji("⛲")
def fountain(c):
    m = Model(c, 0, 0, 0, (18, 0, 0), .97)
    S = MARBLE
    m.lathe([(.5, -.8), (.6, -.74), (.92, -.56), (.95, -.46), (.9, -.42), (.84, -.5), (.01, -.52)], S, bevel=.015, smooth=50); m.lathe([(.01, -.49), (.86, -.49), (.86, -.465), (.01, -.465)], "water", bevel=0)
    m.lathe([(.2, -.5), (.12, -.4), (.1, -.1), (.2, .0), (.48, .1), (.5, .17), (.45, .18), (.4, .12), (.01, .11)], S, bevel=.012, smooth=50); m.lathe([(.01, .12), (.43, .12), (.43, .145), (.01, .145)], "water", bevel=0)
    m.lathe([(.1, .1), (.06, .24), (.1, .3), (.01, .32)], S, bevel=.01, smooth=60)
    for i in range(8):
        a = i*math.pi/4+.39
        for R0, y0, h, R1, y1, r in ((.0, .3, .56, .34, .16, .035), (.42, .16, .14, .72, -.46, .03)):
            t = np.linspace(0, 1, 18); R_ = R0+(R1-R0)*t; Y = y0+(y1-y0)*t+4*h*t*(1-t)
            m.tube([(q*math.sin(a), y, q*math.cos(a)) for q, y in zip(R_, Y)], r, "water")
    m.tube([(0, .3, 0), (0, .9, 0)], [.05, .02], "water")

@emoji("♨")
def hot_springs(c):
    m = Model(c, 0, 0, 0, view(-6, 8))
    a = np.radians(np.linspace(150, 390, 60))
    bowl = [(.86*math.cos(t), -.38+.42*math.sin(t)) for t in a]
    m.tube([(x, y, 0) for x, y in bowl], list(np.interp(np.linspace(0, 1, 60), [0, .5, 1], [.05, .13, .05])), "red")
    for x, h in ((-.36, .8), (0, .9), (.36, .8)):
        p = spline([(x-.06, h), (x-.16, h-.3), (x+.06, h-.62), (x+.06, h-.86), (x-.04, h-1.08)])
        m.tube([(u, v, 0) for u, v in p], list(np.interp(np.linspace(0, 1, len(p)), [0, .45, 1], [.02, .1, .025])), "red")

def horse(P):
    """Side view of a galloping carousel horse facing left."""
    cap, e = sculpt.capsule3, ellipsoid
    d = melt([e(P, (.04, -.06, 0), (.44, .25, .23)), e(P, (.36, -.02, 0), (.25, .27, .22)), e(P, (-.28, .0, 0), (.24, .26, .2)),
              cap(P, (-.34, .1, 0), (-.5, .46, 0), .18, .13)], .1)
    head = melt([e(P, (-.55, .54, 0), (.17, .14, .11)), cap(P, (-.6, .5, 0), (-.82, .32, 0), .1, .075)], .05)
    d = smin(d, head, .05)
    for z in (-.05, .05): d = smin(d, cap(P, (-.44, .64, z), (-.42, .78, z*1.3), .045, .012), .02)
    for pts, z in ((((-.34, -.14), (-.58, -.26), (-.5, -.52)), .1), (((-.24, -.18), (-.36, -.44), (-.16, -.6)), -.1), (((.42, -.14), (.62, -.38), (.8, -.56)), .1), (((.34, -.18), (.42, -.46), (.62, -.66)), -.1)):
        (a, b, c) = pts
        d = smin(d, smin(cap(P, (*a, z), (*b, z), .12, .07), cap(P, (*b, z), (*c, z), .065, .05), .03), .06)
    return d

@emoji("🎠")
def carousel(c):
    m = Model(c, .02, -.02, 0, view(4, 16), .98)
    m.lathe([(.055, -.94), (.055, .94)], ["gold", "sun"], (.06, 0, 0), bevel=.01, n=60, band=lambda a, y: int((y*5+a) % 1 < .5)); m.ball(.06, .94, 0, .085, "gold"); m.ball(.06, -.93, 0, .08, "gold")
    solid(m, horse, (-1, -.85, -.35), (.95, .85, .35), "white", .018)
    for x, y, z in ((-.5, -.54, .1), (-.14, -.61, -.1), (.83, -.58, .1), (.65, -.69, -.1)): m.ball(x, y, z, (.075, .06, .065), WOOD)
    hair = "blond"
    p = spline([(-.44, .76), (-.3, .6), (-.24, .38), (-.12, .22)])
    m.tube([(a, b, 0) for a, b in p], list(np.interp(np.linspace(0, 1, len(p)), [0, .5, 1], [.06, .11, .05])), hair)
    q = spline([(.56, .1), (.76, .16), (.88, -.02), (.86, -.3), (.94, -.42)]); m.tube([(a, b, 0) for a, b in q], list(np.interp(np.linspace(0, 1, len(q)), [0, .45, 1], [.06, .12, .02])), hair)
    m.tube([(-.5, .72, .06), (-.6, .66, .1)], .045, hair)
    f = lambda P: smax(horse(P)-.03, sculpt.slab(blob((-.16, .3), (.26, .3), (.28, -.06), (.06, -.22), (-.14, -.06)), 2, .02)(P), .03)
    solid(m, f, (-.3, -.3, -.4), (.4, .35, .4), "red", .018)
    g = lambda P: smax(horse(P)-.05, sculpt.slab(blob((-.1, .32), (.2, .32), (.18, .06), (-.08, .06)), 2, .02)(P), .03)
    solid(m, g, (-.3, -.1, -.4), (.4, .4, .4), DEEP, .018)
    m.ring(-.7, .42, 0, .1, .02, "red", (0, 0, 40)); m.tube([(-.68, .42, .1), (-.4, .34, .16), (-.1, .24, .14)], .02, "red"); m.tube([(-.38, .02, .2), (-.42, -.1, .19), (-.44, -.18, .12)], .025, "red")
    m.ball(-.6, .56, .095, (.032, .04, .03), "dark")

@emoji("🛝")
def slide(c):
    m = Model(c, 0, -.02, 0, view(12, 28), .94)
    p = spline([(-.36, .62), (-.12, .62), (.12, .3), (.36, -.2), (.62, -.6), (.98, -.68)])
    t = len(p)
    d = np.gradient(p, axis=0); n = np.c_[-d[:, 1], d[:, 0]]/np.linalg.norm(d, axis=1)[:, None]
    sec = [(-.27, .18), (-.2, .18), (-.2, .02), (.2, .02), (.2, .18), (.27, .18), (.27, -.05), (-.27, -.05), (-.27, .18)]
    P = [[(p[i][0]+n[i][0]*h, p[i][1]+n[i][1]*h, z) for i in range(t)] for z, h in sec]
    fine = []
    for a, b in zip(P, P[1:]):
        for u in np.linspace(0, 1, 4)[:-1]: fine.append([tuple(np.array(x)*(1-u)+np.array(y)*u) for x, y in zip(a, b)])
    fine.append(P[-1]); surface(m, fine, "red")
    for z in (-.27, .27):
        m.tube([(p[i][0]+n[i][0]*.18, p[i][1]+n[i][1]*.18, z) for i in range(t)], .04, "red")
        m.tube([(-.36, .56, z), (-.74, -.9, z)], .05, "sun"); m.tube([(-.36, .5, z), (-.36, -.9, z)], .04, "blue")
        m.tube([(-.4, .5, z), (-.36, .92, z), (-.12, .92, z), (-.08, .7, z)], .04, "sun")
    for i in range(5): s = (i+.6)/5; m.tube([(-.74+.38*s, -.9+1.46*s, -.27), (-.74+.38*s, -.9+1.46*s, .27)], .04, "blue")
    m.box(-.24, .56, 0, .32, .08, .56, "blue", .02)

@emoji("🎡")
def ferris(c):
    m = Model(c, 0, .06, 0, (0, 14, 0), .95)
    for z in (-.12, .12): m.ring(0, 0, z, .74, .035, "steel", (90, 0, 0)); m.ring(0, 0, z, .42, .02, "steel", (90, 0, 0))
    for i in range(8):
        a = i*math.pi/4
        for z in (-.12, .12): m.tube([(0, 0, z), (.74*math.cos(a), .74*math.sin(a), z)], .022, "steel")
    for z in (-.24, .24):
        for q in (-1, 1): m.tube([(0, 0, z), (q*.5, -.98, z)], .055, "red")
        m.tube([(-.26, -.52, z), (.26, -.52, z)], .035, "red")
    m.box(0, -.98, 0, 1.3, .09, .7, "red", .03); m.lathe([(.01, -.3), (.12, -.3), (.12, .3), (.01, .3)], "sun", rot=(90, 0, 0), bevel=.03)
    for i in range(8):
        a = i*math.pi/4+math.pi/8*0; x, y = .74*math.cos(a), .74*math.sin(a); k = ("red", "sun", "blue", "purple")[i % 4]
        m.lathe([(.05, -.2), (.13, -.17), (.14, -.05), (.01, -.05)], k, (x, y, 0), bevel=.012, smooth=60); m.lathe([(.16, .04), (.02, .14)], k, (x, y, 0), bevel=.01, smooth=60)
        for q in (-1, 1): m.tube([(x+q*.1, y-.06, .05), (x+q*.1, y+.05, .05)], .014, "steel")

@emoji("🎢")
def coaster(c):
    m = Model(c, 0, 0, 0, view(10, 18), .95)
    p = spline([(-1.0, -.86), (-.6, -.62), (-.24, -.04), (.14, .5), (.5, .62), (.98, .16)])
    d = np.gradient(p, axis=0); n = np.c_[-d[:, 1], d[:, 0]]/np.linalg.norm(d, axis=1)[:, None]
    for z in (-.18, .18): m.tube([(a, b, z) for a, b in p], .045, "sun")
    m.tube([(a-u*.1, b-v*.1, 0) for (a, b), (u, v) in zip(p, n)], .05, "sun")
    for i in range(1, len(p), 4): a, b = p[i]; m.tube([(a, b, -.18), (a, b, .18)], .028, "sun")
    for i in range(16, len(p)-2, 11):
        a, b = p[i]
        for z in (-.18, .18): m.tube([(a, b-.08, z), (a, -.94, z)], .04, TEALISH)
        m.tube([(a, -.4+.3*(b-.2), -.18), (a, -.7, .18)], .025, TEALISH)
    for j, i in enumerate((24, 32, 40)):
        a, b = p[i]; u, v = n[i]; ang = math.degrees(math.atan2(d[i][1], d[i][0]))
        x, y = a+u*.14, b+v*.14
        m.box(x, y, 0, .3, .2, .36, "red", .05, (0, 0, ang)); m.box(x-u*.05, y-v*.05, 0, .31, .05, .37, "white", .015, (0, 0, ang))
        for z in (-.09, .09):
            hx, hy = a+u*.33, b+v*.33; m.ball(hx, hy, z, .08, "skin0"); m.ball(hx+.025, hy+.03, z, .075, ("hair", "blond", "hairdark")[j])

@emoji("💈")
def barber(c):
    m = Model(c, 0, 0, 0, (10, 0, 0), .98)
    m.lathe([(.32, y) for y in np.linspace(-.64, .64, 150)], ["white", "red", "white", DEEP], n=180, bevel=0, band=lambda a, y: int(((a - y*.8) % .5)*8))
    for s in (-1, 1):
        q = [(.33, .6), (.42, .62), (.46, .68), (.44, .74), (.36, .78), (.01, .8)]
        m.lathe([(r, s*y) for r, y in q][::s], "steel", bevel=.012, smooth=60)
    m.ball(0, .86, 0, (.2, .13, .2), "steel"); m.lathe([(.26, -.92), (.26, -.8), (.01, -.78)], "steel", bevel=.03)

@emoji("🎪")
def circus(c):
    m = Model(c, 0, -.06, 0, (10, 0, 0), .97)
    n = 14
    def striped(rings, thick=0):
        for g in range(n):
            a = (g-.5+np.linspace(0, 1, 9))*2*math.pi/n
            P = [np.c_[r*np.sin(a), y+sag*np.sin(np.linspace(0, math.pi, 9)), r*np.cos(a)] for r, y, sag in rings]
            surface(m, P, "red" if g % 2 else "white", thick=thick)
    striped([(.78, -.86, 0), (.8, -.5, 0), (.82, -.14, 0)])
    striped([(.95, -.14, -.05), (.72, .06, 0), (.46, .26, 0), (.36, .34, 0)], .03)
    striped([(.36, .2, 0), (.36, .46, 0)])
    striped([(.48, .42, -.04), (.26, .6, 0), (.1, .74, 0), (.03, .86, 0)], .03)
    m.slab(poly((-.17, -.86), (.17, -.86), (.02, -.2), (-.02, -.2), r=.01), .05, NAVY, z=.8, bevel=.015)
    for q in (-1, 1): m.slab(poly((q*.14, -.86), (q*.3, -.86), (q*.02, -.16), r=.015), .05, "sun", z=.825, bevel=.02)
    m.ring(0, .33, 0, .37, .03, "sun"); m.ball(0, .86, 0, .05, "sun"); pennant(m, 0, .84, 0, .85, "blue")

# ---------------------------------------------------------------- framed scenes

def skyline(m, win, mats, wins, heights, seed=0, layer=1.4):
    """Two rows of towers with lit windows."""
    rng = np.random.default_rng(seed)
    for row, hs in enumerate(heights):
        n = len(hs); w = 1.56/n
        for i, h in enumerate(hs):
            if h is None: continue
            x0 = -.78+i*w; x1 = x0+w*(1.0 if row == 0 else .92)
            g = rbox(x0, -.9, x1, h, .015)
            nx, ny = (2 if w < .33 else 3), max(2, int((h+.72)/.17))
            lit = lit_windows(x0+.03, -.74, x1-.03, h-.04, nx, ny, .062, .085, lambda a, b: rng.random() < (.55 if row == 0 else .72))
            relief(m, win, g, mats[row], layer*(row+1) + .25*(i % 2), .07, .015, [(lit, wins[row])])

def night_card(c, city=True):
    return card(c, "#1C2A6C", "#2E4CA0", "#5A7CC8")

HS = [(-.1, .3, .5, .12, .36), (-.42, .1, -.28, .02, None, -.18)]

@emoji("🌃")
def night_city(c):
    m, win = card(c, "#18205C", "#2A3F96", "#4C66BC")
    skyline(m, win, (tint("#3C55A8"), tint("#283474")), ("#FFE27A", "#FFD23C"), HS, 1)
    for x, y, r in ((-.6, .6, .035), (-.34, .44, .025), (-.62, .22, .022), (.62, .24, .025), (.2, .66, .028)): m.ball(x, y, -.05, r, "sun")
    m.slab(affinity.translate(ell(0, 0, .15).difference(ell(.075, .04, .125)), .5, .56), .06, "bulb", z=-.02, bevel=.025)

@emoji("🏙")
def city(c):
    m, win = card(c, "#5CB4F4", "#A2DAFC", "#E2F6FF")
    skyline(m, win, (tint("#7CB4EE"), tint("#3E6CC0")), ("#E2F4FF", "#BFE2FF"), HS, 2)
    for x, y, s in ((-.52, .56, .22), (.54, .5, .18)): m.slab(affinity.translate(union(ell(-.5*s, 0, .4*s), ell(0, .22*s, .55*s), ell(.55*s, 0, .42*s), rbox(-.8*s, -.4*s, .9*s, 0, .15*s)), x, y), .06, "white", z=-.04, bevel=.025)

def _rays(m, win, x, y, mat, n=16, layer=0, r=1.6, w=.075):
    g = union(*[affinity.rotate(poly((0, 0), (r, -r*w), (r, r*w)), i*360/n+6, origin=(0, 0)) for i in range(n)])
    relief(m, win, affinity.translate(g, x, y), mat, layer, .03, .008)

@emoji("🌆")
def dusk(c):
    m, win = card(c, "#F98A2E", "#FFC23C", "#FFEE86")
    skyline(m, win, (tint("#E0604C"), tint("#8C2F58")), ("#FFD87A", "#FFE27A"), HS, 3)

@emoji("🌇")
def sunset_city(c):
    m, win = card(c, "#F8842E", "#FCB43C", "#FFE46A")
    _rays(m, win, -.18, .28, "#FFE98A"); m.ball(-.18, .28, -.02, (.27, .27, .1), "sun")
    skyline(m, win, (tint("#EE7A4A"), tint("#A8405A")), ("#FFE9A0", "#FFE27A"), [(-.3, -.04, -.12, .32, .1), HS[1]], 4)

@emoji("🌅")
def sunrise(c):
    m, win = card(c, "#7C6CC8", "#F0808C", "#FFC45A")
    _rays(m, win, 0, -.16, "#FFC890"); m.ball(0, -.16, -.02, (.3, .3, .1), "sun")
    relief(m, win, rbox(-1, -1, 1, -.18, .001), tint("#5C70C4", "#3A3F94", "#A8B8F4"), 1.6)
    for i, (w, y) in enumerate(((.3, -.28), (.42, -.42), (.3, -.55), (.18, -.67))): relief(m, win, stroke([(-w, y), (w, y)], .075), "sun" if i % 2 == 0 else "orange", 2.3, .05)

@emoji("🌄")
def sunrise_mountains(c):
    m, win = card(c, "#8A62C0", "#F0705A", "#FFC04A")
    _rays(m, win, 0, .06, "#FFA85A"); m.ball(0, .06, -.02, (.3, .3, .1), "sun")
    relief(m, win, poly((-.9, -.9), (-.9, .2), (-.66, .42), (-.4, .14), (-.24, .2), (.14, -.24), (.4, -.9), r=.02), tint("#7A5088", "#463060", "#C090B8"), 1.6)
    relief(m, win, poly((.9, -.9), (.9, .3), (.7, .46), (.44, .1), (.3, .14), (-.06, -.3), (-.5, -.9), r=.02), tint("#5C3E78", "#30204E", "#A07CB8"), 2.6)
    relief(m, win, poly((-.9, -.9), (-.9, -.5), (-.5, -.36), (0, -.52), (.5, -.4), (.9, -.56), (.9, -.9), r=.02), PINE, 3.6)

def bridge(m, win, mat, y=0, layer=1.4, deck=-.24):
    for x in (-.4, .4):
        for q in (-1, 1): relief(m, win, rbox(x+q*.085-.035, -.62, x+q*.085+.035, .5+y, .01), mat, layer, .09)
        for yy in (.44, .22, 0, -.12): relief(m, win, rbox(x-.09, yy+y-.03, x+.09, yy+y+.03, .008), mat, layer+.1, .07)
    cab = union(stroke([(t, .5+y-.62*(1-(t/.4)**2)) for t in np.linspace(-.4, .4, 24)], .035), stroke(spline([(-.4, .5+y), (-.62, .12+y), (-.86, -.1+y)]), .035), stroke(spline([(.4, .5+y), (.62, .12+y), (.86, -.1+y)]), .035))
    relief(m, win, cab, mat, layer+.4, .05)
    hang = union(*[stroke([(t, deck), (t, .5+y-.62*(1-(t/.4)**2))], .016) for t in np.arange(-.32, .33, .08)], *[stroke([(q*t, deck), (q*t, .5+y-(t-.4)*1.45)], .016) for q in (-1, 1) for t in (.5, .58, .66, .74)])
    relief(m, win, hang, mat, layer+.3, .03, .006); relief(m, win, rbox(-1, deck-.045, 1, deck+.045, .005), mat, layer+.8, .08)

@emoji("🌉")
def night_bridge(c):
    m, win = card(c, "#18205C", "#2A3F96", "#5A74CC")
    for x, y, r in ((-.6, .6, .035), (0, .62, .03), (-.12, .32, .02), (.64, .4, .025), (.2, .44, .022), (-.66, .3, .02)): m.ball(x, y, -.05, r, "sun")
    relief(m, win, rbox(-1, -1, 1, -.46, .001), NAVY, .7)
    bridge(m, win, "orange", 0)
    for i, x in enumerate((-.4, .4)):
        for j in range(3): relief(m, win, stroke([(x-.13+.02*j, -.64+.0-j*.055), (x+.13-.02*j, -.64-j*.055)], .03), "orange", 2.2, .04)

@emoji("🌁")
def foggy(c):
    m, win = card(c, "#5CB0EC", "#A8D8F6", "#EEF6FF")
    bridge(m, win, "red", .06)
    fog = lambda pts: union(*[ell(x, y, r) for x, y, r in pts], rbox(-1, -1, 1, -.5, .001))
    relief(m, win, fog([(-.7, -.2, .2), (-.36, -.3, .22), (-.02, -.22, .2), (.32, -.3, .24), (.68, -.2, .22)]), "lavender", 3.3, .1, .045)
    relief(m, win, fog([(-.6, -.46, .22), (-.2, -.5, .24), (.2, -.44, .2), (.56, -.5, .24), (.8, -.44, .15), (-.82, -.5, .15)]), "white", 4.4, .1, .045)
