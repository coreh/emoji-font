#!/usr/bin/env python3
"""compare.py OUT.png [--png] EMOJI...: Apple reference (left) next to our draft or final (right), and ours at 28px.

Uses build/draft unless --png is given or only a finished render exists. References live in reference/ (not in git).
"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
ROOT = Path(__file__).resolve().parent.parent
args = [a for a in sys.argv[1:] if a != "--png"]
out, items = args[0], args[1:]
T, n = 150, 5
W = 2*T+40
im = Image.new("RGB", (min(n, len(items))*W, -(-len(items)//n)*(T+16)), "white")
d = ImageDraw.Draw(im)
strip = lambda s: "-".join(x for x in s.split("-") if x != "fe0f")
apple = {strip(p.stem): p for p in (ROOT/"reference/apple").glob("*.png")}
for i, e in enumerate(items):
    k = strip(e.lower()) if all(c in "0123456789abcdefABCDEF-" for c in e) and len(e) > 3 else "-".join(f"{ord(c):x}" for c in e if c != "\ufe0f")
    x, y = i % n*W, i//n*(T+16)
    order = ("png", "draft") if "--png" in sys.argv else ("draft", "png")
    ours = next((p for p in (ROOT/f"build/{o}/{k}.png" for o in order) if p.exists()), None)
    for p, ox, s in ((apple.get(k), 0, T-14), (ours, T, T-4), (ours, 2*T, 28)):
        if p:
            a = Image.open(p).convert("RGBA").convert("RGBa").resize((s, s), Image.LANCZOS).convert("RGBA")
            im.paste(a, (x+ox+4, y+4), a)
    d.text((x+4, y+T+2), k + ("" if ours else "  NOT DRAWN"), fill="#666")
    d.line([(x+W-3, y), (x+W-3, y+T+12)], fill="#ddd")
im.save(out)
