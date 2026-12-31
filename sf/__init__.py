"""Pictures for the names in names.txt, in the style of the emoji.

resolve(name) gives the function that draws a name, or None while its subject has no drawing. In order it looks for
  1. a drawing in sf/*.py              @symbol("fuelpump.slash")
  2. an emoji or a desktop icon        same.txt
  3. a flat sign, letter or currency   marks.py
  4. a combination of these: a subject in a circle, square, bubble ..., with a badge, or struck through.
A sign, on a plate or alone, is an outline unless its name says ".fill" (see `both_forms`); of pictures of things there is
one, whatever the name says. drawing(key) is what draws a picture, resolve(name) its drawing without regard to the form.
"""
import re
from functools import lru_cache, partial
from pathlib import Path

from emoji import REGISTRY, key
from icons import DRAWN as ICONS

from .kit import *
from .kit import MODE, hem, maximum_inscribed_circle
from .marks import MARKS, lettered

HERE = Path(__file__).resolve().parent
NAMES = (HERE/"names.txt").read_text().split()
DRAWN = {}


def symbol(*names):
    def deco(fn):
        for n in names:
            if n in DRAWN:
                raise ValueError(f"{n} is drawn twice")
            DRAWN[n] = fn
        return fn
    return deco


FAMILIES = []


def family(pattern):
    """Draws every name the pattern matches: fn(c, match). The function may be refused with a condition (see `when`)."""
    def deco(fn):
        FAMILIES.append((re.compile(pattern), fn, None))
        return fn
    return deco


def when(pattern, ok):
    """A family for the matches that ok(match) accepts."""
    def deco(fn):
        FAMILIES.append((re.compile(pattern), fn, ok))
        return fn
    return deco


def _same():
    """same.txt: an emoji or desktop icon, then every name it answers."""
    out = {}
    for line in (HERE/"same.txt").read_text(encoding="utf8").splitlines():
        if line and line[0] != "#":
            what, *names = line.split()
            for n in names:
                if n in out:
                    raise ValueError(f"{n} is in same.txt twice")
                out[n] = what
    return out


SAME = _same()


def plain(name):
    """The name without what does not change its subject. ".inverse" turns a one-coloured glyph round so that white on black still
    shows a lit moon or a white ball; a picture with colours of its own is right on both."""
    if re.match(r"moonphase|soccerball|eyes|face\.smiling", name):
        name = name.removesuffix(".inverse")
    return re.sub(r"\.fill(?=\.|$)", "", name) if name != "fill" else name


def filled(name):
    return bool(re.search(r"\.fill(\.|$)", name))


# ---------------------------------------------------------------- colours of flat signs

COLOR = [(r"xmark|delete|nosign|heart|record|clear|poweroff|power$|power\.|cross", "red"), (r"checkmark", "green"), (r"suit\.(club|spade)", "dark"), (r"suit", "red"),       # red and green only where they mean it
         (r"exclamationmark|bolt|star$|warning|sparkle", "gold"), (r"parkingsign$|.*[a-z](?<!paragraph)(?<!number)sign$", "green")]


def color_of(name):
    return next((c for p, c in COLOR if re.match(p, name)), "blue")


def flat(name):
    """Outline and colour of a flat sign, or None."""
    g = MARKS[name]() if name in MARKS else lettered(name)
    return None if g is None else (g, color_of(name))


# ---------------------------------------------------------------- combinations

HEX = Polygon([(math.cos(a), math.sin(a)) for a in np.radians(np.arange(30, 390, 60))])
OCT = Polygon([(math.cos(a), math.sin(a)) for a in np.radians(np.arange(22.5, 382, 45))])
SHIELD = union(Polygon([(0, .98), *spline([(.3, .84), (.56, .74), (.8, .7)]), *spline([(.8, .1), (.62, -.44), (0, -.98)]), *spline([(-.62, -.44), (-.8, .1), (-.8, .7)]), *spline([(-.56, .74), (-.3, .84)])]).buffer(.02))


def _bubble(k):
    return union(rbox(-.94, -.56, .94, .8, .34), poly((k*.62, -.3), (k*.1, -.5), (k*.66, -.94), r=.05))


SHAPES = {"circle": (disc(.9), 1, 0), "square": (rbox(-.86, -.86, .86, .86, .26), 1, 0), "app": (rbox(-.86, -.86, .86, .86, .36), 1, 0),
          "rectangle": (rbox(-.94, -.68, .94, .68, .2), .82, 0), "rectangle.portrait": (rbox(-.68, -.94, .68, .94, .2), .82, 0),
          "capsule": (rbox(-.94, -.52, .94, .52, .52), .68, 0), "capsule.portrait": (rbox(-.54, -1, .54, 1, .54), .66, 0),
          "diamond": (rotated(rbox(-.68, -.68, .68, .68, .16), 45), .82, 0), "triangle": (poly((0, .9), (1.0, -.8), (-1.0, -.8), r=.13), .62, -.24),
          "shield": (SHIELD, .88, .08), "hexagon": (HEX.buffer(-.1).buffer(.06), .92, 0), "octagon": (OCT.buffer(-.1).buffer(.06), .96, 0),
          "seal": (union(*[rotated(rbox(-.66, -.66, .66, .66, .12), a) for a in (0, 30, 60)]), .84, 0),
          "bubble": (_bubble(-1), .8, .12), "bubble.left": (_bubble(-1), .8, .12), "bubble.right": (_bubble(1), .8, .12),
          "rectangle.roundedbottom": (union(rbox(-.96, -.7, .96, .7, .42), rbox(-.96, 0, .96, .7, .16)), .84, 0),
          "rectangle.roundedtop": (union(rbox(-.96, -.7, .96, .7, .42), rbox(-.96, -.7, .96, 0, .16)), .84, 0)}
SHAPES["button.roundedbottom.horizontal"] = SHAPES["rectangle.roundedbottom"]
SHAPES["button.roundedtop.horizontal"] = SHAPES["rectangle.roundedtop"]
SHAPES["button.horizontal"] = SHAPES["rectangle"]
SOLID = {"circle": ell(0, 0, .6), "square": rbox(-.66, -.66, .66, .66, .16)}      # signs that are drawn as a ring: the whole shape
SKY = "#BCD6FA"                                 # plates for pictures: white and coloured things both stand out on it
BADGE_COLOR = {"checkmark": "green", "xmark": "red", "exclamationmark": "red", "record": "red"}


def stand(c, name, s=1.0):
    """A flat sign on its own: thick, coloured, a little turned."""
    g, k = flat(name)
    if MODE[0]:
        g = SOLID.get(name, g)
    x0, y0, x1, y1 = g.bounds
    f = 1.3 if max(x1-x0, y1-y0) < 1.35 else 1.7/max(x1-x0, y1-y0)
    g = moved(g, -(x0+x1)/2*f, -(y0+y1)/2*f, f)
    if MODE[0] != "outline":
        return glyph(c, g, k)
    m = Model(c, 0, 0, 0, (-8, 12, 0))
    if len(holes := [h for p in getattr(g, "geoms", [g]) for h in p.interiors]):          # cut-outs become signs on the white
        g = union(*[Polygon(p.exterior) for p in getattr(g, "geoms", [g])])
        m.slab(union(*[Polygon(h) for h in holes]).buffer(.02), .1, paint(k), z=.12, bevel=.04)
    rim, _ = hem(g)
    m.slab(g, .2, "white", bevel=min(.06, .4*min(maximum_inscribed_circle(p).length for p in getattr(g, "geoms", [g]))))
    m.slab(rim, .16, paint(k), z=.12, bevel=.04)


def on_plate(c, name, shape):
    """A subject on a plate: signs in white on colour, pictures small on white."""
    outline, s, dy = SHAPES[shape]
    if sg := flat(name):
        g, k = sg
        sign(c, moved(g, 0, dy, s*.94), k, shape=outline)
    else:
        sign(c, [], SKY, shape=outline)
        seat(c, getattr(resolve(name), "alone", resolve(name)), 0, dy, s*.74, .24)


def dotted(c, name):
    """Inside a ring of dots."""
    g, k = flat(name)
    m = glyph(c, moved(g, 0, 0, .92), k)
    for i in range(16):
        a = i*math.tau/16
        m.slab(ell(.92*math.cos(a), .92*math.sin(a), .075), .16, paint(k), bevel=.05)


def struck(c, name):
    """Crossed out by a red bar with a white edge; a badge moves to the top, out of the bar's way."""
    if (b := re.fullmatch(r"(.+)\.badge\.(.+)", name)) and flat(b[2]):
        base(c, resolve(b[1]))
        badge(c, moved(flat(b[2])[0], 0, 0, .96), BADGE_COLOR.get(b[2], "blue"), y=.54)
    else:
        draw(c, resolve(name), 0, 0, .94)
    m = Model(c, 0, 0, 1.1, (-6, 9, 0), 1)
    m.slab(stroke([(-.72, .74), (.72, -.74)], .26), .12, "white", bevel=.04)
    m.slab(stroke([(-.72, .74), (.72, -.74)], .15), .12, paint("red"), z=.07, bevel=.05)


def badged(c, name, mark, triangle=False):
    base(c, resolve(name))
    if name == "batteryblock.stack":            # reaches further forward than other subjects
        c.depth += 2.2
    if triangle:
        m = Model(c, .52, -.52, .8, (-5, 8, 0), .46)
        m.slab(poly((0, .92), (1.04, -.82), (-1.04, -.82), r=.16), .3, "white", bevel=.08)
        m.slab(poly((0, .72), (.8, -.64), (-.8, -.64), r=.12), .3, paint("yellow"), z=.08, bevel=.08)
        m.slab(moved(BANG, 0, -.14, .72), .14, paint("dark"), z=.27, bevel=.04)
    elif mark == "clock":
        clock(c)
    elif g := flat(mark):
        badge(c, BANG if mark == "exclamationmark" else moved(g[0], 0, 0, .96), BADGE_COLOR.get(mark, "blue"))
    else:
        Model(c, .54, -.54, .8, (-5, 8, 0), .46).slab(ell(0, 0, 1), .3, "white", bevel=.08)
        draw(c, resolve(mark), .54, -.54, .3, 1.1)


def lane(c, n):
    m = glyph(c, moved(lettered(n), 0, 0, 1.0 if len(n) == 1 else .78), "royal")
    for k in (-1, 1):
        m.slab(rbox(k*.86-.07, -.9, k*.86+.07, .9, .05), .16, paint("slate"), bevel=.05)


def around(c, name, back):
    """A number inside a round arrow: skip so many seconds."""
    g = lettered(name)
    w = arrow(arc(0, -.06, .74, .74, 62, -210), .2, .56, .4)
    m = glyph(c, mirrored(w) if back else w, "blue")
    m.slab(moved(g, 0, -.06, .6), .2, paint("dark"), bevel=.05)


def day(c, n=None):
    """Tear-off calendar showing a day, or a month of dots."""
    m = Gear(c, 0, -.02, 0, (6, -16, 0), 1)
    m.box(0, 0, -.1, 1.6, 1.62, .16, "paper", .03)
    ob = m.slab(rbox(-.8, -.81, .8, .81, .05), .06, "white", bevel=.02)
    grid = union(*[rbox(x-.08, y-.08, x+.08, y+.08, .02) for x in (-.51, -.17, .17, .51) for y in (.12, -.2, -.52)])
    m.print(ob, [(rbox(-.8, .4, .8, .81, .001), "#EC4632"), (text(n, 0, -.2, .82, 1.3) if n else grid, "#3A3F58")], (-.8, -.81, .8, .81))
    for x in (-.44, .44):
        m.tube([(x, .9+.09*math.sin(t), .13*math.cos(t)) for t in np.linspace(0, math.tau, 30, endpoint=False)], .04, "steel", True)


def ring(c, name, dashed=False):
    g, k = flat(name)
    r = ell(0, 0, .96).difference(ell(0, 0, .68))
    if dashed:
        r = r.difference(union(*[rotated(rbox(-1.1, -.035, 1.1, .035, .001), a) for a in range(0, 180, 30)]))
    glyph(c, [(r, k), (moved(g, 0, 0, .66), k)])


def stacked(c, name, shape):
    """Two plates, one behind the other."""
    outline, s, dy = SHAPES[shape]
    g, k = flat(name)
    with c.at(-.14, .14, .84):
        sign(c, [], "grey", shape=outline)
    c.depth += .5
    with c.at(.1, -.1, .84):
        sign(c, moved(g, 0, dy, s*.94), k, shape=outline)
    c.depth -= .5


PLATE = re.compile(r"(.+?)\.(" + "|".join(re.escape(k) for k in sorted(SHAPES, key=len, reverse=True)) + r")$")


def resolve(name):
    """The function drawing a name, or None."""
    name = plain(name)
    if name in DRAWN:
        return DRAWN[name]
    if name in SAME:
        what = SAME[name]
        return ICONS[what] if what in ICONS else REGISTRY[key(what)]
    if flat(name):
        return partial(stand, name=name)
    for pattern, fn, ok in FAMILIES:
        if (m := pattern.fullmatch(name)) and (ok is None or ok(m)):
            return partial(fn, m=m)
    if (m := re.fullmatch(r"(.+)\.badge\.(.+)", name)) and not (m[2].split(".")[-1] in ("slash", *SHAPES) and resolve(name.rpartition(".")[0])):
        mark = "checkmark" if m[2] == "check" else m[2]
        if resolve(m[1]) and (mark == "clock" or flat(mark) or resolve(mark)):
            return partial(badged, name=m[1], mark=mark)
    if (m := re.fullmatch(r"(.+)\.trianglebadge\.exclamationmark", name)) and resolve(m[1]):
        return partial(badged, name=m[1], mark="", triangle=True)
    if (m := re.fullmatch(r"(.+)\.slash", name)) and resolve(m[1]):
        return partial(struck, name=m[1])
    if (m := re.fullmatch(r"(.+)\.slash\.(.+)", name)) and m[2] in SHAPES and resolve(m[1]):
        return partial(struck, name=f"{m[1]}.{m[2]}")
    if (m := re.fullmatch(r"(\d+)\.lane", name)):
        return partial(lane, n=m[1])
    if (m := re.fullmatch(r"(\d+)\.calendar", name)):
        return partial(day, n=m[1])
    if (m := re.fullmatch(r"(\d+)\.arrow\.trianglehead\.(counter)?clockwise|go(?:forward|backward)\.(\d+)", name)):
        return partial(around, name=m[1] or m[3], back=bool(m[2]) or name.startswith("gobackward"))
    if (m := re.fullmatch(r"(.+)\.ring(\.dashed)?", name)) and flat(m[1]):
        return partial(ring, name=m[1], dashed=bool(m[2]))
    if (m := re.fullmatch(r"(.+)\.(square|circle)(?:\.fill)?\.on\.\2", name)) and flat(m[1]):
        return partial(stacked, name=m[1], shape=m[2])
    if (m := re.fullmatch(r"(.+)\.circle\.dotted", name)) and flat(m[1]):
        return partial(dotted, name=m[1])
    if (m := PLATE.fullmatch(name)) and resolve(m[1]):
        return partial(on_plate, name=m[1], shape=m[2])
    return None




def drawing(key):
    """What draws the picture with this key, in the form the key asks for."""
    fn = resolve(key)
    mode = ("fill" if filled(key) else "outline") if both_forms(plain(key)) else None

    def draw_it(c):
        MODE[0] = mode
        try:
            fn(c)
        finally:
            MODE[0] = None
    return draw_it


FORMED = {"MODE", "sign", "stand", "on_plate", "stacked", "crop", "layered", "divided", "pane", "say"}      # the functions that know both forms


@lru_cache(None)
def _formed(fn):
    """Whether a drawing uses one of them, itself or through another function of this package."""
    todo, seen = [fn], set()
    while todo:
        f = todo.pop()
        if isinstance(f, partial):
            if "name" in f.keywords:
                return f.func.__name__ in FORMED or _formed(resolve(f.keywords["name"]) or len)
            if alias := getattr(f.func, "alias", None):
                return _formed(resolve(alias(f.keywords["m"].string)) or len)
            f = f.func
        if f in seen or not hasattr(f, "__code__") or not f.__module__.startswith(__name__):
            continue
        seen.add(f)
        codes = [f.__code__]
        for code in codes:
            codes += [k for k in code.co_consts if hasattr(k, "co_names")]
            if FORMED & set(code.co_names) or f.__name__ in FORMED:
                return True
            todo += [f.__globals__[n] for n in code.co_names if callable(f.__globals__.get(n)) and not isinstance(f.__globals__[n], type) and n not in ("resolve", "flat")]
            if "resolve" in code.co_names:
                todo += [resolve(k) for k in code.co_consts if isinstance(k, str) and re.fullmatch(r"[a-z0-9.]{3,}", k) and k in _plain_names() and resolve(k)]
        todo += [v.cell_contents for v in f.__closure__ or () if callable(v.cell_contents)]
    return False


@lru_cache(None)
def _filled_names():
    return {plain(n) for n in NAMES if filled(n)}


ON_PLATE = re.compile(r"\.(circle|square|app|rectangle|capsule|diamond|triangle|shield|hexagon|octagon|seal|bubble)(\.|$)")


@lru_cache(None)
def both_forms(name):
    """Whether a (plain) name is drawn as an outline, and differently with ".fill"."""
    if re.search(r"filled|inverse|^(fuelpump|ev\.charger)\.arrow", name) or not (name in _filled_names() or ON_PLATE.search(name)):
        return False
    if "split" not in name and re.search(r"half|third|quarter|inset", name):        # ".fill" is about that part, and the picture has it
        return False
    fn = getattr(resolve(name), "func", resolve(name))
    if getattr(fn, "__module__", "") == __name__+".makes" and not hasattr(fn, "alias"):       # pictures of devices
        return False
    return name not in SAME and _formed(resolve(name))


TWINS = [("leading", "left"), ("trailing", "right"), ("backward", "left"), ("forward", "right")]


def identity(name):
    """What a name draws, as something comparable: equal for names that show the same picture. Its form is left out."""
    name = plain(name)
    what = _identity(name)
    return what if isinstance(what, str) else (both_forms(name), what)


@lru_cache(None)
def _identity(name):
    if name in DRAWN:
        return DRAWN[name]
    if name in SAME:
        return SAME[name]
    if sg := flat(name):
        return sg[0].wkb, sg[1]
    fn = resolve(name)
    kw = fn.keywords
    if alias := getattr(fn.func, "alias", None):              # a family that only sends old names to new ones
        return _identity(plain(alias(name)))
    if "m" not in kw:
        return fn.func, *[_identity(plain(v)) if k == "name" or k == "mark" and v and resolve(v) else SHAPES[v][0].wkb if k == "shape" else v for k, v in sorted(kw.items())]
    twin = name
    for a, b in TWINS:
        twin = re.sub(rf"\b{a}(?=\b|half|third)|(?<=top){a}\b|(?<=bottom){a}\b", b, twin)
    other = resolve(twin) if twin in _plain_names() else None
    return fn.func, twin if isinstance(other, partial) and other.func is fn.func else name


@lru_cache(None)
def _plain_names():
    return {plain(n) for n in NAMES}


@lru_cache(None)
def _pictures():
    """The first name of every distinct picture."""
    out = {}
    for n in sorted(_plain_names(), key=lambda n: (len(n), n)):
        if resolve(n):
            out.setdefault(identity(n), n)
    return out


def picture(name):
    """Key of the picture a name shows: an emoji key, a desktop icon, or the first of the names that share it, with ".fill" for the filled form."""
    what = identity(name)
    if isinstance(what, tuple) and len(what) == 2 and isinstance(what[0], bool):
        formed, what = what
    if isinstance(what, str):
        return what if what in ICONS else key(what)
    return _pictures().get(identity(name), plain(name)) + (".fill" if filled(name) and both_forms(plain(name)) else "")


def _load():
    import importlib, sys, traceback
    for f in sorted(HERE.glob("*.py")):
        if f.stem not in ("__init__", "marks", "kit"):
            try:
                importlib.import_module(f"{__name__}.{f.stem}")
            except Exception:
                print(f"sf/{f.stem}.py does not load:", file=sys.stderr)
                traceback.print_exc(limit=-2)


_load()
