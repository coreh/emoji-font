"""Kinds of files: one white page with a picture that says what is in it. Each is drawn twice, "name@small" being the plainer one for 16 to 24 pixels."""
from emojikit.palette import shiny
from . import ALIAS, icon
from .kit import *

BLUE, RED, GREEN, GOLD, GREY = "#2F6FDC", "#E23B2E", "#3FA24E", "#F2B32A", "#A3AECB"
Z = .09


def kind(names):
    """Register a drawing fn(c, small) under the first of the names; the others are links to it."""
    first, *rest = names.split()

    def deco(fn):
        icon(first)(lambda c: fn(c, False))
        icon(first+"@small")(lambda c: fn(c, True))
        ALIAS.update({n: first for n in rest})
        return fn
    return deco


def sheet_of(c, marks, small):
    return page(c, marks or [(rbox(-.6, -.8, -.59, -.79, 0), "#FFFFFF")], amount=.62 if small else .5)


def print_lines(y, n, gap=.17, w=1.0, x=-.5, color=GREY, short=.6):
    return [(rbox(x, y-i*gap-.032, x+(w if i < n-1 else w*short), y-i*gap+.032, .025), color) for i in range(n)]


kind("unknown application-octet-stream")(lambda c, small: sheet_of(c, None, small))


@kind("""application-zip application-x-zip application-x-archive application-x-tar application-x-compressed-tar application-x-bzip-compressed-tar
         application-x-bzip2-compressed-tar application-x-xz-compressed-tar application-x-zstd-compressed-tar application-gzip application-x-bzip application-x-bzip2
         application-x-xz application-zstd application-x-7z-compressed application-vnd.rar application-x-rar application-vnd.ms-cab-compressed""")
def archive(c, small):
    w, n, h = (.3, 5, .1) if small else (.2, 8, .04)
    ys = np.linspace(.8, -.04, n)
    teeth = [rbox(x-w*.56, y-h*.8, x+w*.56, y+h*.8, .015) for i, y in enumerate(ys) for x in ((-w*.34,) if i % 2 else (w*.34,))]
    at = 0 if small else -.2                                 # clear of the folded corner
    m = sheet_of(c, [(rbox(at-w, -.12, at+w, .9, .001), BLUE)], small)
    m.slab(moved(union(*teeth), at), .05, shiny("steel", .5), z=.05, bevel=.014)
    k = 1.45 if small else 1.0
    pull = union(rbox(-.15*k, -.26*k, .15*k, .04, .06), rbox(-.09*k, -.6*k, .09*k, -.2*k, .06)).difference(ell(0, -.48*k, .04*k))
    m.slab(moved(pull, at), .1, shiny("gold", .5), z=Z, bevel=.035)


@kind("application-pdf")
def pdf(c, small):
    m = sheet_of(c, None if small else [*print_lines(.5, 2, w=.62), *print_lines(-.5, 2)], small)
    m.slab(text("PDF", 0, -.12 if small else .02, .62 if small else .46, 1.22 if small else 1.06, bold=.02), .1, paint(RED), z=Z, bevel=.03)


@kind("text-markdown")
def markdown(c, small):
    m = sheet_of(c, None if small else [*print_lines(.5, 2, w=.62), *print_lines(-.52, 2)], small)
    k, y = (1.18, -.1) if small else (1, 0)
    m.slab(moved(union(text("M", -.24, 0, .46, .56, bold=.015), stroke([(.32, .2), (.32, -.12)], .13), poly((.12, -.04), (.52, -.04), (.32, -.27), r=.015)), 0, y, k), .1, paint("#3A4570"), z=Z, bevel=.03)


@kind("application-rtf text-rtf")
def rich_text(c, small):
    if small:
        sheet_of(c, [(rbox(-.5, -.66, .5, -.54, .04), GREY)], small).slab(text("A", 0, .04, .92), .1, paint(BLUE), z=Z, bevel=.035)
        return
    m = sheet_of(c, [*print_lines(.5, 1, w=.0), *[(rbox(.14, y-.032, .5, y+.032, .025), GREY) for y in (.18, .01, -.16)], (rbox(-.5, -.392, .5, -.328, .025), "#F08A3C"), *print_lines(-.53, 2)], small)
    m.slab(text("A", -.2, .1, .62), .1, paint(BLUE), z=Z, bevel=.035)


@kind("text-x-source text-rust text-x-csrc text-x-c++src text-x-python text-x-go text-x-java text-javascript")
def source(c, small):
    rows = [(-.5, .2, "#8A5CD0"), (-.34, .34, BLUE), (-.34, .1, GREEN), (-.18, .3, "#F08A3C"), (-.34, .06, BLUE), (-.5, -.24, "#8A5CD0")]
    m = sheet_of(c, None if small else [(rbox(a, .5-i*.075-.0, a+.01, .5-i*.075+.01, 0), "#FFFFFF") for i, (a, *_ ) in enumerate(rows)], small)
    brace = union(text("{", -.27, 0, .9), text("}", .27, 0, .9)) if small else None
    if small:
        m.slab(moved(brace, 0, -.08, 1.18), .1, paint(BLUE), z=Z, bevel=.03)
        return
    for i, (a, b, k) in enumerate(rows):
        y = .5 - i*.215
        m.slab(rbox(a, y-.05, b, y+.05, .05), .05, paint(k), z=.05, bevel=.018)
        if i in (1, 3):
            m.slab(rbox(b+.08, y-.05, min(b+.3, .54), y+.05, .05), .05, paint(GREY), z=.05, bevel=.018)


@kind("text-css")
def css(c, small):
    m = sheet_of(c, None if small else print_lines(.5, 1, w=.5, short=1), small)
    m.slab(text("#", 0, .06 if small else .08, .86 if small else .56, bold=.01), .1, paint(BLUE), z=Z, bevel=.03)
    if not small:
        for x, k in ((-.42, RED), (-.14, GOLD), (.14, GREEN), (.42, "#8A5CD0")):
            m.slab(rbox(x-.115, -.7, x+.115, -.47, .05), .08, paint(k), z=.06, bevel=.03)
    else:
        for x, k in ((-.36, RED), (0, GOLD), (.36, GREEN)):
            m.slab(rbox(x-.16, -.78, x+.16, -.5, .05), .08, paint(k), z=.06, bevel=.03)


def cog(r, n=8, hole=.36):
    return union(ell(0, 0, r*.76), *[rotated(poly((-r*.2, r*.6), (r*.2, r*.6), (r*.14, r), (-r*.14, r), r=r*.04), i*360/n) for i in range(n)]).difference(ell(0, 0, r*hole))


@kind("application-json application-toml application-yaml application-xml text-x-makefile")
def settings_file(c, small):
    m = sheet_of(c, None if small else [*print_lines(.5, 2, w=.62), (rbox(-.5, -.532, .06, -.468, .025), GREY), (rbox(-.5, -.702, -.1, -.638, .025), GREY)], small)
    m.slab(moved(cog(.62 if small else .42), 0, -.1 if small else -.08), .12, paint("#7383AE"), z=Z, bevel=.04)


@kind("text-csv")
def table(c, small):
    xs, ys = (np.linspace(-.52, .52, 4), np.linspace(-.66, .34, 4)) if small else (np.linspace(-.54, .54, 4), np.linspace(-.68, .44, 6))
    t = .03 if small else .013
    grid = union(*[rbox(x-t, ys[0]-t, x+t, ys[-1]+t, 0) for x in xs], *[rbox(xs[0]-t, y-t, xs[-1]+t, y+t, 0) for y in ys])
    head = rbox(xs[0], ys[-2], xs[-1], ys[-1], .001)
    m = sheet_of(c, [(head, GREEN), (grid, "#4F8F60" if small else "#7FA08A")], small)
    comma = lambda x, y, s: moved(union(ell(0, .02, .05), poly((.05, .02), (.03, -.08), (-.05, -.13), (.0, -.02), r=.004)), x, y, s)
    s = 1.7 if small else .85
    m.slab(union(*[comma((a+b)/2, (p+q)/2+.03, s) for a, b in zip(xs, xs[1:]) for p, q in list(zip(ys, ys[1:]))[:-1]]), .06, paint("#3A4570"), z=.06, bevel=.02)


@kind("image-svg+xml")
def vector(c, small):
    m = sheet_of(c, None, small)
    P = [np.array(p) for p in ((-.46, -.52), (-.4, .42), (.36, -.7), (.44, .22))]
    t = np.linspace(0, 1, 40)[:, None]
    curve_ = (1-t)**3*P[0] + 3*t*(1-t)**2*P[1] + 3*t*t*(1-t)*P[2] + t**3*P[3]
    w = .13 if small else .085
    if not small:
        m.slab(union(stroke([P[0], P[1]], .03), stroke([P[3], P[2]], .03)), .04, paint(GREY), z=.05, bevel=.012)
        for p in P[1:3]:
            m.slab(ell(*p, .075), .09, paint("#F08A3C"), z=.07, bevel=.03)
    m.slab(stroke(curve_, w), .08, paint(BLUE), z=.07, bevel=.03)
    for p in (P[0], P[3]):
        q = .14 if small else .095
        m.slab(rbox(p[0]-q, p[1]-q, p[0]+q, p[1]+q, .02), .1, paint("#3A4570"), z=.1, bevel=.025)
        if not small:
            m.slab(rbox(p[0]-q*.55, p[1]-q*.55, p[0]+q*.55, p[1]+q*.55, .012), .04, "white", z=.15, bevel=.012)


@kind("model-gltf-binary model-gltf+json model-obj model-stl")
def model(c, small):
    m = sheet_of(c, None, small)
    s, y = (.5, -.1) if small else (.46, -.06)
    hexa = [np.array((s*np.sin(np.radians(a)), y+s*np.cos(np.radians(a))*1.02)) for a in range(0, 360, 60)]
    o = np.array((0, y))
    w = .12 if small else .06
    if not small:
        m.slab(union(*[stroke([o, hexa[i]], .028) for i in (0, 2, 4)]), .04, paint("#A9C2F0"), z=.045, bevel=.012)
    m.slab(union(*[stroke([a, b], w) for a, b in zip(hexa, hexa[1:]+hexa[:1])], *[stroke([o, hexa[i]], w) for i in (1, 3, 5)]), .08, paint(BLUE), z=.075, bevel=.026)
    if not small:
        for p in (*hexa, o):
            m.ball(*p, .1, (.058, .058, .045), paint("#F08A3C"))


@kind("application-vnd.sqlite3 application-x-sqlite3")
def database(c, small):
    sheet_of(c, None, small)
    m = Gear(c, 0, -.12 if small else -.08, .34, (26, 0, 0), 1.18 if small else 1.0)
    n = 2 if small else 3
    h = .92/n
    for i in range(n):
        y = -.46 + i*h
        m.lathe([(.42, y+.02), (.42, y+h-.05)], paint(BLUE), bevel=.03)
        if i:
            m.lathe([(.385, y-.05), (.385, y+.03)], paint("#A9C2F0"), bevel=.004)
        if not small:
            m.ball(.2, y+h*.46, .37, (.032, .032, .02), "sun" if i else shiny("green", .5))
    m.lathe([(.36, .4), (.36, .425)], paint("#A9C2F0"), bevel=.01)


@kind("application-epub+zip")
def ebook(c, small):
    m = sheet_of(c, None if small else print_lines(.5, 2, w=.62), small)
    k, y = (1.12, -.12) if small else (1.0, -.16)
    for q, mat, z in ((1.0, BLUE, .05), (.9, None, .1)):
        for s in (-1, 1):
            g = blob((0, -.36), (s*.2, -.27), (s*.5, -.33), (s*.53, -.3), (s*.53, .26), (s*.5, .3), (s*.2, .36), (s*.03, .27), (0, .24))
            m.slab(moved(affinity.scale(g, q, q, origin=(0, 0)), 0, y + (0 if q == 1 else .02), k), .08, paint(mat) if mat else "white", z=z, bevel=.028)
    if small:
        m.slab(rbox(-.035, y-.36, .035, y+.32, .02), .05, paint("#2A58B0"), z=.15, bevel=.015)
        return
    m.slab(union(*[stroke(spline([(s*.1, y+.17-i*.12), (s*.26, y+.21-i*.12), (s*.42, y+.17-i*.12)]), .032) for s in (-1, 1) for i in range(4)]), .03, paint(GREY), z=.142, bevel=.008)
    m.slab(poly((.2, y+.32), (.32, y+.32), (.32, y-.02), (.26, y+.05), (.2, y-.02)), .04, paint(RED), z=.16, bevel=.012)


@kind("application-x-cd-image application-x-apple-diskimage application-x-raw-disk-image")
def disk_image(c, small):
    sheet_of(c, None if small else print_lines(.5, 2, w=.5), small)
    draw(c, "💿", 0, -.12 if small else -.16, .66 if small else .5, .2)


@kind("application-x-x509-ca-cert application-pgp-keys")
def certificate_file(c, small):
    m = sheet_of(c, None if small else [*print_lines(.5, 3, w=.62), *print_lines(-.55, 2, w=.4)], small)
    seal(m, *((0, .0, .52) if small else (.14, -.14, .37)), plain=small)


def seal(m, x, y, r, z=.1, plain=False):
    """Gold rosette with two ribbon ends."""
    for s, a in ((-1, 16), (1, -16)):
        tail = poly((-.3, 0), (.3, 0), (.3, -1.55), (0, -1.25), (-.3, -1.55), r=.02)
        m.slab(moved(rotated(tail, -a), x+s*r*.28, y-r*.35, r*.8), .05, paint(RED), z=z-.03, bevel=.018)
    n = 10 if plain else 16
    m.slab(moved(star(0, 0, 1.06, .88, n, soft=.03), x, y, r), .1, shiny("gold", .45), z=z+.02, bevel=.035)
    m.slab(ell(x, y, r*.66), .06, paint("#FFE08A"), z=z+.07, bevel=.02)
    m.slab(star(x, y, r*.46, r*.2, 5, soft=.01), .05, paint("#E08A1E"), z=z+.1, bevel=.018)


@kind("text-calendar")
def calendar_file(c, small):
    m = sheet_of(c, None if small else print_lines(.52, 1, w=.5, short=1), small)
    s, y = (.54, -.1) if small else (.44, -.14)
    m.slab(rbox(-s, y-s, s, y+s, .07), .1, "white", z=.07, bevel=.03)
    m.slab(rbox(-s, y+s*.38, s, y+s, .07), .12, paint(RED), z=.08, bevel=.035)
    for k in (-1, 1):
        m.slab(rbox(k*s*.5-.045, y+s*.84, k*s*.5+.045, y+s*1.2, .04), .12, shiny("steel", .5), z=.12, bevel=.03)
    n, g = (3, .3) if small else (4, .2)
    cells_ = [(i, j) for i in range(n) for j in range(2 if small else 3)]
    q = .085 if small else .06
    for i, j in cells_:
        x, v = (i-(n-1)/2)*g, y+s*.1-j*(g*1.0)
        m.slab(rbox(x-q, v-q, x+q, v+q, .02), .04, paint(BLUE if (i, j) == (1, 1) else "#BCC7E2"), z=.125, bevel=.014)


@kind("text-vcard")
def card_file(c, small):
    m = sheet_of(c, None if small else [*print_lines(.5, 2, w=.5), *print_lines(-.6, 1, w=.7, short=1)], small)
    if small:
        m.slab(ell(0, .16, .23), .14, paint(BLUE), z=Z, bevel=.06)
        m.slab(Polygon([*arc(0, -.62, .48, .5, 180, 0), (.48, -.64), (-.48, -.64)]).buffer(.03), .14, paint(BLUE), z=Z, bevel=.06)
        return
    m.slab(rbox(-.54, -.44, .54, .22, .06), .08, paint("#DCE6FA"), z=.06, bevel=.028)
    m.slab(ell(-.27, .02, .115), .1, paint(BLUE), z=.12, bevel=.04)
    m.slab(Polygon([*arc(-.27, -.34, .2, .21, 180, 0)]).buffer(.012), .1, paint(BLUE), z=.12, bevel=.04)
    for y, w in ((.05, .4), (-.09, .32), (-.23, .4)):
        m.slab(rbox(.04, y-.033, .04+w, y+.033, .03), .03, paint("#8E9CC2"), z=.11, bevel=.01)


@kind("application-x-ms-dos-executable application-x-msi")
def windows_program(c, small):
    m = sheet_of(c, None, small)
    s, y, g = (.52, -.1, .06) if small else (.47, -.08, .045)
    m.slab(rbox(-s-.06, y-s-.06, s+.06, y+s+.06, .06), .1, paint("#C9D5EF"), z=.06, bevel=.035)
    for i in (-1, 1):
        for j in (-1, 1):
            m.slab(rbox(min(i*g, i*s), y+min(j*g, j*s), max(i*g, i*s), y+max(j*g, j*s), .03), .06, shiny(paint(BLUE), .35), z=.1, bevel=.022)
    if not small:                                              # a glimmer on the panes
        m.slab(union(*[stroke([(x-.12, v-.12), (x+.1, v+.1)], .035) for x in (-.27, .24) for v in (y-.24, y+.26)]), .02, "white", z=.135, bevel=.006)


@kind("application-x-sharedlib")
def library_file(c, small):
    m = sheet_of(c, None if small else print_lines(.52, 1, w=.5, short=1), small)
    s = 1.12 if small else .92
    g = union(rbox(-.38, -.38, .38, .38, .05), ell(0, .46, .15), ell(.46, 0, .15)).difference(union(ell(0, -.31, .15), rbox(-.07, -.4, .07, -.3, .01), ell(-.31, 0, .15), rbox(-.4, -.07, -.3, .07, .01)))
    m.slab(moved(g, -.04, -.16, s), .13, paint(GREEN), z=Z, bevel=.045)


@kind("text-x-copying")
def licence(c, small):
    marks = [(rbox(-.5, .36, .24, .46, .04), GREY)] if small else [(text("§", -.0, .52, .26), "#3A4570"), *print_lines(.22, 3, .15, short=1), *print_lines(-.24, 3, .15, w=.44, short=1)]
    m = sheet_of(c, marks, small)
    seal(m, *((.08, -.12, .46) if small else (.27, -.36, .29)), plain=small)
