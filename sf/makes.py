"""Names of products of one maker, drawn as what they are: a phone, a tablet, a music player ... None carries a logo.

Where the set has the thing under a general name, the name is only translated (GENERAL); badges, plates and strokes then follow by themselves.
"""
from emojikit.palette import shiny

from . import DRAWN, badged, flat, resolve, symbol, when
from .gadgets import *


BLACK = T(DARK)
GENERAL = [(r"\.gen\d(?=\.|$)", ""), (r"\bipodtouch", "ipod.touch"), (r"\bipodshuffle", "ipod.shuffle"), (r"\bhomepodmini", "homepod.mini"), (r"\bairpodspro|\bairpods\.pro", "airpods"),
           (r"\bairpodsmax|\bairpods\.max", "headphones.over.ear"), (r"^airpods?\.(left|right)", r"earbuds.stemless.\1"), (r"^earpods$", "airpods"), (r"\bappletvremote", "av.remote"), (r"\bmacpro(?!\.server)", "pc"),
           (r"\bairplay(audio|video)", r"airplay.\1"), (r"\bvisionpro", "vision.pro"), (r"\bmacbook", "laptopcomputer"), (r"\bicloud", "cloud"), (r"\bmessage", "bubble.left"),
           (r"^xserve(\.raid)?$", "server.rack"), (r"^macpro\.server", "server.rack"), (r"^airport\.ex.*", "wifi.router"), (r"ckeckmark", "checkmark")]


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


# ---------------------------------------------------------------- phones, tablets and players: of no maker in particular

def slate(c, w, h, r, s=1.0):
    """A flat device with a touch screen, w by h from its middle, showing the time over some hills."""
    m = Gear(c, 0, 0, 0, (6, -16, 0), s)
    m.slab(rbox(-w, -h, w, h, r), .16, BLACK, bevel=.05)
    pic = rbox(-w+.1, -h+.1, w-.1, h-.1, .05)
    ob = m.slab(pic, .02, "white", z=.085, bevel=.006)
    hill = lambda pts: Polygon([*spline(pts), (1.2, -1.2), (-1.2, -1.2)]).intersection(pic)
    m.print(ob, [(pic, "#7FC8F6"), (hill([(-w, -.1*h), (-.3*w, .12*h), (.3*w, -.12*h), (w, .08*h)]), "#4C9BE0"), (hill([(-w, -.42*h), (0, -.2*h), (w, -.5*h)]), "#5DB45A"),
                 (text("12:30", 0, h*.44, min(.34, h*.5), 1.7*w-.24, bold=.01), "#FFFFFF")])
    m.box(w+.005, h*.4, 0, .05, .26, .07, T("#5A6488"), .02)


for _n, _w, _h, _r in (("iphone", .5, .94, .12), ("ipad", .72, .94, .1)):
    if _n == "ipad":
        symbol(_n)(lambda c, w=_w, h=_h, r=_r: slate(c, w, h, r))
    symbol(_n+".landscape")(lambda c, w=_w, h=_h, r=_r: slate(c, h, w, r))


def note_screen(m, g, z):
    ob = m.slab(g, .02, "white", z=z, bevel=.006)
    x0, y0, x1, y1 = g.bounds
    h = y1-y0
    m.print(ob, [(g, "#22304F"), (union(*[rbox(x0+.07+i*(x1-x0-.14)/7, y0+h*.16, x0+.07+i*(x1-x0-.14)/7+.06, y0+h*(.16+k), .01) for i, k in enumerate((.3, .55, .4, .66, .34, .5, .26))]), "#6FE0B0")])


@symbol("ipod", "ipod.touch", "ipod.touch.landscape")
def player(c):
    """A music player with real buttons, and its earphones."""
    m = Gear(c, 0, -.12, 0, (8, -16, 0), 1)
    m.slab(rbox(-.92, -.5, .92, .5, .3), .3, "orange", bevel=.1)
    note_screen(m, rbox(-.72, -.28, .2, .28, .06), .155)
    for x, y, r in ((.55, .2, .1), (.55, -.2, .1)):
        m.slab(disc(r), .07, "white", loc=(x, y, .16), bevel=.03)
    m.slab(poly((-.045, -.055), (-.045, .055), (.055, 0), r=.008), .02, BLACK, loc=(.55, .2, .2), bevel=.005)
    m.slab(rbox(-.045, -.045, .045, .045, .008), .02, BLACK, loc=(.55, -.2, .2), bevel=.005)
    m.tube([(x, y, 0) for x, y in spline([(-.5, .48), (-.56, .8), (-.2, .98), (.1, .72), (.4, .94), (.76, .82)], n=10)], .03, BLACK)
    m.ball(.8, .8, .02, (.1, .1, .1), BLACK)


@symbol("ipod.shuffle")
def stick_player(c):
    m = Gear(c, 0, 0, 0, (8, -18, -32), 1)
    m.slab(rbox(-.32, -.94, .32, .66, .14), .28, "green", bevel=.08)
    m.slab(rbox(-.2, .64, .2, .96, .03), .14, shiny("steel", .5), bevel=.02)
    note_screen(m, rbox(-.2, .06, .2, .5, .04), .145)
    for y, g in ((-.18, poly((-.05, -.06), (-.05, .06), (.06, 0), r=.008)), (-.44, rbox(-.06, -.016, .06, .016, .01)), (-.7, union(rbox(-.06, -.016, .06, .016, .01), rbox(-.016, -.06, .016, .06, .01)))):
        m.slab(disc(.11), .05, "white", loc=(0, y, .145), bevel=.02)
        m.slab(g, .02, BLACK, loc=(0, y, .175), bevel=.005)


@symbol("applepencil")
def stylus(c):
    m = Gear(c, 0, 0, 0, (0, 0, -42), 1)
    m.lathe([(.02, -1.08), (.04, -1.04), (.06, -.92)], "white", bevel=.01)
    m.lathe([(.075, -.93), (.15, -.66), (.15, .74), (.14, .8)], "indigo", bevel=.015)
    m.lathe([(.152, .5), (.158, .52), (.158, .62), (.152, .64)], shiny("steel", .6), bevel=.004)
    m.lathe([(.14, .8), (.15, .84), (.12, 1.0), (.01, 1.04)], shiny("steel", .5), bevel=.015)
    m.box(0, -.3, .145, .1, .44, .05, BLACK, .02)
    m.box(.1, .62, .13, .07, .6, .05, shiny("steel", .5), .02)


@symbol("applewatch", "watch.analog")
def wrist_watch(c):
    """Round, with two buttons."""
    m = Gear(c, 0, 0, 0, (8, -16, 0), 1)
    for s in (-1, 1):
        m.slab(poly((-.36, s*.4), (.36, s*.4), (.27, s*.97), (-.27, s*.97), r=.05), .14, "indigo", z=-.06, bevel=.045)
    m.slab(disc(.62), .24, "steel", bevel=.07)
    for a in (28, -28):
        m.ball(.68*math.cos(math.radians(a)), .68*math.sin(math.radians(a)), 0, (.085, .085, .075), shiny("steel", .5))
    ob = m.slab(disc(.52), .03, "white", z=.125, bevel=.01)
    m.print(ob, [(disc(.52), "#22304F"), *[(rotated(rbox(-.018, .4, .018, .47, .01), a), "#FFFFFF") for a in range(0, 360, 30)],
                 (stroke(arc(0, 0, .34, .34, 90, -140), .05), "#6FE0B0"), (stroke([(0, 0), (-.13, .13)], .06), "#FFFFFF"), (stroke([(0, 0), (.1, .27)], .045), "#FFFFFF"), (ell(0, 0, .045), "#F08A3C")])


# ---------------------------------------------------------------- boxes, speakers and small things

@symbol("appletv")
def set_top_box(c):
    m = Gear(c, 0, -.06, 0, (0, 0, 0), 1).pose(("Y", -18), ("X", 24))
    m.box(0, 0, 0, 1.7, .46, 1.0, BLACK, .05)
    ob = m.slab(rbox(-.36, -.12, .36, .12, .03), .02, "white", loc=(-.36, 0, .505), bevel=.005)
    m.print(ob, [(rbox(-.36, -.12, .36, .12, .03), "#0E1626"), (text("12:30", 0, 0, .17, .56, bold=.008), "#6FE0B0")])
    for x, k in ((.24, "white"), (.42, "white"), (.64, "red")):
        m.slab(disc(.06), .05, k, loc=(x, 0, .5), bevel=.018)
    for x in (-.62, .62):
        m.box(x, -.26, .3, .2, .08, .2, T("#5A6488"), .02)
    for s in (-1, 1):
        m.rod((s*.1, .24, -.2), (s*.5, .84, -.2), .024, shiny("steel", .5)); m.ball(s*.5, .85, -.2, (.05, .05, .05), "red")


def mini_pc(c, h):
    m = Gear(c, 0, -.02, 0, (0, 0, 0), 1).pose(("Y", -24), ("X", 26))
    d = 1.24
    m.box(0, 0, 0, d, h, d, T("#4E5B86"), .06)
    n = int((h-.16)/.11)
    for i in range(n):                                       # slits for air on the side
        m.box(-d/2, h/2-.13-i*.11, 0, .02, .045, .8, BLACK, .01)
    y = -h/2+.17
    m.slab(disc(.075), .04, "white", loc=(.44, y, d/2), bevel=.015); m.slab(disc(.035), .03, "green", loc=(.44, y, d/2+.02), bevel=.01)
    for x in (-.4, -.16):
        m.box(x, y, d/2, .17, .08, .03, "blue", .012)
    m.rod((.12, y, d/2-.02), (.12, y, d/2+.015), .035, BLACK)
    for x in (-.46, .46):
        m.box(x, -h/2-.03, .4, .16, .08, .16, BLACK, .02)


symbol("macmini")(lambda c: mini_pc(c, .5))
symbol("macstudio")(lambda c: mini_pc(c, 1.06))


def cabinet(c, w, h, cones):
    """A speaker for the shelf."""
    m = Gear(c, 0, 0, 0, (10, -20, 0), 1)
    m.box(0, 0, -.1, 2*w, 2*h, .8, "lavender", .14)
    m.slab(rbox(-w+.08, -h+.08, w-.08, h-.08, .12), .04, BLACK, z=.3, bevel=.014)
    for y, r in cones:
        m.lathe([(r, 0), (r*.98, .05), (r*.84, .05), (r*.74, -.01), (r*.3, -.05), (.01, -.05)], "steel", (0, y, .32), (90, 0, 0), bevel=.01)
        m.lathe([(r*.8, .03), (r*.34, -.02), (.01, -.02)], paint("blue"), (0, y, .32), (90, 0, 0), bevel=.004)
        m.ball(0, y, .33, (r*.3, r*.3, r*.16), BLACK)


symbol("homepod")(lambda c: cabinet(c, .58, .92, ((-.32, .42), (.5, .24))))
symbol("homepod.mini")(lambda c: cabinet(c, .62, .62, ((0, .46),)))


@symbol("airpods")
def two_buds(c):
    from .life import earbud
    for k in (-1, 1):
        earbud(c, k, -k*.5, -.03*k, .6, "ball")


@symbol("airtag")
def key_finder(c):
    """A fob for a bunch of keys that can be found again."""
    m = Gear(c, 0, 0, 0, (6, -16, -12), 1)
    m.slab(union(rbox(-.56, -.92, .56, .36, .24), rbox(-.24, .1, .24, .66, .2)).difference(ell(0, .48, .1)), .24, "orange", bevel=.08)
    m.tube([(.24*math.cos(t), .7+.24*math.sin(t), .06*math.sin(t*2)) for t in np.linspace(0, math.tau, 50, endpoint=False)], .035, shiny("steel", .6), True)
    pin = Polygon([*arc(0, .1, .26, .26, 205, -25), (0, -.4)]).buffer(.03).difference(ell(0, .1, .1))
    m.slab(moved(pin, 0, -.24), .06, "white", z=.13, bevel=.022)


@symbol("airpods.chargingcase", "airpods.chargingcase.wireless")
def bud_case(c):
    m = Gear(c, 0, 0, 0, (14, -14, 0), 1)
    m.slab(union(rbox(-.92, -.56, .92, .06, .28), rbox(-.92, -.12, .92, .06, .02)), .6, "indigo", bevel=.1)
    m.slab(union(rbox(-.92, .12, .92, .56, .2), rbox(-.92, .12, .92, .3, .02)), .6, "indigo", bevel=.1)
    m.box(0, .09, 0, 1.7, .1, .46, BLACK, .01)
    for i in range(4):
        m.ball(-.27+i*.18, -.24, .3, (.045, .045, .025), "green" if i < 3 else "steel")


# ---------------------------------------------------------------- what they do

def flat_tv(c):
    m = Gear(c, 0, .06, 0, (4, -14, 0), 1)
    m.slab(rbox(-.96, -.58, .96, .58, .05), .1, BLACK, bevel=.03)
    pic = rbox(-.9, -.51, .9, .52, .02)
    ob = m.slab(pic, .02, "white", z=.055, bevel=.005)
    hill = lambda pts: Polygon([*spline(pts), (1.2, -1.2), (-1.2, -1.2)]).intersection(pic)
    m.print(ob, [(pic, "#7FC8F6"), (rbox(-1, -.2, 1, .06, 0).intersection(pic), "#B8E4FA"), (ell(-.5, .24, .13), "#FFE066"), (hill([(-1, -.2), (-.45, .1), (-.1, -.12), (.3, .2), (1, -.16)]), "#5F9FD0"),
                 (hill([(-1, -.26), (-.3, -.1), (.3, -.32), (1, -.12)]), "#5DB45A")])
    for x in (-.6, .6):                                      # two slender feet
        m.rod((x, -.56, 0), (x+.05*np.sign(x), -.74, .16), .03, shiny("steel", .5), .01); m.rod((x, -.56, 0), (x+.05*np.sign(x), -.74, -.16), .03, shiny("steel", .5), .01)


@symbol("airplay.video")
def picture_sent(c):
    side_waves(c, (.82, .97), "blue", 30, .055, 0)
    draw(c, flat_tv, 0, 0, .6)


@symbol("airplay.audio")
def sound_sent(c):
    side_waves(c, (.82, .97), "blue", 30, .055, 0)
    draw(c, resolve("homepod"), 0, 0, .74)


@symbol("livephoto")
def moving_photo(c):
    badged(c, "photo", "play")


@symbol("faceid")
def face_scan(c):
    draw(c, "🙂", 0, 0, .68)
    m = Model(c, 0, 0, .8)
    m.slab(union(*[rotated(stroke([(.52, .9), (.9, .9), (.9, .52)], .14), a) for a in range(0, 360, 90)]), .14, paint("blue"), bevel=.05)


@symbol("macwindow")
def app_window(c):
    from icons.kit import window
    window(c)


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


# ---------------------------------------------------------------- names of earlier and later lists that programs still use

def tower(c, x=0.0, s=1.0, turn=-20):
    """A speaker that stands on the floor beside the television."""
    m = Gear(c, x, 0, 0, (8, turn, 0), s)
    m.box(0, .03, -.1, 1.02, 1.8, .74, T("#5C6894"), .07)
    m.box(0, -.9, -.1, 1.14, .09, .86, BLACK, .03)
    m.slab(rbox(-.44, -.8, .44, .86, .07), .04, BLACK, z=.27, bevel=.014)
    for y, r in ((-.42, .33), (.25, .26), (.67, .13)):
        m.lathe([(r, 0), (r*.98, .05), (r*.84, .05), (r*.74, -.01), (r*.3, -.05), (.01, -.05)], "steel", (0, y, .29), (90, 0, 0), bevel=.01)
        m.lathe([(r*.8, .03), (r*.34, -.02), (.01, -.02)], paint("blue"), (0, y, .29), (90, 0, 0), bevel=.004)
        m.ball(0, y, .3, (r*.3, r*.3, r*.16), BLACK)


symbol("hifispeaker")(lambda c: tower(c))
symbol("hifispeaker.2")(lambda c: (tower(c, -.49, .72, 16), tower(c, .49, .72, -16)))


@symbol("macwindow.on.rectangle")
def window_before(c):
    m = Model(c, .17, .25, -.5, (0, 0, 0), .8)
    m.slab(rbox(-.92, -.78, .92, .78, .14), .16, paint("blue"), bevel=.05)
    draw(c, resolve("macwindow"), -.17, -.2, .8, .3)


@symbol("pencil.tip.crop.circle")
def tip_in_circle(c):
    m = Model(c)
    m.slab(ell(0, 0, .92).difference(ell(0, 0, .78)), .3, paint("blue"), z=.02, bevel=.07)
    m.slab(ell(0, 0, .86), .12, "white", bevel=.02)
    inside = ell(0, 0, .775)
    for g, mat in ((rbox(-.36, -1, .36, -.3, .001), "sun"), (poly((-.36, -.302), (.36, -.302), (.1, .36), (-.1, .36)), T("#E8BE8A")), (poly((-.1, .362), (.1, .362), (0, .62), r=.02), paint("blue"))):
        m.slab(g.intersection(inside), .3, mat, z=.12, bevel=.03)
    for x in (-.12, .12):
        m.slab(rbox(x-.012, -1, x+.012, -.34, .001).intersection(inside), .04, "orange", z=.28, bevel=.004)
