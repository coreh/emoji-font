#!/usr/bin/env python3
"""Crayons for a colour picker, see crayons.py.

  build_crayons.py --draft [name ...]    quick, small, into build/crayons-draft
  build_crayons.py --render -j 4         final renders of what has none yet, into build/crayons
  build_crayons.py                       assemble dist/crayons/<height>/crayon-<wear>.png
"""
import argparse, os, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from build_icons import licences, render_all, work      # noqa: E402

HEIGHTS = 128, 256, 512, 1024


def red(folder, i):
    """The two renders in one: white pigment in the red channel, black in the others."""
    from PIL import Image
    light, dark = (Image.open(folder/f"crayon-{i}{k}.png").convert("RGBA") for k in ("", "-dark"))
    grey = dark.convert("RGB").convert("L")
    return Image.merge("RGBA", (light.convert("RGB").convert("L"), grey, grey, light.getchannel("A")))


def assemble(dest):
    from PIL import Image
    from crayons import AREA, STAGES
    if dest.exists():
        shutil.rmtree(dest)
    for i in range(STAGES):
        im = red(ROOT/"build/crayons", i)
        s = im.width/2.14
        box = [im.width/2-AREA[0]*s, im.width/2-AREA[1]*s, im.width/2+AREA[0]*s, im.width/2+AREA[1]*s]
        for h in HEIGHTS:
            to = dest/str(h)/f"crayon-{i}.png"
            to.parent.mkdir(parents=True, exist_ok=True)
            im.convert("RGBa").resize((round(h*AREA[0]/AREA[1]), h), Image.LANCZOS, box).convert("RGBA").save(to, optimize=True)
    licences(dest)
    print(f"{STAGES} crayons at {len(HEIGHTS)} sizes in {dest}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*")
    ap.add_argument("--draft", action="store_true")
    ap.add_argument("--render", action="store_true")
    ap.add_argument("-j", type=int, default=2)
    ap.add_argument("--worker", help=argparse.SUPPRESS)
    a = ap.parse_args()
    from crayons import AREA, DRAWN
    if a.worker:
        import render
        from emojikit import lines
        render.RUNS_OFF |= set(a.names)                  # all to the same scale, on the same floor
        render.AREA, lines.SHADOW = (.4, 1.04), 0
        sys.exit(work(a.names, Path(a.worker), DRAWN))
    if a.draft or a.render:
        os.environ["EMOJI_SIZE"] = "1280"
        sys.exit(render_all(a.names or list(DRAWN), a.draft, a.j, "crayons", __file__))
    assemble(ROOT/"dist/crayons")


if __name__ == "__main__":
    main()
