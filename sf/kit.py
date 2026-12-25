"""Everything the drawings here build on."""
import re                                       # noqa: F401

from icons.kit import *                         # noqa: F401,F403
from icons.kit import DARK, INK, T              # noqa: F401
from emojikit.signs import paint, white_on      # noqa: F401

from .marks import MARKS                        # noqa: F401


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
