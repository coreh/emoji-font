"""Buttons, signs and cloth flags shared by the symbols and flags."""
import io
import math

import bpy
import numpy as np

from .palette import tint
from .props import Model
from .shapes import *

# Sign colours, in the set's palette but deeper: faces towards the camera render lighter, and white marks need contrast.
SIGN = {"blue": "#3F7BDC", "royal": "#1F4AC4", "slate": "#6379B0", "red": "#CE1C12", "orange": "#F06C00", "green": "#268A3C",
        "purple": "#7A3CC2", "grey": "#8C98B8", "yellow": "#FFCF24", "dark": "#2A2A34", "pink": "#F47E94", "white": "#E9EDF8",
        "indigo": "#444AA8", "brown": "#7E4522", "gold": "#F0A60C"}


def one_blue():
    """Icons stand side by side in lists and toolbars: there every blue sign has the same blue. Emoji keep their shades."""
    SIGN.update(royal=SIGN["blue"], slate=SIGN["blue"], indigo=SIGN["blue"])


def _mix(a, b, k):
    return "#" + "".join(f"{round(int(a[i:i+2], 16)*(1-k) + int(b[i:i+2], 16)*k):02X}" for i in (1, 3, 5))


def paint(color):
    """Saturated shaded material for a sign colour or hex; "white" is the soft palette white."""
    if color == "white":
        return "white"
    body = SIGN.get(color, color)
    return tint(body, light=_mix(body, "#FFFFFF", .3))


def white_on(color):
    """White whose shade and outline take the colour of the plate it sits on."""
    body = SIGN.get(color, color)
    return tint("#FFFFFF", _mix("#FFFFFF", body, .5), "#FFFFFF", _mix(body, "#000000", .45))


def plate(c, color="blue", shape=None, depth=.22, tilt=(-7, 9, 0), s=1.07):
    """Glossless rounded button, slightly turned. Returns (model, object, z of its face)."""
    m = Model(c, 0, 0, 0, tilt, s)
    ob = m.slab(shape or rbox(-.86, -.86, .86, .86, .26), depth, paint(color), bevel=min(.075, depth*.4))
    return m, ob, depth/2


def sign(c, mark, color="blue", ink="white", shape=None, raised=.07, **kw):
    """A plate carrying a raised symbol (shapely geometry, or a list of (geometry, colour))."""
    m, ob, z = plate(c, color, shape, **kw)
    for g, k in (mark if isinstance(mark, list) else [(mark, ink)]):
        m.slab(g, raised, white_on(color) if k == "white" else paint(k), z=z+raised*.3, bevel=raised*.45)
    return m


def glyph(c, mark, color="indigo", depth=.26, tilt=(-8, 12, 0), bevel=.07):
    """A free-standing solid symbol without a plate: geometry, or a list of (geometry, colour)."""
    m = Model(c, 0, 0, 0, tilt)
    for g, k in (mark if isinstance(mark, list) else [(mark, color)]):
        m.slab(g, depth, paint(k), bevel=bevel)
    return m


def disc(r=.87):
    return ell(0, 0, r)


def prohibited(c, mark, ink="#2A2A34", bar=True):
    """White disc with a red ring and slash over a dark pictogram (or None)."""
    m, ob, z = plate(c, "white", disc(.86), depth=.16, s=1.03)
    if mark is not None:
        m.slab(mark, .05, tint(ink), z=z+.015, bevel=.02)
    ring = ell(0, 0, .9).difference(ell(0, 0, .7))
    slash = affinity.rotate(rbox(-.78, -.09, .78, .09, .01), -45)
    m.slab(union(ring, slash) if bar else ring, .12, paint("red"), z=z+.05, bevel=.045)
    return m


# ---------------------------------------------------------------- marks: outlines for plates, about +-.62 in size

def rotated(g, a, o=(0, 0)):
    return affinity.rotate(g, a, origin=o)


def mirrored(g, x=-1, y=1):
    return affinity.scale(g, x, y, origin=(0, 0))


def moved(g, x=0, y=0, s=1.0):
    return affinity.translate(affinity.scale(g, s, s, origin=(0, 0)), x, y)


def soften(g, r=.03):
    """Round every corner of an outline, inner ones too."""
    return g.buffer(-r).buffer(2*r).buffer(-r)


def arrow(pts, w=.32, head=.88, long=.5, both=False, r=.035):
    """Arrow along a path. The head's base sits on the last point and its tip lies `long` further on."""
    pts = np.asarray(pts, float)

    def tip(p, q):
        d = (q-p)/np.hypot(*(q-p))
        n = np.array([-d[1], d[0]])*head/2
        return Polygon([q+n, q+d*long, q-n])
    g = union(LineString(pts).buffer(w/2, cap_style="flat"), tip(pts[-2], pts[-1]))
    if both:
        g = union(g, tip(pts[1], pts[0]))
    return soften(g, r)


def lines(w, *paths):
    """Round-capped strokes of one width."""
    return union(*[stroke(p, w) for p in paths])


def ringed(x, y, r, w):
    """Circle line of radius r and width w."""
    return ell(x, y, r+w/2).difference(ell(x, y, r-w/2))


def man(x=0, y=0, s=1.0, legs=True):
    g = [ell(0, .5, .165), rbox(-.22, -.2, .22, .3, .08), stroke([(-.24, .2), (-.38, -.16)], .14), stroke([(.24, .2), (.38, -.16)], .14)]
    if legs:
        g += [stroke([(k*.125, -.1), (k*.125, -.6)], .185) for k in (-1, 1)]
    return moved(union(*g), x, y, s)


def woman(x=0, y=0, s=1.0):
    g = [ell(0, .5, .165), poly((-.14, .3), (.14, .3), (.4, -.28), (-.4, -.28), r=.04), stroke([(-.17, .2), (-.42, -.1)], .13),
         stroke([(.17, .2), (.42, -.1)], .13), *[stroke([(k*.12, -.2), (k*.12, -.6)], .16) for k in (-1, 1)]]
    return moved(union(*g), x, y, s)


def handset(x=0, y=0, s=1.0, rot=0):
    """Smartphone outline with a hollow screen."""
    g = rbox(-.27, -.5, .27, .5, .09).difference(rbox(-.17, -.33, .17, .36, .02)).difference(ell(0, -.415, .04))
    return moved(rotated(g, rot), x, y, s)


def sixpoint(R, w):
    """Star of David: two interlaced triangle lines."""
    t = Polygon([(R*math.cos(a), R*math.sin(a)) for a in (math.pi/2, math.pi*7/6, math.pi*11/6)])
    g = t.boundary.buffer(w/2, join_style="mitre")
    return union(g, mirrored(g, 1, -1))


def svg(path, w=900):
    """Rasterise an SVG file to an RGBA array."""
    import cairosvg
    from PIL import Image
    return np.asarray(Image.open(io.BytesIO(cairosvg.svg2png(url=str(path), output_width=w))).convert("RGBA"))


def _folds(t, color):
    """Shade a printed cloth by its slope: cool shadow where a fold turns away, a sheen where it faces the light."""
    from .canvas import LIGHT
    add, link = t.nodes.new, t.links.new
    geo, dot = add("ShaderNodeNewGeometry"), add("ShaderNodeVectorMath")
    dot.operation = "DOT_PRODUCT"
    dot.inputs[1].default_value = LIGHT
    link(geo.outputs["Normal"], dot.inputs[0])
    for lo, hi, start, amount, tone, blend in ((.7, .32, 0, .78, (.36, .38, .6, 1), "MULTIPLY"), (.8, .95, 0, .2, (1, 1, 1, 1), "MIX")):
        mr, mix = add("ShaderNodeMapRange"), add("ShaderNodeMix")
        mr.interpolation_type = "SMOOTHSTEP"
        for key, v in (("From Min", lo), ("From Max", hi), ("To Min", start), ("To Max", amount)):
            mr.inputs[key].default_value = v
        mix.data_type, mix.blend_type = "RGBA", blend
        mix.inputs[7].default_value = tone
        link(dot.outputs["Value"], mr.inputs["Value"])
        link(mr.outputs[0], mix.inputs[0])
        link(color, mix.inputs[6])
        color = mix.outputs[2]
    return color


def cloth(m, image, w=1.8, h=1.24, x=0, y=0, z=0, wave=.17, turns=1.15, phase=.4, thick=.03, taper=0, outline=None):
    """Waving rectangle of fabric printed with an RGBA image, attached at its left edge. taper=1 makes it a pennant.
    outline, a list of (height, width) from bottom to top in 0..1, cuts the free edge to another shape."""
    from .canvas import linear
    nx, ny = 72, 24
    u, v = np.meshgrid(np.linspace(0, 1, nx), np.linspace(0, 1, ny))
    if outline is not None:
        rows, wide = np.array(outline, float).T
        v = np.unique(np.r_[np.linspace(0, 1, ny), rows])
        ny = len(v)
        v = v[:, None]*np.ones(nx)
        u = u[0]*np.interp(v, rows, wide)
    t = 2*math.pi*(u*turns) + phase
    grow = .35 + .65*np.minimum(1, u*2.2)
    Z = wave*np.sin(t)*grow
    Y = (v-.5)*h*(1-taper*u) + .035*np.sin(t+.9)*grow
    X = (u-.5)*w
    front = np.c_[X.ravel(), Y.ravel(), Z.ravel()+thick/2]
    back = front - (0, 0, thick)
    q = lambda i, j: j*nx+i
    f = [(q(i, j), q(i+1, j), q(i+1, j+1), q(i, j+1)) for j in range(ny-1) for i in range(nx-1)]
    n = nx*ny
    fb = [tuple(a+n for a in p[::-1]) for p in f]
    edge = [q(i, 0) for i in range(nx)] + [q(nx-1, j) for j in range(1, ny)] + [q(i, ny-1) for i in range(nx-2, -1, -1)] \
        + [q(0, j) for j in range(ny-2, 0, -1)]
    side = [(edge[k], edge[k]+n, edge[(k+1) % len(edge)]+n, edge[(k+1) % len(edge)]) for k in range(len(edge))]
    me = bpy.data.meshes.new("cloth")
    me.from_pydata(np.r_[front, back].tolist(), [], f + fb + side)
    uv = me.uv_layers.new(name="UVMap")
    U, V = np.tile(u.ravel(), 2), np.tile(v.ravel(), 2)
    idx = np.empty(len(me.loops), int)
    me.loops.foreach_get("vertex_index", idx)
    uv.data.foreach_set("uv", np.c_[U[idx], V[idx]].astype(np.float32).ravel())
    me.shade_smooth()
    me.set_sharp_from_angle(angle=1)
    ob = m._link(me, "paper", (x, y, z))
    im = bpy.data.images.new("cloth", image.shape[1], image.shape[0])
    im.pixels.foreach_set((image[::-1]/255).astype(np.float32).ravel())
    im.pack()
    mat = ob.data.materials[0].copy()
    ob.data.materials[0] = mat
    t = mat.node_tree
    tex, uvn, b = t.nodes.new("ShaderNodeTexImage"), t.nodes.new("ShaderNodeUVMap"), t.nodes["Principled BSDF"]
    tex.image, tex.extension = im, "EXTEND"
    t.links.new(uvn.outputs[0], tex.inputs[0])
    out = _folds(t, tex.outputs[0])
    t.links.new(out, b.inputs["Base Color"])
    t.links.new(out, b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = .06
    b.inputs["Coat Weight"].default_value = 0
    return ob


def picture(marks, w=1.8, h=1.24):
    """RGBA image of flat shapes, bottom first, over a w x h rectangle centred on the origin (for cloth)."""
    from .canvas import Texture
    t = Texture((-w/2, -h/2, w/2, h/2))
    for g, color in marks:
        t.fill(g, color)
    return (np.dstack([t.rgb, t.a])[::-1]*255).round().astype(np.uint8)


def flag(c, image, pole=False, rot=(0, -6, 0), **kw):
    """Country-style flag: a waving cloth filling the glyph, or flying from a pole."""
    m = Model(c, 0, 0, 0, rot, 1)
    if not pole:
        cloth(m, image, **kw)
        return m
    m.tube([(-.82, -.93, 0), (-.82, .8, 0)], .055, "steel")
    m.ball(-.82, .85, 0, .095, "gold")
    cloth(m, image, **{"w": 1.66, "h": 1.14, "x": .04, "y": .2, "wave": .2, **kw})
    return m


def gem(m, pts, mat, depth=.34, table=.5, z=0, bevel=.012):
    """Cut stone seen from the front: a flat table and slanting facets out to the outline pts."""
    p = np.asarray(pts, float)
    o, n = p.mean(0), len(p)
    rings = [(.9, -depth/2), (1, -depth/8), (1, 0), (table, depth/2)]
    v = [(*(o + (q-o)*k), h) for k, h in rings for q in p]
    f = [(i*n+j, i*n+(j+1) % n, (i+1)*n+(j+1) % n, (i+1)*n+j) for i in range(len(rings)-1) for j in range(n)]
    f += [tuple(range(n))[::-1], tuple(range(n*(len(rings)-1), n*len(rings)))]
    me = bpy.data.meshes.new("gem")
    me.from_pydata(v, [], f)
    return m._link(me, mat, (0, 0, z), bevel=bevel)
