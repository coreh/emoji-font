#!/usr/bin/env python3
"""Checks the assembled games: every piece at every size, nothing empty, cards with clear corners and a solid middle."""
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from build_games import FINE, HEIGHTS                          # noqa: E402
from games import DRAWN, faces, mines                    # noqa: E402

board = {n for n in DRAWN if DRAWN[n].__module__ == mines.__name__}
deck = {*faces.NAMES, "joker-red", "joker-black", *(n for n in DRAWN if n.startswith(("back-", "slot-")))}
bad, count = [], 0
for kind, names in (("cards", deck), ("mines", board)):
    for h in HEIGHTS[kind]:
        here, ext = ROOT/"dist/games"/kind/str(h), "webp" if h >= FINE else "png"
        found = {p.stem for p in here.glob(f"*.{ext}")}
        bad += [f"{kind}/{h}: missing {n}" for n in sorted(names - found)] + [f"{kind}/{h}: unexpected {n}" for n in sorted(found - names)]
        for n in sorted(names & found):
            im = Image.open(here/f"{n}.{ext}").convert("RGBA")
            a = im.getchannel("A")
            count += 1
            if im.height != h or a.getextrema()[1] < 40:
                bad.append(f"{kind}/{h}/{n}: {im.size} or empty")
            if kind == "cards" and (a.getpixel((0, 0)) > 60 or not n.startswith("slot-") and a.getpixel((im.width//2, h//2)) < 250):
                bad.append(f"{kind}/{h}/{n}: shape of the card")
print(f"{count} pictures checked, {len(bad)} problems", *bad[:40], sep="\n  ")
sys.exit(bool(bad))
