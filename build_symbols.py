#!/usr/bin/env python3
"""The SF Symbols names in the style of the emoji.

  build_symbols.py --draft a.circle folder.badge.plus     quick, small, into build/symbols-draft
  build_symbols.py --render -j 4                          final renders of every picture that has none yet, into build/symbols
  build_symbols.py                                        assemble dist/symbols/Nudge from all renders

In the assembled set <size>/<name>.png exists for every name; pictures are stored once, under <size>/pictures, and names link to them.
names.json gives the picture of each name for programs that would rather not follow links.
"""
import argparse, json, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
SIZES = (64, 128)
from build_icons import licences, render_all, shrink, work      # noqa: E402


def pictures():
    """Every picture only this set needs, each under one of its names."""
    import sf
    from emoji import REGISTRY
    from icons import DRAWN
    keys = {sf.picture(n) for n in sf.NAMES if sf.resolve(n)}
    return sorted(k for k in keys if k not in REGISTRY and k not in DRAWN)


def assemble(dest):
    from concurrent.futures import ThreadPoolExecutor
    import imagequant
    import oxipng
    from PIL import Image
    import sf
    names = {n: sf.picture(n) for n in sf.NAMES if sf.resolve(n)}
    source = lambda k: next((p for d in ("symbols", "icons", "png") if (p := ROOT/"build"/d/f"{k}.png").exists()), None)
    if missing := sorted({k for k in names.values() if not source(k)}):
        sys.exit(f"{len(missing)} pictures are not rendered yet: {' '.join(missing[:12])} ...")
    if dest.exists():
        shutil.rmtree(dest)
    for s in SIZES:
        (dest/str(s)/"pictures").mkdir(parents=True)

    def one(k):
        im = Image.open(source(k)).convert("RGBA")
        for s in SIZES:
            to = dest/str(s)/"pictures"/f"{k}.png"
            imagequant.quantize_pil_image(shrink(im, s), dithering_level=1.0, max_colors=256).save(to)
            oxipng.optimize(to, level=2)
    with ThreadPoolExecutor() as pool:
        list(pool.map(one, sorted(set(names.values()))))
    for s in SIZES:
        for n, k in names.items():
            (dest/str(s)/f"{n}.png").symlink_to(f"pictures/{k}.png")
    (dest/"names.json").write_text(json.dumps(dict(sorted(names.items())), indent=0))
    licences(dest)
    print(f"{len(names)} names, {len(set(names.values()))} pictures in {dest}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*")
    ap.add_argument("--draft", action="store_true")
    ap.add_argument("--render", action="store_true")
    ap.add_argument("-j", type=int, default=2)
    ap.add_argument("--worker", help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.worker:
        import sf
        sys.exit(work(a.names, Path(a.worker), {n: sf.resolve(n) for n in a.names}))
    if not (a.draft or a.render):
        return assemble(ROOT/"dist/symbols/Nudge")
    names = a.names or pictures()
    if bad := [n for n in names if __import__("sf").resolve(n) is None]:
        sys.exit("no drawing: " + " ".join(bad))
    sys.exit(render_all(names, a.draft, a.j, "symbols", __file__))


if __name__ == "__main__":
    main()
