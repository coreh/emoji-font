#!/usr/bin/env python3
"""Checks the flat vectors: each is well-formed, has only paths, is neither empty nor cut off, and the one-colour ones have no colour of their own."""
import io, json, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from xml.etree import ElementTree

import cairosvg
from PIL import Image

top = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent/"dist/flat"


def one(f):
    text = f.read_text()
    try:
        root = ElementTree.fromstring(text)
    except ElementTree.ParseError as e:
        return f"{f}: {e}"
    if {e.tag.split("}")[1] for e in root.iter()} != {"svg", "path"}:
        return f"{f}: has more than paths"
    mono = "symbolic" in f.parts or "mono" in f.parts
    if mono != ("currentColor" in text) or mono and "#" in text.replace("http://www.w3.org", ""):
        return f"{f}: wrong colours"
    if re.search(r"nan|inf|e-", " ".join(re.findall(r' d="([^"]*)"', text))):
        return f"{f}: bad numbers"
    im = Image.open(io.BytesIO(cairosvg.svg2png(text.replace("currentColor", "#000").encode(), output_width=48, output_height=48))).getchannel("A")
    solid = im.point(lambda v: 255*(v > 128))
    if solid.histogram()[255] < 40:
        return f"{f}: nearly empty"
    if max(solid.crop(b).histogram()[255] for b in ((0, 0, 48, 1), (0, 0, 1, 48), (0, 47, 48, 48), (47, 0, 48, 48))) > 8:
        return f"{f}: cut off"


if __name__ == "__main__":
    files = [f for f in top.rglob("*.svg") if not f.is_symlink()]
    with ProcessPoolExecutor(4) as ex:
        bad = [b for b in ex.map(one, files, chunksize=100) if b]
    links = [f for f in top.rglob("*.svg") if f.is_symlink()]
    bad += [f"{f}: leads nowhere" for f in links if not f.exists()]
    index = json.loads((top/"NudgeFlatSymbols/names.json").read_text())
    bad += [f"{n}: {kind} differs from names.json" for kind in ("mono", "color") for n, v in index.items() if v[kind] != (top/f"NudgeFlatSymbols/{kind}/{n}.svg").exists()]
    for k in ("material", "fluent"):
        table = json.loads((top/f"NudgeFlatSymbols/names-{k}.json").read_text())
        for kind in ("mono", "color"):
            d = top/"NudgeFlatSymbols"/kind
            bad += [f"{d/k/n}.svg: does not show {to}" for n, to in table.items() if (d/f"{to}.svg").exists() and (d/k/f"{n}.svg").resolve() != (d/f"{to}.svg").resolve()]
    print(f"{len(files)} pictures and {len(links)} names checked, {len(bad)} problems", *bad[:40], sep="\n  ")
    sys.exit(bool(bad))
