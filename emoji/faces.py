"""Faces. Layout follows the MSN originals wherever one exists; the concept follows the Unicode name."""
import math

import numpy as np

from emojikit import masks, props
from emojikit.palette import BROW, INK, MOUTH, THROAT, TONGUE, WHITE
from emojikit.lettering import text
from emojikit.hand import POSES, aim
from emojikit.palette import glass, mist, tint
from emojikit.parts import *
from emojikit.shapes import *
from . import emoji


@emoji("😀")                       # MSN :D
def grinning(c):
    head(c); eyes(c, y=.24); brows(c, .62); open_smile(c)

@emoji("😃")
def smiley(c):
    head(c); eyes(c, y=.24, h=1.12); brows(c, .64); open_smile(c, sag=.05, h=.55, teeth=.26)

@emoji("😄")
def smile_eyes(c):
    head(c); happy_eyes(c, y=.16); brows(c, .56); open_smile(c, sag=.05, h=.55, teeth=.26)

@emoji("😁")
def beaming(c):
    head(c); happy_eyes(c, y=.16); brows(c, .54); open_smile(c, lines=True)

@emoji("😆")
def laughing(c):
    head(c); squeezed_eyes(c); open_smile(c, sag=.05, h=.55, teeth=.26)

@emoji("😅")
def sweat_smile(c):
    head(c); happy_eyes(c, y=.16); open_smile(c, sag=.05, h=.52, teeth=.26); props.tear(c, .6, .58, .55, .27, -8)

@emoji("😂")
def joy(c):
    head(c); happy_eyes(c); brows(c, tilt=.05); open_smile(c, sag=.03, h=.57, teeth=.26)
    props.tear(c, -.76, -.1, .5, .24, -38); props.tear(c, .76, -.1, .5, .24, 38)

@emoji("🙂")                       # MSN :)
def slight_smile(c):
    head(c); eyes(c); smile(c)

@emoji("🙃")
def upside_down(c):
    head(c)
    with c.at(rot=180):
        eyes(c); smile(c)

@emoji("😉")                       # MSN ;)
def winking(c):
    head(c)
    with c.turned(17, 0):
        wink(c, "left"); eyes(c, sides="right", dy=(0, .06)); brows(c, .5, tilt=-.05, sides="left")
        brows(c, .56, sides="right")
        smile(c, .36, .2, -.36, -.02, lean=-.07)

@emoji("😊")
def blushing(c):
    head(c); blush(c); brows(c, .52); happy_eyes(c); smile(c)

@emoji("😇")
def angel(c):
    with c.at(0, -.1, .92):
        head(c); happy_eyes(c); smile(c)
    props.halo(c)

@emoji("😍")
def heart_eyes(c):
    head(c); open_smile(c, sag=.05, h=.52, teeth=.26)
    heart_shape(c, -.36, .2, .3, 10); heart_shape(c, .36, .2, .3, -10)

@emoji("🤩")
def star_struck(c):
    head(c); open_smile(c, sag=.05, h=.52, teeth=.26)
    star_shape(c, -.37, .22, .4, 10, "orange"); star_shape(c, .37, .22, .4, -10, "orange")

@emoji("😘")
def kissing_heart(c):
    head(c)
    with c.turned(14, 0):
        wink(c, "left"); eyes(c, sides="right"); brows(c, sides="right"); kiss_mouth(c, .06, -.46)
    heart_shape(c, .64, -.5, .3, -12)

@emoji("😋")
def yum(c):
    head(c); happy_eyes(c); smile(c, .4, .26, -.3); tongue(c, .27, -.45, .72, 32)

@emoji("😛")                       # MSN :P
def tongue_out(c):
    head(c)
    with c.turned(-12, 0):
        eyes(c); smile(c, .4, .15, -.32, lean=.03); tongue(c, .14, -.45, 1.0, 12)

@emoji("😜")
def zany_wink(c):
    head(c)
    with c.turned(-12, 0):
        wink(c, "left"); eyes(c, (0, 0), sides="right", w=1.2, h=1.05, pupil=(.7, .75))
        smile(c, .4, .15, -.32, lean=.03); tongue(c, .1, -.45, 1.0, 8)

@emoji("🤔")                       # MSN *-)
def thinking(c):
    head(c); eyes(c, (.7, .8), w=1.1, h=.95, pupil=(.75, .75))
    c.line(spline([(-.6, .62), (-.4, .55), (-.18, .4)]), BROW, .078, .5); brows(c, .6, sides="right", arch=.1)
    c.line([(-.1, -.36), (.32, -.32)], MOUTH, .066)
    c.hand("skin0", "aim", -.42, -.72, .85, s=.54, **aim((1, .12, 0), (0, .1, -1), True))      # own hand: we see its back

@emoji("😐")                       # MSN :|
def neutral(c):
    head(c); eyes(c, (0, 0), pupil=(.62, .62)); brows(c); flat_mouth(c)

@emoji("😑")
def expressionless(c):
    head(c); closed_pills(c, sag=0, at=0); flat_mouth(c)

@emoji("🙄")                       # MSN 8-)
def rolling_eyes(c):
    head(c); eyes(c, (.2, 1), w=1.12, h=.95, pupil=(.85, .6)); brows(c, .54); flat_mouth(c, .18, -.56)

@emoji("😏")
def smirking(c):
    head(c)
    with c.turned(14, 0):
        eyes(c, (1, -1), lid=.24); brows(c, .42, arch=.05)
        smile(c, .3, .1, -.42, .04, lean=.09)

@emoji("😌")
def relieved(c):
    head(c); closed_pills(c); brows(c, .5, tilt=.02); smile(c, .26, .14, -.42)

@emoji("😴")
def sleeping(c):
    head(c); closed_pills(c, at=-.45); o_mouth(c, .13, .14, -.47); props.zzz(c)

@emoji("🥱")                       # MSN |-)
def yawning(c):
    head(c); brows(c, .56, arch=.06, half=.2); closed_pills(c, y=.2, h=.82, sag=.0, at=-.2)
    m = rbox(-.27, -.62, .27, -.08, .1)
    open_mouth(c, m)
    c.flat(rbox(-1, -.19, 1, 0, .001).intersection(m), WHITE); c.rim(m, MOUTH, .046)

@emoji("😎")                       # MSN (H)
def cool(c):
    head(c)
    with c.turned(-18, 0):
        open_smile(c, .35, -.36, .07, .28)
    props.sunglasses(c, -18)

@emoji("🥳")                       # MSN <:o)
def partying(c):
    with c.at(.06, -.12, .88):
        head(c)
        with c.turned(16, 0):
            happy_eyes(c); blush(c, alpha=.5); kiss_mouth(c, .06, -.42)
        props.horn_blower(c, .34, -.45, .78, (34, 0, -80), .8)
    props.party_hat(c, -.4, .56, .3, (12, 0, 32), .6)
    for x, y, col in ((.3, .86, "#EC4632"), (.62, .76, "#4FA55A"), (.86, .5, "#5558B4"), (-.88, -.1, "#EC4632"),
                      (-.84, -.5, "#5558B4"), (-.6, -.84, "#F8A02C"), (.72, -.82, "#EC4632"), (.94, .1, "#F8A02C")):
        c.flat(affinity.rotate(rbox(x-.06, y-.05, x+.06, y+.05, .01), x*200), col)

@emoji("😕")                       # MSN :S
def confused(c):
    head(c); eyes(c, (0, 0), w=.95, h=.95, pupil=(.72, .85)); squiggle(c)

@emoji("😮")                       # MSN :O
def surprised(c):
    head(c)
    with c.turned(14, 2):
        eyes(c, y=.18, h=1.1, dy=(-.04, .02)); brows(c, .56)
        o_mouth(c, .15, .19, -.5)

@emoji("😳")                       # MSN :$
def flushed(c):
    head(c)
    with c.turned(-12, 2):
        blush(c, .42, -.24, .24, .95); eyes(c, (.8, .8), y=.16, h=1.02, pupil=(.85, .95)); brows(c, .54, tilt=.03); flat_mouth(c, .2, -.56)

@emoji("🙁")                       # MSN :(
def slight_frown(c):
    head(c); eyes(c, (0, 1)); frown(c)

@emoji("😢")
def crying(c):
    head(c); eyes(c, (0, 1)); brows(c, .5, tilt=.07); frown(c, .3, .17); props.tear(c, -.5, -.32, .74, .25)

@emoji("😬")                       # MSN 8o|
def grimacing(c):
    head(c); eyes(c, (0, 0), y=.16, h=.98, pupil=(.72, .72))
    gritted_teeth(c)

@emoji("😭")
def sobbing(c):
    head(c)
    closed_pills(c, y=.14, slant=.05, sag=.02, at=-.25); brows(c, .54, tilt=.1); o_mouth(c, .17, .2, -.42, teeth=True)
    for s in (-1, 1):                                   # the tears run all the way to the edge of the face
        x = s*.42
        c.puff(union(blob((x-.15, .04), (x, .08), (x+.15, .04), (x+.15, -.3), (x+.16, -.7), (x+.2, -1), (x-.2, -1), (x-.16, -.7), (x-.15, -.3))).intersection(ell(0, 0, .89)), "water", .45)
        for d in (-.05, .06):
            c.line([(x+d, -.12), (x+d*1.2, -.66)], WHITE, .024, .5)

@emoji("😱")
def screaming(c):
    head(c, "scared"); eyes(c, (0, 0), y=.16, w=1.15, h=1.05, pupil=(.5, .5)); brows(c, .58, tilt=.05); o_mouth(c, .15, .24, -.52)
    for s in (-1, 1):
        c.hand("skin0", "flat", s*.65, -.53, .5, (-10, 180, s*-8), .42, mirror=s < 0)

@emoji("😡")                       # MSN :@
def pouting(c):
    head(c, "angry")
    with c.turned(-12, 0):
        eyes(c, (.4, -.6), y=.1, pupil=(.85, 1), lid=.16, slant=20)
        for s in (-1, 1):
            c.line(spline([(s*.6, .5), (s*.4, .46), (s*.15, .28)]), "#4A0C08", .062, .5)
        snarl(c, "#5E0E08")

@emoji("😈")                       # MSN (6)
def devil_smile(c):
    props.horns(c); head(c, "devil", .84); eyes(c, (0, -1), lid=.16, slant=20)
    for s in (-1, 1):
        c.line(spline([(s*.58, .5), (s*.38, .46), (s*.13, .28)]), "#2A0E52", .06, .5)
    smile(c, .42, .26, -.3, color="#2E1250")

@emoji("🤢")
def nauseated(c):
    head(c, "sick"); blush_green = "#4E7A12"
    for s in (-1, 1):
        c.soft(s*.58, -.26, .24, .2, blush_green, .75)
    eyes(c, (0, -.6)); brows(c, tilt=.08)
    c.line(spline([(-.38, -.52), (-.22, -.44), (-.06, -.52), (.1, -.44), (.24, -.52), (.38, -.46)]), "#4A5A10", .064)


# ---------------------------------------------------------------- love and play

@emoji("🤣")                       # MSN had no roll, so the :D tips over
def rofl(c):
    with c.at(0, 0, .95):
        head(c)
        with c.at(rot=28):
            squeezed_eyes(c); open_smile(c, w=.58, y=-.12, sag=.03, h=.62, teeth=.24)
    props.tear(c, -.68, -.5, .5, .27, -62); props.tear(c, .7, .3, .5, .27, 104)

@emoji("🫠")
def melting(c):
    body = blob((0, .9), (.54, .73), (.83, .3), (.84, -.1), (.72, -.42), (.8, -.6), (.96, -.72), (.84, -.86), (.5, -.8), (.26, -.92), (-.06, -.86),
                (-.34, -.93), (-.56, -.82), (-.84, -.88), (-.96, -.72), (-.8, -.58), (-.74, -.36), (-.84, -.08), (-.83, .3), (-.54, .73))
    c.puff(body, "yellow", .9)
    with c.at(.02, .08, 1, -10):                                        # the face slides down one side
        eyes(c, (0, 0), dy=(.05, -.12)); brows(c, .53, dy=(.05, -.12))
        c.line(spline([(-.42, -.14), (-.34, -.32), (-.1, -.45), (.16, -.46), (.36, -.38), (.44, -.28)]), MOUTH, .066)

@emoji("🫫")
def cracking(c):
    """A brave smile on a head that is falling apart."""
    cut = [(1.2, .0), (.7, .06), (.62, .24), (.46, .16), (.34, .38), (.2, .36), (.1, .6), (-.06, .6), (-.08, 1.2)]
    ball = ell(0, 0, .88)
    chip = poly(*cut, (1.2, 1.2))
    with c.at(-.05, -.06, .94):
        c.puff(ball, "yellow")
        hole = chip.intersection(ball)
        c.flat(hole, "#B4660A"); c.fade(hole, "#5A2408", .3, .9, 1)
        for p, w in (([(.46, .16), (.52, -.08), (.42, -.24), (.56, -.42), (.48, -.6)], .05), ([(.42, -.24), (.28, -.28)], .035),
                     ([(-.06, .6), (-.24, .5), (-.38, .64), (-.6, .5)], .045), ([(-.88, .0), (-.7, -.12), (-.74, -.32), (-.52, -.44), (-.56, -.7)], .05)):
            c.line(p, "#8A4206", w, .7)
        with c.at(-.16, -.04):
            eyes(c, (.4, .8), pupil=(.85, .85), dy=(0, -.04), h=.92, w=.95); smile(c, .27, .14, -.4)
    c.depth = .12
    with c.at(.1, .1, .94, -5):
        c.puff(chip.intersection(ell(0, 0, .86)).buffer(-.03).buffer(.02), "yellow", .55)
    c.depth = 0

@emoji("🥰")
def smiling_hearts(c):
    with c.at(0, 0, .97):
        head(c); blush(c); happy_eyes(c, y=.1); brows(c, .5); smile(c, .34, .2)
    heart_shape(c, .62, .7, .29, -14); heart_shape(c, -.7, -.36, .27, 14); heart_shape(c, .5, -.66, .27, -8)

@emoji("😗")
def kissing(c):
    head(c); eyes(c, (0, -.3)); kiss_mouth(c, 0, -.46)

@emoji("😚")
def kissing_closed(c):
    head(c)
    with c.turned(12, 0):
        blush(c); closed_pills(c); brows(c, .52, tilt=.03); kiss_mouth(c, .02, -.44)

@emoji("😙")
def kissing_smiling(c):
    head(c)
    with c.turned(12, 0):
        happy_eyes(c); brows(c, .54); kiss_mouth(c, .02, -.44)

@emoji("☺")
def smiling(c):
    head(c)
    with c.turned(-12, -4):
        blush(c, .56, -.14, .3, .9); happy_eyes(c); brows(c, .54); smile(c, .3, .22, -.32)

@emoji("🥲")
def smiling_tear(c):
    head(c); eyes(c, (0, .1), pupil=(.95, .95)); brows(c, .5, tilt=.08); smile(c, .34, .2, -.4); props.tear(c, -.5, -.28, .74, .25)

@emoji("🤪")
def zany(c):
    head(c)
    with c.at(rot=-14):
        eyes(c, (.3, .5), "left", .95, .68, (.62, .72)); eyes(c, (-.3, -.4), "right", 1.7, 1.15, (.6, .7), dy=(0, .1))
        open_smile(c, sag=.05, h=.48, teeth=.26); tongue(c, .1, -.46, 1.1, 6)

@emoji("😝")
def squint_tongue(c):
    head(c); squeezed_eyes(c); open_smile(c, .46, -.2, .03, .38, teeth=.28); tongue(c, 0, -.4, 1.25, 0)

@emoji("🤑")
def money_mouth(c):
    head(c); open_smile(c, sag=.05, h=.44, teeth=.28)
    for s in (-1, 1):
        eye = pill(s*.35, .24, .2, .3)
        c.flat(eye, WHITE); c.fade(eye, "#5A68A8", .4, .04, 2.2); c.flat(text("$", s*.35, .24, .43, .3), "#2F8F4A"); c.rim(eye, "#5E3A0A", .03)
    with c.at(0, -.42, 1, 0):
        note = rbox(-.21, -.42, .21, .04, .05).union(rbox(-.21, -.44, .21, -.2, .1))
        c.puff(note, "green", .45); c.flat(text("$", 0, -.2, .32), "#E4F8D8")


# ---------------------------------------------------------------- unimpressed

@emoji("🤨")                       # MSN 8-| crossed with *-)
def raised_brow(c):
    head(c); eyes(c, (.2, 0), sides="left", h=.86, lid=.2, pupil=(.85, .85)); eyes(c, (.2, 0), sides="right", h=1.05, pupil=(.85, .85))
    brows(c, .4, tilt=-.03, arch=-.01, sides="left"); brows(c, .62, arch=.09, half=.21, sides="right"); flat_mouth(c, .27, -.52, .02)

@emoji("😶")
def no_mouth(c):
    head(c); eyes(c, (0, 0), y=.06)

@emoji("😒")                       # MSN ^o) unimpressed
def unamused(c):
    head(c); eyes(c, (1, .1), h=.95, lid=.36, y=.14, pupil=(.95, .95))
    for s in (-1, 1):
        c.line([(s*EX-.17, .2), (s*EX+.17, .2)], INK, .05)
    brows(c, .42, tilt=-.05, arch=.02); frown(c, .28, .14, -.58, .04)

@emoji("🫤")
def diagonal_mouth(c):
    head(c); eyes(c, (0, 0), pupil=(.9, .9)); brows(c, .52, tilt=.03)
    c.line(spline([(-.32, -.6), (-.1, -.55), (.12, -.44), (.32, -.36)]), MOUTH, .07)

@emoji("🙂‍↔")
def shaking_head(c):
    with c.at(0, 0, .84):
        head(c)
        with c.turned(-20, 0):
            closed_pills(c); smile(c, .3, .15, -.4)
    motion_arcs(c, .82, 153, 207, w=.045); motion_arcs(c, .82, -27, 27, w=.045)

@emoji("🙂‍↕")
def nodding(c):
    with c.at(0, 0, .84):
        head(c)
        with c.turned(0, -20):
            closed_pills(c); smile(c, .3, .15, -.4)
    motion_arcs(c, .82, 63, 117, w=.045); motion_arcs(c, .82, 243, 297, w=.045)

@emoji("🫨")
def shaking(c):
    for k in (-1, 1):                                   # ghosts of where the head was a moment ago
        props.Model(c).ball(k*.13, k*.04, -.3, .72, glass("#FFC81E", .3))
    with c.at(0, 0, .82, 7):
        head(c)
        for k, a in ((-1, .55), (1, .55)):
            for s in (-1, 1):
                x = s*EX + k*.1
                c.fade(pill(x, .15, .13, .22), "#C87A0C", a, a, 0)
            c.fade(ell(k*.1, -.44, .15, .17), "#C87A0C", a, a, 0)
        eyes(c, (0, 0), y=.15, h=.92, w=.95, pupil=(.6, .6)); brows(c, .56); o_mouth(c, .14, .17, -.44)
    motion_arcs(c, .84, 24, 66, gap=.11); motion_arcs(c, .84, 204, 246, gap=.11)

@emoji("😔")
def pensive(c):
    head(c); closed_pills(c, y=.06, slant=.02, sag=.05, at=-.45); brows(c, .5, tilt=.08); frown(c, .19, .06, -.53)

@emoji("😞")
def disappointed(c):
    head(c)
    with c.turned(0, -9):
        closed_pills(c, slant=.06, sag=.0, at=-.3); brows(c, .5, tilt=.1, arch=.03); frown(c, .33, .2, -.6)

@emoji("😓")
def downcast_sweat(c):
    head(c)
    with c.turned(8, -6):
        closed_pills(c, y=.08, sag=0, at=-.2); brows(c, .46, tilt=.05, arch=.04); frown(c, .28, .15, -.56)
    props.tear(c, -.44, .62, .6, .31, 6)


# ---------------------------------------------------------------- worried and shocked

@emoji("😟")
def worried(c):
    head(c); eyes(c, (.9, .5), h=.95, pupil=(.85, .85)); brows(c, .5, tilt=.11); open_frown(c, .19, -.6, .17)

@emoji("☹")
def frowning(c):
    head(c)
    with c.turned(0, -7):
        eyes(c, (0, -1), y=.16); frown(c, .45, .3, -.66)

@emoji("😯")
def hushed(c):
    head(c); eyes(c, (0, .4), h=.95, pupil=(.85, .85)); brows(c, .56, arch=.1); o_mouth(c, .1, .12, -.46)

@emoji("😲")
def astonished(c):
    head(c); eyes(c, (0, 0), y=.2, w=1.15, h=1.15, pupil=(.5, .5)); brows(c, .64, arch=.1); o_mouth(c, .2, .25, -.46, teeth=True)

@emoji("🫪")
def distorted(c):
    """Shock bends the whole head, as in a funfair mirror."""
    c.puff(blob((-.16, .9), (.3, .8), (.72, .6), (.92, .2), (.72, -.16), (.5, -.4), (.52, -.7), (.24, -.92), (-.2, -.9), (-.56, -.72), (-.6, -.42), (-.78, -.14),
                (-.92, .22), (-.66, .68)), "yellow", .9)
    with c.at(-.06, .1):
        eyes(c, (0, 0), "left", 1.75, 1.25, (.34, .5)); eyes(c, (0, 0), "right", 1.15, .85, (.4, .55), dy=(0, .1))
    c.line(spline([(-.72, .56), (-.46, .68), (-.2, .6)]), BROW, .078, .7); c.line(spline([(.16, .58), (.38, .62), (.56, .48)]), BROW, .078, .7)
    m = blob((-.3, -.32), (-.02, -.38), (.24, -.3), (.32, -.5), (.18, -.7), (-.1, -.72), (-.36, -.6), (-.4, -.44))
    open_mouth(c, m); c.rim(m, MOUTH, .046)

@emoji("🥺")
def pleading(c):
    head(c); puppy_eyes(c); brows(c, .5, tilt=.1); frown(c, .14, .07, -.52)

@emoji("🥹")
def holding_tears(c):
    head(c); puppy_eyes(c, wet=True); brows(c, .5, tilt=.1); smile(c, .24, .13, -.44)

@emoji("😦")
def frowning_open(c):
    head(c); eyes(c, (0, .2), pupil=(.9, .9)); open_frown(c, .28, -.66, .3)

@emoji("😧")
def anguished(c):
    head(c); eyes(c, (0, 0), h=1.15, w=1.35, pupil=(.38, .42), y=.2); brows(c, .62, tilt=.12); open_frown(c, .38, -.72, .44, teeth=True)

@emoji("😨")
def fearful(c):
    head(c, "scared"); eyes(c, (0, 0), h=1.05, w=1.1, pupil=(.55, .55), y=.14); brows(c, .54, tilt=.1); open_frown(c, .33, -.68, .34)

@emoji("😰")
def anxious_sweat(c):
    head(c, "scared"); eyes(c, (.7, .6), h=.95, y=.14); brows(c, .5, tilt=.09); open_frown(c, .3, -.66, .26, teeth=True)
    props.tear(c, -.62, -.42, .62, .3)

@emoji("😥")
def sad_relieved(c):
    head(c); closed_pills(c, slant=.04, sag=.04); brows(c, .52, tilt=.1); frown(c, .3, .17, -.6); props.tear(c, -.62, -.36, .64, .28)

@emoji("😖")
def confounded(c):
    head(c); squeezed_eyes(c); brows(c, .5, tilt=-.06); zigzag_mouth(c)

@emoji("😣")
def persevering(c):
    head(c); closed_pills(c, y=.1, slant=.04, sag=-.05, at=.05, h=.8); brows(c, .46, tilt=.08); frown(c, .28, .17, -.62)

@emoji("😩")
def weary(c):
    head(c); closed_pills(c, y=.14, slant=.08, sag=.0, at=-.3); brows(c, .54, tilt=.13); open_frown(c, .42, -.68, .52, teeth=True)

@emoji("😫")
def tired(c):
    head(c); squeezed_eyes(c); open_frown(c, .42, -.68, .52, teeth=True)

@emoji("😠")
def angry(c):
    head(c); eyes(c, (0, -.6), y=.08, pupil=(.85, 1), lid=.16, slant=20)
    for s in (-1, 1):
        c.line(spline([(s*.6, .48), (s*.4, .44), (s*.15, .26)]), BROW, .078, .5)
    frown(c, .32, .17, -.62)


# ---------------------------------------------------------------- with hands

@emoji("🤗")
def hugging(c):
    with c.at(0, .12, .86):
        head(c); blush(c, alpha=.5); happy_eyes(c); smile(c, .4, .26, -.26)
    for k in (-1, 1):
        c.hand("skin0", "splay", k*.68, -.66, .7, (-14, k*-12, k*-40), .4, mirror=k < 0)

@emoji("🤭")
def hand_over_mouth(c):
    head(c); blush(c, .56, -.06, .24, .6); happy_eyes(c, y=.16); brows(c, .56)
    c.hand("skin0", "raised", .14, -.6, .92, (8, 180, 58), .56)

@emoji("🫢")
def gasp_hand(c):
    head(c); eyes(c, (0, 0), y=.2, w=1.1, h=1.1, pupil=(.6, .6)); brows(c, .62, arch=.1)
    c.hand("skin0", "raised", .14, -.6, .92, (8, 180, 58), .56)

@emoji("🫣")
def peeking(c):
    head(c); eyes(c, (-.1, 0), sides="right", w=1.45, h=1.2, pupil=(.75, .85), y=.16, dy=(0, 0)); brows(c, .6, tilt=.06); frown(c, .16, .07, -.66)
    gap = dict(index=(2, 4, 3, 22), middle=(2, 5, 4, -15), ring=(3, 6, 4, -9), pinky=(5, 8, 5, -8),
               thumb=((-.85, .5, .2), (-.86, .5, .1), (-.8, .6, .05)))
    c.hand("skin0", "raised", -.36, -.3, .82, (6, 180, -4), .64, mirror=True)
    c.hand("skin0", gap, .33, -.4, .86, (6, 180, 6), .62)

@emoji("🤫")                       # MSN :-# secret telling
def shushing(c):
    with c.at(0, .06, .93):
        head(c)
        eyes(c, (.75, .2), y=.18); brows(c, .6, dy=(.05, -.02)); flat_mouth(c, .23, -.36)
    c.hand("skin0", "aim", .1, -.72, .95, s=.54, **aim((-.06, 1, 0), (-.45, 0, -1)))

@emoji("🫡")
def saluting(c):
    with c.at(.13, -.08, .84):
        head(c); eyes(c, (0, .4)); brows(c, .54, sides="right"); flat_mouth(c, .3, -.5)
    c.hand("skin0", dict(POSES["raised"], thumb=((-.6, .75, .2), (-.3, .94, .1), (-.2, .98, 0))), -.6, .32, .72, **aim((.88, .42, .1), (.3, -.72, -.55), True), s=.52)

# ---------------------------------------------------------------- mouths and noses

@emoji("🤐")                       # MSN :-#
def zipper_mouth(c):
    head(c); eyes(c, (0, .3)); brows(c, .54); props.zipper(c)

@emoji("🫥")
def dotted_line(c):
    for i in range(12):
        c.puff(stroke(arc(0, 0, .84, .84, i*30+6, i*30+20, 10), .11), "yellow", .8)
    eyes(c, (0, 0), pupil=(.62, .62)); flat_mouth(c)

@emoji("😶‍🌫")
def in_clouds(c):
    with c.at(0, .03, .94):
        head(c); eyes(c, (0, 0), y=.18)
    fog = mist("#F6F8FF", .8)
    props.smoke(c, [(-.72, -.42, .5, .27), (-.42, -.34, .8, .27), (-.08, -.4, .9, .29), (.28, -.33, .88, .27), (.64, -.4, .6, .28), (-.5, -.66, .6, .27),
                    (-.1, -.72, .7, .27), (.36, -.68, .65, .28), (.86, -.52, .4, .14), (-.9, -.56, .3, .13)], fog, .09)
    props.smoke(c, [(-.78, .3, .45, .2), (-.58, .5, .5, .2), (-.64, .16, .6, .13)], fog, .08)
    props.smoke(c, [(.5, .7, .4, .18), (.74, .5, .4, .21), (.8, .26, .45, .14)], fog, .08)

@emoji("😮‍💨")
def exhaling(c):
    with c.at(-.06, .06, .93):
        head(c)
        with c.turned(16, -4):
            closed_pills(c, slant=.03); brows(c, .52, tilt=.1); o_mouth(c, .1, .09, -.44)
    props.smoke(c, [(.36, -.44, .9, .07), (.5, -.54, .9, .13), (.68, -.44, .85, .15), (.66, -.68, .85, .16), (.82, -.58, .8, .13), (.48, -.7, .85, .11)], mist("#EEF3FF", .92))

@emoji("🤥")
def lying(c):
    with c.at(-.08, 0, .92):
        head(c)
        with c.turned(14, 0):
            eyes(c, (1, 0), h=.85, y=.22); brows(c, .54, tilt=.07); frown(c, .24, .1, -.6, -.06)
    p = spline([(.08, -.14), (.4, -.17), (.66, -.17), (.83, -.15)], n=8)
    props.Model(c).tube([(x, y, z) for (x, y), z in zip(p, np.linspace(.74, 1.0, len(p)))], np.interp(np.linspace(0, 1, len(p)), [0, .3, .75, 1], [.17, .115, .11, .135]).tolist(), "skin0")

@emoji("😤")                       # MSN 8o| huff
def steaming(c):
    with c.at(0, .08, .92):
        head(c)
        for s in (-1, 1):
            c.line(spline([(s*.6, .5), (s*.4, .46), (s*.15, .26)]), BROW, .078, .5)
        closed_pills(c, y=.05, slant=-.05, h=.85); frown(c, .26, .12, -.5)
    for k in (-1, 1):
        props.smoke(c, [(k*.13, -.2, .9, .05), (k*.24, -.33, .9, .085), (k*.4, -.48, .85, .14), (k*.63, -.5, .78, .17), (k*.46, -.7, .8, .17), (k*.72, -.72, .68, .16)], mist("#EEF3FF", .92), k=.07)

@emoji("😪")
def sleepy(c):
    head(c)
    with c.turned(-10, 0):
        closed_pills(c); brows(c, .52, tilt=.06); o_mouth(c, .15, .1, -.52)
    props.Model(c, .42, -.46, .95, (0, 0, 52), .42).lathe([(math.sin(t)*math.sin(t/2)**1.5*.72+1e-3, math.cos(t)) for t in np.linspace(.02, math.pi-.02, 40)],
                                                         "water", bevel=0, smooth=180)

@emoji("🤤")
def drooling(c):
    head(c); closed_pills(c); brows(c, .52, tilt=.04)
    m = blob((-.4, -.28), (0, -.38), (.4, -.28), (.3, -.52), (0, -.62), (-.3, -.52))
    open_mouth(c, m, .4); c.rim(m, MOUTH, .046)
    c.puff(union(capsule((.27, -.46), (.27, -.72), .06, .05), ell(.27, -.8, .085, .1), capsule((.27, -.66), (.27, -.8), .045, .08)), "water", .9)

@emoji("🫩")                       # MSN 8-| after an all-nighter
def eye_bags(c):
    head(c)
    for s in (-1, 1):
        c.soft(s*EX, -.09, .3, .24, "#8A5AA8", .95)
        c.line(arc(s*EX, -.02, .2, .17, 215, 325), "#7A3E78", .045, .6)
    eyes(c, (0, .1), h=.95, lid=.42, y=.12, pupil=(.9, .9))
    for s in (-1, 1):
        c.line([(s*EX-.18, .155), (s*EX+.18, .155)], INK, .05)
    brows(c, .42, tilt=.07); flat_mouth(c, .17, -.54)


# ---------------------------------------------------------------- unwell

@emoji("😷")
def medical_mask(c):
    head(c); closed_pills(c, y=.16); brows(c, .54, tilt=.04); props.face_mask(c, tint("#A8D4F4"))

@emoji("🤒")                       # MSN +o(
def thermometer_face(c):
    head(c)
    with c.turned(-10, 0):
        blush(c, .52, -.16, .24, .8); eyes(c, (0, .5), lid=.2, slant=-14); brows(c, .5, tilt=.1); frown(c, .24, .12, -.58)
    props.thermometer(c, .0, -.52, .98, (0, 0, -52), .72)

@emoji("🤕")
def head_bandage(c):
    head(c); eyes(c, (0, -.2)); frown(c, .26, .13, -.6); brows(c, .46, tilt=.09, sides="left")
    a = affinity.rotate(rbox(-1.2, .5, 1.2, 1.2, .001), 9, origin=(0, 0)); b = affinity.rotate(rbox(-1.2, .26, 1.2, .66, .001), -24, origin=(0, .1))
    props.wrapped(c, b, .04, "white"); props.wrapped(c, a, .06, "white")
    props.wrapped(c, affinity.rotate(rbox(-1.2, .72, 1.2, 1.2, .001), -8, origin=(0, 0)), .085, "white")

@emoji("🤮")
def vomiting(c):
    with c.at(0, .1, .9):
        head(c); squeezed_eyes(c); brows(c, .48, tilt=.08)
        m = ell(0, -.42, .3, .26); open_mouth(c, m); c.rim(m, MOUTH, .046)
    bile = glass("#7EC82C", .5)
    props.smoke(c, [(x, y, z, r) for x, y, z, r in ((-.1, -.32, .7, .14), (.1, -.32, .7, .14), (0, -.44, .8, .19), (-.12, -.58, .82, .17), (.12, -.56, .82, .17),
                    (0, -.7, .8, .2), (-.28, -.8, .7, .16), (.26, -.8, .7, .17), (-.5, -.86, .6, .1), (.5, -.85, .6, .11), (.02, -.84, .75, .14))], bile, .06)
    for x, y, r in ((-.74, -.82, .06), (.76, -.76, .07), (.66, -.92, .045), (-.62, -.66, .045)):
        props.Model(c).ball(x, y, .5, r, bile)

@emoji("🤧")
def sneezing(c):
    with c.at(.06, .05, .93):
        head(c)
        with c.turned(-8, 0):
            squeezed_eyes(c); brows(c, .46, tilt=.08); wobbly_mouth(c, .26, -.55)
    tissue(c, -.1, -.3, .9)
    for x, y, r in ((-.88, -.1, .05), (-.86, -.3, .04)):
        props.tear(c, x, y, .3, r*2, 60)

def tissue(c, x, y, z):
    """A paper handkerchief held to the nose, its corner hanging down to the lower left."""
    keep, c.depth = c.depth, .55
    with c.at(x, y):
        c.puff(blob((.16, .2), (.3, .06), (.24, -.1), (.34, -.3), (.1, -.26), (-.06, -.46), (-.22, -.34), (-.62, -.42), (-.42, -.16), (-.2, .08), (0, .2)), "white", .6)
        for p, w in (([(.16, .1), (.08, -.06), (-.02, -.36)], .035), ([(.08, .1), (-.12, -.08), (-.42, -.32)], .035), ([(.2, .06), (.2, -.08), (.24, -.22)], .03)):
            c.line(spline(p), "#A4AFD2", w, .8)
    c.depth = keep

@emoji("🥵")
def hot(c):
    head(c, tint("#F8602A", "#C22408", "#FFB070"))
    eyes(c, (0, .2), lid=.3, slant=-10); brows(c, .48, tilt=.1)
    m = blob((-.34, -.34), (0, -.3), (.34, -.34), (.24, -.56), (0, -.62), (-.24, -.56)); open_mouth(c, m); c.rim(m, MOUTH, .046)
    tongue(c, 0, -.44, 1.2)
    props.tear(c, -.6, .4, .62, .26, 12); props.tear(c, .72, -.02, .55, .22, -10)

@emoji("🥶")
def cold(c):
    ice = tint("#5CA8F2", "#2C5CC8", "#C4E8FF")
    with c.at(0, .08, .92):
        head(c, ice); eyes(c, (0, 0), y=.16, h=.98, pupil=(.62, .62)); brows(c, .56, tilt=.06)
        gritted_teeth(c, .44, -.62, -.26)
    for x, l, r in ((-.66, .34, .09), (-.46, .5, .11), (-.24, .36, .09), (0, .28, .08), (.22, .44, .1), (.44, .32, .09), (.64, .44, .1)):
        y = .08 - .92*math.sqrt(.88**2 - (x/.92)**2) if abs(x/.92) < .88 else 0
        props.Model(c, x, y+.12, .35, (0, 0, 180)).lathe([(r*1.1, -.04), (r, .06), (.012, l)], glass("#C8ECFF", .55), smooth=80, bevel=0)

@emoji("🥴")
def woozy(c):
    head(c); blush(c, .56, -.14, .24, .7)
    eyes(c, (-.5, -.4), sides="right", w=1.15, h=1.1, pupil=(.8, .8), dy=(0, .06)); eyes(c, (.5, 0), sides="left", h=.8, lid=.45, w=1.1, dy=(-.02, 0))
    c.line([(-EX-.2, .13), (-EX+.2, .1)], INK, .055)
    brows(c, .4, tilt=.05, sides="left"); brows(c, .6, tilt=-.02, sides="right"); wobbly_mouth(c, .36, -.48, .07, 2.2)

@emoji("😵")
def crossed_out(c):
    head(c); cross_eyes(c); brows(c, .58, tilt=.07); o_mouth(c, .18, .18, -.44)

@emoji("😵‍💫")
def spiral(c):
    head(c); spiral_eyes(c); brows(c, .58, tilt=.05); wobbly_mouth(c, .34, -.48)

@emoji("🤯")
def exploding(c):
    with c.at(0, -.14, .8):
        bowl = ell(0, 0, .88)
        rim_ = poly((-1, .34), (-.68, .2), (-.52, .42), (-.3, .22), (-.12, .42), (.08, .2), (.28, .42), (.46, .2), (.64, .4), (1, .24), (1, -1), (-1, -1))
        head_ = ell(0, 0, .88).intersection(rim_)
        props.Model(c, 0, .22, -.3).ball(0, 0, 0, (.8, .16, .5), tint("#8A4A10"))
        c.puff(head_, "yellow"); eyes(c, (0, .3), y=-.02, h=.95, w=1.05, pupil=(.55, .55)); open_frown(c, .22, -.68, .24)
    props.smoke(c, [(0, .02, .0, .2), (-.05, .2, .0, .17), (.06, .36, .1, .16), (-.24, .5, .1, .2), (.26, .5, .1, .21), (0, .56, .2, .24), (-.5, .58, .0, .16), (.52, .6, .0, .17),
                    (-.34, .74, .05, .18), (.34, .76, .05, .17), (0, .8, .1, .16)], tint("#FFD9A0", "#E8812C", "#FFF6DC"), .04)
    for x, y, a in ((-.88, .3, 20), (-.82, .84, 50), (.88, .34, -30), (.84, .88, 10)):
        props.Model(c, x, y, .1, (20, 20, a)).slab(poly((-.09, -.06), (.08, -.08), (.03, .1)), .07, "yellow")


# ---------------------------------------------------------------- dressed up

@emoji("🤠")
def cowboy(c):
    with c.at(0, -.16, .84):
        head(c); eyes(c, y=.1, h=.9); open_smile(c, .5, -.22, .1, .42)
    props.cowboy_hat(c, 0, .33, 0, .96, rot=(12, 0, -4))

@emoji("🥸")
def disguised(c):
    head(c); eyes(c, (0, 0), y=.14, h=.85)
    for s in (-1, 1):
        props.wrapped(c, stroke(spline([(s*.12, .5), (s*.34, .62), (s*.6, .52)]), .15, .4), .09, "hairdark")
    m = props.spectacles(c, r=.26)
    m.ball(0, -.06, .94, (.15, .22, .17), "skin0"); m.ball(-.13, -.17, .94, (.08, .07, .08), "skin0"); m.ball(.13, -.17, .94, (.08, .07, .08), "skin0")
    props.moustache(c, 0, -.3, .9, 1.0)

@emoji("🤓")                       # MSN 8-|
def nerd(c):
    head(c); eyes(c, (0, 0), h=.86, w=1.05, pupil=(.85, .85), y=.14); brows(c, .56, arch=.06)
    smile(c, .4, .2, -.34)
    for s in (-1, 1):
        t = rbox(s*.085-.08, -.7, s*.085+.08, -.5, .03); c.flat(t, WHITE); c.rim(t, MOUTH, .03)
    props.spectacles(c, squarish=True, r=.28, w=.048)

@emoji("🧐")
def monocled(c):
    head(c); eyes(c, (0, .1), h=.9, y=.14); brows(c, .42, tilt=-.05, arch=.04, sides="left"); brows(c, .6, arch=.12, sides="right"); frown(c, .22, .08, -.54, -.08)
    props.monocle(c)


# ---------------------------------------------------------------- cross

@emoji("🤬")
def swearing(c):
    head(c, "angry"); eyes(c, (0, -.6), y=.14, pupil=(.85, 1), lid=.16, slant=20)
    for s in (-1, 1):
        c.line(spline([(s*.6, .54), (s*.4, .5), (s*.15, .32)]), "#4A0C08", .07, .5)
    props.wrapped(c, rbox(-.74, -.68, .74, -.2, .06), .05, "dark")
    props.wrapped(c, text("$#!%", 0, -.44, .33, 1.3), .025, "white", r=.935)

@emoji("👿")                       # MSN (6) in a bad mood
def devil_frown(c):
    props.horns(c); head(c, "devil", .84); eyes(c, (0, -.6), lid=.16, slant=20)
    for s in (-1, 1):
        c.line(spline([(s*.58, .5), (s*.38, .46), (s*.13, .28)]), "#2A0E52", .07, .5)
    t = np.linspace(-1, 1, 40)
    c.line(np.c_[.32*t, -.62 + .18*(1 - np.abs(t)**2.3)], "#2E1250", .07)


# ---------------------------------------------------------------- skulls and costumes

@emoji("💀")
def skull_(c): masks.skull(c)

@emoji("☠")
def skull_and_bones(c):
    masks.crossbones(c)
    with c.at(0, .1, .76):
        masks.skull(c)

@emoji("💩")
def poo(c):
    masks.poo(c)
    with c.at(0, -.17, .9):
        eyes(c, (0, -.2), y=.06, w=1.15, h=.95, pupil=(.8, .85))
    m = blob((-.38, -.42), (0, -.47), (.38, -.42), (.24, -.65), (0, -.72), (-.24, -.65)); c.flat(m, WHITE); c.fade(m, "#7A86B4", .4, .1, 2); c.rim(m, "#4A2410", .04)

@emoji("🤡")
def clown(c):
    for s in (-1, 1):
        props.smoke(c, [(s*.62, .56, -.1, .22), (s*.76, .36, -.1, .22), (s*.8, .12, -.1, .18), (s*.46, .72, -.15, .17), (s*.66, .3, .1, .16)], "red", .04)
    with c.at(0, -.04, .9):
        c.puff(ell(0, 0, .86, .9), tint("#F6EEE6", "#D0A898", "#FFFFFF"))
        for s in (-1, 1):
            c.flat(blob((s*.36, .52), (s*.52, .16), (s*.36, -.16), (s*.2, .16)), "#5AA0F0")
        blush(c, .58, -.2, .22, .9); eyes(c, (0, 0), h=.92, w=.95, pupil=(.85, .9)); brows(c, .66, arch=.07)
        lips = blob((-.6, -.2), (-.3, -.38), (0, -.4), (.3, -.38), (.6, -.2), (.46, -.6), (0, -.8), (-.46, -.6))
        c.flat(lips, "#EC4632"); c.fade(lips, "#B31E14", 0, .7, 1)
        m = blob((-.42, -.38), (0, -.5), (.42, -.38), (.3, -.58), (0, -.66), (-.3, -.58))
        c.flat(m, WHITE); c.rim(m, "#8E140C", .036)
    props.Model(c).ball(0, -.12, .86, .17, "red")

@emoji("👹")                       # oni
def ogre(c):
    hair = [(.86*math.sin(a)*k, .06+.8*math.cos(a)*k) for k in (1, .88) for a in np.linspace(-2.6, 2.6, 27)]
    masks.curls(c, hair, .13, "hairdark", -.2)
    with c.at(0, -.02, .86):
        c.puff(blob((-.44, .74), (0, .8), (.44, .74), (.8, .3), (.78, -.3), (.5, -.72), (0, -.88), (-.5, -.72), (-.78, -.3), (-.8, .3)), "red")
        for s in (-1, 1):
            c.puff(ell(s*.52, -.2, .2, .16), "red", .5)
            c.line(spline([(s*.66, .44), (s*.42, .5), (s*.12, .3)]), "#3A0A08", .12, .5)
            e = ell(s*.36, .16, .19, .17); c.flat(e, "#FFE27A"); c.flat(ell(s*.33, .15, .075, .085), INK); c.rim(e, "#5E0E08", .035)
        m = blob((-.56, -.36), (0, -.42), (.56, -.36), (.46, -.62), (0, -.72), (-.46, -.62)); c.flat(m, WHITE); c.fade(m, "#7A86B4", .4, .1, 2)
        for x in (-.26, -.09, .09, .26):
            c.line([(x, -.38), (x, -.7)], "#A88C70", .02)
        c.rim(m, "#5E0E08", .05)
        for s in (-1, 1):
            c.puff(poly((s*.44, -.68), (s*.26, -.66), (s*.38, -.3), r=.02), "white", .6)
        c.puff(blob((-.12, .06), (.12, .06), (.24, -.16), (.12, -.27), (-.12, -.27), (-.24, -.16)), "red", .9)
    masks.ogre_horns(c, "gold")

@emoji("👺")                       # tengu
def goblin(c):
    c.puff(blob((-.46, .8), (0, .88), (.46, .8), (.76, .34), (.7, -.3), (.4, -.78), (0, -.92), (-.4, -.78), (-.7, -.3), (-.76, .34)), "red")
    with c.turned(12, 0):
        for s in (-1, 1):
            c.line(spline([(s*.58, .66), (s*.38, .59), (s*.12, .34)]), "#1E1418", .16, .6)
        eyes(c, (.5, -.3), y=.16, w=1.1, h=.9, lid=.22, slant=20, pupil=(.85, .95))
        c.line(spline([(-.36, -.74), (-.1, -.62), (.12, -.62), (.36, -.74)]), "#4A0C08", .075)
        for s in (-1, 1):
            c.line(spline([(s*.1, -.45), (s*.28, -.47), (s*.44, -.6)]), "#1E1418", .1, .8)
    p = spline([(.08, -.14), (.32, -.2), (.6, -.16), (.78, -.08)], n=8)
    props.Model(c).tube([(x, y, z) for (x, y), z in zip(p, np.linspace(.72, 1.05, len(p)))], np.interp(np.linspace(0, 1, len(p)), [0, .3, .75, 1], [.21, .15, .14, .165]).tolist(), "red")

@emoji("👻")
def ghost(c):
    g = blob((0, .92), (.42, .78), (.6, .42), (.62, .12), (.86, .28), (.94, .12), (.8, -.14), (.62, -.3), (.62, -.6), (.68, -.84), (.46, -.74), (.3, -.92),
             (.08, -.76), (-.12, -.92), (-.32, -.76), (-.52, -.9), (-.62, -.6), (-.62, -.3), (-.8, -.14), (-.94, .12), (-.86, .28), (-.62, .12), (-.6, .42), (-.42, .78))
    c.puff(g, "white", .95)
    c.flat(pill(-.22, .38, .12, .2), "#2A2A3A"); c.flat(pill(.24, .4, .15, .245), "#2A2A3A")
    c.flat(ell(-.27, .46, .045), WHITE); c.flat(ell(.19, .5, .06), WHITE)
    m = blob((-.28, .04), (0, -.0), (.3, .06), (.2, -.18), (0, -.24), (-.2, -.18)); c.flat(m, "#3A2030"); tongue(c, .03, -.1, 1.15, 4)

@emoji("👽")
def alien(c):
    c.puff(blob((0, .92), (.5, .8), (.8, .4), (.74, -.02), (.5, -.46), (.24, -.8), (0, -.92), (-.24, -.8), (-.5, -.46), (-.74, -.02), (-.8, .4), (-.5, .8)), tint("#A9C6B2", "#567E70", "#E4F4E6"))
    for s in (-1, 1):
        e = affinity.rotate(blob((s*.04, 0), (s*.2, .19), (s*.46, .2), (s*.58, .06), (s*.42, -.14), (s*.2, -.15)), s*28, origin=(s*.3, 0))
        e = affinity.scale(affinity.translate(e, s*.03, -.05), 1.16, 1.2)
        c.flat(e, "#16161E"); c.fade(e, "#5A6A9A", 0, .55, 2)
        c.flat(ell(s*.36-.09, .1, .055, .04, 35), WHITE)
        c.line([(s*.045, -.38), (s*.06, -.42)], "#3E5E52", .035)
    smile(c, .16, .07, -.58, color="#3E5E52")

@emoji("👾")
def space_invader(c):
    rows = ("..#.....#..", "...#...#...", "..#######..", ".##.###.##.", "###########", "#.#######.#", "#.#.....#.#", "...##.##...")
    m = props.Model(c, 0, 0, 0, (14, -20, 0), 1)
    k = .164
    mat = tint("#8A5CD8", "#4E2AA0", "#C8A8F8")
    for j, r in enumerate(rows):
        for i, ch in enumerate(r):
            if ch == "#":
                m.box((i-5)*k, (3.5-j)*k*1.08, 0, k*1.03, k*1.1, .3, mat, .018)
    for i in (3, 7):
        m.box((i-5)*k, .5*k*1.08, 0, k, k*1.08, .2, "dark", .01)

@emoji("🤖")
def robot(c):
    case = tint("#8FB6E0", "#4A6CA8", "#DCEEFF")
    m = props.Model(c, 0, -.1, 0, (4, -12, 0), .98)
    m.box(0, 0, 0, 1.34, 1.3, .8, case, .16)
    m.box(0, -.02, .36, 1.12, 1.06, .16, "steel", .07)
    for s in (-1, 1):
        m.lathe([(.2, 0), (.2, .12), (.13, .13), (.12, .22)], "red", (s*.66, .02, 0), (0, 0, -s*90), bevel=.03)
        m.slab(pill(s*.29, .16, .2, .28), .12, "indigo", z=.43, bevel=.03)
        m.slab(pill(s*.29, .16, .145, .225), .1, "sun", z=.47, bevel=.03)
        m.slab(pill(s*.29, .1, .075, .11), .1, "dark", z=.5, bevel=.02)
    m.slab(poly((-.1, -.18), (.1, -.18), (0, .0), r=.02), .1, "red", z=.46)
    m.slab(rbox(-.36, -.44, .36, -.24, .05), .08, "indigo", z=.45)
    for x in (-.24, -.08, .08, .24):
        m.box(x, -.34, .5, .11, .13, .05, "white", .015)
    m.tube([(0, .62, 0), (0, .86, 0)], .05, "steel")
    m.ball(0, .95, 0, .13, "red")


# ---------------------------------------------------------------- cats

@emoji("😺")
def cat_grin(c):
    masks.cat_head(c); eyes(c, (0, -.6), y=.14, h=.92); cat_smile(c)

def cat_smile(c):
    open_smile(c, .42, -.34, .03, .34, teeth=.24)

@emoji("😸")
def cat_beaming(c):
    masks.cat_head(c); happy_eyes(c, y=.14); open_smile(c, .44, -.32, .05, .34)

@emoji("😹")
def cat_joy(c):
    masks.cat_head(c)
    happy_eyes(c, y=.14)
    cat_smile(c)
    for s in (-1, 1):
        props.tear(c, s*.66, -.24, .52, .28, s*34)

@emoji("😻")
def cat_hearts(c):
    masks.cat_head(c); cat_smile(c)
    heart_shape(c, -.36, .2, .29, 10); heart_shape(c, .36, .2, .29, -10)

@emoji("😼")
def cat_wry(c):
    masks.cat_head(c); eyes(c, (1, -.6), y=.1, h=.9, lid=.22, slant=16)
    for s in (-1, 1):
        c.line(spline([(s*.54, .4), (s*.36, .36), (s*.14, .2)]), BROW, .07, .5)
    smile(c, .3, .1, -.46, .05, lean=.11)

@emoji("😽")
def cat_kiss(c):
    masks.cat_head(c); blush(c, .5, -.1, .22); closed_pills(c, y=.12, lid="#8A8CA8"); kiss_mouth(c, 0, -.45)

@emoji("🙀")
def cat_scream(c):
    with c.at(0, .08, .8):
        masks.cat_head(c); eyes(c, (0, 0), y=.12, w=1.1, h=1.05, pupil=(.5, .5)); o_mouth(c, .14, .19, -.5)
    for s in (-1, 1):
        masks.cat_paw(c, s*.83, -.34, 1.3, s*-10)

@emoji("😿")
def cat_cry(c):
    masks.cat_head(c); eyes(c, (0, 1), y=.08, h=.92); brows(c, .4, tilt=.08); frown(c, .24, .13, -.58); props.tear(c, -.42, -.34, .74, .26)

@emoji("😾")
def cat_pout(c):
    masks.cat_head(c); eyes(c, (0, -.6), y=.08, h=.92, lid=.2, slant=20)
    for s in (-1, 1):
        c.line(spline([(s*.56, .4), (s*.38, .36), (s*.13, .18)]), BROW, .078, .5)
    frown(c, .28, .14, -.58)


# ---------------------------------------------------------------- monkeys

def monkey_smile(c):
    m = blob((-.24, -.4), (0, -.44), (.24, -.4), (.16, -.58), (0, -.62), (-.16, -.58)); open_mouth(c, m); c.rim(m, MOUTH, .042)

@emoji("🙈")
def see_no_evil(c):
    masks.monkey_head(c); monkey_smile(c)
    for s in (-1, 1):
        c.hand(masks.MONKEY_PAW, dict(POSES["raised"], arm=(-.3, -.75, -.35)), s*.29, .06, 1.12, (4, 180, s*8), .52, mirror=s < 0)

@emoji("🙉")
def hear_no_evil(c):
    with c.at(0, 0, .96):
        masks.monkey_head(c, ears=False)
        eyes(c, (0, .2), w=.95, h=.9); monkey_smile(c)
    for s in (-1, 1):
        c.hand(masks.MONKEY_PAW, dict(POSES["flat"], arm=(-.05, -.85, -.1)), s*.7, .1, .62, (0, 180+s*36, s*6), .5, mirror=s < 0)

@emoji("🙊")
def speak_no_evil(c):
    masks.monkey_head(c); eyes(c, (0, .2), w=.95, h=.9)
    for s in (-1, 1):
        c.hand(masks.MONKEY_PAW, dict(POSES["raised"], arm=(-.1, -.6, -.3)), s*.16, -.5, 1.12+.12*(s > 0), (4, 180, s*56), .47, mirror=s < 0)
