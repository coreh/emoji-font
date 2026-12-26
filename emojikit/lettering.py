"""Text as shapely outlines, from M PLUS Rounded 1c Black (Latin, digits, punctuation, Japanese)."""
from functools import lru_cache
from pathlib import Path

import numpy as np
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont
from shapely import affinity
from shapely.geometry import Polygon

from .shapes import union

FONT = Path(__file__).resolve().parent.parent/"assets/fonts/MPLUSRounded1c-Black.ttf"


@lru_cache(None)
def _font():
    f = TTFont(FONT)
    return f, f.getGlyphSet(), f.getBestCmap()


def _curve(p, n=8):
    t = np.linspace(0, 1, n+1)[1:, None]
    p = [np.array(q, float) for q in p]
    if len(p) == 3:
        return (1-t)**2*p[0] + 2*t*(1-t)*p[1] + t*t*p[2]
    return (1-t)**3*p[0] + 3*t*(1-t)**2*p[1] + 3*t*t*(1-t)*p[2] + t**3*p[3]


@lru_cache(None)
def _glyph(ch):
    f, gs, cmap = _font()
    name = cmap[ord(ch)]
    pen = DecomposingRecordingPen(gs)
    gs[name].draw(pen)
    rings, cur = [], []
    for op, a in pen.value:
        if op == "moveTo":
            cur = [a[0]]
        elif op == "lineTo":
            cur.append(a[0])
        elif op == "qCurveTo":
            pts = list(a)
            if pts[-1] is None:                       # TrueType contour without any on-curve point
                pts[-1] = tuple((np.array(pts[0])+np.array(pts[-2]))/2)
                cur = [pts[-1]]
            for i, off in enumerate(pts[:-1]):
                end = pts[-1] if i == len(pts)-2 else tuple((np.array(off)+np.array(pts[i+1]))/2)
                cur += map(tuple, _curve((cur[-1], off, end)))
        elif op == "curveTo":
            cur += map(tuple, _curve((cur[-1], *a)))
        elif op in ("closePath", "endPath") and len(cur) > 2:
            rings.append(cur)
    g = Polygon()
    for r in sorted((Polygon(r).buffer(0) for r in rings), key=lambda p: -p.area):
        g = g.symmetric_difference(r)
    return g, gs[name].width, f["head"].unitsPerEm


def text(s, x=0, y=0, h=1.0, w=None, gap=0.0, bold=0.0):
    """Outline of s centred on (x, y). h is the height of the inked box; w squeezes it to a maximum width.

    gap adds letter spacing (em), bold thickens (or, negative, thins) strokes in canvas units.
    """
    parts, pen = [], 0.0
    for ch in s:
        if ch == " ":
            pen += .3
            continue
        g, adv, em = _glyph(ch)
        parts.append(affinity.translate(affinity.scale(g, 1/em, 1/em, origin=(0, 0)), pen, 0))
        pen += adv/em + gap
    g = union(*parts)
    x0, y0, x1, y1 = g.bounds
    k = h/(y1-y0)
    kx = min(k, w/(x1-x0)) if w else k
    g = affinity.scale(affinity.translate(g, -(x0+x1)/2, -(y0+y1)/2), kx, k, origin=(0, 0))
    return affinity.translate(g.buffer(bold) if bold else g, x, y)
