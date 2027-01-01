#!/usr/bin/env python3
"""Checks the assembled symbols: every name in sf/names.txt at every size, links that stay inside, nothing empty, cut off or drawn twice."""
import hashlib, json, os, sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
top = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT/"dist/symbols/Nudge"
names = (ROOT/"sf/names.txt").read_text().split()
index = json.loads((top/"names.json").read_text())
own = [n for n in index if "/" in n]                          # drawn for the names of other libraries
bad, twins = [f"{n}: not in names.json" for n in names if n not in index], {}
for size in (64, 128):
    for n in names+own:
        f = top/str(size)/f"{n}.png"
        if not f.exists():
            bad.append(f"{f}: missing")
        elif f.is_symlink() and os.readlink(f) != "../"*n.count("/")+f"pictures/{index[n]}.png":
            bad.append(f"{f}: links elsewhere than names.json says")
    for f in (top/str(size)/"pictures").iterdir():
        im = Image.open(f).convert("RGBA")
        a = im.getchannel("A")
        if im.size != (size, size):
            bad.append(f"{f}: {im.size}")
        if a.getextrema()[1] < 200 or sum(a.histogram()[128:]) < size*size*.02:
            bad.append(f"{f}: nearly empty")
        solid = a.point(lambda v: 255*(v > 200))
        edge = max(solid.crop(b).histogram()[255] for b in ((0, 0, size, 1), (0, 0, 1, size), (0, size-1, size, size), (size-1, 0, size, size)))
        if edge > size*.3:
            bad.append(f"{f}: cut off at the edge ({edge} px)")
        if size == 128:
            twins.setdefault(hashlib.md5(im.tobytes()).hexdigest(), []).append(f.stem)
others = {k: json.loads((top/f"names-{k}.json").read_text()) for k in ("material", "fluent")}
for k, table in others.items():
    for size in (64, 128):
        d = top/str(size)
        bad += [f"{d/k/n}.png: does not show {to}" for n, to in table.items() if not (d/k/f"{n}.png").exists() or (d/k/f"{n}.png").resolve() != (d/f"{to}.png").resolve()]
        bad += [f"{f}: not in names-{k}.json" for f in (d/k).iterdir() if f.stem not in table]
    bad += [f"{n}: {to} is not in names.json" for n, to in table.items() if to not in index]
same = [v for v in twins.values() if len(v) > 1]
print(f"{len(names)} names, {', '.join(f'{len(t)} of {k}' for k, t in others.items())}, {len(set(index.values()))} pictures checked, {len(bad)} problems", *bad[:40], sep="\n  ")
if same:
    print(f"{len(same)} pictures are stored under several names:", *(" = ".join(v) for v in same[:30]), sep="\n  ")
sys.exit(bool(bad))
