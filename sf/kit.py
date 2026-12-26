"""Everything the drawings here build on."""
import re                                       # noqa: F401

from icons.kit import *                         # noqa: F401,F403
from icons.kit import DARK, INK, T              # noqa: F401
from emojikit.signs import SIGN, paint, plate, white_on      # noqa: F401

from icons.kit import sign as solid_sign
from shapely import maximum_inscribed_circle

from .marks import MARKS                        # noqa: F401

MODE = [None]                                   # "outline" or "fill" while a picture is drawn whose name has both forms


SWAP = {**dict.fromkeys(("blue", "slate", "royal", "indigo", "#98A4C6", "#4A86E8"), "white"), "grey": "#BCD6FA"}        # signs on a panel that is filled


def light(color):
    """Pale version of a sign colour, for rims."""
    h = SIGN.get(color, color).lstrip("#")
    return "#" + "".join(f"{round(int(h[i:i+2], 16)*.55+255*.45):02X}" for i in (0, 2, 4))


def hem(g, w=.12):
    """The border of a shape and what it encloses. Corners stay corners inside too; a slim part gets a slimmer border."""
    rims, cores = [], []
    for p in getattr(g, "geoms", [g]):
        v = min(w, .42*maximum_inscribed_circle(p).length)
        core = p.buffer(-v, 32, join_style="mitre", mitre_limit=6)
        core = core.buffer(-.02).buffer(.02)
        cores.append(core); rims.append(p.difference(core))
    return union(*rims), union(*cores)


def sign(c, mark, color="blue", ink="white", shape=None, raised=.07, **kw):
    """A coloured plate with a white mark. As an outline: a white plate with a coloured mark and a thin pale rim;
    an empty plate has nothing but its border, which then keeps the full colour."""
    if MODE[0] != "outline":
        return solid_sign(c, mark, color, ink, shape, raised, **kw)
    k = "blue" if color == "white" or color.upper() == "#BCD6FA" else color
    marks = mark if isinstance(mark, list) else [(mark, ink)]
    form = shape or rbox(-.86, -.86, .86, .86, .26)
    m, ob, z = plate(c, "white", form, .18, **kw)
    if marks or color != k:
        m.slab(form.difference(form.buffer(-.09)), .12, light(k), z=z+.02, bevel=.03)
    else:
        m.slab(hem(form, .15)[0], .12, paint(k), z=z+.02, bevel=.045)
    for g, q in marks:
        m.slab(moved(g, 0, 0, .94), .08, paint(k if q == "white" else q), z=z+.03, bevel=.035)
    return m


def seat(c, what, x=0, y=0, s=1.0, floor=0.0, sink=.05):
    """Draw something so that it rests on a surface at height `floor`, sunk into it a little, whatever its own depth."""
    import bpy
    from mathutils import Vector
    old = set(bpy.data.objects)
    draw(c, what, x, y, s)
    bpy.context.view_layer.update()
    new = [o for o in bpy.data.objects if o not in old]
    low = min(((o.matrix_world @ Vector(v)).z for o in new if o.type == "MESH" for v in o.bound_box), default=0)
    for o in new:
        if o.parent is None or o.parent in old:
            o.location.z += (c.depth+floor-sink*s-low)
