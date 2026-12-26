#!/usr/bin/env python3
"""contact_sheet.py OUT.png [SIZE] [KEY... | module...] [--draft]: grid of finished (or draft) renders."""
import sys
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from emoji import REGISTRY
args = [a for a in sys.argv[1:] if a != "--draft"]
src = "draft" if "--draft" in sys.argv else "png"
out, size = args[0], int(args[1]) if len(args) > 1 else 128
modules = {f.__module__.split(".")[-1] for f in REGISTRY.values()}
keys = [k for a in args[2:] for k in ([x for x, f in REGISTRY.items() if f.__module__ == f"emoji.{a}"] if a in modules else [a])]
keys = keys or list(REGISTRY)
tones = ("1f3fb", "1f3fc", "1f3fd", "1f3fe", "1f3ff")
if len(args) > 2:
    keys = [k for k in keys if k in args or not any(t in k for t in tones)]
n = max(1, min(len(keys), 1400//(size+8)))
im = Image.new("RGB", (n*(size+8), -(-len(keys)//n)*(size+8)), "white")
for i, k in enumerate(keys):
    p = ROOT/f"build/{src}/{k}.png"
    if p.exists():
        a = Image.open(p).resize((size, size), Image.LANCZOS)
        im.paste(a, (i % n*(size+8)+4, i//n*(size+8)+4), a)
im.save(out)
