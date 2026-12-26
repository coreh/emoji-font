import numpy as np

from emojikit.parts import *
from emojikit import sculpt
from emojikit.canvas import material
from emojikit.palette import tint
from emojikit.props import Model
from emojikit.shapes import *
from emojikit.hand import aim, nails, to
from . import emoji

TONES = ["", *map(chr, range(0x1F3FB, 0x1F400))]


def toned(text):
    """Register the default yellow plus the five Fitzpatrick modifiers."""
    def deco(fn):
        for i, mod in enumerate(TONES):
            emoji(text+mod)(lambda c, t=f"skin{i}": fn(c, t))
        return fn
    return deco


@toned("👍")
def thumbs_up(c, tone):
    c.hand(tone, "thumb", -.1, -.22, 0, (0, 12, -90), 1.06)

@toned("👎")
def thumbs_down(c, tone):
    c.hand(tone, "thumb", -.1, .22, 0, (0, 12, -90), 1.06, mirror=True)

@toned("✊")
def raised_fist(c, tone):
    c.hand(tone, "fist", 0, .16, 0, (0, 8, 0), 1.2, True)

@toned("✌")
def victory(c, tone):
    c.hand(tone, "victory", -.02, -.16, 0, (0, 6, 0), .92, True)

@toned("👋")
def waving(c, tone):
    c.hand(tone, "open", .02, -.18, 0, (0, 10, 22), .88, True)
    for r in (.2, .34):
        c.line(arc(.3, .46, r+.12, r+.12, 5, 75), "#7E88AC", .05, .6)
        c.line(arc(-.42, -.42, r+.12, r+.12, 185, 255), "#7E88AC", .05, .6)


# ---------------------------------------------------------------- one hand
UP, DOWN, LEFT, RIGHT, FRONT, BACK = (0, 1, 0), (0, -1, 0), (-1, 0, 0), (1, 0, 0), (0, 0, 1), (0, 0, -1)


def hold(c, tone, pose, x, y, s, fingers=UP, palm=FRONT, right=True, z=0):
    """Hand with its fingers and palm facing the given directions."""
    c.hand(tone, pose, x, y, z, s=s, **aim(fingers, palm, right))


def single(text, *args, **kw):
    toned(text)(lambda c, tone: hold(c, tone, *args, **kw))


single("✋", "raised", -.1, -.22, .98, palm=(.1, 0, 1))
single("🤚", "raised", .1, -.22, .98, palm=(.1, 0, -1))
single("🖐", "splay", -.06, -.22, .98, palm=(.1, 0, 1))
single("🖖", "vulcan", -.06, -.22, .98, palm=(.1, 0, 1))
single("🫱", "raised", -.24, -.12, .98, (1, -.04, 0), BACK)
single("🫲", "raised", .24, -.12, .98, (-1, -.04, 0), BACK, right=False)
single("☝", "up", 0, -.2, .98, palm=(.1, 0, 1))
single("🤞", "crossed", 0, -.2, .98, palm=(.1, 0, 1))
single("🤘", "horns", 0, -.2, .98, palm=(.1, 0, 1))
single("🤟", "love", -.08, -.2, .98, palm=(.1, 0, 1))
single("🤙", "call", -.2, -.1, .96, (1, 0, 0), (.1, .1, 1), right=False)
single("👆", "aim", .05, -.22, .98, palm=BACK)
single("🖕", "middle", .05, -.22, .98, palm=BACK)
single("👇", "aim", -.05, .22, .98, DOWN, BACK)
single("👈", "aim", .22, -.1, .98, LEFT, BACK, right=False)
single("👉", "aim", -.22, -.1, .98, RIGHT, BACK)
single("👌", "ok", .12, -.32, 1.12, (.3, 1, 0), (-1, .3, .1))
single("🤏", "pinch", .3, -.1, 1.12, (-.75, .6, 0), (-.6, -.75, 0))
single("🤌", "bunch", .32, -.17, 1.1, UP, (-1, 0, 0))
single("🫰", "snap", 0, -.2, 1, (.12, 1, 0), BACK)
single("🫹", "thumb", .2, 0, 1.1, palm=(-.1, 0, 1), right=False)
single("🫺", "thumb", -.2, 0, 1.1, palm=(.1, 0, 1))

single("🫳", "droop", -.14, .1, .96, (1, .02, 0), (0, -1, -.3), right=False)
single("🫴", "offer", -.14, -.1, .96, (1, .02, 0), (0, 1, .35))
single("🫷", "push", -.28, -.18, 1.0, UP, (-1, 0, .22))
single("🫸", "push", .28, -.18, 1.0, UP, (1, 0, .22), right=False)
single("👊", "punch", -.06, .26, 1.55, (0, .12, 1), (0, -1, .12))
single("🫵", "you", -.2, .33, 1.42, (.02, .02, 1), (0, -1, .02))
single("🤛", "jab", -.08, .12, 1.22, LEFT, (0, -1, 0))
single("🤜", "jab", .08, .12, 1.22, RIGHT, (0, -1, 0), right=False)


# ---------------------------------------------------------------- two hands
NOISE = "#7E88AC"


def burst(c, x, y, angles, r=.3, s=.15):
    """Little wedges flying off a clap."""
    for a in angles:
        with c.at(x, y, rot=a-90):
            c.flat(poly((-s*.36, r+s), (s*.36, r+s), (0, r), r=.012), NOISE)


def both(c, tone, pose, x, y, s, fingers, palm, right=True):
    """A mirrored pair; the arguments describe the hand on the left of the picture."""
    flip = lambda v: (-v[0], v[1], v[2])
    hold(c, tone, pose, -x, y, s, fingers, palm, right)
    hold(c, tone, pose, x, y, s, flip(fingers), flip(palm), not right)


def sleeve(c, x, y, z, turn, mat, r=.3, length=.42):
    """A cuffed sleeve: opening at (x, y), leading down and away. turn: degrees from straight down, > 0 to the right."""
    m = Model(c, x, y, z, (0, 0, turn))
    m.lathe([(r-.04, -.1), (r-.02, .0), (r+.02, .02), (r+.05, 0), (r+.05, -.1), (r+.03, -.13), (r+.02, -.15), (r+.05, -length), (.01, -length)],
            mat, bevel=.015)


@toned("👏")
def clapping(c, tone):
    hold(c, tone, "press", .12, -.24, .9, (-.72, .7, 0), (.1, 0, -1), right=False, z=.2)
    hold(c, tone, "press", .1, -.16, .88, (-.56, .82, 0), (.1, 0, 1), z=-.2)
    burst(c, -.45, .4, (100, 128, 152), .32, .2)
    burst(c, .4, .3, (28, 52, 76), .34, .2)

@toned("🙌")
def raising(c, tone):
    both(c, tone, "raised", .6, -.42, .6, UP, FRONT)
    burst(c, 0, -.3, (54, 76, 104, 126), .78, .22)

@toned("👐")
def open_hands(c, tone):
    both(c, tone, "splay", .43, -.18, .58, (-.75, .66, 0), FRONT)

@toned("🤲")
def palms_up(c, tone):
    both(c, tone, "bowl", .4, -.28, .84, (.02, 1, 0), (0, .1, 1), right=False)

@toned("🫶")
def heart_hands(c, tone):
    both(c, tone, "heart", .68, -.06, .83, (.14, 1, 0), (1, -.14, 0), right=False)

@toned("🙏")
def folded(c, tone):
    both(c, tone, "pray", .2, .02, .84, (.11, 1, 0), RIGHT)
    for k in (-1, 1):
        sleeve(c, k*.42, -.5, 0, k*41, "blue", .28, .36)



# ---------------------------------------------------------------- handshake

def _grips():
    """Poses for a handshake: `near` shows its back, `far` lies behind it and wraps around its lower edge."""
    # Where the far hand's fingertips and thumb land, in its own space.
    f, up = SHAKE[1], SHAKE[2]

    def spot(x, y, z):
        dx, dy = (x-f[0])/SHAKE[0], (y-f[1])/SHAKE[0]
        return -(dx*up[0] + dy*up[1]), dx*f[2] + dy*f[3], (z+.36)/SHAKE[0]
    tips = dict(index=(-.60, -.17), middle=(-.44, -.26), ring=(-.27, -.34), pinky=(-.09, -.40))
    far = {n: to(n, spot(x, y, .08), (0, .3, -1), 1.35) for n, (x, y) in tips.items()}
    turn = lambda x, y, z: (-(x*up[0] + y*up[1]), x*f[2] + y*f[3], z)
    far |= dict(thumb=(turn(-.75, .15, .7), turn(-.7, 0, .75), turn(-.65, -.75, .1), 1.5), flow="all")
    near = dict(index=(10, 12, 10, -6), middle=(10, 12, 10, -2), ring=(11, 12, 10, 2), pinky=(12, 12, 10, 6),
                thumb=((-.5, .5, .7), (-.2, .8, .5), (0, .9, .4)))
    return near, far


# scale; far hand's place and finger direction; its thumb side
SHAKE = .84, (.36, .2, -.95, -.31), (-.31, .95)
NEAR, FAR = _grips()


def shake(c, left, right):
    s, (x, y, fx, fy), _ = SHAKE
    hold(c, left, NEAR, -x, y, s, (-fx, fy, 0), BACK)
    hold(c, right, FAR, x, y, s, (fx, fy, 0), FRONT, z=-.36)


toned("🤝")(lambda c, tone: shake(c, tone, tone))
for _a in range(1, 6):
    for _b in range(1, 6):
        if _a != _b:
            emoji(f"🫱{TONES[_a]}\u200d🫲{TONES[_b]}")(lambda c, a=_a, b=_b: shake(c, f"skin{a}", f"skin{b}"))


# ---------------------------------------------------------------- holding things

@toned("✍")
def writing(c, tone):
    hold(c, tone, "write", .22, .1, .98, LEFT, (0, -1, .15))
    m = Model(c, -.88, -.86, .3, (6, 0, -40))
    m.lathe([(.015, 0), (.09, .22), (.1, .26), (.1, 1.9), (.085, 1.94), (.01, 1.95)], ["indigo", "gold"], bevel=.01,
            band=lambda a, y: int(y < .2))

@toned("💅")
def polish(c, tone):
    colour = tint("#E8489C")
    rig = c.hand(tone, "tend", -.16, -.32, 0, s=.94, **aim((-.06, 1, 0), BACK, True))
    nails(c, rig, colour, 1.2)
    m = Model(c, .32, .5, .3, (0, 0, -42))
    m.lathe([(.01, -.06), (.05, .02), (.045, .12), (.02, .14), (.02, .26), (.085, .27), (.1, .3), (.115, .61), (.01, .62)], colour, bevel=.012)

@toned("🤳")
def selfie(c, tone):
    hold(c, tone, "grip", .4, .1, .72, (.12, 1, 0), (-.25, 0, 1), right=False)
    m = Model(c, .4, .1, 0, (0, -14, -7), .72)
    m.slab(rbox(-.33, -.18, .33, 1.05, .09), .13, "indigo", loc=(0, 0, .33), bevel=.05)
    screen = m.slab(rbox(-.27, -.1, .27, .97, .05), .03, "water", loc=(0, 0, .4), bevel=.01)
    p = [(*q, 0) for q in spline([(.3, -.42), (.12, -.68), (-.2, -.78), (-1.2, -.76)])]

    def arm(P):
        d = np.min([sculpt.capsule3(P, a, b, .2) for a, b in zip(p, p[1:])], 0)
        return sculpt.smax(d, -.92 - P[..., 0], .03)
    sculpt.add(c.col, "sleeve", sculpt.mesh(arm, (-1, -1.05, -.26), (.55, -.15, .26)), material("blue"))


for _i, _mod in enumerate(TONES[1:], 1):     # stand-alone modifier swatches
    emoji(_mod)(lambda c, t=f"skin{_i}": c.puff(rbox(-.7, -.7, .7, .7, .22), t, .6))
