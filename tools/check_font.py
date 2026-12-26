#!/usr/bin/env python3
"""Checks renders are not clipped and that every emoji shapes to exactly one drawn glyph."""
import sys
from pathlib import Path
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from PIL import Image
ROOT = Path(__file__).resolve().parent.parent
path = ROOT/"build/NudgeEmoji.ttf"
RUNS_OFF = {"26d3", "1faa2", "1f9ec"}          # drawn to continue past the frame, see render.py
bad = []
for p in (ROOT/"build/png").glob("*.png"):
    a = Image.open(p).getchannel("A")
    w, h = a.size
    if max(a.crop(b).getextrema()[1] for b in ((0, 0, w, 1), (0, h-1, w, h), (0, 0, 1, h), (w-1, 0, w, h))) > 100 and p.stem not in RUNS_OFF:      # fainter is only shadow
        bad.append(f"{p.stem} touches the canvas edge")
tt = TTFont(path)
order = tt.getGlyphOrder()
drawn = [set(d) for d in tt["CBDT"].strikeData]
font = hb.Font(hb.Face(hb.Blob.from_file_path(str(path))))
n = 0
for p in (ROOT/"build/png").glob("*.png"):
    cps = [int(x, 16) for x in p.stem.split("-")]
    for v in ([cps] if cps[0] >= 0x1F000 else [cps, [cps[0], 0xFE0F, *cps[1:]]]):
        buf = hb.Buffer()
        buf.add_str("".join(map(chr, v)))
        buf.guess_segment_properties()
        hb.shape(font, buf)
        got = [order[i.codepoint] for i, q in zip(buf.glyph_infos, buf.glyph_positions) if q.x_advance]
        n += 1
        if len(got) != 1 or not all(got[0] in d for d in drawn):
            bad.append(f"{[hex(c) for c in v]} shapes to {got}")
print(f"{n} sequences checked, {len(bad)} problems", *bad, sep="\n  ")
sys.exit(bool(bad))
