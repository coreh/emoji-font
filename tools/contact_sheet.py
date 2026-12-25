#!/usr/bin/env python3
"""contact_sheet.py OUT.png [SIZE] [KEY...]: grid of build/png renders, plus tiny versions."""
import sys
from pathlib import Path
from PIL import Image
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from emoji import REGISTRY
out, size = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 128
keys = sys.argv[3:] or list(REGISTRY)
n = max(1, min(len(keys), 1400//(size+8)))
im = Image.new("RGB", (n*(size+8), -(-len(keys)//n)*(size+8)), "white")
for i, k in enumerate(keys):
    p = ROOT/f"build/png/{k}.png"
    if p.exists():
        a = Image.open(p).resize((size, size), Image.LANCZOS)
        im.paste(a, (i % n*(size+8)+4, i//n*(size+8)+4), a)
im.save(out)
