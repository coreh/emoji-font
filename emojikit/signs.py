"""Buttons, signs and cloth flags shared by the symbols and flags."""
import io
import math

import bpy
import numpy as np

from .palette import tint
from .props import Model
from .shapes import *

# Sign colours, in the set's palette.
SIGN = {"blue": "#5B8FE0", "red": "#EC4632", "orange": "#F98F2C", "green": "#4FAE5E", "purple": "#9A68DA",
        "grey": "#8C98B8", "yellow": "#FFCF24", "dark": "#2A2A34", "pink": "#F47E94", "white": "#E9EDF8"}


def plate(c, color="blue", shape=None, depth=.22, tilt=(-7, 9, 0), s=1.0):
    """Glossless rounded button, slightly turned. Returns (model, object, z of its face)."""
    m = Model(c, 0, 0, 0, tilt, s)
    ob = m.slab(shape or rbox(-.84, -.84, .84, .84, .24), depth, tint(SIGN.get(color, color)), bevel=min(.075, depth*.4))
    return m, ob, depth/2


def sign(c, mark, color="blue", ink="white", shape=None, raised=.07, **kw):
    """A plate carrying a raised symbol (shapely geometry, or a list of (geometry, colour))."""
    m, ob, z = plate(c, color, shape, **kw)
    for g, k in (mark if isinstance(mark, list) else [(mark, ink)]):
        m.slab(g, raised, tint("#FFFFFF" if k == "white" else SIGN.get(k, k)), z=z+raised*.3, bevel=raised*.45)
    return m


def disc(r=.86):
    return ell(0, 0, r)


def prohibited(c, mark, ink="#2A2A34", bar=True):
    """White disc with a red ring and slash over a dark pictogram."""
    m, ob, z = plate(c, "white", disc(.86), depth=.16)
    m.slab(mark, .05, tint(ink), z=z+.015, bevel=.02)
    ring = ell(0, 0, .9).difference(ell(0, 0, .7))
    slash = affinity.rotate(rbox(-.78, -.09, .78, .09, .01), -45)
    m.slab(union(ring, slash) if bar else ring, .12, "red", z=z+.05, bevel=.045)
    return m


def svg(path, w=900):
    """Rasterise an SVG file to an RGBA array."""
    import cairosvg
    from PIL import Image
    return np.asarray(Image.open(io.BytesIO(cairosvg.svg2png(url=str(path), output_width=w))).convert("RGBA"))


def cloth(m, image, w=1.8, h=1.24, x=0, y=0, z=0, wave=.12, turns=1.15, phase=.4, thick=.03):
    """Waving rectangle of fabric printed with an RGBA image, attached at its left edge."""
    from .canvas import linear
    nx, ny = 72, 24
    u, v = np.meshgrid(np.linspace(0, 1, nx), np.linspace(0, 1, ny))
    t = 2*math.pi*(u*turns) + phase
    grow = .35 + .65*np.minimum(1, u*2.2)
    Z = wave*np.sin(t)*grow
    Y = (v-.5)*h + .035*np.sin(t+.9)*grow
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
    t.links.new(tex.outputs[0], b.inputs["Base Color"])
    t.links.new(tex.outputs[0], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = .06
    b.inputs["Coat Weight"].default_value = 0
    return ob


def flag(c, image, pole=False):
    """Country-style flag: a waving cloth filling the glyph."""
    m = Model(c, 0, 0, 0, (0, -6, 0), 1)
    cloth(m, image)
    return m
