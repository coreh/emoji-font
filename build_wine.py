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
    from emoji import key
    from wine import DRAWN
    if name.startswith("sf:"):
        k = sf.picture(name[3:])
        places = ("symbols", "icons", "png")
    else:
        k = name if name in DRAWN else icons.ICONS.get(name) or key(name)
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
    """An .ico file: bitmaps up to 64 pixels, which everything can read, and PNG above."""
    entries, data = [], []
    at = 6+16*len(images)
    for im in images:
        w, h = im.size
        if w >= 128:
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


def strip(path):
    """A bitmap of toolbar pictures side by side: 32 bits with plain alpha, black where it is clear, as Wine's own."""
    from PIL import Image
    from wine import STRIPS
    from wine.strips import GREY
    s, names = STRIPS[path]
    out = Image.new("RGBA", (s*len(names), s))
    for i, n in enumerate(names):
        if n != ".":
            out.paste(shrink(Image.open(source(n)).convert("RGBA"), s), (i*s, 0))
    if path in GREY:
        out = Image.alpha_composite(Image.new("RGBA", out.size, "#C0C0C0"), out)
    out.paste((0, 0, 0, 0), mask=out.getchannel("A").point(lambda a: 255*(a == 0)))
    r, g, b, a = out.transpose(1).split()
    bits = Image.merge("RGBA", (b, g, r, a)).tobytes()
    head = struct.pack("<IiiHHIIiiII", 40, *out.size, 1, 32, 0, len(bits), 2835, 2835, 0, 0)
    return struct.pack("<2sIHHI", b"BM", 54+len(bits), 0, 0, 54)+head+bits


ABOUT = {"pifmgr": "Icons for DOS programs", "moricons": "More icons for DOS programs", "imageres": "Windows icons"}


def file(what):
    """The name of the .ico file of a picture."""
    import unicodedata
    if any(ord(ch) > 127 for ch in what):
        what = unicodedata.name(what[0])
    return "".join(ch if ch.isalnum() else "_" for ch in what.split(":")[-1].lower()) + ".ico"


def library(dest, name, icons):
    """Source of a DLL with nothing but icons."""
    here = dest/"files/dlls"/name
    here.mkdir(parents=True)

    for what in set(icons.values()):
        (here/file(what)).write_bytes(ico([picture(what, s, s) for s in MANY]))
    if len({file(w) for w in icons.values()}) != len(set(icons.values())):
        raise ValueError(f"two pictures of {name} have the same file name")
    (here/"Makefile.in").write_text(f"MODULE    = {name}.dll\nEXTRADLLFLAGS = -Wb,--data-only\n\nSOURCES = \\\n\t{name}.rc\n")
    rows, seen = [], set()
    for i, what in sorted(icons.items()):
        f = file(what)
        rows.append(("" if f in seen else f"/* @makedep: {f} */\n") + f"{i} ICON {f}\n"); seen.add(f)
    (here/f"{name}.rc").write_text(f"""/* {ABOUT[name]}. Part of the Nudge icons, https://github.com/coreh/emoji-font */

#define WINE_FILEDESCRIPTION_STR "Wine {ABOUT[name].lower().replace('dos', 'DOS').replace('windows', 'Windows')}"
#define WINE_FILENAME_STR "{name}.dll"

#include "wine/wine_common_ver.rc"

""" + "\n".join(rows))


def by_number(dest):
    """The same icons for a Wine that is built already: by-number/<module>/<number>.ico, and which file each is in numbers.json.

    wine/numbers.json says which icon is where in Wine: a file of its source, or after "=" the picture for a number that repeats a general one.
    A few of comdlg32 have a name instead of a number.
    """
    import json
    from wine import ICONS, LIBRARIES, SHELL
    table = json.loads((ROOT/"wine/numbers.json").read_text())
    table |= {f"{n}.dll": {str(i): what for i, what in icons.items()} for n, icons in LIBRARIES.items()}
    out = {}
    for module, icons in table.items():
        first = {}
        for i, what in icons.items():
            if what not in first:
                first[what] = f"{module}/{i}.ico"
                to = dest/"by-number"/first[what]
                to.parent.mkdir(parents=True, exist_ok=True)
                if what in ICONS:
                    shutil.copyfile(dest/"files"/what, to)
                else:
                    to.write_bytes(ico([picture(what.removeprefix("="), s, s) for s in MANY]))
            out.setdefault(module, {})[i] = first[what]
    (dest/"by-number/numbers.json").write_text(json.dumps(out, indent=1)+"\n")
    return sum(map(len, out.values()))


def assemble(dest):
    from wine import ICONS, LIBRARIES, SHELL, STRIPS
    if dest.exists():
        shutil.rmtree(dest)
    own = {f"dlls/shell32/resources/nudge_{file(v)}": v for v in SHELL.values()}
    for path, name in {**ICONS, **own}.items():
        to = dest/"files"/path
        to.parent.mkdir(parents=True, exist_ok=True)
        dims = [(76, 24)] if name.startswith("pages:") else [(s, s) for s in sizes(path)]
        to.write_bytes(ico([picture(name, *d) for d in dims]))
    for path in STRIPS:
        to = dest/"files"/path
        to.parent.mkdir(parents=True, exist_ok=True)
        to.write_bytes(strip(path))
    for name, icons in LIBRARIES.items():
        library(dest, name, icons)
    table = {k: next(Path(p).name for p, v in own.items() if v == w) for k, w in SHELL.items()}
    (dest/"apply.py").write_text((ROOT/"wine/apply.py").read_text().replace("SHELL = {}", "SHELL = {\n"+"".join(f"    {k!r}: {v!r},\n" for k, v in table.items())+"}"))
    count = by_number(dest)
    licences(dest)
    print(f"{len(ICONS)} files, {len(own)} more for {len(SHELL)} icons of shell32, and {', '.join(f"{n}.dll with {len(i)}" for n, i in LIBRARIES.items())}; {count} by number; {len(STRIPS)} toolbars; in {dest}")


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
