#!/usr/bin/env python3
"""Drafts names of the symbol set and puts each next to its reference: sf_check.py out.png name ...   (--keep: reuse drafts)"""
import subprocess, sys, tempfile
from pathlib import Path

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
keep = "--keep" in sys.argv
out, *names = [a for a in sys.argv[1:] if a != "--keep"]
import sf                                                # noqa: E402
names = [sf.plain(n) for n in names]
undrawn = [n for n in names if not sf.resolve(n)]
have = lambda n: ROOT/f"build/symbols-draft/{n}.png"
if todo := [n for n in names if n not in undrawn and not (keep and have(n).exists())]:
    subprocess.run([sys.executable, ROOT/"build_symbols.py", "--draft", "-j", "3", *todo])
with tempfile.TemporaryDirectory() as d:
    subprocess.run([sys.executable, ROOT/"tools/sf_sheet.py", f"{d}/r.png", *names], check=True)
    ref = Image.open(f"{d}/r.png").convert("RGB")
C, W, H = 10, 172, 142
im = Image.new("RGB", (C*W, -(-len(names)//C)*H), "white")
draw = ImageDraw.Draw(im)
for i, n in enumerate(names):
    x, y = i % C*W, i//C*H
    r = ref.crop((6+i % 14*100, 6+i//14*92, 104+i % 14*100, 62+i//14*92))
    im.paste(r.resize((49, 28), Image.LANCZOS), (x+122, y+20))
    if have(n).exists():
        a = Image.open(have(n)).convert("RGBA").resize((118, 118), Image.LANCZOS)
        im.paste(a, (x+2, y+18), a)
        b = a.resize((24, 24), Image.LANCZOS)
        im.paste(b, (x+132, y+90), b)
    draw.text((x+3, y+3), n[-28:], fill="black")
im.save(out)
