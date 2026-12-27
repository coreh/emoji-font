#!/usr/bin/env python3
"""Puts the Nudge icons into a Wine source tree, before Wine is built:   python3 apply.py path/to/wine

Replaces .ico files and the bitmaps of toolbars that exist there, points icons of shell32 to added ones, and adds pifmgr.dll, moricons.dll and imageres.dll,
which hold nothing but icons and which Wine doesn't have. Running it twice changes nothing more; `git checkout .` undoes it.
"""
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent/"files"
SHELL = {}


LIBRARIES = "imageres", "moricons", "pifmgr"


def size(bitmap):
    """Width and height: a toolbar with more or fewer pictures than ours must not be replaced."""
    b = bitmap.read_bytes()
    return b[18:26]


def insert(text, line, like):
    """Add a line where it belongs in the alphabet, among the lines that match a pattern."""
    if re.search(rf"(?m)^{re.escape(line)}$", text):
        return text
    before = [m for m in re.finditer(rf"(?m)^{like}$", text) if m[0] < line]
    if not before:
        sys.exit(f"don't know where to put {line!r}: this Wine is too different")
    at = before[-1].end()
    return text[:at]+"\n"+line+text[at:]


def libraries(wine):
    """Add the source of the DLLs, and their names to configure."""
    files = {n: (wine/n).read_bytes().decode("utf8") for n in ("configure.ac", "configure") if (wine/n).exists()}
    added = []
    for name in LIBRARIES:
        to = wine/"dlls"/name
        if to.exists() and "Nudge" not in ((to/f"{name}.rc").read_text(errors="replace") if (to/f"{name}.rc").exists() else ""):
            print(f"this Wine has its own {name}.dll, which stays")
            continue
        if to.exists():
            shutil.rmtree(to)
        shutil.copytree(HERE/"dlls"/name, to)
        added.append(name)
        if "configure.ac" in files:
            files["configure.ac"] = insert(files["configure.ac"], f"WINE_CONFIG_MAKEFILE(dlls/{name})", r"WINE_CONFIG_MAKEFILE\(dlls/[^/\n]+\)")
        if "configure" in files:
            line = f"wine_fn_config_makefile dlls/{name} enable_{name}"
            text = insert(files["configure"], line, r"wine_fn_config_makefile dlls/[^/\n]+ enable_\w+")
            if f"\nenable_{name}\n" not in text:              # the list of options has the same order
                rows = re.findall(r"(?m)^wine_fn_config_makefile dlls/[^/\n]+ (enable_\w+)$", text)
                neighbour = rows[rows.index(f"enable_{name}")-1]
                text = text.replace(f"\n{neighbour}\n", f"\n{neighbour}\nenable_{name}\n", 1)
            files["configure"] = text
    for n, text in files.items():
        (wine/n).write_bytes(text.encode("utf8"))
    return added


def main():
    if len(sys.argv) != 2 or not (rc := Path(sys.argv[1])/"dlls/shell32/shell32.rc").exists():
        sys.exit(__doc__)
    wine, done = Path(sys.argv[1]), 0
    text = rc.read_bytes().decode("utf8")
    added = libraries(wine)
    for src in sorted(p for p in HERE.rglob("*.*") if p.suffix in (".ico", ".bmp") and p.parent.name not in LIBRARIES):
        to = wine/src.relative_to(HERE)
        if to.exists() and src.suffix == ".bmp" and size(to) != size(src):
            print(f"the toolbar {src.relative_to(HERE)} of this Wine has another size and stays")
        elif to.exists() or src.name.startswith("nudge_"):
            shutil.copyfile(src, to); done += 1
        else:
            print(f"this Wine has no {src.relative_to(HERE)}")
    count = 0
    for name, file in SHELL.items():
        text, n = re.subn(rf"(/\* @makedep: resources/)\w+\.ico( \*/\r?\n{name} ICON resources/)\w+\.ico", rf"\g<1>{file}\g<2>{file}", text)
        if not n:                                          # a file that is used again has no makedep line above it
            text, n = re.subn(rf"(?m)^({name} ICON resources/)\w+\.ico", rf"/* @makedep: resources/{file} */\n\g<1>{file}", text)
        count += n
        if not n:
            print(f"this Wine has no {name}")
    rc.write_bytes(text.encode("utf8"))
    print(f"{done} icon and toolbar files, {count} icons of shell32 with a picture of their own, new: {', '.join(added) or 'no DLLs'}")


if __name__ == "__main__":
    main()
