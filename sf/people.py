"""The plain blue bust in all its frames and with its badges; heads, faces and hands."""
from emoji.body import EAR                                     # noqa: F401
from emoji.hands import BACK as AWAY, DOWN as DOWNWARD, FRONT, LEFT as LEFTWARD, RIGHT as RIGHTWARD, UP as UPWARD, hold, both as both_hands      # noqa: F401
from emoji.people import SHADE, _shadow_bust
from emojikit.parts import *                                   # noqa: F401,F403
from emojikit.people import _torso, flat_distance
from emojikit.signs import man
from emojikit.figure import solid
from . import SHAPES, SKY, badged, family, flat, resolve, symbol, when
from .kit import *                                             # noqa: F401,F403
from .kit import paint
from .shapes import FORMS, dashes

PALE = T("#A9B9DE", "#7488BA", "#DCE5F8", "#54689C")
TILT = (-7, 9, 0)


def shade(c, x=0, y=0, s=1.0, z=0.0, mat=SHADE):
    """The bust of the 👤 emoji, its cut-off base at y - .93 s."""
    c.depth += z
    with c.at(x, y, s):
        _shadow_bust(c, mat)
    c.depth -= z


def waves(m, x, y, radii, a0, a1, mat="blue", r=.05, z=0):
    for q in radii:
        m.tube([(a, b, z) for a, b in arc(x, y, q, q, a0, a1)], r, paint(mat))


# ---------------------------------------------------------------- a bust cut off by its frame

def crop(c, form, color="blue", dashed=False, tilt=TILT, s=1.04, bare=False, m=None, inner=None, mat=SHADE, y=0.0, size=1.0, back=SKY, edge=.15, at=None):
    m = m or Gear(c, 0, 0, 0, tilt, s)
    if not bare:
        m.slab(dashes(form, 12, edge, .62) if dashed else form.difference(form.buffer(-edge)), .3, paint(color), z=.02, bevel=.07)
        if not dashed:
            m.slab(form.buffer(-.06), .12, paint(back), bevel=.02)
    inner = inner or form.buffer(-edge-(.05 if dashed else .0))
    x0, y0, x1, y1 = inner.bounds
    h = y1-y0
    k = min(h/1.62, (x1-x0)/1.42)*size
    dx, dy = at or ((x0+x1)/2, min(y1-.13*h-.71*k+y, y0+.9*k))
    torso = _torso()

    def f(P):
        Q = (P-np.array((dx, dy, .06)))/k*(1, 1, 1.7)
        d = smin(ellipsoid(Q, (0, .24, 0), (.43, .47, .42)), capsule3(Q, (0, .05, -.05), (0, -.6, -.05), .155), .02)
        d = smin(d, torso(Q), .03)
        return smax(smax(d*k, flat_distance(inner, P), .02), .03-P[..., 2], .01)
    m.clay(f, (x0-.04, y0-.04, 0), (x1+.04, y1+.04, .06+.5*k), mat, .02)
    return m


CIRCLE = disc(.92)
SQUARE = rbox(-.84, -.84, .84, .84, .24)
RECT = rbox(-.96, -.74, .96, .74, .2)
symbol("person.crop.circle")(lambda c: crop(c, CIRCLE))
symbol("person.crop.square")(lambda c: crop(c, SQUARE))
symbol("person.crop.rectangle")(lambda c: crop(c, RECT, size=1.1))
symbol("person.crop.circle.dashed")(lambda c: crop(c, CIRCLE, dashed=True))
symbol("person.crop.circle.badge.exclam")(lambda c: badged(c, "person.crop.circle", "exclamationmark"))


def plain_badge(c, color="green"):
    m = Model(c, .54, -.54, .8, (-5, 8, 0), .42)
    m.slab(ell(0, 0, 1), .3, "white", bevel=.08)
    m.slab(ell(0, 0, .86), .3, paint(color), z=.08, bevel=.08)


@symbol("person.crop.circle.badge.moon")
def resting(c):
    base(c, resolve("person.crop.circle"))
    badge(c, moved(ell(0, 0, .62).difference(ell(.3, .2, .52)), -.06, 0), "indigo")


@symbol("person.crop.circle.badge")
def with_dot(c):
    base(c, resolve("person.crop.circle"))
    plain_badge(c)


@symbol("person.2.badge")
def pair_with_dot(c):
    base(c, "👥")
    plain_badge(c)


@symbol("person.crop.badge.magnifyingglass")
def looked_up(c):
    draw(c, resolve("person.crop.circle"), .1, .1, .88)
    m = Gear(c, -.5, -.46, .9, (0, 0, -42), .56)
    m.slab(ell(0, 0, .72), .3, "white", z=-.1, bevel=.08)
    m.rod((0, -.6, 0), (0, -1.2, 0), .15, "red")
    m.slab(ringed(0, 0, .5, .17), .3, "steel", z=.06, bevel=.08)
    m.slab(ell(0, 0, .46), .1, "water", z=.06, bevel=.02)


@symbol("person.crop.circle.dashed.circle")
def dashed_in_circle(c):
    glyph(c, ringed(0, 0, .88, .13), "blue")
    crop(c, CIRCLE, dashed=True, s=.72, edge=.17)


@symbol("person.crop.artframe")
def framed_portrait(c):
    m = Gear(c, 0, 0, 0, (4, -14, 0), 1)
    g = rbox(-.74, -.94, .74, .94, .03)
    m.slab(g.difference(rbox(-.56, -.76, .56, .76, .01)), .3, "gold", bevel=.08)
    m.slab(rbox(-.6, -.8, .6, .8, .01), .1, "white", z=-.04, bevel=.01)
    f = rbox(-.4, -.6, .4, .6, .02)
    m.slab(f, .06, paint(SKY), z=.02, bevel=.01)
    crop(c, f, bare=True, m=m, inner=f)


@symbol("person.crop.rectangle.stack")
def stack_of_cards(c):
    m = crop(c, rbox(-.92, -.88, .92, .52, .18))
    for w, y, z in ((.74, .72, -.05), (.56, .92, -.1)):
        m.slab(rbox(-w, y-.055, w, y+.055, .05), .2, paint("blue"), z=z, bevel=.045)


@symbol("person.2.crop.square.stack")
def stack_of_pairs(c):
    form = rbox(-.8, -.94, .8, .56, .2)
    m = Gear(c, 0, 0, 0, TILT, 1.02)
    m.slab(form.difference(form.buffer(-.13)), .3, paint("blue"), z=.02, bevel=.06)
    m.slab(form.buffer(-.06), .12, paint(SKY), bevel=.02)
    inner = form.buffer(-.13)
    crop(c, form, bare=True, m=m, inner=inner, mat=PALE, size=.84, at=(.28, -.14))
    crop(c, form, bare=True, m=Gear(c, 0, 0, .3, TILT, 1.02), inner=inner, size=.96, at=(-.16, -.36))
    for w, y, z in ((.64, .75, -.05), (.48, .93, -.1)):
        m.slab(rbox(-w, y-.05, w, y+.05, .045), .2, paint("blue"), z=z, bevel=.045)


@symbol("person.crop.square.on.square.angled")
def two_cards(c):
    m = Gear(c, -.2, .14, -.4, (-7, 9, 12), .8)
    m.slab(SQUARE.difference(SQUARE.buffer(-.15)), .3, paint("grey"), z=.02, bevel=.07)
    m.slab(SQUARE.buffer(-.06), .12, "white", bevel=.02)
    c.depth += .2
    crop(c, SQUARE, m=Gear(c, .18, -.14, .1, TILT, .84))
    c.depth -= .2


@symbol("person.crop.square.and.at.rectangle", "person.crop.square.filled.and.at.rectangle")
def contact(c):
    m = Gear(c, 0, 0, 0, TILT, 1.04)
    f = rbox(-.98, -.72, .98, .72, .18)
    m.slab(f, .2, paint("blue"), bevel=.07)
    m.slab(f.buffer(-.13), .08, "white", z=.09, bevel=.02)
    p = rbox(-.76, -.36, -.04, .36, .1)
    m.slab(p, .06, paint(SKY), z=.13, bevel=.02)
    crop(c, p, bare=True, m=Gear(c, 0, 0, .12, TILT, 1.04), inner=p)
    m.slab(text("@", .42, 0, .68), .12, paint("red"), z=.15, bevel=.03)


@symbol("person.text.rectangle")
def id_card(c):
    m = Gear(c, 0, 0, 0, TILT, 1.04)
    f = rbox(-.98, -.72, .98, .72, .18)
    m.slab(f, .2, paint("blue"), bevel=.07)
    m.slab(f.buffer(-.13), .08, "white", z=.09, bevel=.02)
    p = rbox(-.78, -.42, -.04, .42, .06)
    m.slab(p, .06, paint(SKY), z=.13, bevel=.02)
    crop(c, p, bare=True, m=Gear(c, 0, 0, .12, TILT, 1.04), inner=p)
    for y, x in ((.3, .76), (0, .7), (-.3, .56)):
        m.slab(rbox(.14, y-.06, x, y+.06, .05), .1, paint("slate"), z=.14, bevel=.03)


# ---------------------------------------------------------------- busts in the open

def shield_badge(c, mark, color):
    m = Model(c, .52, -.5, .8, (-5, 8, 0), .48)
    m.slab(SHIELD_.buffer(.06), .3, "white", bevel=.08)
    m.slab(SHIELD_.buffer(-.06), .3, paint(color), z=.08, bevel=.08)
    m.slab(moved(mark, 0, .04, .86), .16, white_on(color), z=.27, bevel=.05)


SHIELD_ = SHAPES["shield"][0]


@family(r"person\.badge\.shield\.(checkmark|exclamationmark)")
def guarded(c, m):
    base(c, "👤")
    shield_badge(c, *((CHECK, "green") if m[1] == "checkmark" else (BANG, "red")))


def marked(c, mark, color):
    base(c, "👤")
    badge(c, mark, color)


symbol("person.checkmark")(lambda c: marked(c, CHECK, "green"))
symbol("person.xmark")(lambda c: marked(c, moved(CROSS, 0, 0, .96), "red"))
symbol("person.questionmark")(lambda c: marked(c, flat("questionmark")[0], "purple"))


@symbol("person.checkmark.and.xmark")
def yes_or_no(c):
    shade(c, -.3, -.06, .84)
    m = Model(c, .68, 0, .3, TILT, .36)
    m.slab(moved(MARKS["checkmark"](), 0, 1.0, 1.25), .3, paint("green"), bevel=.09)
    m.slab(moved(CROSS, 0, -1.0, 1.15), .3, paint("red"), bevel=.09)


@symbol("person.3")
def three(c):
    shade(c, -.56, .1, .56, -.5, PALE)
    shade(c, .56, .1, .56, -.5, PALE)
    shade(c, 0, -.02, .82, .2)


@symbol("person.3.sequence")
def queue(c):
    for i, (x, k, mat) in enumerate(((.5, .62, T("#C6D1EC", "#92A2CC", "#ECF1FC", "#6A7CAE")), (.06, .72, PALE), (-.42, .82, SHADE))):
        shade(c, x, -.1+.08*(2-i), k, -.8+i*.6, mat)


@symbol("person.wave.2")
def talking(c):
    shade(c, -.28, -.02, .86)
    waves(Model(c, 0, 0, .2, (0, 0, 0)), -.06, .22, (.62, .88), -38, 38, r=.055)


@symbol("person.2.wave.2")
def talking_pair(c):
    draw(c, "👥", -.2, -.04, .84)
    waves(Model(c, 0, 0, .2, (0, 0, 0)), .24, .3, (.5, .72), -40, 40, r=.05)


@symbol("person.2.gobackward")
def pair_again(c):
    m = glyph(c, mirrored(arrow(arc(0, -.02, .8, .8, 66, -232), .17, .5, .36)), "blue")
    draw(c, "👥", .0, -.02, .56, .3)


@family(r"person\.and\.arrow\.left\.and\.arrow\.right(\.outward)?")
def spread_out(c, m):
    shade(c, 0, -.14, .84)
    g = arrow([(-.3, 0), (.08, 0)], .16, .44, .32)
    k = Model(c, 0, .16, .25, TILT, 1)
    for s in (-1, 1):
        a = g if s > 0 else mirrored(g)
        if m[1]:
            k.slab(moved(a, s*.68, 0, 1.12), .2, paint("green"), bevel=.06)
        else:
            k.slab(moved(mirrored(a), s*.72, 0, 1.12), .2, paint("green"), bevel=.06)


@symbol("person.and.background.dotted")
def before_dots(c):
    m = Model(c, 0, 0, -.7, TILT, 1)
    for i in range(9):
        for j in range(9):
            x, y = (i-4)*.225, (j-4)*.21
            r = .075-.045*max(0, max(abs(x)/.9, abs(y)/.84)-.35)
            m.slab(ell(x, y, r), .1, paint("water"), bevel=.03)
    shade(c, 0, -.16, .74)


@symbol("person.and.background.striped.horizontal")
def before_stripes(c):
    m = Model(c, 0, 0, -.7, TILT, 1)
    for y in np.linspace(-.8, .8, 6):
        m.slab(rbox(-.95, y-.055, .95, y+.055, .05), .12, paint("water"), bevel=.04)
    shade(c, 0, -.16, .74)


@symbol("person.bust")
def statue(c):
    marble = T("#E4E2EC", "#A9A8C6", "#FFFFFF", "#77769C")
    shade(c, 0, .2, .74, mat=marble)
    m = Gear(c, 0, -.7, 0, (10, 0, 0))
    m.lathe([(.2, -.02), (.16, .1), (.2, .24)], marble, smooth=60)
    m.box(0, -.12, 0, 1.0, .2, .6, "gold", .03)
    m.box(0, -.26, 0, 1.2, .14, .7, T("#8A8FB4"), .03)


@symbol("person.line.dotted.person")
def linked(c):
    shade(c, -.56, -.05, .54)
    shade(c, .56, -.05, .54)
    m = Model(c, 0, .1, .2)
    for x in (-.17, 0, .17):
        m.ball(x, 0, 0, .06, "red")


def turned(c, way):
    """A nod or a turn of the head: a curved arrow round the head says which."""
    shade(c, 0, -.16, .84, 0)
    m = Gear(c, 0, .1, .3, (0, 0, 0), 1)
    if way == "down":
        g = arrow([*arc(.32, -.02, .5, .56, 82, -30)], .15, .46, .32)
        m.slab(g, .22, paint("green"), bevel=.06)
        return
    a = arrow(arc(0, .06, .62, .62, 28, 152), .15, .46, .3)
    m.slab(a if way == "left" else mirrored(a), .22, paint("green"), bevel=.06)


for _w in ("left", "right", "down"):
    symbol(f"person.turn.{_w}")(lambda c, w=_w: turned(c, w))


# ---------------------------------------------------------------- sound around a listener

def loudspeaker_box(m, x, y, k):
    m.box(x, y, 0, .3, .5, .26, "dark", .05, (0, -k*26, 0))
    for dy, r in ((-.08, .1), (.12, .055)):
        m.rod((x-k*.06, y+dy, .1), (x-k*.07, y+dy, .16), r, "steel")


@family(r"person\.spatialaudio(\.stereo)?(\.3d)?")
def spatial(c, m):
    stereo, deep = m[1], m[2]
    shade(c, 0, -.12 if not deep else -.2, .74 if stereo or deep else .84)
    k = Gear(c, 0, 0, .3)
    if stereo:
        for s in (-1, 1):
            loudspeaker_box(k, s*.8, .62 if not deep else -.02, s)
            waves(k, s*.8, .62 if not deep else -.02, (.26,) if deep else (.28, .42), *((206, 252) if s > 0 else (288, 334)) if not deep else ((150, 210) if s > 0 else (-30, 30)), r=.034)
    elif not deep:
        for s in (0, 180):
            waves(k, 0, .1, (.6, .82), s-34, s+34, r=.05)
    if deep:                                                       # sound from all round: rings about the head
        for r, z in ((.6, 0), (.88, 0)) if not stereo else ((.6, 0),):
            q = Gear(c, 0, .06, 0, (24, 0, 0))
            q.tube([(r*math.cos(t), 0, r*math.sin(t)) for t in np.linspace(0, math.tau, 80, endpoint=False)], .042, paint("green" if r > .7 else "blue"), True)
        if not stereo:
            waves(k, 0, .04, (.62, .84), 58, 122, r=.045)


# ---------------------------------------------------------------- shared with you, SharePlay-like, voices

@symbol("shared.with.you", "sharedwithyou")
def shared(c):
    m = Gear(c, 0, 0, -.5, TILT, 1)
    ob = m.slab(rbox(-.72, .16, .16, .84, .14), .2, paint("green"), bevel=.06)
    m.slab(union(rbox(-.52, .56, -.06, .64, .03), rbox(-.52, .38, -.22, .46, .03)), .05, "white", z=.11, bevel=.015)
    m.slab(rbox(-.96, -.42, -.46, .04, .12), .2, paint("orange"), z=.1, bevel=.06)
    m.slab(poly((-.8, -.34), (-.8, -.04), (-.56, -.19), r=.02), .05, "white", z=.21, bevel=.015)
    m.slab(rbox(.44, -.34, .96, .5, .12), .2, paint("water"), z=.1, bevel=.06)
    m.slab(heart(.7, .08, .17), .06, paint("red"), z=.21, bevel=.02)
    shade(c, .02, -.24, .72, .2)


@symbol("shareplay")
def together(c):
    m = Gear(c, 0, 0, 0, TILT, 1)
    for r, k in ((.64, "blue"), (.88, "green")):
        waves(m, 0, -.1, (r,), -16, 196, mat=k, r=.06)
    shade(c, 0, -.18, .66, .1)


@symbol("waveform.and.person.filled")
def voice(c):
    m = glyph(c, union(*[rbox(x-.055, .16-h, x+.055, .16+h, .05) for x, h in zip(np.linspace(-.88, .16, 6), (.18, .5, .74, .4, .62, .3))]), "blue")
    shade(c, .42, -.32, .62, .4)


# ---------------------------------------------------------------- heads and faces

PROFILE = blob((-.28, .86), (.12, .84), (.36, .6), (.4, .36), (.42, .24), (.54, .08), (.44, .02), (.42, -.06), (.36, -.13), (.41, -.24), (.38, -.42), (.2, -.48), (.06, -.5),
               (.04, -.72), (.1, -.92), (-.2, -.94), (-.66, -.92), (-.6, -.6), (-.72, -.3), (-.86, .1), (-.8, .5), (-.6, .76)).intersection(rbox(-2, -.92, 2, 2, .001))


@family(r"brain(\.filled)?\.head\.profile")
def mind(c, m):
    with c.at(.14, 0, 1.02):
        c.puff(PROFILE, SHADE if m[1] else "lavender", .4)
        draw(c, "🧠", -.2, .28, .5 if m[1] else .46, .32)


@symbol("eyes.inverse")
def dark_eyes(c):
    for k in (-1, 1):
        c.puff(pill(k*.48, 0, .42, .72), "indigo", .7)
        c.flat(pill(k*.48-.12, -.12, .22, .3), "#FFFFFF")


@symbol("eyebrow")
def brow(c):
    c.puff(blob((-.94, .1), (-.72, .5), (-.2, .78), (.4, .7), (.94, .24), (.3, .4), (-.3, .36)), "hair", .5)
    m = Model(c)
    p = spline([(-.66, -.24), (-.3, -.44), (.1, -.48), (.5, -.4), (.8, -.2)], n=10)
    m.tube([(x, y, .1) for x, y in p], .06, "hairdark")
    for x, y, a in ((-.5, -.36, 238), (-.18, -.47, 256), (.14, -.49, 274), (.46, -.42, 292), (.7, -.28, 310)):
        t = math.radians(a)
        m.tube([(x, y, .1), (x+.13*math.cos(t), y+.13*math.sin(t), .12), (x+.28*math.cos(t+.12), y+.28*math.sin(t+.12), .16)], [.05, .04, .012], "hairdark")


@symbol("face.dashed")
def to_be_added(c):
    glyph(c, dashes(CIRCLE, 12, .14, .62), "gold")
    m = Model(c, 0, 0, 0, TILT)
    for x in (-.28, .28):
        m.slab(pill(x, .18, .1, .17), .2, "hair", bevel=.05)
    m.tube([(x, y, 0) for x, y in arc(0, .0, .42, .42, 205, 335)], .06, "hair")


@symbol("face.smiling.inverse")
def dark_face(c):
    c.puff(ell(0, 0, .9), "indigo", .95)
    for x in (-.3, .3):
        c.flat(pill(x, .2, .1, .19), "#FFFFFF")
    c.line(arc(0, .0, .5, .48, 208, 332), "#FFFFFF", .09)


@symbol("facemask")
def mask(c):
    m = Gear(c, 0, -.02, 0, (0, -16, 0), 1)
    for k in (-1, 1):
        m.tube([(x, y, -.1-.3*(abs(x)-.6)) for x, y in spline([(k*.58, .28), (k*.86, .3), (k*.98, .02), (k*.86, -.26), (k*.56, -.3)], n=10)], .035, "white")
    g = blob((-.66, .34), (-.3, .42), (0, .5), (.3, .42), (.66, .34), (.68, -.1), (.5, -.42), (.2, -.54), (0, -.56), (-.2, -.54), (-.5, -.42), (-.68, -.1))
    ob = m.pillow(g, "blue", .5, back=.1)
    m.print(ob, [(union(*[stroke([(-w, y+.04*(-1)), (0, y+.02), (w, y-.04)], .035) for y, w in ((.24, .56), (.04, .58), (-.16, .54), (-.34, .4))]), "#4E80C4"),
                 (g.difference(g.buffer(-.07)), "#D9E9FB")])


@symbol("mustache")
def moustache_(c):
    g = union(*[blob((0, .16), (k*.26, .26), (k*.54, .08), (k*.78, .04), (k*.96, .24), (k*.94, -.02), (k*.72, -.24), (k*.36, -.26), (k*.1, -.12), (0, -.06)) for k in (-1, 1)], ell(0, .06, .1))
    Gear(c, 0, 0, 0, (0, -10, 0), 1).pillow(g, "hair", .55)


# ---------------------------------------------------------------- accessibility, voice over

def access_man():
    return moved(union(ell(0, .62, .17), stroke([(-.6, .28), (0, .2), (.6, .28)], .17), rbox(-.17, -.22, .17, .28, .06),
                       stroke([(-.09, -.1), (-.24, -.74)], .18), stroke([(.09, -.1), (.24, -.74)], .18)), 0, .04, .84)


@symbol("accessibility")
def accessible(c):
    sign(c, access_man(), "blue", shape=disc(.9))


@symbol("voiceover")
def spoken(c):
    draw(c, accessible, .09, .08, .9)
    m = Model(c, -.52, -.5, .8, (-5, 8, 0), .46)
    m.slab(ell(0, 0, 1), .3, "white", bevel=.08)
    m.slab(ell(0, 0, .86), .3, paint("dark"), z=.08, bevel=.08)
    g = union(rbox(-.56, -.18, -.28, .18, .04), poly((-.36, -.14), (-.36, .14), (.0, .44), (.0, -.44), r=.04), *[stroke(arc(-.1, 0, r, r, -42, 42), .11) for r in (.36, .58)])
    m.slab(g, .16, white_on("slate"), z=.27, bevel=.04)


# ---------------------------------------------------------------- hands

GREY_HAND = T("#C9D0E6", "#8E9AC2", "#EEF1FB", "#66739E")
POINT = dict(pose="aim", fingers=(-.42, .9, 0), palm=AWAY)


def pointer(c, x=.12, y=-.2, s=.9, z=0):
    hold(c, "skin0", "aim", x, y, s, (-.42, .9, 0), AWAY, z=z)


def tip(x=.12, y=-.2, s=.9):
    """Where the finger of `pointer` ends."""
    return x-.44*1.1*s, y+.96*1.02*s


symbol("hand.point.up.left")(lambda c: pointer(c, .16, -.26, 1.0))


@symbol("hand.point.up.left.and.text")
def beside_text(c):
    pointer(c, .3, -.24, .84)
    m = Model(c, 0, 0, -.6, TILT)
    for y, x1 in ((.72, -.44), (.44, -.36), (.16, -.3), (-.12, -.3)):
        m.slab(rbox(-.92, y-.06, x1, y+.06, .05), .16, paint("blue"), bevel=.05)


@symbol("hand.rays")
def snappy(c):
    pointer(c, .2, -.32, .86)
    x, y = tip(.2, -.32, .86)
    m = Model(c, x, y, -.2)
    for a in (30, 75, 120, 165, 210):
        t = math.radians(a)
        m.tube([(.24*math.cos(t), .24*math.sin(t), 0), (.46*math.cos(t), .46*math.sin(t), 0)], .05, paint("orange"))


@symbol("hand.tap")
def tapping(c):
    pointer(c, .2, -.32, .86)
    x, y = tip(.2, -.32, .86)
    Model(c, x, y+.0, -.45).slab(ringed(0, 0, .3, .11), .12, paint("blue"), bevel=.04)


@symbol("hand.draw")
def drawing(c):
    m = Model(c, 0, 0, -.5)
    p = spline([(-.36, .84), (-.74, .7), (-.92, .3), (-.8, -.14)], n=14)
    m.tube([(x, y, 0) for x, y in p], list(np.linspace(.065, .02, len(p))), paint("red"))
    pointer(c, .26, -.26, .9)


@symbol("hand.app")
def in_app(c):
    sign(c, [], "blue", shape=SHAPES["app"][0])
    c.depth += .55
    pointer(c, .1, -.2, .7)
    c.depth -= .55


@symbol("hand.point.up.braille")
def braille(c):
    hold(c, "skin0", "aim", .08, -.36, .8, UPWARD, AWAY)
    m = Model(c, 0, .5, -.45)
    for x in (-.62, -.36, .36, .62):
        for i, y in enumerate((.32, .06, -.2)):
            on = (x, i) in ((-.62, 1), (-.62, 2), (-.36, 0), (-.36, 1), (.36, 0), (.36, 1), (.62, 0), (.62, 2))
            m.ball(x, y, 0, (.1, .1, .08) if on else (.055, .055, .05), paint("blue") if on else paint("grey"))


@symbol("hand.palm.facing")
def palm(c):
    hold(c, "skin0", "raised", .06, -.2, .98, (-.55, .84, 0), (.1, 0, 1))


@symbol("hand.pinch")
def pinching(c):
    hold(c, "skin0", "pinch", .34, -.08, 1.0, (-.95, .3, 0), (-.3, -.95, 0))
    m = Model(c, 0, 0, -.2)
    waves(m, .1, 0, (.98,), 142, 172, r=.045)
    waves(m, .1, 0, (.98,), 192, 222, r=.045)


def thumbs(c, down, up):
    c.hand(down, "thumb", -.36, .34, -.3, (0, 12, -90), .66, mirror=True)
    c.hand(up, "thumb", .28, -.36, .4, (0, 12, -90), .66)


symbol("hand.thumbsdown.hand.thumbsup")(lambda c: thumbs(c, "skin0", "skin0"))
symbol("hand.thumbsdown.filled.hand.thumbsup")(lambda c: thumbs(c, "skin0", GREY_HAND))
symbol("hand.thumbsdown.hand.thumbsup.filled")(lambda c: thumbs(c, GREY_HAND, "skin0"))


@symbol("hands.and.sparkles", "hands.sparkles")
def clean_hands(c):
    hold(c, "skin0", "press", .16, -.32, .8, (-.72, .7, 0), (.1, 0, -1), right=False, z=.2)
    hold(c, "skin0", "press", .14, -.24, .78, (-.56, .82, 0), (.1, 0, 1), z=-.2)
    m = Gear(c, 0, 0, .1)
    for x, y, s in ((.36, .74, .22), (.74, .42, .15), (-.72, -.62, .22)):
        m.pillow(moved(spark(1.05, .3), x, y, s), "gold", .8)


@symbol("hand.raised.brakesignal")
def brake(c):
    m = Model(c, 0, 0, 0, TILT)
    m.slab(ringed(0, 0, .58, .13), .2, paint("red"), bevel=.06)
    m.slab(disc(.54), .1, "white", bevel=.02)
    for k in (0, 180):
        waves(m, 0, 0, (.88,), k-42, k+42, mat="red", r=.06)
    hold(c, "skin0", "raised", .0, -.12, .46, UPWARD, (.1, 0, 1), z=.4)
