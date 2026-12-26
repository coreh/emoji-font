"""Licences. A kind of licence is a round sign, and each kind has a colour; a licence is a button like R1 on a game controller, in the
colour of its kind, with its short name on it. None of them is the logo of those who wrote the licence.
"""
from . import icon
from .kit import *
from emojikit.signs import plate, white_on

COLORS = {"permissive": "#0EA5E9", "weak": "#F59E0B", "copyleft": "#8B5CF6", "strong": "#6A2BD0", "public": "#10B981", "restricted": "#E0559C",
          "proprietary": "#56627F", "other": "#A1A1AA", "commons": "#3A3F58"}
BUTTON = union(rbox(-.96, -.7, .96, .7, .42), rbox(-.96, 0, .96, .7, .16))          # as r1.button.roundedbottom.horizontal in sf/


def flat(c, marks, color, shape):
    """The sign, its marks as (geometry, colour or None for white)."""
    m, ob, z = plate(c, COLORS[color], shape)
    for g, k in marks:
        m.slab(g, .07, white_on(COLORS[color]) if k is None else paint(k), z=z+.02, bevel=.03)
    return m


# ---------------------------------------------------------------- kinds

def c_letter(r=.36, w=.17, open_=48):
    return stroke(arc(0, 0, r, r, open_, 360-open_), w)


def ring(r, w):
    return ell(0, 0, r+w/2).difference(ell(0, 0, r-w/2))


def person():
    return union(ell(0, .36, .2), Polygon([*arc(0, -.5, .42, .56, 180, 0)]).buffer(.03))


def padlock(open_):
    bow = stroke([(-.24, 0), (-.24, .26), *arc(0, .28, .24, .26, 180, 0), (.24, .14 if open_ else 0)], .14)
    if open_:
        bow = moved(rotated(bow, 0), 0, .06)
    return union(rbox(-.42, -.52, .42, .1, .1), bow).difference(union(ell(0, -.15, .085), rbox(-.04, -.36, .04, -.15, .02)))


def reversed_c(**kw):
    return mirrored(c_letter(**kw))


def around():
    """An arrow around one part of a thing, the other parts left alone."""
    q = [rbox(x-.17, y-.17, x+.17, y+.17, .05) for x, y in ((.23, .23), (-.23, -.23), (.23, -.23))]
    return union(*q, ell(-.23, .23, .19))


def globe_marks(r=.58, w=.1):
    whole = ell(0, 0, r)
    return union(ring(r, w), rbox(-r, -w/2, r, w/2, 0), rbox(-w/2, -r, w/2, r, 0), ell(0, 0, r*.5, r).difference(ell(0, 0, r*.5-w*.9, r-w*.6))).intersection(whole.buffer(w))


def struck(g, r=.6, w=.13):
    bar = stroke([(-r*.72, r*.72), (r*.72, -r*.72)], w)
    return union(g.difference(bar.buffer(.07)), bar)


def arrows_round(r=.4, w=.15):
    """Two arrows in a circle, for licences that ask to share alike."""
    g = []
    for a in (0, 180):
        g.append(rotated(union(stroke(arc(0, 0, r, r, 160, 40), w), moved(rotated(poly((-.2, -.02), (.2, -.02), (0, .27), r=.02), 220), r*np.cos(np.radians(34)), r*np.sin(np.radians(34)))), a))
    return union(*g)


KINDS = {
    "permissive": ("permissive", lambda: padlock(True)),
    "weak-copyleft": ("weak", lambda: union(moved(reversed_c(r=.26, w=.14), 0, 0), *[stroke(arc(0, 0, .58, .58, a, a+34), .1) for a in range(5, 365, 60)])),
    "copyleft": ("copyleft", lambda: union(reversed_c(r=.27, w=.15), ring(.6, .1))),
    "strong-copyleft": ("strong", lambda: reversed_c(r=.42, w=.26, open_=44)),
    "public-domain": ("public", lambda: struck(union(c_letter(r=.27, w=.15), ring(.6, .1)))),
    "restricted": ("restricted", lambda: union(ring(.52, .16), rbox(-.3, -.08, .3, .08, .03))),
    "proprietary": ("proprietary", lambda: padlock(False)),
    "other": ("other", lambda: text("?", 0, 0, 1.0, bold=.02)),
    "cc": ("commons", lambda: text("cc", 0, .06, .66, 1.12, bold=.045)),
    # the conditions of Creative Commons
    "cc-attribution": ("permissive", person),
    "cc-share-alike": ("strong", arrows_round),
    "cc-noncommercial": ("restricted", lambda: union(text("$", 0, 0, .74, bold=.01), ring(.6, .1), stroke([(-.42, .42), (-.2, .2)], .1), stroke([(.2, -.2), (.42, -.42)], .1))),
    "cc-no-derivatives": ("restricted", lambda: union(rbox(-.42, .09, .42, .29, .04), rbox(-.42, -.29, .42, -.09, .04))),
}
for _n, (_k, _g) in KINDS.items():
    icon("license-"+_n)(lambda c, k=_k, g=_g: flat(c, [(g(), None)], k, ell(0, 0, .9)))


# ---------------------------------------------------------------- licences

def words(top, below=None):
    if not below:
        return text(top, 0, .04, .98 if len(top) < 3 else .82, 1.5, bold=.02)
    return union(text(top, 0, .28, .5, 1.5, bold=.016), text(below, 0, -.28, .44, 1.3 if len(below) > 3 else 1.1, bold=.012))


def feather():
    vane = blob((-.5, -.42), (-.44, -.02), (-.1, .36), (.6, .56), (.5, .14), (.2, -.2), (-.2, -.36))
    cut_ = union(stroke([(-.42, -.36), (.0, .02), (.36, .36)], .055), stroke([(.3, -.3), (.1, .02)], .05), stroke([(-.02, -.46), (-.12, -.14)], .05))
    return moved(union(vane.difference(cut_), stroke([(-.72, -.6), (-.42, -.36)], .09)), .06, .02, 1.0)


def squeezed():
    """A block between two arrows that press on it."""
    push = arrow([(-.8, 0), (-.56, 0)], .18, .52, .3)
    return union(push, mirrored(push), rbox(-.15, -.5, .15, .5, .06))


def crossed_page():
    sheet = poly((-.36, -.54), (.36, -.54), (.36, .3), (.12, .54), (-.36, .54), r=.05)
    return struck(sheet.difference(union(*[rbox(-.2, y-.035, .2, y+.035, .03) for y in (.16, -.04, -.24)])), .74, .13)


def open_book():
    leaf_ = lambda s: blob((s*.05, -.44), (s*.3, -.34), (s*.7, -.4), (s*.72, .4), (s*.34, .47), (s*.05, .36))
    lines_ = [stroke([(s*.2, y), (s*.56, y+.02)], .06) for s in (-1, 1) for y in (.2, .02, -.16)]
    return union(leaf_(-1), leaf_(1)).difference(union(*lines_))


def paint_board():
    g = blob((-.7, .02), (-.44, .44), (.1, .54), (.62, .32), (.68, -.04), (.36, -.12), (.2, -.26), (.24, -.48), (-.1, -.54), (-.52, -.4))
    return g.difference(union(ell(-.42, .1, .1), ell(-.12, .3, .1), ell(.26, .24, .1), ell(-.36, -.2, .1)))


def cloud_():
    return union(ell(-.2, .0, .16), ell(.02, .1, .22), ell(.24, .0, .15), rbox(-.3, -.15, .34, .02, .08))


def agpl():
    """The letters, sent out over a network."""
    return union(moved(text("AGPL", 0, 0, .62, 1.52, bold=.02), 0, -.1), stroke(arc(0, .2, .62, .3, 160, 20), .09))


def lgpl():
    """Only a part of it: the L is a cut-out."""
    box = rbox(-.78, -.4, -.36, .44, .09)
    return union(box.difference(text("L", -.57, .02, .56, .3, bold=.02)), text("GPL", .22, .02, .66, 1.06, bold=.02))


LICENSES = {
    "public": {"cc0": words("CC0"), "unlicense": crossed_page(), "wtfpl": words("WTF", "PL"), "0bsd": words("0BSD"), "mit-0": words("MIT-0"), "pddl": words("PDDL")},
    "permissive": {"mit": words("MIT"), "apache": feather(), "apache-2": union(moved(feather(), -.36, 0, .72), text("2", .5, .02, .78, bold=.02)), "bsd": words("BSD"), "bsd-2": words("BSD", "2"), "bsd-3": words("BSD", "3"),
                   "isc": words("ISC"), "zlib": squeezed(), "bsl": arrow([(0, -.5), (0, .04)], .24, .84, .46), "unicode": words("U+"), "x11": words("X11"), "ncsa": words("NCSA"), "psf": words("PSF"),
                   "postgresql": words("PG", "SQL"), "artistic": paint_board(), "cc-by": words("CC", "BY")},
    "weak": {"lgpl": lgpl(), "lgpl-2-1": words("LGPL", "2.1"), "lgpl-3": words("LGPL", "3"), "mpl": words("MPL"), "epl": words("EPL"), "cddl": words("CDDL"), "ofl": words("Aa"), "ms-pl": words("MS", "PL")},
    "strong": {"gpl": words("GPL"), "gpl-2": words("GPL", "2"), "gpl-3": words("GPL", "3"), "agpl": agpl(), "agpl-3": words("AGPL", "3"), "gfdl": open_book(), "eupl": words("EUPL"), "osl": words("OSL"),
               "cc-by-sa": words("CC", "BY-SA"), "odbl": words("ODbL")},
    "restricted": {"cc-by-nc": words("CC", "BY-NC"), "cc-by-nd": words("CC", "BY-ND"), "cc-by-nc-sa": words("BY-NC", "SA"), "cc-by-nc-nd": words("BY-NC", "ND"), "sspl": words("SSPL"), "busl": words("BUSL"),
                   "elastic": words("ELv2"), "fsl": words("FSL")},
    "proprietary": {"eula": words("EULA")},
}
for _k, _all in LICENSES.items():
    for _n, _g in _all.items():
        icon("license-"+_n)(lambda c, k=_k, g=_g: flat(c, [(moved(g, 0, .02, 1), None)], k, BUTTON))
