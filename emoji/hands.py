from emojikit.parts import *
from emojikit.shapes import *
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
    c.hand(tone, "fist", 0, .16, 0, (0, -8, 0), 1.2)

@toned("✌")
def victory(c, tone):
    c.hand(tone, "victory", .02, -.16, 0, (0, -6, 0), .92)

@toned("👋")
def waving(c, tone):
    c.hand(tone, "open", .06, -.16, 0, (0, -10, 16), .84)
    for r in (.2, .34):
        c.line(arc(.52, .5, r+.12, r+.12, 5, 75), "#7E88AC", .05, .6)
        c.line(arc(-.6, -.5, r+.05, r+.05, 185, 255), "#7E88AC", .05, .6)


for _i, _mod in enumerate(TONES[1:], 1):     # stand-alone modifier swatches
    emoji(_mod)(lambda c, t=f"skin{_i}": c.puff(rbox(-.7, -.7, .7, .7, .22), t, .6))
