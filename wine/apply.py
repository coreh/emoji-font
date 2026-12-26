#!/usr/bin/env python3
"""Puts the Nudge icons into a Wine source tree, before Wine is built:   python3 apply.py path/to/wine

Replaces .ico files that exist there and points icons of shell32 to added ones. Running it twice changes nothing more; `git checkout .` undoes it.
"""
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent/"files"
SHELL = {}


def main():
    if len(sys.argv) != 2 or not (rc := Path(sys.argv[1])/"dlls/shell32/shell32.rc").exists():
        sys.exit(__doc__)
    wine, done = Path(sys.argv[1]), 0
    text = rc.read_bytes().decode("utf8")
    for src in sorted(HERE.rglob("*.ico")):
        to = wine/src.relative_to(HERE)
        if to.exists() or src.name.startswith("nudge_"):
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
    print(f"{done} icon files, {count} icons of shell32 with a picture of their own")


if __name__ == "__main__":
    main()
