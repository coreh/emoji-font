#!/usr/bin/env python3
"""Icons for Wine: the .ico files of its source tree, in the style of the emoji.

  build_wine.py --draft [name ...]     quick, small, into build/wine-draft
  build_wine.py --render -j 4          final renders of the drawings in wine/ that have none yet, into build/wine
  build_wine.py                        assemble dist/wine from these, the icons, the symbols and the emoji

dist/wine/apply.py puts them into a Wine source tree: it replaces the .ico files, and gives the icons of shell32 for which Wine
repeats a general picture one of their own.
"""
import argparse, io, shutil, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from build_icons import licences, render_all, shrink, work      # noqa: E402

MANY = (16, 20, 24, 32, 40, 48, 64, 128, 256)
ONLY = {"idi_tt_error_md": 32, "idi_tt_info_md": 32, "idi_tt_warn_md": 32, "pd32_landscape": 32, "pd32_portrait": 32, "windowsm": 16}      # one size each
SMALL = ("idi_tt_", "dlls/comdlg32/", "programs/regedit/")


def sizes(path):
    """The sizes Wine expects of a file."""
    name = Path(path).stem
    if name in ONLY:
        return ONLY[name],
    if path == "dlls/display.drv16/oic_hand.ico" or path == "programs/taskmgr/window.ico":
        return 32,
    if name == "logo":
        return 256,
    return (16,) if any(s in path for s in SMALL) and name != "regedit" else MANY


def source(name):
    import icons, sf
    from emoji import REGISTRY
    from wine import DRAWN
    if name.startswith("sf:"):
        k = sf.picture(name[3:])
        places = ("symbols", "icons", "png")
    else:
        k = name if name in DRAWN else icons.ICONS[name]
        places = ("wine",) if name in DRAWN else ("icons", "png")
    for d in places:
        if (p := ROOT/"build"/d/f"{k}.png").exists():
            return p
    raise FileNotFoundError(f"{name} ({k}) is not rendered yet")


def picture(name, w, h):
    from PIL import Image
    im = Image.new("RGBA", (w, h))
    if name == "-":
        return im
    kind, _, what = name.partition(":")
    if kind == "overlay":                                       # lower left, on top of another icon
        s = round(h*(.5 if h > 20 else .6))
        im.paste(shrink(Image.open(source(what)).convert("RGBA"), s), (0, h-s))
    elif kind == "pages":                                       # two sets of three sheets
        for i, n in enumerate(what):
            a = shrink(Image.open(source(f"page-{n}")).convert("RGBA"), 18)
            im.alpha_composite(a, ((38 if i > 2 else 0)+i % 3*9, 1+i % 3*2))
    else:
        im = shrink(Image.open(source(name)).convert("RGBA"), h)
    return im


def ico(images):
    """An .ico file: bitmaps up to 128 pixels, which everything can read, and PNG for 256."""
    entries, data = [], []
    at = 6+16*len(images)
    for im in images:
        w, h = im.size
        if w == 256:
            f = io.BytesIO(); im.save(f, "PNG", optimize=True); b = f.getvalue()
        else:
            r, g, bl, a = im.transpose(1).split()
            from PIL import Image
            row = (w+31)//32*4
            solid = a.load()
            mask = bytearray(row*h)
            for y in range(h):
                for x in range(w):
                    if solid[x, y] < 128:
                        mask[y*row+x//8] |= 128 >> x % 8
            pixels = Image.merge("RGBA", (bl, g, r, a)).tobytes()
            b = struct.pack("<IiiHHIIiiII", 40, w, 2*h, 1, 32, 0, len(pixels)+len(mask), 0, 0, 0, 0)+pixels+bytes(mask)
        entries.append(struct.pack("<4B2H2I", w % 256, h % 256, 0, 0, 1, 32, len(b), at)); data.append(b)
        at += len(b)
    return struct.pack("<3H", 0, 1, len(images))+b"".join(entries)+b"".join(data)


def assemble(dest):
    from wine import ICONS, SHELL
    if dest.exists():
        shutil.rmtree(dest)
    own = {f"dlls/shell32/resources/nudge_{v.split(':')[-1].replace('-', '_').replace('.', '_')}.ico": v for v in SHELL.values()}
    for path, name in {**ICONS, **own}.items():
        to = dest/"files"/path
        to.parent.mkdir(parents=True, exist_ok=True)
        dims = [(76, 24)] if name.startswith("pages:") else [(s, s) for s in sizes(path)]
        to.write_bytes(ico([picture(name, *d) for d in dims]))
    table = {k: next(Path(p).name for p, v in own.items() if v == w) for k, w in SHELL.items()}
    (dest/"apply.py").write_text((ROOT/"wine/apply.py").read_text().replace("SHELL = {}", "SHELL = {\n"+"".join(f"    {k!r}: {v!r},\n" for k, v in table.items())+"}"))
    licences(dest)
    print(f"{len(ICONS)} files, {len(own)} more for {len(SHELL)} icons of shell32 in {dest}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*")
    ap.add_argument("--draft", action="store_true")
    ap.add_argument("--render", action="store_true")
    ap.add_argument("-j", type=int, default=2)
    ap.add_argument("--worker", help=argparse.SUPPRESS)
    a = ap.parse_args()
    from wine import DRAWN
    if a.worker:
        sys.exit(work(a.names, Path(a.worker), DRAWN))
    if a.draft or a.render:
        sys.exit(render_all(a.names or list(DRAWN), a.draft, a.j, "wine", __file__))
    assemble(ROOT/"dist/wine")


if __name__ == "__main__":
    main()
