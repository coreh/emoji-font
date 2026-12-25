"""What busts wear and hold: headwear, outfits, beards, glasses and props.

Clothes and hats take the Bust from people.bust() (use hat=True there under headwear). Props take a Canvas and a place,
so any other drawing can use them too. Nothing here draws hands; see people.hold.
"""
import numpy as np

from .palette import glass, tint
from .props import Model, sunglasses  # noqa: F401
from .sculpt import capsule3, ellipsoid, mesh, smax, smin
from .shapes import *

INKY = tint("#34364A", "#191A28", "#7A7E9C", "#0E0E18")            # black cloth: dark blue-grey, so folds still show
NAVY = tint("#3E4C82", "#1E2550", "#8494CC", "#161B3C")
STRAW = tint("#EDC25E", "#B07A22", "#FFEBA6", "#8A5A14")
LEATHER = tint("#A0663A", "#6A3A1C", "#D8A272", "#4C260E")
KHAKI = tint("#C8AE7C", "#8E7448", "#EEDDB4", "#665026")
SILVER = tint("#AEB8D0", "#69759A", "#F0F4FF", "#4C5678")
BIB = rbox(-2, -2, 2, 2)                                           # an outline that covers everything


# ---------------------------------------------------------------- hats

def badge(c, x, y, z, r, mat="gold"):
    keep, c.depth = c.depth, c.depth + z*c._scale
    c.puff(star(x, y, r, r*.48, soft=.01), mat, .8)
    c.depth = keep


def wings(m, x, y, z, s, mat="gold"):
    """Pilot's wings."""
    w = Model(m.c, x, y, z, (0, 0, 0), s)
    for k in (-1, 1):
        g = poly((0, .16), (.95, .34), (.8, .1), (.62, .04), (.5, -.1), (.3, -.14), (0, -.2), r=.03)
        w.slab(affinity.scale(g, k, 1, origin=(0, 0)), .18, mat, bevel=.06)
    w.ball(0, 0, .06, (.22, .26, .14), mat)


def police_cap(m, mat="indigo", mark="star"):
    m.lathe([(.47, .5), (.48, .6), (.63, .76), (.57, .84), (.02, .9)], mat, (0, 0, -.06), (10, 0, 0), smooth=60, bevel=.03)
    m.lathe([(.49, .49), (.495, .585)], "dark", (0, 0, -.06), (10, 0, 0))
    m.ball(0, .46, .36, (.36, .045, .2), "dark", (22, 0, 0))
    if mark == "star":
        badge(m.c, 0, .73, .62, .13)
    if mark == "wings":
        wings(m, 0, .74, .55, .24)
        m.tube([(.42*np.sin(t), .515, -.04 + .5*np.cos(t)) for t in np.linspace(-1.05, 1.05, 24)], .03, "gold")


def hard_hat(m, mat="sun"):
    m.ball(0, .46, -.06, (.54, .46, .53), mat)
    m.ball(0, .47, .1, (.57, .05, .56), mat, (8, 0, 0))
    for x in (-.17, 0, .17):
        m.tube([(x, .46+.44*np.cos(t), -.06+.53*np.sin(t)) for t in np.linspace(-.3, 1.25, 16)], .045, mat)


def mortarboard(m, mat=INKY, tassel="gold"):
    m.lathe([(.5, .4), (.515, .5), (.49, .72)], mat, (0, 0, -.05), (6, 0, 0))
    b = Model(m.c, 0, .75, -.02, (24, 0, 0))
    b.slab(poly((-.86, 0), (0, .6), (.86, 0), (0, -.6), r=.03), .07, mat, bevel=.03, rot=(-90, 0, 0))
    b.ball(0, .05, 0, (.07, .04, .07), tassel)
    p = [(0, .07, 0), (-.4, .06, .02), (-.74, .05, .05), (-.79, -.02, .1)]
    b.tube(p, .025, tassel)
    m.tube([(-.79, .7, .1), (-.79, .5, .12)], .025, tassel)
    m.ball(-.79, .47, .12, .055, tassel)
    m.lathe([(.05, .45), (.09, .25), (.01, .24)], tassel, (-.79, 0, .12))


def straw_hat(m, mat=STRAW, band="red"):
    a = np.linspace(0, 1, 14)
    m.lathe([(.47, .5), (.93, .44), (.95, .455), (.93, .475), (.47, .56), *[(.47 - .1*t**3 - .3*max(0, t-.8)*5, .56 + .4*np.sin(t*np.pi/2)) for t in a], (.01, .955)],
            mat, (0, 0, -.05), (13, 0, 0), bevel=0, smooth=70)
    m.lathe([(.485, .555), (.475, .65)], band, (0, 0, -.05), (13, 0, 0), bevel=.01)


def fedora(m, mat=INKY, band="red"):
    m.lathe([(.47, .5), (.82, .47), (.84, .49), (.82, .51), (.48, .55), (.46, .78), (.4, .92), (.28, .93), (.01, .86)],
            mat, (0, 0, -.05), (12, 0, 0), (1, 1, .9), bevel=.02, smooth=60)
    m.lathe([(.49, .545), (.482, .645)], band, (0, 0, -.05), (12, 0, 0), (1, 1, .9), bevel=.01)


def toque(m, mat="white"):
    """Chef's hat: a tall band under a full, softly pleated crown."""
    m.lathe([(.47, .42), (.49, .44), (.47, .72)], mat, (0, 0, -.05), (8, 0, 0))

    def field(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        a = np.arctan2(x, z+.05)
        d = ellipsoid(P, (0, .82, -.08), (.62, .24, .52))
        return d + .018*np.cos(a*11)*np.clip((np.hypot(x, z)-.15)/.3, 0, 1)
    _add(m, field, (-.72, .5, -.72), (.72, 1.12, .54), mat)


def beret(m, mat="red"):
    m.lathe([(.48, .47), (.49, .55)], mat, (0, 0, -.05), (10, 0, 6))

    def field(P):
        d = ellipsoid(P, (.1, .65, -.06), (.64, .2, .54))
        return smin(d, capsule3(P, (.06, .84, -.05), (.04, .95, -.05), .04, .035), .04)
    _add(m, field, (-.6, .4, -.7), (.85, 1.06, .56), mat)


def welding_mask(m, mat=INKY):
    """Flipped up over the forehead."""
    m.lathe([(.5, .4), (.52, .46), (.5, .56)], mat, (0, 0, -.05), (6, 0, 0))

    def field(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        d = ellipsoid(P, (0, .5, -.02), (.6, .48, .62))
        d = smax(d, .5 + .12*np.clip(1 - np.abs(x)/.6, 0, 1) - y - .3*np.clip(-z, 0, .3), .05)
        return d
    _add(m, field, (-.72, .3, -.75), (.72, 1.06, .72), mat)
    v = Model(m.c, 0, .76, .47, (-42, 0, 0))
    v.slab(rbox(-.3, -.13, .3, .13, .04), .1, SILVER, bevel=.04)
    v.slab(rbox(-.24, -.08, .24, .08, .02), .1, tint("#4FA08A"), z=.03, bevel=.02)
    for k in (-1, 1):
        m.ball(k*.53, .44, -.02, (.08, .11, .11), SILVER)


def fire_helmet(m, mat="red"):
    m.lathe([(.5, .47), (.74, .4), (.76, .42), (.74, .44), (.53, .54), (.52, .66), (.44, .84), (.26, .95), (.01, .98)],
            mat, (0, -.0, -.08), (12, 0, 0), (1, 1, 1.02), bevel=0, smooth=60)
    for t in (-50, -25, 25, 50):
        a = np.radians(t)
        m.tube([(np.sin(a)*(.02+.51*np.sin(u)), .5+.47*np.cos(u), -.06+np.cos(a)*.53*np.sin(u)) for u in np.linspace(0, 1.25, 12)], .03, mat)
    s = Model(m.c, 0, .73, .5, (-14, 0, 0))
    s.slab(poly((-.17, .2), (0, .27), (.17, .2), (.15, -.12), (0, -.2), (-.15, -.12), r=.03), .1, "gold", bevel=.04)
    s.slab(poly((-.1, .12), (0, .17), (.1, .12), (.09, -.07), (0, -.12), (-.09, -.07), r=.02), .08, "red", z=.04, bevel=.03)


def space_helmet(m):
    """Roomy white shell with a padded opening, a gold visor pushed up and a microphone."""
    C, R_, O, W = (0, .24, -.06), (.72, .72, .62), (0, .17), (.53, .5)
    lip = lambda P: (np.hypot((P[..., 0]-O[0])/W[0], (P[..., 1]-O[1])/W[1]) - 1)*W[0]

    def shell(P):
        return smax(ellipsoid(P, C, R_), -np.maximum(lip(P), -.12 - P[..., 2]), .03)
    _add(m, shell, (-.78, -.55, -.74), (.78, 1.02, .62), "white")
    m.slab(ell(*O, W[0]+.02, W[1]+.02), .04, INKY, z=-.1)

    def on(x, y, up=0.0):
        k = 1 - ((x-C[0])/R_[0])**2 - ((y-C[1])/R_[1])**2
        return x, y, C[2] + R_[2]*max(k, 0)**.5 + up
    ts = np.linspace(0, 2*np.pi, 60, endpoint=False)
    m.tube([on(O[0]+W[0]*np.cos(t), O[1]+W[1]*np.sin(t), -.01) for t in ts], .055, INKY, True)

    def visor(P):
        d = np.abs(ellipsoid(P, C, [r+.02 for r in R_])) - .025
        high = (np.hypot(P[..., 0]/.6, (P[..., 1]-.36)/.56) - 1)*.56
        return smax(smax(d, high, .03), np.maximum(.075 - lip(P), -P[..., 2]), .03)
    _add(m, visor, (-.75, .2, -.05), (.75, 1.04, .66), "gold", .014)
    for k in (-1, 1):
        m.lathe([(.01, 0), (.13, 0), (.13, .06), (.09, .09), (.01, .09)], "steel", (k*.68, .22, -.04), (0, 0, -k*90), bevel=.02)
    m.tube([(a, b, z) for a, b, z in spline([(-.47, .04, .26), (-.38, -.08, .4), (-.2, -.1, .47)], n=8)], .02, INKY)
    m.ball(-.17, -.1, .48, (.05, .04, .04), INKY)


def bearskin(m, mat=INKY):
    r = np.random.default_rng(3)
    n, gold = 420, np.pi*(3-5**.5)
    k = 1 - 1.55*(np.arange(n)+.5)/n
    q = np.sqrt(np.maximum(1-np.abs(k)**3, 0))
    pts = np.c_[q*np.cos(gold*np.arange(n))*.5, .73 + .4*k, q*np.sin(gold*np.arange(n))*.47 - .04] + r.normal(0, .012, (n, 3))
    from scipy.spatial import cKDTree
    tree = cKDTree(pts*(1, .45, 1))                                # lumps drawn out into locks

    def field(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        core = (np.abs(x/.5)**2 + np.abs((y-.73)/.4)**4 + np.abs((z+.04)/.47)**2)**.4 - 1
        d = smin(core*.4, tree.query((P*(1, .45, 1)).reshape(-1, 3))[0].reshape(x.shape) - .058, .03)
        return smax(d, .4 + .1*np.clip(z, -.2, .5) - y, .03)
    _add(m, field, (-.66, .28, -.64), (.66, 1.3, .58), mat)


def crown(m, kind="king"):
    """king: arched with a red cap; queen: tall points; plain: simple points."""
    n, top, r = {"king": (8, .2, .47), "queen": (7, .27, .45), "plain": (7, .2, .46)}[kind]
    y0 = .55

    def field(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]+.04
        a = np.arctan2(x, z)
        R_ = np.hypot(x, z) - (r + .22*(y-y0))
        wave = np.abs(((a*n/(2*np.pi)) % 1) - .5)*2                    # 1 at the points
        wave = 1 - wave if n % 2 == 0 else wave
        rise = y0 + .13 + top*np.clip(1-wave, 0, 1)**1.3
        d = np.maximum(np.abs(R_) - .035, (y - rise)*.55)
        return smax(smax(d, y0-.03 - y, .01), np.abs(R_)-.035, .02)
    _add(m, field, (-.68, .45, -.72), (.68, 1.02, .66), "gold", .014)
    for i in range(n):
        a = 2*np.pi*(i + (.5 if n % 2 else 0))/n + (np.pi/n if n % 2 else 0)
        a = 2*np.pi*i/n
        R_, y = r + .22*(top+.13), y0 + .13 + top
        m.ball(R_*np.sin(a), y+.02, -.04 + R_*np.cos(a), .052, "gold" if kind != "plain" else "gold")
    gems = {"king": ("red", "blue", "red"), "queen": ("pink", "red", "pink"), "plain": ("purple", "water", "purple")}[kind]
    for a, g in zip((-.8, 0, .8), gems):
        R_ = r + .05
        m.ball(R_*np.sin(a), y0+.055, -.04 + R_*np.cos(a), (.06, .06, .05), g, (0, np.degrees(a), 0))
    if kind == "king":
        m.ball(0, .66, -.04, (.44, .28, .42), "red")


def tiara(m, mat="gold", gem="red"):
    """Thin band with a peak over the forehead, for elves and brides."""
    ts = np.linspace(-1.5, 1.5, 41)
    m.tube([(.475*np.sin(t), .44 + .02*np.cos(t) - .055*np.exp(-(t/.2)**2), .02 + .46*np.cos(t)) for t in ts], .026, mat)
    m.ball(0, .385, .5, (.055, .07, .04), gem)


def turban(m, mat="white"):
    """A plain dastar: neat layers of cloth that meet in a V over the forehead."""
    def field(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        d = ellipsoid(P, (0, .56, -.05), (.57, .42, .54))
        d = smax(d, .37 + .3*np.abs(x)**1.5 - .25*np.clip(-z, -.4, .4)*1 - .06 - y, .05)
        # Two families of bands meeting in a V above the brow, each lapping over the next.
        u = y - .5 + .62*np.abs(x) - .1*np.exp(-(x/.12)**2)
        k = (u*5.4) % 1
        return d - .035*np.where(k < .85, k/.85, (1-k)/.15)
    _add(m, field, (-.7, .15, -.7), (.7, 1.06, .62), mat, .015)


def skullcap(m, mat=INKY, brim=NAVY, knob="red"):
    """Gua pi mao: melon-seamed cap with a turned-up brim and a knob."""
    def field(P):
        x, z = P[..., 0], P[..., 2]
        a = np.arctan2(x, z+.05)
        d = ellipsoid(P, (0, .5, -.05), (.52, .43, .51))
        return smax(d + .02*np.exp(-((((a/(2*np.pi)*6+.5) % 1)-.5)/.05)**2), .4 - P[..., 1], .02)
    _add(m, field, (-.62, .3, -.65), (.62, 1.0, .55), mat, .015)
    m.lathe([(.5, .38), (.545, .4), (.555, .56), (.53, .58)], brim, (0, 0, -.05), (6, 0, 0), bevel=.02)
    m.ball(0, .95, -.05, (.075, .06, .075), knob)


def santa_hat(m, mat="red", fur="white"):
    from .people import _chain

    def field(P):
        d = ellipsoid(P, (0, .5, -.06), (.52, .42, .5))
        d = smin(d, _chain(P, [(-.02, .7, -.05), (.3, .8, .02), (.58, .62, .1), (.68, .34, .16)], (.3, .22, .14, .07)), .08)
        return smax(d, .42 - P[..., 1] - .4*np.clip(P[..., 0]-.5, 0, 1)*4, .03)
    _add(m, field, (-.62, .12, -.65), (.86, 1.1, .5), mat)
    m.ring(0, .48, -.04, .47, .12, fur, (10, 0, 0))
    m.ball(.7, .22, .2, .15, fur)


def wizard_hat(m, mat=NAVY, band="gold"):
    from .people import _chain
    m.lathe([(.44, .5), (.88, .43), (.9, .45), (.88, .47), (.5, .55), (.47, .6)], mat, (0, 0, -.05), (13, 0, 0), bevel=0, smooth=60)

    def field(P):
        d = _chain(P, [(0, .52, -.05), (0, .7, -.05), (.05, .86, -.05), (.17, .97, -.03), (.3, .94, 0)], (.48, .3, .19, .1, .02), 10)
        return smax(d, .5 - P[..., 1], .02)
    _add(m, field, (-.6, .4, -.65), (.6, 1.12, .5), mat)
    m.lathe([(.49, .53), (.455, .65)], band, (0, 0, -.05), (13, 0, 0), bevel=.01)


def headscarf(m, mat="purple"):
    """Hijab: smooth over the head, close around the face, gathered in folds over the chest."""
    def field(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        d = ellipsoid(P, (0, .27, -.04), (.52, .56, .5))
        d = smin(d, ellipsoid(P, (0, -.28, .0), (.5, .3, .42)), .18)
        fold = np.sin((y*1.0 + .55*x)*34)*.5 + .5
        d = d - .016*fold*np.clip((-.12-y)/.1, 0, 1)
        face = np.hypot(x/.335, (y-.2)/.385) - 1
        return smax(d, -np.maximum(face*.33, .05-z), .05)
    _add(m, field, (-.62, -.68, -.65), (.62, .92, .55), mat, .016)


def hood(m, mat=INKY):
    """Ninja hood with a slit for the eyes."""
    def field(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        d = ellipsoid(P, (0, .25, -.02), (.5, .54, .49))
        d = smin(d, ellipsoid(P, (0, -.3, -.02), (.36, .18, .3)), .12)
        slit = np.maximum(np.abs((y - .27 + .12*x*x)/.125)**3 + np.abs(x/.37)**4, 0)**.3 - 1
        return smax(d, -np.maximum(slit*.12, .05-z), .03)
    _add(m, field, (-.62, -.55, -.62), (.62, .9, .56), mat, .015)
    


def towel_turban(m, mat="white"):
    def field(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        d = ellipsoid(P, (0, .54, -.05), (.53, .36, .5))
        d = smin(d, ellipsoid(P, (.06, .84, .0), (.34, .22, .3)), .12)
        d = d - .018*(np.sin((x*.9 + y*.5)*30 + 6*y)*.5+.5)
        return smax(d, .4 + .1*np.clip(-z, -.3, .3) + .25*np.abs(x)**2 - .04 - y, .05)
    _add(m, field, (-.66, .2, -.66), (.66, 1.14, .55), mat, .016)


def veil(m, mat="white", band="white", flowers=True):
    """Bridal veil falling behind the shoulders from a band of flowers."""
    from .people import _curtain

    def field(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        d = ellipsoid(P, (0, .3, -.12), (.6, .62, .52))
        w = np.interp(y, [-.95, -.2, .4], [.84, .7, .6])
        c = np.sqrt((x/w)**2 + ((z+.12)/.5)**2)*.5 - .5
        a = np.arctan2(x, z+.12)
        c = smax(smax(c + .02*np.sin(a*22)*np.clip((.5-y)/.5, 0, 1), y - .35, .1), -.93 - y, .02)
        d = smin(d, c, .08)
        inner = smax(np.abs(x) - np.interp(y, [-.95, -.2, .45], [.62, .5, .47]), y - .52, .1)
        return smax(d, -smax(inner, -.12 - z, .02), .03)
    _add(m, field, (-.95, -1.0, -.72), (.95, 1.0, .5), mat, .018)
    if flowers:
        for i, t in enumerate(np.linspace(-1.15, 1.15, 9)):
            x, z = .5*np.sin(t), -.06 + .5*np.cos(t)
            m.ball(x, .56 + .06*np.cos(t), z, .075, "white" if i % 2 else "pink")


def _add(m, field, lo, hi, mat, step=.018):
    from .people import _sculpt
    return _sculpt(m.c, "wear", field, lo, hi, mat, step)


# ---------------------------------------------------------------- on the face

def beard(m, mat, long=False, moustache=True):
    """Full beard along the jaw. long: down over the chest; long="full": a broad one, for a head without a chest."""
    def field(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        d = ellipsoid(P, (0, .2, .01), (.475, .5, .47))
        if long == "full":
            d = smin(d, ellipsoid(P, (0, -.17, .12), (.43, .36, .34)), .1)
        elif long:
            d = smin(d, ellipsoid(P, (0, -.35, .27), (.29, .42, .2)), .14)
        top = -.02 + .3*np.clip((np.abs(x)-.2)/.25, 0, 1)**1.6 - .05*np.exp(-(x/.12)**2)
        d = smax(d, y - top, .06)
        return smax(d, .02 - z - .12*np.clip((np.abs(x)-.3)/.15, 0, 1), .05)
    _add(m, field, (-.58, -.9 if long else -.42, -.2), (.58, .36, .58), mat)
    if moustache:
        moustache_on(m, mat, .02)


def moustache_on(m, mat, y=.0, w=.2, bushy=1.0):
    from .people import _chain
    z = .46

    def field(P):
        d = 9
        for k in (-1, 1):
            d = np.minimum(d, _chain(P, [(k*.03, y+.02, z), (k*w*.55, y+.02, z-.01), (k*w, y-.05, z-.06), (k*w*1.25, y-.04, z-.1)], tuple(bushy*r for r in (.055, .065, .045, .012))))
        return d
    _add(m, field, (-w*1.25-.08, y-.17, z-.22), (w*1.25+.08, y+.14, z+.14), mat, .012)


def glasses(m, mat=INKY, y=.2, r=.15, thick=.024, round_=True):
    for k in (-1, 1):
        x, z = k*.19, .44
        g = ell(0, 0, r) if round_ else rbox(-r*1.1, -r*.82, r*1.1, r*.82, .06)
        p = np.array(g.exterior.coords)[:-1]
        fr = Model(m.c, x, y, z, (-4, k*20, 0))
        fr.tube([(a, b, 0) for a, b in p], thick, mat, True)
        m.tube([(k*.34, y+.03, .38), (k*.44, y+.05, .2), (k*.455, y+.04, .06)], thick, mat)
    m.tube([(-.05, y+.02, .475), (0, y+.045, .485), (.05, y+.02, .475)], thick, mat)


def goggles(m, frame=INKY, lens=None, y=.22):
    """Safety goggles: one wide lens and a strap."""
    m.mask(blob((-.36, y+.12), (0, y+.15), (.36, y+.12), (.39, y-.02), (.26, y-.13), (.08, y-.1), (0, y-.05), (-.08, y-.1), (-.26, y-.13), (-.39, y-.02)),
           frame, .055)
    m.mask(blob((-.32, y+.085), (0, y+.11), (.32, y+.085), (.345, y-.01), (.24, y-.09), (.09, y-.06), (0, y-.01), (-.09, y-.06), (-.24, y-.09), (-.345, y-.01)),
           lens or tint("#BFE6F6", "#6FB2D8", "#F2FCFF"), .075, edge=.02)
    m.mask(union(rbox(-.6, y-.03, -.36, y+.05, .01), rbox(.36, y-.03, .6, y+.05, .01)), frame, .02, grow=(.05, .05, .05))


def eye_mask(m, mat="red", pointy=False, y=.24):
    """Superhero domino mask with blank white eyes."""
    if pointy:
        g = blob((0, y+.06), (.2, y+.13), (.47, y+.24), (.38, y-.02), (.2, y-.13), (0, y-.05), (-.2, y-.13), (-.38, y-.02), (-.47, y+.24), (-.2, y+.13))
    else:
        g = blob((0, y+.08), (.2, y+.14), (.4, y+.1), (.4, y-.06), (.2, y-.14), (0, y-.05), (-.2, y-.14), (-.4, y-.06), (-.4, y+.1), (-.2, y+.14))
    m.mask(g, mat, .035)
    for k in (-1, 1):
        e = blob((k*.08, y-.01), (k*.18, y+.05), (k*.3, y+.07), (k*.26, y-.05), (k*.15, y-.06))
        m.mask(e, "white", .05, edge=.02)


def fangs(m, y=.0, ink=None):
    """A thin smile with two pointed teeth."""
    c = m.c
    from .palette import MOUTH
    t = np.linspace(-1, 1, 24)
    for k in (-1, 1):
        tooth = poly((k*.055, y-.08), (k*.155, y-.05), (k*.1, y-.21), r=.008)
        c.flat(tooth.buffer(.016), ink or MOUTH)
        c.flat(tooth, "#FFFFFF")
    c.line(np.c_[.23*t, y - .09*(1-t*t)], ink or MOUTH, .04)


# ---------------------------------------------------------------- on the torso

def vee(w=.2, y=-.62, y0=0.):
    return poly((-w, y0), (w, y0), (0, y))


def collar_points(m, mat, spread=.27, drop=-.47, t=.05):
    """Two shirt collar tips."""
    for k in (-1, 1):
        m.wear(poly((k*.0, -.36), (k*.1, -.2), (k*spread, -.26), (k*spread*.95, drop+.06), (k*spread*.55, drop), r=.012), mat, t)


def coat(m, mat="white", w=.2, y=-.8, t=.035, lapel=None, buttons=None, back=True):
    """Open jacket: a deep V, lapels, a seam below. buttons: material or None."""
    v = union(vee(w, y), stroke([(0, y+.05), (0, -1.2)], .012))
    m.wear(BIB.difference(v), mat, t, back=back)
    for k in (-1, 1):
        a = lambda f, out=0: (k*(w*(1-f) + out), y*f)
        g = poly(a(.36), a(.36, .13), a(.62, .2), a(.66, .12), a(.72, .16), a(.98, .015), a(1), r=.008)
        m.wear(g, lapel or mat, t+.03)
    if buttons:
        for q in (y-.03,):
            m.stud(.05, q, .035, buttons, t)


def tie(m, mat="red", y0=-.36, y1=-.86, w=.085, t=.05):
    m.wear(poly((-.05, y0), (.05, y0), (.035, y0-.1), (w, y1+.08), (0, y1), (-w, y1+.08), (-.035, y0-.1), r=.008), mat, t)
    m.wear(poly((-.07, y0+.03), (.07, y0+.03), (.045, y0-.09), (-.045, y0-.09), r=.012), mat, t+.03)


def bow_tie(m, mat=INKY, y=-.39):
    z = m.chest(0, y) + .08
    for k in (-1, 1):
        m.slab(affinity.scale(poly((0, .03), (.17, .1), (.17, -.1), (0, -.03), r=.02), k, 1, origin=(0, 0)), .1, mat, loc=(0, y, z), rot=(0, k*12, 0), bevel=.04)
    m.ball(0, y, z+.03, (.05, .055, .05), mat)


def stethoscope(m, mat=INKY, bell="steel"):
    m.cord([(-.17, -.33), (-.23, -.5), (-.21, -.66), (-.13, -.74)], .032, mat, 1.4)
    m.cord([(.17, -.33), (.25, -.5), (.27, -.62), (.27, -.7)], .032, mat, 1.4)
    z = m.chest(.27, -.72) + .07
    m.lathe([(.1, 0), (.1, .05), (.07, .07), (.01, .07)], bell, (.27, -.73, z), (90, 0, 0), bevel=.015)
    z = m.chest(-.13, -.74) + .06
    m.tube([(-.24, -.86, z), (-.21, -.76, z+.02), (-.12, -.74, z+.02), (-.05, -.78, z+.02), (-.05, -.87, z)], .026, bell)


def overalls(m, mat="blue", button="gold"):
    m.wear(poly((-.27, -.52), (.27, -.52), (.4, -.74), (1, -.78), (1, -1.2), (-1, -1.2), (-1, -.78), (-.4, -.74), r=.02), mat, .035, back=True)
    m.wear(rbox(-.15, -.76, .15, -.6, .03), mat, .055)
    for k in (-1, 1):
        m.wear(stroke([(k*.3, -.2), (k*.29, -.4), (k*.24, -.6)], .1), mat, .05, back=True)
        m.stud(k*.235, -.565, .042, button, .06)


def vest(m, mat="orange", stripe="sun", w=.17, y=-.75):
    """High-visibility waistcoat."""
    side = union(poly((.62, -.1), (1.2, -.1), (1.2, -1.3), (.66, -1.3)))
    g = BIB.difference(union(vee(w, y), stroke([(0, y+.05), (0, -1.2)], .014), side, affinity.scale(side, -1, 1, origin=(0, 0))))
    m.wear(g, mat, .035)
    for k in (-1, 1):
        m.wear(stroke([(k*.37, 0), (k*.38, -.5), (k*.38, -1.2)], .1), stripe, .05)


def epaulettes(m, mat="gold"):
    for k in (-1, 1):
        x, y = k*.6, -.46
        m.ball(x, y, .02, (.17, .07, .17), mat, (0, 0, -k*24))
        for i in range(5):
            a = np.radians(-60 + 30*i)
            px, pz = x + k*.03 + .15*np.sin(a)*1, .02 + .16*np.cos(a)
            m.tube([(px, y-.03 - k*(px-x)*.4, pz), (px+k*.02, y-.12 - k*(px-x)*.4, pz+.02)], .032, mat)


def cape(m, mat="red", clasp="gold", inner=None):
    """Falls behind the shoulders and closes at the throat."""
    front = poly((-.24, -.2), (.24, -.2), (.5, -.62), (.62, -1.3), (-.62, -1.3), (-.5, -.62), r=.03)
    m.wear(BIB.difference(front), mat, .06, back=True)
    m.ring(0, -.32, -.02, .2, .06, mat, (14, 0, 0))
    if clasp:
        for k in (-1, 1):
            m.stud(k*.25, -.42, .055, clasp, .07)


def high_collar(m, out=INKY, lining="red", s=1.0):
    """Dracula's stand-up collar flaring behind the head."""
    outer = blob((.1, -.5), (.62, -.42), (.8, -.06), (.96, .5), (.78, .42), (.5, .2), (.3, -.05))
    for k in (-1, 1):
        for g, mat, z, d in ((outer, out, -.2, .1), (outer.buffer(-.055), lining, -.14, .07)):
            g = affinity.scale(g, k*s, s, origin=(0, -.4))
            m.slab(g, d, mat, z=z, bevel=.03)


def sash(m, mat="red", w=.14):
    m.wear(stroke([(.52, -.2), (-.4, -1.1)], w), mat, .045)


# ---------------------------------------------------------------- held things: (c, x, y, z, rot, s), standing on their grip

def wrench(c, x, y, z=0, rot=(0, 0, 0), s=1.0, mat="steel"):
    m = Model(c, x, y, z, rot, s)
    head = ell(0, .78, .27).difference(affinity.rotate(rbox(-.11, .74, .11, 1.3, .03), -18, origin=(0, .78)))
    ring = ell(0, -.42, .19).difference(ell(0, -.42, .095))
    m.slab(union(head, poly((-.1, .62), (.1, .62), (.085, -.3), (-.085, -.3)), ring).buffer(-.02).buffer(.02), .15, mat, bevel=.05)


def spoon(c, x, y, z=0, rot=(0, 0, 0), s=1.0, mat="crust"):
    m = Model(c, x, y, z, rot, s)
    m.tube([(0, -.4, 0), (0, .5, 0)], [.055, .045], mat)
    m.ball(0, .72, 0, (.2, .28, .07), mat)
    m.ball(0, .73, .06, (.13, .2, .05), tint("#B87430"))


def pan(c, x, y, z=0, rot=(0, 0, 0), s=1.0):
    m = Model(c, x, y, z, rot, s)
    m.lathe([(.36, 0), (.44, .1), (.42, .1), (.34, .03), (.01, .03)], INKY, (0, .7, 0), (70, 0, 0))
    m.tube([(0, .28, 0), (0, -.45, 0)], .06, LEATHER)


def gavel(c, x, y, z=0, rot=(0, 0, 0), s=1.0, mat=LEATHER, band="gold"):
    m = Model(c, x, y, z, rot, s)
    m.tube([(0, -.4, 0), (0, .6, 0)], [.065, .05], mat)
    m.lathe([(.2, -.36), (.24, -.34), (.24, -.2), (.19, -.17), (.19, .17), (.24, .2), (.24, .34), (.2, .36)], mat, (0, .66, 0), (0, 0, 90), bevel=.02)
    for k in (-1, 1):
        m.ring(k*.2, .66, 0, .205, .03, band, (0, 0, 90))


def torch(c, x, y, z=0, rot=(0, 0, 0), s=1.0):
    """Welding torch with a blue flame."""
    m = Model(c, x, y, z, rot, s)
    m.tube([(0, -.55, 0), (0, .2, 0)], .085, tint("#D9A441"))
    m.tube([(0, .2, 0), (.02, .42, 0), (.12, .58, 0), (.3, .68, 0)], .05, "steel")
    m.lathe([(.05, 0), (.13, .1), (.1, .26), (.01, .52)], "water", (.32, .69, 0), (0, 0, -62), bevel=0, smooth=180)
    m.lathe([(.03, 0), (.07, .08), (.01, .26)], "white", (.32, .69, .09), (0, 0, -62), bevel=0, smooth=180)


def flask(c, x, y, z=0, rot=(0, 0, 0), s=1.0, liquid="green", steam=True):
    m = Model(c, x, y, z, rot, s)
    m.lathe([(.36, -.5), (.4, -.46), (.33, -.2), (.02, -.19)], liquid if liquid != "green" else tint("#4FD04A"), bevel=.02)
    m.lathe([(.38, -.54), (.44, -.48), (.13, .22), (.12, .5), (.16, .54), (.12, .56), (.09, .5), (.1, .2), (.38, -.44)], glass("#CFE6FF", .12), bevel=.01)
    for bx, by, r in ((-.08, -.12, .055), (.07, .02, .04), (.0, .14, .03)):
        m.ball(bx, by, .06, r, tint("#8CF07E"))
    if steam:
        for bx, by, r in ((0, .68, .1), (.09, .82, .13), (-.06, .94, .1)):
            m.ball(bx, by, 0, r, "white")


def test_tube(c, x, y, z=0, rot=(0, 0, 0), s=1.0, liquid="green"):
    m = Model(c, x, y, z, rot, s)
    m.lathe([(.01, -.5), (.09, -.46), (.12, -.38), (.12, .05), (.01, .06)], liquid, bevel=0)
    m.lathe([(.01, -.54), (.11, -.5), (.15, -.38), (.15, .42), (.19, .45), (.15, .47)], glass("#CFE6FF", .12), bevel=0)


def microphone(c, x, y, z=0, rot=(0, 0, 0), s=1.0):
    m = Model(c, x, y, z, rot, s)
    m.lathe([(.07, -.6), (.075, -.56), (.13, .3), (.14, .34), (.01, .35)], INKY)
    m.ring(0, .36, 0, .16, .045, SILVER)
    m.ball(0, .54, 0, .23, SILVER)
    for t in (0, 60, 120):
        m.ring(0, .54, 0, .228, .016, INKY, (90, t, 0))


def palette_board(c, x, y, z=0, rot=(0, 0, 0), s=1.0):
    m = Model(c, x, y, z, rot, s)
    g = blob((-.5, .1), (-.36, .4), (.02, .48), (.42, .34), (.54, .02), (.4, -.3), (.18, -.26), (.1, -.42), (-.12, -.5), (-.42, -.3)).difference(ell(-.02, -.24, .09))
    m.slab(g, .1, "crust", bevel=.04)
    for px, py, k in ((-.32, .1, "red"), (-.14, .3, "sun"), (.14, .33, "green"), (.36, .14, "blue"), (.33, -.12, "purple"), (-.3, -.16, "white")):
        m.ball(px, py, .06, (.1, .1, .055), k)


def paintbrush(c, x, y, z=0, rot=(0, 0, 0), s=1.0, paint="blue"):
    m = Model(c, x, y, z, rot, s)
    m.tube([(0, -.55, 0), (0, .3, 0)], [.035, .06], "red")
    m.lathe([(.062, .28), (.085, .48)], "gold", bevel=.01)
    m.lathe([(.085, .47), (.13, .6), (.08, .76), (.01, .92)], paint, bevel=0, smooth=180)


def axe(c, x, y, z=0, rot=(0, 0, 0), s=1.0):
    m = Model(c, x, y, z, rot, s)
    m.tube([(0, -.42, 0), (0, .85, 0)], .065, "crust")
    m.slab(poly((-.16, .76), (.12, .76), (.42, .9), (.46, .56), (.42, .2), (.12, .42), (-.16, .42), r=.03), .16, "red", bevel=.05)
    m.slab(poly((.36, .9), (.52, .94), (.58, .55), (.52, .14), (.36, .2), (.4, .55), r=.02), .1, "steel", bevel=.045)


def magnifier(c, x, y, z=0, rot=(0, 0, 0), s=1.0):
    m = Model(c, x, y, z, rot, s)
    m.lathe([(.05, -.75), (.085, -.7), (.075, -.15), (.05, -.1)], LEATHER, bevel=.02)
    m.lathe([(.06, -.14), (.06, 0)], "gold")
    m.ring(0, .38, 0, .37, .06, "gold", (90, 0, 0))
    m.lathe([(.36, -.02), (.2, .03), (.01, .04)], glass("#BFE0FF", .3), (0, .38, 0), (90, 0, 0), bevel=0, smooth=180)


def katana(c, x, y, z=0, rot=(0, 0, 0), s=1.0):
    """Sheathed, hilt upwards."""
    m = Model(c, x, y, z, rot, s)
    m.tube([(0, -1, 0), (0, .3, 0)], .07, INKY)
    m.lathe([(.16, .3), (.16, .36)], "gold", bevel=.02)
    m.tube([(0, .4, 0), (0, .86, 0)], .068, "red")
    for y in (.46, .58, .7, .82):
        m.ring(0, y, 0, .066, .018, INKY, (0, 0, 18))


def staff(c, x, y, z=0, rot=(0, 0, 0), s=1.0, gem="green"):
    """Gnarled wizard's staff holding a crystal."""
    m = Model(c, x, y, z, rot, s)
    m.tube([(0, -1, 0), (.02, -.3, 0), (-.02, .3, 0), (0, .55, 0)], [.07, .07, .075, .1], LEATHER)
    for k in (-1, 1):
        m.tube([(a, b, .02) for a, b in spline([(0, .5), (k*.19, .64), (k*.21, .84), (k*.1, .98)], n=6)], list(np.linspace(.08, .03, 19)), LEATHER)
    m.lathe([(.01, .56), (.14, .74), (.14, .92), (.01, 1.16)], tint("#38C772"), bevel=.012, n=6, smooth=1)


def trident(c, x, y, z=0, rot=(0, 0, 0), s=1.0, mat="gold"):
    m = Model(c, x, y, z, rot, s)
    m.tube([(0, -1, 0), (0, .95, 0)], .045, mat)
    m.tube([(a, b, 0) for a, b in spline([(-.27, .92), (-.3, .62), (-.17, .45), (0, .42), (.17, .45), (.3, .62), (.27, .92)], n=8)], .045, mat)
    for k, top in ((-.27, .9), (0, .95), (.27, .9)):
        m.lathe([(.1, 0), (.01, .22)], mat, (k, top, 0), bevel=.01)


def wand(c, x, y, z=0, rot=(0, 0, 0), s=1.0):
    m = Model(c, x, y, z, rot, s)
    m.tube([(0, -.5, 0), (0, .6, 0)], .035, "gold")
    m.slab(star(0, .78, .3, .14, soft=.03), .14, "sun", bevel=.05)


def scissors(c, x, y, z=0, rot=(0, 0, 0), s=1.0, spread=22):
    m = Model(c, x, y, z, rot, s)
    for k in (-1, 1):
        q = Model(c, x, y, z + k*.03*s, (rot[0], rot[1], rot[2]+k*spread), s)
        q.slab(poly((-k*.02, -.12), (k*.1, .1), (k*.03, .85), (-k*.05, .8), (-k*.07, .1), r=.015), .06, "steel", bevel=.02)
        q.tube([(k*.0, -.1, 0), (-k*.04, -.28, 0)], .05, "red")
        q.tube([(a, b, 0) for a, b in ell(-k*.1, -.48, .15, .2, k*12).exterior.coords[:-1]], .05, "red", True)
    m.ball(0, 0, .09, (.05, .05, .03), "gold")


def carrots(c, x, y, z=0, rot=(0, 0, 0), s=1.0):
    """A bunch, tips down."""
    for i, (a, dx) in enumerate(((-20, -.15), (20, .15), (0, 0))):
        q = Model(c, x + dx*s, y, z + (.14*s if i == 2 else 0), (rot[0], rot[1], rot[2]+a), s)
        q.lathe([(.01, -.72), (.07, -.6), (.17, -.08), (.15, .04), (.01, .1)], "orange", bevel=0, smooth=180)
        for y0 in (-.18, -.36):
            q.ring(0, y0, 0, np.interp(y0, [-.6, -.08], [.07, .17]), .014, "flame")
        for g in (-26, 0, 26):
            q.ball(-np.sin(np.radians(g))*.3, .36, -.02, (.1, .3, .08), "green", (0, 0, g))


def briefcase(c, x, y, z=0, rot=(0, 0, 0), s=1.0, mat=LEATHER):
    m = Model(c, x, y, z, rot, s)
    m.box(0, 0, 0, 1.1, .76, .3, mat, .07)
    m.box(0, .1, .02, 1.13, .06, .3, "gold", .02)
    m.tube([(a, b, 0) for a, b in spline([(-.2, .36), (-.2, .52), (.2, .52), (.2, .36)], n=6)], .05, mat)
    m.box(0, .06, .17, .16, .16, .05, "gold", .02)


def laptop(c, x=0, y=0, z=0, rot=(0, 0, 0), s=1.0, mark=True):
    """Seen from behind the lid."""
    m = Model(c, x, y, z, rot, s)
    m.slab(rbox(-.72, -.44, .72, .46, .08), .07, SILVER, bevel=.03, rot=(-6, 0, 0))
    m.box(0, -.46, -.02, 1.6, .07, .3, SILVER, .03)
    if mark:
        m.slab(heart(0, 0, .11), .05, "white", z=.05, bevel=.02)


def book(c, x, y, z=0, rot=(0, 0, 0), s=1.0, mat="red"):
    m = Model(c, x, y, z, rot, s)
    m.box(0, .015, 0, .94, .7, .18, "white", .02)
    for k in (-1, 1):
        m.box(0, 0, k*.1, 1, .78, .05, mat, .02)
    m.box(-.5, 0, 0, .06, .78, .24, mat, .025)
    m.box(.05, .12, .135, .5, .12, .02, "gold", .008)


def chalkboard(c, x=0, y=0, z=-.5, w=1.9, h=1.2):
    m = Model(c, x, y, z)
    m.box(0, 0, 0, w, h, .06, tint("#3E7F68", "#235446", "#7FB8A2"), .01)
    for k in (-1, 1):
        m.box(0, k*h/2, .02, w+.06, .09, .12, "crust", .03)
        m.box(k*w/2, 0, .02, .09, h+.06, .12, "crust", .03)
    return m


def bottle(c, x, y, z=0, rot=(0, 0, 0), s=1.0):
    m = Model(c, x, y, z, rot, s)
    m.lathe([(.18, -.5), (.2, -.46), (.2, .1), (.15, .2), (.01, .2)], "white", bevel=.03)
    m.lathe([(.19, .18), (.19, .3), (.12, .33), (.01, .33)], "blue", bevel=.02)
    m.lathe([(.11, .32), (.07, .4), (.05, .5), (.01, .54)], "tongue", bevel=.0, smooth=180)
