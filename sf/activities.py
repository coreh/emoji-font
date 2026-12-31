"""People doing sports, exercise and errands. Every figure is posed facing left, by where its hands and feet are (`stance` finds elbows
and knees), and `act` turns it round where the symbol faces right. Lengths are for a figure 1.85 tall whose soles stand at y = GROUND."""
from emojikit import sculpt
from emojikit.figure import (DENIM, SHOE, head, person, place, pose, rotation, solid, unit)  # noqa: F401
from emoji.figures import *                                                                        # noqa: F401,F403
from emoji.figures import RUN, SKIRT, STAND, WALK, board, horse, water, wheel
from emoji.activities import strings
from emojikit.gear import *                                                                        # noqa: F401,F403
from emojikit.gear import T
from emojikit.palette import glass
from emojikit.props import Model
from . import symbol
from .kit import *                                                                                 # noqa: F401,F403
from .kit import paint

GROUND, ANKLE = -.88, -.77
UPPER, FORE, THIGH, SHIN = .245, .245, .335, .35
WOOD_ = T("#C98B4E")
GRASS = T("#7DB548")
ICE = T("#CFE6F8")
SNOW = "white"
MAT = T("#5AA7D8")


# ---------------------------------------------------------------- framing

def fitted(draw, size=1.86, most=1.3, flip=False, x=0.0, y=0.0):
    """Centre a drawing and scale it to fill the frame, inside whatever c.at it is drawn in; flip turns it round."""
    def fn(c):
        import bpy
        old = set(c.col.objects)
        keep = c.depth
        draw(c)
        c.depth = keep
        bpy.context.view_layer.update()
        new = [o for o in c.col.objects if o not in old]
        lo, hi = np.full(2, 9.0), np.full(2, -9.0)
        for ob in new:
            if ob.type == "MESH":
                v = np.empty(len(ob.data.vertices)*3, np.float32)
                ob.data.vertices.foreach_get("co", v)
                v = v.reshape(-1, 3)
            elif ob.type == "CURVE":
                v = np.array(ob.bound_box)
            else:
                continue
            M = np.array(ob.matrix_world)
            v = (v@M[:3, :3].T + M[:3, 3])[:, :2]
            lo, hi = np.minimum(lo, v.min(0)), np.maximum(hi, v.max(0))
        k = c._scale
        z = min(size*k/(hi-lo).max(), most)
        mid = (lo+hi)/2
        root = bpy.data.objects.new("group", None)
        for ob in new:
            if ob.parent is None:
                ob.parent = root
        c.col.objects.link(root)
        sx = -z if flip else z
        root.scale = (sx, z, z)
        root.location = (c.m[4] + x*k - mid[0]*sx, c.m[5] + y*k - mid[1]*z, c.depth*(1-z))
    return fn


def act(*names, flip=True, **kw):
    """Register a drawing whose people face left; by default the picture is then turned to face right."""
    def deco(draw):
        symbol(*names)(fitted(draw, flip=flip, **kw))
        return draw
    return deco


# ---------------------------------------------------------------- posing

def bend(root, target, pole, a, b):
    """Middle and end of a two-bone limb that reaches for target and bends towards pole."""
    root, target = np.array(root, float), np.array(target, float)
    d = target-root
    L = max(np.linalg.norm(d), 1e-6)
    u = d/L
    L = min(L, .995*(a+b))
    L = max(L, abs(a-b)+.03)
    q = (a*a-b*b+L*L)/(2*L)
    h = np.sqrt(max(a*a-q*q, 0))
    p = np.array(pole, float)
    p = p-u*(p@u)
    return root+u*q+unit(p)*h, root+u*L


def stance(pelvis, neck, face=-80, hl=None, hr=None, fl=None, fr=None, el=None, er=None, kl=None, kr=None, s=1.0, wide=1.0, **kw):
    """A pose from the wrists hl, hr and the ankles fl, fr (2D or 3D). el .. kr: which way elbows and knees point."""
    p3 = lambda q, z=0.0: np.array([*q, z] if len(q) == 2 else q, float)
    P, N = p3(pelvis), p3(neck, 0)
    up = unit(N-P)
    fwd = np.array([np.sin(np.radians(face)), 0, np.cos(np.radians(face))])
    side = unit(np.cross(up, fwd))
    fwd = np.cross(side, up)
    J = {}
    for k, sg, h, f, e, n in (("L", 1, hl, fl, el, kl), ("R", -1, hr, fr, er, kr)):
        sh = N + side*sg*.155*s*wide - up*.075*s
        hip = P + side*sg*.085*s*wide
        if h is not None:
            J["arm"+k] = list(bend(sh, p3(h, sh[2]), p3(e) if e is not None else -fwd*.7-up, UPPER*s, FORE*s))
        if f is not None:
            J["leg"+k] = list(bend(hip, p3(f, hip[2]), p3(n) if n is not None else fwd+up*.3, THIGH*s, SHIN*s))
    kw.setdefault("look", (max(min(face, 62), -62), 0, 0))
    return pose(pelvis, neck, face, s=s, wide=wide, **J, **kw)


def grip_of(J, k):
    """Middle of a closed hand."""
    j = dict(J)
    _, e, w = (np.array(q) for q in j["arm"+k])
    return w + unit(w-e)*.075*j["s"]


FIST = dict(handL="fist", handR="fist")
POPS = dict(sleeve=.7, shoes="red", sole="white")


def shaft(m, a, b, r, mat):
    m.tube([tuple(a), tuple(b)], r, mat)


def along(p, d, t):
    return np.array(p, float) + unit((*d, 0) if len(d) == 2 else d)*t


def racket(m, p, d, frame="red", L=.62, w=.19, h=.24, neck=.1, turn=0.0, solid_=None, grip="dark", r=.03):
    """A racket held at p, pointing along d. solid_: colour of a bat without strings."""
    d = unit((*d, 0) if len(d) == 2 else d)
    a = np.degrees(np.arctan2(d[1], d[0]))-90
    shaft(m, along(p, d, -.12), along(p, d, .1), .038, grip)
    c0 = along(p, d, L-h)
    if solid_:
        g = affinity.rotate(rbox(-w, -h, w, h, .1 if solid_ != "round" else w), a, origin=(0, 0))
        m.slab(g, .07, frame, loc=tuple(c0), bevel=.025)
    else:
        shaft(m, along(p, d, .08), along(p, d, L-2*h+.02), .026, frame)
        g = ell(0, 0, w, h)
        g = affinity.rotate(g, a, origin=(0, 0))
        b = Model(m.c, *(c0*1), (0, 0, 0), 1)
        net = affinity.rotate(union(*[rbox(q-.007, -h, q+.007, h, .001) for q in np.arange(-w+.06, w, .075)], *[rbox(-w, q-.007, w, q+.007, .001) for q in np.arange(-h+.06, h, .075)]), a, origin=(0, 0))
        b.slab(net.intersection(g), .015, "white", bevel=.004)
        b.tube([(x, y, 0) for x, y in list(g.exterior.coords)[:-1]], r, frame, True)
    return c0


def floor(c, x0=-.9, x1=.9, y=GROUND, h=.08, d=.5, mat=GRASS):
    Model(c, 0, y-h/2, 0, (14, 0, 0)).box((x0+x1)/2, 0, 0, x1-x0, h, d, mat, .03)


def bar(m, x0, y0, x1, y1, r, mat, z=0):
    m.tube([(x0, y0, z), (x1, y1, z)], r, mat)


def ball(c, x, y, r, mat, z=.1):
    Model(c).ball(x, y, z, r, mat)


# ---------------------------------------------------------------- standing about

OPEN = stance((0, -.12), (0, .3), 0, (.7, .28), (-.7, .28), (.2, -.85), (-.2, -.85), el=(0, -1), er=(0, -1), kl=(1, 0, 1), kr=(-1, 0, 1),
              toeL=(.35, -.2, 1), toeR=(-.35, -.2, 1), palmL=(0, 1, 0), palmR=(0, 1, 0))


@act("figure", flip=False)
def figure(c):
    person(c, OPEN)


@act("figure.2", flip=False)
def figure_2(c):
    for x, who, hair, z in ((-.68, "person", None, .12), (.68, "man", "hair", 0)):
        c.depth += z
        with c.at(x, 0):
            person(c, OPEN, who=who, hair=hair)
        c.depth -= z


@act("figure.arms.open", flip=False)
def arms_open(c):
    person(c, stance((0, -.12), (0, .3), 0, (.44, -.14), (-.44, -.14), (.2, -.85), (-.2, -.85), el=(1, 0), er=(-1, 0), kl=(1, 0, 1), kr=(-1, 0, 1),
                     toeL=(.35, -.2, 1), toeR=(-.35, -.2, 1), palmL=(0, 0, 1), palmR=(0, 0, 1)))


def child_pose(x=0.0, hl=(.6, -.1), hr=(-.6, -.1)):
    return stance((x, -.3), (x, .02), 0, (x+hl[0], hl[1]), (x+hr[0], hr[1]), (x+.16, -.95), (x-.16, -.95), el=(0, -1), er=(0, -1), kl=(1, 0, 1), kr=(-1, 0, 1),
                  s=.86, head=(x, .38), toeL=(.3, -.2, 1), toeR=(-.3, -.2, 1), palmL=(0, 1, 0), palmR=(0, 1, 0))


CHILD = dict(top="red", sleeve=.7, legs="blue", leg=.7, shoes="sun")


# The adult and the child are a pair, told apart at 24 px by height and by the head: both stand on the same ground, so the child does not fill the frame.
FLOOR = -.93


def grown_up(c, style="tousled", hair="hair"):
    J = stance((0, -.09), (0, .29), 0, (.4, -.15), (-.4, -.15), (.16, -.86), (-.16, -.86), el=(1, 0), er=(-1, 0), kl=(0, 0, 1), kr=(0, 0, 1), s=1.12, wide=1.12,
               head=(0, .68), toeL=(.3, -.2, 1), toeR=(-.3, -.2, 1), palmL=(0, 0, 1), palmR=(0, 0, 1))
    person(c, J, wear=dict(top=T("#2E9C94"), sleeve=.75), style=style, hair=hair, skull=1.0)


def little_one(c, style="tousled", hair="blond"):
    J = stance((0, -.42), (0, -.13), 0, (.37, -.4), (-.37, -.4), (.13, -.93), (-.13, -.93), el=(1, 0), er=(-1, 0), kl=(0, 0, 1), kr=(0, 0, 1), s=.84, wide=1.15,
               head=(0, .38), toeL=(.3, -.2, 1), toeR=(-.3, -.2, 1), palmL=(0, 0, 1), palmR=(0, 0, 1))
    person(c, J, wear=CHILD, style=style, hair=hair, skull=1.6, freckled=True)


symbol("figure.stand")(fitted(grown_up, 1.86))
symbol("figure.child")(beside := fitted(little_one, 1.42, y=FLOOR+.71))
beside.alone = fitted(little_one)                          # in a circle there is no adult to compare with


@act("figure.and.child.holdinghands", flip=False)
def with_child(c):
    J = stance((-.3, -.12), (-.3, .3), 0, (.0, -.14), (-.62, -.12), (-.17, -.85), (-.43, -.85), el=(1, -.2), er=(-1, 0), kl=(1, 0, 1), kr=(-1, 0, 1),
               toeL=(.2, -.2, 1), toeR=(-.2, -.2, 1), handL="none")
    person(c, J, who="woman")
    with c.at(.42, -.22, .68):
        person(c, child_pose(0, (.4, -.4), (-.6, .3)), wear=CHILD, style="short", hair="hair")


def pair(c, turn):
    for x, who, hair in ((-.41, "person", None), (.41, "man", "hair")):
        J = stance((x, -.12), (x, .3), turn, (x+(.36 if x < 0 else .24), -.16, .1), (x-(.36 if x > 0 else .24), -.16, .1), (x+.12, -.84), (x-.12, -.84), el=(1, 0), er=(-1, 0),
                   toeL=(turn/60+.1, -.2, 1), toeR=(turn/60-.1, -.2, 1), look=(turn*1.6, 0, 0))
        person(c, J, who=who, hair=hair)


symbol("figure.2.left.holdinghands")(fitted(lambda c: pair(c, -26)))
symbol("figure.2.right.holdinghands")(fitted(lambda c: pair(c, 26)))


@act("figure.wave", flip=False)
def wave(c):
    person(c, stance((0, -.12), (0, .3), 0, (.27, -.2), (-.56, .66, .06), (.11, -.85), (-.11, -.85), el=(1, 0), er=(-1, -.6), kl=(.2, 0, 1), kr=(-.2, 0, 1),
                     toeL=(.15, -.2, 1), toeR=(-.15, -.2, 1), palmR=(1, 0, 0)), who="man", hair="blond")
    m = Model(c)
    for r in (.2, .32):
        m.tube([(x, y, .1) for x, y in arc(-.56, .7, r, r, 105, 175)], .026, "blue")


def two_apart(c, middle, left="woman", dx=.52):
    for x, who, hair in ((-dx, left, None), (dx, "man", "hair")):
        with c.at(x, 0):
            person(c, STAND, "skin0", who, SKIRT if who == "woman" else None, hair=hair)
    middle(Model(c))


symbol("figure.stand.dress.line.vertical.figure", "figure.dress.line.vertical.figure")(fitted(lambda c: two_apart(c, lambda m: m.box(0, .02, 0, .1, 1.8, .1, "blue", .04))))
symbol("figure.stand.line.dotted.figure.stand")(fitted(lambda c: two_apart(c, lambda m: [m.ball(x, .1, 0, .07, "blue") for x in (-.21, 0, .21)], "person", .66)))


# ---------------------------------------------------------------- walking, stairs, machines

def walker(c, x=0.0, who="person", hair=None, wear=None, **kw):
    with c.at(x, 0):
        person(c, WALK, "skin0", who, wear, hair, **kw)


@act("figure.walk.arrival", flip=False)
def arrival(c):
    Model(c).box(-.78, .02, 0, .14, 1.82, .2, "blue", .05)
    walker(c, .2)


@act("figure.walk.departure")
def departure(c):
    Model(c).box(.78, .02, 0, .14, 1.82, .2, "blue", .05)
    walker(c, -.2)


def speed(m, spots, r=.035, mat="blue"):
    for x, y, L in spots:
        bar(m, x, y, x+L, y, r, mat)


@act("figure.walk.motion")
def in_motion(c):
    walker(c, -.24)
    speed(Model(c), ((.3, .56, .3), (.36, .2, .4), (.34, -.14, .3), (.44, -.5, .34)))


@act("figure.walk.suitcase.rolling")
def with_suitcase(c):
    J = stance((-.18, -.12), (-.2, .3), -80, (.18, -.1, .24), (-.42, -.1), (-.42, ANKLE), (.12, -.68), er=(1, -1), toeR=(-.75, -.65), toeL=(-1, .05), look=(-62, 0, 0), handL="fist")
    person(c, J)
    g = grip_of(J, "L")
    m = Gear(c, *g, (0, 0, 24), 1)
    for z in (-.07, .07):
        m.rod((0, 0, z), (0, -.34, z), .022, "steel")
    m.rod((0, 0, -.1), (0, 0, .1), .035, "dark")
    m.box(0, -.56, 0, .28, .52, .4, "red", .07)
    for y in (-.44, -.56, -.68):
        m.box(0, y, 0, .29, .03, .41, T("#C43A2C"), .01)
    for z in (-.13, .13):
        m.ball(.08, -.86, z, (.06, .06, .04), "dark")


def treadmill(c):
    m = Gear(c)
    m.box(.06, -.86, 0, 1.36, .13, .56, T("#5A6484"), .05)
    m.box(.1, -.785, 0, 1.16, .03, .42, "dark", .01)
    for z in (-.22, .22):
        m.rod((-.56, -.82, z), (-.7, .1, z), .035, "steel")
        m.tube([(-.7, .1, z), (-.36, .08, z)], .032, "dark")
    m.box(-.74, .14, 0, .1, .26, .5, "blue", .04, (0, 0, -20))


@act("figure.walk.treadmill")
def walk_treadmill(c):
    treadmill(c)
    with c.at(.08, .13):
        person(c, WALK)


@act("figure.run.treadmill")
def run_treadmill(c):
    treadmill(c)
    with c.at(.16, .1, .98):
        person(c, RUN, "skin0", "person", dict(leg=.62, shoes="red", sole="white"))


def steps(c, n=4, mat="lavender", x0=-.9, w=.34, h=.2, base=-1.0, d=.5):
    m = Gear(c)
    for i in range(n):
        m.box(x0+w*(i+.5), base+h*(n-i)/2, 0, w+.01, h*(n-i), d, mat, .025)


@act("figure.stairs")
def stairs(c):
    steps(c, 4, x0=-.72, w=.32, h=.19, base=-1.08)
    person(c, stance((.12, .06), (.02, .47), -80, (.24, .16, .2), (-.3, .18), (-.22, -.36, .1), (.32, -.63, -.1), toeR=(-.8, -.5), **FIST), wear=POPS)


@act("figure.stair.stepper")
def stepper(c):
    J = stance((.2, .02), (.1, .43), -80, (-.3, .14, .2), (-.3, .14, -.2), (-.06, -.4, .12), (.24, -.62, -.12), toeR=(-1, 0), **FIST)
    m = Gear(c)
    m.box(.02, -.96, 0, 1.1, .12, .56, T("#5A6484"), .05)
    m.rod((-.42, -.9, 0), (-.5, .3, 0), .06, "steel")
    m.box(-.54, .42, 0, .1, .28, .36, "blue", .04, (0, 0, -16))
    for y, z in ((-.52, .13), (-.74, -.13)):
        m.box(.02, y, z, .56, .07, .2, "red", .025)
        bar(m, .3, y, .5, -.9, .035, "steel", z)
    m.tube([(-.48, .1, .0), (-.4, .15, .2), (-.24, .15, .2)], .035, "dark")
    m.tube([(-.48, .1, .0), (-.4, .15, -.2), (-.24, .15, -.2)], .035, "dark")
    person(c, J, wear=POPS)


@act("figure.step.training")
def step_training(c):
    m = Gear(c)
    m.box(-.2, -.84, 0, .82, .12, .56, "purple", .04)
    m.box(-.2, -.95, 0, .66, .12, .46, "dark", .03)
    person(c, stance((.04, .0), (-.02, .42), -80, (-.28, .4), (.2, .1, .22), (-.24, -.3, .1), (.02, -.68, -.1), el=(1, -.4), er=(0, -1), toeL=(-1, -.3), **FIST), wear=POPS)


@act("figure.elliptical")
def elliptical(c):
    J = stance((.14, -.04), (.08, .38), -80, (-.3, .32, .2), (-.14, .1, -.2), (-.12, -.62, .12), (.34, -.66, -.12), toeR=(-1, -.15), **FIST)
    m = Gear(c)
    m.box(.04, -.95, 0, 1.3, .1, .5, T("#5A6484"), .04)
    wheel(m, .54, -.68, 0, .26, .05, 0, rim="blue")
    m.rod((-.5, -.92, 0), (-.5, .1, 0), .05, "steel")
    m.box(-.52, .2, 0, .1, .24, .34, "blue", .04, (0, 0, -16))
    a, b = grip_of(J, "L"), grip_of(J, "R")
    for g, q, z in ((a, (-.6, -.7), .2), (b, (-.4, -.7), -.2)):
        m.tube([(g[0]-.05, g[1]+.16, z), (g[0], g[1], z), (-.46, -.3, z), (q[0], q[1], z)], .034, "red")
    for q, f, z in (((-.6, -.7), (.5, -.86), .15), ((-.4, -.7), (.56, -.52), -.15)):
        bar(m, *q, *f, .035, "steel", z)
    for x, y, z in ((-.18, -.745, .14), (.28, -.785, -.14)):
        m.box(x, y, z, .4, .05, .2, "dark", .02)
    person(c, J, wear=POPS)


@act("figure.indoor.cycle")
def indoor_cycle(c):
    J = stance((.26, .12), (-.02, .44), -76, (-.36, .22, .16), (-.36, .22, -.16), (.1, -.62, .15), (-.1, -.42, -.15), look=(-62, 0, 0), spine=(.16, .3), s=.95, **FIST)
    m = Gear(c)
    for x in (-.52, .5):
        m.box(x, -.95, 0, .12, .1, .6, "dark", .03)
    bar(m, -.5, -.92, .48, -.92, .05, "blue")
    wheel(m, -.4, -.55, 0, .33, .07, 0, tire="steel", rim="blue")
    bar(m, -.4, -.55, .06, -.5, .05, "blue"); bar(m, .06, -.5, .5, -.92, .05, "blue"); bar(m, .06, -.5, .3, -.06, .05, "blue"); bar(m, -.4, -.55, -.42, .06, .05, "blue"); bar(m, -.4, -.55, -.5, -.92, .05, "blue")
    m.ball(.32, -.03, 0, (.17, .055, .12), "dark")
    m.tube([(-.42, .06, 0), (-.44, .2, 0), (-.48, .2, .16), (-.36, .24, .16)], .035, "dark")
    m.tube([(-.42, .06, 0), (-.44, .2, 0), (-.48, .2, -.16), (-.36, .24, -.16)], .035, "dark")
    m.lathe([(.12, -.03), (.12, .03)], "steel", (.02, -.52, .08), (90, 0, 0))
    m.tube([(.02, -.52, .1), (.1, -.72, .12)], .028, "dark")
    person(c, J, wear=dict(sleeve=.6, legs="dark", leg=.8, shoes="red", sole="white"))


@act("figure.hand.cycling")
def hand_cycling(c):
    J = stance((.3, -.34), (.26, .08), -80, (-.12, .14, .2), (-.1, -.1, -.2), (-.12, -.74, .12), (-.16, -.74, -.12), **FIST)
    m = Gear(c)
    m.box(.32, -.5, 0, .5, .12, .44, "dark", .05)
    m.rod((.32, -.55, 0), (.32, -.92, 0), .06, "steel")
    m.box(-.06, -.94, 0, 1.2, .1, .46, T("#5A6484"), .04)
    m.rod((-.5, -.9, 0), (-.5, .05, 0), .06, "steel")
    a, b = grip_of(J, "L"), grip_of(J, "R")
    q = (a+b)/2
    wheel(m, q[0]-.24, q[1], 0, .27, .06, 0, tire="blue", rim="steel")
    for g, z in ((a, .2), (b, -.2)):
        bar(m, q[0]-.24, q[1], g[0], g[1], .034, "steel", z*.6)
        m.tube([(g[0], g[1], z*.6), (g[0], g[1], z*1.3)], .04, "red")
    bar(m, q[0]-.24, q[1], -.5, -.1, .06, "steel")
    person(c, J, wear=POPS)


@act("figure.indoor.rowing", "figure.rower")
def indoor_rowing(c):
    J = stance((.28, -.4), (.42, .0), -80, (-.02, -.18, .1), (-.02, -.18, -.1), (-.38, -.6, .1), (-.38, -.6, -.1), el=(1, -.8), er=(1, -.8), kl=(0, 1), kr=(0, 1), toeL=(-.5, .85), toeR=(-.5, .85), **FIST)
    m = Gear(c)
    bar(m, -.7, -.76, .8, -.76, .05, "steel")
    m.box(.72, -.86, 0, .1, .2, .5, "dark", .03)
    m.box(-.68, -.86, 0, .1, .2, .5, "dark", .03)
    m.box(.28, -.64, 0, .34, .1, .34, "dark", .04)
    wheel(m, -.72, -.44, 0, .27, .08, 0, tire="blue", rim="steel")
    m.box(-.5, -.62, 0, .06, .3, .42, "red", .02, (0, 0, -30))
    g = (grip_of(J, "L")+grip_of(J, "R"))/2
    m.tube([(g[0], g[1], -.24), (g[0], g[1], .24)], .035, "dark")
    bar(m, *g[:2], -.72, -.36, .018, "steel")
    person(c, J, wear=POPS)


@act("figure.fall", flip=False)
def fall(c):
    person(c, stance((.06, -.24), (-.2, .1), 58, (.06, .5, .2), (-.62, -.16), (.72, -.1), (.5, -.6), el=(1, .3), er=(0, 1), kl=(.2, 1), kr=(.4, 1), toeL=(.5, 1), toeR=(1, .5), look=(40, 14, 26),
                     palmL=(1, 0, 0), palmR=(0, 1, 0)), wear=dict(shoes="red", sole="white"))
    m = Model(c)
    floor(c, -.5, .9, -.86, mat="water", h=.05)
    speed(m, ((-.6, -.5, .22), (-.42, -.68, .26)))


# ---------------------------------------------------------------- wheelchair

def wheelchair(c, racing=False):
    J = stance((.16, -.2), (-.06 if racing else .1, .21 if racing else .23), -78, (.18, -.12, .34) if not racing else (-.12, -.16, .34), (-.1, -.12, -.2), (-.42, -.58, .1), (-.46, -.56, -.1), look=(-62, 0, 0), **FIST)
    m = Model(c)
    m.box(.12, -.38, 0, .56, .1, .4, "red", .04)
    m.box(.38, -.12, -.02, .08, .4, .36, "red", .03, (0, 0, -6))
    m.tube([(-.16, -.38, .2), (-.34, -.5, .2), (-.42, -.7, .2), (-.66, -.72, .2)], .035, "steel")
    wheel(m, .22, -.42, .32, .47, .055, 8, rim="steel")
    wheel(m, .22, -.42, -.3, .47, .05)
    wheel(m, -.3, -.78, .22, .13, .05, 0)
    person(c, J, wear=dict(sleeve=.7))
    return m


act("figure.roll")(wheelchair)


@act("figure.roll.runningpace")
def fast_roll(c):
    speed(wheelchair(c, True), ((.86, .3, .4), (.92, -.02, .5), (.92, -.36, .36)), .04)


# ---------------------------------------------------------------- exercise

@act("figure.barre")
def barre(c):
    m = Gear(c)
    for z in (-.32,):
        m.rod((-.95, .02, z), (.95, .02, z), .04, WOOD_)
        for x in (-.7, .7):
            m.rod((x, .02, z), (x, -.88, z), .035, "steel")
            m.lathe([(.12, -.04), (.12, .02)], "steel", (x, -.88, z))
    person(c, stance((.04, -.06), (-.06, .34), -60, (.36, .62, .05), (-.34, .06, -.26), (.7, .06, .1), (.04, -.72), el=(1, 0), kl=(0, 1), toeL=(1, .25), toeR=(-.1, -1), look=(-50, 0, 0), palmL=(-1, 0, 0)),
           wear=dict(top="pink", sleeve=0, legs="pink", leg=0, shoes="pink", skirt=("pink", (.03, -.26), .165, .3, (9, .1))), style="bun")


@act("figure.cooldown")
def cooldown(c):
    person(c, stance((.12, -.12), (-.06, .27), 0, (.06, .86, .22), (-.36, -.24, .12), (.34, -.84), (-.12, -.84), el=(1, .3), er=(-1, .2), kl=(1, 0, 1), kr=(-1, 0, 1), look=(0, 0, 24), head=(-.26, .54),
                     toeL=(.4, -.2, 1), toeR=(-.4, -.2, 1), palmL=(-1, 0, 0), palmR=(0, 0, 1)), wear=dict(sleeve=0, legs="indigo", leg=1.5, shoes="red", sole="white"), style="short")


def mat(c, x0=-.95, x1=.95, y=-.62, k=MAT):
    Gear(c, 0, y, 0, (16, 0, 0)).box((x0+x1)/2, -.03, 0, x1-x0, .06, .6, k, .025)


@act("figure.core.training")
def crunch(c):
    mat(c)
    J = pose((.14, -.42), (-.24, -.3), (.35, 1, .1), armL=[(-.12, -.02, .2), (-.42, -.02, .2)], armR=[(-.12, .0, -.2), (-.42, .0, -.2)],
             legL=[(.3, -.1, .1), (.62, -.2, .1)], legR=[(.42, -.32, -.1), (.8, -.36, -.1)], toeL=(.5, .85), toeR=(.35, 1), head=(-.5, -.12), look=(58, 20, 38))
    person(c, J, wear=dict(sleeve=0, legs="indigo", leg=.8, shoes="red", sole="white"), style="short")


@act("figure.cross.training")
def box_jump(c):
    m = Gear(c, 0, 0, 0, (0, 0, 0))
    m.box(-.06, -.86, 0, .8, .46, .6, WOOD_, .03)
    m.box(-.06, -.86, .3, .5, .16, .02, T("#8A5A2C"), .01)
    person(c, stance((.2, -.06), (.0, .32), -80, (-.42, .32, .14), (-.42, .32, -.14), (.02, -.52, .1), (-.02, -.52, -.1), **FIST), wear=POPS)


@act("figure.flexibility")
def lunge_stretch(c):
    mat(c, y=-.84, k="purple")
    person(c, stance((.1, -.42), (.06, .02), -80, (-.3, -.3, .16), (.24, -.36, -.2), (-.34, -.72, .05), (.72, -.7, -.05), kr=(0, 1), toeR=(-.7, -.7), look=(-58, 0, 0)),
           wear=dict(top="green", sleeve=0, legs="indigo", leg=1.8, shoes="red", sole="white"))


@act("figure.highintensity.intervaltraining")
def high_knees(c):
    person(c, stance((.0, -.02), (-.06, .4), -78, (-.34, .42, .2), (.24, .1, -.2), (-.1, -.36, .1), (.12, -.68, -.1), el=(.2, -1), er=(1, .2), kl=(-1, .6), toeL=(-1, -.3), toeR=(-.7, -.8), **FIST),
           wear=dict(top="red", sleeve=0, legs="dark", leg=.6, shoes="sun", sole="white"))
    m = Model(c, .62, .12, 0, (0, 10, 0), .52)
    m.slab(MARKS["bolt"](), .2, "gold", bevel=.06)


@act("figure.jumprope", flip=False)
def jumprope(c):
    J = stance((0, -.08), (0, .34), 0, (.38, .04, .1), (-.38, .04, .1), (.1, -.7, -.05), (-.1, -.7, -.05), el=(1, -.4), er=(-1, -.4), kl=(.3, 0, 1), kr=(-.3, 0, 1), toeL=(.15, -1, .5), toeR=(-.15, -1, .5), palmL=(0, 1, 0), palmR=(0, 1, 0), **FIST)
    m = Model(c)
    m.tube([(x, y, z) for x, y, z in np.c_[spline([(.45, .06), (.66, .3), (.56, .8), (0, 1.14), (-.56, .8), (-.66, .3), (-.45, .06)], n=12), np.full(73, -.2)]], .028, "red")
    for k in (-1, 1):
        m.tube([(k*.36, .04, .12), (k*.52, .08, .02)], .04, "blue")
    person(c, J, wear=dict(POPS, legs="indigo", leg=.7))


@act("figure.mixed.cardio", flip=False)
def star_jump(c):
    person(c, stance((0, -.06), (0, .36), 0, (.7, .56), (-.7, .56), (.42, -.7), (-.42, -.7), el=(1, 0), er=(-1, 0), kl=(1, 0, 1), kr=(-1, 0, 1), toeL=(.7, -.6, .4), toeR=(-.7, -.6, .4), palmL=(-1, 0, 0), palmR=(1, 0, 0)),
           wear=dict(top="orange", sleeve=0, legs="indigo", leg=.6, shoes="red", sole="white"))


@act("figure.pilates")
def pilates(c):
    mat(c)
    J = pose((.02, -.44), (-.42, -.46), (0, 1, .15), armL=[(-.2, -.34, .24), (.08, -.3, .26)], armR=[(-.2, -.4, -.24), (.08, -.42, -.26)],
             legL=[(-.06, -.08, .1), (-.02, .3, .08)], legR=[(.36, -.38, -.1), (.72, -.4, -.1)], toeL=(0, 1), toeR=(1, .1), head=(-.68, -.33), look=(30, 50, 50))
    person(c, J, wear=dict(top="green", sleeve=0, legs="indigo", leg=1.8, shoes=None), style="short")


@act("figure.play", flip=False)
def monkey_bars(c):
    m = Gear(c)
    m.rod((-.72, .92, 0), (.72, .92, 0), .05, "red")
    for x in (-.72, .72):
        m.rod((x, .98, 0), (x*1.05, -.95, 0), .055, "blue")
    person(c, stance((.04, -.1), (-.04, .26), 0, (.34, .82, .04), (-.36, .82, .04), (.4, -.5), (-.16, -.68), el=(1, -.2), er=(-1, -.2), kl=(1, .6), kr=(-1, 0, .6), toeL=(.8, -.3, .3), toeR=(-.3, -.8, .4), s=.92,
                     palmL=(0, 0, 1), palmR=(0, 0, 1), look=(0, 0, 8), **FIST), wear=CHILD, style="short")


@act("figure.rolling")
def foam_roller(c):
    mat(c)
    m = Gear(c)
    m.rod((-.0, -.46, -.34), (-.0, -.46, .34), .15, "orange")
    for z in (.345,):
        m.rod((0, -.46, z), (0, -.46, z+.01), .07, "dark")
    J = pose((.18, -.28), (-.3, -.02), (-.35, -1, .3), armL=[(-.36, -.3, .2), (-.58, -.5, .2)], armR=[(-.34, -.3, -.2), (-.6, -.48, -.2)],
             legL=[(.5, -.38, .1), (.84, -.5, .1)], legR=[(.48, -.3, -.1), (.8, -.42, -.1)], toeL=(.3, -1), toeR=(.3, -1), head=(-.52, .22), look=(-62, -4, 0), handL="flat", handR="flat")
    person(c, J, wear=dict(sleeve=0, legs="indigo", leg=1.5, shoes="red", sole="white"))


@act("figure.strengthtraining.functional")
def kettlebell_lunge(c):
    J = stance((.04, -.36), (.02, .08), -78, (.0, -.3, .32), (-.02, -.3, -.24), (-.3, ANKLE, .1), (.56, -.66, -.1), el=(1, -.2), er=(1, -.2), kr=(-.3, -1), toeR=(-.6, -.8), **FIST)
    person(c, J, wear=dict(top="blue", sleeve=0, legs="indigo", leg=.7, shoes="red", sole="white"), who="man")
    m = Gear(c)
    for k in "LR":
        g = grip_of(J, k)
        m.rod((g[0]-.2, g[1], g[2]), (g[0]+.2, g[1], g[2]), .03, "steel")
        for x in (-.18, .18):
            m.turned((g[0]+x-.05, g[1], g[2]), (g[0]+x+.05, g[1], g[2]), [(.11, 0), (.12, .02), (.12, .08), (.11, .1)], "dark" if k == "L" else "dark")


@act("figure.taichi")
def taichi(c):
    silk = T("#CFE0F4")
    person(c, stance((.04, -.06), (.06, .36), -40, (.58, .0, .1), (-.5, .4, .2), (-.14, -.44, .25), (.1, ANKLE), el=(1, -.3), er=(0, -1), kl=(-.8, .5, .6), kr=(0, 0, 1), toeL=(-.5, -.6, .4), toeR=(-.6, -.1, .8),
                     look=(-46, 0, 0), handL="flat", handR="flat", palmL=(0, 1, 0), palmR=(0, 1, 0)),
           wear=dict(top=silk, sleeve=1.75, legs=silk, leg=1.8, low=.16, grow=.05, shoes="dark", patches=[("belt", "blue", .066)]), hair="hairdark", style="bun")


@act("figure.yoga")
def dancer(c):
    mat(c, -.6, .8, y=-.86, k="purple")
    person(c, stance((.04, -.06), (-.24, .22), -80, (.42, .34, .1), (-.72, .3), (.5, .34, .1), (.04, ANKLE), el=(0, 1), er=(0, -1), kl=(1, -.3), kr=(-1, 0), toeL=(-.3, 1), look=(-60, 10, 0), spine=(-.06, .04),
                     palmL=(0, 1, 0), palmR=(0, 1, 0), handR="flat", handL="fist"), wear=dict(top="green", sleeve=0, legs="indigo", leg=1.7, shoes=None), style="bun")


@act("figure.water.fitness", flip=False)
def aqua(c):
    J = pose((0, -.62), (0, .0), 0, look=(0, 4, 0), s=1.2, wide=1.3, cut=-.7, armR=[(-.44, .1, .1), (-.66, .4, .1)], armL=[(.44, .1, .1), (.66, .4, .1)], **FIST)
    person(c, J, wear=dict(top="purple", sleeve=0, legs=None), hats=[("swim", "pink")], style="none")
    m = Gear(c)
    for k, q in ((-1, "R"), (1, "L")):
        g = grip_of(J, q)
        m.rod((g[0]-.16, g[1], g[2]), (g[0]+.16, g[1], g[2]), .03, "steel")
        for x in (-.17, .17):
            m.rod((g[0]+x-.05, g[1], g[2]), (g[0]+x+.05, g[1], g[2]), .13, "sun", bevel=.03)
    water(c, -.68, .92, .24, foam=((.45, 3.5, 5.0), (.7, 4.2, 5.9), (.72, 2.9, 3.8)))


@act("figure.socialdance", flip=False)
def social_dance(c):
    # partners face each other, one arm raised together
    man = stance((.4, -.12), (.4, .3), -60, (.05, .62, .34), (.02, .02, .0), (.52, -.82), (.2, -.8), el=(.3, -1), er=(0, -1), toeL=(-.6, -.2, .7), look=(-52, 0, 0), palmL=(0, 0, 1), **FIST)
    lady = stance((-.4, -.12), (-.4, .3), 60, (.0, .08, .0), (-.05, .62, .34), (-.24, -.8), (-.7, -.58), el=(0, -1), er=(-.3, -1), kr=(.6, -.6), toeR=(-.3, -1), toeL=(.6, -.2, .7), look=(52, 0, 0), **FIST)
    person(c, man, who="man", wear=dict(top="blue", sleeve=1.9, legs="indigo", shoes="dark"), hair="hair")
    person(c, lady, who="woman", wear=dict(top="red", sleeve=0, legs="red", leg=0, shoes="red", low=-.05, skirt=("red", (-.46, -.52), .17, .42, (9, .1))))


# ---------------------------------------------------------------- ball games

def football(c, x, y, r):
    from emoji.activities import ball as patterned, soccer
    patterned(c, "white", soccer, (18, -14, 6), x, y, r, .15)


SOCCER = stance((.12, -.06), (-.08, .32), -78, (.26, .1, .24), (-.4, .24), (.36, -.52, .1), (-.14, ANKLE, -.1), el=(1, 0), er=(0, -1), kl=(-1, .1), kr=(-1, 0), toeL=(-.2, -1), look=(-58, -12, 0), head=(-.18, .62), **FIST)


def soccer_player(c, kit, legs="white"):
    person(c, SOCCER, wear=dict(top=kit, sleeve=.8, legs=legs, leg=.7, shoes="dark", sole="white", socks=(kit, 1.25, 1.95)))
    football(c, -.56, -.66, .22)


act("figure.soccer")(lambda c: soccer_player(c, "red"))


@act("figure.outdoor.soccer")
def outdoor_soccer(c):
    soccer_player(c, "red")
    floor(c, -.9, .62)
    m = Model(c, 0, 0, 0)
    for x in (-.78, -.2, .24, .5):
        for k in (-1, 0, 1):
            m.tube([(x+k*.03, -.92, .3), (x+k*.075, -.8+.02*(k == 0), .3)], [.022, .006], GRASS)


@act("figure.indoor.soccer")
def indoor_soccer(c):
    m = Gear(c, 0, 0, -.5)
    m.box(-.1, -.42, 0, 1.7, .84, .08, "steel", .03)
    m.box(-.1, -.02, 0, 1.76, .1, .12, "blue", .03)
    soccer_player(c, "sun", "blue")
    floor(c, -.95, .75, mat=T("#E2AE6A"))


@act("figure.american.football", flip=False)
def quarterback(c):
    J = stance((.06, -.1), (.04, .32), -34, (.44, .5, .0), (-.5, .3, .2), (.4, ANKLE), (-.34, ANKLE), el=(1, -.4), er=(0, -1), kl=(1, 0, 1), kr=(-1, 0, 1), look=(-54, 0, 0), toeL=(.3, -.2, 1), toeR=(-1, 0, .3), wide=1.15, palmL=(-1, 0, 0))
    person(c, J, who="man", wear=dict(top="blue", sleeve=.8, grow=.05, legs="white", leg=1.5, shoes="dark", socks=("blue", 1.4, 1.95), patches=[("bib", "white", .062)]), style="none")
    headgear(c, J, "blue")
    m = Gear(c, .5, .66, .05, (0, 0, 26), .3)
    oval(m, T("#A2512A"), "white")


def oval(m, mat, stripe=None):
    p = [(math.cos(t)*.62+1e-4, math.sin(t)*1.0) for t in np.linspace(-math.pi/2, math.pi/2, 40)]
    m.lathe(p, mat, rot=(0, 0, 90), smooth=180, bevel=0)
    if stripe:
        for x in (-.6, .6):
            m.ring(x, 0, 0, .51, .05, stripe, (0, 0, 90))
        m.box(0, .3, .56, .5, .06, .08, stripe, .02, (-30, 0, 0))


def headgear(c, J, mat, bars="white"):
    """American football or ice hockey helmet: a full shell with a cage in front of the face."""
    from emojikit.figure import headspace
    M = headspace(J)
    def shell(P):
        d = ellipsoid(P, (0, .03, -.03), (.56, .57, .57))
        d = smax(d, -ellipsoid(P, (0, -.14, .56), (.44, .3, .52)), .04)
        return smax(d, -.44-P[..., 1], .04)
    solid(c, "gridiron", shell, (-.7, -.6, -.75), (.7, .75, .75), mat, .026, M)
    def cage(P):
        d = None
        for y, r in ((-.16, .56), (-.34, .52)):
            e = np.hypot(np.hypot(P[..., 0], P[..., 2])-r, P[..., 1]-y)-.032
            d = e if d is None else np.minimum(d, e)
        for x in (-.17, .17):
            z = np.sqrt(max(.55**2-x*x, 0))
            d = np.minimum(d, capsule3(P, (x, -.16, z), (x, -.34, z-.03), .032))
        return smax(d, .1-P[..., 2], .02)
    solid(c, "cage", cage, (-.65, -.5, 0), (.65, 0, .7), bars, .02, M)


@act("figure.australian.football", flip=False)
def footy(c):
    J = stance((.12, -.08), (.16, .34), -78, (.3, .02, .24), (-.3, .3), (-.44, -.02, .1), (.16, ANKLE), el=(1, .2), er=(0, -1), kl=(-.5, 1), kr=(-1, .1), toeL=(-1, .6), toeR=(-1, 0), look=(-60, 0, 0))
    person(c, J, who="man", wear=dict(top="indigo", sleeve=0, legs="white", leg=.45, shoes="dark", socks=("indigo", 1.3, 1.95), patches=[("stripe", "sun", .036)]))
    oval(Gear(c, -.76, .24, .15, (0, 0, 40), .25), "red", "white")


@act("figure.rugby")
def rugby(c):
    J = stance((.1, -.08), (-.16, .26), -78, (-.5, .12, .16), (-.5, .12, -.16), (.6, -.44, .1), (-.24, ANKLE, -.1), el=(0, -1), er=(0, -1), kl=(-.6, -1), kr=(-1, .3), toeL=(.2, -1), toeR=(-1, 0), look=(-62, 0, 0), head=(-.3, .54))
    person(c, J, who="man", wear=dict(top="green", sleeve=1.0, grow=.034, legs="white", leg=.55, shoes="dark", socks=("green", 1.3, 1.95), patches=[("belt", "white", .046)]))
    m = Model(c)
    oval(Gear(c, -.64, .16, .0, (0, 0, 24), .3), T("#EFE6D6"), None)


@act("figure.volleyball")
def volleyball(c):
    from emoji.activities import ball as patterned, volleyball as pattern
    J = stance((.06, -.08), (.1, .34), -70, (.24, .8, .1), (-.4, .5), (.42, -.5, .1), (-.02, -.72), el=(1, .2), er=(0, -1), kl=(-.6, -.4), kr=(-1, .2), toeL=(.5, -.9), toeR=(-.6, -1), look=(-50, 16, 0), head=(.06, .66), palmL=(0, 0, 1), handL="flat")
    person(c, J, who="woman", wear=dict(top="sun", sleeve=0, legs="blue", leg=.4, shoes="white", sole="blue", socks=("white", 1.5, 1.95)), style="pony")
    patterned(c, "white", pattern, (24, -34, 12), -.34, .98, .2, .1)


# ---------------------------------------------------------------- bat and racket games

@act("figure.tennis")
def tennis(c):
    J = stance((.02, -.06), (.06, .36), -60, (.42, .66, .1), (-.4, .52), (.4, -.56, .1), (-.1, -.74), el=(1, -.4), er=(0, -1), kl=(1, -.3), kr=(-1, .2), toeL=(.5, -.9), toeR=(-1, -.3), look=(-50, 14, 0), handL="fist")
    person(c, J, who="woman", wear=dict(top="white", sleeve=0, legs="white", leg=0, low=.0, shoes="white", sole="blue", skirt=("white", (.02, -.32), .17, .3, (8, .1))), hats=[("band", "blue")], style="pony")
    m = Model(c)
    racket(m, grip_of(J, "L"), (.35, 1), "red", .7, .2, .26)
    m.ball(-.5, .96, .1, .12, T("#CBE63A"))


@act("figure.badminton")
def badminton(c):
    J = stance((.06, -.1), (.1, .32), -64, (.12, .84, .14), (-.36, .44), (.44, -.4, .1), (-.1, -.68), el=(1, .2), er=(0, -1), kl=(-.5, -1), kr=(-1, .2), toeL=(.7, -.7), toeR=(-.8, -.6), look=(-48, 18, 0), handL="fist")
    person(c, J, who="man", wear=dict(top="green", sleeve=.7, legs="white", leg=.6, shoes="red", sole="white", socks=("white", 1.5, 1.95)))
    m = Model(c)
    racket(m, grip_of(J, "L"), (-.9, .6), "sun", .72, .17, .2, r=.026)
    shuttle(c, -.86, .72, 60)


def shuttle(c, x, y, rot, s=.3):
    m = Gear(c, x, y, .1, (0, 0, rot), s)
    m.lathe([(.14, -.3), (.3, .0), (.52, .5), (.44, .5), (.1, -.2)], "white", smooth=60)
    m.ring(0, .1, 0, .34, .03, "blue")
    m.ball(0, -.36, 0, .24, "red")


@act("figure.squash")
def squash(c):
    J = stance((.16, -.24), (-.02, .14), -74, (.46, .42, .2), (-.3, -.02), (.56, -.7, .1), (-.38, ANKLE), el=(1, -.2), er=(0, -1), kl=(-.2, -1), kr=(-1, .6), toeL=(-.5, -.8), look=(-60, -4, 0), head=(-.12, .44), handL="fist")
    person(c, J, who="man", wear=dict(top="white", sleeve=.7, legs="red", leg=.6, shoes="blue", sole="white", socks=("white", 1.5, 1.95)), hats=[("shades", glass("#BFE0FA", .3)), ("strap", "red")])
    m = Model(c)
    racket(m, grip_of(J, "L"), (-.5, .9), "blue", .74, .17, .22, r=.026)
    m.ball(-.72, -.2, .1, .075, "dark")
    speed(m, ((-.6, -.2, .2),), .02, "red")


@act("figure.racquetball")
def racquetball(c):
    J = stance((.2, -.2), (-.08, .14), -80, (-.46, .24, .2), (.26, .06, -.3), (.62, -.62, .1), (-.16, ANKLE), el=(0, -1), er=(1, 0), kl=(-.2, -1), kr=(-1, .6), toeL=(-.4, -.9), look=(-62, 0, 0), head=(-.24, .4), handL="fist")
    person(c, J, who="man", wear=dict(top="orange", sleeve=.7, legs="dark", leg=.6, shoes="white", sole="orange"), hats=[("goggles", "dark"), ("band", "white")])
    m = Model(c)
    p, d = grip_of(J, "L"), unit((-.2, 1, 0))
    shaft(m, p-d*.1, p+d*.12, .04, "dark")
    g = affinity.rotate(blob((0, .08), (.2, .34), (.2, .56), (0, .66), (-.2, .56), (-.2, .34)), 11, origin=(0, 0))
    b = Model(c, *p)
    net = affinity.rotate(union(*[rbox(q-.007, 0, q+.007, .7, .001) for q in (-.12, -.04, .04, .12)], *[rbox(-.2, q-.007, .2, q+.007, .001) for q in np.arange(.2, .66, .08)]), 11, origin=(0, 0))
    b.slab(net.intersection(g), .015, "white", bevel=.004)
    b.tube([(x, y, 0) for x, y in list(g.exterior.coords)[:-1]], .034, "purple", True)
    m.ball(-.84, .02, .1, .11, "blue")


@act("figure.pickleball")
def pickleball(c):
    J = stance((.1, -.1), (-.02, .3), -76, (-.42, .34, .2), (.28, .06, -.3), (.42, -.64, .1), (-.16, ANKLE), el=(0, -1), er=(1, 0), kl=(-.4, -1), kr=(-1, .3), toeL=(-.3, -1), look=(-60, 0, 0), handL="fist")
    person(c, J, wear=dict(top="blue", sleeve=.7, legs="white", leg=.6, shoes="red", sole="white"), hats=[("cap", "white")], style="short")
    m = Model(c)
    racket(m, grip_of(J, "L"), (-.1, 1), "red", .54, .17, .22, solid_=True)
    m.ball(-.84, .3, .1, .13, "sun")
    for x, y in ((-.05, .04), (.05, .05), (.0, -.05), (-.08, -.04), (.08, -.04)):
        m.ball(-.84+x, .3+y, .21-.02*(abs(x) > .06), (.022, .022, .02), T("#C98A12"))


@act("figure.table.tennis")
def table_tennis(c):
    J = stance((.28, -.1), (.16, .3), -78, (-.16, .28, .2), (.42, .1, -.3), (.56, -.68, .1), (.16, ANKLE), el=(0, -1), er=(1, 0), kl=(-.4, -1), kr=(-1, .3), toeL=(-.3, -1), look=(-60, -8, 0), handL="fist")
    m = Gear(c)
    for x in (-.96, -.3):
        for z in (-.2, .2):
            m.rod((x, -.24, z), (x, -.88, z), .035, "steel")
    t = Gear(c, -.62, -.2, 0, (17, 0, 0))
    t.box(0, 0, 0, .96, .07, .72, T("#3F7FCB"), .02)
    t.box(0, .037, 0, .96, .006, .04, "white", .002)
    t.box(-.02, .1, 0, .03, .16, .76, "white", .008)
    person(c, J, who="man", wear=dict(top="green", sleeve=.7, legs="dark", leg=.55, shoes="white", sole="green"))
    m = Model(c)
    racket(m, grip_of(J, "L"), (-.5, 1), "red", .4, .16, .17, solid_="round", grip="crust")
    m.ball(-.62, .26, .1, .085, "white")


def bat(m, p, d, mat="crust", L=.8, r=.055):
    a, b = along(p, d, -.12), along(p, d, L)
    t = np.linspace(0, 1, 24)
    m.ball(*a, .04, mat)
    m.tube([tuple(a+(b-a)*q) for q in t], list(np.interp(t, [0, .3, .75, 1], [.024, .03, r, r*.95])), mat)


@act("figure.baseball", flip=True)
def baseball(c):
    J = stance((.06, -.12), (.04, .28), -30, (.36, .3, .16), (.24, .22, .22), (.34, ANKLE), (-.3, ANKLE), el=(1, -.2), er=(-.3, -.6, 1), kl=(1, 0, 1), kr=(-1, 0, 1), look=(-60, 0, 0), toeL=(.1, -.2, 1), toeR=(-.4, -.2, 1), **FIST)
    person(c, J, who="man", wear=dict(top="white", sleeve=.8, legs="white", leg=1.6, shoes="dark", socks=("red", 1.5, 1.95), patches=[("belt", "red", .05)]), hats=[("cap", "red")])
    bat(Model(c), grip_of(J, "L"), (.3, 1, -.1), "crust", .84, .062)


@act("figure.softball")
def softball(c):
    J = stance((.06, -.26), (.06, .16), -60, (.46, .5, .1), (-.4, .1), (.56, -.72, .1), (-.42, -.66), el=(1, 0), er=(0, -1), kl=(-.2, -1, .2), kr=(-.6, 1), toeL=(-.4, -.9), toeR=(-1, .35), look=(-56, 0, 0), handL="fist", palmL=(0, 0, 1))
    person(c, J, who="woman", wear=dict(top="blue", sleeve=.7, legs="white", leg=.8, shoes="dark", socks=("blue", 1.0, 1.95)), hats=[("cap", "blue")], style="pony")
    m = Model(c)
    m.ball(*(grip_of(J, "L")+(.03, .1, .02)), .13, T("#E2EE3C"))
    g = grip_of(J, "R")
    m.ball(*g, (.15, .16, .11), T("#A2612F"))


@act("figure.cricket")
def cricket(c):
    white = T("#F2F0E4")
    J = stance((.08, -.3), (.04, .12), -50, (.26, .5, .2), (.12, .42, .24), (.5, -.7, .0), (-.28, ANKLE), el=(1, 0), er=(-.6, -.4, 1), kl=(-.2, -1, .3), kr=(-1, .6, .3), toeL=(.8, -.5), toeR=(-1, 0, .3), look=(-58, 0, 0), **FIST)
    person(c, J, who="man", wear=dict(top=white, sleeve=1.6, legs=white, shoes="white", gloves="white"), hats=[("helmet", "indigo")])
    j = dict(J)
    _, k, a = (np.array(q) for q in j["legR"])
    m = Model(c)
    m.tube([tuple(k+(-.05, .05, .04)), tuple(a+(-.06, .03, .05))], .115, "white")
    p, d = grip_of(J, "L"), unit((.42, 1, 0))
    b = Gear(c, *p, (0, 0, -23), 1)
    b.rod((0, -.16, 0), (0, .2, 0), .034, "indigo")
    b.box(0, .5, 0, .19, .62, .09, "crust", .035)
    m.ball(-.66, -.62, .1, .1, "red")


# ---------------------------------------------------------------- stick games

def hooked(m, a, b, mat, r=.034, hook=.2, up=.1, tape=None):
    """A hockey stick from the top end a down to the heel b, its blade turning towards the left."""
    a, b = np.array(a, float), np.array(b, float)
    m.tube([tuple(a), tuple(b)], r, mat)
    m.tube([tuple(b), *[(b[0]-hook*t, b[1]-.03+up*t*t, b[2]) for t in np.linspace(.1, 1, 8)]], [r]+list(np.linspace(r*1.5, r*1.2, 8)), tape or mat)
    m.tube([tuple(a), tuple(a+(b-a)*.25)], r*1.15, "dark")


CROUCH = stance((.22, -.16), (-.06, .2), -78, (-.22, -.1, .22), (-.12, .08, .2), (.62, -.6, .1), (-.02, ANKLE), el=(.6, -1), er=(-.4, -1), kl=(-.3, -1), kr=(-1, .5), toeL=(-.3, -1), look=(-60, -10, 0), head=(-.2, .47), **FIST)


@act("figure.hockey")
def hockey(c):
    person(c, CROUCH, who="man", wear=dict(top="red", sleeve=.8, legs="dark", leg=.6, shoes="white", sole="red", socks=("red", 1.2, 1.95)))
    hooked(Model(c), (.0, .26, .28), (-.5, -.8, .28), "crust", hook=.18, up=.02, r=.032)


@act("figure.field.hockey")
def field_hockey(c):
    person(c, CROUCH, who="woman", wear=dict(top="blue", sleeve=.7, legs="blue", leg=0, shoes="white", sole="blue", low=-.02, skirt=("indigo", (.24, -.4), .18, .32, (9, .08)), socks=("sun", 1.2, 1.95)), style="pony")
    hooked(Model(c), (.0, .24, .28), (-.42, -.76, .28), T("#EFA63A"), hook=.19, up=.2)
    ball(c, -.8, -.76, .12, "white", .2)
    floor(c, -.95, .75)


@act("figure.ice.hockey")
def ice_hockey(c):
    person(c, CROUCH, who="man", wear=dict(top="blue", sleeve=1.8, grow=.05, legs="indigo", leg=1.3, socks=("white", 1.25, 1.95), shoes="dark", gloves="red", patches=[("belt", "white", .062)]), style="none")
    headgear(c, CROUCH, "blue")
    blades(c, CROUCH)
    hooked(Model(c), (.0, .26, .28), (-.46, -.84, .28), "red", hook=.24, up=.02, tape="white")
    Gear(c, -.84, -.88, .2, (20, 0, 0)).lathe([(.13, -.045), (.13, .045)], "dark", bevel=.02)
    floor(c, -.98, .8, -.97, mat=ICE)


def blades(c, J):
    """Skate runners under both shoes."""
    j = dict(J)
    m = Model(c)
    for k in "LR":
        _, a = (np.array(q) for q in j["leg"+k][-2:])
        f = np.array(j["toe"+k])
        n = unit(np.array((-f[1], f[0], 0)))*np.sign(f[0] or 1)
        n = -n if n[1] > 0 or (abs(n[1]) < .3 and n[0] < 0) else n
        heel, toe, dn = a-f*.1+n*.19, a+f*.27+n*.19, n
        m.tube([tuple(heel), tuple(toe), tuple(toe+f*.03-n*.05)], .02, "steel")
        for q in (heel+f*.05, toe-f*.06):
            m.tube([tuple(q), tuple(q-n*.1)], .02, "steel")


@act("figure.ice.skating", "figure.skating")
def ice_skating(c):
    J = stance((.06, -.06), (-.16, .28), -76, (.24, .4, .3), (-.68, .34), (.72, .02, .1), (.0, ANKLE), el=(1, .3), er=(0, -1), kl=(-.2, -1), kr=(-1, 0), toeL=(.7, -.7), toeR=(-1, 0), look=(-60, 4, 0), head=(-.26, .6), palmL=(0, 1, 0), palmR=(0, 1, 0))
    person(c, J, who="woman", wear=dict(top="purple", sleeve=1.7, legs="purple", leg=0, shoes="white", low=-.02, skirt=("purple", (.12, -.3), .165, .34, (9, .12))), style="bun")
    blades(c, J)
    floor(c, -.7, .7, -.97, mat=ICE)


@act("figure.lacrosse")
def lacrosse(c):
    J = stance((.08, -.1), (.0, .3), -74, (.08, .06, .3), (-.24, .38, .2), (.46, -.6, .1), (-.18, ANKLE), el=(1, -.4), er=(-.4, -1), kl=(-.4, -1), kr=(-1, .4), toeL=(-.2, -1), look=(-60, 0, 0), **FIST)
    person(c, J, who="man", wear=dict(top="green", sleeve=.8, grow=.036, legs="white", leg=.6, shoes="dark", socks=("white", 1.3, 1.95), gloves="dark"), style="none")
    headgear(c, J, "green")
    a, b = grip_of(J, "L"), grip_of(J, "R")
    d = unit(b-a)
    m = Model(c)
    m.tube([tuple(a-d*.2), tuple(b+d*.34)], .03, "steel")
    q = b+d*.34
    t = np.degrees(np.arctan2(d[1], d[0]))-90
    g = affinity.rotate(blob((0, 0), (.13, .18), (.15, .36), (0, .44), (-.15, .36), (-.13, .18)), t, origin=(0, 0))
    k = Model(c, *q)
    k.slab(union(*[rotated(rbox(-.6, x-.008, .6, x+.008, .001), w) for x in np.arange(-.6, .6, .075) for w in (45, -45)]).intersection(g), .015, "white", bevel=.004)
    k.tube([(x, y, 0) for x, y in list(g.exterior.coords)[:-1]], .032, "blue", True)
    m.ball(*(q+d*.24+(0, 0, .06)), .1, "orange")


# ---------------------------------------------------------------- fighting and aiming

@act("figure.boxing")
def boxing(c):
    J = stance((.08, -.12), (-.04, .3), -76, (-.26, .26, .28), (-.8, .24), (.36, -.74), (-.24, ANKLE), el=(.2, -1), er=(0, -1), kl=(-.4, -1), kr=(-1, .3), toeL=(-.8, -.4), look=(-58, 0, 0), **FIST)
    person(c, J, who="man", wear=dict(top=None, sleeve=0, legs="red", leg=.65, shoes="white", patches=[("belt", "sun", .05)]), hats=[])
    gloves(c, J, "red")


def gloves(c, J, mat, s=.15):
    for k in "LR":
        j = dict(J)
        _, e, w = (np.array(q) for q in j["arm"+k])
        d = unit(w-e)
        o = w+d*.1
        def glove(P, o=o, d=d, w=w, s=s):
            a = ellipsoid(P, tuple(o), (s, s*.95, s*.95))
            return smin(smin(a, np.linalg.norm(P-(o+np.array((0, s*.75, s*.35))), axis=-1)-s*.42, .03), capsule3(P, w-d*.06, w, s*.62, s*.66), .03)
        solid(c, ("glove", tuple(o)), glove, tuple(o-.4), tuple(o+.4), mat, .016)


@act("figure.kickboxing")
def kickboxing(c):
    J = stance((.14, -.1), (.3, .3), -74, (.02, .34, .24), (.02, .2, -.2), (-.54, .2, .1), (.12, ANKLE), el=(.2, -1), er=(0, -1), kl=(-.3, 1), kr=(-1, .1), toeL=(-.1, 1), toeR=(-1, 0), look=(-58, 0, -6), **FIST)
    person(c, J, who="man", wear=dict(top="dark", sleeve=0, legs="blue", leg=.7, shoes=None, patches=[("belt", "white", .05)]))
    gloves(c, J, "blue", .14)


GI = dict(top="white", sleeve=1.6, legs="white", leg=1.75, low=.18, grow=.05, shoes=None, patches=[("belt", "dark", .07)])


@act("figure.martial.arts")
def martial_arts(c):
    J = stance((.1, -.2), (.08, .22), -68, (.2, -.02, .3), (-.6, .16), (.54, -.72), (-.32, ANKLE), el=(1, .2), er=(0, -1), kl=(-.3, -1), kr=(-1, .5), toeL=(-.8, -.4), look=(-58, 0, 0), **FIST)
    person(c, J, who="man", wear=GI)
    m = Model(c)
    for k in (-1, 1):
        m.tube([(-.1, -.12, .16), (-.14+k*.03, -.28, .22)], .028, "dark")


@act("figure.archery")
def archery(c):
    J = stance((.1, -.12), (.1, .3), -40, (.14, .22, .34), (-.5, .2, .2), (.34, -.84), (-.12, -.84), el=(1, .1, .1), er=(0, -1), kl=(1, 0, 1), kr=(-1, 0, 1), look=(-60, 0, 0), toeL=(.1, -.2, 1), toeR=(-.6, -.2, 1), **FIST)
    person(c, J, wear=dict(top="green", sleeve=.8))
    g, h = grip_of(J, "R"), grip_of(J, "L")
    m = Model(c)
    q = spline([(g[0]+.3, g[1]+.66), (g[0]+.2, g[1]+.5), (g[0]-.02, g[1]+.2), (g[0]-.02, g[1]-.2), (g[0]+.2, g[1]-.5), (g[0]+.3, g[1]-.66)], n=12)
    m.tube([(x, y, g[2]) for x, y in q], list(.02+.022*np.sin(np.linspace(0, np.pi, len(q)))), "red")
    m.tube([(q[0][0], q[0][1], g[2]), tuple(h), (q[-1][0], q[-1][1], g[2])], .012, "white")
    d = unit(g-h)
    m.tube([tuple(h), tuple(g+d*.22)], .02, "crust")
    m.ball(*(g+d*.25), .045, "steel")


@act("figure.hunting")
def hunting(c):
    olive = T("#7E8A4A")
    J = stance((.1, -.3), (.08, .12), -66, (.02, .12, .3), (-.34, .3, .1), None, None, el=(.6, -1), er=(-.2, -1), look=(-56, 10, 0), **FIST)
    person(c, J, who="man", wear=dict(top=olive, sleeve=1.8, legs=olive, leg=0, patches=[("vest", "orange", .05)]), hats=[("cap", "orange")])
    a, b = grip_of(J, "L"), grip_of(J, "R")
    d = unit(b-a)
    m = Model(c)
    m.tube([tuple(a-d*.02), tuple(b+d*.62)], .034, T("#4A5068"))
    m.tube([tuple(a-d*.34-(0, .05, 0)), tuple(a-d*.02), tuple(b+d*.1)], [.075, .045, .045], T("#8A5230"))
    rng = np.random.RandomState(4)
    f = Gear(c, 0, 0, .35)
    for i, x in enumerate(np.linspace(-.72, .8, 15)):
        h = .3+.16*rng.rand()
        f.tube([(x, -.72, 0), (x+.03*(rng.rand()-.5), -.72+h*.6, .02), (x+.2*(rng.rand()-.5), -.72+h, .04)], [.06, .045, .008], "green" if i % 2 else GRASS)
    f.box(.04, -.74, -.1, 1.6, .14, .5, "green", .06)


# ---------------------------------------------------------------- throwing, sliding, riding

@act("figure.bowling")
def bowling(c):
    J = stance((.06, -.24), (-.12, .1), -76, (.52, -.02, .2), (-.4, .1), (-.34, ANKLE, .1), (.64, -.72, -.1), el=(.4, 1), er=(0, -1), kl=(-1, .6), kr=(0, -1), toeR=(-.4, -.9), look=(-60, 0, 0), head=(-.26, .38), handL="none")
    person(c, J, who="man", wear=dict(top="red", sleeve=.8, legs="indigo", leg=1.9, shoes="white", sole="red"))
    b = np.array(dict(J)["armL"][-1])+(.08, -.12, .05)
    m = Model(c)
    m.ball(*b, .19, "indigo")
    for x, y in ((-.04, .06), (.04, .07), (0, -.02)):
        m.ball(b[0]+x, b[1]+y, b[2]+.17, (.022, .022, .02), "white")


@act("figure.disc.sports")
def disc_sports(c):
    J = stance((.1, -.08), (-.02, .32), -70, (.4, .06, .24), (-.62, .34), (.62, -.32, .1), (-.02, -.72), el=(1, -.4), er=(0, -1), kl=(-.3, -1), kr=(-1, .2), toeL=(.5, -1), toeR=(-.9, -.4), look=(-58, 4, 0), palmR=(0, 1, 0))
    person(c, J, wear=dict(top="orange", sleeve=.7, legs="blue", leg=.65, shoes="white", sole="orange"))
    m = Gear(c, -.84, .4, .1, (24, 0, 14), .27)
    m.lathe([(.7, -.16), (.9, -.12), (.95, 0), (.88, .12), (.66, .18), (.01, .18)], "blue", smooth=50)
    m.ring(0, .175, 0, .45, .03, "white")


@act("figure.curling")
def curling(c):
    J = stance((.14, -.44), (-.1, -.16), -80, (-.46, -.44, .22), (-.2, -.52, -.24), (-.16, ANKLE, .1), (.78, -.72, -.1), el=(-.2, 1), er=(1, 0), kl=(-1, 1), kr=(0, 1), toeR=(-.4, -.9), look=(-60, 4, 0), head=(-.22, .16), handL="fist")
    person(c, J, who="man", wear=dict(top="blue", sleeve=1.8, legs="dark", shoes="white", sole="dark"))
    m = Gear(c, -.78, -.7, .2, (12, 0, 0), .24)
    m.lathe([(.7, -.56), (.86, -.42), (.95, -.1), (.86, .22), (.7, .36), (.01, .4)], T("#8E9ABC"), bevel=0, smooth=80)
    m.lathe([(.5, .34), (.48, .46), (.01, .5)], "red", bevel=.02)
    m.tube([(-.2, .4, 0), (-.2, .74, 0), (.0, .84, 0), (.6, .84, 0)], .13, "red")
    floor(c, -1.05, .95, mat=ICE)


@act("figure.skateboarding")
def skateboarding(c):
    J = stance((.06, -.12), (-.04, .3), -60, (.44, .26, .2), (-.5, .26), (.5, -.52, .1), (-.1, -.68), el=(1, .4), er=(0, -1), kl=(-.2, -1), kr=(-1, .4), toeL=(0, -1), look=(-56, 0, 0))
    person(c, J, who="man", wear=dict(top="sun", sleeve=.9, legs=DENIM, leg=1.8, shoes="red", sole="white"), hats=[("helmet", "blue")])
    m = Gear(c, -.04, -.85, 0, (0, 0, 0))
    p = [(-.66, .12), (-.5, .02), (0, 0), (.5, .02), (.66, .12)]
    m.band([(x, y, 0) for x, y in spline(p, n=10)], .34, "orange", .05)
    for x in (-.36, .36):
        m.box(x, -.06, 0, .1, .08, .2, "steel", .02)
        for z in (-.13, .13):
            m.rod((x, -.12, z-.04), (x, -.12, z+.04), .08, "white")


@act("figure.skiing.crosscountry")
def cross_country(c):
    J = stance((.08, -.1), (-.06, .32), -78, (-.46, .3, .2), (.3, .02, -.24), (.48, -.6, .12), (-.28, ANKLE, -.1), el=(0, -1), er=(1, 0), kl=(-.4, -1), kr=(-1, .3), toeL=(-.8, -.7), look=(-60, 0, 0), **FIST)
    m = Model(c)
    a, b = grip_of(J, "L"), grip_of(J, "R")
    for g, q in ((a, (-.1, -.9, .3)), (b, (.96, -.74, -.24))):
        m.tube([tuple(g+(g-np.array(q))*.08), q], .022, "steel")
        m.ball(*(g+(np.array(q)-g)*.94), (.07, .02, .07), "red")
    m.tube([(-1.02, -.82, -.1), (-.92, -.9, -.1), (.36, -.9, -.1)], .034, "water")
    m.tube([(.0, -.86, .12), (.14, -.86, .12), (.98, -.58, .12)], .034, "water")
    person(c, J, wear=dict(top="blue", sleeve=1.9, legs="indigo", shoes="sun", gloves="sun"), hats=[("band", "red"), ("shades", "dark")])
    floor(c, -1.05, 1.05, -.92, mat="white")


@act("figure.track.and.field")
def hurdles(c):
    J = stance((.06, .1), (-.18, .42), -78, (.2, .3, .3), (-.56, .4), (.54, -.08, .22), (-.6, .02, -.1), el=(1, .1), er=(0, -1), kl=(.1, -1), kr=(-.3, 1), toeL=(.5, -1), toeR=(-.5, 1), look=(-60, 0, 0), head=(-.3, .7), **FIST)
    m = Gear(c, -.02, 0, .0, (0, 28, 0))
    for x in (-.42, .42):
        m.rod((x, -.12, 0), (x, -.86, 0), .035, "steel")
        m.box(x, -.88, .1, .08, .07, .4, "dark", .02)
    for i in range(5):
        m.box(-.4+i*.2, -.17, .02, .201, .16, .07, "red" if i % 2 == 0 else "white", .008)
    person(c, J, wear=dict(top="blue", sleeve=0, legs="blue", leg=.45, shoes="sun", sole="white"), style="short")


@act("figure.hiking")
def hiking(c):
    J = stance((.02, -.12), (-.06, .3), -78, (-.4, .02, .22), (.18, -.08, -.2), (.28, -.7, .1), (-.24, ANKLE, -.1), el=(.2, -1), er=(1, 0), kl=(-.6, -.6), toeL=(-.8, -.6), look=(-60, 0, 0), **FIST)
    person(c, J, wear=dict(top="green", sleeve=.8, legs=T("#B98A52"), leg=.95, shoes="hair", sole="dark", socks=("red", 1.4, 1.95)), hats=[("cap", "red")], style="short")
    a = grip_of(J, "L")
    m = Gear(c)
    m.tube([(a[0]+.03, a[1]+.18, a[2]), (a[0]-.04, -.86, a[2])], .026, "steel")
    m.tube([(a[0]+.03, a[1]+.18, a[2]), (a[0]+.01, a[1]-.08, a[2])], .038, "dark")
    m.ball(a[0]-.035, -.8, a[2], (.07, .02, .07), "red")
    def pack(P):
        d = roundbox(P@rotation(roll=-8), (.2, .16, 0), (.14, .27, .19), .09)
        return smin(d, roundbox(P@rotation(roll=-8), (.33, .06, 0), (.05, .13, .13), .05), .02)
    solid(c, "backpack", pack, (-.1, -.4, -.4), (.7, .7, .4), "orange", .016)


@act("figure.equestrian.sports")
def equestrian(c):
    with c.at(.04, .16, .92, rot=0):
        horse(c)
        J = pose((.22, .22), (.02, .48), -78, look=(-62, 0, 0), s=.72, head=(-.06, .7), armL=[(-.06, .24), (-.26, .2)], armR=[(-.1, .28), (-.28, .24)],
                 legL=[(-.06, .04, .24), (.12, -.2, .26)], legR=[(-.06, .06, -.2), (.12, -.2, -.2)], toeL=(-1, .1), toeR=(-1, .1), **FIST)
        person(c, J, "skin0", "woman", dict(top="indigo", sleeve=1.9, legs="white", leg=1.4, shoes="dark", socks=("dark", 1.2, 2), low=.1), hats=[("helmet", "dark")], style="short")
    m = Gear(c, -.36, 0, .34, (0, 24, 0))
    for y in (-.6, -.8):
        for i in range(5):
            m.rod((-.44+i*.176, y, 0), (-.44+(i+1)*.176, y, 0), .055, "red" if i % 2 == 0 else "white", bevel=.004)
    for x in (-.5, .5):
        m.box(x, -.7, 0, .1, .56, .12, "white", .03)


# ---------------------------------------------------------------- on the water

symbol("figure.outdoor.rowing")(fitted(lambda c: REGISTRY[key("🚣")].__wrapped__(c)))      # framed here, so that it also fits on a plate


@act("figure.fishing")
def fishing(c):
    c.depth -= .2
    water(c, -.72, .95, .2, "lake", mat="water")
    c.depth += .2
    J = stance((.36, -.2), (.32, .22), -76, (-.04, .08, .2), (.08, .02, -.1), (.42, -.84), (.24, -.84), el=(.4, -1), er=(.4, -1), look=(-60, 0, 0), **FIST)
    with c.at(.06, .22, .86):
        person(c, J, wear=dict(top="sun", sleeve=.8, legs="green", leg=1.95, shoes="green", patches=[("vest", "green", .05)]), hats=[("fedora", T("#D9BE86")), ("fedoraband", "green")])
        g = grip_of(J, "L")
        m = Model(c)
        p = spline([(g[0]+.16, g[1]-.08), (g[0], g[1]), (-.5, .62), (-.94, .94)], n=10)
        m.tube([(x, y, g[2]) for x, y in p], list(np.linspace(.036, .014, len(p))), "dark")
        m.ball(g[0]+.02, g[1]-.07, g[2], .06, "red")
        m.tube([(-.94, .94, g[2]), (-.92, -.8, g[2])], .009, "white")
        m.ball(-.92, -.92, g[2], (.07, .09, .07), "red")
        m.ball(-.92, -.86, g[2], (.06, .05, .06), "white")
    solid(c, "bank", lambda P: smax(ellipsoid(P, (.52, -.78, 0), (.48, .26, .42)), P[..., 1]+.62, .06), (-.1, -1.1, -.5), (1.1, -.5, .5), GRASS, .018)


@act("figure.sailing", flip=False)
def sailing(c):
    c.depth -= .3
    water(c, -.76, .95, .18, "lake")
    c.depth += .3
    def hull(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        w = .3*np.clip(1-np.abs((x-.1)/.95)**3, .02, 1)*np.clip(1+(y+.4)*1.2, .4, 1)
        d = smax((np.abs(z)-w)*.8, y+.42-.06*(x)**2*(x < 0), .02)
        return smax(d, np.maximum((-.82-y), (np.abs(x)-.86+(-.42-y)*.5))*.9, .06)
    solid(c, "dinghy", hull, (-1, -.95, -.4), (1, -.3, .4), "red", .016)
    solid(c, "strake", lambda P: smax(hull(P)-.02, np.abs(P[..., 1]+.46-.06*P[..., 0]**2*(P[..., 0] < 0))-.035, .012), (-1, -.65, -.45), (1, -.3, .45), "white", .015)
    m = Gear(c)
    m.rod((-.16, -.5, 0), (-.16, .98, 0), .032, "crust")
    m.rod((-.2, -.2, .02), (.5, -.16, .02), .026, "crust")
    def sail(u, v, x0, x1, y0, y1):
        return (x0+(x1-x0)*u*(1-v), y0+(y1-y0)*v, .1*np.sin(np.pi*u)*(1-v)+.02)
    for x0, x1, y0, y1, mat_ in ((-.12, .52, -.14, .92, "white"), (-.2, -.82, -.28, .8, "blue")):
        P = np.array([[sail(u, v, x0, x1, y0, y1) for u in np.linspace(0, 1, 16)] for v in np.linspace(0, .985, 20)])
        m.surface(P if x1 > x0 else P[:, ::-1], mat_, .03)
    J = stance((.58, -.36), (.64, .04), -70, (.36, -.18, .2), (.34, -.12, -.1), (.26, -.42, .05), (.26, -.42, -.1), el=(0, -1), er=(0, -1), kl=(0, 1), kr=(0, 1), look=(-56, 0, 0), s=.88, **FIST)
    person(c, J, wear=dict(top="sun", sleeve=1.8, legs="indigo", patches=[("vest", "orange", .055)]), hats=[("cap", "white")])


@act("figure.open.water.swim", flip=False)
def open_water(c):
    m = Gear(c)
    J = pose((.62, -.5), (.06, -.12), (-.2, -.7, .7), look=(-46, -8, 24), s=1.05, wide=1.15, head=(-.28, -.1, .15),
             armL=[(.36, .28, .1), (.04, .5, .15)], armR=[(-.28, -.42, .1), (-.56, -.48, .1)], palmL=(-.3, -1, 0))
    person(c, J, wear=dict(top="dark", sleeve=1.9, legs=None), hats=[("swim", "orange"), ("strap", "dark"), ("shades", "dark")], style="none")
    def sea(P):
        x, y, z = P[..., 0], P[..., 1], P[..., 2]
        a = np.abs(((x+.2+.25*z)*1.75) % 1-.5)*2                                         # rows of pointed waves
        top = -.44-.1*z+.15*(1-a)**1.7
        return smax(smax((y-top)*.6, np.abs(z)-.42, .05), smax(-.9-y, np.abs(x)-.95, .1), .08)
    c.depth += .3
    solid(c, "sea", sea, (-1, -1, -.5), (1, -.2, .5), "water", .016)
    c.depth -= .3
    for k in (-1, 1):
        m.tube([(-.62+k*x, .7+y, 0) for x, y in spline([(0, 0), (.1, .1), (.24, .04)], n=8)], list(np.linspace(.03, .012, 17)), "indigo")
    m.lathe([(.12, 0), (.14, .06), (.05, .34), (.01, .36)], "red", (.8, -.46, -.1), (0, 0, -8))
