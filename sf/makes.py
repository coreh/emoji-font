"""Names of products of one maker, drawn as what they are: a phone, a tablet, a music player ... None carries a logo.

Where the set has the thing under a general name, the name is only translated (GENERAL); badges, plates and strokes then follow by themselves.
"""
from emojikit.palette import shiny

from . import DRAWN, badged, color_of, flat, resolve, symbol, when
from .gadgets import *
from .marks import MARKS

BLACK = T(DARK)
GENERAL = [(r"\.gen\d(?=\.|$)", ""), (r"\bipodtouch", "ipod.touch"), (r"\bipodshuffle", "ipod.shuffle"), (r"\bhomepodmini", "homepod.mini"), (r"\bairpodspro|\bairpods\.pro", "airpods"),
           (r"\bairpodsmax|\bairpods\.max", "headphones.over.ear"), (r"^airpod\.(left|right)", r"earbud.\1"), (r"^airpods\.(left|right)", r"earbud.\1"), (r"^earpods", "airpods"),
           (r"\bairplay(audio|video)", r"airplay.\1"), (r"\bvisionpro", "vision.pro"), (r"\bmacbook", "laptopcomputer"), (r"\bicloud", "cloud"), (r"\bmessage", "bubble.left"),
           (r"^(?:lock\.shield|xserve)(\.raid)?$", "server.rack"), (r"^macpro\.server", "server.rack"), (r"^airport\.ex.*", "wifi.router"), (r"ckeckmark", "checkmark")]


def general(name):
    """The name in general terms, if that has a picture."""
    other = name
    for a, b in GENERAL:
        other = re.sub(a, b, other)
    return other if other != name and resolve(other) else None


@when(r"(.+)", lambda m: general(m[0]))
def in_general(c, m):
    resolve(general(m[0]))(c)


in_general.alias = general


# ---------------------------------------------------------------- phones, tablets and players

def slate(c, w, h, r, color=BLACK, sky="#4A90F0", grid=(3, 2), rim=.09, s=1.0, x=0, y=0, z=0.0, marks=None, button=False):
    """A flat device with a touch screen, w by h from its middle."""
    m = Gear(c, x, y, z, (6, -16, 0), s)
    m.slab(rbox(-w, -h, w, h, r), .14, color, bevel=.05)
    low = .2 if button else 0
    pic = rbox(-w+rim+low*(w > h), -h+rim+low*(h >= w), w-rim-low*(w > h), h-rim-low*(h >= w), max(r-rim, .03))
    ob = m.slab(pic, .02, "white", z=.075, bevel=.006)
    a, b, a2, b2 = pic.bounds
    hill = Polygon([*arc((a+a2)/2-.2, b-.5, (a2-a)*.95, (b2-b)*.55, 130, 20), (a2+1, b-1), (a-1, b-1)]).intersection(pic)
    n, k = grid
    ks = ("#FFFFFF", "#F2B32A", "#3FA24E", "#E23B2E", "#FFFFFF", "#8A5CD0", "#F2B32A", "#FFFFFF")
    q = min((a2-a)/n, .44)*.3
    apps = [(rbox(X-q, Y-q, X+q, Y+q, q*.34), ks[(i+j*n) % len(ks)]) for j in range(k) for i in range(n) for X, Y in [((a+a2)/2+(i-(n-1)/2)*(a2-a)/(n+.12), b2-(j+.62)*q*3.3)]]
    m.print(ob, [(pic, sky), (hill, "#7DB6FA"), *(apps if marks is None else marks)])
    if button:
        m.lathe([(.075, 0), (.075, .012), (.01, .014)], T("#5A6488"), (0, -h+.15, .07) if h >= w else (w-.15, 0, .07), (90, 0, 0), bevel=.004)
    return m


DEVICES = {"iphone": (.5, .96, .17, (3, 3)), "ipad": (.7, .95, .12, (3, 2)), "ipod.touch": (.48, .94, .12, (3, 3))}
for _n, (_w, _h, _r, _g) in DEVICES.items():
    if _n not in DRAWN:
        symbol(_n + (".upright" if _n == "iphone" else ""))(lambda c, w=_w, h=_h, r=_r, g=_g, n=_n: slate(c, w, h, r, "silver" if "ipod" in n else BLACK, grid=g, button="ipod" in n))
    symbol(_n+".landscape")(lambda c, w=_w, h=_h, r=_r, n=_n: slate(c, h, w, r, "silver" if "ipod" in n else BLACK, grid=(5, 1), button="ipod" in n))


@symbol("ipod")
def player(c):
    m = Gear(c, 0, 0, 0, (6, -16, 0), 1)
    m.slab(rbox(-.58, -.94, .58, .94, .14), .22, "white", bevel=.07)
    pic = rbox(-.42, .16, .42, .76, .04)
    ob = m.slab(pic, .02, BLACK, z=.115, bevel=.006)
    m.print(ob, [(pic, "#BFE0FB"), (rbox(-.42, .6, .42, .8, 0), "#4A86E8"), (moved(MARKS["music.note"](), -.2, .36, .2), "#3A4570"), (union(rbox(0, .42, .34, .47, .02), rbox(0, .3, .26, .35, .02)), "#3A4570")])
    m.slab(disc(.42).difference(disc(.16)), .05, paint("#B9C3DC"), loc=(0, -.42, .11), bevel=.02)
    m.slab(union(poly((-.05, -.05), (-.05, .05), (.05, 0), r=.006)), .02, "white", loc=(0, -.71, .135), bevel=.005)


@symbol("ipod.shuffle")
def clip_player(c):
    m = Gear(c, 0, 0, 0, (6, -16, 0), 1)
    m.slab(rbox(-.7, -.7, .7, .7, .16), .2, "blue", bevel=.06)
    m.slab(disc(.48), .06, "white", z=.11, bevel=.025)
    m.slab(disc(.19), .05, "blue", z=.15, bevel=.02)
    for a, g in ((0, union(rbox(-.07, -.017, .07, .017, .01), rbox(-.017, -.07, .017, .07, .01))), (180, rbox(-.07, -.017, .07, .017, .01))):
        m.slab(moved(g, 0, .33 if a == 0 else -.33), .02, BLACK, z=.145, bevel=.005)
    m.slab(poly((-.06, -.07), (-.06, .07), (.07, 0), r=.01), .02, "white", z=.18, bevel=.006)


@symbol("applepencil", "pencil.tip")
def stylus(c):
    m = Gear(c, 0, 0, 0, (0, 0, -42), 1)
    m.lathe([(.012, -1.12), (.035, -1.08), (.13, -.76)], BLACK, bevel=.008)
    m.lathe([(.13, -.755), (.135, -.72), (.135, .82), (.13, .98), (.09, 1.08), (.01, 1.1)], "white", bevel=.02)
    m.lathe([(.138, .7), (.138, .78)], shiny("steel", .6), bevel=.004)


# ---------------------------------------------------------------- boxes, speakers and small things

@symbol("appletv")
def tv_box(c):
    m = Gear(c, 0, -.02, 0, (0, 0, 0), 1).pose(("X", -52))
    m.slab(rbox(-.84, -.84, .84, .84, .24), .44, BLACK, bevel=.07)
    m.slab(poly((-.17, -.2), (-.17, .2), (.2, 0), r=.03), .02, paint("#6F7CA6"), z=.22, bevel=.006)
    m.ball(.0, -.845, -.02, (.03, .015, .03), "white")


@symbol("appletvremote")
def remote(c):
    m = Gear(c, 0, 0, 0, (4, -18, -20), 1)
    m.slab(rbox(-.29, -.98, .29, .98, .16), .2, "silver", bevel=.06)
    m.slab(disc(.215).difference(disc(.11)), .04, BLACK, loc=(0, .56, .1), bevel=.014)
    m.slab(disc(.1), .04, BLACK, loc=(0, .56, .1), bevel=.014)
    for x, y in ((-.11, .2), (.11, .2), (-.11, -.04), (-.11, -.28)):
        m.slab(disc(.075), .04, BLACK, loc=(x, y, .1), bevel=.014)
    m.slab(rbox(.035, -.355, .185, .035, .07), .04, BLACK, z=.1, bevel=.014)


@symbol("macstudio")
def cube_computer(c):
    m = Gear(c, 0, -.02, 0, (0, 0, 0), 1).pose(("X", -66))
    m.slab(rbox(-.8, -.8, .8, .8, .26), .98, "silver", bevel=.07)
    for x in (-.44, -.24):
        m.box(x, -.805, -.28, .11, .02, .05, BLACK, .008)
    m.box(.02, -.805, -.28, .22, .02, .035, BLACK, .008)
    m.ball(.52, -.805, -.28, (.032, .018, .032), "green")


@symbol("macpro")
def tower(c):
    m = Gear(c, 0, 0, 0, (10, -26, 0), 1)
    m.box(0, -.02, 0, .94, 1.5, 1.1, "silver", .1)
    m.slab(rbox(-.38, -.68, .38, .66, .06), .02, BLACK, z=.555, bevel=.006)
    m.slab(union(*[ell(-.27+i*.18+(j % 2)*.09, -.56+j*.156, .068) for j in range(8) for i in range(4 if j % 2 == 0 else 3)]), .02, paint("#B4BED6"), z=.57, bevel=.006)
    for z in (-.4, .4):
        m.tube([(x, y, z) for x, y in spline([(-.36, .72), (-.34, .9), (.34, .9), (.36, .72)], n=8)], .045, shiny("steel", .5))
        for x in (-.36, .36):
            m.rod((x, -.76, z), (x, -.9, z), .06, shiny("steel", .5))


@symbol("homepod.mini")
def round_speaker(c):
    m = Gear(c, 0, 0, 0, (24, 0, 0), 1)
    m.ball(0, 0, 0, (.84, .74, .84), paint("#6F7CA6"))
    for y in np.arange(-.56, .5, .14):
        m.ring(0, y, 0, .845*math.sqrt(1-(y/.75)**2), .016, paint("#8E9AC2"), (90, 0, 0))
    m.lathe([(.5, .575), (.48, .63), (.01, .66)], BLACK, bevel=.01)
    m.lathe([(.32, .646), (.3, .662), (.01, .67)], paint("#8FD3FF"), bevel=.004)


@symbol("airtag")
def finder_tag(c):
    m = Gear(c, 0, 0, 0, (-8, 14, 0), 1)
    m.slab(disc(.86), .2, "white", bevel=.09)
    m.slab(disc(.64), .05, shiny("steel", .5), z=.1, bevel=.018)
    m.slab(disc(.53), .05, "steel", z=.12, bevel=.02)
    m.slab(moved(union(Polygon([*arc(0, .14, .2, .2, 200, -20), (0, -.28)]).buffer(.02)).difference(ell(0, .15, .075)), 0, -.0, 1.1), .05, paint("blue"), z=.15, bevel=.018)


@symbol("airpods.chargingcase", "airpods.chargingcase.wireless")
def bud_case(c):
    m = Gear(c, 0, 0, 0, (10, -10, 0), 1)
    m.slab(rbox(-.8, -.66, .8, .16, .3), .5, "white", bevel=.12)
    m.slab(union(rbox(-.8, .16, .8, .7, .3), rbox(-.8, .16, .8, .4, .1)), .5, "white", bevel=.12)
    m.box(0, .16, .0, 1.5, .035, .5, "lavender", .01)
    m.ball(0, -.12, .25, (.04, .04, .02), "green")


# ---------------------------------------------------------------- signs

put_ = lambda name, fn: symbol(name)(fn)
put_("airplay.video", lambda c: glyph(c, [(union(rbox(-.88, -.44, .88, .72, .16).difference(rbox(-.7, -.26, .7, .54, .05))).difference(poly((-.62, -.84), (.62, -.84), (0, .04))), "blue"), (poly((-.5, -.8), (.5, -.8), (0, -.14), r=.05), "blue")]))
put_("airplay.audio", lambda c: glyph(c, [(union(*[stroke(arc(0, .1, r, r, -36, 216), .13) for r in (.34, .6, .86)]), "blue"), (poly((-.44, -.84), (.44, -.84), (0, -.22), r=.05), "blue")]))
put_("livephoto", lambda c: glyph(c, [(union(ell(0, 0, .22), ringed(0, 0, .5, .12), *[ell(.86*math.cos(a), .86*math.sin(a), .055) for a in np.arange(28)*math.tau/28]), "blue")]))
put_("f.cursive", lambda c: glyph(c, union(stroke(spline([(.5, .72), (.26, .84), (.08, .5), (-.1, -.5), (-.28, -.86), (-.52, -.72)]), .17), stroke([(-.3, .12), (.34, .12)], .15)), "blue"))
put_("macwindow", lambda c: draw(c, WINDOW))


def WINDOW(c):
    from icons.kit import window
    window(c)


@symbol("faceid")
def face_scan(c):
    glyph(c, [(union(*[rotated(stroke([(.3, .84), (.68, .84), (.84, .68), (.84, .3)], .15), a) for a in range(0, 360, 90)]), "blue"),
              (union(rbox(-.36, .12, -.22, .4, .069), rbox(.22, .12, .36, .4, .069), stroke(arc(0, -.12, .36, .3, 208, 332), .13), stroke([(.03, .36), (.03, -.06), (-.08, -.08)], .11)), "blue")])


# ---------------------------------------------------------------- two of them, and what is done with them

ONE = r"(?:iphone|ipad|ipod\.touch|ipod)(?:\.landscape)?|laptopcomputer|desktopcomputer|applewatch|vision\.pro|homepod(?:\.mini)?|appletv|macmini|macstudio|macpro|airtag|video|bubble\.left|cloud|externaldrive"
SIZE = {"applewatch": .5, "ipod": .56, "iphone": .62, "ipod.touch": .62, "homepod.mini": .5, "homepod": .66, "ipad": .74, "ipad.landscape": .74, "vision.pro": .7}


@when(rf"({ONE})\.and\.({ONE}|homepod\.mini)", lambda m: resolve(m[1]) and resolve(m[2]))
def two_devices(c, m):
    a, b = (SIZE.get(n, .8) for n in (m[1], m[2]))
    draw(c, resolve(m[1]), -.98+a*.92, .94-a*.94, a, -.3)
    draw(c, resolve(m[2]), .98-b*.86, -.96+b*.94, b, .6)


@when(rf"({ONE})\.(?:2|sizes)", lambda m: resolve(m[1]))
def several(c, m):
    k = m[0].endswith("sizes")
    draw(c, resolve(m[1]), -.3, .16 if k else .1, .74, -.3)
    draw(c, resolve(m[1]), .42, -.36 if k else -.12, .52 if k else .74, .6)


@when(rf"(lock\.open|lock|checkmark|exclamationmark|questionmark|xmark|plus|ellipsis|link|key|person|bolt\.horizontal|arrow\.down\.left|arrow\.up\.right|arrow\.up|arrow\.down|arrow\.trianglehead\.(?:2\.clockwise\.rotate\.90|(?:counter)?clockwise))\.({ONE})", lambda m: resolve(m[2]) and (flat(m[1]) or resolve(m[1])))
def marked(c, m):
    badged(c, m[2], m[1])


@when(rf"({ONE})\.and\.(arrow\.(?:down|up|forward|left|right|forward\.inward|forward\.outward|right\.inward|right\.outward))", lambda m: resolve(m[1]))
def with_arrow(c, m):
    word = m[2].split(".")[1]
    badged(c, m[1], {"forward": "arrow.right"}.get(word, "arrow."+word))


@when(rf"({ONE})\.(?:arrow\.forward)", lambda m: resolve(m[1]))
def sent_on(c, m):
    badged(c, m[1], "arrow.right")


@when(rf"({ONE}|airpods\.chargingcase\.wireless|airtag)\.radiowaves\.(?:left\.and\.right|forward)", lambda m: resolve(m[1]))
def sending(c, m):
    side_waves(c, (.8, .96), "blue", 30, .055, 0, sides=(0,) if m[0].endswith("forward") else (0, 180))
    draw(c, resolve(m[1]), 0, 0, .7)


@when(rf"({ONE})\.badge\.(location|play|shield\.checkmark|minus|plus)", lambda m: resolve(m[1]) and (flat(m[2]) or resolve(m[2])))
def device_badge(c, m):
    badged(c, m[1], m[2])
