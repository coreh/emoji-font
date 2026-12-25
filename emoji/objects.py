from emojikit.palette import tint
from emojikit.palette import INK, LINES, WHITE
from emojikit.parts import *
from emojikit.shapes import *
from emojikit import props
from . import emoji

for _ch, _mat in {"❤": "red", "🧡": "orange", "💛": "gold", "💚": "green", "💙": tint("#3F78EA"), "💜": "purple", "🖤": "dark", "🤍": "white"}.items():
    emoji(_ch)(lambda c, m=_mat: heart_shape(c, 0, -.02, .9, mat=m))

@emoji("💔")
def broken_heart(c):
    crack = [(.04, 1.2), (.04, .62), (-.1, .3), (.1, .08), (-.08, -.2), (.06, -.42), (0, -1.2)]
    h = heart(0, 0, .86)
    left = poly((-2, 1.2), *crack, (-2, -1.2)); right = poly((2, 1.2), *crack, (2, -1.2))
    for half, x, rot in ((left, -.08, 7), (right, .08, -7)):
        with c.at(x, 0, 1, rot):
            c.puff(h.intersection(half), "red", .75)
    c.soft(-.5, .4, .22, .17, WHITE, .75)

@emoji("❤‍🔥")
def heart_on_fire(c):
    with c.at(.06, .08):
        flame(c, "flame", "sun")
    heart_shape(c, 0, -.36, .56)

@emoji("🔥")
def fire(c): flame(c)

@emoji("⭐")
def star_(c): star_shape(c, 0, -.04, .95)

@emoji("🌙")
def moon(c):
    m = ell(-.06, 0, .86).difference(ell(.36, .24, .74)).buffer(-.02).buffer(.02)
    c.puff(m, "lavender", .9)
    c.line(arc(-.5, .04, .07, .06, 195, 345), LINES["lavender"], .045, .4)
    c.line(arc(-.38, -.28, .14, .1, 200, 320), LINES["lavender"], .045, .4)

@emoji("☀")
def sun(c): props.sun(c)

@emoji("💡")
def bulb(c): props.bulb(c)

@emoji("🎁")
def gift(c): props.gift(c)

@emoji("☕")
def coffee(c): props.cup(c)

@emoji("🌹")
def rose(c): props.rose(c)

@emoji("✉")
def envelope(c): props.envelope(c)

@emoji("🎵")
def note(c): props.note(c)

@emoji("🐱")
def cat(c):
    for s in (-1, 1):
        c.puff(poly((s*.78, .92), (s*.18, .6), (s*.74, .1), r=.05), "dark", .8)
        c.puff(poly((s*.66, .74), (s*.36, .56), (s*.64, .32), r=.03), "pink", .6)
    face = blob((-.42, .62), (0, .56), (.42, .62), (.78, .2), (.74, -.36), (.4, -.74), (0, -.82), (-.4, -.74), (-.74, -.36), (-.78, .2))
    c.puff(face, "fur", .9)
    for s in (-1, 1):
        c.flat(blob((s*.05, .62), (s*.42, .66), (s*.8, .3), (s*.72, -.1), (s*.44, -.08), (s*.14, .2)).intersection(face), "#1E1E26")
    with c.at(0, -.08, 1.08):
        eyes(c, (0, -.6), h=.95)
    c.puff(poly((-.1, -.2), (.1, -.2), (0, -.32), r=.025), "pink")
    c.line(arc(-.12, -.38, .12, .11, 190, 360), INK, .042); c.line(arc(.12, -.38, .12, .11, 180, 350), INK, .042)
    for s in (-1, 1):
        for y0, y1 in ((-.26, -.18), (-.36, -.4)):
            c.line([(s*.42, y0), (s*.92, y1)], "#30303C", .028, .5)

@emoji("🎂")
def cake(c): props.cake(c)

@emoji("🍕")
def pizza(c): props.pizza(c)
