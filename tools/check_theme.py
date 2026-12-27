#!/usr/bin/env python3
"""Checks the theme: every part in every scheme and scale, its size, and that what gets stretched is plain along its length."""
import sys, tomllib
from pathlib import Path

import numpy as np
from PIL import Image

top = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent/"dist/theme/Meadow"
t = tomllib.loads((top/"theme.toml").read_text())
bad, n = [], 0


def check(f, p, k):
    if not f.exists():
        return bad.append(f"{f}: missing")
    im = Image.open(f).convert("RGBA")
    w, h = p["size"]
    if im.size != (w*k, h*k):
        return bad.append(f"{f}: {im.size}")
    a = np.asarray(im).astype(int)
    a = a*(a[..., 3:] > 0)                                       # colour of what is clear does not count
    top_, r, b, l = (v*k for v in p["slice"])
    if p["stretch"] in ("x", "both"):                            # columns between the ends are all the same
        m = a[:, l:w*k-r]
        if m.shape[1] < 1 or np.abs(m-m[:, :1]).max() > 3 and not (p.get("fade") == "x" and np.abs(np.diff(m, axis=1)).max() < 12):
            bad.append(f"{f}: not plain from left to right ({np.abs(m-m[:, :1]).max()})")
    if p["stretch"] in ("y", "both"):                            # rows may run from one colour to another, but without steps
        m = a[top_:h*k-b]
        if len(m) < 1 or len(m) > 1 and np.abs(np.diff(m, axis=0)).max() > 26:
            bad.append(f"{f}: a step from top to bottom ({np.abs(np.diff(m, axis=0)).max()})")


own = tomllib.loads((top/"byo/parts.toml").read_text())["parts"]
for s in t["schemes"]:
    for k in t["scales"]:
        d = top/s/f"{k}x"
        bad += [f"{f}: not in theme.toml" for f in d.glob("*.png") if f.stem not in t["parts"]]
        for name, p in t["parts"].items():
            check(d/f"{name}.png", p, k); n += 1
        for name, p in own.items():
            check(top/"byo"/s/(f"{name}@{k}x.png" if k > 1 else f"{name}.png"), p, k); n += 1
print(n, "pictures checked,", len(bad), "problems", *(f"\n  {x}" for x in bad[:60]))
sys.exit(bool(bad))
