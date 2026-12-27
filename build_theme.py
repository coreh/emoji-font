#!/usr/bin/env python3
"""The parts of the desktop theme Meadow, as pictures to be stretched in nine slices.

  build_theme.py            all schemes and scales into dist/theme/Meadow
  build_theme.py --preview  also build/theme-<scheme>.png, a desktop put together from the finished files

<scheme>/<scale>x/<part>.png; theme.toml has the size and the slices of every part, and the colours of every scheme.
byo/<scheme>/<part>[@2x|@3x].png and byo/parts.toml: the parts under the names BYO/OS uses.
"""
import argparse, shutil, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from themes.kit import Art                                                # noqa: E402
from themes import byo                                                    # noqa: E402
from themes.meadow import FADES, PARTS, SCHEMES, colors                   # noqa: E402

DEST, SCALES = ROOT/"dist/theme/Meadow", (1, 2, 3)


def one(job):
    scheme, k = job
    d = DEST/scheme/f"{k}x"
    d.mkdir(parents=True, exist_ok=True)
    for name, (w, h, cut, fn) in PARTS.items():
        a = Art(w, h, k)
        fn(a, SCHEMES[scheme], )
        a.image().save(d/f"{name}.png", optimize=True)
    d = DEST/"byo"/scheme
    d.mkdir(parents=True, exist_ok=True)
    for name, (w, h, cut, _, fn) in byo.PARTS.items():
        a = Art(w, h, k)
        fn(a, SCHEMES[scheme])
        a.image().save(d/(f"{name}@{k}x.png" if k > 1 else f"{name}.png"), optimize=True)


def toml():
    out = ["# Meadow. Sizes and slices are in pixels at 1x: multiply them by 2 or 3 for the folders 2x and 3x.", "# slice = [top, right, bottom, left]: what keeps its size when a part is stretched. All 0: see stretch.",
           '# stretch: the directions in which a part may be stretched ("none": draw it as it is).', '# fade = "x": runs smoothly from one colour to another from left to right; all others are plain along their length.', 'name = "Meadow"', 'license = "MIT"', "scales = [1, 2, 3]", f"schemes = [{', '.join(repr(s).replace(chr(39), chr(34)) for s in SCHEMES)}]"]
    for s, p in SCHEMES.items():
        out += ["", f"[colors.{s}]", *(f'{k} = "{v}"' for k, v in colors(p).items())]
    for n, (w, h, cut, _) in PARTS.items():
        t, r, b, l = cut
        how = "both" if (t or b) and (l or r) else "x" if l or r else "y" if t or b else FREE.get(n, "none")
        if n in ("start-menu-left", "start-menu-right"):
            how = "both"
        out += ["", f"[parts.{n}]", f"size = [{w}, {h}]", f"slice = [{t}, {r}, {b}, {l}]", f'stretch = "{how}"', *(['fade = "x"'] if n in FADES else [])]
    (DEST/"theme.toml").write_text("\n".join(out)+"\n")
    out = ["# The parts under the names of BYO/OS: <scheme>/<part>.png, @2x and @3x. Sizes and slices (top, right, bottom, left) at 1x.", "# tile-x: repeat from left to right instead of stretching. x: draw it at its own height. fade: runs smoothly from one colour to another."]
    for n, (w, h, cut, how, _) in byo.PARTS.items():
        out += ["", f"[parts.{n}]", f"size = [{w}, {h}]", f"slice = {list(cut)}", f'stretch = "{how}"', *(['fade = "x"'] if n in byo.FADES else [])]
    (DEST/"byo/parts.toml").write_text("\n".join(out)+"\n")


FREE = {"taskbar": "x", "toolbar": "x", "menu-highlight": "both", "scroll-track-vertical": "y", "scroll-track-horizontal": "x"}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--preview", action="store_true")
    a = ap.parse_args()
    if DEST.exists():
        shutil.rmtree(DEST)
    with ProcessPoolExecutor(4) as ex:
        list(ex.map(one, [(s, k) for k in reversed(SCALES) for s in SCHEMES]))
    toml()
    shutil.copy(ROOT/"LICENSE", DEST/"LICENSE")
    paper = ROOT/"build/meadow.png"                                       # made by themes/wallpaper.py
    if paper.exists():
        from PIL import Image
        Image.open(paper).convert("RGB").save(DEST/"wallpaper.jpg", quality=93, subsampling=0)
    print(len(PARTS), "parts and", len(byo.PARTS), "for BYO/OS in", len(SCHEMES), "schemes")
    if a.preview:
        from themes.preview import desktop
        for s in SCHEMES:
            desktop(DEST, s, 2, paper=paper if paper.exists() else None).save(ROOT/f"build/theme-{s}.png")


if __name__ == "__main__":
    main()
