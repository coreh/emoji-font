"""Two people and more: hand in hand, in love, and whole families."""
from emojikit.figure import *
from emojikit.shapes import *
from . import emoji
from .figures import SKIRT, tail
from .hands import TONES

SIGN = {"person": "🧑", "man": "👨", "woman": "👩"}
OTHER = {"person": "orange", "man": "blue", "woman": "red"}           # the second of two alike


def pairs(single, a, b, join, both=False):
    """Register draw(c, (tone a, tone b), (who a, who b)) for the plain emoji, its five tones and every mixed pair.

    single: the one-character emoji (may be None); both: equal tones are also spelled out as sequences.
    """
    def deco(fn):
        for i, x in enumerate(TONES):
            if single:
                emoji(single+x)(framed(lambda c, t=(f"skin{i}",)*2: fn(c, t, (a, b))))
            for j, y in enumerate(TONES):
                if (not i) != (not j) or (single and i == j and not both):
                    continue
                emoji(SIGN[a]+x+join+SIGN[b]+y)(framed(lambda c, t=(f"skin{i}", f"skin{j}"): fn(c, t, (a, b))))
        return fn
    return deco


def second_hair(tone, i):
    """Two people without a skin tone: one golden, one brown, so that they stay two people."""
    return "hair" if tone == "skin0" and i else None


def colours(whos):
    first, second = CLOTHES[whos[0]], CLOTHES[whos[1]]
    return first, second if whos[0] != whos[1] else OTHER[whos[1]]


# ------------------------------------------------------------------ holding hands

HOLD = pose((0, -.14), (0, .28), 0, s=.96,
            armL=[(.27, .04), (.42, -.18, .02)], armR=[(-.27, .02), (-.34, -.22)],
            legL=[(.1, -.45), (.11, -.77)], legR=[(-.1, -.45), (-.11, -.77)], toeL=(.15, -.2, 1), toeR=(-.15, -.2, 1), handL="fist")

def holding_hands(c, tones, whos):
    for i, (k, tone, who, top) in enumerate(zip((1, -1), tones, whos, colours(whos))):
        with c.at(-k*.445, 0, .98, sx=k):
            c.depth = 0 if k > 0 else -.03
            skirt = dict(SKIRT, legs="indigo" if top != "red" else "red") if who == "woman" else {}
            if top == "red" and skirt:
                skirt["skirt"] = ("red", *SKIRT["skirt"][1:])
            person(c, HOLD, tone, who, dict(skirt, top=top), second_hair(tone, i))
    c.depth = 0

HAND = "\u200d🤝\u200d"
pairs(None, "person", "person", HAND)(holding_hands)
pairs("👭", "woman", "woman", HAND)(holding_hands)
pairs("👫", "woman", "man", HAND)(holding_hands)
pairs("👬", "man", "man", HAND)(holding_hands)


# ------------------------------------------------------------------ in love

def lovers_pose(yaw, roll, head, neck=(0, -.36), s=1.18):
    return pose((neck[0], neck[1]-.62), neck, yaw*.55, s=s, wide=1.45, cut=-.93, look=(yaw, 0, roll), head=head,
                armL=[(neck[0]+.36, -.8), (neck[0]+.36, -1.3)], armR=[(neck[0]-.36, -.8), (neck[0]-.36, -1.3)], handL="none", handR="none")

COUPLE = lovers_pose(26, -5, (-.45, -.06), (-.47, -.42))
KISS = lovers_pose(60, -9, (-.37, -.08), (-.5, -.42))

def big_heart(c, x, y, s):
    Model(c, x, y, .5, (6, -14, 0), s).slab(heart(0, 0, 1), .5, "red", bevel=.24)

def lovers(c, tones, whos, J, kiss=False):
    for i, (k, tone, who, top) in enumerate(zip((1, -1), tones, whos, colours(whos))):
        with c.at(0, 0, sx=k):
            c.depth = 0 if k > 0 else -.06
            person(c, J, tone, who, dict(top=top, sleeve=2, legs=None, low=9), second_hair(tone, i), hats=[("kiss", "tongue")] if kiss else [])
    c.depth = 0
    big_heart(c, 0, .58, .4)

LOVE, MWAH = "\u200d❤️\u200d", "\u200d❤️\u200d💋\u200d"
for _join, _single, _J, _k in ((LOVE, "💑", COUPLE, False), (MWAH, "💏", KISS, True)):
    _fn = lambda c, t, w, J=_J, k=_k: lovers(c, t, w, J, k)
    pairs(_single, "person", "person", _join)(_fn)
    for _a, _b in (("woman", "man"), ("man", "man"), ("woman", "woman")):
        pairs(None, _a, _b, _join)(_fn)


# ------------------------------------------------------------------ families

def relative(c, x, y, s, who, top, depth, style=None, hair=None):
    """One bust of the group; its shirt runs down to the common base line whatever its height."""
    base = (-.93-y)/s
    J = pose((0, base-.2), (0, -.36), 0, s=1.45, wide=1.4, cut=base, head=(0, .12),
             armL=[(.42, -.9), (.42, base-.5)], armR=[(-.42, -.9), (-.42, base-.5)], handL="none", handR="none")
    c.depth = depth
    with c.at(x, y, s):
        person(c, J, "skin0", who, dict(top=top, sleeve=2, legs=None, low=9), hair, style)
    c.depth = 0

def family(c, adults, kids):
    tops = colours(adults) if len(adults) == 2 else (CLOTHES[adults[0]],)
    ax, ks = ((-.45, .45), .54) if len(adults) == 2 else ((0,), .56) if len(kids) == 2 else ((-.24,), .7)
    kx = (-.36, .36) if len(adults) == 2 else (-.47, .47)
    if len(kids) == 1:
        kx = (0,) if len(adults) == 2 else (.42,)
    hairs = ("hair", "blond") if adults == ("man", "woman") else ("blond", "hair")
    for x, who, top, hair in zip(ax, adults, tops, hairs):
        relative(c, x, .34, .86, who, top, -.4, hair=hair)
    small = ("hair", "blond") if len(kids) == 2 else ("blond" if len(adults) == 2 and kids[0] == "girl" else "hair",)
    for x, kid, hair in zip(kx, kids, small):
        girl = kid == "girl"
        relative(c, x, -.93+.98*ks, ks, "woman" if girl else "man", "pink" if girl else "sun", .2, "pigtails" if girl else "short", hair)

_KID = {"boy": "👦", "girl": "👧"}
for _adults in (("man", "woman"), ("man", "man"), ("woman", "woman"), ("man",), ("woman",)):
    for _kids in (("boy",), ("girl",), ("girl", "boy"), ("boy", "boy"), ("girl", "girl")):
        emoji("\u200d".join([SIGN[a] for a in _adults]+[_KID[k] for k in _kids]))(framed(lambda c, a=_adults, k=_kids: family(c, a, k)))
