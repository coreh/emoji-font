from contextlib import contextmanager

from emojikit.hand import aim
from emojikit.palette import MOUTH, glass, tint
from emojikit.parts import *
from emojikit.people import *
from emojikit.people import _chain, _hair, _sculpt
from emojikit.props import halo
from emojikit.wardrobe import *
from . import emoji
from .hands import TONES

SHIRT = {"n": "purple", "m": "green", "w": "blue"}
STYLE = {"n": "medium", "m": "short", "w": "long"}
MALE, FEMALE, ZWJ = "\u2642", "\u2640", "\u200d"


# ---------------------------------------------------------------- registration: fn(c, tone, who) with who one of n, m, w

def _all(base, tail, fn, who, tones=TONES):
    for i, mod in enumerate(tones):
        emoji(base+mod+tail)(lambda c, t=f"skin{i}": fn(c, t, who))


def toned(ch):
    def deco(fn):
        for i, mod in enumerate(TONES):
            emoji(ch+mod)(lambda c, t=f"skin{i}": fn(c, t))
        return fn
    return deco


def gendered(ch, tones=TONES):
    """ch alone, and with the male and female signs."""
    def deco(fn):
        _all(ch, "", fn, "n", tones)
        _all(ch, ZWJ+MALE, fn, "m", tones)
        _all(ch, ZWJ+FEMALE, fn, "w", tones)
        return fn
    return deco


def role(item):
    """Person, man and woman joined with an object."""
    def deco(fn):
        for ch, who in zip("🧑👨👩", "nmw"):
            _all(ch, ZWJ+item, fn, who)
        return fn
    return deco


def ink(tone):
    """Line colour for a mouth that shows on this skin."""
    return {"skin4": "#421C0C", "skin5": "#1C0B08"}.get(tone, MOUTH)


def scowl(c, tone, w, depth, y):
    t = np.linspace(-1, 1, 40)
    c.line(np.c_[w*t, y + depth*(1 - np.abs(t)**2.3)], ink(tone), .07)


def pale(tone):
    return tone in ("skin0", "skin1", "skin2")


# ---------------------------------------------------------------- person

@toned("🧑")
def person(c, tone): bust(c, tone, shirt="purple", style="bun")

@toned("👨")
def man(c, tone): bust(c, tone, shirt="green")

@toned("👩")
def woman(c, tone): bust(c, tone, shirt="blue", style="long")

for _item, _kw in (("🦰", dict(hair=tint("#E8642A", "#A83610", "#FFA468", "#7E2608"))), ("🦱", dict(curl=1)),
                   ("🦳", dict(hair="fur")), ("🦲", dict(bald=1))):
    @role(_item)
    def component(c, tone, who, kw=_kw):
        style = {"n": "medium", "m": "short", "w": "long"}[who]
        if "curl" in kw:
            style = "curlylong" if who == "w" else "curly"
        if "bald" in kw:
            style = None
        m = bust(c, tone, kw.get("hair"), style, SHIRT[who])
        if style is None and who == "w":                    # something besides the shirt to tell them apart
            for k in (-1, 1):
                m.ball(k*.47, .06, .06, .05, "gold")


# The bare hair components: a head wearing just that hair.
for _item, _kw in (("🦰", dict(hair=tint("#E8642A", "#A83610", "#FFA468", "#7E2608"), style="short")), ("🦱", dict(style="curly")),
                   ("🦳", dict(hair="fur", style="short")), ("🦲", dict(style=None))):
    @emoji(_item)
    def swatch(c, kw=_kw):
        with c.at(0, -.42, 1.5):
            head_only(c, **kw)


@toned("👶")
def baby(c, tone):
    with bottom_fit(c, 1.24):
        bust(c, tone, style=None, shirt="water", w=.78, head=1.32)
        with head_space(c, 1.32):
            m = Model(c)
            p = spline([(-.06, .68), (-.02, .8), (.12, .84), (.17, .74), (.07, .71)], n=8)
            m.tube([(a, b, .08) for a, b in p], list(np.linspace(.06, .022, len(p))), HAIR[int(tone[-1])])
            m.slab(blob((-.15, .06), (0, .04), (.15, .06), (.17, -.05), (.08, -.1), (0, -.08), (-.08, -.1), (-.17, -.05)), .07, "pink", loc=(0, .06, .42), bevel=.03)
            m.ring(0, 0, .49, .075, .024, "sun", (80, 0, 0))
            m.ball(0, .06, .47, (.055, .055, .04), "sun")

def _kid(c, tone, style, shirt):
    with bottom_fit(c, 1.06):
        bust(c, tone, style=style, shirt=shirt, w=.76, head=1.2)

@toned("🧒")
def child(c, tone): _kid(c, tone, "medium", "orange")

@toned("👦")
def boy(c, tone): _kid(c, tone, "crop", "green")

@toned("👧")
def girl(c, tone): _kid(c, tone, "pigtails", "pink")

@gendered("👱")
def blond(c, tone, who):
    style = {"n": "medium", "m": "quiff", "w": "ponytail"}[who]
    with c.at(.06 if who == "w" else 0, 0): bust(c, tone, "blond", style, SHIRT[who])

@gendered("🧔")
def bearded(c, tone, who):
    m = bust(c, tone, style=STYLE[who], shirt=SHIRT[who])
    beard(m, HAIR[int(tone[-1])])

@toned("🧓")
def older(c, tone):
    glasses(bust(c, tone, "fur", "medium", "purple"))

@toned("👴")
def grandpa(c, tone):
    m = bust(c, tone, "fur", "fringe", "green")
    moustache_on(m, "fur", .0)

@toned("👵")
def grandma(c, tone):
    glasses(bust(c, tone, "fur", "bun", "blue"))


# ---------------------------------------------------------------- gestures

def upset(c, tone, who):
    hair = "blond" if pale(tone) else None                  # the MSN girl with yellow hair
    return bust(c, tone, hair, {"n": "long", "m": "short", "w": "ponytail"}[who], SHIRT[who])

@gendered("🙍")                     # the frown is the meaning, so this one has a mouth
def frowning(c, tone, who):
    upset(c, tone, who)
    with c.at(0, .16, .52):
        scowl(c, tone, .34, .19, -.4)

@gendered("🙎")
def pouting(c, tone, who):
    upset(c, tone, who)
    with c.at(0, .16, .52):
        scowl(c, tone, .26, .13, -.42)
        for k in (-1, 1):
            c.line([(k*.14, .2), (k*.52, .36)], ink(tone) if tone[-1] in "45" else "#6A1A0C", .13)

@gendered("🙅")
def no_good(c, tone, who):
    from emojikit.sculpt import capsule3 as cap, smin
    with c.at(0, -.06, .93):
        m = bust(c, tone, style=STYLE[who], shirt=SHIRT[who])
        for k, z in ((1, .5), (-1, .72)):
            pts = [(-k*.56, -.66, .05), (-k*.5, -.75, z-.12), (k*.5, -.26, z)]
            _sculpt(c, "sleeve", lambda P: smin(cap(P, pts[0], pts[1], .17, .15), cap(P, pts[1], pts[2], .15, .13), .06),
                    np.min(pts, 0)-.2, np.max(pts, 0)+.2, SHIRT[who])
            c.hand(tone, "flat", k*.68, -.14, z, s=.34, **aim((k*.86, .55, 0), (0, 0, -1), k < 0))

@gendered("🙆")
def okay(c, tone, who):
    with c.at(0, -.13, .86):
        bust(c, tone, style="medium" if who == "n" else STYLE[who], shirt=SHIRT[who],
             arms=[[(k*.6, -.56, 0), (k*.92, -.05, .02), (k*.86, .5, .06), (k*.5, .93, .1)] for k in (-1, 1)])
        for k in (-1, 1):
            c.hand(tone, "flat", k*.3, 1.03, .12, s=.32, **aim((-k*.93, .1, 0), (0, -.55, -1), k < 0))

@gendered("💁")
def tipping_hand(c, tone, who):
    with c.at(-.2, 0, .95):
        bust(c, tone, style=STYLE[who], shirt=SHIRT[who], arms=[[(.55, -.62, 0), (.74, -.76, .14), (.78, -.22, .3)]])
        c.hand(tone, "flat", .87, -.06, .34, s=.35, **aim((1, .1, .25), (.0, 1, .45), False))

@gendered("🙋")
def raising_hand(c, tone, who):
    with c.at(-.12, 0, .95):
        bust(c, tone, shirt=SHIRT[who], style="bun" if who == "n" else STYLE[who], arms=[[(.55, -.62, 0), (.84, -.5, .1), (.84, .02, .16)]])
        hand_at(c, 1, tone, (.84, .0, .16), turn=-6, s=.42)

@gendered("🧏")
def deaf(c, tone, who):
    with c.at(-.14, 0, .95):
        bust(c, tone, shirt=SHIRT[who], style="short" if who == "m" else "bun" if who == "n" else "ponytail",
             arms=[[(.55, -.62, 0), (.9, -.62, .06), (.88, -.3, .22)]])
        c.hand(tone, "aim", .76, -.12, .34, s=.4, **aim((-.5, .86, 0), (0, 0, -1), True))
        for r in (.2, .34):
            c.line(arc(.86, .1, r, r*1.2, -20, 55), "#7E88AC", .045, .6)

@gendered("🙇")
def bowing(c, tone, who):
    shirt = SHIRT[who]
    from emojikit import sculpt

    def back(P):
        d = sculpt.ellipsoid(P, (0, -.42, -.25), (.74, .5, .4))
        for k in (-1, 1):
            d = sculpt.smin(d, _chain(P, [(k*.6, -.42, -.15), (k*.78, -.68, .1), (k*.55, -.74, .4), (k*.3, -.75, .52)], (.2, .19, .16, .14)), .08)
        return sculpt.smax(d, BASE - P[..., 1], .012)
    with c.at(0, .04, 1):
        _sculpt(c, "back", back, (-1.02, -1, -.7), (1.02, .15, .75), shirt)
        for k in (-1, 1):
            c.hand(tone, "flat", k*.15, -.8, .62, s=.3, **aim((-k*1, .1, .1), (0, -1, -.3), k > 0))
        with c.at(0, -.44, .98):
            keep, c.depth = c.depth, c.depth+.3
            head_only(c, tone, style={"n": "bun", "m": "short", "w": "pigtails"}[who], bow=.24, tie=shirt)
            c.depth = keep
        for a in (-34, -12, 12, 34):
            t = np.radians(a)
            g = affinity.rotate(poly((-.075, .17), (.075, .17), (0, -.1), r=.02), -a, origin=(0, 0))
            c.puff(affinity.translate(g, 1.12*np.sin(t), -.3 + 1.1*np.cos(t)), "paper", .6)

@gendered("🤦")
def facepalm(c, tone, who):
    with c.at(-.04, 0, 1):
        bust(c, tone, shirt=SHIRT[who], style="medium" if who == "n" else STYLE[who],
             arms=[[(.55, -.62, 0), (.78, -.72, .3), (.42, -.28, .62)]])
        c.hand(tone, "splay", .22, .06, .66, s=.44, **aim((-.42, .9, .0), (0, 0, -1), True))

@gendered("🤷")
def shrugging(c, tone, who):
    with c.at(0, 0, .92):
        bust(c, tone, shirt=SHIRT[who], style="medium" if who == "n" else STYLE[who], shrug=.05,
             arms=[[(k*.55, -.6, 0), (k*.84, -.74, .18), (k*.76, -.42, .34)] for k in (-1, 1)])
        for k in (-1, 1):
            hand_at(c, k, tone, (k*.76, -.44, .34), turn=k*-22, s=.33)


# ---------------------------------------------------------------- massage, haircut, sauna

@gendered("💆")
def massage(c, tone, who):
    with c.at(0, -.13, .86):
        bust(c, tone, shirt="white" if who == "n" else SHIRT[who], style="medium" if who == "n" else STYLE[who])
        for k in (-1, 1):
            c.hand(tone, "flat", k*.44, .84, .36, s=.42, **aim((-k*.34, -1, .16), (-k*.3, 0, -1), k > 0))

@gendered("💇")
def haircut(c, tone, who):
    with c.at(-.14, 0, .97):
        m = bust(c, tone, style="medium" if who == "n" else STYLE[who], shirt="lavender")
        scissors(c, .74, .3 if who != "w" else -.02, .5, (0, 0, 62), .74)

@gendered("🧖")
def sauna(c, tone, who):
    with c.at(0, -.05, .95):
        steam = Model(c, 0, 0, -.5)
        for k in (-1, 1):
            for x, y, h in ((.64, .0, .82), (.88, -.22, .86)):
                p = spline([(k*x, y), (k*(x+.08), y+h*.2), (k*(x-.06), y+h*.45), (k*(x+.07), y+h*.72), (k*(x-.02), y+h)])
                steam.tube([(a, b, 0) for a, b in p], list(.055*np.sin(np.linspace(.25, np.pi-.1, len(p)))**.6+.004), "white")
        m = bust(c, tone, shirt=tone, collar=False, style=None if who == "w" else STYLE[who], hat=who == "w")
        if who == "w":
            towel_turban(m)
            m.wear(rbox(-2, -2, 2, -.62, .001), "white", .05, back=True)
        else:
            coat(m, "white", .26, -.9, .05)


# ---------------------------------------------------------------- roles

@contextmanager
def _with_prop(c, dx=-.1, s=.95):
    with c.at(dx, 0, s):
        yield

GRIP = (.56, -.62)

def worker(c, tone, who, shirt, hat=False, style=None, grip=None, **kw):
    """Bust with a sleeve reaching out for hold()."""
    return bust(c, tone, style=style or STYLE[who], shirt=shirt, hat=hat, arms=[reach(1, *(grip or GRIP))], **kw)


@role("⚕")
def doctor(c, tone, who):
    m = bust(c, tone, style=STYLE[who], shirt=SHIRT[who])
    coat(m)
    stethoscope(m)

@role("🎓")
def student(c, tone, who):
    with bottom_fit(c, 1.02):
        m = bust(c, tone, style=STYLE[who], shirt=INKY, collar="white", hat=True)
        mortarboard(m)
        m.wear(vee(.26, -.72), "white", .02)
        for k in (-1, 1):
            m.wear(stroke([(k*.24, -.2), (k*.03, -.76)], .09), "gold", .045)

@role("🏫")
def teacher(c, tone, who):
    chalkboard(c, 0, .22, -.7, 1.8, 1.3)
    with c.at(0, -.13, .86):
        m = bust(c, tone, style=STYLE[who], shirt=SHIRT[who], arms=[[(k*.55, -.62, 0), (k*.72, -.85, .2), (k*.5, -.84, .4)] for k in (-1, 1)])
        glasses(m, INKY if tone != "skin5" else "gold")
        book(c, 0, -.72, .5, (-8, 0, 0), .6)
        for k in (-1, 1):
            c.hand(tone, "fist", k*.33, -.8, .5, (0, 0, k*78), .24, mirror=k > 0)

@role("⚖")
def judge(c, tone, who):
    with _with_prop(c):
        m = worker(c, tone, who, INKY)
        if who == "w":
            collar_points(m, "white", .3, -.56, .04)
        else:
            m.wear(vee(.2, -.66), "white", .03)
            collar_points(m, "white", .24, -.46, .05)
            tie(m, "red", y1=-.72, w=.06)
        gavel(c, *at(hold(m, 1, *GRIP, tilt=-14), 0, .1), (0, 0, -14), .68)

@role("🌾")
def farmer(c, tone, who):
    with _with_prop(c, -.04, .93):
        m = bust(c, tone, style=STYLE[who], shirt="red" if who == "m" else "green" if who == "n" else "pink", hat=True)
        overalls(m, "blue")
        straw_hat(m, band="green")
        carrots(c, .6, -.42, .5, (0, 0, -26), .72)

@role("🍳")
def cook(c, tone, who):
    with bottom_fit(c, 1.1), _with_prop(c):
        m = worker(c, tone, who, "white", hat=True)
        toque(m)
        m.wear(stroke([(-.16, -.36), (.16, -.36)], .12), "red", .03, back=True)
        for k in (-1, 1):
            for y in (-.54, -.68, -.82):
                m.stud(k*.13, y, .042, "blue")
        spoon(c, *hold(m, 1, *GRIP, tilt=-10), (0, 0, -10), .72)

@role("🔧")
def mechanic(c, tone, who):
    with _with_prop(c):
        m = worker(c, tone, who, "blue" if who != "w" else "indigo")
        collar_points(m, "blue" if who != "w" else "indigo", .28)
        m.wear(stroke([(0, -.42), (0, -1.2)], .03), "sun", .02)
        m.wear(rbox(-.46, -.74, -.18, -.6, .03), "white", .03)
        wrench(c, *at(hold(m, 1, *GRIP, tilt=-12), .02, .1), (0, 0, -12), .66)

@role("🏭")
def welder(c, tone, who):
    with _with_prop(c):
        m = worker(c, tone, who, "indigo", hat=True)
        collar_points(m, "indigo", .28)
        m.wear(union(poly((-.3, -.5), (.3, -.5), (.4, -1.2), (-.4, -1.2), r=.03), stroke([(-.26, -.55), (-.2, -.2)], .07), stroke([(.26, -.55), (.2, -.2)], .07)), LEATHER, .035)
        welding_mask(m)
        torch(c, *hold(m, 1, *GRIP), (0, 0, 0), .62)

@role("💼")
def office(c, tone, who):
    with _with_prop(c):
        m = worker(c, tone, who, "white", collar="white", grip=(.6, -.48))
        coat(m, {"n": tint("#6F7FA8"), "m": NAVY, "w": tint("#5C6FB8")}[who], .22, -.76)
        if who != "w":
            tie(m, "red" if who == "m" else "purple", y1=-.8, w=.07)
            collar_points(m, "white", .2, -.44, .06)
        x, y, z = hold(m, 1, .6, -.48)
        briefcase(c, x+.02, y-.24, z+.02, (0, -14, 0), .56)

@role("🔬")
def scientist(c, tone, who):
    with _with_prop(c):
        m = worker(c, tone, who, "white", collar=SHIRT[who])
        m.wear(vee(.18, -.66), SHIRT[who], .012)
        coat(m, "white", .2, -.72)
        goggles(m)
        flask(c, *at(hold(m, 1, *GRIP), 0, .1), (0, 0, 0), .62)

@role("💻")
def technologist(c, tone, who):
    m = bust(c, tone, style=STYLE[who], shirt=SHIRT[who], arms=[[(k*.55, -.62, 0), (k*.8, -.82, .2), (k*.6, -.84, .4)] for k in (-1, 1)])
    laptop(c, 0, -.52, .66, s=.84)

@role("🎤")
def singer(c, tone, who):
    hair = {"n": tint("#46C7B8"), "m": tint("#5B8DEB"), "w": tint("#F06CC0")}[who]
    jacket = {"n": "purple", "m": "red", "w": "indigo"}[who]
    with _with_prop(c):
        m = worker(c, tone, who, jacket, style={"n": "medium", "m": "quiff", "w": "long"}[who], hair=hair)
        coat(m, jacket, .22, -.8, lapel="gold")
        m.wear(vee(.18, -.7), "white", .02)
        c.flat(star(-.2, .24, .2, .09, soft=.01), {"n": "#E0402E", "m": "#E0402E", "w": "#8A4FD0"}[who])
        microphone(c, *at(hold(m, 1, .46, -.6, tilt=16), 0, .1), (0, 0, 16), .62)

@role("🎨")
def artist(c, tone, who):
    with _with_prop(c, 0, .93):
        kw = [reach(1, .62, -.62), reach(-1, -.5, -.7)]
        m = bust(c, tone, style=STYLE[who], shirt="cream", hat=True, arms=kw)
        beret(m)
        if who == "m":
            moustache_on(m, HAIR[int(tone[-1])], .02)
        m.ring(0, -.32, -.02, .2, .065, "green", (14, 0, 0))
        m.slab(poly((-.13, .02), (.13, .02), (0, -.2), r=.03), .08, "green", loc=(0, -.42, .26), bevel=.03)
        paintbrush(c, *at(hold(m, 1, .62, -.62, tilt=-12), 0, .16), (0, 0, -12), .64)
        palette_board(c, -.5, -.62, .62, (-10, 12, 8), .62)

@role("✈")
def pilot(c, tone, who):
    m = bust(c, tone, style=STYLE[who], shirt="white", collar="white", hat=True)
    coat(m, NAVY, .22, -.76)
    tie(m, INKY, y1=-.8, w=.07)
    police_cap(m, NAVY, "wings")
    wings(m, .42, -.62, m.chest(.42, -.62)+.05, .19)
    for k in (-1, 1):
        for d in (0, .09):
            m.wear(stroke([(k*(.56+d), -.3), (k*(.62+d), -.52)], .04), "gold", .05)

@role("🚀")
def astronaut(c, tone, who):
    with bottom_fit(c, 1.0):
        m = bust(c, tone, style=STYLE[who] if who != "w" else "medium", shirt="white", neck="white", hat=True)
        space_helmet(m)
        m.ring(0, -.34, -.03, .33, .07, SHIRT[who], (12, 0, 0))
        m.slab(rbox(-.22, -.14, .22, .14, .04), .1, "paper", loc=(0, -.72, .24), bevel=.04)
        for x, k in ((-.11, "red"), (.02, "sun"), (.13, "blue")):
            m.ball(x, -.72, .31, (.04, .04, .03), k)
        m.wear(ell(-.5, -.62, .1), "blue", .025)
        m.wear(stroke([(.42, -.6), (.6, -.6)], .1), "red", .025)

@role("🚒")
def firefighter(c, tone, who):
    with _with_prop(c):
        m = worker(c, tone, who, KHAKI, hat=True)
        m.ring(0, -.32, -.02, .22, .075, KHAKI, (14, 0, 0))
        m.wear(stroke([(-1.2, -.76), (1.2, -.76)], .1), "sun", .025, back=True)
        m.wear(stroke([(0, -.4), (0, -1.2)], .05), INKY, .03)
        fire_helmet(m)
        axe(c, *at(hold(m, 1, *GRIP, tilt=-14), 0, 0), (0, 0, -14), .72)

@gendered("👮")
def police(c, tone, who):
    m = bust(c, tone, style=STYLE[who], shirt="indigo", collar="blue", hat=True)
    police_cap(m)
    badge(c, .36, -.66, .235, .12)
    m.wear(rbox(-.5, -.7, -.22, -.6, .02), "gold", .03)

@gendered("🕵")
def detective(c, tone, who):
    with _with_prop(c):
        m = worker(c, tone, who, "white", collar="white", hat=True)
        coat(m, KHAKI, .24, -.8, buttons=LEATHER)
        tie(m, {"n": "purple", "m": "red", "w": "blue"}[who], y1=-.8, w=.065)
        fedora(m, tint("#7A5A46", "#4A3226", "#B8937A", "#36221A"), INKY)
        magnifier(c, *at(hold(m, 1, *GRIP, tilt=-8), .0, .22), (0, 0, -8), .66)

@gendered("💂")
def guard(c, tone, who):
    with bottom_fit(c, 1.2):
        m = bust(c, tone, style=STYLE[who], shirt="red", collar=NAVY, hat=True)
        bearskin(m)
        ts = np.linspace(-1.25, 1.25, 26)
        m.tube([(.46*np.sin(t), .33 - .55*np.cos(t), .1 + .1*np.cos(t)) for t in ts], .026, "gold")
        for y in (-.5, -.64, -.78):
            m.stud(0, y, .05, "gold")
        for k in (-1, 1):
            m.wear(stroke([(k*.5, -.3), (k*.68, -.48)], .1), NAVY, .035)

@toned("🥷")
def ninja(c, tone):
    with c.at(.08, 0, .97):
        katana(c, -.52, .0, -.42, (0, 0, 34), .98)
        m = bust(c, tone, style=None, shirt=INKY, neck=INKY, ears=False)
        hood(m)
        for k in (1, -1):
            m.wear(stroke([(k*.34, -.2), (-k*.34, -1.2)], .17), tint("#4A4D68", "#26283A", "#8C90AE", "#161824"), .03 if k > 0 else .05)

@gendered("👷")
def builder(c, tone, who):
    m = bust(c, tone, style=STYLE[who], shirt="blue" if who != "w" else "lavender", hat=True)
    vest(m)
    hard_hat(m)

@toned("🫅")
def monarch(c, tone):
    with bottom_fit(c, 1.05):
        m = bust(c, tone, style="medium", shirt="purple", hat=True)
        crown(m, "plain")
        ermine(m, "purple")

@toned("🤴")
def prince(c, tone):
    with bottom_fit(c, 1.02):
        m = bust(c, tone, style="short", shirt="blue", collar="gold", hat=True)
        crown(m, "king")
        sash(m)
        epaulettes(m)
        for y in (-.5, -.66, -.82):
            m.stud(0, y, .042, "gold", .03)

@toned("👸")
def princess(c, tone):
    with bottom_fit(c, 1.1):
        m = bust(c, tone, style="long", shirt="pink", hat=True, collar=False)
        crown(m, "queen")
        m.wear(union(ell(0, -.3, .33, .22), rbox(-.33, -.2, .33, 0, .01)), tone, .012)
        for t in np.linspace(-1.1, 1.1, 9):
            x, y = .33*np.sin(t), -.29 - .235*np.cos(t)
            m.stud(x, y, .042, "white")
        m.stud(0, -.6, .07, "gold")

def ermine(m, robe):
    """Royal mantle: white fur collar with dark flecks."""
    m.wear(BIB.difference(stroke([(0, -.6), (0, -1.2)], .1)), robe, .03, back=True)
    g = BIB.difference(poly((-.62, -.3), (.62, -.3), (.85, -1.4), (-.85, -1.4)))
    fur = union(ell(0, -.38, .56, .3).difference(ell(0, -.2, .1)), stroke([(0, -.6), (0, -1.2)], .2))
    m.wear(fur, "white", .07, edge=.03)
    for x, y in ((-.38, -.44), (-.18, -.56), (.18, -.56), (.38, -.44), (0, -.7), (0, -.86)):
        m.ball(x, y, m.chest(x, y)+.07, (.025, .045, .02), INKY)
    m.stud(0, -.5, .06, "gold", .09)

@gendered("👳")
def turbaned(c, tone, who):
    m = bust(c, tone, style=None, shirt={"n": "purple", "m": "green", "w": "orange"}[who], hat=True)
    turban(m, {"n": "white", "m": "sun", "w": "pink"}[who] if who != "n" else "white", None if who == "m" else "red")
    if who == "m":
        beard(m, HAIR[int(tone[-1])])

@toned("👲")
def cap_person(c, tone):
    with bottom_fit(c, 1.05):
        m = bust(c, tone, style="short", shirt="red", hat=True)
        skullcap(m)
        m.wear(stroke([(0, -.36), (.18, -.5), (.24, -1.2)], .035), "gold", .03)
        for y, x in ((-.56, .2), (-.7, .22), (-.84, .23)):
            m.stud(x, y, .04, "gold", .03)

@toned("🧕")
def headscarfed(c, tone):
    headscarf(bust(c, tone, style=None, shirt="blue", hat=True, ears=False))

@gendered("🤵")
def tuxedo(c, tone, who):
    m = bust(c, tone, style="bun" if who == "n" else STYLE[who], shirt="white", collar="white")
    coat(m, INKY, .24, -.84)
    collar_points(m, "white", .2, -.44, .05)
    bow_tie(m, INKY if who != "w" else "red")
    for y in (-.56, -.68):
        m.stud(0, y, .025, INKY)
    if who != "m":
        m.ball(-.42, -.6, m.chest(-.42, -.6)+.04, .07, "red")

@gendered("👰")
def bride(c, tone, who):
    m = bust(c, tone, style=STYLE[who], shirt="white", hat=True, collar="white" if who == "m" else False)
    veil(m)
    if who == "m":
        collar_points(m, "white", .24)
        bow_tie(m, "blue")
    else:
        m.wear(union(ell(0, -.3, .33, .22), rbox(-.33, -.2, .33, 0, .01)), tone, .012)
        for t in np.linspace(-1.1, 1.1, 9):
            m.stud(.3*np.sin(t), -.29 - .12*np.cos(t), .034, "paper", .01)


# ---------------------------------------------------------------- expecting and feeding

def _expecting(c, tone, style, shirt):
    """Turned to the side, smaller head, so that the bump makes the silhouette."""
    from emojikit import sculpt

    def field(P):
        d = _chain(P, [(-.2, -.02, -.02), (-.24, -.35, -.02), (-.18, -.7, 0), (-.16, -1.2, 0)], (.2, .3, .34, .36))
        d = sculpt.smin(d, sculpt.capsule3(P, (-.4, -.04, 0), (.02, -.04, 0), .17), .08)
        d = sculpt.smin(d, sculpt.ellipsoid(P, (.2, -.46, .06), (.46, .42, .42)), .1)
        return sculpt.smax(d, BASE - P[..., 1], .012)

    def sleeve(P):
        near = _chain(P, [(-.34, -.05, .1), (-.56, -.36, .22), (-.4, -.68, .4), (-.06, -.76, .5)], (.18, .16, .14, .125))
        return np.minimum(near, _chain(P, [(.02, -.06, -.05), (.3, -.1, .02), (.46, -.12, .1)], (.16, .14, .12)))
    with c.at(-.02, 0):
        _sculpt(c, "shirt", field, (-.7, -1, -.5), (.75, .25, .6), shirt)
        _sculpt(c, "sleeve", sleeve, (-.82, -.95, -.3), (.62, .2, .68), shirt)
        with c.at(-.2, .36, .72):
            head_only(c, tone, style=style)
            m = Model(c)
            m.tube([(0, -.1, -.04), (0, -.36, -.04)], .155, tone)
            m.ring(0, -.24, -.04, .18, .05, shirt, (12, 0, 0))
        c.hand(tone, "flat", .08, -.75, .54, s=.29, **aim((1, .2, -.1), (-.1, .3, -1), False))
        c.hand(tone, "flat", .54, -.26, .3, s=.27, **aim((.12, -1, .35), (-.4, -.1, -1), True))

@toned("🤰")
def pregnant_woman(c, tone): _expecting(c, tone, "long", "blue")

@toned("🫃")
def pregnant_man(c, tone): _expecting(c, tone, "short", "green")

@toned("🫄")
def pregnant_person(c, tone): _expecting(c, tone, "bun", "purple")


def _nursing(c, tone, style, shirt, milk):
    wrap = tint("#8FE0CC", "#4FA898", "#DDFBF2")
    with c.at(0, 0, .97):
        arms = [[(-.55, -.62, 0), (-.78, -.82, .25), (-.35, -.86, .56)], [(.55, -.62, 0), (.8, -.74, .3), (.5, -.78, .55)]]
        m = bust(c, tone, style=style, shirt=shirt, arms=arms)
        b = Model(c, .02, -.6, .58, (0, 0, 14))
        b.ball(-.12, 0, 0, (.46, .2, .2), wrap)
        b.ball(.34, .04, .05, (.19, .19, .18), tone)
        b.ball(.38, .05, 0, (.21, .22, .2), "green")
        for x in (-.32, -.1):
            b.tube([(x+.1*t, .2*np.cos(t*1.5), .2*np.sin(t*1.5)+.005) for t in np.linspace(-.3, 1.5, 12)], .016, tint("#5FBFAC"))
        c.hand(tone, "flat", -.18, -.84, .74, s=.27, **aim((1, .1, 0), (0, .2, -1), False))
        if milk:
            bottle(c, .13, -.44, .84, (0, 0, -118), .42)
            c.hand(tone, "fist", -.02, -.36, .86, (0, 0, -28), .24)

@toned("🤱")
def breast_feeding(c, tone): _nursing(c, tone, "long", "pink", False)

for _ch, _who in zip("👩👨🧑", "wmn"):
    _all(_ch, ZWJ+"🍼", lambda c, tone, who: _nursing(c, tone, STYLE[who], SHIRT[who], True), _who)


# ---------------------------------------------------------------- fantasy busts

def feather_wings(c, x=.0, y=-.42, s=1.0, z=-.42):
    m = Model(c, x, y, z, (0, 0, 0), s)
    for k in (-1, 1):
        for i, (ang, ln, w) in enumerate(((52, .98, .17), (30, .96, .17), (8, .84, .16), (-14, .66, .15))):
            a = np.radians(ang)
            t = np.linspace(.15, 1, 14)
            u = t*ln
            p = np.c_[k*(.1 + u*np.cos(a) - .1*t*t*np.sin(a)), u*np.sin(a) + .12*np.sin(t*np.pi)]
            m.tube([(q, v, .06*i) for q, v in p], list(w*np.interp(t, [0, .5, .85, 1], [.7, 1, .9, .6])), "white")

@toned("👼")
def angel(c, tone):
    with bottom_fit(c, 1.32):
        feather_wings(c, s=1.1, y=-.36)
        bust(c, tone, style=None, shirt="white", w=.74, head=1.26)
        with head_space(c, 1.26):
            m = Model(c)
            p = spline([(-.04, .7), (.0, .8), (.12, .83), (.15, .74), (.06, .72)], n=8)
            m.tube([(a, b, .04) for a, b in p], list(np.linspace(.05, .02, len(p))), HAIR[int(tone[-1])])
        halo(c, 0, 1.18, -.05, .9)

def santa_suit(m):
    m.wear(stroke([(0, -.3), (0, -1.2)], .2), "white", .07, edge=.03)
    m.ring(0, -.34, -.02, .24, .1, "white", (14, 0, 0))
    m.wear(stroke([(-1.2, -.83), (1.2, -.83)], .12), INKY, .03, back=True)
    m.wear(stroke([(-.3, -.83), (.3, -.83)], .12), INKY, .09)
    m.slab(rbox(-.13, -.1, .13, .1, .03).difference(rbox(-.07, -.045, .07, .045, .015)), .07, "gold", loc=(0, -.83, m.chest(0, -.8)+.11), bevel=.03)

@toned("🎅")
def santa(c, tone):
    with bottom_fit(c, 1.0):
        m = bust(c, tone, "white", "short", "red", hat=True)
        santa_suit(m)
        santa_hat(m)
        beard(m, "white", long=True)

@toned("🤶")
def mrs_claus(c, tone):
    with bottom_fit(c, 1.0):
        m = bust(c, tone, "white", "bob", "red", hat=True)
        santa_suit(m)
        santa_hat(m)
        glasses(m, "gold", .14)

def mx_claus(c, tone, who):
    with bottom_fit(c, 1.0):
        m = bust(c, tone, style="medium", shirt="red", hat=True)
        santa_suit(m)
        santa_hat(m)
_all("🧑", ZWJ+"🎄", mx_claus, "n")

@gendered("🦸")
def superhero(c, tone, who):
    m = bust(c, tone, style={"n": "medium", "m": "quiff", "w": "long"}[who], shirt="blue")
    cape(m, "red")
    m.wear(poly((-.26, -.48), (.26, -.48), (.3, -.6), (0, -.88), (-.3, -.6), r=.03), "sun", .03)
    m.slab(star(0, 0, .13, .06, soft=.01), .06, "red", loc=(0, -.62, m.chest(0, -.62)+.04), bevel=.02)
    eye_mask(m, "red")

@gendered("🦹")
def supervillain(c, tone, who):
    with bottom_fit(c, 1.06):
        m = bust(c, tone, style={"n": "medium", "m": "spiky", "w": "long"}[who], shirt=tint("#5BAE4A"))
        high_collar(m, INKY, "purple", .95)
        cape(m, INKY, "purple")
        m.slab(poly((0, .14), (.05, .02), (.16, .02), (-.02, -.16), (.0, -.03), (-.13, -.03), r=.008), .06, "sun", loc=(0, -.66, m.chest(0, -.66)+.03), bevel=.02)
        eye_mask(m, "purple", True)
        if who == "w":
            tiara(m, "gold", "purple")

@gendered("🧙")
def mage(c, tone, who):
    robe = {"n": "purple", "m": NAVY, "w": tint("#2F8F7E")}[who]
    with bottom_fit(c, 1.12), _with_prop(c, .08, .97):
        kw = dict(arms=[reach(-1, -.62, -.62)])
        m = bust(c, tone, "fur", {"n": "medium", "m": "medium", "w": "long"}[who], robe, hat=True, **kw)
        m.ring(0, -.33, -.02, .21, .07, "gold", (14, 0, 0))
        wizard_hat(m, robe)
        if who == "m":
            beard(m, "fur", long=True)
        elif who == "n":
            glasses(m, "gold")
        x, y, z = hold(m, -1, -.62, -.62)
        staff(c, x, y+.36, z, (0, 0, 4), .74)

@gendered("🧛")
def vampire(c, tone, who):
    m = bust(c, tone, "hairdark", {"n": "medium", "m": "crop", "w": "straight"}[who], "white", collar="white", ears=True)
    high_collar(m)
    for k in (-1, 1):
        m.lathe([(.08, 0), (.01, .2)], tone, (k*.44, .26, .0), (0, 0, -k*28), bevel=.01)
    if who == "m":
        m.mask(poly((-.13, .8), (.13, .8), (0, .5), r=.01), "hairdark", .05)
    coat(m, INKY, .26, -.8)
    m.wear(vee(.2, -.95, -.5), {"n": "indigo", "m": "red", "w": "pink"}[who], .02)
    for y, r in ((-.4, .1), (-.5, .085)):
        m.ball(0, y, m.chest(0, y)+.03, (r, .07, .05), "white")
    m.stud(0, -.37, .045, "red", .09)
    fangs(m, .06, ink(tone))

@gendered("🧝")
def elf(c, tone, who):
    m = bust(c, tone, tint("#F6EBC2", "#C2A35E", "#FFFDEE", "#927636"), "medium" if who == "n" else "straight", {"n": "green", "m": "green", "w": tint("#3FA7A0")}[who], ears=False)
    for k in (-1, 1):
        m.lathe([(.01, -.1), (.1, .0), (.075, .14), (.01, .42)], tone, (k*.47, .16, .06), (0, 0, -k*36), (1, 1, .55), bevel=0, smooth=180)
    tiara(m, "steel" if who == "m" else "gold", {"n": "blue", "m": "green", "w": "red"}[who])
    m.wear(stroke([(-.2, -.3), (0, -.62), (.2, -.3)], .07), "gold", .03)
    m.wear(stroke([(0, -.6), (0, -1.2)], .05), "gold", .03)
    m.slab(blob((0, .12), (.07, .02), (.05, -.09), (0, -.13), (-.05, -.09), (-.07, .02)), .07, "sun", loc=(0, -.6, m.chest(0, -.6)+.05), bevel=.03)


# ---------------------------------------------------------------- whole fantasy bodies

def lens(x0, y0, x1, y1, w):
    """Leaf-shaped outline between two points."""
    a, b = np.array((x0, y0)), np.array((x1, y1))
    n = np.array((a[1]-b[1], b[0]-a[0]))*w
    return blob(tuple(a), *(tuple(a+(b-a)*t+n*k) for t, k in ((.35, .8), (.72, 1))), tuple(b), *(tuple(a+(b-a)*t-n*k) for t, k in ((.72, 1), (.35, .8))))

@gendered("🧚")
def fairy(c, tone, who):
    from emojikit import figure as F
    wing = glass("#7FE3CF", .5)
    c.m[5] += .08
    m = Model(c, 0, 0, -.42)
    for k in (-1, 1):
        g = [lens(.02, .1, .84, .72, .24), lens(.02, .02, .74, -.42, .24)]
        for i, w in enumerate(g):
            m.slab(affinity.scale(w, k, 1, origin=(0, 0)), .06, wing, z=-.08*i, bevel=.028)
    J = F.pose((0, -.22), (0, .16), face=0, armL=[(.36, .02, .1), (.5, .3, .16)], armR=[(-.34, -.06, .06), (-.44, -.3, .14)],
               legL=[(.17, -.48, .16), (.06, -.7, -.06)], legR=[(-.12, -.52, .02), (-.22, -.82, -.04)], toeL=(.1, -1, .3), toeR=(-.2, -1, .3), look=(0, 0, -4), s=.96)
    top, hair = {"n": (tint("#8CC63F"), tint("#46B06A")), "m": ("water", tint("#2F9C94")), "w": ("pink", tint("#E8447A"))}[who]
    F.person(c, J, tone, {"n": "person", "m": "man", "w": "woman"}[who], hair=hair, style="bun" if who == "n" else None,
             wear=dict(top=top, sleeve=0, legs=top if who == "m" else None, leg=.6, shoes=top, skirt=None if who == "m" else (top, (0, -.5), .2, .33, (9, .12))))
    wand(c, .52, .52, .2, (0, 0, -12), .42)

@gendered("🧜")
def merperson(c, tone, who):
    from emojikit import figure as F
    from emojikit import sculpt
    scale = {"n": tint("#3E9BD8"), "m": tint("#2FA58C"), "w": tint("#8E6BE0")}[who]
    pts, r = [(.12, .02, 0), (.2, -.22, .04), (.14, -.55, .08), (-.16, -.74, .06), (-.46, -.62, 0), (-.6, -.36, -.03)], (.2, .235, .21, .17, .1, .055)

    def tail(P):
        d = _chain(P, pts, r, 7)
        return sculpt.smax(d, P[..., 1] - .02 - .06*np.abs(P[..., 0]-.12)*2, .02)
    _sculpt(c, "tail", tail, (-.8, -1, -.35), (.55, .3, .4), scale, .016)
    f = Model(c, -.62, -.34, -.03, (0, 0, 14))
    for k in (-1, 1):
        g = blob((0, -.06), (k*.13, .1), (k*.32, .27), (k*.36, .42), (k*.16, .4), (0, .22))
        f.slab(g, .09, scale, z=.012*k, bevel=.04)
    J = F.pose((.12, -.02), (.12, .34), face=0, armL=[(.46, .16, .06), (.6, -.1, .12)], armR=[(-.2, .16, .1), (-.4, .34, .24)], look=(0, 0, 0), s=1.05)
    F.person(c, J, tone, {"n": "person", "m": "man", "w": "woman"}[who], style={"n": "bun", "m": "short", "w": "flow"}[who] if who != "w" else "long",
             hair={"n": tint("#E4507E"), "m": None, "w": tint("#E8442E")}[who], wear=dict(top="lavender" if who == "n" else None, sleeve=0, legs=None))
    m = Model(c)
    if who == "w":
        for k in (-1, 1):
            m.ball(.12+k*.075, .2, .13, (.085, .075, .06), "pink")
        m.slab(star(0, 0, .11, .05, soft=.01), .06, "sun", loc=(.36, .82, .3), bevel=.02)
    m.ring(.12, .03, 0, .2, .035, "gold", (0, 0, 0))
    trident(c, -.42, .2, .27, (0, 0, 8), .74)

@gendered("🧞", [""])
def genie(c, tone, who):
    c.m = [.9, 0, 0, .9, -.04, -.07]
    from emojikit import figure as F
    from emojikit import sculpt
    skin = {"n": tint("#8E6BE0"), "m": tint("#38A8E8"), "w": tint("#E45CB4")}[who]
    pts = [(-.08, 0, 0), (-.08, -.26, .02), (-.02, -.5, .06), (.22, -.6, .08), (.52, -.42, .04), (.66, -.5, .0), (.6, -.68, 0)]
    r = (.18, .22, .19, .14, .09, .055, .025)

    def tail(P):
        d = _chain(P, pts, r, 8)
        return sculpt.smax(d, P[..., 1] - .02, .02)
    _sculpt(c, "tail", tail, (-.5, -.95, -.35), (.9, .2, .4), skin, .016)
    J = F.pose((-.08, -.02), (-.08, .36), face=0, armL=[(.3, .1, .1), (-.02, .16, .3)], armR=[(-.46, .1, .1), (-.14, .1, .34)], s=1.1)
    F.person(c, J, skin, {"n": "person", "m": "man", "w": "woman"}[who], hair="hairdark", style={"n": "medium", "m": "bun", "w": "pigtails"}[who],
             wear=dict(top={"n": "sun", "m": "red", "w": "water"}[who], sleeve=0, legs=None))
    m = Model(c)
    m.ring(-.08, .03, 0, .215, .05, "gold")
    lamp = Model(c, .5, -.8, .0, (10, 0, 0), .62)
    lamp.lathe([(.12, -.2), (.16, -.16), (.05, -.1), (.2, -.04), (.3, .08), (.22, .18), (.08, .22), (.04, .3), (.01, .32)], "gold", bevel=.01, smooth=60)
    lamp.tube([(a, b, 0) for a, b in spline([(.24, .04), (.42, .06), (.54, .2)], n=6)], list(np.linspace(.09, .035, 13)), "gold")
    lamp.tube([(a, b, 0) for a, b in spline([(-.24, .14), (-.44, .16), (-.42, -.04), (-.22, -.02)], n=6)], .035, "gold")

ZOMBIE = tint("#8DB98F", "#4E7A5E", "#CFE8C6", "#2F4E3C")

def ghoul_eyes(c, y=.27, size=(.105, .085), white="#F6F0C8"):
    """Two blank, uneven eyes."""
    for k, r in zip((-1, 1), size):
        g = ell(k*.17, y, r, r*1.05)
        c.flat(g, white)
        c.rim(g, "#2F4E3C", .022)
        c.flat(ell(k*.17 + .02, y-.02, r*.34), "#3A2A20")

@gendered("🧟", [""])
def zombie(c, tone, who):
    with c.at(0, 0, .95):
        shirt = {"n": KHAKI, "m": tint("#9A7B62"), "w": tint("#8A86A8")}[who]
        arms = [[(k*.55, -.62, 0), (k*.78, -.7, .25), (k*.72, -.45, .55)] for k in (-1, 1)]
        m = bust(c, ZOMBIE, tint("#4B4A44", "#23231F", "#84837A"), {"n": "medium", "m": "short", "w": "long"}[who], shirt, arms=arms, collar=False)
        m.wear(poly((-.2, -.1), (.2, -.1), (.16, -.5), (.05, -.42), (-.02, -.6), (-.1, -.46), (-.18, -.52)), ZOMBIE, .012)
        m.wear(poly((.14, -.7), (.34, -.66), (.3, -.8), (.2, -.78), (.16, -.86)), ZOMBIE, .012)
        ghoul_eyes(c)
        g = blob((-.17, .0), (0, .03), (.17, .01), (.14, -.1), (0, -.085), (-.13, -.12))
        c.flat(g, "#4A1F22")
        for x in (-.09, .0, .09):
            c.flat(rbox(x-.028, -.035, x+.028, .03, .008).intersection(g), "#F3EFD2")
        c.rim(g, "#2F4E3C", .02)
        c.line([(.16, .48), (.31, .4)], "#4E7A5E", .03)
        for t in (.25, .5, .75):
            x, y = .16+.15*t, .48-.08*t
            c.line([(x-.022, y-.04), (x+.022, y+.04)], "#4E7A5E", .02)
        for k in (-1, 1):
            c.hand(ZOMBIE, "splay", k*.68, -.2, .62, s=.36, **aim((-k*.08, 1, .1), (0, -.2, 1), k > 0))

@emoji("🧌")
def troll(c):
    from emojikit.sculpt import ellipsoid, smax, smin
    skin = tint("#8FAE8A", "#56775C", "#CBDDBF", "#38523E")
    with c.at(.06, -.02, .97):
        arm = [reach(-1, -.72, -.6, .4, .34)]
        m = bust(c, skin, None, None, LEATHER, arms=arm, collar=False, ears=False)
        m.wear(poly((-.3, -.1), (.3, -.1), (.12, -.5), (0, -.62), (-.12, -.5)), skin, .012)

        def face(P):
            d = ellipsoid(P, (0, .2, .02), (.47, .48, .42))
            d = smin(d, ellipsoid(P, (0, -.03, .16), (.4, .24, .33)), .1)                       # heavy jaw
            for k in (-1, 1):
                d = smin(d, ellipsoid(P, (k*.17, .38, .36), (.19, .06, .09)), .05)              # brow
                d = smin(d, ellipsoid(P, (k*.56, .2, -.02), (.22, .11, .06)), .06)              # ears
            return smin(d, ellipsoid(P, (0, .14, .5), (.12, .16, .14)), .05)                    # nose
        _sculpt(c, "face", face, (-.86, -.4, -.5), (.86, .75, .72), skin)
        for k in (-1, 1):
            m.ball(k*.18, .255, .41, (.075, .07, .05), "white")
            m.ball(k*.165, .25, .455, (.032, .036, .02), INKY)
            m.lathe([(.05, 0), (.045, .06), (.008, .17)], "white", (k*.16, -.1, .46), (0, 0, -k*6), bevel=.01, smooth=90)
        m.tube([(a, b, .485 - .3*a*a) for a, b in spline([(-.24, -.07), (-.1, -.1), (.1, -.1), (.24, -.07)], n=6)], .018, tint("#4A5F48"))
        hair = tint("#7C7F92", "#4A4C60", "#BABDD0")

        def mane(P):
            d = 9
            for x, y, l, q in ((-.36, .5, -.32, .11), (.36, .5, -.32, .11), (-.44, .38, -.42, .09), (.44, .38, -.42, .09), (-.2, .66, -.05, .1), (.2, .66, -.05, .1), (0, .72, .1, .1)):
                k = np.sign(x)
                d = smin(d, _chain(P, [(x*.4, y+.12, -.04), (x*1.1, y, .0), (x*1.35 + k*.02, y+l*.6, -.02), (x*1.5, y+l, .02)], (q, q*1.1, q*.8, .02)), .04)
            return smin(d, smax(ellipsoid(P, (0, .3, -.1), (.5, .5, .42)), .3-P[..., 1], .05), .04)
        _sculpt(c, "mane", mane, (-.95, -.2, -.6), (.95, .98, .4), hair)
        x, y, z = hold(m, -1, -.72, -.6, .4, .34)
        club = Model(c, x, y, z, (0, 0, 6))
        club.lathe([(.05, -.3), (.075, -.26), (.08, .1), (.17, .62), (.19, .84), (.14, .97), (.01, 1.0)], LEATHER, bevel=.02, smooth=60)
        for u, v in ((.1, .6), (-.06, .8), (.02, .42)):
            club.lathe([(.04, 0), (.005, .1)], "steel", (u, v, .13), (80, 0, 0), bevel=0)

@emoji("🫈")
def bigfoot(c):
    from emojikit.people import _balls
    from emojikit.sculpt import capsule3, ellipsoid, smax, smin
    fur, skin = tint("#9A6236", "#5A3216", "#D29A66", "#3E200C"), tint("#D9A878", "#A06E44", "#F6D8B4", "#7A4C28")

    c.m = [.9, 0, 0, .9, -.09, -.09]

    def body(P):
        d = ellipsoid(P, (0, .3, -.04), (.5, .58, .44))
        d = smin(d, ellipsoid(P, (0, .66, -.08), (.3, .3, .3)), .15)
        d = smin(d, capsule3(P*(1, 1, 1.35), (-.42, -.52, 0), (.42, -.52, 0), .36), .16)
        d = smin(d, capsule3(P*(1, 1, 1.3), (-.4, -.8, 0), (.4, -.8, 0), .36), .1)
        return smin(d, _chain(P, [(.6, -.5, 0), (.84, -.42, .1), (.84, -.05, .16)], (.2, .17, .15)), .06)
    rng = np.random.default_rng(5)                                    # tufts all over, drawn out downwards
    q = rng.uniform((-1.05, -1, -.1), (1.05, 1.02, .6), (90000, 3))
    f = body(q)
    q = q[np.abs(f) < .012]
    keep = []
    for p in q:
        if all(np.linalg.norm((p-k)*(1, .5, 1)) > .075 for k in keep):
            keep.append(p)
    keep = np.array(keep)
    keep = keep[~((np.hypot(keep[:, 0]/.36, (keep[:, 1]-.2)/.36) < 1) & (keep[:, 2] > 0))]
    keep = keep + rng.normal(0, .012, keep.shape)
    near = _balls(keep*(1, .36, 1), .05)

    def furry(P):
        d = smin(body(P), near(P*(1, .36, 1)), .04)
        d = smax(d, -np.maximum((np.hypot(P[..., 0]/.33, (P[..., 1]-.2)/.33) - 1)*-.33*-1, .2-P[..., 2])*1.0, .04)
        return smax(d, BASE - P[..., 1], .012)
    _sculpt(c, "fur", furry, (-.95, -1, -.6), (1.1, 1.05, .62), fur, .018)
    m = Model(c)
    m.ball(0, .2, .0, (.4, .4, .4), skin)
    for k in (-1, 1):
        m.ball(k*.13, .27, .36, (.07, .085, .05), "white")
        m.ball(k*.12, .26, .4, (.036, .045, .025), INKY)
        m.ball(k*.035, .13, .425, (.05, .04, .04), tint("#8A5632"))
    m.tube([(a, b, .41 - .3*a*a) for a, b in spline([(-.13, .02), (0, -.02), (.13, .02)], n=6)], .018, tint("#7A4428"))
    c.hand(skin, "raised", .84, .22, .2, (0, 0, -8), .4, mirror=True)


# ---------------------------------------------------------------- symbols

@emoji("🫂")                       # MSN ({) and (}): the two sides of the hug
def hug(c):
    with c.at(.37, .06, .68):
        c.depth = -.45
        bust(c, "skin0", shirt="blue", hair="hairdark")
    c.depth = 0
    with c.at(-.37, -.02, .68):
        bust(c, "skin0", shirt="green", hair="blond", arms=[[(.5, -.62, 0), (.8, -.74, .2), (1.2, -.6, .2)]])
        hand_at(c, 1, "skin0", (1.18, -.6, .2), "flat", turn=-66, s=.36, turned=True)

SHADE = tint("#7E93C4", "#4B5F96", "#C0CEEC", "#36477A")

def _shadow_bust(c, mat=SHADE):
    bust(c, mat, style=None, shirt=mat, ears=False)

@emoji("👤")
def silhouette(c):
    with c.at(0, -.0, 1.1), c.at(0, .06):
        _shadow_bust(c)

@emoji("👥")
def silhouettes(c):
    c.depth = -.5
    with c.at(.36, .04, .78): _shadow_bust(c, tint("#A9B9DE", "#7488BA", "#DCE5F8", "#54689C"))
    c.depth = 0
    with c.at(-.28, -.1, .88): _shadow_bust(c)

@emoji("🗣")
def speaking(c):
    from emojikit import sculpt
    g = blob((-.28, .86), (.12, .84), (.36, .6), (.4, .36), (.42, .24), (.54, .08), (.44, .02), (.42, -.06), (.3, -.13), (.41, -.24), (.38, -.42), (.2, -.48), (.06, -.5),
             (.04, -.72), (.1, -.92), (-.2, -.94), (-.66, -.92), (-.6, -.6), (-.72, -.3), (-.86, .1), (-.8, .5), (-.6, .76))
    g = g.intersection(rbox(-2, -.9, 2, 2, .001))
    with c.at(-.08, 0):
        c.puff(g, SHADE, .55)
        m = Model(c, z=.1)
        for a, r0, r1 in ((24, .24, .5), (0, .22, .54), (-24, .24, .5)):
            t = np.radians(a)
            m.tube([(.42 + r*np.cos(t), -.1 + r*np.sin(t), 0) for r in (r0, r1)], .042, "blue")

def _family(adults, kids):
    def draw(c):
        from emojikit.signs import plate
        m, ob, z = plate(c, "#7E93C4")
        white = tint("#FFFFFF")
        def one(x, y, s, lift):
            body = union(ell(x, y+.43*s, .27*s), rbox(x-.38*s, y-1, x+.38*s, y+.1*s, .2*s))
            return body
        people = [(x, .06, .82) for x in {1: (0,), 2: (-.33, .33)}[adults]]
        small = [(x, -.46, .5) for x in {1: (0,), 2: (-.24, .24)}[kids]]
        clip = rbox(-.72, -.7, .72, .8, .06)
        front = union(*[one(*p, 0) for p in small])
        for i, p in enumerate(people):
            g = one(*p, 0).intersection(clip).difference(front.buffer(.05))
            if i:
                g = g.difference(one(*people[0], 0).buffer(.04))
            m.slab(g.buffer(-.012).buffer(.012), .08, white, z=z+.02, bevel=.034)
        for i, p in enumerate(small):
            g = one(*p, 0).intersection(clip)
            if i:
                g = g.difference(one(*small[0], 0).buffer(.035))
            m.slab(g.buffer(-.012).buffer(.012), .1, white, z=z+.03, bevel=.034)
    return draw

for _text, _n in (("👪", (2, 1)), ("🧑‍🧑‍🧒", (2, 1)), ("🧑‍🧑‍🧒‍🧒", (2, 2)), ("🧑‍🧒", (1, 1)), ("🧑‍🧒‍🧒", (1, 2))):
    emoji(_text)(_family(*_n))

@emoji("👣")
def footprints(c):
    mat = tint("#5C6494", "#343A66", "#9AA2CC")
    def foot():
        c.puff(blob((-.04, .34), (.2, .26), (.24, .02), (.13, -.22), (.17, -.5), (.06, -.72), (-.12, -.7), (-.2, -.48), (-.14, -.2), (-.24, .08), (-.2, .26)), mat, .55)
        for x, y, r in ((-.2, .5, .125), (-.0, .56, .085), (.13, .5, .075), (.24, .4, .066), (.32, .28, .058)):
            c.puff(ell(x, y, r*.9, r*1.1), mat, .7)
    with c.at(-.44, .14, 1.05, 8, sx=-1): foot()
    with c.at(.46, -.2, 1.05, -8): foot()

@emoji("🫆")
def fingerprint(c):
    ink = tint("#5C63D6", "#3236A0", "#A8AEF6")
    w, out = .095, []
    for r, gaps in ((.17, (262,)), (.35, (205, 330)), (.53, (118, 250, 12)), (.71, (62, 196, 310)), (.89, (100, 150, 20))):
        g = ell(0, -.12 - .14*r, r, r*1.32 + .06).exterior.buffer(w/2)
        for a in gaps:
            t = np.radians(a)
            g = g.difference(stroke([(0, -.12), (3*np.cos(t), 3*np.sin(t))], .13) if r > .3 else stroke([(0, -.3), (0, -2)], .13))
        out.append(g)
    out.append(stroke([(0, .06), (0, -.34)], w))
    g = union(*out).intersection(ell(0, 0, .74, .93)).buffer(-.03).buffer(.03)
    with c.at(0, 0, 1, -12):
        for p in g.geoms:
            if p.area > .012:
                c.puff(p, ink, .8)
