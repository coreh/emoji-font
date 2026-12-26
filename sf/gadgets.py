"""Shared parts for home, devices and world: waves, heat, droplets, glass, outlooks, corner extras."""
from emojikit.places import bolt, bush, cloud, raindrop, small_flake, sunny, view        # noqa: F401
from emojikit.places import CHARCOAL, GRASS, PANE, SAND, SEA, STONE                       # noqa: F401
from emojikit.palette import shiny                                                       # noqa: F401

from .kit import *

TIMBER, TIMBERDARK, TIMBERLIGHT = T("#B8703C"), T("#7E4526"), T("#D9A05C")
CLEAR = T("#A6D8FA", "#5FA4DC", "#DDF2FF")                  # window glass
NIGHTBLUE = T("#27305E")
COPPER = T("#C97B4A")


def up(c, x=0, y=0, z=0, s=1.0, turn=-16, tilt=8, roll=0):
    """The usual pose of an upright thing."""
    return Gear(c, x, y, z, (tilt, turn, roll), s)


def bow_wave(m, x, y, r, a, span, w, mat, z=0):
    """Part of a ring around (x, y), centred on the direction a."""
    m.tube([(x+r*math.cos(t), y+r*math.sin(t), z) for t in np.radians(np.linspace(a-span, a+span, 24))], w, mat)


def side_waves(c, radii=(.8, .97), color="blue", span=33, w=.05, z=.1, sides=(0, 180), x=0, y=0):
    m = Model(c, x, y, z)
    for r in radii:
        for a in sides:
            bow_wave(m, 0, 0, r, a, span, w, paint(color))


def wiggle(x, y0, y1, amp=.08, turns=1.0, n=30):
    t = np.linspace(0, 1, n)
    return np.c_[x+amp*np.sin(t*2*math.pi*turns), y0+(y1-y0)*t]


def heat(c, xs=(-.5, 0, .5), y0=-.8, y1=.5, w=.17, color="orange", head=True, z=0, amp=.1):
    """Warm air rising."""
    for x in xs:
        p = wiggle(x, y0, y1, amp)
        g = arrow([*p, (x, y1+.02)], w, w*2.7, w*1.9) if head else stroke(p, w)
        Model(c, 0, 0, z, (-8, 12, 0)).slab(g, w*.9, paint(color), bevel=w*.3)


def rays(m, x, y, r0, r1, angles, w=.05, mat="orange", z=0):
    for a in np.radians(angles):
        m.tube([(x+r0*math.cos(a), y+r0*math.sin(a), z), (x+r1*math.cos(a), y+r1*math.sin(a), z)], w, mat)


def specks(m, x, y, r, angles, w=.055, mat="orange", z=0):
    for a in np.radians(angles):
        m.ball(x+r*math.cos(a), y+r*math.sin(a), z, w, mat)


def breeze(c, paths, w=.05, mat="water", z=.2):
    """Streams of air: 2D paths, thin at both ends."""
    m = Model(c, 0, 0, z)
    for p in paths:
        q = spline(p)
        t = np.linspace(0, 1, len(q))
        m.tube([(*a, 0) for a in q], list(w*(.45+.55*np.sin(math.pi*t)**.6)), mat)


def drops(c, spots, s=.14, z=.3, mat="water"):
    for x, y in spots:
        raindrop(c, x, y, z, s, 0, mat)


def three_dots(c, y=-.82, r=.12, gap=.42, color="blue"):
    m = Model(c, 0, y, .3)
    for x in (-gap, 0, gap):
        m.ball(x, 0, 0, r, paint(color))


def outdoors(w, h, x=0, y=0, horizon=.34):
    """Sky, a cloud and grass filling a w x h opening centred on (x, y)."""
    k = rbox(x-w/2, y-h/2, x+w/2, y+h/2, .001)
    g = y-h/2+h*horizon
    return [(k, "#8CCBF8"), (union(ell(x-.02*w, y+h*.26, w*.2, h*.06), ell(x+.12*w, y+h*.29, w*.14, h*.07)).intersection(k), "#FFFFFF"),
            (blob((x-w, g-.02), (x-w*.3, g+h*.05), (x+w*.2, g-h*.02), (x+w, g+h*.04), (x+w, y-h*2), (x-w, y-h*2)).intersection(k), "#6CC05C")]


def view_out(m, w, h, x=0, y=0, z=-.06, horizon=.34):
    ob = m.slab(rbox(-w/2, -h/2, w/2, h/2, .01), .03, "water", loc=(x, y, z), bevel=.005)
    m.print(ob, outdoors(w, h, 0, 0, horizon), (-w/2, -h/2, w/2, h/2))


def sash(m, w, h, nx=1, ny=1, x=0, y=0, z=0, rot=(0, 0, 0), frame="white", pane=CLEAR, b=.08, t=.09, bar=None):
    """Framed glass, nx by ny panes, centred on (x, y, z)."""
    bar = bar or b*.7
    pw, ph = (w-2*b-(nx-1)*bar)/nx, (h-2*b-(ny-1)*bar)/ny
    holes = [rbox(-w/2+b+i*(pw+bar), -h/2+b+j*(ph+bar), -w/2+b+i*(pw+bar)+pw, -h/2+b+j*(ph+bar)+ph, .008) for i in range(nx) for j in range(ny)]
    m.slab(rbox(-w/2, -h/2, w/2, h/2, .025).difference(union(*holes)), t, frame, loc=(x, y, z), rot=rot, bevel=.022)
    if pane:
        ob = m.slab(rbox(-w/2+b*.6, -h/2+b*.6, w/2-b*.6, h/2-b*.6, .005), t*.3, pane, loc=(x, y, z), rot=rot, bevel=.004)
        k = rbox(-w/2, -h/2, w/2, h/2, .001)
        m.print(ob, [(union(poly((-w*.6, -h*.3), (w*.1, h*.6), (-w*.16, h*.6), (-w*.6, .0)), poly((-w*.1, -h*.6), (w*.6, h*.3), (w*.6, h*.12), (w*.04, -h*.6))).intersection(k), "#D8F0FF")], (-w/2, -h/2, w/2, h/2))


def swing(hx, w, a):
    """Centre and rotation of a leaf of width w hinged at x = hx; w < 0 is hinged on the right. Positive a opens towards the viewer."""
    s = 1 if w > 0 else -1
    r = math.radians(a)
    return hx+w/2*math.cos(r), abs(w)/2*math.sin(r), (0, -s*a, 0)


def cooker_box(m, w, h, d, mat="white", y=0, r=.05):
    m.box(0, y, 0, w, h, d, mat, r)
    return d/2


def corner(c, what, x=.5, y=-.5, s=.46, z=.9):
    """A second, smaller thing in front."""
    draw(c, what, x, y, s, z)


def on_dark(c, what, s=.72, color="indigo"):
    """Inverse of a picture: on a dark round plate."""
    sign(c, [], color)
    seat(c, what, 0, 0, s, .24)
