"""Animals. Bodies face left, faces look straight out."""
import math

import numpy as np

from emojikit.creatures import *
from emojikit.palette import INK, tint
from emojikit.parts import *
from emojikit.shapes import *
from . import emoji

PINK = tint("#F49AA8")
WHITE_FUR = "fur"
BLACK_FUR = tint("#33343F", "#14141C", "#6A6E86", "#0C0C12")
GREY = tint("#9AA2BC")
BROWN = tint("#8E5630")
GOLDEN, GOLDEN_EAR, GOLDEN_PALE = tint("#F7BC40"), tint("#CC7F22"), tint("#FFEDBB")


def black_nose(b, x=0, y=-.2, z=.8, r=(.13, .09, .08), mat="dark"):
    b.ball((x, y, z), r, mat)


@emoji("🐻")
def bear(c): _bear(c, BROWN, tint("#E4B47C"), tint("#C88A54"))

@emoji("🐻‍❄")
def polar_bear(c): _bear(c, "white", "white", tint("#8890AC"))

def _bear(c, coat, muzzle, inner):
    b, sh = Creature(c, (0, 0, 0)), Shape("x")
    sh.ell((0, 0, 0), (.8, .72, .6)).ell((.42, -.3, .1), (.44, .4, .42), k=.2, both=True)
    sh.ell((.6, .62, -.05), (.27, .27, .16), k=.06, both=True)
    sh.cut.ell((.6, .62, .16), (.15, .15, .12), k=.04, both=True)
    sh.ell((0, -.36, .5), (.32, .25, .28), k=.08)
    b.add(sh, coat, [(oval((0, -.36, .7), (.33, .26, .5)), muzzle), (spots([(-.6, .62, .05), (.6, .62, .05)], .16), inner)])
    black_nose(b, y=-.27, z=.76, r=(.14, .1, .08))
    b.done(fit=False, y=-.02)
    face_eyes(c, .34, .1, .8)
    mouth(c, 0, -.44, .1, .09)


# ---------------------------------------------------------------- dogs, cats and their like

VIEW = (8, 24, 0)


def _dog(b, coat, marks=(), floppy=None, **kw):
    q = Quadruped(**{**dict(length=.95, leg=.52, chest=.26, hip=.22, belly=.2, head=.2, neck=(-.14, .3), snout=(-.27, -.07)), **kw})
    if floppy:
        ear = Shape()
        ear.f = q.h
        ear.ell((.08, -.04, .19), (.075, .15, .04), (12, 0, -14), both=True)
        b.add(ear, floppy)
    else:
        q.ears((.04, .12, .11), .17, (.075, .02))
    return q


def _dog_face(b, q, eye=(-.11, .06, .14), r=.045):
    q.eye(b, eye, r)
    q.nosetip(b)


@emoji("🐕")
def dog(c):
    b = Creature(c, VIEW)
    cream = GOLDEN_PALE
    q = _dog(b, None, floppy=GOLDEN_EAR, lift=.12, snout=(-.25, -.06), snout_r=(.14, .11))
    q.tail([(0, 0, 0), (.14, .1, 0), (.24, .3, 0), (.12, .46, 0), (-.04, .38, 0), (0, .26, 0)], (.08, .08, .07, .05))
    b.add(q.sh, GOLDEN, [(oval((-.26, -.09, 0), (.2, .13, .2), frame=q.h), cream), (oval(q.front+(-.24, -.1, 0), (.13, .26, .16)), cream),
                                  (spots([q.back+(.17, .34, 0)], .13), cream), (below(.1), cream)])
    _dog_face(b, q)
    q.collar(b, "red", .5)
    b.done()


@emoji("🦮")
def guide_dog(c):
    b = Creature(c, VIEW)
    q = _dog(b, None, floppy=tint("#C98A3E"))
    q.tail([(0, 0, 0), (.14, .04, 0), (.3, -.08, 0), (.42, -.12, 0)], (.08, .07, .05, .03))
    b.add(q.sh, tint("#F2C878"))
    _dog_face(b, q)
    strap = tint("#7A4A2A")
    x = q.front[0]
    chest = lambda P: np.maximum(q.leg-.02 - P[..., 1], P[..., 0]-.3)
    b.wrap(q.sh, both(band(x+.1, x+.19), chest), strap, .025)
    b.wrap(q.sh, both(drawn(stroke([(x-.5, .72), (x+.15, .86)], .085)), below(1.02)), strap, .025)
    q.collar(b, "blue", .45)
    top = q.front[1]+.24
    b.tube([(x+.15, top-.1, .2), (x+.42, top+.42, .12), (x+.44, top+.44, 0)], .028, "steel", both=True)
    b.tube([(x+.43, top+.43, -.13), (x+.43, top+.43, .13)], .045, "dark")
    b.done()


@emoji("🐕‍🦺")
def service_dog(c):
    b = Creature(c, VIEW)
    q = _dog(b, None, floppy=tint("#3A2A28"))
    q.tail([(0, 0, 0), (.14, .1, 0), (.24, .3, 0), (.12, .46, 0), (-.02, .4, 0)], (.08, .08, .07, .05))
    tan = tint("#C07A3A")
    b.add(q.sh, tint("#54403C"), [(oval((-.24, -.13, 0), (.16, .1, .2), frame=q.h), tan), (below(.16), tan)])
    _dog_face(b, q)
    x = q.front[0]
    b.wrap(q.sh, both(band(x+.02, x+.42), above(q.leg+.04)), "red", .035,
           [(both(drawn(union(rbox(x+.12, .74, x+.32, .8, .01), rbox(x+.19, .67, x+.25, .87, .01))), above(0, 2)), "white")])
    q.collar(b, "red", .45)
    b.tube([(x-.04, 1.0, .02), (x+.3, 1.28, 0), (x+.8, 1.52, 0)], .026, "blue")
    b.done()


@emoji("🐩")
def poodle(c):
    b = Creature(c, VIEW)
    w, skin = "white", tint("#E8E4F0")
    q = Quadruped(length=.9, leg=.6, chest=.2, hip=.18, belly=.13, head=.16, neck=(-.08, .42), neck_r=(.14, .1), snout=(-.33, -.06), snout_r=(.08, .05),
                  leg_r=(.09, .05, .045), foot=(.08, .045), stance=(-.02, .1, .06, -.06))
    b.add(q.sh, skin)
    wool = Shape(k=.02)
    fluff(wool, q.front + (-.01, .06, 0), (.31, .32, .28), 60, .3)
    fluff(wool, q.head + (.05, .16, 0), (.18, .2, .19), 30, .36)
    fluff(wool, q.head + (.09, -.06, .17), (.09, .19, .08), 26, .5, both=True)
    fluff(wool, q.back + (.03, -.02, 0), (.22, .2, .21), 40, .33)
    tip = q.back + (.34, .52, 0)
    fluff(wool, tip, .16, 26, .4)
    for x, dx in ((q.front[0]+.03, (-.02, .1)), (q.back[0]+.02, (.06, -.06))):
        for s, d in zip((1, -1), dx):
            fluff(wool, (x+d, .19, s*.15), (.12, .1, .11), 24, .36)
    b.add(wool, w)
    b.tube([q.back + (.1, .1, 0), q.back+(.2, .24, 0), tip], .04, skin)
    q.eye(b, (-.12, .04, .1), .036)
    q.nosetip(b, r=(.04, .035, .045))
    b.done()


def _cat(c, coat, marks, eye):
    b = Creature(c, VIEW)
    q = Quadruped(length=.95, leg=.5, chest=.22, hip=.21, belly=.19, head=.23, neck=(-.14, .28), neck_r=(.17, .15), snout=(-.2, -.07), snout_r=(.13, .075),
                  leg_r=(.11, .07, .062), gap=.13, stance=(-.06, .1, .06, -.08), head_rot=(0, 22, 0))
    q.ears((.02, .13, .13), .17, (.09, .015), (0, 1, .3))
    q.tail([(0, 0, 0), (.16, .06, 0), (.27, .26, 0), (.24, .52, 0), (.32, .7, 0), (.44, .7, 0)], (.065, .065, .06, .05))
    b.add(q.sh, coat, marks(q))
    ear = Shape()
    ear.f = q.h
    ear.cap((-.045, .16, .16), (-.03, .27, .2), .04, .01, both=True)
    b.add(ear, PINK)
    q.eye(b, (-.17, .04, .1), .05, style=eye)
    q.nosetip(b, PINK, (.03, .028, .038), (-.265, -.03, 0))
    b.done()


@emoji("🐈")
def cat_body(c):
    cream, dark = tint("#FFF4E2"), tint("#D0701E")

    def marks(q):
        st = stripes(.15, lambda P: .02 + .16*np.clip(P[..., 1]-q.leg-.04, 0, .5), wobble=.02)
        rings = stripes(.14, .05, (.1, 1, 0))
        return [(both(st, above(q.leg+.06), above(q.front[0]-.1, 0), below(1.06)), dark), (both(rings, above(q.back[0]+.22, 0), above(.8)), dark),
                (both(stripes(.09, .032, (0, 0, 1)), oval((0, .2, 0), (.2, .14, .14), frame=q.h)), dark),
                (oval((-.2, -.12, 0), (.16, .1, .2), frame=q.h), cream), (oval(q.front+(-.2, -.14, 0), (.16, .27, .17)), cream), (below(.12), cream)]
    _cat(c, tint("#F2A050"), marks, "bead")


@emoji("🐈‍⬛")
def black_cat(c):
    _cat(c, BLACK_FUR, lambda q: [], "msn")


@emoji("🐅")
def tiger_body(c):
    b = Creature(c, VIEW)
    cream, ink = tint("#FFF6E6"), tint("#35241E")
    q = Quadruped(length=1.2, leg=.47, chest=.27, hip=.25, belly=.24, head=.24, neck=(-.18, .16), neck_r=(.24, .2), snout=(-.22, -.08), snout_r=(.14, .1),
                  leg_r=(.13, .095, .085), foot=(.12, .065), gap=.15, stance=(-.14, .12, .14, -.12), head_rot=(0, 24, 0))
    q.sh.f = q.h
    q.sh.ell((.02, .18, .16), (.05, .075, .07), both=True, k=.03)
    q.sh.f = Frame()
    q.tail([(0, 0, 0), (.16, -.02, 0), (.26, -.22, 0), (.36, -.3, 0), (.5, -.2, 0)], (.07, .06, .055, .05))
    st = stripes(.165, lambda P: .025 + .14*np.clip(P[..., 1]-.3, 0, .35), wobble=.03, freq=9)
    legs = both(stripes(.13, .045, (0, 1, 0), .01), above(.13), below(.42))
    face = both(stripes(.1, .042, (0, 0, 1), phase=.0), oval((.02, .2, 0), (.2, .13, .13), frame=q.h))
    cheek = both(stripes(.12, .045, (0, 1, 0), .02), oval((.12, -.02, .2), (.12, .16, .14), frame=q.h))
    tail = both(stripes(.12, .05, (1, -.3, 0)), above(q.back[0]+.24, 0))
    b.add(q.sh, tint("#F68A1E"), [(oval((-.24, -.12, 0), (.17, .11, .2), frame=q.h), cream), (oval((0, .37, 0), (.6, .12, .4)), cream),
                                  (both(st, above(q.front[0]-.06, 0), above(.36)), ink), (legs, ink), (face, ink), (cheek, ink), (tail, ink)])
    q.eye(b, (-.17, .05, .11), .042)
    q.nosetip(b, PINK, (.035, .03, .05), (-.31, -.04, 0))
    b.done()


@emoji("🐆")
def leopard(c):
    b = Creature(c, VIEW)
    cream, ink = tint("#FFF3D8"), tint("#4A2C1A")
    q = Quadruped(length=1.15, leg=.48, chest=.24, hip=.22, belly=.19, head=.21, neck=(-.18, .22), neck_r=(.2, .15), snout=(-.2, -.08), snout_r=(.12, .085),
                  leg_r=(.12, .08, .072), foot=(.1, .06), gap=.14, stance=(-.12, .12, .14, -.1), head_rot=(0, 22, 0))
    q.sh.f = q.h
    q.sh.ell((.02, .16, .14), (.045, .065, .06), both=True, k=.03)
    q.sh.f = Frame()
    q.tail([(0, 0, 0), (.18, -.04, 0), (.3, -.24, 0), (.44, -.28, 0), (.56, -.12, 0)], (.065, .06, .05, .05))
    p = scatter(q.sh, .135, 3)
    h = q.h.local(p)
    p = p[(np.linalg.norm(h, axis=1) > .2) | (h[:, 1] > .08)]
    r = np.where((p[:, 1] < .42) | (p[:, 1] > .98) | (p[:, 0] > q.back[0]+.2), .03, .046)
    rose = without(spots(p, r), both(spots(p[r > .04]+(.004, -.004, 0), .018), above(0)))
    b.add(q.sh, tint("#F6BC4C"), [(oval((-.22, -.12, 0), (.16, .1, .2), frame=q.h), cream), (oval((0, .36, 0), (.55, .1, .4)), cream), (rose, ink)])
    q.eye(b, (-.15, .04, .1), .04)
    q.nosetip(b, PINK, (.032, .028, .045), (-.27, -.04, 0))
    b.done()


@emoji("🦝")
def raccoon(c):
    b = Creature(c, VIEW)
    ink, pale = tint("#38343E"), tint("#ECEAF2")
    q = Quadruped(length=1.1, leg=.28, chest=.24, hip=.29, belly=.29, wide=.95, head=.25, neck=(-.24, .1), neck_r=(.24, .2), snout=(-.32, -.1), snout_r=(.13, .055),
                  leg_r=(.11, .08, .07), foot=(.1, .05), stance=(-.05, .1, .08, -.06), head_rot=(0, 20, 0))
    q.sh.f = q.h
    q.sh.ell((.04, .2, .15), (.05, .1, .085), both=True, k=.03)
    q.sh.f = Frame()
    q.tail([(-.02, -.06, 0), (.2, 0, 0), (.42, -.06, 0), (.62, -.22, 0)], (.1, .15, .15, .07), k=.06)
    x = q.back[0]
    mask = both(oval((-.13, .02, 0), (.17, .1, .4), (0, 0, -8), frame=q.h))
    b.add(q.sh, tint("#8C8C9E"), [(oval((-.22, -.02, 0), (.24, .17, .4), frame=q.h), pale), (mask, ink), (oval((-.4, -.1, 0), (.1, .1, .1), frame=q.h), pale),
                                  (oval((-.02, .22, .2), (.07, .06, .09), frame=q.h), ink), (both(stripes(.18, .085, (1, -.35, 0)), above(x+.3, 0)), ink), (below(.12), ink)])
    q.eye(b, (-.17, .03, .12), .045, style="msn")
    q.nosetip(b, r=(.045, .04, .05))
    b.done()

# ---------------------------------------------------------------- hoofed animals

HOOF = tint("#4A3A3A")
HORN = tint("#EBD9B4")


def _long_ears(b, q, coat, inner=PINK, at=(.05, .1, .09), size=.24, lean=(.25, 1, .35), r=.06):
    """Upright leaf-shaped ears with a coloured inside."""
    d = np.array(lean, float)
    d *= size/np.linalg.norm(d)
    ear = Shape(k=.02)
    ear.f = q.h
    p = np.array(at)
    for k in (.35, .6):
        ear.cap(p + d*(k-.35), p + d, r*(1.15-abs(k-.5)), .015, both=True)
    front = np.array((-.7, 0, .7))*r*.75
    b.add(ear, coat, [(lambda P, f=q.h: np.min([capsule3(f.local(P)*s, p+d*.25+front, p+d*.8+front*.6, r*.62, .012) for s in ((1, 1, 1), (1, 1, -1))], axis=0), inner)])


def _side_ears(b, q, coat, at=(.05, .07, .15), size=.2, r=(.05, .05, .015), drop=0.0, inner=PINK):
    ear = Shape()
    ear.f = q.h
    x, y, z = at
    ear.tube([(x, y, z), (x, y+.01-drop*.4, z+size*.6), (x, y-drop, z+size)], r, both=True)
    f = q.h
    b.add(ear, coat, [(lambda P: np.min([ellipsoid(f.local(P)*s, (x-.045, y-drop*.5, z+size*.55), (.035, r[1]*.62, size*.36)) for s in ((1, 1, 1), (1, 1, -1))], axis=0), inner)])


def _horse(**kw):
    return Quadruped(**{**dict(length=1.05, leg=.62, chest=.25, hip=.24, belly=.22, head=.15, neck=(-.2, .44), neck_r=(.21, .12), head_rot=(0, 14, 0),
                               snout=(-.32, -.2), snout_r=(.12, .085), leg_r=(.11, .062, .055), foot=(.07, .07), stance=(-.03, .1, .06, -.06)), **kw})


def _tail(b, q, mat, pts, r):
    o = q.back + (q.hip*.75, q.hip*.4, 0)
    b.tube([o + np.array(p) for p in pts], r, mat)


@emoji("🐎")
def horse(c):
    b = Creature(c, VIEW)
    q = _horse(length=1.15, neck=(-.3, .36), legs=[[(0, 0), (-.3, -.12), (-.2, -.42)], [(0, 0), (-.34, .0), (-.6, -.2)],
                                                    [(0, 0), (.16, -.24), (.5, -.36)], [(0, 0), (-.1, -.28), (.22, -.48)]])
    q.ears((.03, .1, .07), .13, (.045, .015))
    dark = tint("#4A2A1E")
    hooves = spots(np.array(q.toes)-(0, .03, 0), .085)
    b.add(q.sh, tint("#A5653A"), [(oval((-.36, -.23, 0), (.13, .12, .2), frame=q.h), tint("#5E3826")), (hooves, HOOF)])
    q.mane(b, dark, (.06, .1, .1, .06), 1.05, tufts=[((-.02, .18, 0), (-.16, .1, .06))])
    _tail(b, q, dark, [(0, 0, 0), (.2, .12, 0), (.42, .02, 0), (.62, .06, 0)], (.05, .09, .09, .02))
    b.wrap(q.sh, both(band(-.18, .3), above(.68)), "green", .035)
    q.eye(b, (-.1, .04, .1), .04)
    b.done()


@emoji("🦓")
def zebra_(c):
    b = Creature(c, VIEW)
    ink = tint("#2C2A36")
    q = _horse(neck=(-.2, .4), chest=.26, hip=.26, belly=.25, leg=.56)
    q.ears((.03, .1, .07), .14, (.05, .02))
    b.add(q.sh, "white", [(zebra(q, .14, .068), ink), (oval((-.37, -.23, 0), (.14, .12, .2), frame=q.h), ink), (below(.09), ink)])
    d = (q.head-q.neck0)/np.linalg.norm(q.head-q.neck0)
    m = Shape()
    back = np.array((d[1], -d[0], 0))
    m.tube([q.h((-.04, .2, 0)), q.head+back*.16+d*.08, (q.head+q.neck0)/2+back*.2, q.neck0+back*.24-d*.06], (.05, .075, .075, .04), wide=.6)
    b.add(m, "white", [(lambda P: np.abs(((P-q.neck0)@d/.14) % 1 - .5)*.14 - .034, ink)])
    _tail(b, q, "white", [(0, 0, 0), (.1, -.1, 0), (.14, -.3, 0)], .03)
    _tail(b, q, ink, [(.14, -.26, 0), (.15, -.36, 0), (.16, -.5, 0)], (.03, .055, .02))
    q.eye(b, (-.1, .04, .1), .038)
    b.done()


@emoji("🫏")
def donkey(c):
    b = Creature(c, VIEW)
    coat, dark, pale = tint("#8D93AA"), tint("#4A4A5A"), tint("#ECECF4")
    q = _horse(length=1.0, leg=.5, chest=.25, hip=.25, belly=.26, neck=(-.2, .3), neck_r=(.2, .14), head=.18, snout=(-.32, -.17), snout_r=(.14, .1))
    b.add(q.sh, coat, [(oval((-.38, -.2, 0), (.16, .15, .2), frame=q.h), pale), (oval((-.1, .035, .16), (.085, .08, .08), frame=q.h), pale),
                       (oval((-.1, .035, -.16), (.085, .08, .08), frame=q.h), pale), (oval((0, .42, 0), (.45, .12, .3)), pale), (below(.1), dark)])
    _long_ears(b, q, coat, tint("#F0C8C4"), (.05, .1, .09), .36, (.22, 1, .3), .075)
    q.mane(b, dark, (.04, .06, .06, .04), top=(-.06, .18, 0))
    _tail(b, q, coat, [(0, 0, 0), (.1, -.08, 0), (.14, -.28, 0)], .032)
    _tail(b, q, dark, [(.14, -.26, 0), (.15, -.36, 0), (.17, -.5, 0)], (.03, .06, .02))
    q.eye(b, (-.11, .04, .12), .045)
    b.done()


@emoji("🦌")
def deer(c):
    b = Creature(c, VIEW)
    cream, coat = tint("#FBE9CC"), tint("#C07A40")
    q = _horse(length=.95, leg=.6, chest=.21, hip=.2, belly=.17, neck=(-.16, .4), neck_r=(.17, .1), head=.14, snout=(-.27, -.1), snout_r=(.1, .065),
               leg_r=(.1, .055, .048), foot=(.06, .06), lift=.12)
    b.add(q.sh, coat, [(oval((-.2, -.13, 0), (.2, .07, .16), frame=q.h), cream), (oval(q.front+(-.22, .1, 0), (.12, .3, .13)), cream),
                       (oval((0, .6, 0), (.42, .1, .26)), cream), (below(.085), HOOF)])
    _side_ears(b, q, coat, (.06, .07, .09), .22, (.045, .06, .015), -.1, cream)
    horn = tint("#F0D8A8")
    q.on_head(b, [(.02, .1, .06), (.06, .28, .16), (.02, .48, .24), (-.1, .62, .24)], (.035, .035, .03, .016), horn)
    q.on_head(b, [(.05, .24, .14), (-.08, .34, .16), (-.13, .44, .16)], (.03, .026, .014), horn)
    q.on_head(b, [(.03, .44, .22), (.12, .54, .27), (.14, .66, .28)], (.028, .025, .014), horn)
    _tail(b, q, cream, [(0, -.02, 0), (.08, .04, 0), (.12, -.04, 0)], (.05, .06, .02))
    q.eye(b, (-.09, .035, .1), .04)
    q.nosetip(b, r=(.035, .03, .04))
    b.done()


def _ox(c, coat, marks, horns, horn_mat, horn_r, muzzle, tuft, extra=None, **kw):
    b = Creature(c, VIEW)
    q = Quadruped(**{**dict(length=1.2, leg=.42, chest=.3, hip=.28, belly=.3, wide=.85, head=.2, neck=(-.24, .12), neck_r=(.26, .2), head_rot=(0, 18, 0),
                            snout=(-.24, -.17), snout_r=(.16, .125), leg_r=(.13, .085, .075), foot=(.085, .07), gap=.17, stance=(-.03, .1, .05, -.08)), **kw})
    if extra:
        extra(b, q)
    b.add(q.sh, coat, [*marks(q), (oval((-.36, -.22, 0), (.17, .13, .25), frame=q.h), muzzle), (below(.1), HOOF)])
    q.on_head(b, horns, horn_r, horn_mat)
    _side_ears(b, q, coat, (.08, .06, .15), .2, (.05, .06, .02), .03)
    _tail(b, q, coat, [(0, 0, 0), (.1, -.06, 0), (.13, -.3, 0)], .034)
    _tail(b, q, tuft, [(.13, -.28, 0), (.14, -.4, 0), (.16, -.52, 0)], (.03, .06, .02))
    q.eye(b, (-.13, .05, .13), .045)
    for s in (1, -1):
        b.ball(q.h((-.36, -.14, .055*s)), (.02, .02, .02), INK)
    b.done()


@emoji("🐂")
def ox(c):
    _ox(c, tint("#B06A3C"), lambda q: [], [(.02, .12, .08), (-.02, .2, .22), (-.1, .36, .22)], HORN, (.05, .045, .015), tint("#EBC8A0"), tint("#5A2E1C"),
        withers=.16)


@emoji("🐃")
def water_buffalo(c):
    _ox(c, tint("#565A70"), lambda q: [], [(.0, .15, .06), (.08, .22, .26), (.24, .34, .32), (.36, .5, .2)], tint("#8A8CA0"), (.07, .065, .05, .015),
        tint("#8A8EA6"), tint("#34343E"), withers=.12)


@emoji("🐄")
def cow_body(c):
    ink = tint("#34343E")

    def marks(q):
        patches = [((-.42, .98, .1), (.17, .2, .3)), ((.02, .92, .22), (.2, .17, .2)), ((.42, .66, .26), (.16, .2, .2)), ((-.18, .55, .26), (.1, .09, .1)),
                   ((.42, 1.0, 0), (.14, .1, .3))]
        face = without(oval((.02, .03, 0), (.2, .2, .3), frame=q.h), oval((-.12, .1, 0), (.18, .2, .05), frame=q.h))
        return [(oval(p, r), ink) for p, r in patches] + [(face, ink)]

    def udder(b, q):
        s = Shape()
        s.ell((.2, .4, 0), (.14, .11, .12)).cap((.14, .34, .06), (.13, .25, .07), .03, .025, both=True).cap((.26, .34, .06), (.27, .25, .07), .03, .025, both=True)
        b.add(s, PINK)
    _ox(c, "white", marks, [(.0, .13, .09), (-.02, .2, .15), (-.06, .28, .14)], HORN, (.04, .035, .014), PINK, ink, udder)


@emoji("🦬")
def bison(c):
    b = Creature(c, VIEW)
    dark, mid, light = tint("#553226"), tint("#7E4A30"), tint("#B4743E")
    q = Quadruped(length=1.2, leg=.34, chest=.34, hip=.24, belly=.26, wide=.8, head=.24, neck=(-.22, -.06), neck_r=(.32, .28), head_rot=(0, 20, 0),
                  snout=(-.17, -.24), snout_r=(.17, .13), leg_r=(.13, .085, .075), foot=(.085, .07), gap=.17, withers=.26, stance=(-.03, .1, .05, -.08))
    b.add(q.sh, mid, [(oval((-.36, .78, 0), (.44, .5, .5), (0, 0, 14)), light), (oval((0, -.04, 0), (.27, .34, .4), frame=q.h), dark),
                      (oval((-.24, -.3, 0), (.12, .1, .2), frame=q.h), tint("#3A2420")), (below(.32), dark)])
    fr = Shape(k=.03)
    fr.f = q.h
    fluff(fr, (.02, .16, 0), (.22, .16, .2), 26, .4)
    fluff(fr, (-.06, -.36, 0), (.13, .2, .13), 26, .4)
    b.add(fr, dark)
    q.on_head(b, [(.04, .12, .17), (.02, .16, .31), (-.02, .34, .33)], (.055, .05, .014), tint("#E4D2B4"))
    _tail(b, q, mid, [(0, 0, 0), (.1, -.06, 0), (.13, -.3, 0)], .034)
    _tail(b, q, dark, [(.13, -.28, 0), (.14, -.38, 0), (.16, -.48, 0)], (.03, .06, .02))
    q.eye(b, (-.17, -.02, .14), .042)
    b.done()


@emoji("🐖")
def pig_body(c):
    b = Creature(c, VIEW)
    pink, deep = tint("#F8A8B0"), tint("#E8788C")
    q = Quadruped(length=1.2, leg=.26, chest=.33, hip=.33, belly=.36, wide=.9, head=.26, neck=(-.2, .06), neck_r=(.3, .26), head_rot=(0, 24, 0),
                  snout=(-.32, -.09), snout_r=(.15, .115), leg_r=(.13, .09, .08), foot=(.085, .07), gap=.19, bend=.02, stance=(-.04, .08, .05, -.06))
    b.add(q.sh, pink, [(below(.075), tint("#B85868"))])
    tip = Shape(k=.02)
    tip.f = q.h
    tip.cap((-.38, -.105, 0), (-.44, -.115, 0), .125)
    tip.cut.cap((-.6, -.1, .045), (-.52, -.1, .045), .026, both=True)
    b.add(tip, deep)
    ear = Shape()
    ear.f = q.h
    ear.cap((.0, .2, .14), (-.13, .27, .2), .085, .02, both=True, k=.02)
    b.add(ear, deep)
    t = np.linspace(0, 9.4, 24)
    o = q.back + (.28, .1, 0)
    b.tube([o + (.015*k + .02, .075*np.sin(k)*min(1, k/2), .06*np.cos(k)) for k in t], np.linspace(.04, .022, 24), deep, n=2)
    q.eye(b, (-.18, .06, .15), .045)
    b.done()


def _sheep(c, ram):
    b = Creature(c, VIEW)
    face = tint("#54506A")
    q = Quadruped(length=1.0, leg=.32, chest=.2, hip=.2, belly=.2, wide=1, head=.19, neck=(-.26, .22), neck_r=(.18, .15), head_rot=(0, 24, 0),
                  snout=(-.21, -.12), snout_r=(.14, .1), leg_r=(.1, .07, .065), foot=(.08, .06), gap=.17, stance=(-.03, .1, .05, -.08))
    b.add(q.sh, face)
    wool = Shape(k=.05)
    fluff(wool, (.03, .66, 0), (.62, .4, .42), 90, .27)
    fluff(wool, q.h((.1, .14, 0)), (.18, .15, .19), 24, .4)
    fluff(wool, (.66, .72, 0), (.13, .13, .12), 14, .45)
    b.add(wool, "white")
    if ram:
        t = np.linspace(-.7, 6.6, 26)
        r = np.linspace(.19, .07, 26)
        q.on_head(b, [(.03 + r_*math.sin(k), .0 + r_*math.cos(k), .34 + .012*(k+.9)) for k, r_ in zip(t, r)], np.linspace(.085, .035, 26), tint("#D9A860"))
    else:
        _side_ears(b, q, face, (.06, .04, .15), .2, (.04, .055, .02), .08, tint("#C89AA8"))
    q.eye(b, (-.13, .04, .12), .055, style="msn")
    b.done()


@emoji("🐑")
def ewe(c): _sheep(c, False)

@emoji("🐏")
def ram(c): _sheep(c, True)


@emoji("🐐")
def goat(c):
    b = Creature(c, VIEW)
    coat, dark, pale = tint("#C8AE8E"), tint("#6A4C3C"), tint("#F6EEE0")
    q = Quadruped(length=1.0, leg=.46, chest=.25, hip=.24, belly=.25, wide=.85, head=.17, neck=(-.2, .32), neck_r=(.2, .14), head_rot=(0, 18, 0),
                  snout=(-.27, -.14), snout_r=(.12, .085), leg_r=(.11, .068, .06), foot=(.075, .065), stance=(-.03, .1, .05, -.08))
    b.add(q.sh, coat, [(oval((-.32, -.17, 0), (.14, .1, .2), frame=q.h), pale), (oval((0, .44, 0), (.5, .13, .4)), pale), (below(.3), dark), (oval(q.front+(-.2, -.02, 0), (.12, .2, .15)), pale)])
    q.on_head(b, [(-.02, .13, .06), (.06, .3, .09), (.22, .4, .12), (.38, .38, .14)], (.055, .05, .035, .014), tint("#8A7468"))
    _side_ears(b, q, coat, (.07, .04, .12), .2, (.04, .05, .02), .06)
    beard = Shape()
    beard.f = q.h
    beard.cap((-.21, -.22, 0), (-.18, -.44, 0), .055, .015)
    b.add(beard, pale)
    _tail(b, q, dark, [(0, 0, 0), (.1, .1, 0), (.12, .24, 0)], (.06, .055, .02))
    q.eye(b, (-.11, .04, .12), .042)
    q.nosetip(b, tint("#7A5450"), (.035, .025, .04))
    b.done()


def _camel(c, humps):
    b = Creature(c, VIEW)
    coat, dark = tint("#D99A50"), tint("#9A5E2E")
    q = Quadruped(length=1.1, leg=.6, chest=.23, hip=.21, belly=.22, head=.14, neck=(-.36, .36), neck_r=(.12, .1), head_rot=(0, 16, 0),
                  snout=(-.25, -.05), snout_r=(.115, .08), leg_r=(.1, .065, .055), foot=(.09, .05), gap=.14, stance=(-.03, .1, .05, -.08))
    q.sh.tube([q.front+(-.05, .05, 0), q.front+(-.28, -.06, 0), q.front+(-.42, .12, 0), q.head], (.19, .14, .11, .1), k=.1)
    q.ears((.05, .1, .07), .09, (.035, .02))
    y = q.front[1]
    hs = [((-.02, y+.2, 0), (.24, .3, .16))] if humps == 1 else [((-.21, y+.2, 0), (.15, .3, .14)), ((.22, y+.2, 0), (.15, .3, .14))]
    for p, r in hs:
        q.sh.ell(p, r, k=.1)
    m = [(both(oval(p+np.array((0, .22, 0)), np.array(r)*(1.25, .8, 1.6))), dark) for p, r in hs]
    b.add(q.sh, coat, m + [(below(.07), dark)])
    if humps == 2:
        tuft = Shape(k=.03)
        tuft.tube([q.front+(-.24, -.2, 0), q.front+(-.4, -.03, 0)], (.09, .07))
        b.add(tuft, dark)
    top = Shape()
    top.f = q.h
    top.ell((.04, .11, 0), (.1, .07, .09))
    b.add(top, dark)
    _tail(b, q, coat, [(0, -.04, 0), (.08, -.12, 0), (.1, -.26, 0)], .03)
    _tail(b, q, dark, [(.1, -.24, 0), (.11, -.34, 0), (.12, -.44, 0)], (.028, .05, .02))
    q.eye(b, (-.08, .03, .1), .036)
    b.ball(q.h((-.32, -.02, .045)), .016, INK)
    b.done()


@emoji("🐪")
def camel(c): _camel(c, 1)

@emoji("🐫")
def bactrian(c): _camel(c, 2)


@emoji("🦙")
def llama(c):
    b = Creature(c, VIEW)
    cream, skin = tint("#FBEFD2"), tint("#E8CFA4")
    q = Quadruped(length=.8, leg=.46, chest=.2, hip=.2, belly=.2, head=.14, neck=(-.1, .62), neck_r=(.13, .12), head_rot=(0, 20, 0),
                  snout=(-.2, -.05), snout_r=(.1, .07), leg_r=(.09, .068, .06), foot=(.07, .06), gap=.14, stance=(-.02, .08, .04, -.07))
    b.add(q.sh, skin, [(below(.06), HOOF)])
    wool = Shape(k=.06)
    fluff(wool, (.04, .68, 0), (.5, .3, .32), 60, .32)
    fluff(wool, q.front+(-.12, .24, 0), (.2, .27, .2), 30, .4)
    fluff(wool, q.neck0*.35+q.head*.65, (.17, .22, .17), 26, .45)
    fluff(wool, q.h((.03, .12, 0)), (.14, .1, .13), 18, .5)
    fluff(wool, (.52, .82, 0), (.12, .11, .11), 12, .5)
    b.add(wool, cream)
    _long_ears(b, q, cream, PINK, (.04, .14, .08), .22, (.0, 1, .3), .05)
    q.eye(b, (-.09, .035, .1), .04)
    q.nosetip(b, tint("#7A5450"), (.03, .025, .035))
    b.done()


@emoji("🦒")
def giraffe(c):
    b = Creature(c, VIEW)
    coat, patch = tint("#FBD98A"), tint("#C06A24")
    q = Quadruped(length=.72, leg=.6, chest=.2, hip=.17, belly=.16, head=.12, neck=(-.22, .86), neck_r=(.17, .09), head_rot=(0, 18, 0),
                  snout=(-.23, -.07), snout_r=(.095, .065), leg_r=(.09, .055, .05), foot=(.065, .06), gap=.12, stance=(-.03, .09, .06, -.06))
    pts = scatter(q.sh, .165, 5, .2)
    b.add(q.sh, coat, [(both(cells(pts, .042), above(.34), lambda P: .17-np.linalg.norm(q.h.local(P)+(.03, 0, 0), axis=-1)), patch), (below(.08), HOOF)])
    q.mane(b, tint("#A8541C"), (.03, .035, .04, .03), top=(.05, .13, 0))
    for s in (1, -1):
        b.tube([q.h((.02, .08, .05*s)), q.h((.03, .21, .07*s))], .02, patch)
        b.ball(q.h((.03, .22, .07*s)), .034, HOOF)
    _side_ears(b, q, coat, (.05, .05, .08), .15, (.03, .042, .012), -.03)
    _tail(b, q, coat, [(0, -.03, 0), (.08, -.1, 0), (.1, -.28, 0)], .024)
    _tail(b, q, HOOF, [(.1, -.26, 0), (.11, -.34, 0), (.12, -.44, 0)], (.024, .045, .015))
    q.eye(b, (-.07, .03, .09), .036)
    b.done()

# ---------------------------------------------------------------- faces

def _face():
    return Shape("x")


def spline_leaf(pts, w):
    """Brush stroke: full at its start, pointed at its end."""
    q = np.array(spline(pts, n=6))
    r = w*np.linspace(1, .15, len(q))
    return union(*[capsule(tuple(a), tuple(b), ra, rb) for a, b, ra, rb in zip(q, q[1:], r, r[1:])])


def _nose(b, sh, y, r, mat="dark", sink=.3, x=0):
    b.ball((x, y, fits(sh, x, y) + r[2]*(1-2*sink)), r, mat)


def _front(c):
    return Creature(c, (0, 0, 0))


@emoji("🐶")
def dog_face(c):
    """A golden, floppy-eared companion looking up at you, turned a little aside like MSN's."""
    b, sh = Creature(c, (6, -15, 0)), _face()
    sh.ell((0, .2, 0), (.62, .56, .54)).ell((0, -.04, .06), (.56, .44, .48), k=.15)
    sh.ell((0, -.22, .5), (.4, .3, .34), k=.1)
    sh.ell((0, -.44, .4), (.24, .16, .24), k=.06)
    b.add(sh, GOLDEN, [(either(oval((0, -.24, .62), (.5, .33, .5)), oval((0, -.5, .42), (.3, .2, .36))), GOLDEN_PALE)])
    e = Shape("x")
    e.tube([(.24, .66, .02), (.54, .62, .06), (.7, .28, .12), (.74, -.14, .14), (.69, -.4, .15)], (.1, .19, .21, .21, .14), both=True, wide=.55)
    b.add(e, GOLDEN_EAR)
    neck = Shape("x")
    neck.cap((0, -.3, -.12), (0, -.72, -.1), .38, .42)
    neck.cut.box((0, -1.2, 0), (2, .42, 2), .02, k=.05)
    b.add(neck, GOLDEN)
    b.wrap(neck, band(-.72, -.58, 1), "red", .05)
    b.ball((.0, -.76, .42), (.1, .1, .04), "gold")
    b.ball((0, -.06, .84), (.17, .125, .11), "dark")
    b.done(.93)
    k = b.to_canvas([(0, 0, 0), (1, 0, 0)])
    k = np.linalg.norm(k[1]-k[0])
    for s, side in ((-1, "left"), (1, "right")):
        x, y = b.to_canvas((s*.25, .27, fits(sh, s*.25, .27)))[:2]
        e = .88*k
        with c.at(x - s*EX*e, y - EY*e, e):
            eyes(c, (-.35, -.35), side, .92 if s < 0 else 1.0, .95)
            c.line(arc(s*EX, EY+.27, .13, .08, 35, 145), "#A8631A", .05)
    x, y = b.to_canvas((0, -.3, .84))[:2]
    mouth(c, x+.02, y, .125*k, .12*k, .045)


@emoji("🐱")
def cat_face(c):
    """MSN's black-and-white cat."""
    b, sh = _front(c), _face()
    ink = tint("#34343E")
    inner = point_ears(sh, (.76, .93), (.16, .54), (.74, .1), inset=.11, depth=.24, r=.06)
    sh.ell((0, -.02, 0), (.74, .64, .5)).ell((.36, -.26, .08), (.42, .38, .4), k=.15, both=True)
    sh.ell((.14, -.33, .5), (.19, .15, .16), k=.07, both=True).ell((0, -.52, .4), (.16, .11, .15), k=.06)
    half = blob((.03, .7), (.4, .95), (1, 1.1), (1.1, .2), (.8, -.14), (.46, -.12), (.16, .16))
    mask = union(half, affinity.scale(half, -1, 1, origin=(0, 0)))
    b.add(sh, "white", [(drawn(mask), ink), (inner, PINK)])
    _nose(b, sh, -.21, (.11, .08, .07), PINK)
    b.done(fit=False, y=-.03)
    face_eyes(c, .33, .08, .86)
    mouth(c, 0, -.36, .12, .1)
    whiskers(c, .42, -.32, length=.5)


@emoji("🦊")
def fox(c):
    b, sh = _front(c), _face()
    cream, ink = tint("#FFF4E4"), tint("#4A2A22")
    sh.ell((0, .06, 0), (.68, .54, .45)).ell((.36, -.18, .02), (.42, .32, .34), k=.15, both=True)
    fur(sh, [(.68, -.12, 0, -12), (.62, -.3, .02, -28), (.48, -.45, .04, -48)], .22, .12, .06)
    sh.cap((0, -.18, .22), (0, -.44, .48), .36, .22, k=.16)
    inner = point_ears(sh, (.72, .94), (.14, .46), (.72, .08), inset=.1, depth=.24)
    side = poly((0, -.2), (.2, -.13), (.46, -.1), (.62, .08), (1.2, .0), (1.2, -1.2), (0, -1.2))
    cheeks = union(side, affinity.scale(side, -1, 1, origin=(0, 0)))
    b.add(sh, tint("#F5832A"), [(inner, tint("#FFD9B0")), (drawn(cheeks), cream), (above(.72), ink)])
    _nose(b, sh, -.3, (.13, .095, .085))
    b.done(fit=False, y=-.08)
    face_eyes(c, .3, .1, .78)
    mouth(c, 0, -.5, .1, .08, .038)


@emoji("🦁")
def lion(c):
    b = _front(c)
    for n, r0, l, th, z, mat, seed in ((15, .62, .3, .17, -.24, tint("#A8451C"), 1), (13, .5, .27, .16, -.06, tint("#DC6E20"), 4)):
        m = Shape("x", .03)
        m.ell((0, -.02, z), (r0, r0, .2))
        for a in np.linspace(0, 2*math.pi, n, endpoint=False) + math.pi/2:             # locks that sweep down at the sides
            d, down = np.array((math.cos(a), math.sin(a))), .3*abs(math.cos(a))
            q = [d*r0*.8, d*(r0+l*.45) - (0, down*.1), d*(r0+l) - (0, down*.45)]
            m.tube([(x, y-.02, z) for x, y in q], (th, th*.85, .03), k=.03, n=5)
        b.add(m, mat)
    sh = _face()
    inner = round_ears(sh, .46, .48, .18, .13, .12)
    sh.ell((0, .02, .1), (.58, .54, .45)).ell((.26, -.24, .16), (.34, .3, .36), k=.12, both=True)
    sh.ell((.16, -.28, .5), (.21, .17, .17), k=.08, both=True).ell((0, -.48, .4), (.19, .13, .17), k=.06)
    b.add(sh, tint("#FBB936"), [(inner, tint("#A8481C")), (oval((0, -.38, .7), (.42, .26, .5)), tint("#FFF1D2"))])
    _nose(b, sh, -.13, (.15, .1, .08), tint("#7A3420"))
    b.done(fit=False)
    face_eyes(c, .27, .15, .74)
    mouth(c, 0, -.31, .12, .1)


@emoji("🐯")
def tiger(c):
    b, sh = _front(c), _face()
    cream, ink = tint("#FFF8EA"), tint("#35241E")
    inner = round_ears(sh, .56, .58, .26, .16)
    sh.ell((0, .0, 0), (.76, .7, .5)).ell((.36, -.3, .1), (.42, .4, .4), k=.15, both=True)
    sh.ell((.17, -.34, .5), (.21, .17, .17), k=.08, both=True).ell((0, -.54, .38), (.2, .14, .18), k=.08)
    marks = [ell(0, .55, .05, .22)]
    for s in (-1, 1):
        marks += [spline_leaf([(s*.0, .6), (s*.14, .6), (s*.32, .68)], .055), spline_leaf([(0, .44), (s*.12, .44), (s*.24, .5)], .045)]
        for y0, y1, x0 in ((.2, .3, .52), (.0, .02, .52), (-.2, -.24, .56), (-.42, -.52, .52)):
            marks.append(poly((s*x0, y0), (s*.72, (y0+y1)/2+.05), (s*.98, y1+.06), (s*.98, y1-.08), (s*.72, (y0+y1)/2-.045), r=.012))
    white = union(ell(0, -.45, .5, .3), ell(-.3, .3, .17, .1, 20), ell(.3, .3, .17, .1, -20))
    b.add(sh, tint("#FBA728"), [(inner, cream), (drawn(white), cream), (both(drawn(union(*marks)), above(-.08, 2)), ink)])
    _nose(b, sh, -.21, (.14, .09, .08), PINK)
    b.done(fit=False, y=-.02)
    face_eyes(c, .31, .08, .74)
    mouth(c, 0, -.38, .13, .1)
    whiskers(c, .42, -.36, length=.42)


@emoji("🐵")
def monkey(c):
    monkey_head(c)
    face_eyes(c, .27, .13, .78)
    with c.at(0, -.4):
        c.flat(union(ell(-.055, .19, .03, .022), ell(.055, .19, .03, .022)), "#8A4E2C")
        open_smile(c, .34, .06, .07, .26, .3)


@emoji("🐮")
def cow(c):
    b, sh = _front(c), _face()
    ink = tint("#3A3844")
    sh.ell((0, .12, 0), (.58, .62, .45)).ell((0, -.3, .1), (.52, .4, .42), k=.15)
    patches = union(blob((-.9, .9), (-.05, .85), (-.12, .3), (-.2, -.12), (-.8, -.2)), ell(.62, .62, .2, .26))
    b.add(sh, "white", [(drawn(patches), ink)])
    e = Shape("x")
    e.tube([(.5, .32, .0), (.72, .36, .04), (.95, .26, .02)], (.1, .16, .05), both=True, wide=.6)
    b.add(e, "white", [(oval((.74, .33, .14), (.13, .07, .1)), PINK), (oval((-.74, .33, .14), (.13, .07, .1)), PINK), (below(-.4, 0), ink)])
    h = Shape("x")
    h.tube([(.26, .6, .02), (.48, .72, .06), (.54, .93, .08)], (.11, .09, .03), both=True)
    b.add(h, HORN)
    mz = Shape("x")
    mz.ell((0, -.48, .32), (.56, .34, .34))
    mz.cut.ell((.22, -.42, .66), (.08, .065, .1), k=.03, both=True)
    b.add(mz, PINK, [(oval((.22, -.42, .62), (.09, .075, .14)), tint("#A83A58")), (oval((-.22, -.42, .62), (.09, .075, .14)), tint("#A83A58"))])
    b.done(fit=False, y=-.02)
    face_eyes(c, .27, .22, .76)
    c.line(arc(0, -.52, .26, .13, 200, 340), "#A83A58", .04)


@emoji("🐷")
def pig(c):
    b, sh = _front(c), _face()
    pink, deep, hole = tint("#FBA9B4"), tint("#F0808F"), tint("#8E2F48")
    sh.ell((0, -.04, 0), (.82, .74, .55)).ell((.4, -.28, .08), (.46, .42, .42), k=.15, both=True)
    b.add(sh, pink)
    e = Shape("x")
    e.plate(poly((.24, .62), (.86, .92), (.72, .3), r=.07), .2, (0, 0, .05), dome=.05, both=True)
    b.add(e, pink, [(both(drawn(union(poly((.42, .64), (.76, .8), (.68, .42), r=.04), poly((-.42, .64), (-.76, .8), (-.68, .42), r=.04))), above(.05, 2)), deep)])
    s = Shape("x")
    s.raw(lambda P: sculpt.slab(ell(0, -.26, .33, .25), .5, .09)(P-np.array((0, 0, .5))), (-.35, -.55, .2), (.35, .05, .8))
    s.cut.ell((.125, -.25, .78), (.06, .1, .12), k=.03, both=True)
    b.add(s, deep, [(oval((.125, -.25, .7), (.068, .108, .2)), hole), (oval((-.125, -.25, .7), (.068, .108, .2)), hole)])
    b.done(fit=False, y=-.03)
    face_eyes(c, .4, .16, .78)
    c.line(arc(0, -.44, .32, .2, 215, 325), "#A83A58", .045)


@emoji("🐽")
def pig_nose(c):
    b = _front(c)
    s = Shape("x")
    g = rbox(-.92, -.68, .92, .68, .66)
    s.plate(g, .5, bevel=.22)
    for t in (.72, .2):
        s.cut.ell((.36, .0, .36), (.2*(.72+t*.4), .3*(.72+t*.4), .28), k=.06, both=True)
    hole = tint("#8E2F48")
    b.add(s, tint("#F68A9C"), [(both(either(oval((.36, 0, .2), (.2, .3, .4)), oval((-.36, 0, .2), (.2, .3, .4))), below(.185, 2)), hole)])
    b.done()


@emoji("🐭")
def mouse(c):
    b, sh = _front(c), _face()
    coat, pale = tint("#B8BCD8"), tint("#F4F4FC")
    inner = round_ears(sh, .58, .5, .4, .15, -.12, .68)
    sh.ell((0, -.12, 0), (.62, .56, .5)).ell((.24, -.36, .1), (.36, .3, .36), k=.12, both=True)
    sh.ell((.11, -.44, .48), (.17, .14, .16), k=.07, both=True).ell((0, -.58, .4), (.14, .09, .14), k=.06)
    b.add(sh, coat, [(inner, PINK), (oval((0, -.5, .6), (.36, .22, .4)), pale)])
    _nose(b, sh, -.32, (.13, .1, .1), tint("#F4788E"))
    b.done(fit=False)
    face_eyes(c, .26, .0, .76)
    mouth(c, 0, -.48, .095, .08, .038)
    whiskers(c, .34, -.42, "#5A5E7C", .5)


@emoji("🐹")
def hamster(c):
    b, sh = _front(c), _face()
    cream, coat = tint("#FFF6E8"), tint("#F0A24A")
    inner = round_ears(sh, .56, .58, .25, .14, -.05, .62)
    sh.ell((0, .06, 0), (.72, .66, .5)).ell((.44, -.34, .1), (.44, .4, .42), k=.15, both=True)
    sh.ell((0, -.3, .5), (.24, .18, .14), k=.1)
    bib = union(poly((-.06, .9), (.06, .9), (.22, -.05), (-.22, -.05), r=.04), blob((0, -.02), (.4, -.12), (.95, -.12), (1.1, -.9), (0, -1), (-1.1, -.9), (-.95, -.12), (-.4, -.12)))
    b.add(sh, coat, [(drawn(bib), cream), (inner, PINK)])
    _nose(b, sh, -.18, (.095, .07, .07), tint("#F4788E"))
    b.done(fit=False, y=.02)
    face_eyes(c, .32, .12, .76)
    mouth(c, 0, -.33, .1, .08)
    for s in (-1, 1):
        c.soft(s*.58, -.3, .2, .15, "#F6788E", .55)


@emoji("🐰")
def rabbit(c):
    b, sh = _front(c), _face()
    coat = tint("#B6B2CC")
    sh.tube([(.2, .2, -.05), (.28, .6, -.02), (.33, .86, -.02)], (.17, .19, .09), both=True, wide=.6, k=.06)
    ear = union(capsule((.26, .46), (.325, .82), .09, .045), capsule((-.26, .46), (-.325, .82), .09, .045))
    sh.ell((0, -.24, 0), (.6, .5, .45)).ell((.3, -.46, .1), (.4, .34, .38), k=.12, both=True)
    sh.ell((.13, -.48, .46), (.19, .15, .17), k=.07, both=True).ell((0, -.66, .38), (.15, .09, .14), k=.06)
    white = union(poly((-.05, .3), (.05, .3), (.13, -.3), (-.13, -.3), r=.03), ell(0, -.58, .42, .26))
    b.add(sh, coat, [(both(drawn(ear), above(.0, 2)), PINK), (both(drawn(white), above(0, 2)), "white")])
    _nose(b, sh, -.35, (.11, .08, .075), tint("#F4788E"))
    b.done(fit=False, y=.02)
    tooth = rbox(-.075, -.73, .075, -.57, .03)
    c.flat(tooth.buffer(.022), "#6A6C88")
    c.flat(tooth, WHITE)
    c.line([(0, -.6), (0, -.72)], "#8A8CA8", .02)
    face_eyes(c, .29, -.1, .78)
    mouth(c, 0, -.5, .11, .09)
    whiskers(c, .4, -.46, "#6A6C88", .42)


@emoji("🐨")
def koala(c):
    b, sh = _front(c), _face()
    coat, pale = tint("#A4A8BE"), tint("#E6E6F0")
    e = Shape("x", .04)
    e.ell((.68, .34, -.1), (.27, .29, .13), both=True)
    e.cut.ell((.66, .32, .06), (.17, .19, .08), k=.04, both=True)
    fur(e, [(.68+.24*math.cos(t), .34+.26*math.sin(t), -.08, math.degrees(t)) for t in np.radians((-80, -42, -4, 34, 72, 110))], .07, .1, .035)
    b.add(e, coat, [(both(drawn(union(ell(.66, .32, .17, .19), ell(-.66, .32, .17, .19))), above(-.06, 2)), tint("#F0BCCB"))])
    sh.ell((0, .06, 0), (.68, .62, .5)).ell((.28, -.32, .05), (.46, .36, .4), k=.15, both=True)
    sh.ell((0, -.42, .36), (.28, .2, .2), k=.1)
    b.add(sh, coat, [(oval((0, -.62, .4), (.4, .22, .5)), pale)])
    n = Shape("x")
    n.cap((0, .06, .48), (0, -.2, .56), .11, .185)
    b.add(n, "dark")
    b.done(fit=False)
    face_eyes(c, .36, .12, .78)
    c.line(arc(0, -.43, .16, .1, 200, 340), "#4A4860", .045)


@emoji("🐼")
def panda(c):
    b, sh = _front(c), _face()
    ink = tint("#34343E")
    b2 = Shape("x")
    round_ears(b2, .6, .58, .28, .16, -.08, .5)
    b.add(b2, ink)
    sh.ell((0, .02, 0), (.8, .7, .55)).ell((.42, -.26, .08), (.45, .42, .42), k=.15, both=True)
    sh.ell((0, -.34, .48), (.27, .2, .22), k=.1)
    patch = union(ell(.34, .06, .25, .32, -28), ell(-.34, .06, .25, .32, 28))
    b.add(sh, "white", [(drawn(patch), ink)])
    _nose(b, sh, -.25, (.13, .09, .08))
    b.done(fit=False, y=-.02)
    face_eyes(c, .3, .1, .68)
    mouth(c, 0, -.4, .1, .085)


@emoji("🫎")
def moose(c):
    b, sh = _front(c), _face()
    coat, dark = tint("#8A5636"), tint("#5A3424")
    a = Shape("x", .035)
    a.tube([(.16, .42, -.05), (.4, .44, -.02), (.58, .5, 0)], (.07, .07, .08), both=True)
    a.plate(blob((.42, .4), (.6, .28), (.82, .36), (.9, .62), (.8, .72), (.62, .62), (.48, .56)), .13, both=True, dome=-.05)
    for p, q in (((.5, .5), (.44, .82)), ((.62, .6), (.62, .93)), ((.76, .66), (.8, .95)), ((.84, .6), (.97, .8)), ((.84, .46), (1.0, .56))):
        a.cap((*p, 0), (*q, .03), .07, .028, both=True)
    b.add(a, tint("#E8B878"))
    sh.ell((0, .22, 0), (.33, .34, .32)).cap((0, .1, .1), (0, -.55, .3), .3, .33, k=.1).ell((0, -.62, .34), (.38, .3, .32), k=.08)
    sh.cut.ell((.17, -.56, .68), (.07, .055, .09), k=.03, both=True)
    b.add(sh, coat, [(oval((0, -.66, .5), (.5, .27, .6)), dark), (either(oval((.17, -.56, .64), (.08, .065, .12)), oval((-.17, -.56, .64), (.08, .065, .12))), tint("#2E1A16"))])
    e = Shape("x")
    e.tube([(.27, .32, .02), (.42, .28, .06), (.6, .14, .04)], (.06, .1, .03), both=True, wide=.6)
    b.add(e, coat)
    b.done(fit=False)
    face_eyes(c, .2, .13, .68)
    c.line(arc(0, -.68, .2, .08, 200, 340), "#2E1A16", .04)


@emoji("🐸")
def frog(c):
    b, sh = _front(c), _face()
    green, pale = tint("#5DB64A"), tint("#D8F0A0")
    sh.ell((0, -.2, 0), (.9, .62, .55)).ell((.42, .38, .05), (.34, .34, .34), k=.1, both=True)
    b.add(sh, green, [(oval((0, -.78, .3), (.8, .32, .6)), pale)])
    b.done(fit=False, y=.0)
    face_eyes(c, .42, .42, .9)
    c.flat(union(ell(-.09, .0, .03, .022), ell(.09, .0, .03, .022)), "#2A6A2A")
    open_smile(c, .68, -.16, .12, .42, .0001)

# ---------------------------------------------------------------- big and small four-legged animals

def _plate_ears(b, q, g, mat, at, rot, depth=.07, inner=None, dome=0.0):
    """Large flat ears: outline g in a plane through `at` (head coordinates), turned by rot."""
    ear = Shape()
    ear.f = q.h
    ear.plate(g, depth, at, rot, both=True, dome=dome)
    b.add(ear, mat, [inner] if inner else [])


@emoji("🐘")
def elephant(c):
    b = Creature(c, VIEW)
    grey, pale = tint("#98A2C0"), tint("#E3B9C4")
    q = Quadruped(length=1.05, leg=.36, chest=.34, hip=.33, belly=.35, wide=.88, head=.29, neck=(-.24, .2), neck_r=(.28, .24), head_rot=(0, 24, 0),
                  snout=(-.2, -.1), snout_r=None, leg_r=(.17, .135, .135), foot=(.15, .07), gap=.19, bend=.01, stance=(-.03, .1, .02, -.09), sag=.03)
    q.sh.f = q.h
    q.sh.tube([(-.14, -.04, 0), (-.34, -.2, 0), (-.38, -.5, 0), (-.46, -.7, 0), (-.64, -.68, 0)], (.17, .13, .1, .085, .07), k=.08)
    q.sh.f = Frame()
    b.add(q.sh, grey, [(below(.05), tint("#6A7290"))])
    ear = blob((-.02, .24), (.2, .33), (.42, .22), (.46, -.08), (.3, -.34), (.12, -.26), (.0, -.05))
    _plate_ears(b, q, ear, grey, (.04, .06, .23), (0, -38, 0), .07, (both(drawn(affinity.translate(ear.buffer(-.055), .04, .06), frame=Frame((.04, .06, .23), (0, -38, 0), parent=q.h)), above(.1, 2)), pale))
    q.on_head(b, [(-.18, -.16, .12), (-.32, -.3, .17), (-.5, -.3, .17)], (.045, .042, .018), "white")
    _tail(b, q, grey, [(0, 0, 0), (.08, -.1, 0), (.1, -.3, 0)], .03)
    _tail(b, q, tint("#4A4E66"), [(.1, -.28, 0), (.11, -.36, 0), (.12, -.44, 0)], (.03, .05, .02))
    q.eye(b, (-.2, .07, .17), .045)
    b.done()


@emoji("🦣")
def mammoth(c):
    b = Creature(c, VIEW)
    coat, dark = tint("#9A5A34"), tint("#6E3C24")
    q = Quadruped(length=1.0, leg=.3, chest=.38, hip=.3, belly=.32, wide=.88, head=.28, neck=(-.26, .2), neck_r=(.3, .26), head_rot=(0, 22, 0),
                  snout=(-.2, -.1), snout_r=None, leg_r=(.18, .15, .14), foot=(.15, .07), gap=.19, bend=.01, stance=(-.03, .1, .02, -.09), withers=.2)
    q.sh.f = q.h
    q.sh.ell((.02, .22, 0), (.2, .2, .2), k=.08)
    q.sh.tube([(-.14, -.04, 0), (-.32, -.22, 0), (-.34, -.5, 0), (-.4, -.68, 0), (-.54, -.7, 0)], (.17, .13, .1, .085, .07), k=.08)
    q.sh.f = Frame()
    b.add(q.sh, coat, [(below(.06), dark)])
    shag = Shape(k=.03)
    x0, x1 = q.front[0]-.22, q.back[0]+.2
    for i, x in enumerate(np.linspace(x0, x1, 9)):                      # skirt of long hair along the belly
        l = .2 + .05*(i % 2)
        shag.cap((x, .5, .24), (x+.03, .5-l, .3), .1, .025, both=True)
    b.add(shag, dark)
    top = Shape(k=.04)
    top.f = q.h
    fluff(top, (.0, .3, 0), (.22, .18, .21), 22, .45)
    for x, y, z, l in ((-.16, .28, .08, .2), (-.12, .3, -.06, .2), (-.02, .24, .18, .24)):
        top.cap((x, y, z), (x-.07, y-l, z+.06), .07, .02)
    b.add(top, dark)
    _plate_ears(b, q, blob((-.02, .12), (.1, .16), (.2, .06), (.18, -.12), (.06, -.18), (-.02, -.06)), coat, (.08, .04, .25), (0, -34, 0), .07)
    q.on_head(b, [(-.16, -.14, .13), (-.3, -.42, .26), (-.6, -.52, .32), (-.86, -.32, .24), (-.86, -.1, .14)], (.065, .062, .056, .04, .016), tint("#FFF3DC"))
    _tail(b, q, dark, [(0, 0, 0), (.08, -.1, 0), (.1, -.3, 0)], (.05, .05, .02))
    q.eye(b, (-.2, .05, .17), .045)
    b.done()


@emoji("🦏")
def rhino(c):
    b = Creature(c, VIEW)
    grey, dark = tint("#8F96AE"), tint("#646A86")
    q = Quadruped(length=1.2, leg=.3, chest=.34, hip=.33, belly=.36, wide=.88, head=.23, neck=(-.28, -.0), neck_r=(.32, .24), head_rot=(0, 20, 0),
                  snout=(-.36, -.16), snout_r=(.19, .15), leg_r=(.16, .115, .115), foot=(.13, .065), gap=.19, bend=.02, stance=(-.03, .1, .04, -.09), withers=.08)
    q.sh.f = q.h
    q.sh.ell((.05, .2, .12), (.045, .11, .055), (0, 0, -14), both=True, k=.03)
    q.sh.f = Frame()
    fold = lambda P: np.abs(P[..., 0] + .16 + .12*np.sin(P[..., 1]*3.2)) - .012
    fold2 = lambda P: np.abs(P[..., 0] - .3 - .1*np.sin(P[..., 1]*3.4)) - .012
    b.add(q.sh, grey, [(both(either(fold, fold2), above(.32)), dark), (below(.06), dark)])
    q.on_head(b, [(-.42, -.02, 0), (-.52, .14, 0), (-.52, .36, 0)], (.1, .075, .016), tint("#EFE3CC"), both=False)
    q.on_head(b, [(-.24, .08, 0), (-.28, .17, 0), (-.27, .26, 0)], (.065, .045, .014), tint("#EFE3CC"), both=False)
    _tail(b, q, grey, [(0, 0, 0), (.08, -.08, 0), (.1, -.28, 0)], (.035, .03, .04))
    q.eye(b, (-.16, .04, .16), .042)
    b.ball(q.h((-.47, -.14, .1)), (.022, .02, .02), INK)
    b.done()


@emoji("🦛")
def hippo(c):
    b = Creature(c, VIEW)
    grey, pink = tint("#9C98B8"), tint("#E6B0BC")
    q = Quadruped(length=1.2, leg=.2, chest=.36, hip=.35, belly=.38, wide=.95, head=.24, neck=(-.26, .02), neck_r=(.34, .28), head_rot=(0, 24, 0),
                  snout=(-.36, -.12), snout_r=(.2, .235), leg_r=(.16, .125, .12), foot=(.13, .065), gap=.21, bend=.01, stance=(-.03, .1, .02, -.08))
    q.sh.f = q.h
    q.sh.ell((.04, .22, .14), (.05, .075, .05), both=True, k=.03)
    q.sh.ell((-.46, .08, .1), (.06, .05, .055), both=True, k=.05)
    q.sh.f = Frame()
    b.add(q.sh, grey, [(oval((-.4, -.34, 0), (.34, .16, .4), frame=q.h), pink), (oval((0, .12, 0), (.6, .14, .5)), pink), (below(.05), tint("#6C688A"))])
    for s in (1, -1):
        b.ball(q.h((-.52, .09, .1*s)), (.025, .024, .026), INK)
        b.ball(q.h((-.02, .23, .14*s)), (.03, .045, .03), pink)
    _tail(b, q, grey, [(0, 0, 0), (.06, -.04, 0), (.08, -.14, 0)], (.035, .035, .02))
    q.eye(b, (-.12, .13, .15), .045)
    b.done()


@emoji("🦨")
def skunk(c):
    b = Creature(c, VIEW)
    ink = BLACK_FUR
    q = Quadruped(length=.95, leg=.26, chest=.22, hip=.25, belly=.24, wide=.9, head=.2, neck=(-.2, .1), neck_r=(.2, .16), head_rot=(0, 22, 0),
                  snout=(-.28, -.1), snout_r=(.11, .055), leg_r=(.1, .075, .07), foot=(.095, .05), stance=(-.05, .1, .07, -.06))
    q.sh.f = q.h
    q.sh.ell((.05, .16, .12), (.04, .065, .055), both=True, k=.03)
    q.sh.f = Frame()
    back = lambda P: np.abs(P[..., 2]) - .1 - .05*np.sin((P[..., 0]+.6)*2.4)
    b.add(q.sh, ink, [(both(back, above(.42), above(q.front[0]-.1, 0)), "white"), (both(oval((-.02, .2, 0), (.42, .16, .055), (0, 0, 20), frame=q.h), above(0)), "white")])
    o = q.back + (.14, .0, 0)
    pts = [o, o+(.24, .12, 0), o+(.36, .42, 0), o+(.26, .74, 0), o+(-.0, .86, 0), o+(-.18, .72, 0)]
    t = Shape(k=.05)
    t.tube(pts, (.09, .17, .2, .2, .19, .1), wide=.9)
    spine, _ = curve(pts, .1)
    out = np.array([p + np.array((dy, -dx, 0))/max(math.hypot(dx, dy), 1e-6)*.13 for p, (dx, dy) in zip(spine, np.gradient(spine[:, :2], axis=0))])
    for i in range(6, len(spine)-3, 5):
        d = np.array((spine[i]-out[i])[:2])*-1
        t.cap(spine[i]+(*d*.7, 0), spine[i]+(*(d*1.9 + (spine[min(i+4, len(spine)-1)]-spine[i])[:2]*.6), 0), .08, .02)
    from scipy.spatial import cKDTree
    tree = cKDTree(out)
    b.add(t, ink, [(lambda P: tree.query(P*np.array((1, 1, .4)))[0]-.1, "white")])
    q.eye(b, (-.12, .035, .12), .04, style="msn")
    q.nosetip(b, PINK, (.035, .03, .04))
    b.done()


@emoji("🦡")
def badger(c):
    b = Creature(c, VIEW)
    grey, ink = tint("#9A9EB6"), tint("#383842")
    q = Quadruped(length=1.15, leg=.2, chest=.26, hip=.29, belly=.29, wide=1.0, head=.23, neck=(-.26, .02), neck_r=(.26, .2), head_rot=(0, 24, 0),
                  snout=(-.36, -.11), snout_r=(.13, .065), leg_r=(.12, .09, .085), foot=(.12, .05), gap=.17, bend=.02, stance=(-.05, .1, .07, -.06))
    q.sh.f = q.h
    q.sh.ell((.07, .16, .15), (.05, .06, .05), both=True, k=.03)
    q.sh.f = Frame()
    q.tail([(-.04, -.04, 0), (.12, -.02, 0), (.26, -.12, 0)], (.09, .08, .03))
    f = q.h
    stripe = lambda P: np.minimum(*[np.maximum(np.abs(L[..., 2]*s - .105 + .12*np.clip(-L[..., 0]-.05, 0, 1)*.6) - .05, -L[..., 1]-.05-.0) for L in [f.local(P)] for s in (1, -1)])
    face = lambda P: np.maximum(f.local(P)[..., 0] - .1, np.linalg.norm(f.local(P), axis=-1) - .6)
    b.add(q.sh, grey, [(below(.34), ink), (face, "white"), (both(face, stripe), ink), (oval((.07, .2, .16), (.07, .05, .07), frame=f), "white"), (oval(q.front+(-.3, -.2, 0), (.2, .16, .2)), ink)])
    q.eye(b, (-.15, .035, .125), .04, style="msn")
    q.nosetip(b, r=(.045, .04, .05))
    b.done()


@emoji("🦔")
def hedgehog(c):
    b = Creature(c, VIEW)
    skin, quill = tint("#F0CFA0"), tint("#7C5640")
    sh = Shape()
    sh.ell((.08, .4, 0), (.6, .34, .4))
    sh.cap((-.4, .34, 0), (-.82, .24, 0), .23, .045, k=.1)
    for x, z in ((-.28, .2), (-.24, -.2), (.42, .2), (.46, -.2)):
        sh.cap((x, .2, z), (x-.02, .06, z), .09, .065, k=.04).ell((x-.05, .045, z), (.1, .045, .07), k=.03)
    b.add(sh, skin)
    dome = Shape()
    dome.ell((.12, .46, 0), (.6, .38, .42))
    dome.cut.ell((-.62, .2, 0), (.36, .32, .6), k=.03)
    dome.cut.box((0, -.1, 0), (2, .3, 2), .01, k=.03)
    b.add(dome, tint("#5E3E30"))
    p = scatter(dome, .085, 2, .25)
    n = dome.normals(p)
    ok = (p[:, 1] > .24) & (n[:, 1] > -.2) & (n[:, 0] > -.9)
    d = n + np.array((.75, .25, 0))
    b.quills(p[ok]-n[ok]*.02, d[ok], .17, .036, quill)
    tips = p[ok] + d[ok]/np.linalg.norm(d[ok], axis=1)[:, None]*.1
    b.quills(tips, d[ok], .075, .021, tint("#F0DDB8"))
    sh.ell((-.34, .5, .17), (.05, .08, .07), both=True, k=.03)
    e = Shape()
    e.ell((-.36, .5, .18), (.045, .08, .075), both=True)
    b.add(e, skin)
    b.eye(sh, (-.56, .4, .14), .045)
    b.ball((-.86, .25, 0), (.05, .045, .055), "dark")
    b.tube([(-.76, .18, .07), (-.68, .165, .13), (-.6, .2, .18)], .012, INK, step=.01)
    b.done()


# ---------------------------------------------------------------- heads in profile

class _Head:
    """Stands in for a Quadruped where a helper only needs its head frame."""

    def __init__(self, h=None):
        self.h = h or Frame()


def _profile(c, rot=(6, 30, 0)):
    return Creature(c, rot), Shape("z")


def _horse_head(c, coat, muzzle, mane, horn=False):
    b, sh = _profile(c)
    sh.ell((0, .3, 0), (.34, .32, .27)).ell((.02, .1, 0), (.3, .28, .23), k=.1)
    sh.cap((-.12, .22, 0), (-.62, -.3, 0), .26, .17, k=.12).ell((-.66, -.34, 0), (.19, .18, .18), k=.08)
    sh.cap((.1, .2, 0), (.42, -.6, 0), .3, .4, k=.12)
    sh.cut.box((.4, -1.25, 0), (1.5, .5, 1), .03, (0, 0, 18), k=.05)
    b.add(sh, coat, [(oval((-.72, -.38, 0), (.3, .26, .4), (0, 0, 40)), muzzle)])
    q = _Head()
    _long_ears(b, q, coat, PINK, (.08, .52, .12), .3, (.12, 1, .25), .075)
    m = Shape(k=.05)
    for i, (x, y, r, dx, dy) in enumerate([(.02, .66, .13, -.2, -.26), (.2, .6, .17, .12, -.32), (.38, .36, .2, .2, -.36), (.52, .08, .21, .2, -.38), (.64, -.22, .2, .18, -.38)]):
        for z in (.09, -.09):
            m.tube([(x-.04, y, z*.6), (x+dx*.5, y+dy*.3, z*1.4 + (.05 if i == 0 else 0)), (x+dx, y+dy, z*(1.2 if i else 1.9))], (r*.8, r*.75, .02), k=.05)
    m.tube([(.06, .68, 0), (.3, .56, 0), (.54, .14, 0), (.7, -.3, 0)], (.1, .15, .17, .1))
    b.add(m, mane)
    if horn:
        a, z = np.array((-.14, .58, 0)), np.array((-.44, 1.12, 0))
        d = (z-a)/np.linalg.norm(z-a)
        h = Shape()
        for k in np.linspace(0, .92, 9):
            h.cap(a+(z-a)*k, a+(z-a)*min(1, k+.1), .095*(1-k)+.02, .07*(1-k)+.014, k=.012)
        b.add(h, "gold")
    b.eye(sh, (-.16, .34, .24), .085, style="msn")
    for s in (1, -1):
        b.ball(sh.snap((-.76, -.3, .12*s))[0], (.035, .04, .035), INK)
    b.tube([sh.snap(p)[0] for p in ((-.78, -.46, .08), (-.66, -.48, .16), (-.54, -.42, .19))], .014, INK, step=.01)
    b.done()


@emoji("🐴")
def horse_face(c): _horse_head(c, tint("#B4713C"), tint("#F0D2A8"), tint("#5A3222"))

@emoji("🦄")
def unicorn(c): _horse_head(c, "white", tint("#F6C6E4"), tint("#C06AE0"), True)


@emoji("🐺")
def wolf(c):
    b, sh = _profile(c)
    grey, pale, dark = tint("#8E96B4"), tint("#EDEFF8"), tint("#565C78")
    sh.ell((0, .22, 0), (.37, .34, .32)).cap((-.18, .12, 0), (-.62, -.03, 0), .26, .155, k=.12)
    ruff = poly((-.22, .3), (.12, .5), (.4, .46), (.62, .3), (.56, .2), (.82, .0), (.7, -.08), (.9, -.36), (.72, -.36), (.78, -.7), (.56, -.58), (.44, -.86), (.3, -.62),
                (.1, -.78), (.06, -.5), (-.12, -.56), (-.1, -.28), (-.26, -.24), (-.2, -.02), r=.025)
    sh.cap((.12, .1, 0), (.36, -.34, 0), .31, .37, k=.12)
    sh.plate(ruff, .3, bevel=.09, k=.16)
    b.add(sh, grey, [(oval((-.48, -.12, 0), (.42, .16, .4), (0, 0, 14)), pale), (oval((-.02, -.36, 0), (.22, .42, .5), (0, 0, 14)), pale)])
    q = _Head()
    _long_ears(b, q, grey, dark, (.06, .4, .16), .42, (.1, 1, .16), .13)
    b.ball((-.76, .05, 0), (.095, .085, .095), "dark")
    b.eye(sh, (-.2, .27, .24), .095, style="msn")
    b.tube([sh.snap(p)[0] for p in ((-.7, -.11, .08), (-.55, -.13, .15), (-.36, -.08, .22))], .018, INK, step=.01)
    b.done()


@emoji("🐗")
def boar(c):
    b, sh = _profile(c)
    coat, dark, snout = tint("#8A5C44"), tint("#54362C"), tint("#D99A8C")
    sh.ell((.02, .14, 0), (.42, .4, .34)).cap((-.15, .02, 0), (-.72, -.18, 0), .28, .17, k=.12)
    sh.cap((.2, .1, 0), (.55, .0, 0), .42, .48, k=.14)
    sh.cut.box((1.12, -.2, 0), (.4, 1.5, 1), .03, (0, 0, -14), k=.05)
    b.add(sh, coat)
    n = Shape(k=.02)
    n.cap((-.78, -.2, 0), (-.86, -.23, 0), .175)
    n.cut.cap((-1.1, -.2, .06), (-1.0, -.2, .06), .035, both=True)
    b.add(n, snout)
    m = Shape(k=.05)
    for x, y, t in zip(np.linspace(-.24, .74, 9), .5 + .1*np.sin(np.linspace(.2, 2.6, 9)), np.radians(np.linspace(75, 25, 9))):
        m.cap((x, y-.1, 0), (x+.2*math.cos(t), y+.2*math.sin(t), 0), .15, .03, k=.03)
    b.add(m, dark)
    q = _Head()
    _long_ears(b, q, coat, dark, (.12, .4, .22), .3, (.25, 1, .5), .1)
    for s in (1, -1):
        b.tube([(-.52, -.28, .17*s), (-.6, -.24, .27*s), (-.62, -.08, .31*s), (-.56, .08, .29*s)], (.06, .06, .05, .014), "white")
    b.eye(sh, (-.22, .22, .27), .09, style="msn")
    b.done()

# ---------------------------------------------------------------- sitting, hanging and other poses

@emoji("🐒")
def monkey_body(c):
    b, sh = Creature(c, VIEW), Shape("z")
    coat, skin = tint("#A5673A"), tint("#F6CF9E")
    h = Frame((-.3, 1.12, 0), (0, 48, 0))
    sh.cap((.12, .32, 0), (-.14, .78, 0), .3, .2).cap((-.14, .78, 0), (-.28, 1.0, 0), .18, .16)
    for z in (.2, -.2):
        sh.cap((.12, .24, z), (-.34, .5, z*1.2), .19, .12, k=.05).cap((-.34, .5, z*1.2), (-.18, .1, z*1.2), .11, .075, k=.04)
        sh.cap((-.16, .78, z*.9), (-.46, .5, z*1.45), .1, .075, k=.04).cap((-.46, .5, z*1.45), (-.4, .22, z*1.5), .07, .065, k=.03)
    sh.f = h
    sh.ell((0, 0, 0), (.27, .29, .31)).ell((-.12, -.13, 0), (.2, .16, .22), k=.06)
    sh.ell((.05, .02, .32), (.05, .11, .1), both=True, k=.03)
    sh.f = Frame()
    sh.tube([(.3, .14, 0), (.6, .12, 0), (.76, .4, 0), (.62, .72, 0), (.72, 1.0, 0), (.9, .96, 0)], (.08, .07, .065, .06, .05), k=.05)
    g = union(ell(-.12, .05, .13, .15), ell(.12, .05, .13, .15), ell(0, -.15, .2, .14)).buffer(.03).buffer(-.03)
    mask = both(drawn(g, (2, 1), h), lambda P: h.local(P)[..., 0] + .02)
    b.add(sh, coat, [(mask, skin), (spots([h((.0, .02, .36)), h((.0, .02, -.36))], .07), skin), (oval((-.16, .6, 0), (.17, .3, .13), (0, 0, 28)), skin)])
    for z in (.24, -.24):
        f = Shape()
        f.cap((-.16, .06, z), (-.46, .05, z*1.15), .075, .06).ell((-.42, .12, z*1.55 if z > 0 else z), (.08, .07, .07))
        b.add(f, skin)
    sh.f = h
    b.eye(sh, (-.25, .06, .11), .052, style="msn")
    b.tube([sh.snap(p)[0] for p in ((-.3, -.15, .1), (-.32, -.2, .05), (-.33, -.21, 0), (-.32, -.2, -.05), (-.3, -.15, -.1))], .013, INK, step=.01)
    b.done()


@emoji("🦍")
def gorilla(c):
    b, sh = Creature(c, VIEW), Shape("z")
    coat, skin, back = tint("#4C4E60"), tint("#8A8698"), tint("#8E94AC")
    h = Frame((-.5, 1.12, 0), (0, 30, 0))
    sh.cap((-.24, .92, 0), (.36, .62, 0), .34, .29, wide=.95).cap((-.3, 1.0, 0), (-.48, 1.1, 0), .26, .22)
    for z, dx in ((.27, -.05), (-.27, .1)):
        sh.cap((-.26, .92, z*.9), (-.36+dx, .52, z*1.15), .19, .145, k=.06).cap((-.36+dx, .52, z*1.15), (-.4+dx, .14, z*1.1), .15, .1, k=.05)
        sh.ell((-.43+dx, .08, z*1.1), (.13, .08, .1), k=.03)
        sh.cap((.36, .52, z*.75), (.3+dx, .3, z*.95), .2, .13, k=.05).cap((.3+dx, .3, z*.95), (.42+dx, .08, z*.95), .12, .09, k=.05)
        sh.ell((.35+dx, .06, z*.95), (.14, .06, .1), k=.03)
    sh.f = h
    sh.ell((0, 0, 0), (.24, .25, .23)).ell((.03, .2, 0), (.17, .15, .13), k=.08).ell((-.17, -.12, 0), (.14, .13, .17), k=.05)
    sh.cap((-.18, .075, -.1), (-.18, .075, .1), .05, k=.03)
    sh.f = Frame()
    g = union(ell(0, .02, .17, .09), ell(0, -.13, .16, .13)).buffer(.02).buffer(-.02)
    b.add(sh, coat, [(both(drawn(g, (2, 1), h), lambda P: h.local(P)[..., 0] + .06), skin), (oval((.12, 1.0, 0), (.32, .2, .3), (0, 0, -26)), back),
                     (either(oval((-.48, .07, .3), (.12, .09, .13)), oval((-.33, .07, -.3), (.12, .09, .13))), skin)])
    sh.f = h
    b.eye(sh, (-.22, .02, .085), .042, style="msn")
    for s in (1, -1):
        b.ball(sh.snap((-.31, -.07, .035*s))[0], (.02, .022, .022), INK)
    b.tube([sh.snap(p)[0] for p in ((-.27, -.17, .09), (-.3, -.165, 0), (-.27, -.17, -.09))], .012, INK, step=.01)
    b.done()


@emoji("🦧")
def orangutan(c):
    b, sh = Creature(c, (4, 0, 0)), Shape("x", .06)
    coat, skin = tint("#D0602A"), tint("#C99A84")
    sh.ell((0, .42, 0), (.46, .46, .34)).ell((0, 1.0, .04), (.4, .4, .3), k=.12)
    sh.cap((-.02, 1.28, .08), (-.16, 1.5, .1), .14, .03, k=.1).cap((.03, 1.28, .08), (.05, 1.55, .1), .13, .03, k=.08).cap((.08, 1.28, .08), (.24, 1.48, .1), .13, .03, k=.08)
    sh.tube([(.3, .72, 0), (.6, .42, .06), (.68, .14, .16)], (.2, .19, .15), both=True)
    sh.cap((.2, .2, .2), (.44, .3, .42), .2, .15, both=True).cap((.44, .3, .42), (.2, .1, .52), .14, .1, both=True)
    b.add(sh, coat)
    hair = Shape("x", .04)                                         # shaggy hems on the arms
    for x, y, z, dx, l, r in ((.84, .3, .12, .03, .2, .07), (.74, .26, .22, .02, .2, .07), (.62, .28, .24, .0, .18, .06)):
        hair.cap((x, y, z), (x+dx, y-l, z+.03), r, .03, both=True)
    b.add(hair, coat)
    f = Shape("x", .05)
    f.ell((.13, 1.03, .24), (.13, .17, .1), both=True).ell((0, 1.05, .27), (.17, .13, .1)).ell((0, .87, .32), (.18, .13, .14))
    b.add(f, skin, [(oval((0, .86, .5), (.2, .11, .2)), tint("#E8C2AA"))])
    beard = Shape("x", .03)
    for x, l in ((0, .2), (.08, .17), (.15, .11)):
        beard.cap((x, .79, .28), (x*1.2, .79-l, .33), .07, .035, both=True)
    b.add(beard, tint("#E8823E"))
    for s in (1, -1):
        ft = Shape("x", .02)
        ft.ell((s*.17, .07, .56), (.15, .07, .11))
        for i in range(4):
            ft.cap((s*(.1+i*.055), .06, .62), (s*(.08+i*.065), .05, .72), .035, .03)
        ft.ell((s*.72, .07, .2), (.12, .075, .12))
        for i in range(3):
            ft.cap((s*(.66+i*.06), .06, .26), (s*(.65+i*.065), .05, .36), .035, .03)
        b.add(ft, skin)
    b.eye(f, (.085, 1.05, .38), .048, style="msn")
    for s in (1, -1):
        b.ball(f.snap((.035*s, .93, .46))[0], (.02, .016, .02), INK)
    b.tube([f.snap(p)[0] for p in ((-.11, .84, .44), (0, .815, .46), (.11, .84, .44))], .013, INK, step=.01)
    b.done()


def _rodent(c, coat, eye, belly):
    b, sh = Creature(c, VIEW), Shape("z")
    h = Frame((-.52, .5, 0), (0, 14, 12))
    sh.ell((.1, .42, 0), (.42, .42, .32)).ell((-.2, .42, 0), (.28, .28, .24), k=.12)
    sh.f = h
    sh.ell((0, 0, 0), (.22, .2, .2)).cap((-.1, -.02, 0), (-.32, -.06, 0), .14, .06, k=.08)
    sh.f = Frame()
    b.add(sh, coat, [(oval((-.1, .06, 0), (.5, .12, .3)), belly)])
    feet = Shape("z", .03)
    feet.cap((.22, .06, .24), (-.04, .05, .28), .07, .05, both=True).cap((-.34, .2, .16), (-.42, .05, .18), .06, .045, both=True).ell((-.46, .045, .18), (.07, .04, .05), both=True)
    b.add(feet, PINK)
    ear = Shape("z", .02)
    ear.f = h
    ear.ell((.1, .2, .16), (.15, .17, .06), (0, -30, 0), both=True).cut.ell((.05, .21, .24), (.11, .13, .06), (0, -30, 0), k=.02, both=True)
    b.add(ear, coat, [(oval((.05, .21, .23), (.12, .14, .075), (0, -30, 0), frame=h), PINK), (oval((.05, .21, -.09), (.12, .14, .06), (0, 30, 0), frame=h), PINK)])
    b.tube([(.42, .22, 0), (.66, .1, .02), (.86, .07, .2), (.7, .06, .5), (.3, .055, .66), (-.1, .055, .7), (-.4, .06, .62)], (.07, .06, .055, .05, .045, .035, .02), PINK)
    sh.f = h
    b.eye(sh, (-.12, .06, .14), .055, mat=eye)
    b.ball(h((-.38, -.06, 0)), (.045, .04, .045), tint("#F4788E"))
    sh.f = Frame()
    for s in (1, -1):
        for dy in (.02, -.05):
            b.tube([h((-.28, -.07, .06*s)), h((-.24, -.07+dy*1.5, .3*s))], .009, INK if belly != "white" else "#7A7E9C", step=.008)
    b.done()


@emoji("🐁")
def white_mouse(c): _rodent(c, "white", tint("#D0384C"), "white")

@emoji("🐀")
def rat(c): _rodent(c, tint("#8A8494"), "dark", tint("#C9C4D2"))


@emoji("🐇")
def rabbit_body(c):
    b, sh = Creature(c, VIEW), Shape("z")
    coat = tint("#E6E4F0")
    h = Frame((-.4, .92, 0), (0, 18, 0))
    sh.ell((.18, .42, 0), (.44, .4, .32)).cap((.1, .5, 0), (-.28, .68, 0), .3, .2, k=.12).cap((-.28, .68, 0), h.o, .19, .17)
    sh.ell((.26, .3, .22), (.3, .28, .16), k=.05, both=True)
    sh.f = h
    sh.ell((0, 0, 0), (.24, .22, .21)).ell((-.17, -.06, 0), (.13, .12, .14), k=.08)
    sh.f = Frame()
    for z, dx in ((.13, 0), (-.13, .06)):
        sh.cap((-.26, .5, z), (-.38+dx, .1, z), .1, .065, k=.05).ell((-.42+dx, .06, z), (.1, .055, .07), k=.03)
    sh.cap((.26, .07, .26), (-.06, .06, .28), .085, .07, k=.03, both=True)
    b.add(sh, coat, [(oval((-.3, .5, 0), (.16, .26, .16)), "white")])
    q = _Head(h)
    _long_ears(b, q, coat, PINK, (.06, .12, .08), .56, (.38, 1, .16), .085)
    t = Shape(k=.05)
    fluff(t, (.62, .36, 0), .15, 18, .5)
    b.add(t, "white")
    sh.f = h
    b.eye(sh, (-.13, .05, .15), .052)
    b.ball(h((-.3, -.03, 0)), (.035, .035, .045), tint("#F4788E"))
    b.done()


@emoji("🐿")
def chipmunk(c):
    b, sh = Creature(c, VIEW), Shape("z")
    coat, cream, ink = tint("#D07C34"), tint("#FFF0D2"), tint("#4E3024")
    h = Frame((-.3, 1.0, 0), (0, 22, 0))
    sh.ell((.02, .4, 0), (.34, .4, .3)).cap((0, .55, 0), (-.18, .84, 0), .27, .2, k=.12)
    sh.ell((.0, .24, .2), (.26, .22, .14), k=.05, both=True).cap((.0, .07, .22), (-.28, .06, .24), .075, .06, k=.03, both=True)
    sh.f = h
    sh.ell((0, 0, 0), (.25, .22, .22)).cap((-.12, -.05, 0), (-.28, -.07, 0), .13, .07, k=.08)
    sh.ell((.05, .2, .13), (.05, .1, .07), both=True, k=.03)
    sh.f = Frame()
    st = lambda P: np.abs(np.abs(P[..., 2]) - .14) - .045
    backside = both(above(.3), lambda P: .05 - (P[..., 0] + (P[..., 1]-.4)*.45 - .02), lambda P: P[..., 1] - .95)
    cheek = [stroke([(-.3, .1), (.16, .1)], .075), stroke([(-.26, -.05), (.14, -.04)], .08)]
    b.add(sh, coat, [(oval((-.22, .5, 0), (.2, .36, .18), (0, 0, 14)), cream), (both(st, backside), cream), (both(lambda P: np.abs(np.abs(P[..., 2]) - .225) - .038, backside), ink),
                     (both(lambda P: np.abs(P[..., 2]) - .06, backside), ink), (drawn(union(*cheek), frame=h), cream), (drawn(stroke([(-.24, .035), (.18, .03)], .06), frame=h), ink)])
    arm = Shape("z", .04)
    arm.cap((-.14, .7, .2), (-.38, .58, .19), .085, .06, both=True).cap((-.38, .58, .19), (-.46, .66, .07), .06, .05, both=True)
    b.add(arm, coat)
    nut = Shape()
    nut.ell((-.52, .68, 0), (.1, .1, .1)).cap((-.52, .6, 0), (-.52, .55, 0), .03, .012)
    cup_ = Shape()
    cup_.ell((-.52, .735, 0), (.12, .075, .12)).cap((-.52, .8, 0), (-.52, .85, 0), .02)
    b.add(nut, tint("#E0A050"))
    b.add(cup_, tint("#7A4A28"))
    t = Shape("z", .05)
    pts = [(.24, .16, 0), (.56, .24, 0), (.66, .6, 0), (.56, .98, 0), (.7, 1.26, 0), (.9, 1.2, 0)]
    t.tube(pts, (.09, .19, .21, .2, .19, .1), wide=.9)
    spine, _ = curve(pts, .1)
    b.add(t, tint("#B4622A"), [(both(spots(spine[8:-6]*np.array((1, 1, 0))+np.array((-.06, .0, .21)), .055), above(0, 2)), ink)])
    sh.f = h
    b.eye(sh, (-.1, .05, .16), .052)
    b.ball(h((-.36, -.06, 0)), (.04, .035, .04), "dark")
    b.done()


@emoji("🦫")
def beaver(c):
    b, sh = Creature(c, VIEW), Shape("z")
    coat, light, ink = tint("#8E5630"), tint("#C98F5C"), tint("#4A3A3E")
    h = Frame((-.3, 1.0, 0), (0, 26, 0))
    sh.ell((.08, .42, 0), (.46, .43, .38)).cap((.05, .55, 0), (-.16, .84, 0), .34, .26, k=.12)
    sh.ell((.0, .24, .26), (.27, .23, .15), k=.05, both=True)
    sh.f = h
    sh.ell((0, 0, 0), (.27, .23, .25)).ell((-.2, -.07, 0), (.16, .13, .17), k=.08).ell((.1, .19, .17), (.05, .065, .06), both=True, k=.03)
    sh.f = Frame()
    b.add(sh, coat, [(oval((-.26, .46, 0), (.22, .34, .24)), light), (oval((-.24, -.1, 0), (.16, .12, .22), frame=h), light)])
    tail = Shape()
    tail.plate(affinity.rotate(blob((.3, .12), (.6, .2), (1.0, .2), (1.16, 0), (1.0, -.2), (.6, -.2), (.3, -.12)), 0), .09, (0, .16, .12), (58, 0, 4), bevel=.04)
    tail.cap((.3, .2, 0), (.62, .16, .1), .13, .06)
    g = lambda P: np.minimum(*[np.abs(((P[..., 0]+k*P[..., 1])/.13) % 1 - .5)*.11 - .009 for k in (1, -1)])
    b.add(tail, ink, [(both(g, above(.5, 0)), tint("#7A666A"))])
    p = Shape("z", .03)
    p.cap((-.08, .07, .3), (-.36, .055, .32), .08, .07, both=True).cap((-.18, .68, .28), (-.42, .52, .14), .095, .07, both=True)
    b.add(p, ink, [(above(.61), coat), (both(above(.3), above(-.36, 0)), coat)])
    sh.f = h
    b.eye(sh, (-.14, .07, .16), .05)
    b.ball(h((-.36, .0, 0)), (.055, .05, .075), "dark")
    sh.f = Frame()
    tooth = Shape("z", .005)
    tooth.f = h
    tooth.box((-.3, -.17, .032), (.025, .075, .03), .012, both=True)
    b.add(tooth, "white", step=.01)
    b.done()


@emoji("🦇")
def bat(c):
    b, sh = Creature(c, (0, 0, 0)), Shape("x")
    coat, skin = tint("#6A5A78"), tint("#9A7AA0")
    wing = Shape("x", .02)
    g = Polygon(np.r_[spline([(.08, .16), (.4, .52), (.62, .62)]), spline([(.62, .62), (.9, .34), (.98, -.12)]), spline([(.98, -.12), (.82, -.04), (.7, -.2)])[1:],
                      spline([(.7, -.2), (.56, -.1), (.42, -.32)])[1:], spline([(.42, -.32), (.28, -.2), (.08, -.3)])[1:]]).buffer(0)
    wing.plate(g, .05, (0, 0, -.12), (0, 0, 0), both=True)
    b.add(wing, skin)
    bones = Shape("x", .01)
    for p in ([(.1, .16, -.1), (.4, .52, -.09), (.62, .62, -.09), (.9, .34, -.09), (.98, -.12, -.1)], [(.62, .62, -.09), (.74, .2, -.08), (.7, -.2, -.1)], [(.62, .62, -.09), (.48, .16, -.08), (.42, -.32, -.1)]):
        bones.tube(p, (.045, .035, .015) if len(p) == 3 else (.06, .05, .045, .035, .015), both=True)
    bones.cap((.62, .62, -.09), (.6, .74, -.06), .035, .012, both=True)
    b.add(bones, coat)
    sh.ell((0, -.18, 0), (.23, .32, .2)).ell((0, .24, .06), (.29, .26, .24), k=.06)
    sh.cap((.08, -.44, .04), (.1, -.56, .08), .05, .035, k=.03, both=True)
    inner = point_ears(sh, (.24, .8), (.02, .38), (.3, .3), depth=.14, z=.02, inset=.045, r=.03)
    b.add(sh, coat, [(inner, PINK), (oval((0, -.18, .2), (.15, .22, .2)), tint("#A894B4"))])
    b.ball((0, .19, .31), (.05, .035, .03), tint("#F4788E"))
    b.done()
    k = b.to_canvas(np.array([(0, .28, 0), (1, .28, 0)]))
    face_eyes(c, .115*(k[1, 0]-k[0, 0]), k[0, 1], .36)
    y = b.to_canvas((0, .12, 0))[1]
    c.line(arc(0, y, .1, .05, 200, 340), INK, .03)
    for s in (-1, 1):
        c.flat(poly((s*.075, y-.03), (s*.03, y-.04), (s*.05, y-.11)), WHITE)


@emoji("🦥")
def sloth(c):
    b, sh = Creature(c, (0, 16, 0)), Shape("z", .06)
    coat, pale, ink = tint("#A98A68"), tint("#F3E0BC"), tint("#5E4432")
    branch = Shape()
    branch.tube([(-1.0, .86, 0), (-.4, .8, 0), (.3, .84, 0), (1.0, .76, 0)], (.1, .095, .1, .09)).cap((.55, .82, 0), (.78, 1.02, .05), .05, .035)
    b.add(branch, tint("#8A6A3A"))
    leaf = Shape()
    leaf.plate(drop(.92, 1.0, .16, -70), .05).plate(drop(.74, 1.12, .13, 10), .05)
    b.add(leaf, "green")
    sh.tube([(-.34, -.12, 0), (.1, -.42, 0), (.52, -.16, 0)], (.3, .37, .3))
    for x0, y0, x1, z in ((-.3, .06, -.4, .16), (-.12, .0, -.08, -.18), (.42, .06, .3, .16), (.58, .06, .62, -.18)):
        sh.cap((x0, y0, z), (x1, .62, z), .15, .105)
    b.add(sh, coat, [(oval((.1, -.24, .2), (.32, .12, .3)), tint("#C6A884"))])
    claws = Shape()
    for x, z in ((-.4, .16), (-.08, -.18), (.3, .16), (.62, -.18)):
        for i in (-1, 0, 1):
            claws.tube([(x+i*.06, .66, z*.9), (x+i*.062, .9, .1 if z > 0 else -.1), (x+i*.062, .97, 0)], (.035, .035, .02), n=4)
    b.add(claws, pale)
    h = Shape("x")
    f = h.f = Frame((-.6, -.04, .26), (4, -10, 14))
    h.ell((0, 0, 0), (.33, .3, .24))
    h.f = Frame()
    m = union(ell(0, -.02, .26, .23))
    patch = union(affinity.rotate(ell(.15, .0, .12, .065), -28), affinity.rotate(ell(-.15, .0, .12, .065), 28))
    b.add(h, coat, [(both(drawn(m, frame=f), lambda P: -f.local(P)[..., 2]), pale), (both(drawn(patch, frame=f), lambda P: -f.local(P)[..., 2]), ink)])
    h.f = f
    b.eye(h, (.11, .02, .24), .05, style="msn")
    b.ball(h.snap((0, -.08, .3))[0], (.055, .04, .04), "dark")
    b.tube([h.snap(p)[0] for p in ((-.1, -.14, .22), (0, -.175, .22), (.1, -.14, .22))], .014, INK, step=.01)
    b.done()


@emoji("🦦")
def otter(c):
    b, sh = Creature(c, (20, 8, 0)), Shape("z", .06)
    coat, pale = tint("#8E5E3C"), tint("#E2C096")
    sh.tube([(-.4, .12, 0), (-.05, .1, 0), (.28, .04, 0)], (.28, .33, .25)).tube([(.3, .0, -.05), (.58, .0, -.05), (.8, .08, -.05)], (.14, .09, .04))
    sh.cap((.24, .16, .16), (.44, .32, .2), .13, .09, both=True)
    b.add(sh, coat, [(oval((-.05, .34, .08), (.42, .2, .22)), pale)])
    feet = Shape("z", .03)
    feet.plate(blob((-.07, -.06), (.07, -.06), (.13, .16), (.05, .2), (-.05, .2), (-.13, .16)), .08, (.44, .34, .2), (10, 10, -14)).plate(blob((-.07, -.06), (.07, -.06), (.13, .16), (.05, .2), (-.05, .2), (-.13, .16)), .08, (.46, .34, -.14), (10, 10, -14))
    b.add(feet, tint("#5A3A2A"))
    h = Shape("x")
    f = h.f = Frame((-.56, .44, .14), (6, -8, 6), 1.25)
    h.ell((0, 0, 0), (.32, .28, .26)).ell((.09, -.1, .2), (.13, .1, .1), k=.05, both=True).ell((.27, .16, 0), (.07, .07, .05), k=.03, both=True)
    h.f = Frame()
    b.add(h, coat, [(oval((0, -.13, .25), (.24, .16, .25), frame=f), pale)])
    arms = Shape("z", .04)
    arms.tube([(-.36, .2, .24), (-.12, .38, .34), (.0, .48, .2)], (.1, .085, .07)).tube([(-.3, .3, -.2), (-.1, .42, -.1), (.02, .46, .04)], (.09, .08, .07))
    b.add(arms, coat)
    shell = Shape()
    shell.plate(union(ell(.08, .54, .13, .11)), .1, (0, 0, .16), dome=.04)
    b.add(shell, tint("#F2A890"))
    h.f = f
    b.eye(h, (.12, .05, .24), .052, style="msn")
    b.ball(h.snap((0, -.03, .32))[0], (.06, .042, .04), "dark")
    b.tube([h.snap(p)[0] for p in ((-.1, -.13, .3), (-.05, -.16, .32), (0, -.11, .34), (.05, -.16, .32), (.1, -.13, .3))], .013, INK, step=.01)
    for s in (1, -1):
        for dy in (.03, -.05):
            b.tube([h.snap((.15*s, -.1+dy*.5, .28))[0], h.f((.42*s, -.1+dy*2, .24))], .009, "#FFF4E0", step=.008)
    sea = Shape()
    sea.ell((-.05, -.1, .06), (1.04, .14, .66))
    a = np.linspace(0, 2*math.pi, 60, endpoint=False)
    b.add(sea, "water", [(both(either(near_line(np.c_[-.05+.84*np.cos(a), 0*a-.02, .06+.5*np.sin(a)], .035)), above(0, 2), lambda P: np.sin(P[..., 0]*9)-.45), "white")])
    b.done()


@emoji("🦘")
def kangaroo(c):
    b, sh = Creature(c, VIEW), Shape("z")
    coat, cream, dark = tint("#C8834A"), tint("#F8E0BC"), tint("#6A4030")
    h = Frame((-.3, 1.36, 0), (0, 16, 0))
    sh.ell((.16, .52, 0), (.33, .36, .25)).cap((.08, .62, 0), (-.18, 1.0, 0), .28, .16, k=.12).cap((-.18, 1.0, 0), h.o, .14, .12, k=.08)
    sh.tube([(.36, .42, 0), (.66, .16, 0), (1.0, .06, 0), (1.3, .08, 0)], (.19, .13, .09, .05), k=.08)
    for z, dx in ((.19, 0), (-.19, .06)):
        sh.cap((.2+dx, .46, z), (-.1+dx, .32, z*1.1), .22, .12, k=.05).cap((-.1+dx, .32, z*1.1), (.14+dx, .1, z*1.1), .1, .07, k=.03).cap((.14+dx, .06, z*1.1), (-.3+dx, .05, z*1.15), .07, .06, k=.03)
        sh.cap((-.16, .96, z*.75), (-.36, .74, z*.8), .09, .06, k=.04).cap((-.36, .74, z*.8), (-.5, .82, z*.7), .055, .05, k=.03)
    sh.f = h
    sh.ell((0, 0, 0), (.18, .17, .16)).cap((-.08, -.04, 0), (-.3, -.1, 0), .115, .07, k=.07)
    sh.f = Frame()
    b.add(sh, coat, [(oval((-.24, .66, 0), (.24, .42, .2), (0, 0, 24)), cream), (oval((-.26, -.16, 0), (.18, .09, .2), frame=h), cream), (oval((1.35, .08, 0), (.2, .2, .2)), dark),
                     (spots([(-.52, .83, .13), (-.52, .83, -.13)], .07), dark)])
    q = _Head(h)
    _long_ears(b, q, coat, PINK, (.05, .1, .08), .32, (.12, 1, .24), .065)
    joey = Shape()
    j = joey.f = Frame((-.24, .72, .2), (0, 30, 0), 1.25)
    joey.ell((0, 0, 0), (.13, .12, .11)).cap((-.05, -.03, 0), (-.16, -.05, 0), .07, .045, k=.04).cap((.03, .08, .06), (.05, .22, .1), .035, .015, k=.02, both=True)
    b.add(joey, tint("#DDA060"))
    b.eye(joey, (-.09, .02, .08), .028)
    b.ball(j((-.2, -.05, 0)), .024, "dark")
    rim_ = Shape()
    rim_.ell((-.12, .5, .13), (.24, .17, .2)).cut.box((-.1, .74, .1), (.5, .14, .5), .02, (0, 0, 10), k=.03)
    b.add(rim_, cream)
    sh.f = h
    b.eye(sh, (-.1, .04, .12), .042)
    b.ball(h((-.36, -.08, 0)), (.045, .04, .05), "dark")
    b.done()


@emoji("🐾")
def paws(c):
    ink = tint("#4A4654")
    for x, y, rot in ((-.44, .42, 12), (.42, -.36, 12)):
        with c.at(x, y, .56, rot):
            c.puff(blob((0, .1), (.34, -.12), (.56, -.52), (.3, -.74), (0, -.64), (-.3, -.74), (-.56, -.52), (-.34, -.12)), ink, .5)
            for tx, ty, rx, ry, a in ((-.7, .02, .18, .25, 24), (-.29, .5, .2, .29, 8), (.29, .5, .2, .29, -8), (.7, .02, .18, .25, -24)):
                c.puff(ell(tx, ty, rx, ry, a), ink, .7)

# ---------------------------------------------------------------- birds

BEAK = tint("#F59A24")
LEG = tint("#F0902A")


def _bird_legs(b, x, y, z=.12, mat=LEG, r=.035, toes=.17, dx=(-.03, .25), lean=0):
    for s, d in zip((1, -1), dx):
        f = Shape("z", .02)
        q = (x+d-lean, .04, z*s)
        f.cap((x+d, y, z*s), q, r)
        for a in (0, 38, -38, 180):
            l = toes*(.55 if a == 180 else 1)
            f.cap(q, (q[0]-l*math.cos(math.radians(a)), .025, q[2]+l*math.sin(math.radians(a))), r*.95, r*.7)
        b.add(f, mat, step=.014)


def _beak(b, h, at, tip, r, mat=BEAK, hook=0.0, split=None, flat=1.0):
    """Cone beak in head coordinates; hook bends the tip down; split adds a darker lower half."""
    s = Shape("z", .02)
    s.f = h
    a, t = np.array(at, float), np.array(tip, float)
    s.tube([a, (a+t)/2 + (0, .02, 0), t - (0, hook, 0)], (r, r*.68, r*.16), wide=flat)
    d = t - a
    n = np.array((-d[1], d[0], 0))/np.linalg.norm(d)*-1
    marks = [(lambda P: -((h.local(P)-a)@n - .0*r) if n[1] < 0 else ((h.local(P)-a)@n), split)] if split else []
    b.add(s, mat, marks, step=.013)
    return s


def _feathers(b, tips, root, mat, width=.1, depth=.05, z=0.0, tilt=0.0, marks=(), f=None, both_=False, step=.016, flame=0.0):
    """Fan of long feathers from one point to each tip, overlapping."""
    s = Shape("z", .012)
    if f:
        s.f = f
    for i, t in enumerate(tips):
        p, q = np.array(root[i] if np.ndim(root) == 2 else root, float), np.array(t, float)
        d = q - p
        l, ang = np.linalg.norm(d), math.degrees(math.atan2(d[1], d[0]))
        g = blob((0, width*.35), (l*.45, width*.5), (l*.85, width*.42), (l, 0), (l*.85, -width*.42), (l*.45, -width*.5), (0, -width*.35))
        if flame:                                        # a licking tongue of fire instead
            e = flame if isinstance(flame, float) else flame[i]
            g = blob((0, width*.35), (l*.4, width*.55), (l*.7, width*(.45+e)), (l, width*e*2.2), (l*.84, width*(e-.35)), (l*.45, -width*.55), (0, -width*.35))
        s.plate(affinity.translate(affinity.rotate(g, ang, origin=(0, 0)), *p), depth, (0, 0, z + tilt*i), both=both_)
    b.add(s, mat, marks, step)
    return s


def _wing_fold(b, at, size, mat, rot=0, z=.2, rows=((0, None),), tip=1.0):
    """Folded wing lying on a side view body: teardrop pointing back and down."""
    w, h = size
    g = blob((-.5*w, .12*h), (-.2*w, .5*h), (.2*w, .32*h), (.62*w*tip, -.12*h), (.2*w, -.42*h), (-.28*w, -.36*h))
    for s in (1, -1):
        s_ = Shape()
        s_.plate(affinity.rotate(g, rot, origin=(0, 0)), .1, (*at, s*z), (0, 6*s, 0), dome=.05*s)
        b.add(s_, mat, [(both(drawn(affinity.translate(affinity.rotate(g.intersection(rbox(x*w, -h, 2*w, h, .001)), rot, origin=(0, 0)), *at))), m) for x, m in rows if m])


def _round_bird_face(c, coat, marks, look=26):
    """Big round head in near profile, facing left."""
    b, sh = Creature(c, (4, look, 0)), Shape("z")
    sh.ell((.1, 0, 0), (.72, .72, .66)).ell((.2, -.2, 0), (.7, .58, .62), k=.15)
    b.add(sh, coat, marks)
    return b, sh


@emoji("🐤")
def chick_face(c):
    b, sh = _round_bird_face(c, "yellow", [])
    _beak(b, Frame(), (-.56, -.08, 0), (-1.0, -.2, 0), .24, BEAK, .04, tint("#D9701A"))
    b.eye(sh, (-.3, .16, .55), .125, style="msn")
    b.add(Shape(k=.04).tube([(.1, .66, 0), (.14, .84, 0), (.28, .92, 0)], (.07, .06, .02)).tube([(.08, .66, 0), (.02, .84, 0), (-.08, .94, 0)], (.07, .06, .02)), "yellow")
    b.done()


@emoji("🐦")
def bird_face(c):
    b, sh = _round_bird_face(c, tint("#6FA8D8"), [(both(oval((-.42, -.26, .2), (.42, .42, .7)), below(-.0)), tint("#F7D9B8"))])
    _beak(b, Frame(), (-.56, -.04, 0), (-1.02, -.14, 0), .19, tint("#5E6484"), .04, tint("#454A66"))
    b.eye(sh, (-.3, .18, .55), .13, style="msn")
    b.add(Shape(k=.04).tube([(.1, .64, 0), (.22, .86, 0), (.44, .9, 0)], (.12, .08, .02)), tint("#6FA8D8"))
    b.done()


@emoji("🐧")
def penguin(c):
    ink = tint("#383A4A")
    b, sh = _round_bird_face(c, ink, [(either(oval((-.34, -.12, .4), (.4, .56, .46)), oval((-.34, -.12, -.4), (.4, .56, .46))), "white"), (oval((.36, .05, .6), (.14, .3, .3)), "gold")])
    _beak(b, Frame(), (-.56, -.02, 0), (-1.06, -.2, 0), .18, tint("#4A4A5E"), .05, BEAK)
    b.eye(sh, (-.32, .14, .54), .12, style="msn")
    b.done()


@emoji("🐔")
def chicken_face(c):
    b, sh = _round_bird_face(c, "white", [(either(oval((-.36, .08, .5), (.27, .3, .3)), oval((-.36, .08, -.5), (.27, .3, .3))), "red")])
    _beak(b, Frame(), (-.54, -.08, 0), (-1.0, -.24, 0), .2, "gold", .04, BEAK)
    comb = Shape(k=.03)
    for x, y, r in ((-.34, .62, .13), (-.1, .76, .17), (.18, .78, .17), (.44, .66, .13)):
        comb.cap((x*.8, .5, 0), (x, y, 0), .13, r, wide=.6)
    b.add(comb, "red")
    w = Shape(k=.04)
    w.cap((-.5, -.3, .08), (-.52, -.68, .14), .09, .14, both=True, wide=.7)
    b.add(w, "red")
    b.eye(sh, (-.34, .14, .54), .115, style="msn")
    b.done()


def _chick(c, legs=True):
    """Front view chick; returns the creature before it is fitted."""
    b, sh = Creature(c, (6, 0, 0)), Shape("x", .06)
    sh.ell((0, .5, 0), (.44, .4, .38)).ell((0, 1.06, .02), (.36, .35, .34), k=.05)
    b.add(sh, "yellow")
    w = Shape("x", .02)
    w.plate(blob((.3, .74), (.6, .78), (.86, .6), (.74, .52), (.78, .4), (.62, .42), (.58, .3), (.4, .42)), .12, (0, 0, .0), (0, 14, 0), both=True)
    b.add(w, "sun")
    tuft = Shape("x", .02)
    tuft.tube([(0, 1.34, 0), (-.03, 1.48, 0), (-.13, 1.54, 0)], (.06, .045, .015)).tube([(.02, 1.34, 0), (.06, 1.46, 0), (.16, 1.48, 0)], (.055, .04, .015))
    b.add(tuft, "yellow")
    bk = Shape("x", .01)
    bk.f = Frame((0, 1.0, .33), (0, 90, 0))
    bk.tube([(.05, .0, 0), (-.08, .0, 0), (-.19, -.03, 0)], (.1, .07, .015))
    b.add(bk, BEAK, [(below(.985), tint("#D9701A"))], step=.013)
    if legs:
        for s in (1, -1):
            f = Shape("x", .02)
            f.cap((s*.17, .22, .02), (s*.18, .04, .04), .045)
            for a in (-36, 0, 36):
                f.cap((s*.18, .035, .04), (s*.18+.18*math.sin(math.radians(a)), .03, .04+.2*math.cos(math.radians(a))), .04, .03)
            b.add(f, BEAK)
    b.eye(sh, (.15, 1.12, .3), .066, style="msn")
    return b


@emoji("🐥")
def chick(c): _chick(c).done()


@emoji("🐣")
def hatching(c):
    b = _chick(c, False)
    e = Shape("x", .02)
    e.ell((0, .32, 0), (.72, .66, .6)).cut.ell((0, .32, 0), (.66, .6, .54), k=.01)
    zig = poly((-1.2, 1.4), (-1.2, .6), *[(x, .42 if i % 2 else .62) for i, x in enumerate(np.linspace(-.84, .84, 11))], (1.2, .6), (1.2, 1.4))
    e.cut.plate(zig, 3, bevel=.01, k=.015)
    b.add(e, tint("#FBF6EA"), [(both(drawn(union(stroke([(.16, .5), (.08, .32), (.2, .2), (.12, .06)], .022), stroke([(-.42, .45), (-.36, .28), (-.46, .18)], .022))), above(0, 2)), tint("#B8AC98"))])
    b.done()


@emoji("🐓")
def rooster(c):
    b, sh = Creature(c, VIEW), Shape("z")
    coat, gold_, teal = "white", tint("#F2A83A"), tint("#2F7A6A")
    h = Frame((-.34, 1.24, 0), (0, 14, 0))
    sh.ell((.06, .62, 0), (.44, .33, .29)).cap((-.14, .72, 0), h.o, .27, .16, k=.12).cap((.3, .7, 0), (.52, .9, 0), .2, .1, k=.1)
    sh.f = h
    sh.ell((0, .02, 0), (.18, .18, .165))
    sh.f = Frame()
    b.add(sh, coat, [(oval((-.1, .05, 0), (.13, .12, .3), frame=h), "red")])
    tips = [(.72, 1.52, 0), (.92, 1.42, 0), (1.08, 1.22, 0), (1.14, .98, 0), (1.06, .78, 0)]
    for z, m in ((.05, teal), (-.05, teal)):
        t = Shape("z", .02)
        for i, (x, y, _) in enumerate(tips):
            t.tube([(.4, .84, z), (.5+.07*i, 1.2-.09*i, z*1.2), (x, y-.02, z*1.6), (x+.1, y-.22, z*2)], (.09, .085, .08, .015))
        b.add(t, m)
    _wing_fold(b, (.12, .62), (.62, .42), tint("#DDE2F2"), -4, .25)
    q = h
    _beak(b, q, (-.13, -.0, 0), (-.34, -.05, 0), .075, "gold", .02)
    comb = Shape("z", .02)
    comb.f = q
    for x, y, r in ((-.13, .2, .055), (-.02, .27, .07), (.1, .24, .06), (.17, .14, .045)):
        comb.cap((x*.7, .1, 0), (x, y, 0), .06, r)
    comb.cap((-.13, -.1, .03), (-.14, -.27, .045), .04, .065, both=True)
    b.add(comb, "red")
    _bird_legs(b, .04, .36)
    sh.f = h
    b.eye(sh, (-.09, .05, .14), .042)
    b.done()


@emoji("🦃")
def turkey(c):
    b, sh = Creature(c, (8, 34, 0)), Shape("z")
    brown, dark, tan = tint("#8A4A34"), tint("#5C3026"), tint("#E2A562")
    h = Frame((-.52, 1.0, 0), (0, 10, 0))
    fan = Shape("z", .012)
    f = Frame((.3, .6, 0), (0, 74, 0))
    fan.f = f
    for i, a in enumerate(np.linspace(-18, 198, 13)):
        g = affinity.rotate(affinity.translate(capsule((.2, 0), (.82, 0), .06, .15), 0, 0), a, origin=(0, 0))
        fan.plate(g, .08, (0, 0, .02*(i % 2)))
    rad = lambda P: np.hypot(*np.moveaxis(f.local(P)[..., :2], -1, 0))
    b.add(fan, brown, [(lambda P: np.abs(rad(P)-.74)-.05, tan), (lambda P: .88 - rad(P), "cream")])
    sh.ell((.0, .5, 0), (.44, .42, .4)).cap((-.2, .66, 0), (-.46, .82, 0), .24, .11, k=.1)
    b.add(sh, brown, [(lambda P: np.maximum(np.abs(((P[..., 0]-.4*P[..., 1])/.13) % 1 - .5)*.13-.022, .36-P[..., 1]), dark)])
    head = Shape("z", .05)
    head.cap((-.44, .8, 0), h.o, .1, .1)
    head.f = h
    head.ell((0, .02, 0), (.15, .15, .14))
    b.add(head, tint("#8FB2E4"))
    w = Shape("z", .02)
    w.f = h
    w.tube([(-.12, .06, .0), (-.2, .0, .06), (-.17, -.2, .08), (-.13, -.32, .06)], (.035, .045, .055, .035)).ell((-.03, -.2, 0), (.09, .13, .08))
    b.add(w, "red")
    _beak(b, h, (-.12, .0, 0), (-.29, -.03, 0), .06, "gold", .02)
    _wing_fold(b, (.06, .48), (.56, .42), dark, -6, .36)
    _bird_legs(b, .0, .2, .15, toes=.2)
    head.f = h
    b.eye(head, (-.07, .06, .12), .04)
    b.done()


@emoji("🕊")
def dove(c):
    b, sh = Creature(c, (6, 14, 0)), Shape("z")
    pale = tint("#DCE4F6")
    h = Frame((-.52, .34, 0), (0, 10, 0))
    sh.ell((-.02, .0, 0), (.44, .24, .22), (0, 0, -28)).cap((-.2, .12, 0), h.o, .19, .15, k=.1)
    sh.f = h
    sh.ell((0, .02, 0), (.18, .17, .16))
    sh.f = Frame()
    _feathers(b, [(.2, 1.0, 0), (.42, .98, 0), (.6, .84, 0), (.7, .64, 0), (.7, .44, 0), (.62, .26, 0)], (-.06, .1, 0), pale, .27, .05, -.2, .012)
    b.add(sh, "white")
    _feathers(b, [(.84, -.36, 0), (.8, -.54, 0), (.68, -.68, 0), (.5, -.72, 0)], (.22, -.2, 0), "white", .24, .05, -.02, .02)
    _feathers(b, [(-.3, 1.08, 0), (-.08, 1.12, 0), (.13, 1.04, 0), (.3, .88, 0), (.42, .68, 0), (.48, .48, 0)], (-.14, .02, 0), "white", .28, .06, .22, .014)
    _beak(b, h, (-.13, -.0, 0), (-.32, -.05, 0), .06, BEAK, .01)
    tw = Shape()
    tw.tube([h((-.24, -.1, .06)), h((-.3, .0, .06)), h((-.4, .22, .06)), h((-.38, .46, .06))], .018)
    b.add(tw, tint("#7A5A32"))
    leaf = Shape("z", .005)
    for x, y, a in ((-.4, .24, 60), (-.33, .16, -40), (-.41, .4, 70), (-.36, .34, -42), (-.38, .47, 5), (-.32, .06, 78)):
        g = affinity.translate(affinity.rotate(drop(0, .1, .13), a, origin=(0, 0)), *(h((x, y, .06))[:2]))
        leaf.plate(g, .045, (0, 0, h((x, y, .06))[2]))
    b.add(leaf, "green")
    sh.f = h
    b.eye(sh, (-.09, .05, .13), .036)
    b.done()


@emoji("🦅")
def eagle(c):
    b, sh = Creature(c, (6, 14, 0)), Shape("z")
    brown, dark = tint("#6E4630"), tint("#4E3024")
    h = Frame((-.56, .3, 0), (0, 14, 0))
    sh.ell((-.02, .0, 0), (.44, .26, .24), (0, 0, -32)).cap((-.2, .12, 0), h.o, .21, .17, k=.1)
    sh.f = h
    sh.ell((0, .02, 0), (.2, .185, .18))
    sh.f = Frame()
    _feathers(b, [(-.12, 1.08, 0), (.1, 1.06, 0), (.3, .98, 0), (.44, .84, 0), (.5, .64, 0)], (-.1, .14, 0), dark, .2, .05, -.22, .012)
    b.add(sh, brown, [(lambda P: np.linalg.norm(h.local(P)-(-.02, .02, 0), axis=-1) - .235, "white")])
    _feathers(b, [(.8, -.3, 0), (.8, -.48, 0), (.7, -.62, 0), (.54, -.7, 0)], (.22, -.18, 0), "white", .24, .06, -.02, .02)
    _feathers(b, [(.34, 1.1, 0), (.58, 1.06, 0), (.78, .94, 0), (.9, .76, 0), (.92, .56, 0), (.84, .38, 0), (.68, .24, 0)], (-.16, .04, 0), dark, .23, .06, .22, .012)
    cov = Shape("z", .02)
    cov.plate(blob((-.26, .1), (-.06, .4), (.24, .66), (.5, .72), (.5, .5), (.4, .26), (.14, .02), (-.1, -.08)), .1, (0, 0, .3), bevel=.045)
    b.add(cov, brown)
    _beak(b, h, (-.13, .0, 0), (-.36, -.02, 0), .095, "gold", .13)
    for x, z in ((-.14, .14), (.02, -.1)):
        t = Shape("z", .02)
        t.cap((x+.06, -.22, z), (x-.06, -.44, z), .1, .04)
        b.add(t, brown)
        t = Shape("z", .015)
        for a in (-30, 5, 40):
            r = math.radians(200+a)
            t.tube([(x-.06, -.44, z), (x-.06+.13*math.cos(r), -.46+.1*math.sin(r), z+.05*(a/40)), (x-.06+.18*math.cos(r), -.58+.12*math.sin(r), z+.06*(a/40))], (.04, .035, .012), n=4)
        b.add(t, "gold", step=.014)
    sh.f = h
    b.eye(sh, (-.1, .05, .15), .042)
    b.tube([sh.snap(p)[0] for p in ((-.18, .075, .1), (-.1, .115, .15), (.0, .115, .18))], .016, dark, step=.01)
    b.done()


def _waterbird(b, coat, marks, h, body=(.5, .32, .3), neck=((-.3, .5), (-.42, .8)), neck_r=(.17, .11, .11), head_r=.17, y=.5, tail=(.62, .16)):
    """Duck, goose, swan, flamingo: oval body, tail wedge, tube neck through the given points, round head at frame h."""
    sh = Shape("z")
    sh.ell((.1, y, 0), body).cap((.1+body[0]*.6, y+.02, 0), (.1+tail[0], y+tail[1], 0), body[1]*.6, .035, k=.1, wide=.9)
    sh.tube([*[(px, py, 0) for px, py in neck], h.o], neck_r, k=.12)
    sh.f = h
    sh.ell((0, 0, 0), (head_r*1.08, head_r, head_r*.95))
    sh.f = Frame()
    if coat:
        b.add(sh, coat, marks)
    return sh


@emoji("🦆")
def duck(c):
    b = Creature(c, VIEW)
    h = Frame((-.42, 1.06, 0), (0, 16, 0))
    green, brown, grey, blue = tint("#2F8F5B"), tint("#8A4A30"), tint("#E3E3EC"), tint("#3C62C8")
    sh = _waterbird(b, None, (), h, (.52, .33, .31), ((-.28, .56), (-.38, .82)), (.22, .15, .15), .21, .54, (.68, .2))
    b.add(sh, grey, [(oval((-.3, .5, 0), (.28, .36, .4)), brown), (lambda P: np.abs(P[..., 1]+.25*P[..., 0]-.74)-.035, "white"),
                     (lambda P: np.maximum(.775-(P[..., 1]+.25*P[..., 0]), P[..., 0]+.2), green), (oval((.72, .72, 0), (.2, .14, .3)), tint("#4A3A38"))])
    _wing_fold(b, (.2, .56), (.74, .4), tint("#B79C86"), 6, .27, ((.12, blue), (.3, tint("#6E4A3A"))))
    bill = Shape("z", .03)
    bill.f = h
    bill.tube([(-.15, -.03, 0), (-.3, -.07, 0), (-.42, -.06, 0)], (.1, .075, .075), wide=1.15)
    bill.f = Frame()
    b.add(bill, "gold")
    _bird_legs(b, .08, .3, .14, LEG, .04, .2)
    sh.f = h
    b.eye(sh, (-.1, .05, .15), .048)
    b.done()


@emoji("🪿")
def goose(c):
    b = Creature(c, VIEW)
    h = Frame((-.44, 1.34, 0), (0, 16, 0))
    sh = _waterbird(b, "white", (), h, (.52, .34, .32), ((-.26, .58), (-.4, .78), (-.34, 1.1)), (.24, .15, .115, .12), .175, .54, (.7, .2))
    _wing_fold(b, (.2, .56), (.76, .42), tint("#DDE3F4"), 6, .28, ((.2, tint("#B9C3DE")),))
    _beak(b, h, (-.12, -.01, 0), (-.38, -.06, 0), .095, LEG, .0, flat=.95)
    _bird_legs(b, .08, .3, .14, LEG, .045, .2)
    sh.f = h
    b.eye(sh, (-.08, .045, .13), .042)
    b.done()


@emoji("🦢")
def swan(c):
    b = Creature(c, (10, 22, 0))
    h = Frame((-.52, 1.16, 0), (0, 12, 0))
    sh = _waterbird(b, "white", (), h, (.62, .34, .38), ((-.34, .5), (-.56, .62), (-.4, .92), (-.36, 1.16)), (.2, .13, .1, .1, .11), .15, .38, (.78, .26))
    for z in (.3, -.3):
        _feathers(b, [(.98, .92, 0), (.96, .74, 0), (.9, .58, 0), (.8, .44, 0)], (-.18, .42, 0), tint("#EEF1FC") if z > 0 else "white", .34, .1, z, -.012*np.sign(z))
    _beak(b, h, (-.12, -.02, 0), (-.36, -.09, 0), .065, LEG)
    k = Shape("z", .02)
    k.f = h
    k.ell((-.14, .03, 0), (.065, .065, .06)).cap((-.12, .02, .07), (-.06, .04, .125), .025, .015, both=True)
    b.add(k, "dark")
    sh.f = h
    b.eye(sh, (-.055, .045, .13), .03)
    b.done()


@emoji("🦩")
def flamingo(c):
    b = Creature(c, VIEW)
    pink, deep = tint("#F98AA0"), tint("#E85A7E")
    h = Frame((-.42, 1.62, 0), (0, 14, 0))
    sh = _waterbird(b, pink, (), h, (.34, .23, .22), ((-.12, .92), (-.36, .98), (-.42, 1.2), (-.2, 1.4), (-.24, 1.62)), (.14, .1, .08, .075, .08, .09), .125, .9, (.56, -.04))
    _wing_fold(b, (.2, .9), (.58, .34), deep, -8, .19, ((.36, tint("#4A2A3A")),))
    bill = Shape("z", .02)
    bill.f = h
    bill.tube([(-.09, -.01, 0), (-.22, -.04, 0), (-.28, -.17, 0)], (.07, .06, .025))
    b.add(bill, "cream", [(lambda P: h.local(P)[..., 1] + .09, "dark")], step=.013)
    leg = Shape("z", .02)
    leg.cap((.12, .72, .07), (.12, .04, .04), .036)
    for a in (0, 34, -34):
        leg.cap((.12, .035, .04), (.12-.17*math.cos(math.radians(a)), .025, .04+.17*math.sin(math.radians(a))), .034, .026)
    leg.cap((.12, .74, -.07), (-.2, .56, -.02), .036).cap((-.2, .56, -.02), (.14, .42, -.0), .034).cap((.14, .42, .0), (.24, .38, .0), .034, .026)
    b.add(leg, deep, step=.014)
    sh.f = h
    b.eye(sh, (-.055, .035, .11), .034)
    b.done()


@emoji("🦉")
def owl(c):
    b, sh = Creature(c, (6, -14, 0)), Shape("x", .06)
    brown, cream, dark = tint("#9A6640"), tint("#F6E2BE"), tint("#6A4028")
    sh.ell((0, .54, 0), (.46, .52, .38)).ell((0, 1.1, .02), (.46, .36, .36), k=.1)
    sh.cap((.26, 1.32, .02), (.42, 1.56, .04), .13, .02, both=True, k=.06)
    chest = [ell(x, y, .035, .05) for y, n in ((.78, 3), (.62, 4), (.46, 3), (.3, 2)) for x in (np.arange(n)-(n-1)/2)*.17]
    disc = union(ell(.19, 1.12, .23, .24), ell(-.19, 1.12, .23, .24))
    b.add(sh, brown, [(both(drawn(ell(0, .54, .34, .42)), above(0, 2)), cream), (both(drawn(union(*chest)), above(0, 2)), brown), (both(drawn(disc), above(.02, 2)), cream)])
    w = Shape("x", .02)
    w.plate(blob((.34, .92), (.5, .84), (.62, .5), (.52, .08), (.4, .22), (.36, .5)), .16, (0, 0, .06), (0, 24, 0), both=True, dome=.06)
    b.add(w, dark)
    for s in (1, -1):
        p, n = sh.snap((.18*s, 1.12, .4))
        A = b._screen_axes(n)
        b.ball(p, (.155, .155, .05), "gold", A)
        b.ball(p + A@np.array((0, 0, .03)), (.095, .1, .04), INK, A)
        b.ball(p + A@np.array((-.035, .04, .062)), (.032, .032, .014), WHITE, A, 9)
        f = Shape("x", .01)
        for a in (-26, 0, 26):
            f.cap((s*.18, .05, .22), (s*.18+.13*math.sin(math.radians(a)), .035, .22+.16*math.cos(math.radians(a))), .05, .03)
        b.add(f, "gold")
    bk = Shape("x", .01)
    bk.tube([(0, 1.06, .36), (0, 1.0, .46), (0, .9, .46)], (.075, .06, .012))
    b.add(bk, "gold", step=.013)
    b.tube([(-.36, 1.36, .28), (-.14, 1.28, .38), (0, 1.2, .41), (.14, 1.28, .38), (.36, 1.36, .28)], (.03, .045, .05, .045, .03), dark)
    b.done()


@emoji("🦤")
def dodo(c):
    b, sh = Creature(c, VIEW), Shape("z")
    coat, skin, pale = tint("#9C8272"), tint("#E9C0A4"), tint("#F0E6E0")
    h = Frame((-.44, 1.2, 0), (0, 14, 0))
    sh.ell((.12, .62, 0), (.5, .42, .38)).tube([(-.2, .74, 0), (-.42, .86, 0), h.o], (.26, .17, .15), k=.12)
    sh.f = h
    sh.ell((0, .02, 0), (.21, .2, .18))
    sh.f = Frame()
    b.add(sh, coat, [(oval((-.16, -.0, 0), (.22, .2, .3), frame=h), skin), (oval((-.24, .5, 0), (.24, .3, .26)), tint("#C2AC9C"))])
    bill = Shape("z", .03)
    bill.f = h
    bill.tube([(-.14, -.02, 0), (-.36, -.04, 0), (-.54, -.08, 0), (-.56, -.26, 0)], (.13, .1, .135, .02), wide=.85)
    b.add(bill, tint("#C9CC6A"), [(lambda P: h.local(P)[..., 0] + .42, tint("#8E9440"))])
    w = Shape("z", .02)
    for x, y, r in ((.1, .62, .13), (.24, .56, .11), (.34, .48, .08)):
        w.cap((x-.06, y+.06, .36), (x+.08, y-.12, .4), r, .05)
    b.add(w, pale)
    t = Shape("z", .04)
    fluff(t, (.66, .92, 0), (.17, .17, .15), 18, .5)
    b.add(t, pale)
    _bird_legs(b, .08, .3, .17, tint("#E0A04A"), .06, .2)
    sh.f = h
    b.eye(sh, (-.08, .06, .15), .046)
    b.done()


@emoji("🪶")
def feather(c):
    b = Creature(c, (0, 0, -42))
    s = Shape()
    vane = Polygon(np.r_[spline([(0, -.5), (-.24, -.28), (-.3, .2), (-.22, .7), (.04, 1.08)]), spline([(.04, 1.08), (.24, .7), (.27, .2), (.2, -.26), (0, -.5)])[1:]]).buffer(0)
    for x, y, a in ((-.3, .38, 28), (.27, .02, -30), (-.28, -.12, 26), (.24, .55, -34)):
        vane = vane.difference(affinity.rotate(poly((x*.25, y), (x*1.5, y+.09), (x*1.5, y-.03), r=.004), 0))
    s.plate(vane.buffer(-.01).buffer(.01), .13, bevel=.06)
    dn = Shape(k=.03)
    for x, y in ((-.1, -.46), (.1, -.48), (-.16, -.36), (.15, -.38), (-.06, -.58), (.07, -.6)):
        dn.ell((x, y, 0), (.1, .1, .07))
    b.add(dn, "white")
    dark = tint("#6E4A36")
    bars = [(both(drawn(union(*[poly((-.5, y+.1), (0, y-.05), (.5, y+.1), (.5, y+.22), (0, y+.08), (-.5, y+.22)) for y in (-.2, .12, .44, .76)])),), dark)]
    b.add(s, tint("#D8A878"), bars)
    b.tube([(0, -.98, .0), (0, -.4, .06), (0, .4, .07), (.03, .95, .05)], (.035, .035, .028, .012), "cream")
    b.done()


@emoji("🦚")
def peacock(c):
    b = Creature(c, (0, 0, 0))
    green, teal, blue, gold_ = tint("#3FA060"), tint("#1F7F86"), tint("#3860D8"), tint("#F0C040")
    fan = Shape("x", .012)
    tips = []
    for r, n, z, a0 in ((.92, 13, -.3, -8), (.68, 10, -.2, 0), (.44, 7, -.1, 10)):
        for a in np.linspace(a0, 180-a0, n):
            t = math.radians(a)
            p = (r*math.cos(t), r*math.sin(t))
            fan.plate(capsule((0, 0), p, .05, .125 if r > .5 else .115), .07, (0, 0, z))
            tips.append((*p, z))
    q = np.array(tips)
    from scipy.spatial import cKDTree
    tree = cKDTree(q)
    d = lambda P: tree.query(P)[0]
    b.add(fan, green, [(lambda P: d(P)-.09, gold_), (lambda P: d(P)-.068, teal), (lambda P: d(P)-.04, blue)])
    sh = Shape("x", .06)
    sh.ell((0, -.36, .14), (.24, .32, .22)).tube([(0, -.16, .14), (0, .08, .18), (0, .26, .22)], (.17, .1, .1)).ell((0, .3, .24), (.13, .125, .13))
    b.add(sh, blue)
    for x in (-.09, 0, .09):
        b.tube([(0, .4, .22), (x*1.2, .54, .22)], .012, blue)
        b.ball((x*1.25, .56, .22), .032, gold_)
    bk = Shape("x", .01)
    bk.cap((0, .27, .36), (0, .24, .47), .045, .012)
    b.add(bk, "gold", step=.012)
    for s in (1, -1):
        f = Shape("x", .01)
        f.cap((s*.1, -.62, .14), (s*.11, -.86, .16), .03)
        for a in (-34, 0, 34):
            f.cap((s*.11, -.87, .16), (s*.11+.1*math.sin(math.radians(a)), -.9, .24), .03, .022)
        b.add(f, BEAK)
    b.eye(sh, (.055, .33, .36), .032, style="msn")
    b.done()


@emoji("🦜")
def parrot(c):
    b, sh = Creature(c, VIEW), Shape("z")
    green, yel, red, blue = tint("#5FBF45"), tint("#FFD23A"), tint("#EC4632"), tint("#3C78DC")
    h = Frame((-.3, 1.2, 0), (0, 18, 0))
    sh.ell((.02, .62, 0), (.34, .46, .29), (0, 0, 24)).cap((-.1, .86, 0), h.o, .28, .24, k=.1)
    sh.f = h
    sh.ell((0, .03, 0), (.27, .26, .24))
    sh.f = Frame()
    b.add(sh, green, [(oval((-.1, .1, 0), (.26, .24, .4), frame=h), yel)])
    _feathers(b, [(.74, -.2, 0), (.62, -.3, 0), (.86, -.08, 0)], (.18, .4, 0), red, .2, .08, 0, .03)
    _wing_fold(b, (.2, .56), (.74, .42), tint("#46A03A"), -46, .27, ((.06, yel), (.22, red), (.38, blue)), 1.1)
    bill = Shape("z", .03)
    bill.f = h
    bill.tube([(-.18, .05, 0), (-.34, .04, 0), (-.4, -.1, 0), (-.34, -.2, 0)], (.12, .105, .07, .015))
    b.add(bill, tint("#4A4652"))
    low = Shape("z", .02)
    low.f = h
    low.cap((-.2, -.08, 0), (-.29, -.13, 0), .07, .045)
    b.add(low, tint("#6A6472"))
    perch = Shape()
    perch.tube([(-.6, .1, .0), (.0, .14, 0), (.56, .08, 0)], .075)
    b.add(perch, tint("#9A6A3C"))
    f = Shape("z", .02)
    for s in (1, -1):
        for i in (-1, 0, 1):
            f.tube([(-.08+i*.06, .3, s*.12), (-.1+i*.07, .23, s*.13), (-.12+i*.07, .1, s*.16 if s > 0 else -.09)], (.04, .038, .03), n=4)
    b.add(f, tint("#7A7486"))
    sh.f = h
    b.eye(sh, (-.1, .08, .2), .06, style="msn")
    b.done()


@emoji("🪽")
def wing(c):
    b = Creature(c, (0, 0, 0))
    wide = np.array((1.3, 1))
    pale = tint("#DCE8FA")
    rows = [([(.52, 1.0), (.6, .72), (.58, .44), (.5, .18), (.38, -.06), (.24, -.28), (.08, -.48), (-.1, -.64)], [(-.1, .56), (-.18, .44), (-.24, .3), (-.3, .16), (-.34, .02), (-.36, -.12), (-.38, -.26), (-.4, -.38)], .27, 0, "white"),
            ([(.36, .84), (.36, .6), (.28, .36), (.16, .14), (.02, -.06), (-.12, -.24)], [(-.14, .5), (-.2, .38), (-.26, .24), (-.32, .1), (-.36, -.04), (-.38, -.18)], .24, .1, pale),
            ([(.18, .7), (.14, .48), (.04, .28), (-.08, .1)], [(-.2, .44), (-.26, .32), (-.32, .18), (-.36, .04)], .22, .2, "white")]
    for tips, roots, w, z, m in rows:
        for i, (t, r) in enumerate(zip(tips*wide, roots*wide)):
            _feathers(b, [(*t, 0)], (*r, 0), m, w, .09, z - .018*i)
    s = Shape(k=.05)
    s.tube([(-.54, -.46, .16), (-.57, -.1, .2), (-.44, .3, .24), (-.1, .62, .22), (.31, .84, .16), (.65, .98, .1)], (.09, .13, .14, .13, .1, .06))
    b.add(s, "white")
    b.done()


@emoji("🐦‍⬛")
def blackbird(c):
    b, sh = Creature(c, VIEW), Shape("z")
    ink, wing_ = tint("#3E4056"), tint("#2C2D3E")
    h = Frame((-.42, .92, 0), (0, 16, 0))
    sh.ell((.02, .56, 0), (.44, .29, .28), (0, 0, -16)).cap((-.18, .68, 0), h.o, .24, .19, k=.1)
    sh.f = h
    sh.ell((0, .02, 0), (.21, .2, .195))
    sh.f = Frame()
    _feathers(b, [(1.0, 1.1, 0), (1.06, 1.0, 0), (1.08, .9, 0)], (.26, .6, 0), wing_, .17, .07, 0, .03)
    b.add(sh, ink)
    _wing_fold(b, (.14, .56), (.72, .36), wing_, 4, .25)
    _beak(b, h, (-.15, .0, 0), (-.42, -.04, 0), .07, "gold", .01, BEAK)
    _bird_legs(b, .0, .32, .11, tint("#6A4E46"), .03, .16)
    sh.f = h
    b.eye(sh, (-.09, .05, .16), .05, style="msn")
    b.done()


@emoji("🐦‍🔥")
def phoenix(c):
    b, sh = Creature(c, (6, 14, 0)), Shape("z")
    red, orange, sun = "red", "flame", "sun"
    h = Frame((-.5, .5, 0), (0, 12, 0))
    sh.ell((-.02, .06, 0), (.38, .22, .2), (0, 0, -34)).tube([(-.2, .2, 0), (-.4, .3, 0), h.o], (.18, .13, .12), k=.1)
    sh.f = h
    sh.ell((0, .02, 0), (.15, .145, .14))
    sh.f = Frame()

    def heat(root, a, b_):
        dist = lambda P: np.linalg.norm(P[..., :2]-np.array(root), axis=-1)
        return [(lambda P: a - dist(P), orange), (lambda P: b_ - dist(P), sun)]
    far = [(-.22, 1.02, 0), (-.04, 1.12, 0), (.16, 1.1, 0), (.34, .96, 0)]
    _feathers(b, far, (-.12, .14, 0), red, .24, .06, -.24, .012, heat((-.12, .14), .66, .84), flame=.35)
    tail = [(.5, -.3, 0), (.72, -.44, 0), (.7, -.7, 0), (.46, -.86, 0), (.22, -.84, 0)]
    _feathers(b, tail, (.14, -.1, 0), red, .22, .07, -.06, .014, heat((.14, -.1), .4, .62), flame=(.4, .4, .4, -.4, -.4))
    b.add(sh, red, [(oval((-.26, .0, .0), (.2, .2, .3), (0, 0, -34)), orange)])
    near = [(.3, 1.04, 0), (.56, 1.02, 0), (.78, .9, 0), (.92, .7, 0), (.92, .46, 0), (.78, .26, 0), (.58, .12, 0)]
    _feathers(b, near, (-.16, .04, 0), red, .25, .07, .2, .014, heat((-.16, .04), .72, .92), flame=.35)
    cov = Shape("z", .02)
    cov.plate(blob((-.26, .1), (-.08, .38), (.16, .6), (.34, .66), (.36, .46), (.28, .22), (.1, .0), (-.1, -.08)), .1, (0, 0, .32), bevel=.045)
    b.add(cov, "flame")
    crest = Shape("z", .02)
    crest.f = h
    for dx, dy in ((.1, .3), (.24, .22), (.3, .08)):
        crest.tube([(.02, .08, 0), (dx*.55, dy*.75, 0), (dx, dy, 0)], (.05, .045, .01))
    b.add(crest, sun)
    _beak(b, h, (-.1, .0, 0), (-.3, -.03, 0), .06, "gold", .07)
    sh.f = h
    b.eye(sh, (-.075, .045, .11), .034)
    b.done()

# ---------------------------------------------------------------- frogs, reptiles, dragons, dinosaurs

@emoji("🐊")
def crocodile(c):
    b, sh = Creature(c, (12, 26, 0)), Shape("z")
    green, pale, dark = tint("#5E9A4E"), tint("#DDE8A8"), tint("#3C6E3A")
    body = [(-.5, .36, 0), (-.1, .4, 0), (.35, .36, 0), (.76, .24, .06), (1.06, .26, .1), (1.2, .5, .04), (1.1, .74, 0)]
    rad = (.22, .31, .29, .2, .14, .09, .03)
    sh.tube(body, rad, wide=1.15)
    sh.ell((-.62, .4, 0), (.22, .17, .2), k=.08).cap((-.72, .38, 0), (-1.42, .4, 0), .14, .11, k=.08, wide=1.25).ell((-1.44, .45, 0), (.09, .08, .1), k=.04)
    sh.ell((-.62, .54, .1), (.085, .08, .065), both=True, k=.04)
    for x, d in ((-.26, -.12), (.42, -.1)):
        sh.cap((x, .28, .24), (x+.04, .16, .38), .13, .095, both=True).cap((x+.04, .16, .38), (x+.02, .05, .38), .09, .07, k=.03, both=True)
        for a in (-26, 4, 34):
            t = math.radians(a)
            sh.cap((x, .045, .36), (x-.17*math.cos(t), .035, .36+.17*math.sin(t)), .05, .03, k=.02, both=True)
    b.add(sh, green, [(both(near_line(curve(body, .1)[0]-(0, .26, 0), .17), above(-.62, 0)), pale)])
    jaw = Shape("z", .04)
    jaw.f = Frame((-.56, .3, 0), (0, 0, 11))
    jaw.cap((0, 0, 0), (-.84, -.02, 0), .1, .06, wide=1.45)
    b.add(jaw, green, [(lambda P: .03 - Frame((-.56, .3, 0), (0, 0, 11)).local(P)[..., 1], tint("#E8707A"))])
    p, r, t, n = ridge(body, rad, 6)
    up = n*np.sign(n[8, 1])
    top = p + up*r[:, None]*.9
    b.quills(np.concatenate([top[1:-3] + (0, -.02, z) for z in (.07, -.07)]), np.tile(up[1:-3]+t[1:-3]*.4, (2, 1)), .13, .065, dark)
    teeth, dirs = [], []
    for s in (1, -1):
        for i, x in enumerate(np.linspace(-1.42, -.86, 6)):
            teeth.append((x, .33, .105*s)); dirs.append((0, -1, .12*s))
        q = Frame((-.56, .3, 0), (0, 0, 11))
        for x in np.linspace(-.78, -.36, 4):
            teeth.append(q((x, .04, .1*s))); dirs.append((0, 1, .1*s))
    b.quills(teeth, dirs, .1, .034, "white")
    b.eye(sh, (-.66, .57, .15), .055, style="msn")
    for s in (1, -1):
        b.ball(sh.snap((-1.46, .52, .05*s))[0], (.022, .02, .02), INK)
    b.done()


@emoji("🐢")
def turtle(c):
    b, sh = Creature(c, (10, 26, 0)), Shape("z")
    green, pale, shell_, line = tint("#7CBF5A"), tint("#E6EDA6"), tint("#4E8E4A"), tint("#A9C96A")
    h = Frame((-.88, .82, 0), (0, 16, 0))
    sh.ell((0, .34, 0), (.6, .16, .46)).tube([(-.4, .38, 0), (-.7, .48, 0), h.o], (.15, .13, .13))
    for x, dx in ((-.36, -.1), (.36, .1)):
        for s in (1, -1):
            d = dx + (.08 if s < 0 else 0)
            sh.cap((x, .32, .3*s), (x+d, .09, .38*s), .15, .115, k=.05).ell((x+d-.03, .06, .38*s), (.14, .07, .11), k=.03)
    sh.cap((.56, .3, 0), (.84, .2, 0), .08, .015)
    sh.f = h
    sh.ell((0, .02, 0), (.21, .18, .18)).ell((-.1, -.05, 0), (.13, .1, .13), k=.05)
    sh.f = Frame()
    b.add(sh, green, [(oval((-.6, .3, 0), (.24, .26, .16)), pale)])
    dome = Shape()
    dome.ell((.02, .42, 0), (.7, .56, .6)).cut.box((0, .06, 0), (2, .3, 2), .02, k=.04)
    seeds = []
    for y, n, off in ((.95, 1, 0), (.8, 6, 0), (.54, 10, .3)):
        for a in np.arange(n)*2*math.pi/n + off:
            k = 0 if n == 1 else math.sqrt(max(0, 1-((y-.42)/.56)**2))
            seeds.append((.02 + .7*k*math.cos(a), y, .6*k*math.sin(a)))
    b.add(dome, shell_, [(both(lambda P, g=cells(np.array(seeds), .05): -g(P), above(.46)), line)])
    rim = Shape()
    a = np.linspace(0, 2*math.pi, 33)
    rim.tube([(.02+.71*math.cos(t), .4, .61*math.sin(t)) for t in a], .07, n=2)
    b.add(rim, tint("#8A6A3E"))
    sh.f = h
    b.eye(sh, (-.1, .06, .15), .055, style="msn")
    b.tube([sh.snap(p)[0] for p in ((-.22, -.06, .04), (-.16, -.08, .11), (-.04, -.05, .17))], .011, INK, step=.01)
    b.done()


@emoji("🦎")
def lizard(c):
    b, sh = Creature(c, (0, 0, 0)), Shape("z", .05)
    green, spot, pale = tint("#58BC4A"), tint("#2C8C86"), tint("#F2DA4A")
    body = [(.46, .74, 0), (.3, .44, 0), (.06, .22, 0), (-.02, -.08, 0), (.08, -.36, 0), (-.04, -.66, 0), (-.4, -.86, 0), (-.82, -.8, 0)]
    r = (.16, .12, .17, .17, .12, .085, .055, .015)
    sh.tube(body, r)
    h = Frame((.5, .78, 0), (0, 0, -32))
    sh.f = h
    sh.ell((0, .0, 0), (.17, .16, .13)).ell((0, .16, -.01), (.12, .13, .1), k=.08).ell((.13, .02, .07), (.06, .07, .07), both=False, k=.03).ell((-.13, .02, .07), (.06, .07, .07), k=.03)
    sh.f = Frame()
    legs = [[(.22, .36), (.52, .3), (.62, .06)], [(.12, .32), (-.2, .46), (-.34, .7)], [(.08, -.2), (.4, -.24), (.56, -.48)], [(-.02, -.18), (-.34, -.1), (-.52, -.34)]]
    for g in legs:
        q = [(*p, .0) for p in g]
        sh.tube(q, (.075, .06, .045), k=.05)
        e = np.array(q[-1]) - np.array(q[-2])
        a0 = math.atan2(e[1], e[0])
        for a in (-55, -18, 18, 55):
            t = a0 + math.radians(a)
            p = np.array(q[-1]) + np.array((math.cos(t), math.sin(t), 0))*.15
            sh.cap(q[-1], p, .032, .024, k=.02).ell(p, .036, k=.01)
    p, rr, t, n = ridge(body, r, 6)
    b.add(sh, green, [(spots([p[i] + n[i]*rr[i]*.45*k + (0, 0, rr[i]*.8) for i, k in zip(range(3, len(p)-9, 3), (0, 1, -1)*9)], .062), spot),
                      (spots([p[i] + n[i]*rr[i]*.5*k + (0, 0, rr[i]*.75) for i, k in zip(range(4, len(p)-12, 3), (1, -1, 0)*9)], .035), pale)])
    for s in (1, -1):
        q = h((.15*s, .03, .12))
        b.ball(q, (.052, .052, .04), "white")
        b.ball(q + (0, .0, .026), (.032, .036, .022), INK)
    b.done()


@emoji("🐍")
def snake(c):
    b, sh = Creature(c, (16, 0, 0)), Shape("z", .02)
    green, pale, dark = tint("#7DBB3C"), tint("#F0ECA2"), tint("#4C8A2C")
    pts = []
    for t in np.linspace(0, 2*math.pi*2.55, 44):                       # coils, widest at the bottom
        k = t/(2*math.pi)
        R_ = .74 - .15*k
        pts.append((R_*math.cos(t+.35) + .04, .17 + .2*k, R_*.62*math.sin(t+.35)))
    end = pts[-1]
    pts += [(end[0]-.16, end[1]+.1, .2), (-.24, .92, .26), (-.12, 1.14, .26), (-.14, 1.36, .28), (-.36, 1.46, .32)]
    tail = [(1.08, .42, -.1), (1.0, .22, .0)]
    q = tail + pts
    r = np.r_[np.linspace(.02, .15, 5), np.full(29, .185), np.linspace(.18, .125, 10)]
    p, rr = curve(q, r, 4)
    sh.tube(q, r, n=4)
    h = Frame((-.42, 1.48, .34), (0, 26, 4))
    head = Shape("z", .05)
    head.f = h
    head.ell((0, .02, 0), (.2, .13, .17)).ell((-.16, -.02, 0), (.15, .09, .13), k=.06)
    k = len(p) - 26
    belly = near_line(p[k:]*(1, 1, 1) + np.array((-.13, -.06, .04)), .085)
    saddles = near_line(p[8:-14:7] + np.array((0, .13, .1)), .1)
    b.add(sh, green, [(both(saddles), dark), (belly, pale)])
    b.add(head, green, [(both(oval((-.1, -.1, 0), (.3, .07, .3), frame=h)), pale)])
    tg = [h((-.28, -.03, 0)), h((-.42, -.04, 0)), h((-.5, -.02, 0))]
    b.tube(tg, .018, "red", step=.01)
    for s in (1, -1):
        b.tube([tg[-1], h((-.58, .0, .05*s)), h((-.64, .03, .07*s))], (.016, .014, .01), "red", step=.01)
    b.eye(head, (-.08, .08, .13), .05, style="msn")
    b.done()


@emoji("🐲")
def dragon_face(c):
    b, sh = _front(c), _face()
    green, dark, gold_, pale = tint("#4FAE4C"), tint("#2C7A3A"), tint("#FFD23A"), tint("#F7A58E")
    ruff = Shape("x", .02)
    for x, y, a, l, r in ((.42, .5, 40, .34, .13), (.52, .3, 18, .4, .14), (.54, .06, 0, .4, .14), (.5, -.18, -18, .38, .13), (.42, -.4, -38, .36, .12)):
        t = math.radians(a)
        ruff.tube([(x, y, -.12), (x+l*.55*math.cos(t), y+l*.55*math.sin(t)-.02, -.08), (x+l*math.cos(t), y+l*math.sin(t)+.08, -.1)], (r, r*.8, .015), both=True)
    b.add(ruff, gold_)
    horn = Shape("x", .02)
    horn.tube([(.2, .5, -.02), (.32, .72, 0), (.4, .9, .02), (.58, 1.0, .02)], (.085, .075, .055, .018), both=True)
    horn.tube([(.32, .72, 0), (.48, .74, .02), (.6, .8, .02)], (.05, .042, .015), both=True)
    b.add(horn, "cream")
    sh.ell((0, .16, 0), (.58, .48, .4)).ell((0, -.2, .22), (.46, .3, .36), k=.1).ell((.17, -.1, .5), (.14, .12, .14), k=.06, both=True)
    sh.cap((.18, .45, .34), (.48, .56, .2), .09, .06, k=.05, both=True)
    sh.cut.ell((.17, -.09, .66), (.055, .05, .08), k=.02, both=True)
    b.add(sh, green, [(either(oval((.17, -.09, .62), (.065, .06, .1)), oval((-.17, -.09, .62), (.065, .06, .1))), tint("#7A2424")), (oval((0, .56, .3), (.1, .2, .3)), gold_),
                      (oval((0, .22, .4), (.06, .1, .2)), dark)])
    jaw = Shape("x", .04)
    jaw.ell((0, -.6, .1), (.34, .26, .3))
    b.add(jaw, green)
    mouth_ = Shape("x")
    mouth_.ell((0, -.5, .24), (.3, .2, .24))
    b.add(mouth_, tint("#9A2020"))
    tongue_ = Shape("x")
    tongue_.ell((0, -.6, .36), (.17, .1, .18))
    b.add(tongue_, "red")
    b.quills([(.26, -.4, .42), (-.26, -.4, .42), (.12, -.42, .52), (-.12, -.42, .52)], [(0, -1, .1)]*4, [.18, .18, .1, .1], .05, "white")
    b.quills([(.2, -.68, .36), (-.2, -.68, .36)], [(0, 1, .1)]*2, .13, .04, "white")
    wh = Shape("x")
    wh.tube([(.32, -.2, .42), (.56, -.42, .4), (.8, -.4, .3), (.88, -.18, .24), (.76, -.1, .24)], (.045, .045, .04, .032, .018), both=True)
    b.add(wh, gold_)
    beard = Shape("x", .02)
    for x, l in ((0, .2), (.12, .16)):
        beard.cap((x, -.8, .14), (x*1.3, -.82-l, .18), .08, .02, both=True)
    b.add(beard, gold_)
    b.done()
    p = b.to_canvas([(.26, .22, 0), (0, 0, 0), (1, 0, 0)])
    face_eyes(c, p[0, 0]-p[1, 0], p[0, 1], .82*(p[2, 0]-p[1, 0]), look=(0, -.5))


@emoji("🐉")
def dragon(c):
    b, sh = Creature(c, (0, 0, 0)), Shape("z", .05)
    green, pale, gold_ = tint("#4FAE4C"), tint("#F6E48A"), tint("#F59A2A")
    body = [(-.46, .5, .1), (-.2, .78, .02), (.2, .9, 0), (.62, .72, 0), (.7, .34, 0), (.4, .06, .04), (-.05, .02, .08), (-.48, -.12, .04), (-.6, -.48, 0), (-.28, -.8, 0), (.24, -.78, 0), (.62, -.58, 0), (.92, -.66, 0)]
    r = (.13, .145, .155, .16, .16, .155, .15, .145, .135, .115, .09, .06, .015)
    p, rr, t, n = ridge(body, r, 8)
    sh.tube(body, r)
    side = n                                              # the back: outside of the first loop, then the same side all along
    legs = [[(.56, .5), (.86, .3), (.8, .12)], [(-.08, .8), (-.02, .52), (-.16, .4)], [(-.5, -.2), (-.86, -.1), (-.9, -.32)], [(-.2, -.74), (.0, -.48), (.16, -.42)]]
    for g in legs:
        q = [(*v, .1) for v in g]
        sh.tube(q, (.09, .07, .05), k=.05)
    b.add(sh, green, [(near_line(p - side*rr[:, None]*.75 + (0, 0, .06), rr*.62), pale)])
    claws = Shape("z", .01)
    for g in legs:
        e = np.array(g[-1]) - np.array(g[-2])
        a0 = math.atan2(e[1], e[0])
        for a in (-50, 0, 50):
            tt = a0 + math.radians(a)
            claws.cap((*g[-1], .1), (g[-1][0]+.12*math.cos(tt), g[-1][1]+.12*math.sin(tt), .1), .036, .012)
    b.add(claws, pale)
    i = np.arange(5, len(p)-5, 3)
    fins = Shape("z", .01)
    for j in i:
        a = p[j] + side[j]*rr[j]*.8
        fins.cap(a, a + (side[j]*.8 + t[j]*.7)*rr[j]*1.15 + (0, 0, 0), rr[j]*.42, .012)
    fins.tube([p[-1], p[-1]+(.05, .12, 0), p[-1]+(.14, .16, 0)], (.05, .05, .01)).tube([p[-1], p[-1]+(.06, -.06, 0), p[-1]+(.12, -.16, 0)], (.05, .05, .01))
    b.add(fins, gold_)
    h = Frame((-.56, .42, .16), (0, 24, 24))
    head = Shape("z", .05)
    head.f = h
    head.ell((0, .02, 0), (.21, .17, .17)).cap((-.12, .0, 0), (-.36, .0, 0), .12, .085, k=.06).ell((-.38, .05, 0), (.07, .06, .09), k=.03)
    head.cap((-.02, -.1, 0), (-.28, -.18, 0), .075, .05, k=.03)
    b.add(head, green, [(oval((-.16, -.075, 0), (.3, .035, .3), (0, 0, 8), frame=h), tint("#B02A24"))])
    m = Shape("z", .02)
    m.f = h
    for x, y, dx, dy in ((.12, .1, .3, .12), (.14, .0, .34, -.04), (.1, -.1, .26, -.18)):
        m.tube([(x, y, .08), (x+dx*.6, y+dy*.8, .1), (x+dx, y+dy*.6+.06, .08)], (.09, .07, .012), both=True)
    b.add(m, gold_)
    hr = Shape("z", .01)
    hr.f = h
    hr.tube([(.02, .14, .08), (.12, .3, .12), (.28, .36, .13)], (.045, .038, .012), both=True)
    b.add(hr, "cream")
    w = Shape("z", .01)
    w.f = h
    w.tube([(-.36, .02, .08), (-.52, -.1, .13), (-.5, -.3, .14), (-.36, -.36, .14)], (.026, .025, .022, .01), both=True)
    b.add(w, gold_, step=.012)
    b.quills([h((-.34, -.05, .06)), h((-.24, -.05, .08))], [(0, -1, .1)]*2, .08, .026, "white")
    b.eye(head, (-.08, .09, .14), .058, style="msn")
    b.done()


@emoji("🦕")
def sauropod(c):
    b = Creature(c, VIEW)
    blue, dark, pale = tint("#5C93D0"), tint("#3A64A8"), tint("#CFE4F6")
    q = Quadruped(length=.95, leg=.34, chest=.27, hip=.3, belly=.32, wide=.9, head=.17, neck=(-.3, .98), neck_r=(.23, .12), head_rot=(0, 20, 0), snout=(-.2, -.07), snout_r=(.12, .095),
                  leg_r=(.16, .125, .12), foot=(.13, .06), gap=.18, bend=.02, stance=(-.03, .1, .03, -.08))
    q.tail([(-.1, -.06, 0), (.24, -.18, 0), (.56, -.36, 0), (.92, -.38, 0)], (.2, .14, .08, .02), k=.1)
    o = q.neck0*.5+q.head*.5
    b.add(q.sh, blue, [(oval((0, .3, 0), (.6, .16, .3)), pale), (spots([(-.1, .84, .16), (.14, .88, .14), (.34, .8, .17), (.02, .7, .26), (.24, .72, .26), (o[0]+.06, o[1]+.05, .1), (o[0]+.0, o[1]+.3, .1), (o[0]+.12, o[1]-.2, .13), (.6, .52, .12)],
                                                                                    [.07, .08, .07, .05, .05, .045, .04, .055, .05]), dark), (below(.06), pale)])
    q.eye(b, (-.07, .05, .13), .055, style="msn")
    q.sh.f = q.h
    b.tube([q.sh.snap(p)[0] for p in ((-.31, -.1, .03), (-.24, -.13, .08), (-.14, -.1, .13))], .011, INK, step=.01)
    q.sh.f = Frame()
    b.done()


@emoji("🦖")
def trex(c):
    b, sh = Creature(c, VIEW), Shape("z")
    green, pale, dark = tint("#74B23C"), tint("#EDEBA8"), tint("#47802C")
    h = Frame((-.38, 1.32, 0), (0, 22, 0))
    sh.cap((.12, .72, 0), (-.16, 1.0, 0), .34, .24, wide=.85).cap((-.16, 1.0, 0), (-.28, 1.22, 0), .23, .2)
    sh.tube([(.24, .66, 0), (.62, .46, 0), (.98, .4, 0), (1.3, .56, 0)], (.26, .17, .1, .02), k=.1)
    for z, dx in ((.22, -.03), (-.22, .1)):
        sh.cap((.12+dx, .62, z), (-.06+dx, .38, z*1.1), .23, .13, k=.05).cap((-.06+dx, .38, z*1.1), (.12+dx, .18, z*1.1), .11, .08, k=.03).cap((.12+dx, .18, z*1.1), (.04+dx, .06, z*1.1), .08, .075, k=.03)
        for a in (-26, 0, 26):
            t = math.radians(a)
            sh.cap((.02+dx, .05, z*1.1), (.02+dx-.2*math.cos(t), .04, z*1.1+.2*math.sin(t)), .06, .04, k=.02)
        sh.cap((-.26, .96, z*.95), (-.46, .84, z*1.0), .07, .05, k=.04).cap((-.46, .84, z), (-.52, .93, z), .045, .02, k=.02).cap((-.46, .84, z), (-.56, .84, z), .045, .02, k=.02)
    sh.f = h
    sh.ell((0, .04, 0), (.27, .24, .22)).cap((-.12, .05, 0), (-.46, .02, 0), .19, .15, k=.08)
    sh.f = Frame()
    st = lambda P: np.maximum(np.abs(((P[..., 0]*.8+P[..., 1]*.0)/.2) % 1 - .5)*.2 - .1*np.clip((P[..., 1] - (1.02 - .62*np.clip(P[..., 0]+.1, 0, 2)))/.3, 0, .45), 0-P[..., 0]-.05)
    b.add(sh, green, [(oval((-.2, .74, 0), (.22, .4, .2), (0, 0, 30)), pale), (st, dark)])
    jaw = Shape("z", .04)
    j = jaw.f = Frame(h((-.04, -.14, 0)), (0, 22, 14))
    jaw.cap((0, 0, 0), (-.36, -.02, 0), .12, .085, wide=1.15)
    b.add(jaw, green, [(lambda P: .02 - j.local(P)[..., 1], tint("#E0605E"))])
    T, D = [], []
    for s in (1, -1):
        for x in (-.52, -.42, -.32, -.22):
            T.append(h((x, -.09, .11*s))); D.append((0, -1, .1*s))
        for x in (-.36, -.26, -.16):
            T.append(j((x, .05, .08*s))); D.append((0, 1, .1*s))
    b.quills(T, D, .1, .034, "white")
    sh.f = h
    b.eye(sh, (-.08, .14, .18), .06, style="msn")
    for s in (1, -1):
        b.ball(sh.snap((-.56, .12, .05*s))[0], (.02, .018, .02), INK)
    b.done()


# ---------------------------------------------------------------- whales, seals, sharks

def _flukes(sh, at, rot=(0, 0, 0), s=1.0, depth=.08):
    """Whale tail: two lobes; its stem points along -x."""
    g = blob((-.02, .05), (.08, .16), (.2, .42), (.36, .46), (.3, .2), (.24, 0), (.3, -.2), (.36, -.46), (.2, -.42), (.08, -.16), (-.02, -.05))
    sh.plate(affinity.scale(g, s, s, origin=(0, 0)), depth, at, rot, k=.05)


@emoji("🐳")
def spouting_whale(c):
    b, sh = Creature(c, (8, 24, 0)), Shape("z", .08)
    blue, pale = tint("#4E9BE0"), tint("#E4F2FC")
    sh.ell((-.2, .46, 0), (.68, .5, .54)).tube([(.1, .4, 0), (.6, .34, 0), (.88, .62, 0), (.94, .84, 0)], (.42, .22, .11, .08), k=.12)
    _flukes(sh, (.92, .86, 0), (38, 0, 62), .92, .1)
    b.add(sh, blue, [(oval((-.24, -.0, 0), (.86, .36, .8)), pale)])
    f = Shape("z", .02)
    f.plate(blob((-.05, .08), (.14, .06), (.4, -.12), (.46, -.24), (.24, -.2), (-.02, -.1)), .09, (-.14, .26, .5), (0, -30, -6), both=False)
    b.add(f, blue)
    w = Shape("z", .03)
    w.tube([(-.2, .94, 0), (-.2, 1.2, 0)], (.05, .055)).tube([(-.2, 1.16, 0), (-.28, 1.42, 0), (-.46, 1.46, 0), (-.56, 1.3, 0)], (.055, .06, .065, .05)).tube([(-.2, 1.16, 0), (-.12, 1.42, 0), (.06, 1.46, 0), (.16, 1.3, 0)], (.055, .06, .065, .05))
    w.ell((-.2, 1.56, 0), (.06, .08, .06)).ell((-.6, 1.18, 0), .04).ell((.2, 1.18, 0), .04)
    b.add(w, "water")
    b.eye(sh, (-.6, .44, .4), .075, style="msn")
    b.tube([sh.snap(p)[0] for p in ((-.86, .34, .14), (-.76, .29, .3), (-.6, .28, .42))], .014, INK, step=.01)
    b.done()


@emoji("🐋")
def whale(c):
    b, sh = Creature(c, (6, 22, 0)), Shape("z", .08)
    blue, pale = tint("#6C93C8"), tint("#E6EEF8")
    path = [(-.86, .42, 0), (-.5, .2, 0), (-.05, .02, 0), (.4, .06, 0), (.7, .36, 0), (.78, .74, 0)]
    sh.tube(path, (.14, .3, .37, .28, .15, .075), wide=1.0)
    _flukes(sh, (.78, .76, 0), (34, 0, 82), .95, .09)
    sh.cap((.34, .3, 0), (.5, .42, 0), .08, .02, k=.05, wide=.5)
    p, r, t, n = ridge(path, (.14, .3, .37, .28, .15, .075))
    belly = near_line(p[:26] - n[:26]*r[:26, None]*(-1 if n[5, 1] < 0 else 1)*.8, r[:26]*.9)
    f = lambda P: np.abs(((P[..., 0]*.42 + P[..., 1]*.9 + .1*np.abs(P[..., 2]))/.085) % 1 - .5)*.085 - .011
    b.add(sh, blue, [(belly, pale), (both(belly, f), tint("#A9BCDA"))])
    fn = Shape("z", .02)
    fn.plate(blob((-.08, .06), (.08, .08), (.3, -.2), (.42, -.52), (.3, -.52), (.06, -.26)), .08, (-.24, -.02, .33), (0, -28, 0)).plate(blob((-.08, .06), (.08, .08), (.3, -.2), (.42, -.52), (.3, -.52), (.06, -.26)), .08, (-.3, -.06, -.3), (0, 24, -14))
    b.add(fn, blue)
    b.eye(sh, (-.52, .22, .28), .058, style="msn")
    b.tube([sh.snap(q)[0] for q in ((-.98, .38, .06), (-.8, .24, .2), (-.62, .14, .28), (-.46, .14, .3))], .014, tint("#3E5E92"), step=.01)
    b.done()


FLIPPER = ((-.08, .06), (.08, .07), (.24, -.12), (.3, -.36), (.2, -.36), (.02, -.18))


@emoji("🐬")
def dolphin(c):
    b, sh = Creature(c, (4, 22, 0)), Shape("z", .06)
    blue, pale = tint("#4AA6E4"), tint("#EAF6FE")
    path = [(-.62, .4, 0), (-.34, .5, 0), (.08, .42, 0), (.42, .12, 0), (.52, -.3, 0), (.3, -.66, 0)]
    rr = (.23, .27, .28, .22, .13, .07)
    sh.tube(path, rr)
    sh.cap((-.72, .3, 0), (-1.02, .16, 0), .1, .065, k=.07)
    sh.plate(blob((-.16, -.06), (.02, .2), (.24, .34), (.2, .14), (.22, -.1)), .08, (.16, .66, 0), (0, 0, -28), k=.07)
    _flukes(sh, (.31, -.64, 0), (62, 0, -124), .84, .08)
    p, r, t, n = ridge(path, rr)
    b.add(sh, blue, [(near_line(np.r_[[(-1.0, .02, 0), (-.8, .12, 0)], p[:34] + n[:34]*r[:34, None]*(-1 if n[8, 1] > 0 else 1)*.95], np.r_[.12, .16, r[:34]*.72]), pale)])
    f = Shape("z", .02)
    f.plate(blob(*FLIPPER), .08, (-.24, .28, .22), (0, -26, 4)).plate(blob(*FLIPPER), .08, (-.28, .26, -.22), (0, 20, -18))
    b.add(f, blue)
    b.eye(sh, (-.6, .42, .22), .062, style="msn")
    b.tube([sh.snap(q)[0] for q in ((-1.02, .15, .05), (-.86, .2, .1), (-.7, .22, .2))], .013, INK, step=.01)
    b.done()


@emoji("🫍")
def orca(c):
    b, sh = Creature(c, (4, 22, 0)), Shape("z", .06)
    ink = tint("#30323E")
    path = [(-.78, .26, 0), (-.46, .44, 0), (.0, .42, 0), (.4, .16, 0), (.56, -.24, 0), (.42, -.62, 0)]
    rr = (.2, .3, .32, .24, .14, .075)
    sh.tube(path, rr)
    sh.plate(blob((-.2, -.08), (-.08, .28), (.06, .6), (.14, .6), (.16, .24), (.2, -.12)), .09, (.1, .72, 0), (0, 0, -14), k=.06)
    _flukes(sh, (.43, -.6, 0), (62, 0, -112), .92, .09)
    p, r, t, n = ridge(path, rr)
    down = n*(-1 if n[8, 1] > 0 else 1)
    belly = near_line(np.r_[[(-.94, .06, 0)], p[:32] + down[:32]*r[:32, None]*.86], np.r_[.15, r[:32]*.76])
    lobe = [near_line(np.linspace(p[30] + down[30]*.12 + (0, 0, .16*s), p[23] + down[23]*.02 + (0, 0, .24*s), 12), np.linspace(.09, .06, 12)) for s in (1, -1)]
    patch = [oval((-.56, .48, .25*s), (.16, .085, .14), (0, 0, 22)) for s in (1, -1)]
    b.add(sh, ink, [(either(belly, *lobe, *patch), "white"), (both(oval((.22, .62, 0), (.16, .07, .3), (0, 0, -34)), above(.14, 0)), tint("#8A8EA6"))])
    f = Shape("z", .02)
    g = blob((-.1, .08), (.1, .08), (.26, -.14), (.26, -.36), (.1, -.4), (-.02, -.2))
    f.plate(g, .09, (-.26, .22, .27), (0, -26, 4)).plate(g, .09, (-.3, .2, -.27), (0, 20, -16))
    b.add(f, ink)
    b.eye(sh, (-.75, .34, .18), .042, style="msn")
    b.tube([sh.snap(q)[0] for q in ((-.98, .18, .05), (-.88, .16, .14), (-.72, .18, .2))], .013, tint("#8A8EA6"), step=.01)
    b.done()


@emoji("🦈")
def shark(c):
    b, sh = Creature(c, (4, 24, 0)), Shape("z", .06)
    grey, pale = tint("#7E93B4"), "white"
    path = [(-.98, .34, 0), (-.6, .38, 0), (-.1, .36, 0), (.36, .14, 0), (.62, -.2, 0), (.66, -.5, 0)]
    rr = (.09, .24, .3, .22, .11, .065)
    sh.tube(path, rr)
    sh.plate(blob((-.2, -.08), (-.04, .2), (.18, .46), (.26, .44), (.2, .16), (.22, -.12)), .08, (-.02, .64, 0), (0, 0, -8), k=.05)
    sh.plate(blob((-.1, .06), (.1, .1), (.42, .3), (.5, .26), (.24, -.04), (.2, -.3), (.1, -.34), (-.02, -.1)), .08, (.66, -.5, 0), (0, 0, -70), k=.05)
    p, r, t, n = ridge(path, rr)
    down = n*(-1 if n[8, 1] > 0 else 1)
    b.add(sh, grey, [(near_line(p[2:34] + down[2:34]*r[2:34, None]*.86, r[2:34]*.82), pale)])
    f = Shape("z", .02)
    g = blob((-.12, .08), (.12, .08), (.36, -.2), (.44, -.42), (.34, -.42), (.02, -.16))
    f.plate(g, .08, (-.2, .22, .25), (0, -26, 4)).plate(g, .08, (-.26, .2, -.25), (0, 20, -20))
    b.add(f, grey)
    m = sh.snap((-.66, .2, .2))[0]
    mo = Shape("z", .02)
    mo.tube([(-.86, .2, .1), (-.72, .15, .17), (-.54, .2, .21)], (.03, .05, .03))
    mo.tube([(-.86, .2, -.1), (-.72, .15, -.17), (-.54, .2, -.21)], (.03, .05, .03))
    b.add(mo, tint("#9A2A34"))
    T = [(x, y, z) for x, y, z in ((-.84, .235, .13), (-.76, .215, .18), (-.68, .21, .205), (-.6, .225, .225))]
    b.quills(T, [(0, -1, .15)]*4, .075, .028, "white")
    for x in (-.4, -.33, -.26):
        b.tube([sh.snap((x-.01, .5, .25))[0], sh.snap((x-.04, .4, .28))[0], sh.snap((x-.01, .3, .28))[0]], .012, tint("#4E6088"), step=.01)
    b.eye(sh, (-.7, .42, .18), .055, style="msn")
    b.tube([sh.snap(q)[0] for q in ((-.78, .47, .14), (-.7, .48, .19), (-.61, .5, .2))], .02, tint("#4E6088"), step=.01)
    b.done()


@emoji("🦭")
def seal(c):
    b, sh = Creature(c, (8, 26, 0)), Shape("z", .08)
    grey, pale, dark = tint("#9AA0B8"), tint("#D8DBE8"), tint("#7078A0")
    h = Frame((-.44, .92, 0), (0, 20, 0))
    sh.tube([(-.4, .8, 0), (-.34, .5, 0), (-.02, .28, 0), (.44, .19, 0), (.86, .13, 0)], (.21, .28, .29, .2, .08), k=.08)
    sh.f = h
    sh.ell((0, 0, 0), (.26, .24, .24)).ell((-.2, -.07, .07), (.1, .09, .095), k=.05, both=True)
    sh.f = Frame()
    sh.plate(blob((-.06, .06), (.16, .2), (.34, .18), (.24, .02), (.34, -.16), (.16, -.18), (-.06, -.06)), .08, (.88, .12, 0), (76, 0, 6), k=.05)
    b.add(sh, grey, [(oval((-.5, .44, 0), (.2, .36, .26), (0, 0, 8)), pale), (oval((-.24, -.08, 0), (.13, .12, .2), frame=h), pale),
                     (spots([(.02, .54, .16), (.2, .44, .16), (.42, .38, .1), (.18, .3, .3), (-.14, .62, .2), (.6, .26, .14)], [.045, .055, .045, .04, .035, .035]), dark)])
    f = Shape("z", .02)
    g = blob((-.1, .1), (.1, .08), (.12, -.14), (.0, -.34), (-.2, -.36), (-.14, -.14))
    f.plate(g, .09, (-.24, .38, .3), (22, -24, -8)).plate(g, .09, (-.34, .38, -.28), (-22, 20, -8))
    b.add(f, dark)
    sh.f = h
    b.eye(sh, (-.16, .06, .16), .062, style="msn")
    b.ball(sh.snap((-.31, .0, 0))[0], (.05, .04, .055), "dark")
    for s in (1, -1):
        for dy in (.03, -.04):
            b.tube([sh.snap((-.26, -.07, .12*s))[0], h((-.24, -.08+dy*2.4, .4*s))], .01, "#4A4E6A", step=.008)
    b.done()


# ---------------------------------------------------------------- fish

@emoji("🐟")
def fish(c):
    b, sh = Creature(c, (4, 20, 0)), Shape("z", .06)
    blue, pale, fin = tint("#5FA0DE"), tint("#EAF4FE"), tint("#3468B4")
    sh.ell((-.1, 0, 0), (.66, .4, .24)).cap((.3, 0, 0), (.62, 0, 0), .18, .09, k=.1, wide=.6)
    b.add(sh, blue, [(both(oval((-.2, -.34, 0), (.72, .36, .5))), pale), (lambda P: np.abs(np.hypot(P[..., 0]+.66, P[..., 1])-.38)-.016, fin)])
    f = Shape("z", .02)
    f.plate(blob((.54, .06), (.76, .28), (.98, .4), (.92, .14), (.88, 0), (.92, -.14), (.98, -.4), (.76, -.28), (.54, -.06)), .1)
    f.plate(blob((-.36, .3), (-.14, .54), (.16, .54), (.44, .34), (.34, .18), (-.1, .26)), .09).plate(blob((-.06, -.3), (.1, -.5), (.32, -.44), (.3, -.24)), .09)
    b.add(f, fin)
    p = Shape("z", .02)
    p.plate(blob((-.06, .08), (.2, .12), (.3, -.02), (.18, -.16), (-.02, -.08)), .07, (-.1, -.08, .24), (0, -24, -8), both=True)
    b.add(p, fin)
    b.eye(sh, (-.5, .1, .17), .085, style="msn")
    b.tube([sh.snap(q)[0] for q in ((-.76, -.08, .02), (-.68, -.12, .1), (-.58, -.1, .16))], .014, INK, step=.01)
    b.done()


@emoji("🐠")
def tropical_fish(c):
    b, sh = Creature(c, (4, 20, 0)), Shape("z", .06)
    yel, blue, ink, white = tint("#FFD22E"), tint("#2F8FE0"), tint("#34344A"), "white"
    sh.ell((-.05, 0, 0), (.56, .5, .22)).cap((-.4, -.03, 0), (-.72, -.06, 0), .2, .09, k=.1, wide=.7).cap((.36, 0, 0), (.58, 0, 0), .16, .1, k=.08, wide=.6)
    bend = lambda P: P[..., 0] + .22*P[..., 1]**2*1.2
    st = lambda a, w: (lambda P: np.abs(bend(P)-a)-w)
    b.add(sh, yel, [(both(above(.06), above(-.12, 0)), blue), (st(-.2, .085), white), (st(-.115, .022), ink), (st(-.285, .022), ink), (st(.24, .085), white), (st(.155, .022), ink), (st(.325, .022), ink)])
    f = Shape("z", .02)
    f.plate(blob((-.3, .4), (-.1, .66), (.28, .9), (.52, .94), (.34, .62), (.4, .34), (.1, .36)), .08)
    f.plate(blob((-.3, -.4), (-.06, -.64), (.28, -.86), (.5, -.88), (.34, -.6), (.4, -.34), (.1, -.36)), .08)
    b.add(f, blue, [(lambda P: np.hypot(P[..., 0]/.52, P[..., 1]/.5) - 1.1, yel)])
    t = Shape("z", .02)
    t.plate(blob((.5, .07), (.7, .26), (.94, .36), (.86, .1), (.86, -.1), (.94, -.36), (.7, -.26), (.5, -.07)), .09)
    b.add(t, yel)
    p = Shape("z", .02)
    p.plate(blob((-.06, .07), (.18, .12), (.26, 0), (.18, -.14), (-.04, -.08)), .06, (-.06, -.08, .23), (0, -24, -10), both=True)
    b.add(p, tint("#F59A24"))
    b.eye(sh, (-.44, .06, .15), .078, style="msn")
    b.done()


@emoji("🐡")
def pufferfish(c):
    b, sh = Creature(c, (4, 24, 0)), Shape("z", .06)
    top, pale, dark, fin = tint("#F2A53A"), tint("#FFF6E2"), tint("#A85E1E"), tint("#FFCF3E")
    sh.ell((0, 0, 0), (.68, .66, .62)).cap((-.6, -.02, 0), (-.76, -.03, 0), .14, .085, k=.1).cap((.55, .02, 0), (.76, .03, 0), .2, .1, k=.1)
    v = scatter(sh, .24, 4, .15)
    n = sh.normals(v)
    ok = (np.abs(v[:, 0]) < .62) & ~((v[:, 0] < -.3) & (np.abs(v[:, 1]) < .3))
    pts = v[(v[:, 1] > .16) & ok] + n[(v[:, 1] > .16) & ok]*.0
    b.add(sh, top, [(lambda P: P[..., 1] + .04 - .06*np.sin(P[..., 0]*5), pale), (spots(pts + (.07, .06, .03), .05), dark)])
    b.quills(v[ok]-n[ok]*.02, n[ok]+(.25, 0, 0), .17, .05, "cream", 8)
    f = Shape("z", .02)
    f.plate(blob((.7, .08), (.9, .22), (1.04, .2), (1.0, 0), (1.04, -.16), (.9, -.18), (.7, -.04)), .09)
    f.plate(blob((-.06, .08), (.16, .16), (.26, .02), (.16, -.14), (-.04, -.08)), .07, (.1, -.02, .6), (0, -22, 0), both=True)
    b.add(f, fin)
    b.eye(sh, (-.46, .22, .42), .11, style="msn")
    b.tube([sh.snap(q)[0] for q in ((-.84, .02, .05), (-.86, -.03, .0), (-.84, -.07, .05))], .016, INK, step=.01)
    b.done()


# ---------------------------------------------------------------- other sea life

@emoji("🐙")
def octopus(c):
    b, sh = Creature(c, (8, 0, 0)), Shape("x", .06)
    red, pale = tint("#E8607A"), tint("#FFC2C8")
    sh.ell((0, .44, 0), (.56, .58, .5)).ell((0, .0, .02), (.42, .28, .38), k=.12)
    arms = [[(.18, -.08, .22), (.24, -.36, .4), (.14, -.56, .46), (.26, -.7, .5), (.38, -.6, .52)], [(.3, -.04, .1), (.6, -.24, .22), (.7, -.5, .28), (.88, -.56, .3), (.96, -.4, .28)],
            [(.3, .02, -.06), (.72, .0, -.06), (.92, -.2, -.05), (1.06, -.12, -.06), (1.04, .06, -.08)]]
    suck = []
    for a in arms:
        sh.tube(a, (.17, .15, .115, .08, .035), both=True, k=.06)
        p, r, *_ = ridge(a, (.17, .15, .115, .08, .035), 6)
        suck += [q + (0, -r_*.75, r_*.55) for q, r_ in zip(p[8:-3:3], r[8:-3:3])]
    s = np.array(suck)
    b.add(sh, red, [(spots(np.r_[s, s*(-1, 1, 1)], .04), pale)])
    b.done()
    p = b.to_canvas([(.21, .22, 0), (0, 0, 0), (1, 0, 0)])
    k = p[2, 0]-p[1, 0]
    face_eyes(c, .21*k, p[0, 1], .72*k)
    smile(c, .13*k, .07*k, b.to_canvas((0, -.06, 0))[1])


@emoji("🐚")
def shell(c):
    b, sh = Creature(c, (0, 0, 0)), Shape("z", .03)
    pink, inner = tint("#F8D9CE"), tint("#E88A8E")
    a, z = np.array((-.62, .72, 0)), np.array((.22, -.2, 0))
    d = (z-a)/np.linalg.norm(z-a)
    u, w = np.array((-d[1], d[0], 0)), np.array((0, 0, 1))
    pts, rr = [], []
    for t in np.linspace(0, 1, 70):
        k = t**1.0
        th = 2*math.pi*3.6*t + .9
        size = .1*(4.6**k)
        pts.append(a + (z-a)*(1-(1-t)*1.0)**.92 + size*.36*(math.cos(th)*u + math.sin(th)*w))
        rr.append(size*.8)
    sh.tube(pts, rr, n=2)
    sh.cap(a+(z-a)*.05, z, .05, .4, k=.03)
    sh.ell(z+(.02, -.02, 0), (.5, .56, .4), (0, 0, -44), k=.1).cap(z, (.3, -.86, .06), .3, .08, k=.12)
    lip = blob((.0, .16), (.3, .4), (.62, .36), (.7, .02), (.56, -.42), (.28, -.76), (.12, -.52), (.02, -.2))
    sh.plate(lip, .46, (.06, -.04, .1), k=.08, bevel=.18)
    hole = affinity.scale(affinity.translate(lip, .1, -.04), .62, .72)
    sh.cut.plate(hole, .5, (.06, -.04, .36), k=.1, bevel=.14)
    p = np.array(pts)
    b.add(sh, pink, [(both(drawn(affinity.translate(hole.buffer(.045), .06, -.04)), lambda P: .0-P[..., 2]), inner),
                     (both(rings(p, .22, .075), lambda P: P[..., 0]-.1+.0*P[..., 1]), tint("#E9A98E"))])
    b.done()


@emoji("🪸")
def coral(c):
    b, sh = Creature(c, (6, 0, 0)), Shape("z", .05)
    red = tint("#F2705A")
    sh.ell((0, -.8, 0), (.44, .14, .3))
    br = [([(0, -.8, 0), (.02, -.4, 0), (-.06, .0, 0), (.04, .44, 0), (-.02, .84, 0)], (.17, .15, .13, .12, .1)), ([(0, -.4, .05), (.3, -.14, .1), (.42, .2, .1), (.38, .6, .06)], (.13, .12, .11, .09)),
          ([(.36, .0, .1), (.64, .14, .1), (.72, .42, .06)], (.1, .09, .085)), ([(-.02, -.3, .05), (-.36, -.1, .1), (-.5, .2, .1), (-.44, .56, .08)], (.13, .12, .11, .09)),
          ([(-.44, .06, .1), (-.74, .14, .06), (-.8, .34, .04)], (.1, .085, .08)), ([(0, .34, 0), (.2, .56, .08), (.2, .74, .08)], (.1, .085, .075)), ([(-.02, .1, 0), (-.2, .34, .06), (-.22, .6, .06)], (.1, .085, .075)),
          ([(.02, -.6, .1), (.4, -.5, .14), (.68, -.3, .1), (.8, -.12, .08)], (.13, .12, .1, .085))]
    tips = []
    for p, r in br:
        sh.tube(p, r)
        tips.append(p[-1])
    b.add(sh, red, [(spots(np.array(tips)+(0, .07, .02), .1), tint("#FFC0A8"))])
    tube_ = Shape("z", .03)
    for x, y, r, z in ((-.5, -.46, .11, .24), (-.3, -.62, .09, .34), (-.68, -.64, .09, .2)):
        tube_.cap((x*.9, -.86, z), (x, y, z), r*.8, r)
        tube_.cut.cap((x, y-.02, z+.03), (x, y+.3, z+.04), r*.6)
    b.add(tube_, "purple")
    sand = Shape()
    sand.ell((0, -.9, .1), (.86, .1, .4))
    b.add(sand, tint("#F2D08A"))
    b.done()


@emoji("🪼")
def jellyfish(c):
    b = Creature(c, (6, 0, 0))
    blue, pale, deep = tint("#6E9CF2"), tint("#C6DCFF"), tint("#4A6CDC")
    t = Shape("x", .015)
    for i, (x, z) in enumerate(((.5, .0), (.32, .22), (.12, .3), (.2, -.2), (.42, -.2))):
        L = (.9, 1.05, 1.0, .9, .8)[i]
        q = [(x + .055*math.sin(k*2.2 + i), .1 - L*k/4, z) for k in range(5)]
        t.tube(q, (.055, .05, .045, .035, .012), both=True)
    b.add(t, deep)
    arms = Shape("x", .02)
    for x, z, L in ((.07, .1, .74), (.24, .06, .62)):
        q = [(x+.07*math.sin(k*1.9+x*9), .14 - L*k/5, z) for k in range(6)]
        arms.tube(q, (.1, .11, .1, .09, .06, .02), both=True)
    b.add(arms, pale)
    bell = Shape("x", .03)
    bell.ell((0, .26, 0), (.72, .62, .6)).cut.box((0, -.3, 0), (2, .4, 2), .02, k=.05)
    bell.cut.ell((0, .06, 0), (.56, .4, .46), k=.04)
    for a in np.arange(12)*2*math.pi/12:
        bell.ell((.62*math.cos(a), .12, .52*math.sin(a)), (.17, .08, .15), k=.04)
    petals = [affinity.translate(affinity.rotate(ell(0, .16, .085, .14), a, origin=(0, 0)), 0, .52) for a in (45, 135, 225, 315)]
    b.add(bell, blue, [(both(drawn(union(*petals)), above(.1, 2)), pale), (both(drawn(union(*[p.buffer(-.045) for p in petals])), above(.1, 2)), blue)])
    b.done()


def _claw(b, at, a, s, mat, flip=1, z=.1):
    """Crab or lobster pincer at the end of an arm, pointing along angle a (degrees)."""
    sh = Shape("z", .02)
    sh.f = Frame((*at, z), (0, 0, a), s)
    f = flip
    sh.ell((.2, 0, 0), (.26, .19, .13)).tube([(.3, .1*f, 0), (.5, .16*f, 0), (.68, .02*f, 0)], (.13, .11, .02), k=.05).tube([(.3, -.1*f, 0), (.46, -.15*f, 0), (.6, -.06*f, 0)], (.09, .07, .015), k=.04)
    b.add(sh, mat)


@emoji("🦀")
def crab(c):
    b, sh = Creature(c, (10, 0, 0)), Shape("x", .06)
    red, pale = tint("#F0562E"), tint("#FFD2A8")
    sh.ell((0, 0, 0), (.56, .36, .3))
    legs = Shape("x", .015)
    for p in ([(.44, -.06, .02), (.76, .06, .04), (.98, -.16, .04), (1.0, -.3, .04)], [(.42, -.14, .04), (.7, -.12, .08), (.88, -.38, .08), (.84, -.54, .08)], [(.34, -.22, .06), (.56, -.3, .1), (.66, -.54, .1), (.58, -.68, .1)]):
        for a_, b_, r0, r1 in zip(p, p[1:], (.075, .065, .045), (.065, .05, .012)):
            legs.cap(a_, b_, r0, r1, both=True)
        legs.ell(p[1], .075, both=True)
    legs.cap((.44, .12, .04), (.7, .24, .08), .085, .075, both=True).cap((.7, .24, .08), (.74, .44, .1), .08, .07, both=True)
    b.add(legs, red)
    for s in (1, -1):
        _claw(b, (.72*s, .42), 90 + 14*s, .72, red, s)
    b.add(sh, red, [(oval((0, -.32, .1), (.44, .16, .5)), pale)])
    for s in (1, -1):
        b.tube([(.16*s, .28, .14), (.18*s, .46, .2)], .042, red)
        b.ball((.18*s, .52, .2), (.105, .12, .1), "white")
        b.ball((.17*s, .49, .272), (.062, .072, .045), INK)
        b.ball((.17*s-.02, .515, .308), (.018, .018, .012), WHITE, n=9)
    b.done()
    p = b.to_canvas([(0, .04, 0), (1, .04, 0)])
    smile(c, .16*(p[1, 0]-p[0, 0]), .08, p[0, 1])


@emoji("🦞")
def lobster(c):
    b, sh = Creature(c, (12, 0, 0)), Shape("x", .02)
    red, dark = tint("#E8412C"), tint("#B62A20")
    sh.cap((0, .34, .04), (0, .0, .06), .17, .22)
    sh.cap((0, .4, .04), (0, .56, .06), .1, .02)
    for i, y in enumerate((-.24, -.38, -.52, -.66)):
        r = .2 - .022*i
        sh.ell((0, y, .04), (r, .1, r*.85), k=.01)
    for a in (-90, -50, -130, -16, -164):
        t = math.radians(a)
        sh.cap((0, -.72, .02), (.2*math.cos(t), -.74+.2*math.sin(t), .02), .06, .1, k=.01, wide=.6)
    b.add(sh, red, [(lambda P: np.maximum(np.abs(np.hypot(P[..., 0], P[..., 1]-.36)-.32)-.012, P[..., 1]-.2), dark)])
    legs = Shape("x", .01)
    for y0, x1, y1, x2, y2 in ((.2, .46, .26, .6, .08), (.1, .48, .06, .6, -.14), (.0, .46, -.12, .56, -.32), (-.1, .4, -.28, .46, -.48)):
        legs.cap((.16, y0, .02), (x1, y1, .06), .045, .04, both=True).cap((x1, y1, .06), (x2, y2, .02), .04, .012, both=True)
    legs.tube([(.14, .34, .06), (.38, .4, .08), (.5, .56, .08)], (.07, .07, .065), both=True)
    b.add(legs, red)
    for s in (1, -1):
        _claw(b, (.48*s, .52), 90 + 4*s, .82, red, s)
        b.tube([(.06*s, .46, .1), (.16*s, .74, .14), (.12*s, 1.0, .12), (.22*s, 1.18, .1)], (.022, .018, .015, .008), dark, step=.01)
        b.ball((.12*s, .46, .16), (.05, .055, .05), "dark")
    b.done()


@emoji("🦐")
def shrimp(c):
    b, sh = Creature(c, (6, 14, 0)), Shape("z", .015)
    coral, stripe = tint("#FA8A55"), tint("#E2502E")
    pts = [(-.62, .36, 0), (-.2, .6, 0), (.3, .56, 0), (.62, .18, 0), (.56, -.3, 0), (.2, -.58, 0), (-.14, -.6, 0)]
    r = (.12, .28, .29, .26, .21, .15, .1)
    p, rr, t, n = ridge(pts, r, 10)
    sh.cap((-.62, .4, 0), (-.96, .48, 0), .1, .015, k=.05)
    k = 26
    sh.tube(p[:k][::3], rr[:k][::3], n=3, wide=.8)
    for i in range(k-4, len(p)-2, 6):
        d = t[i]
        sh.cap(p[i], p[min(i+4, len(p)-1)], rr[i]*1.04, rr[min(i+4, len(p)-1)]*.93, k=.008, wide=.8)
    b.add(sh, coral, [(both(rings(p, .2, .045), lambda P: .1 - P[..., 0]), stripe)])
    tail = Shape("z", .01)
    e = p[-1]
    for a in (152, 182, 212):
        g = affinity.rotate(blob((0, .03), (.2, .1), (.36, .04), (.36, -.04), (.2, -.1), (0, -.03)), a, origin=(0, 0))
        tail.plate(g, .07, e+(.02, 0, .02*(a-182)/30))
    b.add(tail, stripe)
    legs = Shape("z", .01)
    for i, L in ((14, .3), (19, .32), (24, .32), (29, .3), (34, .27), (40, .24), (46, .2)):
        q = p[i] - n[i]*rr[i]*(-1 if n[20, 1] < 0 else 1)*.8
        dn = -n[i]*(-1 if n[20, 1] < 0 else 1)
        legs.tube([q + (0, 0, .08), q+dn*L*.6-t[i]*.05+(0, 0, .1), q+dn*L-t[i]*.16+(0, 0, .1)], (.045, .04, .012))
    b.add(legs, stripe, step=.014)
    for z in (.06, -.06):
        b.tube([(-.72, .36, z), (-.98, .3, z*1.5), (-1.06, .0, z*2), (-.9, -.34, z*2), (-.62, -.6, z*2)], (.024, .022, .02, .016, .008), stripe, step=.01)
        b.tube([(-.72, .38, z), (-.94, .24, z*2), (-.9, .02, z*3)], (.022, .018, .008), stripe, step=.01)
    b.eye(sh, (-.6, .46, .1), .072, style="msn")
    b.done()


@emoji("🦑")
def squid(c):
    b, sh = Creature(c, (4, 0, -30)), Shape("x", .05)
    red, pale = tint("#EC6A5A"), tint("#FFCABA")
    sh.cap((0, .1, 0), (0, .8, 0), .28, .07).ell((0, -.14, .02), (.25, .22, .22), k=.05)
    sh.plate(poly((0, .98), (.42, .56), (.1, .4), (-.1, .4), (-.42, .56), r=.04), .09, (0, 0, -.02), k=.05)
    b.add(sh, red, [(spots([(.1, .5, .16), (-.08, .36, .22), (.08, .22, .24), (-.12, .6, .12), (.0, .72, .1)], .035), pale)])
    arms = Shape("x", .02)
    for a in ([(.05, -.24, .14), (.08, -.5, .2), (.02, -.7, .2), (.1, -.86, .16)], [(.12, -.22, .1), (.24, -.46, .12), (.2, -.68, .1), (.32, -.8, .08)], [(.18, -.18, .02), (.42, -.34, .0), (.46, -.58, 0), (.6, -.62, 0)]):
        arms.tube(a, (.085, .075, .06, .02), both=True)
    b.add(arms, red)
    ten = Shape("x", .02)
    ten.tube([(.16, -.14, -.04), (.56, -.16, -.06), (.62, .16, -.06), (.5, .4, -.05)], (.05, .045, .042, .04), both=True).ell((.47, .47, -.04), (.075, .13, .05), (0, 0, 22), both=True, k=.03)
    b.add(ten, red, [(spots([(.47+dx, .47+dy, .02) for dx, dy in ((.02, -.06), (0, .02), (-.02, .09))]+[(-.47-dx, .47+dy, .02) for dx, dy in ((.02, -.06), (0, .02), (-.02, .09))], .03), pale)])
    b.eye(sh, (.13, -.1, .2), .075, style="msn")
    b.done()


@emoji("🦪")
def oyster(c):
    b = Creature(c, (0, 0, 0))
    grey, dark, pearl = tint("#8C8894"), tint("#5E5868"), tint("#F1E9EE")
    out = blob((-.9, -.46), (-.78, .0), (-.4, .3), (.1, .6), (.6, .84), (.9, .74), (.84, .3), (.62, -.14), (.3, -.52), (-.2, -.76), (-.66, -.74))
    for i, (g, z, m) in enumerate(((out, -.1, dark), (affinity.scale(out, .95, .93), .02, grey))):
        rng = np.random.default_rng(i)
        q = np.array(g.segmentize(.05).exterior.coords)[:-1]
        a = np.arange(len(q))
        q = q*(1 + .035*np.sin(a*.9+i) + .02*np.sin(a*2.3))[:, None]
        s = Shape()
        s.plate(Polygon(q).buffer(0).buffer(-.02).buffer(.02), .2, (0, 0, z), bevel=.09)
        b.add(s, m)
    s = Shape("z", .05)
    dish = affinity.translate(affinity.scale(out, .78, .74), .02, -.01)
    s.plate(dish.buffer(-.05).buffer(.05), .2, (0, 0, .08), bevel=.09)
    s.cut.plate(dish.buffer(-.1), .3, (0, 0, .28), bevel=.13, k=.05)
    b.add(s, pearl)
    m = Shape("z", .06)
    m.ell((-.18, -.2, .1), (.42, .26, .09), (0, 0, 30)).ell((.24, .14, .1), (.36, .2, .08), (0, 0, 48))
    b.add(m, tint("#D9C8B8"), [(oval((-.24, -.24, .16), (.22, .12, .1), (0, 0, 30)), tint("#B9A8AE"))])
    b.ball((.22, .1, .24), .17, tint("#FBF4FF", "#B9A8D8", "#FFFFFF", "#9A8CC0"), n=30)
    b.done()

# ---------------------------------------------------------------- snails, insects, spiders

def _legs(b, paths, r, mat, both=True, joint=1.15, step=.014, axis="x"):
    """Jointed insect legs: straight segments with knobs at the knees."""
    s = Shape(axis, .012)
    for p in paths:
        p = [tuple(q) if len(q) == 3 else (*q, 0) for q in p]
        rr = np.interp(np.linspace(0, 1, len(p)), np.linspace(0, 1, len(r)), r)
        for a, e, u, v in zip(p, p[1:], rr, rr[1:]):
            s.cap(a, e, u, v, both=both)
        for q, u in zip(p[1:-1], rr[1:-1]):
            s.ell(q, u*joint, both=both)
    b.add(s, mat, step=step)


@emoji("🐌")
def snail(c):
    b, sh = Creature(c, (6, -16, 0)), Shape("z", .05)
    skin, pale, shell_, dark = tint("#A9B85C"), tint("#E3E6A4"), tint("#C98448"), tint("#7E4A28")
    sh.tube([(-1.0, .05, 0), (-.5, .11, 0), (.1, .13, 0), (.6, .15, 0), (.84, .38, 0), (.9, .66, 0)], (.03, .12, .15, .16, .155, .15), wide=1.1)
    sh.cut.box((0, -.2, 0), (2, .2, 2), .01, k=.02)
    for z in (.09, -.09):
        sh.tube([(.92, .7, z), (.98, .9, z*1.3), (1.06, 1.1, z*1.7)], (.04, .032, .03), k=.03)
    b.add(sh, skin, [(lambda P: P[..., 1] - .06 - .02*np.sin(P[..., 0]*14), pale)])
    for z in (.153, -.153):
        b.ball((1.07, 1.13, z), (.085, .095, .08), "white")
        b.ball((1.1, 1.12, z+.05), (.05, .056, .045), INK)
        b.ball((1.075, 1.145, z+.088), (.016, .016, .012), WHITE, n=9)
    t = np.linspace(0, 2*math.pi*2.6, 90)
    k = np.exp(-.115*t)
    cx, cy = -.2, .72
    pts = np.c_[cx + .4*k*np.cos(t-1.2), cy + .4*k*np.sin(t-1.2), .26*(1-k)]
    s = Shape("z", .012)
    s.tube(pts, .245*k, n=2, wide=1.15)
    p, r = curve(pts, .245*k, 4)
    b.add(s, shell_, [(rings(p, .19, .035), dark)])
    m = [(.93, .5, .13), (.99, .47, .06), (1.0, .47, .0)]
    b.tube([sh.snap(q)[0] for q in ((.9, .52, .16), (.97, .48, .11), (1.03, .5, .04))], .012, INK, step=.01)
    b.done()


def _butterfly(c, main, edge, marks, veins=None):
    b = Creature(c, (0, 0, 0))
    up = blob((.04, .16), (.2, .52), (.56, .84), (.92, .84), (.96, .56), (.8, .2), (.46, .02), (.08, .0))
    lo = blob((.05, .06), (.42, .06), (.74, -.06), (.8, -.36), (.62, -.7), (.36, -.74), (.18, -.44), (.05, -.12))
    for g, z in ((lo, -.03), (up, .03)):
        w = Shape("x", .01)
        w.plate(g, .1, (0, 0, z), (0, -12, 0), bevel=.045, both=True)
        inner = g.buffer(-.085).buffer(-.03).buffer(.03)
        mk = [(both(drawn(union(inner, affinity.scale(inner, -1, 1, origin=(0, 0)))), above(-.4, 2)), main)]
        b.add(w, edge, mk + marks(g, inner))
    s = Shape("x", .03)
    s.cap((0, .12, .06), (0, .24, .06), .085, .08).ell((0, .4, .07), (.095, .09, .09), k=.02).cap((0, .04, .05), (0, -.42, .03), .075, .035, k=.02)
    s.tube([(.04, .46, .08), (.12, .68, .08), (.24, .82, .08)], (.018, .016, .016), both=True).ell((.25, .83, .08), .035, both=True)
    b.add(s, tint("#3A3440"))
    for k in (1, -1):
        b.ball((.05*k, .42, .15), (.035, .04, .02), "white")
        b.ball((.048*k, .41, .165), (.02, .024, .015), INK)
    b.done()


@emoji("🦋")
def butterfly(c):
    ink = tint("#2E3A66")

    def marks(g, inner):
        core = union(inner.buffer(-.15).buffer(.06))
        dots = [affinity.translate(ell(0, 0, .028), x, y) for x, y in ((.84, .74), (.9, .56), (.82, .36), (.7, .82), (.72, -.4), (.6, -.62), (.42, -.68), (.74, -.2)) if g.buffer(-.03).contains(ell(x, y, .01))]
        both_sides = lambda q: union(q, affinity.scale(q, -1, 1, origin=(0, 0)))
        return [(drawn(both_sides(affinity.translate(core, -.03, 0))), tint("#8CCBFA")), (drawn(both_sides(union(*dots))), "white")]
    _butterfly(c, tint("#3F95EE"), ink, marks)


@emoji("🫌")
def monarch(c):
    ink = tint("#2E2630")

    def marks(g, inner):
        top = g.bounds[3] > .5
        root = (.06, .12) if top else (.08, .04)
        ends = ((.5, 1.0), (.8, .95), (1.05, .72), (1.0, .36)) if top else ((.95, .0), (.95, -.36), (.7, -.8), (.36, -.9))
        veins = [stroke([root, e], .04) for e in ends] + ([stroke(spline([(.62, .72), (.6, .42), (.36, .12)]), .035)] if top else [stroke(spline([(.6, .02), (.5, -.3), (.28, -.42)]), .035)])
        rim = np.array(g.buffer(-.045).exterior.segmentize(.01).coords)
        s = np.r_[0, np.cumsum(np.hypot(*np.diff(rim, axis=0).T))]
        dots = [ell(*rim[np.searchsorted(s, q)], .02) for q in np.arange(.04, s[-1], .085)]
        dots = [d for d in dots if d.centroid.x > .3]
        both_sides = lambda q: union(q, affinity.scale(q, -1, 1, origin=(0, 0)))
        tip = [ell(.72, .72, .05, .035, 20), ell(.84, .62, .04, .03, 60)] if top else []
        return [(drawn(both_sides(union(*veins))), ink), (drawn(both_sides(union(*dots))), "white")] + ([(drawn(both_sides(union(*tip))), tint("#FFD9A0"))] if tip else [])
    _butterfly(c, tint("#F5821F"), ink, marks)


@emoji("🐛")
def caterpillar(c):
    b = Creature(c, (8, 20, 0))
    green, dark, face = tint("#8CCB3A"), tint("#4C9A34"), tint("#F5892E")
    path = [(-.52, .5, 0), (-.18, .3, 0), (.14, .42, 0), (.42, .56, 0), (.72, .4, 0), (.98, .2, 0)]
    p, _ = curve(path, .1, 12)
    idx = np.linspace(0, len(p)-1, 6).astype(int)
    s = Shape("z", .02)
    for j, i in enumerate(idx):
        s.ell(p[i], (.215-.014*j, .25-.018*j, .235-.016*j), k=.012)
    b.add(s, green, [(spots([p[i]+(0, .12, z) for i in idx for z in (.17, -.17)], .055), "sun"), (lambda P: np.min([np.abs(P[..., 0]-p[i][0])-.045 for i in idx[1:]], axis=0), dark)])
    f = Shape("z", .02)
    for i in idx:
        f.cap(p[i]-(0, .16, -.13), p[i]-(.02, .29, -.15), .06, .05).cap(p[i]-(0, .16, .13), p[i]-(.02, .29, .15), .06, .05)
    b.add(f, face)
    q = np.concatenate([[p[i]+(dx, .2, z) for dx in (-.06, .06)] for i in idx for z in (-.05, .05)])
    b.quills(q, np.array([(dx*3, 1, z*4) for i in idx for z in (-.05, .05) for dx in (-.06, .06)]), .13, .014, tint("#3E7A2C"))
    h = Shape("z", .05)
    fr = h.f = Frame((-.72, .72, 0), (0, 14, 0))
    h.ell((0, 0, 0), (.3, .3, .28))
    b.add(h, face)
    for z in (.1, -.1):
        b.tube([fr((-.02, .26, z)), fr((-.08, .44, z*1.4)), fr((-.18, .52, z*2))], .026, INK, step=.012)
        b.ball(fr((-.19, .53, z*2)), .048, "dark")
    b.eye(h, (-.2, .05, .16), .078, style="msn")
    b.tube([h.snap(q)[0] for q in ((-.27, -.11, .05), (-.23, -.15, .13), (-.13, -.12, .22))], .014, INK, step=.01)
    b.done()


@emoji("🐜")
def ant(c):
    b, sh = Creature(c, (8, 22, 0)), Shape("z", .03)
    coat = tint("#8A4A3C")
    sh.ell((.62, .56, 0), (.36, .27, .27), (0, 0, -8)).cap((.22, .5, 0), (.3, .52, 0), .07).ell((.02, .5, 0), (.22, .16, .16)).ell((-.22, .56, 0), (.1, .1, .1))
    h = sh.f = Frame((-.5, .68, 0), (0, 16, -14))
    sh.ell((0, 0, 0), (.27, .25, .25))
    sh.f = Frame()
    b.add(sh, coat, [(both(lambda P: np.min([np.abs((P[..., 0]-x)*1.0 - .12*(P[..., 1]-.56)) - .014 for x in (.52, .68, .82)], axis=0), above(.4, 0)), tint("#5C2C24"))])
    _legs(b, [[(-.06, .44, .1), (-.24, .5, .3), (-.42, .04, .42)], [(.02, .42, .12), (.04, .5, .36), (.06, .03, .5)], [(.1, .44, .1), (.32, .5, .32), (.46, .03, .44)]], (.045, .038, .022), tint("#6A342A"), axis="z")
    for z in (.08, -.08):
        b.tube([h((-.08, .2, z)), h((-.16, .46, z*2)), h((-.38, .54, z*2.6))], (.026, .022, .024), tint("#6A342A"), step=.012)
        b.tube([h((-.2, -.12, z*1.2)), h((-.32, -.18, z*1.2)), h((-.34, -.26, z*.3))], (.035, .03, .012), tint("#6A342A"), step=.012)
    sh.f = h
    b.eye(sh, (-.13, .05, .17), .075, style="msn")
    b.done()


@emoji("🐝")
def bee(c):
    b, sh = Creature(c, (8, 24, -6)), Shape("z", .05)
    yel, ink = "yellow", tint("#3E3238")
    sh.tube([(-.08, .5, 0), (.26, .48, 0), (.62, .4, 0), (.82, .34, 0)], (.3, .34, .25, .1), k=.05)
    h = sh.f = Frame((-.5, .56, 0), (0, 16, 0))
    sh.ell((0, 0, 0), (.27, .28, .27), k=.03)
    sh.f = Frame()
    st = lambda P: np.min([np.abs(P[..., 0]-x-.12*(P[..., 1]-.5))-w for x, w in ((.12, .065), (.38, .065), (.62, .06))], axis=0)
    b.add(sh, yel, [(st, ink), (above(.76, 0), ink)])
    b.quills([(.88, .33, 0)], [(1, -.18, 0)], .2, .05, ink, 10)
    w = Shape("z", .01)
    for z in (1, -1):
        w.plate(affinity.rotate(blob((0, -.03), (-.14, .3), (-.06, .6), (.14, .66), (.26, .46), (.16, .14)), -34, origin=(0, 0)), .06, (.0, .74, .16*z), (24*z, 0, 0))
        w.plate(affinity.rotate(blob((0, -.03), (-.1, .22), (-.04, .42), (.1, .46), (.18, .32), (.1, .1)), -66, origin=(0, 0)), .06, (.1, .76, .2*z), (30*z, 0, 0))
    b.add(w, tint("#CFE4FA"))
    _legs(b, [[(-.1, .26, .14), (-.16, .1, .2), (-.28, .02, .2)], [(.12, .2, .16), (.1, .04, .22), (.0, -.04, .22)], [(.36, .2, .14), (.38, .04, .2), (.3, -.06, .2)]], (.04, .036, .025), ink, axis="z")
    for z in (.09, -.09):
        b.tube([h((-.06, .24, z)), h((-.12, .42, z*1.6)), h((-.26, .5, z*2))], .022, ink, step=.012)
        b.ball(h((-.27, .505, z*2)), .042, "dark")
    sh.f = h
    b.eye(sh, (-.15, .04, .17), .085, style="msn")
    b.tube([sh.snap(q)[0] for q in ((-.25, -.1, .05), (-.21, -.14, .12), (-.12, -.12, .2))], .013, INK, step=.01)
    b.done()


def _beetle(c, wing, thorax, head, marks=(), body=(.62, .72, .36), leg=None, y=-.1, hr=.3):
    """Beetle from above, facing up."""
    b, sh = Creature(c, (6, 0, 0)), Shape("x", .02)
    bx, by, bz = body
    leg = leg or thorax
    _legs(b, [[(bx*.72, y+.36, -.04), (bx+.18, y+.62, .02), (bx+.3, y+.92, 0)], [(bx*.9, y+.02, -.04), (bx+.24, y+.12, .02), (bx+.34, y-.12, 0)],
              [(bx*.72, y-.34, -.04), (bx+.14, y-.5, .02), (bx+.2, y-.82, 0)]], (.065, .055, .025), leg)
    seam = lambda P: np.maximum(np.abs(P[..., 0]) - .014 - .05*np.clip((y-.34-P[..., 1])*1.2, 0, 1), 0-P[..., 2])
    sh.ell((0, y, 0), body)
    b.add(sh, wing, [*marks, (seam, leg)])
    t = Shape("x", .02)
    t.ell((0, y+by*.78, .02), (bx*.76, .24, bz*.86))
    b.add(t, thorax)
    h = Shape("x", .02)
    hy = y+by*.78+.24
    h.ell((0, hy, .02), (hr, .2, .22))
    h.tube([(.12, hy+.12, .04), (.2, hy+.28, .06), (.34, hy+.32, .06)], (.032, .028, .034), both=True)
    b.add(h, head)
    return b, hy


@emoji("🐞")
def ladybug(c):
    ink = tint("#33323E")
    s = spots([(x*k, y, z) for k in (1, -1) for x, y, z in ((.28, .18, .3), (.44, -.14, .22), (.22, -.34, .28), (.4, -.5, .14))] + [(0, .36, .3)], [.13, .12, .115, .1]*2+[.13])
    b, y = _beetle(c, "red", ink, ink, [(s, ink)], (.72, .72, .42), y=-.12)
    for k in (1, -1):
        b.ball((.17*k, y+.02, .2), (.09, .1, .06), "white")
        b.ball((.16*k, y+.045, .245), (.05, .058, .03), INK)
    b.done()


@emoji("🪲")
def beetle(c):
    green, dark, gold_ = tint("#3FAE4E"), tint("#1F6A40"), tint("#B9D83A")
    shine = both(either(oval((.24, .0, .3), (.12, .46, .4), (0, 0, 8)), oval((-.24, .0, .3), (.12, .46, .4), (0, 0, -8))), above(0, 2))
    b, y = _beetle(c, green, tint("#2F9A5A"), tint("#2A8450"), [(shine, gold_)], (.58, .74, .38), leg=dark, y=-.14)
    for k in (1, -1):
        b.ball((.2*k, y+.02, .16), (.075, .085, .055), "white")
        b.ball((.19*k, y+.04, .2), (.042, .05, .03), INK)
    b.done()


@emoji("🪳")
def cockroach(c):
    b = Creature(c, (6, 0, 0))
    coat, dark, tan = tint("#9A4E26"), tint("#5E2C1A"), tint("#DB9A52")
    _legs(b, [[(.16, .3, 0), (.4, .4, .05), (.5, .7, 0)], [(.2, .06, 0), (.5, .02, .05), (.62, -.26, 0)], [(.18, -.14, 0), (.46, -.34, .05), (.6, -.78, 0)]], (.05, .042, .016), dark)
    t = Shape("x", .01)
    t.tube([(.06, .62, .06), (.2, .9, .08), (.44, .98, .06), (.6, .8, .02)], (.02, .018, .015, .01), both=True)
    b.add(t, dark, step=.012)
    s = Shape("x", .02)
    s.ell((0, -.24, 0), (.3, .64, .19))
    v = lambda P: np.min([np.abs(np.abs(P[..., 0]) - .1 - .12*k - .12*(P[..., 1]+.6)*(.3+k*.3)) - .009 for k in (0, .8)], axis=0)
    b.add(s, coat, [(lambda P: np.abs(P[..., 0]) - .013, dark), (both(v, below(.1)), dark), (above(.26), dark)])
    p = Shape("x", .02)
    p.ell((0, .38, .06), (.27, .19, .16)).ell((0, .56, .04), (.14, .11, .11), k=.02)
    b.add(p, tan, [(either(oval((.09, .38, .2), (.07, .09, .1)), oval((-.09, .38, .2), (.07, .09, .1))), dark), (above(.5), dark)])
    for k in (1, -1):
        b.ball((.085*k, .6, .1), (.045, .05, .04), "white")
        b.ball((.082*k, .612, .128), (.026, .03, .02), INK)
    b.done()


@emoji("🦗")
def cricket(c):
    b, sh = Creature(c, (8, 24, 0)), Shape("z", .04)
    coat, dark, pale = tint("#8FAE3E"), tint("#55702A"), tint("#D3DE8A")
    sh.tube([(-.28, .5, 0), (.1, .5, 0), (.5, .44, 0), (.92, .36, 0)], (.2, .2, .16, .05))
    h = sh.f = Frame((-.54, .56, 0), (0, 16, 0))
    sh.ell((0, 0, 0), (.2, .24, .2), k=.02)
    sh.f = Frame()
    b.add(sh, coat, [(both(lambda P: np.abs((P[..., 0]/.13) % 1 - .5)*.13 - .012, below(.42), above(-.1, 0)), dark), (below(.36), pale)])
    w = Shape("z", .02)
    for s in (1, -1):
        w.plate(blob((-.3, .06), (-.2, .16), (.3, .14), (.86, .0), (.84, -.06), (.3, -.08), (-.24, -.08)), .06, (.12, .58, .15*s), (0, 6*s, 0), dome=.03*s)
    b.add(w, tint("#B3C95A"))
    big = Shape("z", .02)
    for s in (1, -1):
        big.cap((.2, .4, .2*s), (.64, 1.02, .28*s), .13, .055).cap((.64, 1.02, .28*s), (.94, .1, .3*s), .05, .032).cap((.94, .08, .3*s), (1.08, .04, .3*s), .035, .02)
    b.add(big, coat, [(both(lambda P: np.abs((P[..., 1]/.11) % 1 - .5)*.11 - .016, above(.52), below(.94)), dark)])
    _legs(b, [[(-.3, .36, .14), (-.44, .3, .26), (-.56, .03, .3)], [(-.02, .34, .14), (.0, .28, .28), (-.08, .03, .32)]], (.04, .034, .024), dark, axis="z")
    for z in (.07, -.07):
        b.tube([h((-.06, .2, z)), h((-.14, .5, z*2)), h((.1, .82, z*3)), h((.5, .92, z*4))], (.02, .016, .013, .008), dark, step=.01)
    sh.f = h
    b.eye(sh, (-.12, .07, .13), .07, style="msn")
    b.done()


@emoji("🕷")
def spider(c):
    b, sh = Creature(c, (8, 0, 0)), Shape("x", .03)
    ink = tint("#4A4660")
    sh.ell((0, -.3, .06), (.36, .42, .34)).ell((0, .2, .06), (.25, .23, .22))
    sh.cap((.08, .4, .12), (.06, .54, .14), .055, .03, both=True)
    paths = [[(.14, .32, 0), (.34, .66, .12), (.36, .98, 0)], [(.18, .24, 0), (.6, .52, .14), (.84, .84, 0)], [(.18, .12, 0), (.64, .08, .14), (.94, -.24, 0)], [(.14, .04, 0), (.52, -.32, .14), (.66, -.9, 0)]]
    _legs(b, paths, (.06, .052, .02), ink)
    b.add(sh, ink, [(both(either(lambda P: np.abs(P[..., 0]) + np.abs(P[..., 1]+.18)*.9 - .13, lambda P: np.abs(P[..., 0]) + np.abs(P[..., 1]+.42)*.9 - .13), above(.1, 2)), "red")])
    for k in (1, -1):
        b.ball((.095*k, .26, .26), (.075, .085, .05), "white")
        b.ball((.09*k, .25, .297), (.043, .05, .03), INK)
        b.ball((.09*k-.014, .268, .32), (.013, .013, .01), WHITE, n=9)
    b.done()


@emoji("🕸")
def web(c):
    b = Creature(c, (0, 0, 0))
    s = Shape("x", .01)
    n = 8
    a = np.arange(n)*2*math.pi/n + math.pi/8
    for t in a:
        s.cap((0, 0, 0), (math.cos(t), math.sin(t), 0), .024, .03)
    for r in (.24, .5, .78):
        for t0, t1 in zip(a, np.roll(a, -1)):
            p, q = np.array((r*math.cos(t0), r*math.sin(t0), 0)), np.array((r*math.cos(t1), r*math.sin(t1), 0))
            m = (p+q)/2*.84
            s.tube([p, m, q], .022, n=5, k=.01)
    b.add(s, tint("#AAB4D8"), step=.012)
    b.done()


@emoji("🦂")
def scorpion(c):
    b, sh = Creature(c, (40, 38, 0)), Shape("z", .015)
    coat, dark = tint("#D08A32"), tint("#8E5420")
    for i, x in enumerate(np.linspace(-.28, .36, 6)):
        sh.ell((x, .26, 0), (.12, .13+.02*math.sin(i), .2-.012*abs(i-2)), k=.01)
    sh.ell((-.4, .27, 0), (.18, .14, .19), k=.02)
    tail = [(.46, .28, 0), (.72, .36, 0), (.92, .58, 0), (.96, .84, 0), (.82, 1.06, 0), (.58, 1.14, 0)]
    p, r = curve(tail, (.12, .1, .1, .095, .09, .08), 6)
    for i in range(0, len(p), 5):
        sh.ell(p[i], np.interp(i, [0, len(p)], [.125, .1]), k=.01)
    b.add(sh, coat)
    st = Shape("z", .03)
    st.ell((.42, 1.12, 0), (.13, .11, .1)).tube([(.34, 1.12, 0), (.22, 1.04, 0), (.2, .88, 0)], (.08, .05, .008))
    b.add(st, dark)
    _legs(b, [[(x, .22, .14), (x+.02+d*.4, .34, .36), (x+d, .02, .54)] for x, d in ((-.3, -.12), (-.12, -.02), (.08, .1), (.26, .2))], (.045, .038, .014), dark, axis="z")
    for s in (1, -1):
        a = Shape("z", .02)
        a.cap((-.5, .26, .12*s), (-.62, .32, .36*s), .06, .055).cap((-.62, .32, .36*s), (-.9, .3, .34*s), .055, .06)
        a.ell((-1.06, .3, .32*s), (.17, .11, .12)).tube([(-1.14, .32, .38*s), (-1.3, .33, .4*s), (-1.42, .32, .32*s)], (.07, .055, .012)).tube([(-1.14, .3, .24*s), (-1.28, .31, .21*s), (-1.4, .31, .26*s)], (.055, .045, .012))
        b.add(a, coat)
    b.eye(sh, (-.52, .34, .09), .05, style="msn")
    b.done()


@emoji("🦟")
def mosquito(c):
    b, sh = Creature(c, (6, 24, 0)), Shape("z", .03)
    grey, dark = tint("#7E7A92"), tint("#4A4660")
    sh.ell((-.12, .72, 0), (.2, .19, .17)).tube([(.04, .68, 0), (.4, .54, 0), (.84, .3, 0)], (.1, .13, .035))
    h = sh.f = Frame((-.38, .64, 0), (0, 14, 0))
    sh.ell((0, 0, 0), (.16, .16, .16), k=.02)
    sh.f = Frame()
    b.add(sh, grey, [(both(lambda P: np.abs((P[..., 0]/.15) % 1 - .5)*.15 - .035, above(.12, 0)), dark), (oval((.42, .44, 0), (.24, .09, .3), (0, 0, -26)), "red")])
    b.tube([h((-.12, -.08, 0)), h((-.34, -.34, 0)), h((-.5, -.56, 0))], (.035, .022, .01), dark, step=.01)
    w = Shape("z", .01)
    for z in (1, -1):
        w.plate(affinity.rotate(blob((0, -.03), (.2, .1), (.62, .14), (.86, .04), (.7, -.09), (.3, -.1)), 26 if z > 0 else 46, origin=(0, 0)), .045, (-.08, .84, .1*z), (14*z, 0, 0))
    b.add(w, tint("#D5E6FA"))
    _legs(b, [[(-.2, .56, .1), (-.42, .74, .28), (-.6, .06, .34)], [(-.12, .54, .1), (-.08, .72, .34), (-.14, .02, .42)], [(-.02, .56, .1), (.3, .82, .3), (.44, .1, .38), (.6, .02, .38)]], (.028, .024, .013), dark, axis="z")
    for z in (.05, -.05):
        b.tube([h((-.06, .13, z)), h((-.18, .32, z*2.4)), h((-.36, .4, z*3))], (.016, .013, .008), dark, step=.01)
    sh.f = h
    b.eye(sh, (-.08, .04, .1), .07, style="msn")
    b.done()


@emoji("🪰")
def fly(c):
    b = Creature(c, (6, 0, 0))
    coat, dark, stripe = tint("#5A6E84"), tint("#343C50"), tint("#8FA6BC")
    _legs(b, [[(.16, .24, 0), (.44, .36, .06), (.6, .66, 0)], [(.2, .08, 0), (.6, .1, .06), (.86, -.1, 0)], [(.16, -.06, 0), (.44, -.46, .06), (.5, -.94, 0)]], (.045, .038, .014), dark)
    s = Shape("x", .02)
    s.ell((0, .12, .06), (.28, .28, .24)).ell((0, -.34, .04), (.27, .36, .22))
    b.add(s, coat, [(both(lambda P: np.min([np.abs(np.abs(P[..., 0])-x)-.022 for x in (.06, .17)], axis=0), above(-.04)), dark), (both(lambda P: np.abs((P[..., 1]/.15) % 1 - .5)*.15 - .03, below(-.12)), dark)])
    w = Shape("x", .01)
    g = blob((.06, .1), (.3, .0), (.66, -.4), (.72, -.72), (.5, -.82), (.26, -.56), (.1, -.16))
    w.plate(g, .05, (0, 0, .24), (6, -8, 0), both=True)
    vein = union(*[stroke(spline([(.1, .04), (.3+.1*k, -.3), (.36+.17*k, -.76)]), .022) for k in (0, 1)])
    b.add(w, tint("#CFE0F4"), [(drawn(union(vein, affinity.scale(vein, -1, 1, origin=(0, 0)))), tint("#93A8CC"))])
    h = Shape("x", .02)
    h.ell((0, .46, .06), (.2, .16, .17))
    b.add(h, dark)
    for k in (1, -1):
        b.ball((.17*k, .5, .12), (.15, .17, .13), "red", rotation(0, 0, -18*k))
        b.ball((.17*k-.03, .55, .245), (.035, .035, .014), WHITE, n=9)
        b.tube([(.03*k, .6, .1), (.06*k, .72, .12), (.12*k, .76, .12)], .014, dark, step=.01)
    b.done()


@emoji("🪱")
def worm(c):
    b, sh = Creature(c, (6, 0, 0)), Shape("z", .02)
    pink, deep, pale = tint("#EE8290"), tint("#D25A70"), tint("#FFB8B4")
    path = [(-.62, .72, 0), (-.5, .34, 0), (-.06, .3, 0), (.34, .6, 0), (.66, .44, 0), (.52, .04, 0), (.0, -.22, 0), (-.28, -.5, 0), (.02, -.76, 0), (.46, -.7, 0), (.8, -.48, 0)]
    r = (.175, .17, .165, .165, .165, .165, .16, .15, .135, .11, .04)
    sh.tube(path, r, n=10)
    p, _ = curve(path, r, 10)
    b.add(sh, pink, [(both(rings(p, .13, .024), lambda P: .24-np.linalg.norm(P-p[0], axis=-1)), deep), (both(near_line(p[24:36], .3), lambda P: -near_line(p[:22], .12)(P)), pale)])
    sh.ell((-.62, .74, 0), .18)
    for k in (1, -1):
        q = np.array((-.63+.075*k, .8, .145))
        b.ball(q, (.062, .078, .045), "white")
        b.ball(q+(-.004*k, -.018, .028), (.036, .044, .025), INK)
    b.tube([(-.7, .66, .16), (-.63, .625, .175), (-.56, .66, .165)], .014, INK, step=.01)
    b.done()


@emoji("🦠")
def microbe(c):
    b, sh = Creature(c, (10, -14, 8)), Shape("z", .03)
    green, dark, pale = tint("#6CBF3E"), tint("#3E8E34"), tint("#B8E27A")
    sh.ell((0, 0, 0), .62)
    i = np.arange(34) + .5
    y, a = 1-2*i/34, i*math.pi*(3-5**.5)
    n = np.c_[np.cos(a)*np.sqrt(1-y*y), y, np.sin(a)*np.sqrt(1-y*y)]
    front = (n@b.R.T)[:, 2]
    stalk = Shape("z", .01)
    for v in n[front > -.75]:
        stalk.cap(v*.55, v*.8, .045, .034).ell(v*.86, .085, k=.03)
    m = n[front > .1]
    q = np.array([(u+w)/np.linalg.norm(u+w) for u, w in zip(m, m[3:])])
    b.add(sh, green, [(spots(q*.62, .07), dark)])
    b.add(stalk, dark, [(lambda P: .845-np.linalg.norm(P, axis=-1), pale)])
    b.done()
