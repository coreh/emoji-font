#!/usr/bin/env python3
"""Checks the assembled Wine icons by reading the files back: every .ico, every toolbar, and by-number/numbers.json.

  check_wine.py [path/to/wine]      with a Wine source tree, also that each toolbar has the size of the one it replaces
"""
import json, struct, sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from build_wine import sizes                               # noqa: E402
from wine import ICONS, STRIPS                             # noqa: E402
from wine.strips import GREY                               # noqa: E402

here = ROOT/"dist/wine"
wine = Path(sys.argv[1]) if len(sys.argv) > 1 else None
bad, icons = [], 0
for p in sorted(here.rglob("*.ico")):
    b = p.read_bytes()
    n = struct.unpack("<3H", b[:6])[2]
    dims = []
    for i in range(n):
        w, h, *_, length, at = struct.unpack("<4B2H2I", b[6+16*i:22+16*i])
        dims.append(w or 256)
        if at+length > len(b):
            bad.append(f"{p}: picture {i} is cut off")
    icons += 1
    path = p.relative_to(here/"files").as_posix() if p.is_relative_to(here/"files") else ""
    if path in ICONS and "pd32" not in path and not ICONS[path].startswith("pages:") and tuple(dims) != tuple(sizes(path)):
        bad.append(f"{path}: sizes {dims}")
for path, (s, names) in STRIPS.items():
    b = (here/"files"/path).read_bytes()
    at, w, h, bits = (*struct.unpack("<I", b[10:14]), *struct.unpack("<ii", b[18:26]), struct.unpack("<H", b[28:30])[0])
    if (w, h, bits) != (s*len(names), s, 32) or len(b) != at+w*h*4 or struct.unpack("<I", b[2:6])[0] != len(b):
        bad.append(f"{path}: {w} x {h}, {bits} bits, {len(b)} bytes"); continue
    im = Image.frombytes("RGBA", (w, h), b[at:], "raw", "BGRA").transpose(1)
    for i, n in enumerate(names):
        cell = im.crop((i*s, 0, i*s+s, s))
        if (len(set(cell.get_flattened_data())) > 8) == (n == "."):
            bad.append(f"{path}: place {i} ({n})")
        if path in GREY and cell.getchannel("A").getextrema() != (255, 255):
            bad.append(f"{path}: place {i} is not opaque")
        if path not in GREY and any(p[:3] != (0, 0, 0) for p in cell.get_flattened_data() if not p[3]):
            bad.append(f"{path}: place {i} has colours where it is clear")
    if wine and (wine/path).read_bytes()[18:26] != b[18:26]:
        bad.append(f"{path}: this Wine has {struct.unpack('<ii', (wine/path).read_bytes()[18:26])}")
table = json.loads((here/"by-number/numbers.json").read_text())
bad += [f"by-number: no {f}" for icons_ in table.values() for f in icons_.values() if not (here/"by-number"/f).exists()]
print(f"{icons} .ico files, {len(STRIPS)} toolbars and {sum(map(len, table.values()))} numbers checked, {len(bad)} problems", *bad[:40], sep="\n  ")
sys.exit(bool(bad))
