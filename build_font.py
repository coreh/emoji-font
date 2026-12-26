#!/usr/bin/env python3
"""Pack build/png/*.png into a CBDT/CBLC colour bitmap font: build/<family>.ttf"""
import io
import re
from functools import partial
from multiprocessing import Pool
from pathlib import Path

from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.fontBuilder import FontBuilder
from fontTools.ttLib import newTable
from fontTools.ttLib.tables import E_B_L_C_ as eblc
from fontTools.ttLib.tables.BitmapGlyphMetrics import SmallGlyphMetrics
from fontTools.ttLib.tables.C_B_D_T_ import cbdt_bitmap_format_17
from PIL import Image

FAMILY = "Nudge Emoji"
ROOT = Path(__file__).resolve().parent
UPEM, ASCENT, DESCENT = 2048, 1900, -500
STRIKES = {109: 128, 55: 64, 27: 32}       # ppem: bitmap pixels
ADVANCE = round(UPEM*128/109)
VS16, ZWJ = 0xFE0F, 0x200D


def spellings():
    """Every spelling in emoji-test.txt (with and without variation selectors), by unselected key."""
    out = {}
    for line in open(ROOT/"assets/unicode/emoji-test.txt", encoding="utf8"):
        if m := re.match(r"([0-9A-F ]+);", line):
            cps = [int(x, 16) for x in m[1].split()]
            out.setdefault("-".join(f"{c:x}" for c in cps if c != VS16), []).append(cps)
    return out


def bitmap(px, path):
    """Downscaled PNG, reduced to a 256 colour palette (with alpha) unless that visibly hurts."""
    import imagequant
    import oxipng
    im = Image.open(path).convert("RGBa").resize((px, px), Image.LANCZOS).convert("RGBA")
    best = None
    for q in (partial(imagequant.quantize_pil_image, im, dithering_level=.7, max_colors=256), lambda: im):
        buf = io.BytesIO()
        q().save(buf, "PNG", optimize=True)
        best = min(best or buf.getvalue(), buf.getvalue(), key=len)
    return oxipng.optimize_from_memory(best, level=4, strip=oxipng.StripChunks.all())


def main():
    pngs = {p.stem: p for p in sorted((ROOT/"build/png").glob("*.png"))}
    name = lambda k: "u" + k.replace("-", "_")
    seqs = {k: [int(x, 16) for x in k.split("-")] for k in pngs}
    singles = {v[0]: name(k) for k, v in seqs.items() if len(v) == 1}
    blank = [".notdef", "space", "vs16", "zwj"]
    # Sequence parts that have no drawing of their own yet still need a glyph to ligate from.
    parts = sorted({cp for v in seqs.values() for cp in v if len(v) > 1} - {*singles, VS16, ZWJ})
    blank += [f"part{cp:x}" for cp in parts]
    glyphs = [name(k) for k in pngs]

    fb = FontBuilder(UPEM, isTTF=True)
    fb.setupGlyphOrder(blank + glyphs)
    cmap = {0x20: "space", VS16: "vs16", ZWJ: "zwj", **{cp: f"part{cp:x}" for cp in parts}, **singles}
    fb.setupCharacterMap(cmap)
    fb.setupHorizontalMetrics({g: (0 if g in ("vs16", "zwj") or g.startswith("part") else UPEM//4 if g == "space" else ADVANCE, 0)
                               for g in blank + glyphs})
    fb.setupHorizontalHeader(ascent=ASCENT, descent=DESCENT)
    fb.setupNameTable({"familyName": FAMILY, "styleName": "Regular", "version": "Version 0.1",
                       "psName": FAMILY.replace(" ", "") + "-Regular", "fullName": FAMILY,
                       "copyright": "Copyright 2026 Marco Buono (https://github.com/coreh/emoji-font)",
                       "licenseDescription": "This Font Software is licensed under the SIL Open Font License, Version 1.1. "
                                             "This license is available with a FAQ at: https://openfontlicense.org",
                       "licenseInfoURL": "https://openfontlicense.org"})
    fb.setupOS2(sTypoAscender=ASCENT, sTypoDescender=DESCENT, usWinAscent=ASCENT, usWinDescent=-DESCENT)
    fb.setupPost(keepGlyphNames=False)
    font = fb.font
    font["head"].flags |= 1 << 3
    font["maxp"].tableVersion = 0x00005000
    font["maxp"].numGlyphs = len(blank + glyphs)

    rules, every = [], spellings()
    for k, v in seqs.items():
        if len(v) > 1:
            for w in {tuple(v), *map(tuple, every.get(k, []))}:
                rules.append(([cmap[cp] for cp in w], name(k)))
    if rules:
        rules.sort(key=lambda r: -len(r[0]))
        addOpenTypeFeaturesFromString(font, "languagesystem DFLT dflt;\nfeature ccmp {\n" + "".join(
            f"  sub {' '.join(a)} by {b};\n" for a, b in rules) + "} ccmp;\n")

    cblc, cbdt = newTable("CBLC"), newTable("CBDT")
    cblc.version = cbdt.version = 3.0
    cblc.strikes, cbdt.strikeData = [], []
    for ppem, px in STRIKES.items():
        data = {}
        top = round(px*ASCENT/(ASCENT-DESCENT))
        with Pool() as pool:
            images = pool.map(partial(bitmap, px), pngs.values(), 16)
        for k, im in zip(pngs, images):
            g = data[name(k)] = cbdt_bitmap_format_17(b"", font)
            m = g.metrics = SmallGlyphMetrics()
            m.height = m.width = px
            m.BearingX, m.BearingY, m.Advance = 0, top, round(ADVANCE*ppem/UPEM)
            g.imageData = im
        cbdt.strikeData.append(data)
        s = eblc.Strike()
        t = s.bitmapSizeTable
        t.startGlyphIndex, t.endGlyphIndex = len(blank), len(blank+glyphs)-1
        t.colorRef, t.ppemX, t.ppemY, t.bitDepth, t.flags = 0, ppem, ppem, 32, 1
        for d in ("hori", "vert"):
            line = eblc.SbitLineMetrics()
            for f in ("caretSlopeNumerator", "caretSlopeDenominator", "caretOffset", "minOriginSB", "minAdvanceSB",
                      "maxBeforeBL", "minAfterBL", "pad1", "pad2"):
                setattr(line, f, 0)
            line.ascender, line.descender, line.widthMax = top, top-px, px
            setattr(t, d, line)
        # Index format 1: swash mishandles format 4.
        sub = eblc.eblc_index_sub_table_1(b"", font)
        sub.names, sub.indexFormat, sub.imageFormat = glyphs, 1, 17
        sub.firstGlyphIndex, sub.lastGlyphIndex = t.startGlyphIndex, t.endGlyphIndex
        s.indexSubTables = [sub]
        cblc.strikes.append(s)
    font["CBLC"], font["CBDT"] = cblc, cbdt
    for tag in ("glyf", "loca"):
        if tag in font:
            del font[tag]
    out = ROOT/f"build/{FAMILY.replace(' ', '')}.ttf"
    font.save(out)
    print(f"{out}: {len(glyphs)} emoji, {len(rules)} ligatures, {out.stat().st_size/1e6:.1f} MB")


if __name__ == "__main__":
    main()
