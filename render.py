#!/usr/bin/env python3
"""Render drawings to build/png/<codepoints>.png.

  render.py                 everything
  render.py 😀 1f44d         just these
  render.py --draft 😀       quick, small, into build/draft
  render.py --missing        only what has no finished render yet
  render.py --module food    everything drawn in emoji/food.py
  render.py --blend 😀       also save build/blend/<codepoints>.blend
  render.py --library       write build/library.blend with every shared part as an asset

If overrides/<codepoints>.blend exists it is rendered instead of the Python drawing.
"""
import argparse, os, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
SIZE = int(os.environ.get("EMOJI_SIZE", 256))


def slot():
    """Machine-wide limit: at most one render per core, however many processes ask."""
    import fcntl, random, time
    d = ROOT/"build/slots"
    d.mkdir(parents=True, exist_ok=True)
    while True:
        for i in range(os.cpu_count()):
            f = open(d/str(i), "w")
            try:
                fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                return f
            except BlockingIOError:
                f.close()
        time.sleep(.2 + random.random()*.3)


AREA = None                                              # (half width, half height) of a drawing that leaves the rest of the canvas empty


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
    s.cycles.samples, s.cycles.use_denoising, s.cycles.use_adaptive_sampling = int(os.environ.get("EMOJI_SAMPLES", 24)), True, True
    s.cycles.max_bounces, s.cycles.diffuse_bounces, s.cycles.glossy_bounces = 4, 2, 2
    s.cycles.transparent_max_bounces = 16
    s.render.threads_mode, s.render.threads = "FIXED", int(os.environ.get("EMOJI_THREADS", 1))
    s.render.resolution_x = s.render.resolution_y = SIZE
    s.render.film_transparent = True
    s.view_settings.view_transform = "Standard"
    return s


def work(keys, blend, out_dir="png"):
    import traceback
    bad = 0
    for k in keys:
        try:
            draw(k, blend, ROOT/"build"/out_dir)
        except Exception:
            bad = 1
            print(f"FAILED {k} {''.join(chr(int(c, 16)) for c in k.split('-'))}", file=sys.stderr)
            traceback.print_exc(limit=-4)
    sys.exit(bad)


RUNS_OFF = {"26d3", "1faa2", "1f9ec"}         # chains, knot, DNA: meant to continue past the frame


def fit(s, margin=.018):
    """Move the camera, then pull it back, just enough for the whole drawing to be in frame."""
    import bpy
    import numpy as np
    dg = bpy.context.evaluated_depsgraph_get()
    lo, hi = np.full(2, np.inf), np.full(2, -np.inf)
    for ob in s.objects:
        if ob.type not in ("MESH", "CURVE") or ob.hide_render:
            continue
        ev = ob.evaluated_get(dg)
        me = ev.to_mesh()
        v = np.empty(len(me.vertices)*3)
        me.vertices.foreach_get("co", v)
        if len(v):
            M = np.array(ob.matrix_world)
            v = (v.reshape(-1, 3)@M[:3, :3].T + M[:3, 3])[:, :2]
            lo, hi = np.minimum(lo, v.min(0)), np.maximum(hi, v.max(0))
        ev.to_mesh_clear()
    cam = s.camera
    half = cam.data.ortho_scale/2 - margin
    if np.isfinite(lo).all() and max(-lo.min(), hi.max()) > half:
        grow = max(1, (hi-lo).max()/2/half)
        cam.data.ortho_scale *= grow
        x, y = np.clip(0, hi-half*grow, lo+half*grow)
        cam.location.x, cam.location.y = x, y


def draw(k, blend, out_dir):
    import bpy
    from emoji import REGISTRY
    from emojikit.canvas import Canvas, outline, studio
    from emojikit import hand, lines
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
    if k not in RUNS_OFF and not over.exists():
        fit(s)
    if blend:
        (ROOT/"build/blend").mkdir(parents=True, exist_ok=True)
        bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/f"build/blend/{k}.blend"))
    png = out_dir/f"{k}.png"
    if AREA:
        r = s.render
        r.use_border, r.use_crop_to_border = True, False
        r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = (max(0, min(1, .5+k*a/2.14)) for a in AREA for k in (-1.02, 1.02))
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
    at = {"party_hat": (0, 0, 0), "horn_blower": (0, 0, 0), "tear": (0, 0, 0), "thermometer": (0, -.5, 0)}
    items = [(n, lambda c, f=f: f(c)) for n, f in parts.PARTS.items()]
    items += [(n, lambda c, f=f, a=at.get(n, ()): f(c, *a)) for n, f in vars(props).items()
              if getattr(f, "__module__", "") == props.__name__ and callable(f) and n not in ("Model", "spike", "front", "smoke", "wrapped")]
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
    ap.add_argument("--draft", action="store_true")
    ap.add_argument("--missing", action="store_true")
    ap.add_argument("--module")
    ap.add_argument("--library", action="store_true")
    ap.add_argument("-j", type=int, help="worker processes (each needs about 600 MB); default 1 per core, 2 for drafts")
    ap.add_argument("--worker", action="store_true", help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.library:
        return library()
    lock = slot() if a.worker else None          # held for the life of the process, taken before Blender loads
    from emoji import REGISTRY, key
    keys = [e if e in REGISTRY else key(e) for e in a.emoji] or list(REGISTRY)
    if unknown := [k for k in keys if k not in REGISTRY]:
        sys.exit(f"not drawn yet: {unknown}")
    out = "draft" if a.draft else "png"
    if a.worker:
        return work(keys, a.blend, out)
    a.j = a.j or (2 if a.draft else os.cpu_count())
    if a.module:
        keys = [k for k in keys if REGISTRY[k].__module__ == f"emoji.{a.module}"]
    if a.missing:
        keys = [k for k in keys if not (ROOT/"build"/out/f"{k}.png").exists()]
    (ROOT/"build"/out).mkdir(parents=True, exist_ok=True)
    if a.draft:
        os.environ |= {"EMOJI_SIZE": "160", "EMOJI_SAMPLES": "10"}
    # Short-lived workers: they return their memory, and their render slot to whoever else is waiting.
    n = 10 if a.draft else 24
    chunks = [keys[i:i+n] for i in range(0, len(keys), n)]
    flags = [f for f, on in (("--blend", a.blend), ("--draft", a.draft)) if on]
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(a.j) as pool:
        codes = list(pool.map(lambda c: subprocess.run([sys.executable, __file__, "--worker", *flags, *c],
                                                       stdout=subprocess.DEVNULL).returncode, chunks))
    sys.exit(max(codes, default=0))


if __name__ == "__main__":
    main()
