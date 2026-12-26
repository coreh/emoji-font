"""What is printed on the front of the cards: ink on paper, so drawn as vectors. The figures come from assets/cards (CC0), the rest is ours."""
import io
import json
import re
from pathlib import Path

from emoji.activities import SUITS
from emojikit.shapes import *

ART = Path(__file__).resolve().parent.parent/"assets/cards"
W, H = 710, 960
LETTERS = json.loads((ART/"ranks.json").read_text())
RED, BLACK = ("#F0503A", "#D8281C"), ("#3B3D50", "#1D1E29")            # ink from top to bottom of a mark
INK = {"spades": BLACK, "hearts": RED, "diamonds": RED, "clubs": BLACK}
RANKS = ("a", *map(str, range(2, 11)), "j", "q", "k")
L, M, R_ = 218, 355, 492
Y = lambda v: 480-v*368
ROWS = {2: [(M, 1)], 3: [(M, 1), (M, 0)], 4: [(L, 1), (R_, 1)], 5: [(L, 1), (R_, 1), (M, 0)], 6: [(L, 1), (R_, 1), (L, 0), (R_, 0)],
        7: [(L, 1), (R_, 1), (L, 0), (R_, 0), (M, .5)], 8: [(L, 1), (R_, 1), (L, 0), (R_, 0), (M, .5), (M, -.5)],
        9: [(L, 1), (R_, 1), (L, 1/3), (R_, 1/3), (M, 0)], 10: [(L, 1), (R_, 1), (L, 1/3), (R_, 1/3), (M, 2/3)]}


def _spade():
    lobe = blob((0, 1.02), (.2, .68), (.62, .26), (.86, -.12), (.8, -.46), (.5, -.6), (.2, -.48), (.05, -.3), (0, -.2), (-.05, -.3), (-.2, -.48), (-.5, -.6), (-.8, -.46), (-.86, -.12), (-.62, .26), (-.2, .68))
    return union(lobe, _foot())


def _foot():
    side = spline([(.05, -.2), (.09, -.6), (.2, -.86), (.38, -1.0)])
    return Polygon([*side, *[(-x, y) for x, y in side[::-1]]])


def _diamond():
    q = [np.array(p, float) for p in ((0, 1.03), (.72, 0), (0, -1.03), (-.72, 0))]
    pts = []
    for a, b in zip(q, q[1:]+q[:1]):
        t = np.linspace(0, 1, 16, endpoint=False)[:, None]
        pts += list((1-t)**2*a + 2*t*(1-t)*(a+b)/2*.86 + t*t*b)
    return Polygon(pts)


SHAPE = dict(spades=_spade(), hearts=affinity.scale(SUITS["heart"](), .98, 1.05, origin=(0, 0)), diamonds=_diamond(),
             clubs=union(ell(0, .5, .46), ell(-.47, -.18, .46), ell(.47, -.18, .46), ell(0, .06, .24), _foot()))


def path(g):
    out = []
    for p in getattr(g, "geoms", [g]):
        for ring in (p.exterior, *p.interiors):
            out.append("M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in ring.coords[:-1]) + "Z")
    return "".join(out)


def put(g, x, y, s, turned=False):
    """A shape with y up, placed on the card, whose y points down."""
    g = affinity.scale(g, -s if turned else s, s if turned else -s, origin=(0, 0))
    return path(affinity.translate(g, x, y))


class Sheet:
    def __init__(self):
        self.defs, self.body = [], []

    def ink(self, d, colors, y0, y1):
        n = f"g{len(self.defs)}"
        self.defs.append(f'<linearGradient id="{n}" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="{y0:.1f}" y2="{y1:.1f}"><stop offset="0" stop-color="{colors[0]}"/><stop offset="1" stop-color="{colors[1]}"/></linearGradient>')
        self.body.append(f'<path fill-rule="evenodd" fill="url(#{n})" d="{d}"/>')

    def pip(self, suit, x, y, h, turned=False):
        self.ink(put(SHAPE[suit], x, y, h/2, turned), INK[suit], y-h/2, y+h/2)

    def corners(self, rank, suit):
        """Rank and suit in the upper left corner, and the same upside down in the lower right."""
        n = f"r{len(self.defs)}"
        self.defs.append(f'<linearGradient id="{n}" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="-500" y2="500"><stop offset="0" stop-color="{INK[suit][0]}"/><stop offset="1" stop-color="{INK[suit][1]}"/></linearGradient>')
        for t in (False, True):
            x, y = (54, 74) if not t else (W-54, H-74)
            k = -.094 if t else .094
            for d in LETTERS[rank]:
                self.body.append(f'<path transform="translate({x} {y}) scale({k})" d="{d}" fill="none" stroke="url(#{n})" stroke-width="88" stroke-linecap="square" stroke-miterlimit="1.5"/>')
            self.pip(suit, x, 166 if not t else H-166, 64, t)

    def svg(self, w=W, h=H):
        return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{w}" height="{h}"><defs>{"".join(self.defs)}</defs>{"".join(self.body)}</svg>'


def raster(svg, w, h):
    import cairosvg
    from PIL import Image
    return Image.open(io.BytesIO(cairosvg.svg2png(bytestring=svg.encode(), output_width=w, output_height=h))).convert("RGBA")


PALETTE = {"#44F": "#4A80E0", "#FC4": "#F8C63C", "red": "#E8402E", "black": "#232430"}
PANEL = (103, 82, 504, 796)                              # x, y, width, height on the card


def figure(suit, rank, k):
    """The double figure of a court card without the marks around it, at k times the card's units."""
    t = (ART/f"{rank}{suit[0]}.svg".upper().replace(".SVG", ".svg")).read_text()
    big = re.findall(r'<use [^>]*height="55\.68"[^>]*/>|<use [^>]*height="55\.68"[^>]*></use>', t)
    where = [float(re.search(r'\bx="([-\d.]+)"', big[0])[1])+27.84, float(re.search(r'\by="([-\d.]+)"', big[0])[1])+27.84]
    t = re.sub(r'<use [^>]*height="(55\.68|32|26\.769)"[^>]*?(/>|></use>)', "", t)
    t = re.sub(r'<rect width="239"[^>]*?(/>|></rect>)', "", t)
    t = re.sub(r'stroke="#44F"', 'stroke="#2C3C8C"', t)
    t = re.sub(r'(fill|stroke)="(#44F|#FC4|red|black)"', lambda m: f'{m[1]}="{PALETTE[m[2]]}"', t)
    t = re.sub(r'viewBox="-120 -168 240 336"', 'viewBox="-83 -131 166 262"', t, count=1)
    t = re.sub(r' (height="3\.5in"|width="2\.5in"|preserveAspectRatio="none")', "", t.split("<defs>")[0]) + "<defs>" + t.split("<defs>", 1)[1]
    t = t.replace("<svg ", '<svg preserveAspectRatio="none" ', 1)
    return raster(t, round(PANEL[2]*k), round(PANEL[3]*k)), where


MARGIN = .94                                            # the print stays clear of the edge and the round corners


def printed(im):
    """The print, a little smaller, in the middle of the card."""
    from PIL import Image
    out = Image.new("RGBA", im.size)
    small = im.convert("RGBa").resize((round(im.width*MARGIN), round(im.height*MARGIN)), Image.LANCZOS).convert("RGBA")
    out.paste(small, ((im.width-small.width)//2, (im.height-small.height)//2))
    return out


def face(suit, rank, k=1.0):
    """The print of one card as an RGBA picture of 710k x 960k pixels, clear where there is no ink."""
    from PIL import Image
    s, n = Sheet(), RANKS.index(rank)+1
    s.corners(rank, suit)
    under = None
    if n > 10:
        under, (px, py) = figure(suit, rank, k)
        for t in (1, -1):
            s.pip(suit, W/2+t*np.sign(px)*178, H/2+t*np.sign(py)*322, 126, t < 0)
    elif n == 1:
        big = {"spades": 560}.get(suit, 330)
        s.pip(suit, M, H/2, big)
        if suit == "spades":
            g = SHAPE[suit]
            s.body.append(f'<path fill="none" stroke="#fff" stroke-width="7" d="{put(g.buffer(-.075), M, H/2, big/2)}"/>')
            for x, y, h, tn in ((0, .16, .3, False), (-.4, -.2, .17, False), (.4, -.2, .17, False)):
                s.body.append(f'<path fill="#fff" d="{put(SHAPE["spades"], M+x*big/2, H/2-y*big/2, h*big/2, tn)}"/>')
            curl = [stroke(spline(p), .03, .8) for k_ in (1, -1) for p in ([(k_*.06, -.12), (k_*.2, -.3), (k_*.4, -.42), (k_*.6, -.36), (k_*.66, -.2), (k_*.56, -.1)], [(k_*.1, .5), (k_*.26, .36), (k_*.46, .22), (k_*.56, .06), (k_*.44, .02)])]
            s.body.append(f'<path fill="#fff" d="{put(union(*curl), M, H/2, big/2)}"/>')
    else:
        for x, v in ROWS[n]:
            s.pip(suit, x, Y(v), 150, v < 0)
            if v and (x, -v) not in ROWS[n]:
                s.pip(suit, x, Y(-v), 150, v > 0)
    im = Image.new("RGBA", (round(W*k), round(H*k)))
    if under:
        im.paste(under, (round(PANEL[0]*k), round(PANEL[1]*k)))
    im.alpha_composite(raster(s.svg(), *im.size))
    return printed(im)


LETTERS.update(o=["M-175 -285A175 175 0 0 1 175 -285L175 285A175 175 0 0 1 -175 285Z"], r=["M-285 460L-85 460M-185 460L-185 -460M-285 -460L0 -460A235 235 0 0 1 0 10L-185 10M0 10L180 460M110 460L285 460"],
               e=["M-185 -460L-185 460M-285 -460L225 -460L225 -300M-285 460L225 460L225 300M-185 0L70 0M70 -110L70 110"])


def joker(picture, color, k=1.0):
    """The jester in the middle, his title down the corners."""
    from PIL import Image
    s = Sheet()
    ink = RED if color == "red" else BLACK
    s.defs.append(f'<linearGradient id="j" gradientUnits="userSpaceOnUse" x1="0" x2="0" y1="-500" y2="500"><stop offset="0" stop-color="{ink[0]}"/><stop offset="1" stop-color="{ink[1]}"/></linearGradient>')
    for i, ch in enumerate("joker"):
        for t in (1, -1):
            for d in LETTERS[ch]:
                s.body.append(f'<path transform="translate({W/2-t*(W/2-50)} {H/2-t*(H/2-64-i*74)}) scale({.06*t})" d="{d}" fill="none" stroke="url(#j)" stroke-width="96" stroke-linecap="square" stroke-miterlimit="1.5"/>')
    im = raster(s.svg(), round(W*k), round(H*k))
    picture = picture.crop(picture.getbbox())
    w = round(520*k)
    h = round(w*picture.height/picture.width)
    im.alpha_composite(picture.resize((w, h), Image.LANCZOS), ((im.width-w)//2, (im.height-h)//2))
    return printed(im)


NAMES = {f"{s}-{r}": (s, r) for s in SHAPE for r in RANKS}
