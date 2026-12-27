"""What the icons share: badges in the lower right corner, pages, windows, screens, envelopes."""
import bpy
import numpy as np

from emoji import REGISTRY, key
from emoji.objects import cell, magnifier, screen_picture          # noqa: F401
from emoji.office import arrow_solid, calendar, folder, tray                          # noqa: F401
from emoji.symbols import HOOK, spin_arrows, swoosh                # noqa: F401
from emojikit.gear import *                                        # noqa: F401,F403
from emojikit.gear import T                                        # noqa: F401
from emojikit.signs import *                                       # noqa: F401,F403
from emojikit.signs import paint, white_on

DARK = "#484C66"
INK = "#3A4060"

PLUS = union(rbox(-.6, -.18, .6, .18, .06), rbox(-.18, -.6, .18, .6, .06))
MINUS = rbox(-.6, -.18, .6, .18, .06)
CROSS = rotated(PLUS, 45)
CHECK = stroke([(-.48, -.02), (-.14, -.38), (.5, .42)], .34)
BANG = union(poly((-.2, .66), (.2, .66), (.13, -.14), (-.13, -.14), r=.05), ell(0, -.46, .19))
RIGHT = arrow([(-.62, 0), (.06, 0)], .36, 1.02, .58)
LEFT, UP, DOWN = rotated(RIGHT, 180), rotated(RIGHT, 90), rotated(RIGHT, -90)
BACK = moved(HOOK, 0, .02, 1.1)


def draw(c, what, x=0, y=0, s=1.0, z=0.0):
    """An emoji, or any drawing function, as part of an icon."""
    keep, c.depth = c.depth, c.depth + z
    with c.at(x, y, s):
        (REGISTRY[key(what)] if isinstance(what, str) else what)(c)
    c.depth = keep


def shut_folder(c):
    """Folders of the desktop face the viewer like the pages beside them; the emoji is turned."""
    folder(c, False, (8, 0, 0))


def open_folder(c):
    folder(c, True, (8, 0, 0))


def base(c, what, s=.9):
    """The main object, moved up and left to make room for a badge."""
    draw(c, what, -.09, .08, s)


def badge(c, mark, color="blue", x=.54, y=-.54, r=.42, z=.8):
    """Round button with a white mark."""
    m = Model(c, x, y, z, (-5, 8, 0), r)
    m.slab(ell(0, 0, 1), .3, "white", bevel=.08)
    m.slab(ell(0, 0, .86), .3, paint(color), z=.08, bevel=.08)
    m.slab(moved(mark, 0, 0, .92), .16, white_on(color), z=.27, bevel=.05)


def clock(c, x=.54, y=-.54, r=.42, z=.8, rim="red"):
    m = Model(c, x, y, z, (-5, 8, 0), r)
    m.slab(ell(0, 0, 1), .3, rim, bevel=.08)
    m.slab(ell(0, 0, .8), .3, "white", z=.06, bevel=.05)
    m.slab(stroke([(0, .52), (0, 0), (.36, -.2)], .17), .08, T(INK), z=.24, bevel=.03)


def arrow_out(c, g, color="blue", x=.5, y=-.5, s=.5, z=.8):
    """A free-standing arrow or sign."""
    Model(c, x, y, z, (-6, 10, 0), s).slab(g, .34, paint(color), bevel=.09)


def page(c, marks=None, curl="tr", amount=.55):
    """Sheet of paper, upright and seen from the front so that rows of files line up; marks are (outline, "#hex") on a 1.36 x 1.8 page centred on the origin."""
    m = Gear(c, 0, 0, 0, (0, 0, 0), 1)
    sheet(m, 1.36, 1.8, lines_of_print(1.36, 1.8, 8, .3, .13, weight=.06, title="#5F92E0") if marks is None else marks, curl=curl, amount=amount)
    return m


def window(c, marks=(), body="#FFFFFF", bar="#4A86E8", tilt=(0, 0, 0)):
    """Application window; marks lie on its content, which spans (-.8, -.66) .. (.8, .4)."""
    m = Gear(c, 0, 0, 0, tilt, 1)
    m.slab(rbox(-.92, -.78, .92, .78, .1), .16, "lavender", bevel=.05)
    ob = m.slab(rbox(-.84, -.7, .84, .7, .05), .05, "white", z=.08, bevel=.015)
    m.print(ob, [(rbox(-.84, -.7, .84, .7, .05), body), (rbox(-.84, .44, .84, .7, .001), bar),
                 (union(rbox(-.72, .53, -.1, .61, .03)), "#FFFFFF"), (rbox(.56, .5, .72, .64, .03), "#EC4632"), (rbox(.34, .5, .5, .64, .03), "#DCE6FA"), *marks],
            (-.84, -.7, .84, .7))
    return m


def monitor(c, marks=None, body="blue"):
    """Flat screen on a foot; marks lie on the picture, (-.74, -.46) .. (.74, .46)."""
    m = Gear(c, 0, 0, 0, (8, -16, 0), 1)
    m.box(0, -.62, -.06, .3, .4, .12, "lavender", .03)
    m.box(0, -.83, .04, .96, .1, .56, "lavender", .04)
    m.box(0, .2, 0, 1.84, 1.28, .16, "lavender", .07)
    ob = m.slab(rbox(-.78, -.5, .78, .5, .04), .04, body, loc=(0, .22, .08), bevel=.012)
    m.print(ob, screen_picture(.78, .5) if marks is None else marks, (-.78, -.5, .78, .5))
    return m


def folded(m, w, h, mat="paper"):
    """A closed envelope of one piece of paper: the flaps begin flush at the edges they are folded over, and rise towards their tips."""
    from emojikit import sculpt
    d, lift = .1, .055
    body = sculpt.slab(rbox(-w/2, -h/2, w/2, h/2, .035), d, .03)

    def flap(y0, tip, rise, base):
        """From the edge at y0 to the tip; base: how far it lies above the body at the edge."""
        k = np.sign(tip-y0)
        g = poly((-w/2, y0), (w/2, y0), (w*.07, tip), (-w*.07, tip), r=.035)
        f, thick = sculpt.slab(g, .07, .02), .07

        def at(P):
            Q = P.copy()
            Q[..., 2] = P[..., 2] - (d/2-thick/2+base) - rise*(P[..., 1]-y0)*k/abs(tip-y0)
            return f(Q)
        return at
    low, top = flap(-h/2, .06*h, .032, 0), flap(h/2, -.13*h, lift, 0)
    solid = lambda P: np.minimum(np.minimum(body(P), low(P)), top(P))
    v, f, n = sculpt.mesh(solid, (-w/2-.03, -h/2-.03, -d/2-.03), (w/2+.03, h/2+.03, d/2+lift+.04), (.012, .012, .008))
    me = bpy.data.meshes.new("envelope")
    me.from_pydata(v.tolist(), [], f.tolist())
    me.shade_smooth()
    me.normals_split_custom_set_from_vertices(n)
    return m._link(me, mat)


def mail(c, seal=None):
    m = Gear(c, 0, 0, 0, (-6, -16, -5), .96)
    folded(m, 1.84, 1.24)
    if seal:
        m.slab(heart(0, -.09, .19), .1, seal, z=.13, bevel=.045)
    return m


def open_mail(c):
    """Opened envelope with its letter showing."""
    m = Gear(c, 0, -.12, 0, (4, -16, -4), .93)
    m.slab(poly((-.9, .28), (.9, .28), (.1, .98), (-.1, .98), r=.05), .05, "paper", z=-.16, bevel=.02)
    ob = m.slab(rbox(-.72, -.4, .72, .74, .03), .04, "white", z=-.06, bevel=.01)
    m.print(ob, [(rbox(-.56, .5, .0, .6, .03), "#5F92E0"), *stripes(-.56, .36, .56, 3, .15, .06, color="#98A4C6")])
    m.slab(poly((-.92, .32), (0, -.22), (.92, .32), (.92, -.8), (-.92, -.8), r=.04), .1, "paper", z=.06, bevel=.03)
    for k in (-1, 1):
        m.tube([(k*.88, -.74, .115), (k*.14, -.16, .115)], .012, "steel")
    return m


def drive(c, y=0.0, mat="steel", slot=False):
    """Disk drive lying flat, front towards the viewer."""
    m = Gear(c, 0, y, 0, (30, -26, 0), .96)
    m.box(0, 0, 0, 1.6, .42, 1.24, mat, .07)
    m.box(0, -.02, .62, 1.4, .24, .04, "white", .02)
    if slot:
        m.box(0, .02, .645, 1.26, .05, .02, T(DARK), .008)
        m.box(.52, -.08, .645, .16, .05, .02, "blue", .008)
    else:
        for i in range(5):
            m.box(-.5+i*.13, -.02, .645, .05, .14, .02, T(DARK), .008)
        m.ball(.52, -.02, .64, .05, "green")
    return m


def into_tray(c, up):
    """An arrow going into a tray, or out of it."""
    tray(c)
    arrow_solid(Gear(c, 0, 0, .3, (0, -16, 0)), 0, .4, 0, 1.12, up, paint("blue"))
