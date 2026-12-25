"""2D finishing: faint lines where a surface changes direction, and the drop shadow."""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy.ndimage import binary_erosion, gaussian_filter, shift

CREASE, RIDGE = .62, .3          # line opacity in folds and along hard convex edges

SHADOW, SHADOW_COLOR = .34, (.16, .13, .24)
SHADOW_OFFSET, SHADOW_BLUR = (.028, .04), .024      # canvas units: right, down


def _step(x, a, b):
    t = np.clip((x-a)/(b-a), 0, 1)
    return t*t*(3-2*t)


def _drop_shadow(rgb, a, px):
    """Soft shadow to the lower right, opposite the key light."""
    dx, dy, blur = (v*px for v in SHADOW_OFFSET + (SHADOW_BLUR,))
    s = SHADOW*gaussian_filter(shift(a, (dy, dx), order=1), blur)
    out = a + s*(1-a)
    k = np.divide(a, out, out=np.zeros_like(a), where=out > 1e-4)[..., None]
    return rgb*k + np.array(SHADOW_COLOR)*(1-k), out


def render_normals(scene, path):
    """Quick extra render with every solid coloured by the direction it faces."""
    import bpy
    m = bpy.data.materials.new("normals")
    m.use_nodes = True
    t = m.node_tree
    t.nodes.clear()
    geo, enc, em, out = (t.nodes.new("ShaderNode"+x) for x in ("NewGeometry", "VectorMath", "Emission", "OutputMaterial"))
    enc.operation = "MULTIPLY_ADD"
    enc.inputs[1].default_value = enc.inputs[2].default_value = (.5, .5, .5)
    t.links.new(geo.outputs["Normal"], enc.inputs[0])
    t.links.new(enc.outputs[0], em.inputs[0])
    t.links.new(em.outputs[0], out.inputs[0])
    for ob in scene.objects:
        if ob.name.startswith("outline"):
            ob.hide_render = True
    scene.view_layers[0].material_override = m
    keep = scene.cycles.samples, scene.cycles.use_denoising
    scene.cycles.samples, scene.cycles.use_denoising = 8, False
    scene.render.image_settings.file_format = "OPEN_EXR"
    scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
    scene.cycles.samples, scene.cycles.use_denoising = keep
    scene.view_layers[0].material_override = None
    return path


def finish(png, exr, units):
    """Add crease lines to a finished render. units: canvas units across the image."""
    import OpenEXR
    with OpenEXR.File(str(exr), separate_channels=True) as f:
        ch = {k[-1]: v.pixels.astype(float) for k, v in f.channels().items()}
    im = np.asarray(Image.open(png).convert("RGBA")).astype(float)/255
    a = im[..., 3]
    cover = np.maximum(ch["A"], 1e-4)
    n = np.dstack([ch[c]/cover*2 - 1 for c in "RG"])
    px = a.shape[0]/units                                     # pixels per canvas unit
    n = np.dstack([gaussian_filter(n[..., i], .004*px) for i in (0, 1)])
    # Divergence of the screen-space normal: negative in folds, positive on ridges.
    bend = (np.gradient(n[..., 0], axis=1) - np.gradient(n[..., 1], axis=0))*px
    solid = binary_erosion(a > .98, iterations=max(1, round(.016*px)))
    line = np.maximum(CREASE*_step(-bend, 5, 22), RIDGE*_step(bend, 26, 60))*solid
    line = gaussian_filter(line, .003*px)[..., None]
    rgb = im[..., :3]
    out = rgb*(1-line) + rgb**1.3*np.array([.66, .56, .54])*line        # the same hue, deeper
    out, a = _drop_shadow(out, a, px)
    Image.fromarray((np.dstack([out, a])*255 + .5).astype(np.uint8), "RGBA").save(png)
    Path(exr).unlink()
