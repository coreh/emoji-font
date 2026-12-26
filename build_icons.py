#!/usr/bin/env python3
"""The freedesktop.org icon theme: render what the emoji do not cover, then assemble the theme directory.

  build_icons.py --draft folder-new go-top   quick, small, into build/icons-draft
  build_icons.py --render                    final renders of every drawing in icons/ that has none yet, into build/icons
  build_icons.py --list                      which names borrow an emoji and which are drawn
  build_icons.py                             assemble dist/icons/Nudge from build/icons and build/png

In the theme every picture is stored once per size, under <size>/pictures; the icon names are symbolic links to it.
"""
import argparse, os, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
NAME, SIZES = "Nudge", (16, 22, 24, 32, 48, 64, 96, 128, 256)


def work(names, out, drawings=None):
    import traceback
    import render
    from emoji import REGISTRY
    from icons import DRAWN
    REGISTRY.update(DRAWN if drawings is None else drawings)
    bad = 0
    for n in names:
        try:
            render.draw(n, False, out)
        except Exception:
            bad = 1
            print(f"FAILED {n}", file=sys.stderr)
            traceback.print_exc(limit=-4)
    return bad


def render_all(names, draft, jobs, folder="icons", script=__file__):
    from concurrent.futures import ThreadPoolExecutor
    out = ROOT/"build"/(folder+"-draft" if draft else folder)
    out.mkdir(parents=True, exist_ok=True)
    if not draft:
        names = [n for n in names if not (out/f"{n}.png").exists()]
    env = {**os.environ, **({"EMOJI_SIZE": "160", "EMOJI_SAMPLES": "10"} if draft else {})}
    k = 8
    with ThreadPoolExecutor(jobs) as pool:
        codes = list(pool.map(lambda i: subprocess.run([sys.executable, script, "--worker", str(out), *names[i:i+k]], env=env,
                                                       stdout=subprocess.DEVNULL).returncode, range(0, len(names), k)))
    return max(codes, default=0)


def shrink(im, size):
    """Reduce with premultiplied alpha, sharpening the very small sizes a little."""
    from PIL import Image, ImageFilter
    if im.width != size:
        im = im.convert("RGBa").resize((size, size), Image.LANCZOS).convert("RGBA")
        if size <= 32:
            r, g, b, a = im.split()
            rgb = Image.merge("RGB", (r, g, b)).filter(ImageFilter.UnsharpMask(.6, 60, 0))
            im = Image.merge("RGBA", (*rgb.split(), a))
    return im


def spinner(size):
    """process-working: the resting picture followed by its frames, left to right, as toolkits expect it."""
    from PIL import Image
    from icons import FRAMES
    ims = [shrink(Image.open(ROOT/f"build/icons/process-working-{i}.png").convert("RGBA"), size) for i in range(FRAMES)]
    strip = Image.new("RGBA", (size*FRAMES, size))
    for i, im in enumerate(ims):
        strip.paste(im, (i*size, 0))
    return strip


def licences(dest):
    """The licence of the pictures, and that of the flags some of them show."""
    shutil.copy(ROOT/"LICENSE", dest/"LICENSE")
    shutil.copy(ROOT/"assets/flags/LICENSE", dest/"LICENSE.flag-icons")


def assemble(dest):
    import imagequant
    import oxipng
    from PIL import Image
    from icons import CONTEXTS, ICONS
    source = lambda k: next((p for p in (ROOT/"build/icons"/f"{k}.png", ROOT/"build/png"/f"{k}.png") if p.exists()), None)
    if missing := sorted({k for k in ICONS.values() if not source(k)}):
        sys.exit(f"{len(missing)} pictures are not rendered yet: {' '.join(missing[:12])} ...")
    if dest.exists():
        shutil.rmtree(dest)

    def save(im, path):
        path.parent.mkdir(parents=True, exist_ok=True)
        imagequant.quantize_pil_image(im, dithering_level=1.0, max_colors=256).save(path, optimize=True)
        oxipng.optimize(path, level=2)

    def one(k):
        im = Image.open(source(k)).convert("RGBA")
        for s in SIZES:
            save(shrink(im, s), dest/f"{s}x{s}/pictures/{k}.png")
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor() as pool:
        list(pool.map(one, sorted(set(ICONS.values()))))
    dirs = []
    for s in SIZES:
        for d, (context, names) in CONTEXTS.items():
            here = dest/f"{s}x{s}/{d}"
            here.mkdir(parents=True)
            for n in names:
                if n == "process-working":
                    save(spinner(s), here/f"{n}.png")
                else:
                    (here/f"{n}.png").symlink_to(f"../pictures/{ICONS[n]}.png")
            dirs.append((f"{s}x{s}/{d}", s, context))
    text = ["[Icon Theme]", f"Name={NAME}", "Comment=MSN Messenger style icons, drawn with the Nudge emoji", "Inherits=Adwaita,breeze,hicolor", "Example=folder",
            "Directories=" + ",".join(d for d, *_ in dirs), ""]
    for d, s, context in dirs:
        text += [f"[{d}]", f"Size={s}", f"Context={context}", *(["Type=Scalable", "MinSize=256", "MaxSize=512"] if s == max(SIZES) else ["Type=Threshold"]), ""]
    (dest/"index.theme").write_text("\n".join(text))
    licences(dest)
    print(sum(len(n) for _, n in CONTEXTS.values()), "names,", len(set(ICONS.values())), "pictures,", len(SIZES), "sizes in", dest)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*")
    ap.add_argument("--draft", action="store_true")
    ap.add_argument("--render", action="store_true")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("-j", type=int, default=2)
    ap.add_argument("--worker", help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.worker:
        sys.exit(work(a.names, Path(a.worker)))
    from icons import DRAWN, SAME, check
    if problems := check():
        sys.exit("\n".join(problems))
    if a.list:
        print("\n".join([*(f"{n:36} {e}" for n, e in SAME.items()), *(f"{n:36} drawn" for n in DRAWN)]))
    elif a.draft or a.render:
        sys.exit(render_all(a.names or list(DRAWN), a.draft, a.j))
    else:
        assemble(ROOT/"dist/icons"/NAME)


if __name__ == "__main__":
    main()
