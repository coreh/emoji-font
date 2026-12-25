"""Faces. Layout follows the MSN originals wherever one exists; the concept follows the Unicode name."""
from emojikit import props
from emojikit.palette import BROW, INK, MOUTH, THROAT, TONGUE, WHITE
from emojikit.lettering import text
from emojikit.palette import glass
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
        smile(c, .36, .2, -.36, -.02, lean=-.07)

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
    c.hand("skin0", "point", -.3, -.68, .85, (0, 0, -80), .5)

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
        smile(c, .3, .1, -.42, .04, lean=.09)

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
    head(c); eyes(c, (0, 0), h=.8, w=1.08, pupil=(.7, .75))
    m = rbox(-.47, -.62, .47, -.24, .1)
    c.flat(m, WHITE); c.fade(m, "#7A86B4", .45, .1, 2)
    c.line([(-.45, -.43), (.45, -.43)], "#A88C70", .018)
    for x in (-.28, -.09, .09, .28):
        c.flat(stroke([(x, -.2), (x, -.66)], .018).intersection(m), "#A88C70")
    c.rim(m, MOUTH, .046)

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
        head(c); blush(c); happy_eyes(c); brows(c, .46); smile(c, .34, .2)
    heart_shape(c, .62, .7, .29, -14); heart_shape(c, -.7, -.36, .27, 14); heart_shape(c, .5, -.66, .27, -8)

@emoji("😗")
def kissing(c):
    head(c); eyes(c, (0, -.3)); kiss_mouth(c, 0, -.46)

@emoji("😚")
def kissing_closed(c):
    head(c)
    with c.turned(12, 0):
        blush(c); happy_eyes(c, up=False); brows(c, .46, tilt=.03); kiss_mouth(c, .02, -.44)

@emoji("😙")
def kissing_smiling(c):
    head(c)
    with c.turned(12, 0):
        happy_eyes(c); brows(c); kiss_mouth(c, .02, -.44)

@emoji("☺")
def smiling(c):
    head(c)
    with c.turned(-12, -4):
        blush(c, .56, -.14, .3, .9); happy_eyes(c); brows(c, .5); smile(c, .3, .22, -.32)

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
        c.puff(text("$", s*.36, .24, .54, .32), "green", .8)
    with c.at(0, -.42, 1, 0):
        note = rbox(-.21, -.42, .21, .04, .05).union(rbox(-.21, -.44, .21, -.2, .1))
        c.puff(note, "green", .45); c.flat(text("$", 0, -.2, .32), "#E4F8D8")


# ---------------------------------------------------------------- unimpressed

@emoji("🤨")                       # MSN 8-| crossed with *-)
def raised_brow(c):
    head(c); eyes(c, (.2, 0), sides="left", h=.86, lid=.2, pupil=(.85, .85)); eyes(c, (.2, 0), sides="right", h=1.05, pupil=(.85, .85))
    brows(c, .4, tilt=-.03, arch=-.01, sides="left"); brows(c, .6, arch=.15, sides="right"); flat_mouth(c, .27, -.52, .02)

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
            happy_eyes(c, up=False); smile(c, .3, .15, -.4)
    motion_arcs(c, .82, 153, 207, w=.045); motion_arcs(c, .82, -27, 27, w=.045)

@emoji("🙂‍↕")
def nodding(c):
    with c.at(0, 0, .84):
        head(c)
        with c.turned(0, -20):
            happy_eyes(c, up=False); smile(c, .3, .15, -.4)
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
    head(c); shut_eyes(c, .02, .06, sag=.09); brows(c, .44, tilt=.08); frown(c, .19, .06, -.53)

@emoji("😞")
def disappointed(c):
    head(c)
    with c.turned(0, -9):
        shut_eyes(c, .07, .1, sag=.0); brows(c, .5, tilt=.1, arch=.03); frown(c, .33, .2, -.6)

@emoji("😓")
def downcast_sweat(c):
    head(c)
    with c.turned(8, -6):
        shut_eyes(c, .01, .1, sag=.03); brows(c, .4, tilt=.05, arch=.04); frown(c, .28, .15, -.56)
    props.tear(c, -.44, .62, .6, .31, 6)


# ---------------------------------------------------------------- worried and shocked

@emoji("😟")
def worried(c):
    head(c); eyes(c, (0, 0), h=.92, pupil=(.85, .85)); brows(c, .5, tilt=.09); open_frown(c, .22, -.62, .22)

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
    head(c); eyes(c, (0, 0), h=1.1, w=1.1, pupil=(.5, .5), y=.15); brows(c, .56, tilt=.1); open_frown(c, .33, -.68, .36)

@emoji("😨")
def fearful(c):
    head(c, "scared"); eyes(c, (0, 0), h=1.05, w=1.1, pupil=(.55, .55), y=.14); brows(c, .54, tilt=.1); open_frown(c, .33, -.68, .34)

@emoji("😰")
def anxious_sweat(c):
    head(c, "scared"); eyes(c, (.7, .6), h=.95, y=.14); brows(c, .5, tilt=.09); open_frown(c, .3, -.66, .26, teeth=True)
    props.tear(c, -.62, -.42, .62, .3)

@emoji("😥")
def sad_relieved(c):
    head(c); shut_eyes(c, .03, .1, sag=.07); brows(c, .46, tilt=.1); frown(c, .3, .17, -.6); props.tear(c, -.62, -.36, .64, .28)

@emoji("😖")
def confounded(c):
    head(c); squeezed_eyes(c); brows(c, .5, tilt=-.06); zigzag_mouth(c)

@emoji("😣")
def persevering(c):
    head(c); squeezed_eyes(c); brows(c, .46, tilt=.08); frown(c, .28, .17, -.62)

@emoji("😩")
def weary(c):
    head(c); shut_eyes(c, .08, .14, half=.19); brows(c, .48, tilt=.13); open_frown(c, .42, -.68, .52, teeth=True)

@emoji("😫")
def tired(c):
    head(c); squeezed_eyes(c); open_frown(c, .42, -.68, .52, teeth=True)

@emoji("😠")
def angry(c):
    head(c); eyes(c, (0, -.6), y=.08, pupil=(.85, 1), lid=.16, slant=20)
    for s in (-1, 1):
        c.line(spline([(s*.6, .48), (s*.4, .44), (s*.15, .26)]), BROW, .078, .5)
    frown(c, .32, .17, -.62)
