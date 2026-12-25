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
    q.mane(b, dark, (.05, .085, .09, .05), tufts=[((-.02, .18, 0), (-.16, .1, .06))])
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
        t = np.linspace(-.9, 5.0, 22)
        r = np.linspace(.2, .1, 22)
        q.on_head(b, [(.1 + r_*math.sin(k), .02 + r_*math.cos(k), .16 + .05*(k+.9)) for k, r_ in zip(t, r)], np.linspace(.085, .03, 22), tint("#D9A860"))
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
    sh.cap((.3, -.1, .05), (.84, -.2, -.05), .32, .05, k=.12, both=True)
    sh.cap((0, -.2, .2), (0, -.66, .42), .4, .15, k=.15)
    inner = point_ears(sh, (.76, .92), (.16, .5), (.72, .1), inset=.1, depth=.24)
    cheeks = union(poly((0, -.24), (.24, -.1), (.52, -.04), (1.2, -.12), (1.2, -1.2), (0, -1.2), r=.0), poly((0, -.24), (-.24, -.1), (-.52, -.04), (-1.2, -.12), (-1.2, -1.2), (0, -1.2)))
    b.add(sh, tint("#F5832A"), [(inner, tint("#FFD9B0")), (drawn(cheeks), cream), (both(above(.72), below(-.0, 2)), ink), (above(.76), ink)])
    _nose(b, sh, -.5, (.11, .085, .08))
    b.done(fit=False, y=-.02)
    face_eyes(c, .3, .12, .74)
    mouth(c, 0, -.63, .09, .07, .036)


@emoji("🦁")
def lion(c):
    b = _front(c)
    m = Shape("x", .06)
    m.ell((0, 0, -.25), (.76, .76, .3))
    spikes(m, (0, 0), (.62, .62), 17, .22, .19, 90, 450, -.18, .05, jitter=.5, tip=.05)
    spikes(m, (0, .02), (.52, .52), 13, .16, .17, 100, 460, .0, .05, jitter=.5, seed=4, tip=.05)
    b.add(m, tint("#C9581C"))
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
    marks = [stroke([(-.26, .52), (.26, .52)], .1, .9), stroke([(-.2, .37), (.2, .37)], .085, .9), stroke([(0, .72), (0, .3)], .085, .8)]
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
