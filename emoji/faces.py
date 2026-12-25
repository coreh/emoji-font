"""Faces. Layout follows the MSN originals wherever one exists; the concept follows the Unicode name."""
from emojikit import props
from emojikit.palette import BROW, INK, MOUTH, THROAT, TONGUE, WHITE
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
    head(c); happy_eyes(c); brows(c); open_smile(c, sag=.05, h=.55, teeth=.26)

@emoji("😁")
def beaming(c):
    head(c); happy_eyes(c); brows(c); open_smile(c, lines=True)

@emoji("😆")
def laughing(c):
    head(c); squeezed_eyes(c); open_smile(c, sag=.05, h=.55, teeth=.26)

@emoji("😅")
def sweat_smile(c):
    head(c); happy_eyes(c); open_smile(c, sag=.05, h=.52, teeth=.26); props.tear(c, .6, .58, .55, .27, -8)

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
        c.line(spline([(-.4, -.24), (-.34, -.42), (-.12, -.56), (.14, -.58), (.32, -.5)]), MOUTH, .07, .4)

@emoji("😊")
def blushing(c):
    head(c); blush(c); happy_eyes(c); smile(c)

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
    head(c); happy_eyes(c); smile(c, .44, .3, -.24); tongue(c, .37, -.47, .8, 38)

@emoji("😛")                       # MSN :P
def tongue_out(c):
    head(c)
    with c.turned(-12, 0):
        eyes(c); squiggle_line = spline([(-.42, -.34), (-.22, -.44), (.02, -.44), (.3, -.36), (.42, -.26)])
        c.line(squiggle_line, MOUTH, .07, .3); tongue(c, .2, -.42, 1.05, 24)

@emoji("😜")
def zany_wink(c):
    head(c)
    with c.turned(-12, 0):
        wink(c, "left"); eyes(c, (0, 0), sides="right", w=1.2, h=1.05, pupil=(.7, .75))
        c.line(spline([(-.42, -.32), (-.22, -.44), (.02, -.44), (.3, -.36), (.42, -.24)]), MOUTH, .07, .3)
        tongue(c, .14, -.43, 1.05, 14)

@emoji("🤔")                       # MSN *-)
def thinking(c):
    head(c); eyes(c, (.7, .8), w=1.1, h=.95, pupil=(.75, .75))
    c.line(spline([(-.6, .62), (-.4, .55), (-.18, .4)]), BROW, .078, .5); brows(c, .6, sides="right", arch=.1)
    flat_mouth(c, .2, -.42, .02)
    c.hand("skin0", "point", -.36, -.62, .95, (0, 0, -76), .44)

@emoji("😐")                       # MSN :|
def neutral(c):
    head(c); eyes(c, (0, 0), h=.72, w=1.08, pupil=(.5, .62)); brows(c); flat_mouth(c)

@emoji("😑")
def expressionless(c):
    head(c); flat_eyes(c); flat_mouth(c)

@emoji("🙄")                       # MSN 8-)
def rolling_eyes(c):
    head(c); eyes(c, (.2, 1), w=1.12, h=.95, pupil=(.85, .6)); brows(c, .54); flat_mouth(c, .18, -.56)

@emoji("😏")
def smirking(c):
    head(c)
    with c.turned(14, 0):
        eyes(c, (1, -1), lid=.24); brows(c, .42, arch=.05)
        c.line(spline([(-.26, -.5), (.1, -.54), (.36, -.32)]), MOUTH, .07, .4)

@emoji("😌")
def relieved(c):
    head(c); happy_eyes(c, up=False); brows(c, .46, tilt=.02); smile(c, .26, .14, -.42)

@emoji("😴")
def sleeping(c):
    head(c); happy_eyes(c, up=False); o_mouth(c, .13, .14, -.47); props.zzz(c)

@emoji("🥱")                       # MSN |-)
def yawning(c):
    head(c); brows(c, .5, arch=.06, half=.2)
    for s in (-1, 1):
        c.line(spline([(s*.17, .2), (s*.34, .24), (s*.5, .2)]), INK, .05, .3)
    m = rbox(-.27, -.62, .27, -.08, .1)
    c.flat(m, THROAT); c.flat(ell(0, -.62, .2, .14).intersection(m), TONGUE)
    c.flat(rbox(-1, -.2, 1, 0, .001).intersection(m), WHITE); c.rim(m, MOUTH, .036)

@emoji("😎")                       # MSN (H)
def cool(c):
    head(c)
    with c.turned(-18, 0):
        m = blob((-.36, -.34), (0, -.4), (.34, -.34), (.26, -.56), (0, -.64), (-.26, -.56))
        c.flat(m, WHITE); c.rim(m, MOUTH, .034)
    props.sunglasses(c, -18)

@emoji("🥳")                       # MSN <:o)
def partying(c):
    with c.at(.06, -.12, .88):
        head(c)
        with c.turned(16, 0):
            happy_eyes(c); blush(c, alpha=.5); kiss_mouth(c, .06, -.44)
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
    head(c); eyes(c, (0, 0), h=.8, w=1.08, pupil=(.7, .75))
    m = rbox(-.47, -.62, .47, -.24, .1)
    c.flat(m, WHITE)
    c.line([(-.45, -.43), (.45, -.43)], "#A88C70", .018)
    for x in (-.28, -.09, .09, .28):
        c.flat(stroke([(x, -.2), (x, -.66)], .018).intersection(m), "#A88C70")
    c.rim(m, MOUTH, .036)

@emoji("😭")
def sobbing(c):
    head(c)
    for s in (-1, 1):
        c.puff(rbox(s*.4-.14, -.7, s*.4+.14, .1, .05).intersection(ell(0, 0, .9)), "water", .5)
    happy_eyes(c, up=False); brows(c, .46, tilt=.08); o_mouth(c, .17, .2, -.42, teeth=True)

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
        m = blob((-.34, -.54), (-.1, -.42), (.16, -.38), (.34, -.5), (.26, -.62), (0, -.6))
        c.flat(m, WHITE); c.rim(m, "#5E0E08", .036)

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
    c.line(spline([(-.38, -.52), (-.22, -.44), (-.06, -.52), (.1, -.44), (.24, -.52), (.38, -.46)]), "#4A5A10", .058, .3)
