from emojikit.palette import MOUTH
from emojikit.parts import *
from emojikit.people import *
from . import emoji
from .hands import toned


@toned("🧑")
def person(c, tone): bust(c, tone, shirt="purple", style="bun")

@toned("👨")
def man(c, tone): bust(c, tone, shirt="green")

@toned("👩")
def woman(c, tone): bust(c, tone, shirt="blue", style="long")

@toned("👮")
def police(c, tone):
    m = bust(c, tone, shirt="indigo", collar="blue", hat=True); police_cap(m)
    badge(c, .36, -.66, .235, .12)

@toned("👷")
def builder(c, tone):
    m = bust(c, tone, shirt="orange", collar="blue", hat=True); hard_hat(m)
    for k in (-1, 1):                 # reflective braces, following the chest
        m.tube([(k*x, y, z) for (x, y), z in zip(spline([(.3, -.4), (.34, -.55), (.34, -.72), (.34, -.9)], n=8), np.interp(np.linspace(0, 1, 25), [0, .35, 1], [.1, .18, .19]))], .05, "sun")

@toned("🙋")
def raising_hand(c, tone):
    with c.at(-.12, 0, .95):
        bust(c, tone, shirt="blue", style="long", arms=[[(.55, -.62, 0), (.84, -.5, .1), (.84, .02, .16)]])
        hand_at(c, 1, tone, (.84, .0, .16), turn=-6, s=.42)

@toned("🤷")
def shrugging(c, tone):
    with c.at(0, 0, .92):
        bust(c, tone, shirt="green", shrug=.05, arms=[[(k*.55, -.6, 0), (k*.84, -.74, .18), (k*.76, -.42, .34)] for k in (-1, 1)])
        for k in (-1, 1):
            hand_at(c, k, tone, (k*.76, -.44, .34), turn=k*-22, s=.33)

@toned("🙍")                       # the frown is the meaning, so this one has a mouth
def frowning(c, tone):
    bust(c, tone, shirt="purple", style="long", hair="blond" if tone in ("skin0", "skin1", "skin2") else None)
    with c.at(0, .16, .52):
        frown(c, .34, .19, -.4)

@emoji("🫂")                       # MSN ({) and (}): the two sides of the hug
def hug(c):
    with c.at(.37, .06, .68):
        c.depth = -.45
        bust(c, "skin0", shirt="blue", hair="hairdark")
    c.depth = 0
    with c.at(-.37, -.02, .68):
        bust(c, "skin0", shirt="green", hair="blond", arms=[[(.5, -.62, 0), (.8, -.74, .2), (1.2, -.6, .2)]])
        hand_at(c, 1, "skin0", (1.18, -.6, .2), "flat", turn=-66, s=.36, turned=True)
