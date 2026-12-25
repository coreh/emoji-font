#!/usr/bin/env python3
"""Render drawings to build/png/<codepoints>.png.

  render.py                 everything
  render.py 😀 1f44d         just these
  render.py --blend 😀       also save build/blend/<codepoints>.blend
  render.py --library       write build/library.blend with every shared part as an asset

If overrides/<codepoints>.blend exists it is rendered instead of the Python drawing.
"""
import argparse, os, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
SIZE = int(os.environ.get("EMOJI_SIZE", 384))


def setup():
    import bpy
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    cam = bpy.data.objects.new("Camera", bpy.data.cameras.new("Camera"))
    cam.data.type, cam.data.ortho_scale = "ORTHO", 2.14
    cam.data.clip_end, cam.location = 200, (0, 0, 100)
    s.collection.objects.link(cam)
    s.camera = cam
    s.render.engine = "CYCLES"
    s.cycles.samples, s.cycles.use_denoising, s.cycles.use_adaptive_sampling = int(os.environ.get("EMOJI_SAMPLES", 32)), True, True
    s.cycles.max_bounces, s.cycles.diffuse_bounces, s.cycles.glossy_bounces = 4, 2, 2
    s.cycles.transparent_max_bounces = 8
    s.render.threads_mode, s.render.threads = "FIXED", 1
    s.render.resolution_x = s.render.resolution_y = SIZE
    s.render.film_transparent = True
    s.view_settings.view_transform = "Standard"
    return s


def work(keys, blend):
    import bpy
    from emoji import REGISTRY
    from emojikit.canvas import Canvas, outline, studio
    from emojikit import hand, lines
    for k in keys:
        over = ROOT/"overrides"/f"{k}.blend"
        if over.exists():
            bpy.ops.wm.open_mainfile(filepath=str(over))
            s = bpy.context.scene
            hand.reskin(s)
        else:
            s = setup()
            studio(s)
            c = Canvas(k)
            REGISTRY[k](c)
            c.finish()
        outline(s)
        if blend:
            (ROOT/"build/blend").mkdir(parents=True, exist_ok=True)
            bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/f"build/blend/{k}.blend"))
        png = ROOT/f"build/png/{k}.png"
        out = s.render.image_settings
        out.file_format, out.color_mode, out.color_depth = "PNG", "RGBA", "16"
        s.render.filepath = str(png)
        bpy.ops.render.render(write_still=True)
        exr = lines.render_normals(s, png.with_suffix(".exr"))
        lines.finish(png, exr, s.camera.data.ortho_scale)


def library():
    """One .blend with every shared part, prop and hand pose laid out on a grid as assets."""
    import bpy
    from emojikit import hand, parts, props
    from emojikit.canvas import Canvas, studio
    studio(setup())
    at = {"party_hat": (0, 0, 0), "horn_blower": (0, 0, 0), "tear": (0, 0, 0)}
    items = [(n, lambda c, f=f: f(c)) for n, f in parts.PARTS.items()]
    items += [(n, lambda c, f=f, a=at.get(n, ()): f(c, *a)) for n, f in vars(props).items()
              if getattr(f, "__module__", "") == props.__name__ and callable(f) and n not in ("Model", "spike")]
    items += [(f"hand_{p}", lambda c, p=p: c.hand("skin0", p)) for p in hand.POSES]
    for i, (name, draw) in enumerate(items):
        c = Canvas(name)
        draw(c)
        c.finish()
        x, y = (i % 8)*2.4, -(i//8)*2.4
        for ob in c.col.objects:
            if ob.parent is None:
                ob.location.x += x
                ob.location.y += y
        c.col.instance_offset = (x, y, 0)
        c.col.asset_mark()
    (ROOT/"build").mkdir(exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/"build/library.blend"), compress=True)
    print(len(items), "assets")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("emoji", nargs="*")
    ap.add_argument("--blend", action="store_true")
    ap.add_argument("--library", action="store_true")
    ap.add_argument("-j", type=int, default=os.cpu_count())
    ap.add_argument("--worker", action="store_true", help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.library:
        return library()
    from emoji import REGISTRY, key
    keys = [e if e in REGISTRY else key(e) for e in a.emoji] or list(REGISTRY)
    if unknown := [k for k in keys if k not in REGISTRY]:
        sys.exit(f"not drawn yet: {unknown}")
    if a.worker:
        return work(keys, a.blend)
    (ROOT/"build/png").mkdir(parents=True, exist_ok=True)
    jobs = [subprocess.Popen([sys.executable, __file__, "--worker", *(["--blend"] if a.blend else []), *keys[i::a.j]],
                             stdout=subprocess.DEVNULL) for i in range(min(a.j, len(keys)))]
    sys.exit(max(j.wait() for j in jobs))


if __name__ == "__main__":
    main()
