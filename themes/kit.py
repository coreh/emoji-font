"""Drawing small interface parts exactly on the pixels: everything is measured in pixels at 1x and drawn at any scale."""
import numpy as np
from PIL import Image

SS = 4                                                   # samples per pixel and direction


def rgb(h):
    return np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], float)/255


def hexa(c):
    return "#%02X%02X%02X" % tuple(int(round(v*255)) for v in np.clip(c, 0, 1))


def mix(a, b, t):
    return hexa(rgb(a)*(1-t) + rgb(b)*t)


def lt(c, t): return mix(c, "#FFFFFF", t)
def dk(c, t): return mix(c, "#000820", t)


class Art:
    def __init__(self, w, h, k):
        self.w, self.h, self.k = w, h, k
        n = k*SS
        self.Y, self.X = np.meshgrid((np.arange(h*n)+.5)/n, (np.arange(w*n)+.5)/n, indexing="ij")
        self.c, self.a = np.zeros((h*n, w*n, 3)), np.zeros((h*n, w*n))

    # -------- shapes: arrays from 0 to 1
    def rr(self, x0, y0, x1, y1, r=0):
        """Rectangle; r is one radius or those of the corners top left, top right, bottom right, bottom left."""
        X, Y = self.X, self.Y
        m = (X > x0) & (X < x1) & (Y > y0) & (Y < y1)
        tl, tr, br, bl = r if isinstance(r, tuple) else (r,)*4
        for q, cx, cy, sx, sy in ((tl, x0, y0, 1, 1), (tr, x1, y0, -1, 1), (br, x1, y1, -1, -1), (bl, x0, y1, 1, -1)):
            if q > 0:
                u, v = (X-cx)*sx, (Y-cy)*sy
                m &= ~((u < q) & (v < q) & ((u-q)**2 + (v-q)**2 > q*q))
        return m.astype(float)

    def ring(self, x0, y0, x1, y1, r=0, w=1):
        inner = tuple(max(q-w, 0) for q in r) if isinstance(r, tuple) else max(r-w, 0)
        return self.rr(x0, y0, x1, y1, r) - self.rr(x0+w, y0+w, x1-w, y1-w, inner)

    def disc(self, x, y, r):
        return ((self.X-x)**2 + (self.Y-y)**2 < r*r).astype(float)

    def line(self, pts, w):
        d = np.full(self.X.shape, 1e9)
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            ux, uy = bx-ax, by-ay
            t = np.clip(((self.X-ax)*ux + (self.Y-ay)*uy)/max(ux*ux+uy*uy, 1e-9), 0, 1)
            d = np.minimum(d, np.hypot(self.X-ax-t*ux, self.Y-ay-t*uy))
        return (d < w/2).astype(float)

    def poly(self, *p):
        """Convex outline, clockwise as seen."""
        m = np.ones(self.X.shape, bool)
        for (ax, ay), (bx, by) in zip(p, p[1:]+p[:1]):
            m &= (bx-ax)*(self.Y-ay) - (by-ay)*(self.X-ax) > 0
        return m.astype(float)

    def glow(self, x, y, rx, ry):
        return np.clip(1 - np.hypot((self.X-x)/rx, (self.Y-y)/ry), 0, 1)**1.4

    # -------- colours
    def ramp(self, stops, a, b, t):
        t = (t-a)/(b-a)
        p = [s[0] for s in stops]; q = np.array([rgb(s[1]) for s in stops])
        return np.stack([np.interp(t, p, q[:, i]) for i in range(3)], -1)

    def down(self, y0, y1, *stops): return self.ramp(_even(stops), y0, y1, self.Y)
    def across(self, x0, x1, *stops): return self.ramp(_even(stops), x0, x1, self.X)
    def slant(self, *stops): return self.ramp(_even(stops), 0, self.w+self.h, self.X+self.Y)

    # -------- painting
    def put(self, mask, color, op=1.0):
        c = rgb(color) if isinstance(color, str) else color
        m = np.clip(mask*op, 0, 1)
        a = m + self.a*(1-m)
        with np.errstate(invalid="ignore", divide="ignore"):
            self.c = np.where(a[..., None] > 0, (c*m[..., None] + self.c*(self.a*(1-m))[..., None])/np.maximum(a, 1e-9)[..., None], 0)
        self.a = a
        return self

    def cut(self, mask):
        self.a = self.a*(1-mask)
        return self

    def image(self):
        n = SS
        H, W = self.h*self.k, self.w*self.k
        a = self.a.reshape(H, n, W, n)
        p = (self.c*self.a[..., None]).reshape(H, n, W, n, 3).mean((1, 3))
        a = a.mean((1, 3))
        c = np.where(a[..., None] > 0, p/np.maximum(a, 1e-9)[..., None], 0)
        return Image.fromarray((np.dstack([c, a]).clip(0, 1)*255 + .5).astype(np.uint8), "RGBA")


def _even(stops):
    """Colours, or (position, colour)."""
    if isinstance(stops[0], tuple):
        return stops
    return [(i/(len(stops)-1), s) for i, s in enumerate(stops)]


def stretch(im, w, h, cut, k=1):
    """A nine-slice drawn w by h (at 1x); cut: top, right, bottom, left."""
    t, r, b, l = (v*k for v in cut)
    w, h = w*k, h*k
    out = Image.new("RGBA", (w, h))
    xs, ys = ((0, l, 0, l), (l, im.width-r, l, w-r), (im.width-r, im.width, w-r, w)), ((0, t, 0, t), (t, im.height-b, t, h-b), (im.height-b, im.height, h-b, h))
    for y0, y1, Y0, Y1 in ys:
        for x0, x1, X0, X1 in xs:
            if x1 > x0 and y1 > y0 and X1 > X0 and Y1 > Y0:
                out.paste(im.crop((x0, y0, x1, y1)).resize((X1-X0, Y1-Y0), Image.BILINEAR if (y1-y0, x1-x0) != (Y1-Y0, X1-X0) else 0), (X0, Y0))
    return out
