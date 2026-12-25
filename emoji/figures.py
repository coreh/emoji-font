from emojikit.figure import *
from emojikit.figure import _freeze
from emojikit.palette import tint
from emojikit.shapes import *
from . import emoji
from .hands import TONES

RIGHT = "\u200d➡️"
SUIT = tint("#3C4060")
TIRE = tint("#3A3E54")


def folk(base, zwj=False, right=False):
    """Register draw(c, tone, who) for three genders, six tones and, with right, the mirrored sequences.

    zwj: the emoji is 🧑/👨/👩 + ZWJ + base instead of base + gender sign.
    """
    def deco(fn):
        for who, sign in GENDERS.items():
            for i, mod in enumerate(TONES):
                bare = base.rstrip("\ufe0f") if mod else base
                text = {"person": "🧑", "man": "👨", "woman": "👩"}[who]+mod+"\u200d"+base if zwj else bare+mod+sign
                draw = framed(lambda c, t=f"skin{i}", w=who: fn(c, t, w))
                emoji(text)(draw)
                if right:
                    emoji(text+RIGHT)(mirrored(draw))
        return fn
    return deco


def everyone(base, suffix=""):
    """Six skin tones, no genders."""
    def deco(fn):
        for i, mod in enumerate(TONES):
            text = base if not mod else base.rstrip("\ufe0f")+mod
            emoji(text+suffix)(framed(lambda c, t=f"skin{i}": fn(c, t)))
        return fn
    return deco


def tail(who, sporty="pony"):
    """Women's hair is tied back when they move."""
    return dict(style=sporty) if who == "woman" else {}


# ------------------------------------------------------------------ on foot

SIDE = (-62, 0, 0)

WALK = pose((.02, -.12), (-.01, .3), -80, look=SIDE,
            armL=[(.2, .1), (.26, -.12)], armR=[(-.17, .06), (-.32, -.1)],
            legL=[(-.13, -.43), (-.22, -.77)], legR=[(.1, -.45), (.34, -.68)], toeL=(-1, .05), toeR=(-.75, -.65))

@folk("🚶", right=True)
def walking(c, tone, who):
    person(c, WALK, tone, who)

RUN = pose((.1, -.1), (-.1, .27), -75, look=SIDE, head=(-.24, .55),
           armL=[(.2, .16), (.14, -.12)], armR=[(-.36, .02), (-.56, .16)],
           legL=[(.32, -.4), (.72, -.36)], legR=[(-.24, -.34), (-.42, -.72)], toeL=(.3, -.95), toeR=(-1, .15), handL="fist", handR="fist")

@folk("🏃", right=True)
def running(c, tone, who):
    person(c, RUN, tone, who, dict(leg=.62, shoes="red", sole="white"), **tail(who, "streak"))

STAND = pose((0, -.14), (0, .28), 0,
             armL=[(.27, .0), (.29, -.24)], armR=[(-.27, .0), (-.29, -.24)],
             legL=[(.1, -.45), (.11, -.77)], legR=[(-.1, -.45), (-.11, -.77)], toeL=(.15, -.2, 1), toeR=(-.15, -.2, 1))
SKIRT = dict(leg=0, legs="indigo", low=-.05, skirt=("indigo", (0, -.42), .175, .27))

@folk("🧍")
def standing(c, tone, who):
    person(c, STAND, tone, who, SKIRT if who == "woman" else None)

KNEEL = pose((.24, -.53), (.12, -.04), -84, look=(-62, -6, 0), s=1.1,
             armL=[(.22, -.3), (-.06, -.5, .3)], armR=[(-.0, -.3), (-.2, -.46)],
             legL=[(-.4, -.73), (.38, -.84)], legR=[(-.44, -.71), (.38, -.84)], toeL=(1, -.03), toeR=(1, -.03))

@folk("🧎", right=True)
def kneeling(c, tone, who):
    person(c, KNEEL, tone, who)

CANE = pose((.4, -.12), (.36, .28), -80, look=SIDE, s=.95,
            armL=[(.26, .02), (-.04, .0)], armR=[(.5, .04), (.56, -.16)],
            legL=[(.26, -.43), (.18, -.76)], legR=[(.48, -.45), (.7, -.68)], toeL=(-1, .05), toeR=(-.75, -.65), handL="fist")

@folk("🦯", zwj=True, right=True)
def white_cane(c, tone, who):
    person(c, CANE, tone, who)
    m = Model(c)
    a, b = np.array([-.08, .06, .16]), np.array([-.88, -.86, .16])
    at = lambda t: tuple(a+(b-a)*t)
    m.tube([at(-.06), at(.12)], .042, "dark")
    m.tube([at(.1), at(.78)], .03, "white")
    m.tube([at(.76), at(.96)], .031, "red")
    m.ball(*at(.98), .05, "white")


def wheel(m, x, y, z, r, w=.05, spokes=0, tire=TIRE, hub="steel", rim=None):
    """Upright wheel seen from the side."""
    m.ring(x, y, z, r-w, w, tire, (90, 0, 0))
    if rim:
        m.ring(x, y, z+.02, r-2*w, w*.45, rim, (90, 0, 0))
    for i in range(spokes):
        t = 2*np.pi*(i+.25)/spokes
        m.tube([(x, y, z), (x+(r-1.7*w)*np.cos(t), y+(r-1.7*w)*np.sin(t), z)], w*.3, hub)
    m.ball(x, y, z, (w*1.3, w*1.3, w*1.2), hub)

POWER = pose((.2, -.16), (.18, .27), -80, look=SIDE, s=.98,
             armL=[(.2, .02), (-.1, .0)], armR=[(.02, .02), (-.16, .0)],
             legL=[(-.3, -.18), (-.38, -.56)], legR=[(-.34, -.16), (-.42, -.54)], toeL=(-1, .05), toeR=(-1, .05))

@folk("🦼", zwj=True, right=True)
def motorized_wheelchair(c, tone, who):
    person(c, POWER, tone, who, **tail(who))
    m = Model(c)
    m.box(.47, .1, -.02, .13, .66, .34, "dark", .05, (0, 0, -7))           # backrest
    m.tube([(.52, .4, 0), (.55, .62, 0)], .035, "steel")
    m.box(.54, .66, 0, .12, .22, .3, "dark", .05, (0, 0, -7))              # headrest
    m.box(.14, -.34, 0, .66, .13, .42, "dark", .05)                        # seat
    m.tube([(.4, -.1, .24), (-.14, -.1, .24)], .045, "dark")               # armrest and joystick
    m.tube([(-.1, -.1, .24), (-.12, .0, .24)], .025, "dark")
    m.ball(-.12, .02, .24, .045, "red")
    m.box(.16, -.55, 0, .84, .22, .36, "red", .07)
    m.tube([(-.2, -.56, .1), (-.36, -.74, .1), (-.62, -.74, .1)], .04, "steel")
    wheel(m, .16, -.64, .26, .28, .07, tire=TIRE)
    m.lathe([(.16, -.03), (.16, .03)], "steel", (.16, -.64, .27), (90, 0, 0))
    m.ball(.16, -.64, .3, (.06, .06, .04), "red")
    for x in (-.24, .6):
        wheel(m, x, -.79, .2, .13, .055)

MANUAL = pose((.16, -.2), (.1, .23), -78, look=SIDE, s=1,
              armL=[(.3, .02), (.24, -.14)], armR=[(-.04, .0), (-.1, -.16)],
              legL=[(-.36, -.2), (-.42, -.58)], legR=[(-.4, -.18), (-.46, -.56)], toeL=(-1, .05), toeR=(-1, .05), handL="fist")

@folk("🦽", zwj=True, right=True)
def manual_wheelchair(c, tone, who):
    person(c, MANUAL, tone, who, **tail(who))
    m = Model(c)
    m.box(.12, -.38, 0, .56, .1, .4, "red", .04)
    m.box(.38, -.06, -.02, .08, .5, .36, "red", .03, (0, 0, -6))
    m.tube([(.4, .16, .16), (.43, .24, .16), (.58, .24, .16)], .038, "dark")
    m.tube([(-.16, -.38, .2), (-.34, -.5, .2), (-.42, -.7, .2), (-.66, -.72, .2)], .035, "steel")
    wheel(m, .22, -.42, .32, .47, .048, 10, rim="steel")
    wheel(m, .22, -.42, -.3, .47, .048)
    wheel(m, -.3, -.78, .22, .13, .045, 0)
    m.tube([(-.3, -.78, .2), (-.24, -.6, .2), (-.12, -.4, .2)], .03, "steel")


# ------------------------------------------------------------------ dancing

BALLET = pose((0, -.08), (0, .28), 0, s=.92, look=(-14, 0, 8),
              armL=[(.4, .4, .05), (.42, .72, .1)], armR=[(-.36, .1, .08), (-.68, .16, .12)],
              legL=[(.42, -.3), (.1, -.46)], legR=[(-.04, -.46), (-.04, -.8)], toeL=(-.75, -.6), toeR=(0, -1, .15), palmL=(-1, 0, 0), palmR=(0, 1, 0))

@everyone("🧑", "\u200d🩰")
def ballet(c, tone):
    person(c, BALLET, tone, "person", dict(top="pink", sleeve=0, legs="pink", leg=0, shoes="pink", low=-.02,
                                           skirt=("pink", (0, -.2), .16, .44, (11, .12))), style="bun")

FLAMENCO = pose((-.02, -.02), (-.08, .36), -28, s=.94, look=(-40, 4, 8),
                armL=[(.2, .36, .1), (.24, .66, .12)], armR=[(-.34, .16, .05), (-.52, -.06, .15)],
                legL=[(.2, -.4, .1), (.3, -.8, .1)], legR=[(-.14, -.36, -.02), (-.3, -.76, .2)], toeL=(.6, -.3, .6), toeR=(-1, -.3, .3), palmL=(-1, 0, 0))

@everyone("💃")
def woman_dancing(c, tone):
    person(c, FLAMENCO, tone, "woman", dict(top="red", sleeve=0, legs="red", leg=0, shoes="red"), style="long",
           hair="hairdark" if tone in ("skin0", "skin3") else None, hats=[("rose", "red")])
    def dress(P):                                         # a wide swirl in two tiers of folds, lifted on the right
        d = None
        for L, r1, n, dz in ((.4, .5, 9, .02), (.68, .84, 11, 0)):
            o, u = np.array((-.03, .06, 0)), unit((.2, -1, 0))
            t = (P-o)@u/L
            R = P-o-(t*L)[..., None]*u
            X, Z = R@np.cross(u, (0, 0, -1)), R[..., 2]*1.3
            a = np.arctan2(Z, X)
            r = np.interp(t, [0, .3, .7, 1, 1.4], [.19, .23+dz, .2+(r1-.2)*.55, r1, r1*1.3])*(1+.11*np.clip(t, 0, 1.2)**2*np.cos(n*a))
            e = smax((np.hypot(X, Z)-r)*.6, np.abs(t-.5)*L-L/2, .03)
            d = e if d is None else smin(d, e, .01)
        return d
    solid(c, "flamenco", dress, (-.95, -.95, -.7), (1.05, .15, .7), "red", .017)

DISCO = pose((.04, -.1), (.0, .3), 8, s=.95, look=(-16, 6, -4),
             armR=[(-.3, .5, .05), (-.42, .82, .05)], armL=[(.42, .2, .05), (.38, -.1, .1)],
             legL=[(.32, -.4), (.5, -.77)], legR=[(-.16, -.44), (-.38, -.77)], toeL=(.8, -.1, .5), toeR=(-.8, -.1, .5), handL="fist", handR="point", palmR=(1, 0, 0))

@everyone("🕺")
def man_dancing(c, tone):
    person(c, DISCO, tone, "man", dict(top="purple", sleeve=1.9, legs="purple", low=.1, shoes="white", patches=[("vee", "sun", .034), ("belt", "white", .036)]))

LEVITATE = pose((0, -.08), (0, .29), -14, s=.92, look=(-14, 0, 0),
                armL=[(.24, .04), (.2, -.2, -.02)], armR=[(-.24, .04), (-.2, -.2, -.02)],
                legL=[(.06, -.36), (.06, -.6)], legR=[(-.06, -.36), (-.06, -.6)], toeL=(.05, -1, .35), toeR=(-.05, -1, .35))

@everyone("🕴️")
def levitating(c, tone):
    person(c, LEVITATE, tone, "man", dict(top=SUIT, sleeve=1.9, legs=SUIT, low=.1, shoes="dark", patches=[("vee", "white", .034), ("tie", "red", .046)]),
           hair="hairdark", hats=[("fedora", SUIT), ("fedoraband", "red"), ("shades", "dark")])
    Model(c).ball(0, -.93, 0, (.34, .045, .2), "#6A7090")

BUNNY = pose((0, -.12), (0, .28), 0, s=.92,
             armL=[(.37, .08, .0), (.21, -.1, .1)], armR=[(-.37, .08, .0), (-.21, -.1, .1)],
             legL=[(.1, -.44), (.13, -.77)], legR=[(-.1, -.44), (-.11, -.77)], toeL=(.2, -.2, 1), toeR=(-.2, -.2, 1), handL="fist", handR="fist")

def bunnies(c, tones, who):
    for k, tone in zip((-1, 1), tones):
        with c.at(k*.47, -.1, .9):
            person(c, BUNNY, tone, who, dict(top="dark", sleeve=0, legs="dark", leg=0 if who == "woman" else .5, shoes="dark" if who != "woman" else "red"),
                   hats=[("ears", "dark"), ("ears_in", "pink")], hair="hair" if tone == "skin0" and k > 0 else None)

for _who, _sign in GENDERS.items():
    _p = {"person": "🧑", "man": "👨", "woman": "👩"}[_who]
    for _i, _a in enumerate(TONES):
        emoji("👯"+_a+_sign)(framed(lambda c, t=f"skin{_i}", w=_who: bunnies(c, (t, t), w)))
        for _j, _b in enumerate(TONES):
            if _i and _j and _i != _j:
                emoji(_p+_a+"\u200d🐰\u200d"+_p+_b)(framed(lambda c, t=(f"skin{_i}", f"skin{_j}"), w=_who: bunnies(c, t, w)))


# ------------------------------------------------------------------ climbing

ROCK = tint("#A08A72")
CLIMB = pose((.36, -.2), (.42, .2), -62, s=.9, look=(-48, 14, -6), head=(.46, .5, .05),
             armL=[(.2, .16, .3), (-.1, .22, .3)], armR=[(.14, .42, .15), (-.1, .64, .36)],
             legL=[(.02, -.14, .3), (-.14, -.42, .34)], legR=[(.2, -.48, .1), (.1, -.8, .1)], toeL=(-1, .1), toeR=(-1, .1), palmL=(0, 1, 0), palmR=(0, 1, 0))

CLIFF = poly((-.95, -.95), (-.2, -.95), (-.1, -.72), (-.26, -.5), (-.16, -.3), (-.32, -.05), (-.12, .1), (-.06, .3), (.1, .52), (.16, .8), (.06, .95), (-.95, .95), r=.05)
CLEFTS = [[(-1, .46), (-.7, .4), (-.36, .5), (.2, .44)], [(-.7, .4), (-.62, .1), (-.72, -.12)], [(-1, -.06), (-.72, -.12), (-.4, .0), (0, -.02)],
          [(-.5, -.05), (-.44, -.36), (-.56, -.6)], [(-1, -.5), (-.56, -.6), (-.3, -.46), (0, -.5)], [(-.3, .48), (-.22, .74), (-.32, 1)], [(-.62, -.6), (-.7, -.8), (-.64, -1)]]

def crag(P):
    d = sculpt.slab(CLIFF, .6, .09)(P)
    d = d - .035*np.sin(P[..., 0]*5+1)*np.cos(P[..., 1]*4.3)
    for line in CLEFTS:
        for a, b in zip(line, line[1:]):
            d = smax(d, -capsule3(P*(1, 1, .6), (*a, .18), (*b, .18), .03), .04)
    return d

@folk("🧗")
def climbing(c, tone, who):
    c.depth = -.3
    solid(c, "crag", crag, (-1, -1, -.5), (.2, 1, .5), ROCK, .02)
    c.depth = 0
    person(c, CLIMB, tone, who, dict(leg=.9, patches=[("belt", "red", .05)], gloves=None), hats=[("helmet", "red" if who != "man" else "orange")], **tail(who))
    m = Model(c)
    m.tube([(x, y, -.1) for x, y in spline([(.62, .98), (.6, .5), (.58, 0), (.64, -.5), (.6, -.98)])], .026, "red")


# ------------------------------------------------------------------ sport

FENCE = pose((.04, -.12), (.02, .28), -50, s=.95, look=(-58, 0, 0),
             armL=[(.36, .36, -.05), (.52, .66, .0)], armR=[(-.32, .2, .2), (-.56, .22, .2)],
             legL=[(.36, -.38), (.62, -.72)], legR=[(-.34, -.32), (-.42, -.74)], toeL=(.7, -.6, .3), toeR=(-1, .1, .2), handL="flat", handR="fist")

@emoji("🤺")
@framed
def fencing(c):
    person(c, FENCE, "white", "person", dict(top="white", sleeve=1.95, legs="white", low=.06, shoes="red", sole="white", gloves="white"),
           hats=[("hood", "white"), ("mask", SUIT)], style="none")
    m = Model(c)
    m.tube(spline([(-.6, .28, .24), (-.72, .56, .24), (-.86, .94, .24)]), [.03]*22+[.018]*7, "steel")
    m.ball(-.63, .34, .24, (.11, .05, .11), "gold", (0, 0, 22))


def water(c, y=-.6, rx=.92, ry=.24, key="pool", mat="water", foam=()):
    """An oval of water with ripples running out from the middle."""
    def field(P):
        x, z = P[..., 0], P[..., 2]
        r = np.hypot(x/rx, z/.5)
        lift = .035*np.cos(r*17)*np.clip(1.15-r, 0, 1)*np.clip(r*3, 0, 1) + .02*np.sin(x*7+z*5)
        return smax(ellipsoid(P-np.stack([0*x, lift, 0*x], -1), (0, y, 0), (rx, ry, .5)), P[..., 1]-lift-y-ry*.35, .05)
    # tipped towards us so the surface shows
    M = np.eye(4)
    M[:3, :3] = rotation(0, -26, 0)
    M[:3, 3] = np.array((0, y, 0)) - M[:3, :3]@np.array((0, y, 0))
    solid(c, (key, y, rx, ry), field, (-1, y-ry-.1, -.6), (1, y+ry+.1, .6), mat, .018, M)
    for k, a0, a1 in foam:                                 # curved lines of foam on the surface
        t = np.linspace(a0, a1, 24)
        q = np.stack([k*rx*np.cos(t), 0*t + ry*.35 + .0*t, -k*.5*np.sin(t)], -1)
        r = np.hypot(k*np.cos(t), k*np.sin(t))
        q[:, 1] += .035*np.cos(r*17)*np.clip(1.15-r, 0, 1) + .02*np.sin(q[:, 0]*7+q[:, 2]*5)
        q = (q+(0, y, 0))@M[:3, :3].T + M[:3, 3]
        Model(c).tube([tuple(v) for v in q], list(.004+.024*np.sin(np.linspace(0, np.pi, 24))), "white")


HORSE = tint("#9C5A34")

def horse(c):
    def body(P):
        def limb(pts, r):
            d = capsule3(P, pts[0], pts[1], r[0], r[1])
            for i in range(1, len(pts)-1):
                d = smin(d, capsule3(P, pts[i], pts[i+1], r[i], r[i+1]), .02)
            return d
        d = smin(ellipsoid(P, (-.12, -.12, 0), (.32, .23, .2)), ellipsoid(P, (.32, -.08, 0), (.27, .24, .2)), .15)
        d = smin(d, capsule3(P, (-.3, -.02, 0), (-.58, .28, 0), .17, .105), .1)
        d = smin(d, capsule3(P, (-.6, .27, 0), (-.82, .04, 0), .105, .072), .05)
        for k in (-1, 1):
            d = smin(d, capsule3(P, (-.54, .36, k*.05), (-.53, .47, k*.06), .045, .012), .02)
        for pts, r in ((((-.3, -.2, .1), (-.56, -.38, .12), (-.78, -.36, .12)), (.12, .062, .05)),
                       (((-.26, -.2, -.1), (-.46, -.5, -.12), (-.34, -.72, -.12)), (.12, .062, .05)),
                       (((.42, -.14, .1), (.5, -.46, .12), (.78, -.62, .12)), (.15, .068, .05)),
                       (((.38, -.14, -.1), (.28, -.48, -.12), (.44, -.74, -.12)), (.15, .068, .05))):
            d = smin(d, limb(pts, r), _far(P, pts[0]))
        return d
    def hooves(P):
        d = None
        for a, b in (((-.8, -.36, .12), (-.9, -.38, .12)), ((-.335, -.73, -.12), (-.28, -.82, -.12)), ((.8, -.63, .12), (.89, -.69, .12)), ((.45, -.75, -.12), (.53, -.83, -.12))):
            e = capsule3(P, a, b, .056, .066)
            d = e if d is None else np.minimum(d, e)
        return d
    def hair(P):
        d = None
        for a, b, r, q in (((-.55, .44, 0), (-.42, .3, 0), .07, .075), ((-.42, .3, 0), (-.22, .1, 0), .075, .06), ((-.58, .46, 0), (-.68, .34, .02), .05, .03),
                           ((.55, .06, 0), (.74, .1, 0), .06, .09), ((.74, .1, 0), (.95, -.1, 0), .09, .02)):
            e = capsule3(P, a, b, r, q)
            d = e if d is None else smin(d, e, .04)
        return d
    solid(c, "horse", body, (-1, -.95, -.35), (.98, .6, .35), HORSE, .017)
    solid(c, "hooves", hooves, (-1, -.95, -.3), (1, -.2, .3), "hairdark", .014)
    solid(c, "mane", hair, (-.8, -.2, -.2), (1, .6, .2), "hairdark", .016)

def _far(P, q):
    t = np.clip((np.linalg.norm(P-np.array(q), axis=-1)-.14)/.12, 0, 1)
    return .07 - .06*t

JOCKEY = pose((.22, .22), (.0, .46), -78, look=SIDE, s=.72, head=(-.1, .67),
              armL=[(-.1, .24), (-.28, .22)], armR=[(-.14, .28), (-.3, .26)],
              legL=[(-.06, .04, .24), (.12, -.2, .26)], legR=[(-.06, .06, -.2), (.12, -.2, -.2)], toeL=(-1, .1), toeR=(-1, .1), handL="fist", handR="fist")

@everyone("🏇")
def horse_racing(c, tone):
    horse(c)
    solid(c, "saddlecloth", lambda P: smax(smin(ellipsoid(P, (-.12, -.12, 0), (.345, .255, .225)), ellipsoid(P, (.32, -.08, 0), (.295, .265, .225)), .15),
                                           np.maximum(np.abs(P[..., 0]-.12)-.17, -.16-P[..., 1]), .02), (-.2, -.3, -.3), (.45, .25, .3), "blue", .014)
    person(c, JOCKEY, tone, "man", dict(top="red", sleeve=1.9, legs="white", leg=1.4, shoes="dark", socks=("dark", 1.2, 2), patches=[("stripe", "sun", .036)]), hats=[("helmet", "sun")])
    Model(c).tube(spline([(-.28, .2, .17), (-.5, .06, .16), (-.76, .1, .1)]), .018, "dark")

SKI = pose((.2, .0), (-.08, .28), -66, look=(-56, 0, 0), s=.95, head=(-.2, .54), spine=(.08, .18),
           armL=[(.02, -.04, .3), (-.3, .02, .3)], armR=[(-.3, .16), (-.48, .1)],
           legL=[(-.08, -.24), (.16, -.46, .2)], legR=[(-.2, -.28), (-.06, -.56, -.14)], toeL=(-1, -.6), toeR=(-1, -.6), handL="fist", handR="fist")

@emoji("⛷️")
@framed
def skier(c):
    person(c, SKI, "skin0", "man", dict(top="red", sleeve=1.95, legs=DENIM, low=.08, shoes="sun", gloves="sun"), hats=[("helmet", "red"), ("goggles", "dark")], style="none")
    m = Model(c)
    for x, y, z in ((.13, -.6, .2), (-.14, -.7, -.14)):
        d = unit((-.86, -.5))
        pts = [(x+d[0]*t, y+d[1]*t+up, z) for t, up in ((-.92, 0), (.62, 0), (.75, .03), (.84, .09))]
        solid(c, ("ski", x), lambda P, p=pts: np.min([sculpt.capsule3(P*(1, 1, .5), np.array(a)*(1, 1, .5), np.array(b)*(1, 1, .5), .042) for a, b in zip(p, p[1:])], 0),
              (-1.05, -1.1, z-.2), (1.05, .1, z+.2), "water", .014)
    m.tube([(-.34, .12, .32), (.68, .1, .36)], .022, "steel")
    m.ball(.64, .1, .36, (.03, .09, .09), "red")
    m.tube([(-.5, .2, -.1), (-.62, -.2, -.1), (-.7, -.6, -.1)], .022, "steel")

BOARDER = pose((.04, -.2), (-.02, .16), -22, s=1, look=(-34, -4, 6),
               armL=[(.32, .14, .1), (.56, -.04, .15)], armR=[(-.34, .08, .1), (-.54, -.12, .2)],
               legL=[(.32, -.3, .2), (.26, -.56, .05)], legR=[(-.26, -.42, .25), (-.24, -.74, .05)], toeL=(-.2, -.3, 1), toeR=(-.3, -.3, 1))

def board(c, key, a, b, w, mat, stripe=None, z=.05, tilt=50, lift=.12):
    """Surf or snow board from tail b to nose a, tipped so that its deck shows."""
    a, b = np.array(a, float), np.array(b, float)
    L, mid = np.hypot(*(b-a)), (a+b)/2
    M = np.eye(4)
    M[:3, :3] = rotation(roll=np.degrees(np.arctan2(*(b-a)[::-1])))@rotation(pitch=-tilt)
    M[:3, 3] = (*mid, z)
    def field(P, r=0, only=None):                          # x along, z across, y up
        x = P[..., 0]
        bend = lift*np.clip(np.abs(x)/(L/2), 0, 1)**4
        q = np.stack([x, (P[..., 1]-bend)*4, P[..., 2]], -1)
        if key[0] == "snow":
            d = capsule3(q, (-L/2+w, 0, 0), (L/2-w, 0, 0), w)
        else:
            half = w*np.sqrt(np.clip(1 - (np.abs(x + .1*L)/(L*np.where(x < -.1*L, .4, .6)))**2.3, .0001, 1))
            d = np.hypot(np.abs(q[..., 2])*w/half, q[..., 1])-w
        return d/2.2
    solid(c, key, field, (-L/2-.05, -.15, -w-.1), (L/2+.05, .3, w+.1), mat, (.014, .009, .014), M)
    if stripe:
        def band(P):
            x = P[..., 0]
            bend = lift*np.clip(np.abs(x)/(L/2), 0, 1)**4
            return np.maximum(smax(field(P)-.012, np.abs(np.abs(P[..., 2]) - .3*w)-.12*w, .008), bend-P[..., 1])
        solid(c, (*key, "stripe"), band, (-L/2-.05, -.15, -w-.1), (L/2+.05, .3, w+.1), stripe, (.014, .009, .01), M)

@everyone("🏂")
def snowboarder(c, tone):
    person(c, BOARDER, tone, "man", dict(top="blue", sleeve=1.95, legs="indigo", low=.1, shoes="red", gloves="red", patches=[("vest", "dark", .05)]), style="none",
           hats=[("helmet", "red"), ("goggles", "dark")])
    board(c, ("snow",), (-.86, -.92), (.86, -.5), .2, "orange", z=.1)

GOLF = pose((.02, -.1), (-.02, .3), -40, look=(-66, 0, 0), s=.95, head=(.0, .6),
            armL=[(-.12, .46, .36), (-.4, .62, .2)], armR=[(-.36, .4, .1), (-.42, .56, .15)],
            legL=[(.2, -.42), (.36, -.72)], legR=[(-.12, -.44), (-.12, -.78)], toeL=(-.4, -.9), toeR=(-1, -.1, .3), handL="fist", handR="fist", palmL=(0, 1, 0))

@folk("🏌️")
def golfing(c, tone, who):
    person(c, GOLF, tone, who, dict(legs="white" if who == "woman" else tint("#C9A06A")), hats=[("cap", "red" if who != "woman" else "white")], **tail(who))
    m = Model(c)
    m.tube([(-.5, .74, .1), (-.38, .66, .1), (.82, .1, -.32)], .024, "steel")
    m.ball(.86, .06, -.3, (.1, .06, .07), "dark", (0, 0, -60))
    m.tube([(-.52, .75, .1), (-.3, .62, .02)], .034, "dark")

SURF = pose((.06, -.14), (-.06, .2), -40, look=(-54, 0, 4), s=.92,
            armL=[(.2, .3, .15), (.52, .46, .15)], armR=[(-.36, .22, .1), (-.66, .14, .1)],
            legL=[(.3, -.28, .15), (.36, -.52, .1)], legR=[(-.24, -.36, .2), (-.2, -.72, .1)], toeL=(-.6, -.5, .8), toeR=(-.7, -.5, .8), palmL=(0, 1, 0), palmR=(0, 1, 0))

@folk("🏄")
def surfing(c, tone, who):
    def wave(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        top = -.74 + .42*np.exp(-((x-.62)/.34)**2) + .02*np.sin(x*15)
        return smax(smax((y-top)*.8, np.abs(z)-.12, .05), smax(-.95-y, np.abs(x)-.95, .12), .1)
    with c.at(0, 0):
        c.depth = -.35
        solid(c, "wave", wave, (-1, -1, -.2), (1, .2, .2), "water")
        c.depth = 0
    suit = {"person": dict(top="purple", legs="purple", leg=.7), "man": dict(top="green", legs="green", leg=.7), "woman": dict(top="blue", legs="blue", leg=.4)}[who]
    person(c, SURF, tone, who, dict(suit, shoes=None), **tail(who, "streak"))
    board(c, ("surf",), (-.93, -.86), (.86, -.4), .24, "orange", "white", z=.1)

ROW = pose((-.1, -.4), (-.02, .06), 72, look=(60, 0, 0), s=1.08,
           armR=[(.12, -.14, .36), (.36, -.2, .36)], armL=[(.2, -.12), (.4, -.16)], handL="fist", handR="fist")

@folk("🚣")
def rowing(c, tone, who):
    person(c, ROW, tone, who, dict(shoes=None, patches=[("vest", "orange", .05)]), hats=[("cap", "sun")] if who != "person" else [], **tail(who))
    def hull(P, grow=0):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        rim = -.42 + .1*np.abs(x)**2.5
        w = .34*np.clip(1-np.abs(x/.95)**2.6, .0, 1)*np.clip(1.15-(rim-y)*1.2, .3, 1.2) + .01
        keel = -.86 + .3*np.clip(np.abs(x)-.45, 0, 1)**1.4
        return smax(smax((np.abs(z)-w)*.7, y-rim, .015), smax((keel-y)*.8, (np.abs(x)-.94+(rim-y)*.3)*.9, .05), .05), rim
    c.depth = -.1
    water(c, -.8, .95, .16, "lake")
    c.depth = 0
    solid(c, "hull", lambda P: smax(hull(P)[0], -smax(hull(P)[0]+.05, -9+0*P[..., 0], .01), .01), (-1, -.95, -.45), (1, -.2, .45), "red", .016)
    solid(c, "gunwale", lambda P: smax(hull(P*(1, 1, 1)+(0, -.02, 0))[0]-.018, np.abs(P[..., 1]-hull(P)[1])-.035, .015), (-1, -.55, -.45), (1, -.2, .45), "crust", .015)
    m = Model(c)
    m.tube([(.5, -.02, .45), (.36, -.2, .45), (.02, -.6, .48)], .032, "cheese")
    solid(c, "blade", lambda P: roundbox((P-(-.06, -.7, .48))@rotation(roll=-40), (0, 0, 0), (.09, .17, .025), .024), (-.4, -1, .3), (.3, -.4, .6), "cheese", .012)
    m.ball(.38, -.18, .45, .001, "cheese")

SWIM = pose((.72, -.66), (.0, -.16), (-.2, -.7, .7), look=(-46, -8, 24), s=1.25, wide=1.15, head=(-.38, -.16, .15),
            armL=[(.34, .3, .1), (-.02, .56, .15)], armR=[(-.4, -.5, .1), (-.7, -.55, .1)], palmL=(-.3, -1, 0))

@folk("🏊")
def swimming(c, tone, who):
    J = SWIM
    person(c, J, tone, who, dict(top={"person": "purple", "man": None, "woman": "blue"}[who], sleeve=0, legs=None),
           hats=[("swim", {"person": "purple", "man": "green", "woman": "pink"}[who]), ("strap", "dark"), ("shades", "dark")], style="none")
    c.depth = .3
    water(c, -.66, .97, .3, "sea", foam=((.8, 3.4, 4.6), (.62, 4.0, 5.6), (.84, 5.1, 6.1)))
    c.depth = 0

BALL = pose((.14, -.06), (-.04, .3), -66, look=(-60, -6, 0), s=.95, head=(-.14, .58),
            armL=[(-.02, .02, .3), (-.38, -.02, .3)], armR=[(.2, .3, -.3), (.4, .1, -.3)],
            legL=[(.4, -.32), (.7, -.62)], legR=[(-.2, -.36), (-.24, -.76)], toeL=(-.4, -.95), toeR=(-1, .05), palmL=(0, 0, 1))

def basketball(c, x, y, z, r):
    m = Model(c, x, y, z, (16, 24, -14), r)
    m.ball(0, 0, 0, 1, "orange")
    for rot in ((0, 0, 0), (90, 0, 0)):
        m.ring(0, 0, 0, .99, .045, "dark", rot)
    for k in (-1, 1):
        m.tube([(k*(.45+.42*t*t), .89*np.sin(t*1.45)*np.cos(0), np.sqrt(max(0, 1-(.45+.42*t*t)**2-(.89*np.sin(t*1.45))**2))) for t in np.linspace(-.72, .72, 24)], .045, "dark")

@folk("⛹️")
def bouncing_ball(c, tone, who):
    col = CLOTHES[who]
    person(c, BALL, tone, who, dict(sleeve=0, legs=col, leg=.75, low=.04, shoes="red", sole="white", socks=("white", 1.6, 2)),
           hats=[("band", "white")], **tail(who))
    basketball(c, -.64, -.46, .3, .25)

LIFT = pose((0, -.36), (0, .04), 0, s=.95,
            armL=[(.42, .3, .02), (.4, .62, .05)], armR=[(-.42, .3, .02), (-.4, .62, .05)],
            legL=[(.42, -.38, .3), (.33, -.78, .12)], legR=[(-.42, -.38, .3), (-.33, -.78, .12)], toeL=(.5, -.15, 1), toeR=(-.5, -.15, 1), handL="fist", handR="fist")

@folk("🏋️")
def lifting_weights(c, tone, who):
    person(c, LIFT, tone, who, dict(sleeve=0, legs=CLOTHES[who], leg=.55, low=.05, shoes="red", sole="white"), **tail(who, "bun"))
    m = Model(c, 0, .7, .06, (0, 0, 0))
    m.tube([(-.94, 0, 0), (.94, 0, 0)], .03, "steel")
    for k in (-1, 1):
        for x, r, w in ((.62, .34, .07), (.78, .27, .07), (.9, .17, .05)):
            m.lathe([(r*.9, -w), (r, -w*.6), (r, w*.6), (r*.9, w)], TIRE if r != .27 else "red", (k*x, 0, 0), (0, 0, 90))

def bicycle(c, frame, y=0):
    m = Model(c)
    A, B = (-.56, -.54), (.56, -.54)
    for x, _ in (A, B):
        wheel(m, x, _, 0, .4, .042, 8)
    bb, seat, bars = (.06, -.52, 0), (.28, .02, 0), (-.36, .0, 0)
    for a, b in ((bb, seat), (bb, (-.38, -.08, 0)), ((.25, -.06, 0), bars), ((*B, 0), (.25, -.06, 0)), ((*B, 0), bb), ((*A, 0), bars)):
        m.tube([a, b], .036, frame)
    m.tube([(.28, .0, 0), (.3, .07, 0)], .03, "steel")
    m.ball(.3, .09, 0, (.14, .045, .1), "dark")
    m.tube([bars, (-.38, .1, 0), (-.5, .12, .1), (-.54, .06, .16)], .034, "dark")
    m.lathe([(.12, -.02), (.12, .02)], "steel", (.06, -.52, .06), (90, 0, 0))
    m.tube([(.06, -.52, .1), (.0, -.7, .14)], .024, "dark")

RIDE = pose((.3, .2), (-.1, .42), -76, look=(-62, -4, 0), s=.86, spine=(.12, .37), head=(-.24, .64),
            armL=[(-.22, .2, .25), (-.44, .12, .22)], armR=[(-.28, .22, -.2), (-.48, .14, -.2)],
            legL=[(-.12, -.1, .22), (.04, -.52, .2)], legR=[(-.08, .0, -.2), (.1, -.34, -.18)], toeL=(-1, -.35), toeR=(-1, -.2), handL="fist", handR="fist")

@folk("🚴")
def biking(c, tone, who):
    bicycle(c, "red")
    person(c, RIDE, tone, who, dict(sleeve=.7, legs="dark", leg=.8, shoes="white", low=.04), hats=[("helmet", "sun")], **tail(who))

@folk("🚵")
def mountain_biking(c, tone, who):
    c.depth = -.7
    def peaks(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        d = None
        for px, py, sl, sr, dz in ((.42, .92, 1.1, 1.45, 0), (-.52, .5, 1.5, 1.1, .14)):
            h = py - np.where(x < px, (px-x)*sl, (x-px)*sr)
            f = np.maximum(y-h, 0)*0 + (y-h)*.6
            e = smax(f, np.abs(z-dz) - .06 - .12*np.clip(py-y, 0, 1) + .1*np.abs(np.sin((x-px)*5+y*2))*np.clip(py-y, 0, .4), .04)
            d = e if d is None else np.minimum(d, e)
        return smax(d, sculpt.roundbox(P, (0, 0, 0), (.95, .95, .6), .12), .03)
    solid(c, "peaks", peaks, (-1, -1, -.4), (1, 1, .5), ROCK, .02)
    solid(c, "snowcaps", lambda P: smax(peaks(P)-.014, np.where(P[..., 0] < -.08, .24, .56)+.05*np.sin(P[..., 0]*30)-P[..., 1], .01), (-1, .1, -.4), (1, 1, .5), "white", .016)
    c.depth = 0
    solid(c, "trail", lambda P: smax(sculpt.roundbox(P, (0, -.6, -.1), (.95, .35, .45), .12), (P[..., 1]+.84-.02*np.sin(P[..., 0]*9)), .05), (-1, -1, -.6), (1, -.7, .5), tint("#7FA850"), .018)
    with c.at(0, .02, .94):
        bicycle(c, "sun")
        person(c, RIDE, tone, who, dict(sleeve=.7, legs="indigo", leg=.9, shoes="red", low=.04), hats=[("helmet", "red")], **tail(who))

CART = pose((.08, .12), (.12, -.26), 0, look=(0, 0, 176), s=.92,
            armR=[(.34, -.5, .05), (.36, -.8, .08)], armL=[(-.12, -.5, .05), (-.14, -.8, .08)],
            legR=[(.4, .42), (.72, .72)], legL=[(-.32, .16), (-.74, .2)], toeR=(.75, .65), toeL=(-1, .1), palmL=(1, 0, 0), palmR=(-1, 0, 0))

@folk("🤸")
def cartwheeling(c, tone, who):
    person(c, CART, tone, who, dict(sleeve=.7, legs=DENIM, leg=.6, low=-.02, shoes="red", sole="white"), **tail(who, "bun"))

GRAPPLE = pose((-.6, -.12), (-.38, .2), 66, look=(58, 4, 0), s=.86, spine=(-.52, .07), head=(-.3, .46),
               armR=[(-.2, .0, .25), (.12, .02, .25)], armL=[(-.12, .14, -.2), (.1, .22, -.2)],
               legR=[(-.32, -.38, .2), (-.5, -.76, .16)], legL=[(-.52, -.42, -.15), (-.8, -.7, -.15)], toeR=(1, .05), toeL=(.8, -.5), palmR=(0, 1, 0), palmL=(0, 1, 0))
RIVAL = {"person": "orange", "man": "red", "woman": "red"}

def wrestlers(c, tones, who):
    for k, tone, col in ((1, tones[0], CLOTHES[who]), (-1, tones[1], RIVAL[who])):
        with c.at(0, 0, sx=k):
            c.depth = (k-1)*.12
            person(c, GRAPPLE, tone, who, dict(top=col, sleeve=0, legs=col, leg=.6, low=.05, shoes=col, socks=("white", 1.5, 2)),
                   hair="hair" if tone == "skin0" and k < 0 else None, **tail(who))
    c.depth = 0

for _who, _sign in GENDERS.items():
    _p = {"person": "🧑", "man": "👨", "woman": "👩"}[_who]
    for _i, _a in enumerate(TONES):
        emoji("🤼"+_a+_sign)(framed(lambda c, t=f"skin{_i}", w=_who: wrestlers(c, (t, t), w)))
        for _j, _b in enumerate(TONES):
            if _i and _j and _i != _j:
                emoji(_p+_a+"\u200d🫯\u200d"+_p+_b)(framed(lambda c, t=(f"skin{_i}", f"skin{_j}"), w=_who: wrestlers(c, t, w)))

POLO = pose((.02, -.66), (.0, -.02), -14, look=(-28, 6, 0), s=1.25, wide=1.45, cut=-.72,
            armR=[(-.48, .08, .1), (-.62, .42, .1)], armL=[(.5, .1, .1), (.68, .42, .1)], palmL=(-1, 0, 0), palmR=(1, 0, 0))

@folk("🤽")
def water_polo(c, tone, who):
    person(c, POLO, tone, who, dict(top={"person": "purple", "man": None, "woman": "blue"}[who], sleeve=0, legs=None),
           hats=[("swim", {"person": "purple", "man": "green", "woman": "pink"}[who])], style="none")
    m = Model(c, -.68, .68, .16, (20, 30, 20), .24)
    m.ball(0, 0, 0, 1, "sun")
    for rot in ((0, 0, 0), (90, 0, 0), (0, 0, 90)):
        m.ring(0, 0, 0, .98, .05, "orange", rot)
    water(c, -.72, .92, .24, foam=((.45, 3.5, 5.0), (.7, 4.2, 5.9), (.72, 2.9, 3.8)))

THROW = pose((.02, -.06), (.04, .3), 14, look=(4, 4, -6), s=.92, head=(.08, .58),
             armR=[(-.34, .36), (-.54, .6)], armL=[(.4, .38), (.66, .52)],
             legL=[(.16, -.4, .1), (.3, -.76)], legR=[(-.34, -.24), (-.68, -.36)], toeL=(.3, -.95, .3), toeR=(-.4, .9, 0), palmL=(0, 1, 0))

@folk("🤾")
def handball(c, tone, who):
    person(c, THROW, tone, who, dict(sleeve=.6, legs="white", leg=.6, low=.02, shoes="red", sole="white", patches=[("bib", "white", .034)]), **tail(who, "streak"))
    Model(c).ball(-.68, .74, .05, .19, "orange")

JUGGLE = pose((0, -.95), (0, -.38), 0, s=1.35, wide=1.35, cut=-.93, head=(0, .08),
              armL=[(.52, -.78, .1), (.66, -.42, .3)], armR=[(-.52, -.78, .1), (-.66, -.42, .3)], palmL=(1, 0, 0), palmR=(-1, 0, 0))

@folk("🤹")
def juggling(c, tone, who):
    person(c, JUGGLE, tone, who, dict(sleeve=1.8, legs=None, low=9, patches=[("vee", "white", .036)]), hats=[("bowler", SUIT), ("bowband", "red")])
    m = Model(c)
    for x, y, col in ((-.76, .1, "sun"), (.62, .72, "blue"), (.8, .08, "red")):
        m.ball(x, y, .3, .16, col)


# ------------------------------------------------------------------ resting

LOTUS = pose((0, -.46), (0, -.02), 0, s=1.12,
             armL=[(.36, -.26, .06), (.54, -.5, .24)], armR=[(-.36, -.26, .06), (-.54, -.5, .24)],
             legL=[(.56, -.62, .16), (-.06, -.74, .34)], legR=[(-.56, -.62, .16), (.06, -.72, .24)], toeL=(-1, .15, .2), toeR=(1, .15, .2), palmL=(1, .3, 0), palmR=(-1, .3, 0))

@folk("🧘")
def lotus(c, tone, who):
    person(c, LOTUS, tone, who, dict(sleeve=0, shoes=None, leg=1.7, legs="white" if who == "man" else "indigo"), **tail(who, "bun"))

BATHE = pose((.1, -.4), (-.4, -.06), 62, look=(48, 8, 14), s=1.15, head=(-.5, .3),
             armR=[(-.12, -.06, .3), (.1, .0, .34)], armL=[(-.3, -.2, -.1), (-.1, -.2, -.1)], legL=[(.4, .04, 0), (.6, -.3, 0)], legR=[(.4, .04, 0), (.6, -.3, 0)])

@everyone("🛀")
def bathing(c, tone):
    person(c, BATHE, tone, "person", dict(top=None, legs=None, shoes=None), hats=[("shower", "green")], style="none")
    def tub(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        t = np.clip((y+.8)/.75, 0, 1)
        w = .62 + .28*t**.6
        out = smax((np.sqrt((np.abs(x)/w)**2.6 + (np.abs(z)/(.62*w))**2.6 + 1e-9)**(1/1.3)-1)*.4, np.abs(y+.44)-.36, .1)
        rim = np.abs(np.sqrt((x/.9)**2+(z/.56)**2)-1)*.5
        return smin(out, np.hypot(rim, y+.08)-.05, .03)
    solid(c, "tub", tub, (-1, -.9, -.7), (1, .1, .7), "white", .02)
    m = Model(c)
    rng = np.random.RandomState(3)
    for i in range(34):
        x = -.8+1.6*i/33
        m.ball(x, -.01+.05*rng.rand(), .0+.4*np.sqrt(max(0, 1-(x/.86)**2))*rng.rand(), .09+.05*rng.rand(), "paper")
    for x in (-.5, .5):
        m.ball(x, -.86, .3, (.1, .07, .1), "gold")
        m.tube([(x, -.72, .28), (x*1.12, -.82, .3)], .055, "gold")
    m.tube(spline([(.8, -.1, -.3), (.8, .4, -.3), (.76, .72, -.3), (.6, .82, -.28), (.46, .74, -.25)]), .036, "steel")
    m.lathe([(.05, .1), (.07, .04), (.18, -.05), (.17, -.08)], "steel", (.42, .7, -.24), (0, 0, -24))

BED = tint("#A8683C")

@everyone("🛌")
def in_bed(c, tone):
    m = Model(c, rot=(14, -14, 0))
    m.box(-.86, -.1, 0, .13, 1.06, 1.1, BED, .05)
    m.box(.86, -.36, 0, .12, .6, 1.1, BED, .05)
    m.box(0, -.52, 0, 1.7, .16, 1.0, BED, .03)
    m.box(0, -.34, 0, 1.62, .24, .98, "white", .09)
    for x in (-.84, .84):
        m.box(x, -.72, .42, .12, .3, .12, BED, .03)
    J = pose((.3, -.06), (-.18, -.06), 0, look=(6, 8, 84), s=1.02, head=(-.42, .0, .2), armL=[(0, 0, .2), (.2, 0, .2)])
    m.ball(-.56, -.12, .06, (.22, .16, .42), "paper", (0, 0, -8))
    head(c, J, tone, style="medium" if False else "short")
    def quilt(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        body = np.interp(x, [-.3, -.1, .3, .62, .78], [.2, .24, .2, .24, .12])
        top = -.2 + (body+.02)*np.sqrt(np.clip(1-(z/.5)**2, 0, 1)) + .012*np.sin(x*14+z*6)
        d = smax((y-top)*.75, -.44-y, .05)
        return smax(smax(d, np.abs(x-.24)-.54, .06), np.abs(z)-.52, .06)
    M = np.eye(4)
    M[:3, :3] = rotation(-14, -14, 0)
    solid(c, "quilt", quilt, (-.4, -.6, -.6), (.9, .2, .6), "blue", .018, M)
    solid(c, "turnover", lambda P: smax(np.abs(quilt(P+(0, 0, 0))-.012)-.02, np.abs(P[..., 0]+.26)-.09, .02), (-.5, -.6, -.65), (0, .2, .65), "white", .015, M)
