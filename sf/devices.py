"""Devices: computers, screens, printers, phones, cameras, sound, chips and cables, controllers and their buttons."""
from emoji.things import handset as earpiece

from . import BADGE_COLOR, SHAPES, family, flat, resolve, symbol, when
from .gadgets import *
from .marks import lettered
from .shapes import cells, dashes, pane, soft

BLACKISH = T(DARK)


# ---------------------------------------------------------------- extras that go with anything

@when(r"(.+)\.sensor\.tag\.radiowaves\.left\.and\.right", lambda m: resolve(m[1]))
def tagged(c, m):
    """A tag on something, sending."""
    side_waves(c, (.79, .95), "blue", 30, .055, 0)
    t = Model(c, 0, 0, 0, (-7, 9, 0), 1)
    t.slab(disc(.64), .2, paint("blue"), bevel=.07)
    t.slab(disc(.54), .1, "white", z=.08, bevel=.03)
    seat(c, resolve(m[1]), 0, 0, .43, .12)


@when(r"(.+?)(?:\.and)?\.waves\.left\.and\.right", lambda m: resolve(m[1]))
def ringing(c, m):
    side_waves(c, (.8, .96), "orange", 30, .055, 0)
    draw(c, resolve(m[1]), 0, 0, .68)


@when(r"(.+)\.badge", lambda m: resolve(m[1]))
def dotted_badge(c, m):
    """Something new: a red dot."""
    draw(c, resolve(m[1]), -.06, -.08, .9)
    b = Model(c, .6, .62, 1.0, (-5, 8, 0), 1)
    b.slab(disc(.31), .16, "white", bevel=.06)
    b.slab(disc(.25), .16, paint("red"), z=.06, bevel=.06)


# ---------------------------------------------------------------- controller buttons

BUTTONS = {k: SHAPES[k] for k in ("button.roundedbottom.horizontal", "button.roundedtop.horizontal")}
BUTTONS["button.horizontal"] = rbox(-.94, -.7, .94, .7, .42), .84, 0
_bottom = Polygon([(-.94, .66), (.94, .66), (.94, -.12), (.86, -.3), (0, -.72), (-.86, -.3), (-.94, -.12)]).buffer(-.16).buffer(.18)
BUTTONS["button.angledbottom.horizontal.left"] = BUTTONS["button.angledbottom.horizontal.right"] = _bottom, .8, .1
_top = poly((-.68, -.94), (.68, -.94), (.68, .94), (.0, .94), (-.68, .2), r=.2)
BUTTONS["button.angledtop.vertical.left"] = _top, .74, -.22
BUTTONS["button.angledtop.vertical.right"] = mirrored(_top), .74, -.22


def button_letters(n):
    return text(n.upper(), 0, 0, 1.0 if len(n) < 3 else .84, 1.55)


@when(r"(?:(\w+)\.)?(button\.(?:angledbottom\.horizontal|angledtop\.vertical)\.(?:left|right)|button\.horizontal)", lambda m: not m[1] or re.fullmatch(r"[a-z]{1,3}\d?", m[1]))
def controller_button(c, m):
    g, s, dy = BUTTONS[m[2]]
    color = "royal" if not m[1] else "slate" if m[1][0] in "mp" else "indigo"
    sign(c, moved(button_letters(m[1]), 0, dy, s*.94) if m[1] else [], color, shape=g)


for _n, _k in (("button.roundedbottom.horizontal", 0), ("button.roundedtop.horizontal", 0)):
    symbol(_n)(lambda c, g=BUTTONS[_n][0]: sign(c, [], "royal", shape=g))


@symbol("button.horizontal.top.press")
def press_top(c):
    m = Gear(c, 0, -.46, 0, (22, -12, 0), 1)
    m.box(0, -.24, 0, 1.8, .24, .9, "white", .09)
    m.box(0, -.02, 0, 1.4, .3, .62, "blue", .12)
    Model(c, 0, .5, .3, (-6, 10, 0), .56).slab(DOWN, .34, paint("blue"), bevel=.09)


@family(r"button\.vertical\.(left|right)\.press")
def press_side(c, m):
    k = 1 if m[1] == "left" else -1
    g = Gear(c, k*.42, 0, 0, (8, k*40, 0), 1)
    g.box(k*.12, 0, 0, .3, 1.8, .9, "white", .09)
    g.box(-k*.12, 0, 0, .3, 1.36, .6, "blue", .12)
    Model(c, -k*.48, 0, .3, (-6, 10, 0), .56).slab(RIGHT if k > 0 else LEFT, .34, paint("blue"), bevel=.09)


PAD = poly((-.27, .94), (.27, .94), (.27, .44), (0, .16), (-.27, .44), r=.07)


@family(r"dpad(?:\.(up|down|left|right)(?:\.filled)?)?")
def dpad(c, m):
    out = []
    for d, a in (("up", 0), ("left", 90), ("down", 180), ("right", 270)):
        out.append((rotated(PAD, a), "blue" if m[1] in (d, None) else "grey"))
    glyph(c, out)


@symbol("dot.arrowtriangles.up.right.down.left.circle")
def round_pad(c):
    m = sign(c, [], "slate", shape=disc(.9))
    m.slab(disc(.3), .14, "white", z=.12, bevel=.05)
    for a in range(0, 360, 90):
        m.slab(moved(rotated(moved(MARKS["arrowtriangle.right"](), .6, 0, .3), a), 0, 0), .1, "white", z=.12, bevel=.03)


def thumbstick(c, letter, y=0.0, s=1.0, lean=(0, 0)):
    """Stick of a controller from slightly above, its cap pushed over by lean."""
    m = Gear(c, 0, y, 0, (36, 0, 0), s)
    m.lathe([(.7, -.6), (.74, -.54), (.7, -.44), (.4, -.4), (.02, -.4)], "steel", bevel=.03, n=90)
    m.lathe([(.28, -.44), (.2, -.2), (.2, 0), (.4, .1), (.02, .12)], BLACKISH, bevel=.02)
    m.lathe([(.7, .06), (.8, .12), (.8, .24), (.7, .32), (.02, .3)], T("#5B62B8"), bevel=.03, n=90)
    m.slab(text(letter, 0, 0, .74), .06, "white", loc=(0, .33, 0), rot=(-90, 0, 0), bevel=.02)


@family(r"([lr])\.joystick")
def joystick(c, m): thumbstick(c, m[1].upper(), .04, 1.1)


@family(r"([lr])\.joystick(?:\.press)?\.down")
def joystick_press(c, m):
    thumbstick(c, m[1].upper(), -.3, .92)
    Model(c, 0, .66, .8, (-6, 10, 0), .44).slab(DOWN, .4, paint("blue"), bevel=.1)


@family(r"([lr])\.joystick\.tilt\.(up|down|left|right)")
def joystick_tilt(c, m):
    a = {"right": 0, "up": 90, "left": 180, "down": 270}[m[2]]
    dx, dy = math.cos(R(a)), math.sin(R(a))
    g = Model(c, -dx*.12, -dy*.12, 0, (-7, 9, 0), 1)
    g.slab(disc(.72), .2, "steel", bevel=.07)
    g.slab(disc(.58), .1, BLACKISH, z=.08, bevel=.03)
    g.slab(moved(disc(.46), dx*.15, dy*.15), .26, T("#5B62B8"), z=.24, bevel=.08)
    g.slab(moved(text(m[1].upper(), 0, 0, .5), dx*.15, dy*.15), .06, "white", z=.38, bevel=.02)
    Model(c, dx*.78, dy*.78, .2, (-6, 10, 0), .32).slab(rotated(MARKS["arrowtriangle.right"](), a), .5, paint("blue"), bevel=.12)


def stick(c, x=0, y=0, s=1.0):
    m = up(c, x, y, 0, s, 0, 22)
    m.lathe([(.56, -.86), (.6, -.78), (.56, -.62), (.36, -.54), (.02, -.52)], BLACKISH, bevel=.03, n=80)
    m.rod((0, -.6, 0), (0, .3, 0), .1, "steel")
    m.ball(0, .5, 0, .4, shiny("red"))


@family(r"arcade\.stick((?:\.and\.arrow\.(?:up|down|left|right))*)(\.outward)?")
def arcade(c, m):
    ds = re.findall(r"arrow\.(\w+)", m[1])
    if not ds:
        return stick(c, 0, 0, 1.06)
    side = [d for d in ds if d in ("left", "right")]
    if len(side) == 2:
        x, s = 0, .84
    elif side:
        x, s = (.34 if side[0] == "left" else -.34), .96
    else:
        x, s = -.3, .96
    stick(c, x, 0, s)
    for d in ds:
        a = {"left": (180, -.7, 0), "right": (0, .7, 0), "up": (90, .62, .1), "down": (270, .62, -.5)}[d]
        if d in ("up", "down") and len(ds) == 2:
            a = (a[0], .62, .46 if d == "up" else -.46)
        if d == "up" and len(ds) == 1:
            a = (90, .62, .46)
        Model(c, a[1], a[2], .4, (-6, 10, 0), .36).slab(rotated(RIGHT, a[0]), .5, paint("blue"), bevel=.12)


@symbol("arcade.stick.console")
def arcade_console(c):
    m = Gear(c, 0, -.08, 0, (0, 0, 0), 1).pose(("X", -48))
    g = poly((-.78, .52), (.78, .52), (.98, -.56), (-.98, -.56), r=.12)
    m.slab(g, .34, T("#5B62B8"), bevel=.09)
    m.slab(disc(.26), .06, BLACKISH, loc=(-.52, -.04, .18), bevel=.02)
    m.rod((-.52, -.04, .15), (-.52, -.0, .6), .07, "steel")
    m.ball(-.52, .02, .74, .22, shiny("red"))
    for i, (x, y) in enumerate(((.02, .1), (.32, .2), (.62, .16), (.06, -.24), (.36, -.14), (.68, -.18))):
        m.lathe([(.125, 0), (.125, .07), (.1, .1), (.02, .1)], ("sun", "green", "red")[i % 3], (x, y, .16), (90, 0, 0), bevel=.02)


@symbol("formfitting.gamecontroller")
def grip_controller(c):
    """Two grips clasping a phone."""
    m = up(c, 0, 0, 0, 1, -12, 8)
    m.slab(rbox(-.66, -.36, .66, .36, .08), .12, BLACKISH, bevel=.03)
    ob = m.slab(rbox(-.56, -.29, .56, .29, .03), .03, "water", z=.06, bevel=.01)
    m.print(ob, outdoors(1.12, .58))
    for k in (-1, 1):
        g = blob((k*.5, .46), (k*.76, .47), (k*.92, .3), (k*.96, -.2), (k*.88, -.58), (k*.7, -.6), (k*.56, -.34), (k*.5, -.3))
        m.slab(g, .32, T("#5B62B8"), bevel=.1)
    m.slab(moved(union(rbox(-.12, -.04, .12, .04, .01), rbox(-.04, -.12, .04, .12, .01)), -.74, .14), .06, "white", z=.17, bevel=.02)
    for x, y, k in ((.74, .26, "red"), (.82, .13, "sun"), (.67, .13, "green")):
        m.ball(x, y, .17, (.055, .055, .04), k)
    for k in (-1, 1):
        m.lathe([(.1, 0), (.09, .06), (.02, .06)], BLACKISH, (k*.72, -.16, .15), (90, 0, 0), bevel=.015)


# ---------------------------------------------------------------- computers and screens

def screen(c, marks=None, body="blue"):
    monitor(c, marks, body)


def all_in_one(c, marks=None, body="blue"):
    """Desktop computer in one piece: a screen with a deep chin."""
    m = up(c, 0, 0, 0, 1, -16, 8)
    m.box(0, -.66, -.06, .34, .36, .12, "lavender", .03)
    m.box(0, -.85, .04, .96, .1, .56, "lavender", .04)
    m.box(0, .16, 0, 1.84, 1.4, .16, "lavender", .07)
    ob = m.slab(rbox(-.78, -.46, .78, .46, .04), .04, body, loc=(0, .3, .08), bevel=.012)
    m.print(ob, [(affinity.scale(g, 1, .92, origin=(0, 0)), k) for g, k in screen_picture(.78, .5)] if marks is None else marks, (-.78, -.46, .78, .46))
    m.ball(0, -.36, .09, (.06, .06, .02), "blue")


def portable(c, marks=None, body="blue"):
    """Open laptop seen from the front."""
    m = Gear(c, 0, -.02, 0, (16, -14, 0), .95)
    m.box(0, -.62, .3, 1.9, .1, .9, "steel", .035)
    ob = m.slab(rbox(-.8, -.3, .8, .2, .03), .02, "paper", loc=(0, -.565, .26), rot=(-90, 0, 0), bevel=.005)
    m.print(ob, [(keys([[1]*11, [1.4]+[1]*8+[1.6], [1.3, 1.2, 5, 1.2, 1.3]], -.78, -.24, .78, .18, .03), "#5A6286")])
    m.box(0, .08, -.16, 1.66, 1.3, .08, "steel", .05, (-6, 0, 0))
    ob = m.slab(rbox(-.74, -.54, .74, .54, .03), .03, body, loc=(0, .1, -.11), rot=(-6, 0, 0), bevel=.008)
    m.print(ob, screen_picture(.74, .54) if marks is None else marks, (-.74, -.54, .74, .54))


COMPUTERS = {"desktopcomputer": all_in_one, "display": screen, "laptopcomputer": portable}
COMP = "desktopcomputer|display|laptopcomputer"
MID = {"desktopcomputer": .3, "display": .22, "laptopcomputer": .12}


@family(rf"({COMP})\.and\.arrow\.down")
def download(c, m):
    COMPUTERS[m[1]](c, [])
    Model(c, -.02, .44, .5, (-6, 10, 0), .56).slab(DOWN, .34, paint("blue"), bevel=.09)


@family(rf"lock\.(open\.)?({COMP})")
def locked_computer(c, m):
    COMPUTERS[m[2]](c, [], "blue" if not m[1] else "water")
    draw(c, "🔓" if m[1] else "🔒", -.03, MID[m[2]]+(.02 if m[1] else .0), .46, .4)


CROSSHAIR = [(union(*[rotated(rbox(.44, -.085, .92, .085, .04), a) for a in range(0, 360, 90)]), "blue"), (ell(0, 0, .28), "blue")]
symbol("dot.crosshair")(lambda c: glyph(c, CROSSHAIR))
symbol("dot.scope")(lambda c: glyph(c, [(union(ringed(0, 0, .56, .17), *[rotated(rbox(.36, -.075, .94, .075, .04), a) for a in range(0, 360, 90)]), "blue"), (ell(0, 0, .15), "blue")]))


@family(rf"dot\.scope\.({COMP})")
def scope_on(c, m):
    COMPUTERS[m[1]](c, [(union(moved(ringed(0, 0, .56, .17), 0, 0, .44), *[rotated(rbox(.15, -.04, .42, .04, .02), a) for a in range(0, 360, 90)]), "#FFFFFF"), (ell(0, 0, .08), "#FFCF24")], T("#2E4C9E"))


@symbol("desktopcomputer.badge.shield.checkmark")
def protected(c):
    base(c, all_in_one)
    guard(c, "green", CHECK)


def guard(c, color, mark=None, x=.54, y=-.5, s=.42):
    from . import SHIELD
    m = Model(c, x, y, .8, (-5, 8, 0), s)
    m.slab(SHIELD.buffer(.1), .3, "white", bevel=.08)
    m.slab(SHIELD, .3, paint(color), z=.08, bevel=.08)
    if mark is None:
        m.slab(SHIELD.buffer(-.18).intersection(rbox(0, -1, 1, 1, .001)), .1, "white", z=.24, bevel=.03)
    else:
        m.slab(moved(mark, 0, .04, .86), .16, "white", z=.27, bevel=.05)


@symbol("network.badge.shield.half.filled")
def network_shield(c):
    base(c, "🌐")
    guard(c, "blue")


@symbol("display.2")
def two_displays(c):
    draw(c, screen, -.2, .16, .78)
    c.depth += .9
    with c.at(.36, -.32, .6):
        monitor(c, None, "blue")
    c.depth -= .9


@symbol("display.and.screwdriver")
def display_repair(c):
    base(c, screen, .94)
    draw(c, "🪛", .46, -.4, .56, .9)


@symbol("pc")
def old_pc(c):
    m = up(c, 0, 0, 0, 1, -18, 10)
    k = "cream"
    m.box(0, -.84, .1, .9, .14, .8, k, .05)
    m.box(0, -.68, 0, .4, .24, .4, k, .04)
    m.box(0, .16, -.3, 1.2, 1.1, .6, k, .1)
    m.box(0, .16, .1, 1.6, 1.44, .4, k, .1)
    m.box(0, .22, .29, 1.32, 1.08, .06, T("#C9A24E"), .06)
    ob = m.pillow(rbox(-.6, -.48, .6, .48, .1), T("#2F4FC0"), .1, loc=(0, .22, .3))
    m.slab(text(":(", -.34, .5, .3), .03, "#FFFFFF", z=.4, bevel=.008)
    for y, w in ((.16, .8), (.0, .62)):
        m.slab(rbox(-.48, y-.035, -.48+w, y+.035, .03), .03, "#FFFFFF", z=.4, bevel=.008)
    m.box(.56, -.44, .31, .14, .06, .03, "green", .01)


@symbol("tv.inset.filled")
def tv_flat(c): monitor(c, [], "blue")


@symbol("tv.music.note", "music.note.tv")
def tv_music(c):
    monitor(c, [], T("#FFE27A"))
    draw(c, "🎵", -.06, .2, .46, .3)


@symbol("tv.and.mediabox")
def tv_box(c):
    draw(c, tv_picture, -.12, .14, .88)
    m = up(c, .42, -.56, .9, 1, -16, 16)
    m.box(0, 0, 0, .96, .3, .6, BLACKISH, .07)
    m.box(-.2, 0, .3, .34, .07, .03, "water", .015)
    m.ball(.3, 0, .3, .045, "green")


def tv_picture(c): monitor(c)


@symbol("videoprojector")
def projector(c):
    m = Gear(c, 0, 0, 0, (14, -16, 0), 1)
    m.box(0, 0, 0, 1.84, .74, .9, "white", .12)
    for x in (-.64, .64):
        m.box(x, -.42, .2, .24, .12, .2, BLACKISH, .03)
    m.lathe([(.4, 0), (.42, .08), (.42, .2), (.34, .24), (.3, .16), (.02, .16)], "steel", (-.1, .02, .42), (90, 0, 0), bevel=.02, n=80)
    m.ball(-.1, .02, .56, (.28, .28, .1), shiny("#3F9BE8"))
    for y in (.16, 0, -.16):
        m.box(.62, y, .45, .4, .06, .03, T("#5A6A9C"), .015)
    m.ball(-.72, .16, .45, .05, "green")


def chip(m, w, mat, pins, legs="gold", inner=None, h=None):
    h = h or w
    m.slab(rbox(-w, -h, w, h, .08), .16, mat, bevel=.04)
    if inner:
        m.slab(rbox(-inner, -inner, inner, inner, .05), .06, "steel", z=.1, bevel=.025)
    for i in range(pins):
        t = (i-(pins-1)/2)*2*w*.84/pins
        for k in (-1, 1):
            m.box(t, k*(h+.09), 0, 2*w*.4/pins, .24, .07, legs, .015)


@symbol("cpu")
def cpu(c):
    m = Gear(c, 0, 0, 0, (10, -16, 0), 1)
    chip(m, .66, "green", 4, inner=.38)
    for i in range(4):
        t = (i-1.5)*1.32*.84/4
        for k in (-1, 1):
            m.box(k*.75, t, 0, .24, .13, .07, "gold", .015)
    m.slab(text("CPU", 0, 0, .2, .5), .02, BLACKISH, z=.14, bevel=.005)


@symbol("memorychip")
def memory_chip(c):
    m = Gear(c, 0, 0, 0, (10, -16, 0), 1)
    chip(m, .9, BLACKISH, 5, "steel", None, .56)
    m.slab(ell(-.68, .34, .08), .04, "steel", z=.07, bevel=.01)
    m.slab(union(rbox(-.36, .02, .5, .12, .03), rbox(-.36, -.2, .2, -.1, .03)), .03, "white", z=.075, bevel=.008)


CONTACTS = [(rbox(-.4, -.34, .4, .34, .1), "#F2B93A"), (union(rbox(-.4, .09, -.12, .13, .001), rbox(-.4, -.13, -.12, -.09, .001), rbox(.12, .09, .4, .13, .001), rbox(.12, -.13, .4, -.09, .001),
                                                                  rbox(-.14, -.34, -.1, .34, .001), rbox(.1, -.34, .14, .34, .001)), "#A06A10")]


def sim(c, x=0, y=0, s=1.0, mat="blue"):
    m = Gear(c, x, y, 0, (6, -16, 0), s)
    m.slab(poly((-.66, -.94), (.66, -.94), (.66, .44), (.18, .94), (-.66, .94), r=.1), .12, mat, bevel=.045)
    ob = m.slab(rbox(-.4, -.34, .4, .34, .1), .05, "gold", loc=(0, -.3, .06), bevel=.015)
    m.print(ob, CONTACTS, (-.4, -.34, .4, .34))


symbol("simcard")(sim)


@symbol("simcard.2")
def two_sims(c):
    sim(c, .22, .12, .84, "red")
    c.depth += .4
    sim(c, -.22, -.1, .84)
    c.depth -= .4


@symbol("esim")
def esim(c):
    m = Gear(c, 0, 0, 0, (8, -16, 0), 1)
    m.slab(rbox(-.84, -.84, .84, .84, .14), .16, "blue", bevel=.05)
    for i in range(4):
        for k in (-1, 1):
            m.box((i-1.5)*.36, k*.74, .08, .13, .22, .04, "gold", .015)
    m.slab(rbox(-.52, -.48, .52, .48, .08), .08, "white", z=.1, bevel=.03)
    m.slab(text("eSIM", 0, 0, .3, .84), .03, paint("royal"), z=.15, bevel=.01)


def on_drive(c, y=0.0, s=1.0):
    with c.at(0, y, s):
        drive(c)


@symbol("externaldrive.badge.person.crop")
def drive_person(c):
    base(c, on_drive)
    m = Model(c, .54, -.54, .8, (-5, 8, 0), .42)
    m.slab(disc(1), .3, "white", bevel=.08)
    m.slab(disc(.86), .3, paint("blue"), z=.08, bevel=.08)
    m.slab(union(ell(0, .24, .28), ell(0, -.62, .54, .5)).intersection(disc(.8)), .16, "white", z=.27, bevel=.05)


@symbol("externaldrive.connected.to.line.below")
def drive_line(c):
    on_drive(c, .3, .94)
    m = Model(c, 0, -.74, .3)
    m.tube([(-.92, 0, 0), (.92, 0, 0)], .075, paint("blue"))
    m.tube([(0, 0, 0), (0, .34, -.1)], .075, paint("blue"))
    m.ball(0, 0, .02, .17, paint("blue"))


# ---------------------------------------------------------------- keyboards

def key_board(c, x=0, y=0, w=.94, h=.6, arrow_=0, s=1.0):
    """Flat keyboard; arrow_ -1 or 1 squeezes the keys to one side and points there."""
    m = up(c, x, y, 0, s, -10, 10)
    m.slab(rbox(-w, -h, w, h, .14), .16, "lavender", bevel=.05)
    a, b = -w+.12, w-.12
    if arrow_ < 0:
        b = w-.62
    if arrow_ > 0:
        a = -w+.62
    n = 7 if not arrow_ else 5
    for g in keys([[1]*n, [1]*n, [1.4, n-2.8, 1.4]], a, -h+.12, b, h-.12, .07).geoms:
        x0, y0, x1, y1 = g.bounds
        m.box((x0+x1)/2, (y0+y1)/2, .1, x1-x0, y1-y0, .1, "white", .03)
    if arrow_:
        m.slab(moved(rotated(MARKS["arrowtriangle.right"](), 0 if arrow_ > 0 else 180), -arrow_*(w-.36), 0, .5), .16, paint("blue"), z=.12, bevel=.05)


@family(r"keyboard\.onehanded\.(left|right)")
def one_hand(c, m): key_board(c, arrow_=-1 if m[1] == "left" else 1)


@symbol("keyboard.chevron.compact.down")
def keyboard_hide(c):
    key_board(c, 0, .26, h=.58)
    glyph(c, stroke([(-.5, -.56), (0, -.8), (.5, -.56)], .2), "blue")


@symbol("keyboard.chevron.compact.left")
def keyboard_left(c):
    key_board(c, .2, 0, w=.76, h=.6)
    glyph(c, stroke([(-.72, .44), (-.88, 0), (-.72, -.44)], .17), "blue")


# ---------------------------------------------------------------- printers

def dot_printer(c, paper="white", ink="#5F92E0", hole="#4A5078"):
    """Printer with fan-fold paper, holes along both edges."""
    m = up(c, 0, -.02, 0, .97, -18, 20)
    m.slab(rbox(-.56, 0, .56, .9, .02), .03, "white", loc=(0, .1, -.3), rot=(-10, 0, 0), bevel=.005)
    m.box(0, -.06, 0, 1.76, .58, .9, T("#8FA0DC"), .1)
    m.box(0, .24, .06, 1.5, .06, .5, BLACKISH, .02)
    m.box(.66, .1, .46, .2, .07, .03, "green", .01)
    ob = m.slab(rbox(-.62, -1.0, .62, .0, .02), .04, paper, loc=(0, -.06, .5), rot=(-34, 0, 0), bevel=.005)
    holes = union(*[ell(k*.52, -.12-i*.19, .05) for k in (-1, 1) for i in range(5)])
    m.print(ob, [(holes, hole), (union(rbox(-.36, -.28, .36, -.18, .03), rbox(-.36, -.52, .2, -.42, .03), rbox(-.36, -.76, .3, -.66, .03)), ink)], (-.62, -1, .62, 0))


def blue_sheet(c):
    """The printer with a white print on blue paper."""
    draw(c, "🖨️")
    m = Gear(c, 0, -.06, 0, (22, -20, 0), .97)
    ob = m.slab(rbox(-.56, -.64, .56, .0, .02), .05, paint("blue"), loc=(0, -.25, .52), rot=(-52, 0, 0), bevel=.005)
    m.print(ob, [(union(*[rbox(-.4, y-.05, w, y+.05, .03) for y, w in ((-.18, .4), (-.34, .4), (-.5, .1))]), "#FFFFFF")], (-.56, -.64, .56, 0))


symbol("printer.and.paper", "printer.filled.and.paper")(lambda c: draw(c, "🖨️"))
symbol("printer.dotmatrix", "printer.dotmatrix.and.paper", "printer.dotmatrix.filled.and.paper")(dot_printer)
symbol("printer.inverse", "printer.filled.and.paper.inverse")(blue_sheet)
symbol("printer.dotmatrix.inverse", "printer.dotmatrix.filled.and.paper.inverse")(lambda c: dot_printer(c, paint("blue"), "#FFFFFF", "#FFFFFF"))


# ---------------------------------------------------------------- phones

def receiver_(c, x=-.14, y=-.1, s=.86):
    draw(c, "📞", x, y, s)


@family(r"phone\.arrow\.(down\.left|right|up\.right)")
def call(c, m):
    receiver_(c)
    g, k = {"down.left": (rotated(RIGHT, 225), "blue"), "right": (RIGHT, "blue"), "up.right": (rotated(RIGHT, 45), "royal")}[m[1]]
    Model(c, .52, .5, .8, (-6, 10, 0), .48).slab(g, .34, paint(k), bevel=.09)


def hung_up(c, y=0.0):
    m = Gear(c, 0, -.08+y, 0, (14, -10, 0), .98)
    earpiece(m, "red", 1.0)


symbol("phone.down")(hung_up)


@symbol("phone.connection")
def phone_link(c):
    receiver_(c)
    m = Model(c, .3, .26, .6)
    for r in (.16, .4, .64):
        bow_wave(m, 0, 0, r, 45, 36, .06, paint("blue"))


@symbol("phone.pause")
def phone_hold(c):
    receiver_(c)
    Model(c, .54, .54, .8, (-6, 10, 0), .62).slab(MARKS["pause"](), .34, paint("blue"), bevel=.09)


@symbol("phone.and.waveform")
def phone_wave(c):
    receiver_(c)
    Model(c, .5, .5, .8, (-6, 10, 0), .62).slab(MARKS["waveform"](), .3, paint("blue"), bevel=.05)


@symbol("bell.and.waveform")
def bell_wave(c):
    draw(c, "🔔", -.2, .08, .82)
    Model(c, .46, -.5, .8, (-6, 10, 0), .7).slab(MARKS["waveform"](), .3, paint("blue"), bevel=.05)


def number_keys(m, y0, w=.56, gap=.19, z=.16, mat="white"):
    for i in range(3):
        for j in range(4):
            m.box((i-1)*w/2*.86, y0-j*gap, z, w*.34, gap*.62, .06, mat, .025)


@symbol("candybarphone")
def bar_phone(c):
    m = up(c, 0, -.04, 0, 1, -20, 6, 6)
    m.carve(T("#4A6AC8"), front=blob((0, .82), (.42, .74), (.48, .3), (.42, -.2), (.44, -.7), (0, -.94), (-.44, -.7), (-.42, -.2), (-.48, .3), (-.42, .74)), depth=.3, r=.09)
    m.rod((.3, .7, -.04), (.3, .98, -.04), .07, "dark")
    m.slab(rbox(-.32, .16, .32, .58, .06), .05, T("#B6E08A"), z=.15, bevel=.015)
    m.slab(union(rbox(-.22, .4, .16, .47, .02), rbox(-.22, .26, .04, .33, .02)), .02, T("#3A5A3A"), z=.18, bevel=.004)
    number_keys(m, .0, .74, .2)


@symbol("flipphone")
def flip(c):
    m = up(c, -.02, 0, 0, 1, -24, 6, 4)
    k = "red"
    m.slab(rbox(-.5, -.94, .5, .0, .16), .2, k, bevel=.07)
    m.slab(rbox(-.5, -.44, .5, .48, .16), .16, k, loc=(0, .44, .08), rot=(14, 0, 0), bevel=.06)
    ob = m.slab(rbox(-.36, -.28, .36, .3, .05), .04, "water", loc=(0, .47, .18), rot=(14, 0, 0), bevel=.01)
    m.print(ob, outdoors(.72, .6))
    m.rod((-.42, 0, .04), (.42, 0, .04), .1, "steel")
    m.slab(ell(0, -.2, .14, .09), .06, "steel", z=.1, bevel=.02)
    for i in range(3):
        for j in range(3):
            m.box((i-1)*.27, -.42-j*.18, .1, .2, .11, .06, "white", .025)
    m.rod((.38, .76, 0), (.38, .98, .02), .055, "dark")


# ---------------------------------------------------------------- cameras

@symbol("camera.aperture")
def aperture(c):
    m = Model(c, 0, 0, 0, (-7, 9, 0), 1.03)
    m.slab(disc(.92).difference(disc(.74)), .26, "steel", bevel=.07)
    hexa = [(.3*math.cos(R(a)), .3*math.sin(R(a))) for a in range(0, 360, 60)]
    for i in range(6):
        a, b = np.array(hexa[i]), np.array(hexa[(i+1) % 6])
        d = (b-a)/np.linalg.norm(b-a)
        e = a-np.array(hexa[i-1])
        far = a+e/np.linalg.norm(e)*1.4
        g = Polygon([a, a+d*1.4, far]).convex_hull.intersection(disc(.78)).buffer(-.012)
        m.slab(g, .08, paint("grey" if i % 2 else "indigo"), z=.0, bevel=.02)
    m.slab(Polygon(hexa).buffer(.03), .02, T("#DDF2FF"), z=-.05, bevel=.004)


@symbol("camera.filters")
def filters(c):
    m = Model(c, 0, 0, 0, (-7, 9, 0), 1.02)
    P = {k: ell(.41*math.cos(R(a)), .41*math.sin(R(a))-.06, .5) for k, a in (("r", 90), ("g", 210), ("b", 330))}
    r, g, b = P["r"], P["g"], P["b"]
    e = .012
    for s, k in ((r.difference(union(g, b)), "#EC4632"), (g.difference(union(r, b)), "#3FA552"), (b.difference(union(r, g)), "#3F6BE0"), (r.intersection(g).difference(b), "#FFCF24"),
                 (r.intersection(b).difference(g), "#E062C8"), (g.intersection(b).difference(r), "#46C6E8"), (r.intersection(g).intersection(b), "white")):
        m.slab(s.buffer(-e), .24, paint(k), bevel=.05)


FRAMING = rbox(-.96, -.7, .96, .7, .16).difference(rbox(-.8, -.54, .8, .54, .06)).difference(union(rbox(-.09, -1, .09, 1, .001), rbox(-1, -.09, 1, .09, .001)))
_ringg = lambda r, w=.13: ringed(0, 0, r, w)
METER = {"spot": [(ell(0, 0, .22), "blue")], "partial": [(_ringg(.32), "blue")], "center.weighted": [(_ringg(.36), "blue"), (ell(0, 0, .17), "blue")],
         "center.weighted.average": [(rbox(-.7, -.44, .7, .44, .1), "blue")], "multispot": [(union(*[ell(x, y, .12) for x, y in ((0, 0), (.34, 0), (-.34, 0), (0, .3), (0, -.3))]), "blue")],
         "matrix": [*[(Polygon([(k*.05, q*.05), (k*.7, q*.05), (k*.7, q*.44), (k*.05, q*.44)]).difference(ell(0, 0, .36)).buffer(-.01), "blue") for q in (1, -1) for k in (-1, 1)], (ell(0, 0, .22), "red")],
         "none": [(rbox(-.4, -.08, .4, .08, .05), "slate")], "unknown": [(text("?", 0, 0, .74), "blue")]}


@family(r"camera\.metering\.(" + "|".join(sorted(map(re.escape, METER), key=len, reverse=True)) + ")")
def metering(c, m): glyph(c, [(FRAMING, "slate"), *METER[m[1]]])


@symbol("camera.on.rectangle")
def camera_pictures(c):
    m = Model(c, -.16, .2, 0, (-7, 9, 0), 1)
    m.slab(rbox(-.78, -.56, .78, .62, .14), .14, "blue", bevel=.05)
    draw(c, "📷", .14, -.14, .78, .7)


@symbol("camera.rotate")
def camera_turn(c):
    g = union(*[rotated(arrow(arc(0, 0, .82, .82, 158, 30), .16, .46, .32), a) for a in (0, 180)])
    glyph(c, g, "blue", depth=.2)
    draw(c, "📷", 0, 0, .58, .3)


@symbol("camera.shutter.button")
def shutter(c):
    draw(c, "📷", 0, -.18, .92)
    glyph(c, moved(DOWN, .5, .68, .4), "blue")


# ---------------------------------------------------------------- sound

@symbol("amplifier")
def amp(c):
    m = up(c, 0, -.04, 0, 1, -18, 10)
    k = T("#8A5230")
    m.tube([(-.36, .74, 0), (-.34, .92, 0), (.34, .92, 0), (.36, .74, 0)], .06, BLACKISH)
    m.box(0, 0, 0, 1.76, 1.5, .8, k, .07)
    m.box(0, -.22, .38, 1.56, .92, .06, "cream", .03)
    for i in range(6):
        m.box(0, -.56+i*.135, .415, 1.5, .022, .02, "crust", .004)
        m.box(-.6+i*.24, -.22, .412, .022, .86, .02, "crust", .004)
    m.box(0, .47, .38, 1.56, .28, .06, BLACKISH, .02)
    for i in range(5):
        m.lathe([(.085, 0), (.075, .07), (.02, .08)], "red" if i == 4 else "white", (-.56+i*.28, .47, .4), (90, 0, 0), bevel=.015)


@symbol("hifireceiver")
def hifi(c):
    m = up(c, 0, 0, 0, 1, -16, 12)
    m.box(0, 0, 0, 1.86, .84, .8, BLACKISH, .06)
    for x in (-.6, .6):
        m.box(x, -.46, .2, .24, .12, .2, "steel", .03)
        m.lathe([(.23, 0), (.22, .1), (.18, .13), (.02, .13)], "steel", (x, 0, .38), (90, 0, 0), bevel=.02)
        m.box(x, .13, .52, .03, .12, .02, "red", .005)
    m.slab(rbox(-.28, -.02, .28, .24, .04), .04, T("#8CE0FF"), z=.41, bevel=.01)
    m.slab(text("98.5", 0, .11, .13, .4), .02, T("#1E3A78"), z=.44, bevel=.004)
    for i in range(4):
        m.box(-.21+i*.14, -.2, .41, .1, .08, .04, "white", .015)


@family(r"audio\.jack\.(mono|stereo)")
def jack(c, m):
    g = Gear(c, 0, 0, 0, (0, -16, 0), 1)
    g.pose(("Z", -24))
    n = 1 if m[1] == "mono" else 2
    g.lathe([(.05, .98), (.12, .92), (.15, .84), (.1, .74), (.16, .7), (.16, .1), (.02, .1)][::-1], "gold", bevel=.012, smooth=40)
    for y in ((.6,) if n == 1 else (.6, .36)):
        g.lathe([(.166, y-.05), (.166, y+.05)], BLACKISH, bevel=.005)
    g.lathe([(.12, -.78), (.26, -.62), (.3, -.1), (.3, .1), (.24, .14), (.02, .14)], "red" if n == 2 else "blue", bevel=.02)
    for y in (-.5, -.38, -.26):
        g.lathe([(.29, y-.03), (.31, y), (.29, y+.03)], "red" if n == 2 else "blue", bevel=.01)
    g.rod((0, -1.0, 0), (0, -.7, 0), .085, BLACKISH)


@symbol("recordingtape")
def tape_loops(c):
    g = union(ringed(-.48, .0, .37, .2), ringed(.48, .0, .37, .2), rbox(-.48, -.47, .48, -.27, .02))
    glyph(c, g, "indigo")


@symbol("metronome")
def metronome(c):
    m = up(c, 0, 0, 0, 1, -20, 8)
    m.loft([[(-.72, -.92, .5), (.72, -.92, .5), (.72, -.92, -.5), (-.72, -.92, -.5)], [(-.26, .8, .2), (.26, .8, .2), (.26, .8, -.2), (-.26, .8, -.2)]], TIMBER, bevel=.04)
    m.box(0, -.88, 0, 1.6, .12, 1.12, TIMBERDARK, .03)
    e = (-10, 0, 0)
    g = poly((-.4, -.6), (.4, -.6), (.18, .66), (-.18, .66), r=.04)
    m.slab(g, .05, "cream", loc=(0, .02, .36), rot=e, bevel=.015)
    m.tube([(0, -.5, .5), (.5, .84, .32)], .035, "steel")
    m.box(.33, .38, .4, .2, .2, .1, "gold", .03, (0, 0, -20))
    m.ball(0, -.5, .5, .08, "gold")


@symbol("tuningfork")
def tuning_fork(c):
    m = Gear(c, .02, .02, 0, (0, -16, -42), 1)
    m.tube([(-.24, .92, 0), (-.24, .1, 0), *[(.24*math.cos(t), .1+.26*math.sin(t), 0) for t in np.linspace(math.pi, 2*math.pi, 16)], (.24, .1, 0), (.24, .92, 0)], .085, "steel")
    m.rod((0, -.16, 0), (0, -.8, 0), .085, "steel")
    m.ball(0, -.86, 0, .15, "steel")


def note_house(c):
    from emojikit.places import TOWN, WALL, gable, chimney
    m = Model(c, 0, .0, 0, TOWN, .96)
    f = gable(m, 0, -.88, 0, 1.4, .84, 1.0, .62, WALL, "red", .11, .11)
    chimney(m, -.42, .2, -.05, .4)
    draw(c, "🎵", -.1, -.36, .42, f+.3)


symbol("music.note.house", "music.house")(note_house)


@symbol("music.note.list")
def playlist(c):
    m = Model(c, 0, 0, 0, (-7, 9, 0), 1)
    for y, x1 in ((.6, .2), (.26, .06), (-.08, -.1)):
        m.slab(rbox(-.94, y-.09, x1, y+.09, .08), .18, paint("blue"), bevel=.06)
    draw(c, "🎵", .36, -.1, .8, .3)


@symbol("music.pages")
def sheet_music(c):
    m = Gear(c, .1, .06, 0, (4, -16, 3), .92)
    m.slab(rbox(-.6, -.88, .8, .9, .06), .06, "blue", z=-.12, loc=(.12, -.02, 0), bevel=.02)
    ob = m.slab(rbox(-.7, -.9, .7, .9, .06), .06, "white", bevel=.02)
    m.print(ob, [(union(*[rbox(-.56, y+j*.09-.01, .56, y+j*.09+.01, .001) for y in (.42, -.76) for j in range(4)]), "#98A4C6")], (-.7, -.9, .7, .9))
    draw(c, "🎶", -.02, .0, .56, .3)


@symbol("music.quarternote.3")
def three_notes(c):
    for i, (x, y) in enumerate(((-.62, -.22), (.02, .12), (.66, -.22))):
        m = Gear(c, x, y, i*.1, (0, -14, 0), 1)
        k = ("indigo", "red", "blue")[i]
        m.ball(-.1, -.5, 0, (.25, .18, .15), k, (0, 0, 18))
        m.tube([(.11, -.47, 0), (.11, .6, 0)], .055, k)


@symbol("mic.and.signal.meter", "microphone.and.signal.meter")
def mic_level(c):
    draw(c, "🎙️", .28, 0, .94)
    m = Model(c, -.72, 0, .2)
    for i, k in enumerate(("green", "green", "sun", "red")):
        m.ball(0, -.6+i*.4, 0, .15, k)


def cone_(c, x=-.34, s=.8):
    draw(c, "🔈", x, 0, s)


@family(r"speaker\.(plus|minus)")
def volume(c, m):
    cone_(c)
    Model(c, .56, .04, .5, (-6, 10, 0), .62).slab(MARKS[m[1]](), .34, paint(BADGE_COLOR[m[1]]), bevel=.09)


@family(r"speaker\.(?:wave\.)?([123])")
def loud(c, m):
    """The number of waves has to be countable, which the rings of the emoji are not."""
    draw(c, "🔈", -.3, -.12, .68)
    g = Model(c, -.34, 0, .3, (-7, 9, 0))
    for i in range(int(m[1])):
        g.slab(stroke(arc(0, 0, .62+i*.28, .62+i*.28, -24, 44), .13), .16, paint("blue"), bevel=.05)


@symbol("speaker.zzz")
def speaker_sleep(c):
    cone_(c, -.3, .84)
    for x, y, s in ((.36, -.3, .26), (.56, .1, .34), (.76, .6, .42)):
        Model(c, x, y, .6, (0, -14, 8), s).slab(stroke([(-.4, .45), (.4, .45), (-.4, -.45), (.4, -.45)], .28), .4, "indigo", bevel=.09)


@symbol("speaker.wave.1.arrowtriangles.up.right.down.left")
def speaker_ways(c):
    draw(c, "🔉", 0, 0, .56)
    for a in range(0, 360, 90):
        Model(c, .8*math.cos(R(a)), .8*math.sin(R(a)), .4, (-6, 10, 0), .3).slab(rotated(MARKS["arrowtriangle.right"](), a), .5, paint("blue"), bevel=.12)


@symbol("pianokeys.inverse")
def piano_black(c):
    m = up(c, 0, 0, 0, 1, -16, 10)
    m.slab(rbox(-.94, -.8, .94, .8, .1), .24, "steel", bevel=.05)
    for i in range(4):
        m.box(-.615+i*.41, -.02, .12, .385, 1.36, .14, BLACKISH, .035)
    for x in (-.41, 0, .41):
        m.box(x, .24, .22, .22, .86, .16, "white", .03)


# ---------------------------------------------------------------- cables, sticks, batteries, sensors

def usb_plug(m, k="blue"):
    m.box(0, .68, 0, .44, .44, .2, "steel", .02)
    for x in (-.11, .11):
        m.box(x, .74, .1, .1, .1, .02, BLACKISH, .004)
    m.box(0, .1, 0, .68, .84, .34, k, .1)
    m.lathe([(.15, -.44), (.18, -.3), (.02, -.3)], k, bevel=.02)
    m.rod((0, -1.0, 0), (0, -.36, 0), .1, BLACKISH)


@symbol("cable.connector")
def connector(c): usb_plug(Gear(c, 0, .02, 0, (0, -20, 0), 1))


@symbol("cable.connector.horizontal")
def connector_flat(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0), 1)
    m.pose(("Y", 24), ("Z", -90))
    usb_plug(m)


@symbol("cable.coaxial")
def coax(c):
    m = Gear(c, 0, 0, 0, (10, -10, 0), 1)
    p = spline([(.3, .6, 0), (-.3, .64, 0), (-.76, .56, 0), (-.8, .16, 0), (-.4, .02, 0), (.4, .0, 0), (.8, -.14, 0), (.76, -.54, 0), (.3, -.64, 0), (-.3, -.6, 0)])
    m.tube(p, .085, BLACKISH)
    for k in (1, -1):
        m.rod((k*.1, k*.62, 0), (k*.42, k*.6, 0), .16, "blue")
        m.rod((k*.42, k*.6, 0), (k*.7, k*.6, 0), .2, "gold")
        m.rod((k*.7, k*.6, 0), (k*.96, k*.6, 0), .035, "gold")


@symbol("mediastick")
def media_stick(c):
    m = Gear(c, 0, 0, 0, (14, -16, 12), 1)
    m.box(-.18, 0, 0, 1.46, .62, .32, BLACKISH, .13)
    m.box(.74, 0, 0, .44, .42, .17, "steel", .02)
    m.ball(-.68, 0, .16, .055, "sun")
    m.slab(MARKS["play"](), .03, "white", loc=(0, 0, .16), bevel=.008).scale = (.3, .3, 1)


def accumulator(c, x=0, y=0, s=1.0, mat="blue"):
    m = up(c, x, y, 0, s, -18, 14)
    m.box(0, -.16, 0, 1.76, 1.16, .86, mat, .07)
    m.box(0, .38, 0, 1.82, .16, .92, BLACKISH, .04)
    for q, k, g in ((-.54, "red", "+"), (.54, "steel", "-")):
        m.lathe([(.17, .44), (.15, .66), (.02, .67)], k, (q, 0, 0), bevel=.02)
        h = rbox(-.17, -.05, .17, .05, .02)
        m.slab(union(h, rotated(h, 90)) if g == "+" else h, .05, "white", loc=(q, -.04, .43), bevel=.015)


symbol("batteryblock")(accumulator)


@symbol("batteryblock.stack")
def batteries(c):
    keep = c.depth
    for i in (2, 1, 0):
        c.depth = keep+(2-i)*.9
        accumulator(c, -.13+i*.13, -.1+i*.16, .82, "blue" if i == 0 else T("#5C86C8"))
    c.depth = keep


@symbol("sensor")
def sensor(c):
    m = up(c, -.24, 0, 0, 1, -14, 6)
    m.slab(rbox(-.68, -.8, .68, .8, .16), .3, "white", bevel=.1)
    for x in (-.0, .2, .4):
        m.box(x, .42, .15, .08, .44, .04, "blue", .02)
    m.ball(-.4, -.5, .15, .07, "green")
    side_waves(c, (.62, .84), "blue", 34, .06, .2, (0,), .06, 0)


@symbol("sensor.radiowaves.left.and.right")
def sensor_round(c):
    side_waves(c, (.79, .95), "blue", 30, .055, 0)
    m = up(c, 0, 0, 0, 1, -10, 6)
    m.slab(disc(.6), .28, "white", bevel=.1)
    m.slab(disc(.32), .1, "blue", z=.14, bevel=.04)


@symbol("sensor.tag.radiowaves.forward")
def sensor_tag(c):
    m = up(c, -.28, 0, 0, 1, -14, 6)
    m.slab(disc(.66).difference(ell(0, .4, .13)), .24, "blue", bevel=.08)
    m.slab(disc(.4).difference(ell(0, .4, .2)), .06, "white", z=.12, bevel=.02)
    side_waves(c, (.62, .82), "blue", 34, .06, .2, (0,), .1, 0)


@symbol("firewall")
def firewall(c):
    from . import SHIELD
    m = Model(c, 0, 0, 0, (-7, 9, 0), 1)
    m.slab(SHIELD, .22, paint("orange"), bevel=.07)
    inner = SHIELD.buffer(-.12)
    bricks_ = []
    for j in range(6):
        y = .78-j*.3
        off = 0 if j % 2 else .25
        for i in range(-3, 4):
            bricks_.append(rbox(i*.5+off-.225, y-.255, i*.5+off+.225, y, .03))
    m.slab(union(*[g.intersection(inner) for g in bricks_]).buffer(-.012), .1, paint("red"), z=.1, bevel=.03)
    for g, y in ((RIGHT, .26), (LEFT, -.22)):
        m.slab(moved(g, 0, y, .5), .12, "white", z=.2, bevel=.04)


symbol("wifi.exclamationmark")(lambda c: glyph(c, [(moved(union(*[stroke(arc(0, -.44, r, r, a0, a1), .19) for r in (.44, .78, 1.1) for a0, a1 in ((45, 72), (108, 135))]), 0, .1, 1.0), "blue"), (moved(BANG, 0, .1, 1.0), "red")]))


def hotspot(c):
    """Two rings of a chain."""
    m = Gear(c, 0, 0, 0, (0, -8, 24), 1)
    for x, k in ((-.4, 1), (.4, -1)):
        p = np.array(rbox(x-.5, -.26, x+.5, .26, .26).simplify(.001).segmentize(.05).exterior.coords)[:-1]
        m.tube([(a, b, k*.5*b) for a, b in p], .1, paint("blue"), True)


symbol("personalhotspot")(hotspot)


# ---------------------------------------------------------------- dots, frames, waves

symbol("dot.square")(lambda c: pane(c, rbox(-.86, -.86, .86, .86, .24), [(ell(0, 0, .3), "blue")]))
symbol("dot.squareshape")(lambda c: pane(c, rbox(-.86, -.86, .86, .86, .05), [(ell(0, 0, .3), "blue")]))


@symbol("dot.squareshape.split.2x2")
def dot_split(c):
    f = rbox(-.86, -.86, .86, .86, .05)
    ticks = union(*[rotated(rbox(.42, -.06, .8, .06, .01), a) for a in range(0, 360, 90)])
    pane(c, f, [(ticks, "grey"), (ell(0, 0, .3), "blue")])


CORNERS = union(*[rotated(stroke([(.5, .86), (.72, .86), *arc(.72, .72, .14, .14, 90, 0), (.86, .5)], .15), a) for a in range(0, 360, 90)])
symbol("dot.viewfinder")(lambda c: glyph(c, [(CORNERS, "grey"), (ell(0, 0, .3), "blue")]))
symbol("dot.circle.viewfinder")(lambda c: glyph(c, [(CORNERS, "grey"), (ringed(0, 0, .46, .14), "blue"), (ell(0, 0, .24), "blue")]))
symbol("dot.radiowaves.up.forward")(lambda c: glyph(c, [(ell(-.66, -.66, .2), "orange"), *[(stroke(arc(-.66, -.66, r, r, 2, 88), .22), "orange") for r in (.52, .94, 1.36)]]))
symbol("radiowaves.right")(lambda c: glyph(c, [(stroke(arc(-.62, 0, r, r, -44, 44), .19), "blue") for r in (.42, .82, 1.22)]))
symbol("radiowaves.left")(lambda c: glyph(c, [(mirrored(stroke(arc(-.62, 0, r, r, -44, 44), .19)), "blue") for r in (.42, .82, 1.22)]))


POINTER_ = poly((-.44, .82), (-.44, -.56), (-.14, -.3), (.1, -.84), (.34, -.72), (.1, -.2), (.5, -.2), r=.05)


def spot_ring(c):
    glyph(c, [(ringed(-.08, .08, .7, .18), "blue"), (ell(-.08, .08, .26), "blue")])


@symbol("dot.circle.and.pointer.arrow", "dot.circle.and.cursorarrow")
def dot_pointer(c):
    spot_ring(c)
    m = Model(c, .48, -.44, .7, (-6, 10, 0), .56)
    m.slab(POINTER_.buffer(.14), .2, "white", bevel=.06)
    m.slab(POINTER_, .2, T(INK), z=.08, bevel=.06)


@symbol("dot.circle.and.hand.point.up.left")
def dot_hand(c):
    spot_ring(c)
    draw(c, "👆", .4, -.4, .56, .8)


# ---------------------------------------------------------------- cards

def bank_card(c, x=0, y=0, s=1.0, mark=None):
    m = up(c, x, y, 0, s, -16, 8)
    ob = m.slab(rbox(-.94, -.62, .94, .62, .12), .1, T("#4A7FE0"), bevel=.04)
    m.slab(rbox(-.94, .2, .94, .42, .001), .03, T("#2A2E48"), z=.045, bevel=.004)
    return m


@symbol("creditcard.and.numbers", "creditcard.and.123")
def card_numbers(c):
    bank_card(c, -.04, .14, .94)
    m = Model(c, .34, -.46, .6, (-6, 10, 0), .62)
    m.slab(text("123", 0, 0, .86, 1.6).buffer(.12), .2, "white", bevel=.05)
    m.slab(text("123", 0, 0, .86, 1.6), .2, paint("blue"), z=.08, bevel=.06)


@symbol("creditcard.rewards")
def card_rewards(c):
    m = bank_card(c)
    m.slab(star(-.52, -.2, .32, .15, soft=.03), .12, "gold", z=.08, bevel=.04)
    m.slab(union(rbox(.0, -.24, .7, -.14, .04), rbox(.0, -.44, .46, -.34, .04)), .03, "white", z=.05, bevel=.01)


# ---------------------------------------------------------------- devices as desktops ask for them, of no particular make

@symbol("ipad")
def tablet(c):
    m = Gear(c, 0, 0, 0, (6, -16, 0), 1)
    m.slab(rbox(-.7, -.95, .7, .95, .12), .14, BLACKISH, bevel=.05)
    pic = rbox(-.6, -.82, .6, .82, .04)
    ob = m.slab(pic, .02, "white", z=.075, bevel=.006)
    tiles = [(rbox(x-.105, y-.105, x+.105, y+.105, .035), k) for (x, y), k in zip([(x, y) for y in (.58, .22) for x in (-.38, 0, .38)], ("#FFFFFF", "#F2B32A", "#3FA24E", "#E23B2E", "#FFFFFF", "#8A5CD0"))]
    m.print(ob, [(pic, "#4A90F0"), (Polygon([*arc(-.2, -1.3, 1.2, 1.1, 130, 20), (1, -1), (-1, -1)]).intersection(pic), "#7DB6FA"), *tiles, (rbox(-.46, -.72, .46, -.5, .08), "#CFE2FD")])
    m.ball(0, .885, .07, (.022, .022, .012), T("#5A6488"))


symbol("airpods")(lambda c: DRAWN["earbuds"](c))


@symbol("macmini", "macmini.fill")
def small_computer(c):
    m = Gear(c, 0, -.06, 0, (0, 0, 0), 1).pose(("Y", 0), ("X", -62))
    m.slab(rbox(-.88, -.88, .88, .88, .26), .5, "silver", bevel=.06)
    m.slab(rbox(-.8, -.8, .8, .8, .24), .1, BLACKISH, z=-.3, bevel=.02)
    m.slab(union(*[rbox(x-.05, -.26, x+.05, .26, .049) for x in (-.24, 0, .24)]), .02, paint("#B4BED6"), z=.255, bevel=.006)
    m.ball(.62, -.885, -.08, (.035, .02, .035), "green")
    for x in (-.5, -.26):
        m.box(x, -.885, -.06, .13, .02, .06, BLACKISH, .008)


@symbol("homepod", "homepod.fill")
def room_speaker(c):
    m = Gear(c, 0, -.02, 0, (24, 0, 0), 1)
    m.lathe(spline([(.44, -.86), (.62, -.76), (.76, -.3), (.76, .24), (.62, .68), (.44, .78)], n=8), paint("#6F7CA6"), bevel=.03)
    for i in range(9):                                       # rows of the cloth
        y = -.7+i*.16
        r = float(np.interp(y, (-.86, -.76, -.3, .24, .68, .78), (.44, .62, .76, .76, .62, .44)))
        m.torus((0, y, 0), r, .017, paint("#8E9AC2"), (90, 0, 0))
    m.lathe([(.44, .765), (.44, .8), (.01, .81)], BLACKISH, bevel=.01)
    m.lathe([(.3, .8), (.3, .815), (.01, .82)], glow("#8FD3FF", 1.2), bevel=.004)
