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
    cream = tint("#F8E2B4")
    q = _dog(b, None, lift=.12)
    q.tail([(0, 0, 0), (.14, .1, 0), (.24, .3, 0), (.12, .46, 0), (-.04, .38, 0), (0, .26, 0)], (.08, .08, .07, .05))
    b.add(q.sh, tint("#E29C48"), [(oval((-.22, -.12, 0), (.17, .1, .2), frame=q.h), cream), (oval(q.front+(-.24, -.1, 0), (.13, .26, .16)), cream),
                                  (spots([q.back+(.17, .34, 0)], .13), cream), (below(.1), cream)])
    _dog_face(b, q)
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
        r = np.linspace(.2, .07, 26)
        q.on_head(b, [(.13 + r_*math.sin(k), -.0 + r_*math.cos(k), .24 + .025*(k+.9)) for k, r_ in zip(t, r)], np.linspace(.085, .035, 26), tint("#D9A860"))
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


def _nose(b, sh, y, r, mat="dark", sink=.3, x=0):
    b.ball((x, y, fits(sh, x, y) + r[2]*(1-2*sink)), r, mat)


def _front(c):
    return Creature(c, (0, 0, 0))


@emoji("🐶")
def dog_face(c):
    b, sh = _front(c), _face()
    cream, ear = tint("#FFF3DA"), tint("#8A4E26")
    sh.ell((0, .1, 0), (.68, .7, .55)).ell((0, -.34, .2), (.56, .46, .45), k=.15)
    sh.ell((0, -.34, .5), (.36, .27, .28), k=.1)
    blaze = drawn(union(ell(0, -.42, .46, .37), poly((-.1, .85), (.1, .85), (.2, -.1), (-.2, -.1), r=.05)))
    b.add(sh, tint("#F2B04A"), [(blaze, cream)])
    for s in (-1, 1):
        e = Shape("x")
        e.tube([(s*.42, .66, .16), (s*.72, .56, .22), (s*.84, .16, .2), (s*.8, -.18, .18)], (.13, .2, .2, .17), wide=.5)
        b.add(e, ear)
    _nose(b, sh, -.2, (.16, .115, .1))
    b.done(fit=False, y=-.02)
    face_eyes(c, .3, .13, .82)
    mouth(c, 0, -.42, .13, .1)
    with c.at(0, -.5, .5):
        c.puff(rbox(-.18, -.2, .18, .035, .034).union(rbox(-.18, -.44, .18, -.02, .178)), "pink", .6)
        c.line([(0, -.04), (0, -.24)], "#B83A58", .035)


@emoji("🦊")
def fox(c):
    b, sh = _front(c), _face()
    cream, ink = tint("#FFF4E4"), tint("#4A2A22")
    sh.ell((0, .08, 0), (.66, .56, .45))
    sh.cap((.26, -.12, .05), (.8, -.3, -.05), .36, .05, k=.14, both=True)
    sh.cap((0, -.2, .2), (0, -.6, .42), .42, .18, k=.18)
    inner = point_ears(sh, (.76, .92), (.16, .5), (.72, .1), inset=.1, depth=.24)
    cheeks = union(poly((0, -.24), (.24, -.1), (.52, -.04), (1.2, -.12), (1.2, -1.2), (0, -1.2), r=.0), poly((0, -.24), (-.24, -.1), (-.52, -.04), (-1.2, -.12), (-1.2, -1.2), (0, -1.2)))
    b.add(sh, tint("#F5832A"), [(inner, tint("#FFD9B0")), (drawn(cheeks), cream), (both(above(.72), below(-.0, 2)), ink), (above(.76), ink)])
    _nose(b, sh, -.46, (.12, .09, .08))
    b.done(fit=False, y=-.06)
    face_eyes(c, .3, .1, .74)
    mouth(c, 0, -.62, .09, .07, .036)


@emoji("🦁")
def lion(c):
    b = _front(c)
    for n, r0, r1, z, mat, turn in ((13, .72, .95, -.22, tint("#A8451C"), 0), (11, .6, .79, -.02, tint("#D8691F"), 9)):
        m = Shape("x")
        m.plate(affinity.scale(tufts(n, r0, r1, turn, soft=.045), 1, 1.04), .4, (0, 0, z), bevel=.19)
        b.add(m, mat)
    sh = _face()
    inner = round_ears(sh, .46, .5, .17, .13, .12)
    sh.ell((0, -.02, .1), (.58, .56, .45)).ell((.17, -.3, .5), (.2, .16, .16), k=.08, both=True).ell((0, -.48, .4), (.18, .12, .16), k=.06)
    b.add(sh, tint("#FBB936"), [(inner, tint("#A8481C")), (oval((0, -.38, .7), (.4, .24, .5)), tint("#FFF1D2"))])
    _nose(b, sh, -.17, (.14, .09, .08), tint("#7A3420"))
    b.done(fit=False)
    face_eyes(c, .26, .12, .68)
    mouth(c, 0, -.34, .11, .09)


@emoji("🐯")
def tiger(c):
    b, sh = _front(c), _face()
    cream, ink = tint("#FFF8EA"), tint("#35241E")
    inner = round_ears(sh, .56, .58, .26, .16)
    sh.ell((0, .0, 0), (.76, .7, .5)).ell((.36, -.3, .1), (.42, .4, .4), k=.15, both=True)
    sh.ell((.17, -.34, .5), (.21, .17, .17), k=.08, both=True).ell((0, -.54, .38), (.2, .14, .18), k=.08)
    marks = [ell(0, .54, .27, .05), ell(0, .39, .2, .042), ell(0, .5, .045, .24)]
    for s in (-1, 1):
        for y0, y1, x0 in ((.16, .22, .54), (-.08, -.08, .5), (-.32, -.38, .5)):
            marks.append(poly((s*x0, y0), (s*.95, y1+.09), (s*.95, y1-.07), r=.015))
    white = union(ell(0, -.45, .5, .3), ell(-.3, .3, .17, .1, 20), ell(.3, .3, .17, .1, -20))
    b.add(sh, tint("#FBA728"), [(inner, cream), (drawn(white), cream), (both(drawn(union(*marks)), above(-.08, 2)), ink)])
    _nose(b, sh, -.21, (.14, .09, .08), PINK)
    b.done(fit=False, y=-.02)
    face_eyes(c, .31, .08, .74)
    mouth(c, 0, -.38, .13, .1)
    whiskers(c, .5, -.38, length=.4)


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
    b.add(e, "white", [(both(spots([(0, 0, 0)], 0), above(9)), ink), (oval((.74, .33, .14), (.13, .07, .1)), PINK), (oval((-.74, .33, .14), (.13, .07, .1)), PINK), (below(-.4, 0), ink)])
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
    coat = tint("#B8BCD8")
    inner = round_ears(sh, .58, .5, .4, .15, -.12, .68)
    sh.ell((0, -.14, 0), (.62, .56, .5)).cap((0, -.3, .15), (0, -.56, .45), .36, .16, k=.12)
    b.add(sh, coat, [(inner, PINK), (oval((0, -.56, .5), (.34, .2, .4)), tint("#F0F1FA"))])
    _nose(b, sh, -.44, (.12, .09, .09), tint("#F4788E"))
    b.done(fit=False)
    face_eyes(c, .25, -.02, .74)
    mouth(c, 0, -.6, .085, .07, .036)
    whiskers(c, .38, -.48, "#5A5E7C", .46)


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
    coat = tint("#E4E2EE")
    sh.tube([(.2, .2, -.05), (.28, .62, -.02), (.34, .88, -.02)], (.16, .17, .07), both=True, wide=.6, k=.06)
    ear = union(capsule((.27, .5), (.33, .84), .085, .03), capsule((-.27, .5), (-.33, .84), .085, .03))
    sh.ell((0, -.26, 0), (.6, .5, .45)).ell((.28, -.46, .1), (.4, .34, .38), k=.12, both=True)
    sh.ell((.12, -.5, .46), (.17, .14, .15), k=.06, both=True)
    b.add(sh, coat, [(both(drawn(ear), above(.0, 2)), PINK), (oval((0, -.6, .55), (.36, .26, .4)), "white")])
    _nose(b, sh, -.38, (.1, .07, .07), tint("#F4788E"))
    b.done(fit=False, y=.02)
    with c.at(0, -.62):
        teeth = union(rbox(-.085, -.12, -.004, .05, .025), rbox(.004, -.12, .085, .05, .025))
        c.puff(teeth, "white", .5)
    face_eyes(c, .27, -.14, .74)
    mouth(c, 0, -.52, .1, .085)
    whiskers(c, .4, -.48, "#6A6C88", .42)


@emoji("🐨")
def koala(c):
    b, sh = _front(c), _face()
    coat = tint("#A4A8BE")
    e = Shape("x", .05)
    fluff(e, (.66, .32, -.1), (.33, .34, .2), 26, .42, both=True)
    b.add(e, coat, [(either(oval((.64, .3, .12), (.2, .22, .2)), oval((-.64, .3, .12), (.2, .22, .2))), tint("#F4E6EC"))])
    sh.ell((0, .06, 0), (.6, .66, .5)).ell((.22, -.34, .05), (.42, .36, .4), k=.15, both=True)
    b.add(sh, coat, [(oval((0, -.72, .3), (.36, .2, .5)), tint("#E6E6F0"))])
    n = Shape("x")
    n.cap((0, .02, .5), (0, -.26, .56), .12, .19)
    b.add(n, "dark")
    b.done(fit=False)
    face_eyes(c, .32, .12, .7)
    c.line(arc(0, -.5, .13, .07, 200, 340), "#4A4860", .042)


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
    face_eyes(c, .19, .12, .56)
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

def _profile(c, rot=(6, 30, 0)):
    return Creature(c, rot), Shape("z")


def _horse_head(c, coat, muzzle, mane, horn=False):
    b, sh = _profile(c)
    sh.ell((0, .3, 0), (.34, .32, .27)).ell((.02, .1, 0), (.3, .28, .23), k=.1)
    sh.cap((-.12, .22, 0), (-.62, -.3, 0), .26, .17, k=.12).ell((-.66, -.34, 0), (.19, .18, .18), k=.08)
    sh.cap((.1, .2, 0), (.42, -.6, 0), .3, .4, k=.12)
    sh.cut.box((.4, -1.25, 0), (1.5, .5, 1), .03, (0, 0, 18), k=.05)
    b.add(sh, coat, [(oval((-.72, -.38, 0), (.3, .26, .4), (0, 0, 40)), muzzle)])
    q = type("H", (), dict(h=Frame()))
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
    sh.ell((0, .22, 0), (.36, .33, .3)).cap((-.18, .12, 0), (-.72, -.04, 0), .22, .12, k=.12)
    sh.cap((.1, .05, 0), (.4, -.45, 0), .34, .42, k=.12)
    fur(sh, [(.36, .28, .1, -8), (.52, .06, .12, -22), (.64, -.2, .14, -36), (.62, -.46, .12, -56), (.4, -.62, .15, -78), (.14, -.56, .16, -100), (-.06, -.3, .14, -118)],
        .32, .2, k=.1)
    b.add(sh, grey, [(oval((-.5, -.12, 0), (.42, .13, .4), (0, 0, 14)), pale), (oval((.06, -.34, 0), (.3, .4, .3), (0, 0, 25)), pale)])
    q = type("H", (), dict(h=Frame()))
    _long_ears(b, q, grey, dark, (.06, .4, .16), .42, (.1, 1, .16), .13)
    b.ball((-.83, .0, 0), (.08, .07, .08), "dark")
    b.eye(sh, (-.2, .3, .24), .075, style="msn")
    b.tube([sh.snap(p)[0] for p in ((-.74, -.1, .08), (-.58, -.12, .15), (-.4, -.1, .22))], .016, INK, step=.01)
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
    q = type("H", (), dict(h=Frame()))
    _long_ears(b, q, coat, dark, (.12, .4, .22), .3, (.25, 1, .5), .1)
    for s in (1, -1):
        b.tube([(-.52, -.28, .17*s), (-.6, -.24, .27*s), (-.62, -.08, .31*s), (-.56, .08, .29*s)], (.06, .06, .05, .014), "white")
    b.eye(sh, (-.22, .22, .27), .072, style="msn")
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
    sh.tube([(.3, .72, 0), (.6, .42, .06), (.68, .14, .16)], (.2, .19, .15), both=True)
    sh.cap((.2, .2, .2), (.44, .3, .42), .2, .15, both=True).cap((.44, .3, .42), (.2, .1, .52), .14, .1, both=True)
    b.add(sh, coat)
    hair = Shape("x", .04)                                         # shaggy hems on the arms, a parting on top
    for x, y, z, dx, l, r in ((.84, .3, .12, .03, .2, .07), (.74, .26, .22, .02, .2, .07), (.62, .28, .24, .0, .18, .06)):
        hair.cap((x, y, z), (x+dx, y-l, z+.03), r, .03, both=True)
    for x, x1, y1 in ((.05, .16, 1.5), (.15, .32, 1.44), (.25, .43, 1.32)):
        hair.cap((x, 1.3, .08), (x1, y1, .08), .1, .03, both=True)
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
    q = type("H", (), dict(h=h))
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
    b, sh = Creature(c, (12, 8, 0)), Shape("z", .06)
    coat, pale = tint("#8E5E3C"), tint("#E2C096")
    sh.tube([(-.4, .1, 0), (0, .06, 0), (.45, .02, 0)], (.26, .3, .22)).tube([(.45, .0, -.05), (.8, .0, -.05), (1.02, .06, -.05)], (.14, .09, .04))
    sh.cap((.4, .14, .16), (.62, .3, .2), .12, .08, both=True)
    b.add(sh, coat, [(oval((0, .3, .08), (.5, .2, .2)), pale)])
    feet = Shape("z", .03)
    feet.plate(blob((-.07, -.06), (.07, -.06), (.13, .16), (.05, .2), (-.05, .2), (-.13, .16)), .07, (.62, .32, .2), (10, 10, -14)).plate(blob((-.07, -.06), (.07, -.06), (.13, .16), (.05, .2), (-.05, .2), (-.13, .16)), .07, (.64, .32, -.14), (10, 10, -14))
    b.add(feet, tint("#5A3A2A"))
    h = Shape("x")
    f = h.f = Frame((-.58, .38, .12), (6, -8, 6))
    h.ell((0, 0, 0), (.32, .28, .26)).ell((.09, -.1, .2), (.13, .1, .1), k=.05, both=True).ell((.27, .16, 0), (.07, .07, .05), k=.03, both=True)
    h.f = Frame()
    b.add(h, coat, [(oval((0, -.13, .25), (.24, .16, .25), frame=f), pale)])
    arms = Shape("z", .04)
    arms.tube([(-.36, .2, .24), (-.12, .32, .32), (.0, .42, .2)], (.1, .085, .07)).tube([(-.3, .3, -.2), (-.1, .42, -.1), (.02, .46, .04)], (.09, .08, .07))
    b.add(arms, coat)
    shell = Shape()
    shell.plate(union(ell(.08, .5, .13, .11)), .1, (0, 0, .16), dome=.04)
    b.add(shell, tint("#F2A890"))
    h.f = f
    b.eye(h, (.12, .05, .24), .052, style="msn")
    b.ball(h.snap((0, -.03, .32))[0], (.06, .042, .04), "dark")
    b.tube([h.snap(p)[0] for p in ((-.1, -.13, .3), (-.05, -.16, .32), (0, -.11, .34), (.05, -.16, .32), (.1, -.13, .3))], .013, INK, step=.01)
    for s in (1, -1):
        for dy in (.03, -.05):
            b.tube([h.snap((.15*s, -.1+dy*.5, .28))[0], h.f((.42*s, -.1+dy*2, .24))], .009, "#FFF4E0", step=.008)
    sea = Shape()
    ripple = Polygon(np.r_[spline([(-1.02, -.1), (-.8, .04), (-.55, -.02), (-.3, .06), (-.05, -.01), (.2, .06), (.45, -.01), (.7, .05), (.95, -.06)]), [(.8, -.3), (.4, -.38), (-.4, -.38), (-.85, -.3)]]).buffer(-.04).buffer(.08).buffer(-.04)
    sea.plate(ripple, .3, (0, -.02, .38), bevel=.1)
    b.add(sea, "water", [(either(drawn(stroke(spline([(-.8, -.16), (-.6, -.12), (-.4, -.18), (-.2, -.14)]), .03)), drawn(stroke(spline([(.3, -.16), (.5, -.12), (.7, -.18), (.9, -.14)]), .03))), "white")])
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
    q = type("H", (), dict(h=h))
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


def _bird_legs(b, x, y, z=.12, mat=LEG, r=.035, toes=.17, dx=(0, .12), lean=0):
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


def _feathers(b, tips, root, mat, width=.1, depth=.05, z=0.0, tilt=0.0, marks=(), f=None, both_=False, step=.016):
    """Fan of long feathers from one point to each tip, overlapping."""
    s = Shape("z", .012)
    if f:
        s.f = f
    for i, t in enumerate(tips):
        p, q = np.array(root[i] if np.ndim(root) == 2 else root, float), np.array(t, float)
        d = q - p
        l, ang = np.linalg.norm(d), math.degrees(math.atan2(d[1], d[0]))
        g = blob((0, width*.35), (l*.45, width*.5), (l*.85, width*.42), (l, 0), (l*.85, -width*.42), (l*.45, -width*.5), (0, -width*.35))
        s.plate(affinity.translate(affinity.rotate(g, ang, origin=(0, 0)), *p), depth, (0, 0, z + tilt*i), both=both_)
    b.add(s, mat, marks, step)
    return s


def _wing_fold(b, sh, at, size, mat, rot=0, z=.2, rows=((0, None),), tip=1.0):
    """Folded wing lying on a side view body: teardrop pointing back and down."""
    w, h = size
    g = blob((-.5*w, .12*h), (-.2*w, .5*h), (.2*w, .32*h), (.62*w*tip, -.12*h), (.2*w, -.42*h), (-.28*w, -.36*h))
    for s in (1, -1):
        s_ = Shape()
        s_.plate(affinity.rotate(g, rot, origin=(0, 0)), .1, (*at, s*z), (0, 6*s, 0), dome=.05*s)
        b.add(s_, mat, [(both(drawn(affinity.translate(affinity.rotate(g.intersection(rbox(x*w, -h, 2*w, h, .001)), rot, origin=(0, 0)), *at))), m) for x, m in rows if m])


def _round_bird_face(c, coat, marks, beak, beak_r, eye=(.0, .0), look=26):
    """Big round head in near profile, facing left."""
    b, sh = Creature(c, (4, look, 0)), Shape("z")
    sh.ell((.1, 0, 0), (.72, .72, .66)).ell((.2, -.2, 0), (.7, .58, .62), k=.15)
    b.add(sh, coat, marks)
    return b, sh


@emoji("🐤")
def chick_face(c):
    b, sh = _round_bird_face(c, "yellow", [], None, None)
    _beak(b, Frame(), (-.56, -.08, 0), (-1.0, -.2, 0), .24, BEAK, .04, tint("#D9701A"))
    b.eye(sh, (-.3, .16, .55), .125, style="msn")
    b.add(Shape(k=.04).tube([(.1, .66, 0), (.14, .84, 0), (.28, .92, 0)], (.07, .06, .02)).tube([(.08, .66, 0), (.02, .84, 0), (-.08, .94, 0)], (.07, .06, .02)), "yellow")
    b.done()


@emoji("🐦")
def bird_face(c):
    b, sh = _round_bird_face(c, tint("#6FA8D8"), [(both(oval((-.42, -.26, .2), (.42, .42, .7)), below(-.0)), tint("#F7D9B8"))], None, None)
    _beak(b, Frame(), (-.56, -.04, 0), (-1.02, -.14, 0), .19, tint("#5E6484"), .04, tint("#454A66"))
    b.eye(sh, (-.3, .18, .55), .13, style="msn")
    b.add(Shape(k=.04).tube([(.1, .64, 0), (.22, .86, 0), (.44, .9, 0)], (.12, .08, .02)), tint("#6FA8D8"))
    b.done()


@emoji("🐧")
def penguin(c):
    ink = tint("#383A4A")
    face = lambda P: np.maximum(oval((-.3, -.14, .42), (.42, .52, .5))(P), -9)
    b, sh = _round_bird_face(c, ink, [(either(oval((-.34, -.12, .4), (.4, .56, .46)), oval((-.34, -.12, -.4), (.4, .56, .46))), "white"), (oval((.36, .05, .6), (.14, .3, .3)), "gold")], None, None)
    _beak(b, Frame(), (-.56, -.02, 0), (-1.06, -.2, 0), .18, tint("#4A4A5E"), .05, BEAK)
    b.eye(sh, (-.32, .14, .54), .12, style="msn")
    b.done()


@emoji("🐔")
def chicken_face(c):
    b, sh = _round_bird_face(c, "white", [(either(oval((-.36, .08, .5), (.27, .3, .3)), oval((-.36, .08, -.5), (.27, .3, .3))), "red")], None, None)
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
    _wing_fold(b, sh, (.12, .62), (.62, .42), tint("#DDE2F2"), -4, .25)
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
    _wing_fold(b, sh, (.06, .48), (.56, .42), dark, -6, .36)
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
                     (lambda P: np.maximum(.775-(P[..., 1]+.25*P[..., 0]), P[..., 0]-0), green), (oval((.72, .72, 0), (.2, .14, .3)), tint("#4A3A38"))])
    _wing_fold(b, sh, (.2, .56), (.74, .4), tint("#B79C86"), 6, .27, ((.12, blue), (.3, tint("#6E4A3A"))))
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
    _wing_fold(b, sh, (.2, .56), (.76, .42), tint("#DDE3F4"), 6, .28, ((.2, tint("#B9C3DE")),))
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
    _wing_fold(b, sh, (.2, .9), (.58, .34), deep, -8, .19, ((.36, tint("#4A2A3A")),))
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
    _wing_fold(b, sh, (.2, .56), (.74, .42), tint("#46A03A"), -46, .27, ((.06, yel), (.22, red), (.38, blue)), 1.1)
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
    pale = tint("#DCE8FA")
    rows = [([(.52, 1.0), (.6, .72), (.58, .44), (.5, .18), (.38, -.06), (.24, -.28), (.08, -.48), (-.1, -.64)], [(-.1, .56), (-.18, .44), (-.24, .3), (-.3, .16), (-.34, .02), (-.36, -.12), (-.38, -.26), (-.4, -.38)], .27, 0, "white"),
            ([(.36, .84), (.36, .6), (.28, .36), (.16, .14), (.02, -.06), (-.12, -.24)], [(-.14, .5), (-.2, .38), (-.26, .24), (-.32, .1), (-.36, -.04), (-.38, -.18)], .24, .1, pale),
            ([(.18, .7), (.14, .48), (.04, .28), (-.08, .1)], [(-.2, .44), (-.26, .32), (-.32, .18), (-.36, .04)], .22, .2, "white")]
    for tips, roots, w, z, m in rows:
        for i, (t, r) in enumerate(zip(tips, roots)):
            _feathers(b, [(*t, 0)], (*r, 0), m, w, .09, z - .018*i)
    s = Shape(k=.05)
    s.tube([(-.42, -.46, .16), (-.44, -.1, .2), (-.34, .3, .24), (-.08, .62, .22), (.24, .84, .16), (.5, .98, .1)], (.09, .13, .14, .13, .1, .06))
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
    _wing_fold(b, sh, (.14, .56), (.72, .36), wing_, 4, .25)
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

    def flames(tips, root, mats, w, z):
        for (m, k, dz) in mats:
            s = Shape("z", .02)
            for i, t in enumerate(tips):
                p, q = np.array((*root, z+dz+i*.008)), np.array((*t, z+dz+i*.008))
                d = q-p
                n = np.array((-d[1], d[0], 0))*.14*(-1)**i
                s.tube([p, p+d*.4*k+n, p+d*.75*k-n*.7, p+d*k+n*.5], (w*.7*k, w*k, w*.62*k, .012), wide=.4)
            b.add(s, m)
    three = ((red, 1, 0), (orange, .8, .07), (sun, .58, .13))
    flames([(-.16, 1.18), (.08, 1.16), (.3, 1.04)], (-.1, .16), ((red, 1, 0), (orange, .78, .07)), .15, -.24)
    b.add(sh, red, [(oval((-.2, .02, .0), (.2, .2, .3), (0, 0, -34)), orange)])
    flames([(.72, -.34), (.7, -.62), (.5, -.84), (.24, -.92)], (.16, -.12), three, .14, -.04)
    flames([(.4, 1.12), (.7, 1.0), (.92, .76), (.94, .46), (.74, .22)], (-.12, .08), three, .17, .2)
    crest = Shape("z", .02)
    crest.f = h
    for dx, dy in ((.1, .3), (.24, .22), (.3, .08)):
        crest.tube([(.02, .08, 0), (dx*.55, dy*.75, 0), (dx, dy, 0)], (.05, .045, .01))
    b.add(crest, sun)
    _beak(b, h, (-.1, .0, 0), (-.3, -.03, 0), .06, "gold", .07)
    sh.f = h
    b.eye(sh, (-.075, .045, .11), .034)
    b.done()
