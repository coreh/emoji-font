#!/usr/bin/env python3
"""Checks the assembled icon theme the way a desktop reads it: index.theme, every directory, every name at every size."""
import configparser, os, sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from icons import CONTEXTS, FRAMES                       # noqa: E402

theme = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT/"dist/icons/Nudge"
ini = configparser.ConfigParser(interpolation=None)
ini.optionxform = str
ini.read(theme/"index.theme", encoding="utf8")
bad, seen, dirs = [], {}, ini["Icon Theme"]["Directories"].split(",")
for d in dirs:
    size = int(ini[d]["Size"])
    for f in (theme/d).iterdir():
        if f.is_symlink() and (os.path.isabs(os.readlink(f)) or not f.resolve().is_relative_to(theme.resolve())):
            bad.append(f"{f}: link leaves the theme")
        if not f.exists():
            bad.append(f"{f}: broken link")
            continue
        with Image.open(f) as im:
            im.load()
            want = (size*FRAMES, size) if f.stem == "process-working" else (size, size)
            if im.size != want:
                bad.append(f"{f}: {im.size} instead of {want}")
            if im.convert("RGBA").getchannel("A").getextrema()[1] < 200:
                bad.append(f"{f}: empty")
        seen.setdefault(f.stem, set()).add(size)
sizes = {int(ini[d]["Size"]) for d in dirs}
for context, names in CONTEXTS.values():
    bad += [f"{n}: missing at {sorted(sizes - seen.get(n, set()))}" for n in names if seen.get(n, set()) != sizes]
print(f"{len(seen)} names at {len(sizes)} sizes checked, {len(bad)} problems", *bad[:40], sep="\n  ")
sys.exit(bool(bad))
