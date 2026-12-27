#!/usr/bin/env python3
"""Playing cards and Minesweeper pieces.

  build_games.py --draft [name ...]    quick, small, into build/games-draft
  build_games.py --render -j 4         final renders of what has none yet, into build/games
  build_games.py                       assemble dist/games
"""
import argparse, os, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from build_icons import licences, render_all, work      # noqa: E402


def cut(im, area):
    """Trim a render to the piece itself, with corners of its own."""
    from PIL import Image, ImageDraw
    w, h, r = area
    n, s = im.width, im.width/2.14                       # 2.14 units across, see render.setup()
    box = [n/2-w*s, n/2-h*s, n/2+w*s, n/2+h*s]
    k = 4
    big = (round((box[2]-box[0])*k), round((box[3]-box[1])*k))
    im = im.convert("RGBa").resize(big, Image.BICUBIC, box).convert("RGBA")
    a = Image.new("L", big, 0)
    ImageDraw.Draw(a).rounded_rectangle((0, 0, big[0]-1, big[1]-1), r*s*k, 255)
    solid = Image.new("RGBA", big, im.getpixel((big[0]//2, big[1]//40)))
    solid.alpha_composite(im)                            # nothing shines through at the rim
    solid.putalpha(a)
    return solid


def art(name):
    from PIL import Image
    return Image.open(ROOT/"build/games"/f"{name}.png").convert("RGBA")


def on_paper(ink, paper):
    """Ink takes on the light and the soft edge of the paper it is on."""
    import numpy as np
    from PIL import Image
    p, i = (np.asarray(x).astype(float)/255 for x in (paper, ink.resize(paper.size, Image.LANCZOS)))
    a, light = i[..., 3:], p[..., :3]/p[..., :3].max()
    rgb = light*(1-a + i[..., :3]*a)
    return Image.fromarray((np.dstack([rgb, p[..., 3]])*255+.5).astype(np.uint8), "RGBA")


LARGEST = (1515, 2048)
CELLS = 118                                              # threads across the width of a card


def linen(im):
    """The finish of good playing cards: a fine weave pressed into the stock, catching the light from the upper left.

    Threads lie over and under each other in turn, so that each cell is a small pillow higher along one of the two directions. In small
    sizes the weave averages out to nothing.
    """
    import numpy as np
    from PIL import Image
    w, h = im.size
    p = w/CELLS
    x, y = (np.arange(w)+.5)/p, ((np.arange(h)+.5)/p)[:, None]
    over = np.where((np.floor(x)+np.floor(y)) % 2, 1., -1.)
    u, v = (x % 1)*2-1, (y % 1)*2-1                      # -1 to 1 within a cell
    # slopes of a pillow that is round across the thread on top and nearly flat along it
    gx = -u*np.where(over > 0, 1., .35)*(1-v**4*.5)
    gy = -v*np.where(over > 0, .35, 1.)*(1-u**4*.5)
    light = (gx + gy)*.5                                 # facing the lamp or away from it
    seam = np.clip(np.maximum(np.abs(u), np.abs(v))-.72, 0, 1)/.28
    X, Y = (np.arange(w)+.5)/w, ((np.arange(h)+.5)/h)[:, None]
    sheen = np.exp(-(((X*.8+Y)-.42)/.3)**2)              # the coat is glossier where the lamp is mirrored
    a = np.asarray(im).astype(float)/255
    gain = 1 + (.05+.035*sheen)*light - .035*seam
    gloss = (.03+.05*sheen)*np.clip(light, 0, 1)
    rgb = np.clip(a[..., :3]*gain[..., None] + gloss[..., None], 0, 1)
    return Image.fromarray((np.dstack([rgb, a[..., 3]])*255+.5).astype(np.uint8), "RGBA")


BORDER = .032                                            # white rim around the picture on a back, as a part of the card's width


def back(name, paper):
    from PIL import Image, ImageDraw
    from games import CARD
    im, (w, h) = cut(art(name), CARD).convert("RGB"), paper.size
    b = round(w*BORDER)
    size = (w-2*b, h-2*b)
    mask = Image.new("L", (size[0]*4, size[1]*4))
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size[0]*4-1, size[1]*4-1), w*.085/1.42*4*.75, 255)
    ink = Image.new("RGBA", paper.size)
    im = im.resize(size, Image.LANCZOS).convert("RGBA"); im.putalpha(mask.resize(size, Image.LANCZOS))
    ink.paste(im, (b, b))
    return on_paper(ink, paper)


def cards():
    """Every card as (name, picture) at the largest size."""
    from games import CARD, DRAWN, faces
    paper = cut(art("paper"), CARD)
    paper = paper.resize(LARGEST, 1)
    k = LARGEST[1]/960
    for n, (suit, rank) in faces.NAMES.items():
        yield n, on_paper(faces.face(suit, rank, k), paper)
    for n in ("red", "black"):
        yield f"joker-{n}", on_paper(faces.joker(art(f"jester-{n}"), n, k), paper)
    for n in DRAWN:
        if n.startswith("back-"):
            yield n, back(n, paper)
        elif n.startswith("slot-"):
            yield n, cut(art(n), CARD).resize(paper.size, 1)


FINE = 768                                               # from this height on cards are WebP: the linen makes PNG files five to ten times as large
HEIGHTS = {"cards": (96, 192, 288, 384, 768, 2048), "mines": (16, 24, 32, 48, 64, 128, 256)}


def assemble(dest):
    import shutil
    from concurrent.futures import ThreadPoolExecutor
    from games import AREA, DRAWN, mines
    if dest.exists():
        shutil.rmtree(dest)
    jobs = [("cards", n, im if n.startswith("slot-") else linen(im)) for n, im in cards()]
    for n in DRAWN:
        if DRAWN[n].__module__ == mines.__name__:
            jobs.append(("mines", n, cut(art(n), AREA[n]) if AREA[n] else art(n)))

    def save(job):
        d, n, im = job
        for h in HEIGHTS[d]:
            w = round(h*71/96) if d == "cards" else round(h*13/23) if n.startswith("led-") else h
            p = dest/d/str(h)/f"{n}.{'webp' if h >= FINE else 'png'}"
            p.parent.mkdir(parents=True, exist_ok=True)
            small = im.convert("RGBa").resize((w, h), 1).convert("RGBA")
            small.save(p, quality=92, method=5) if h >= FINE else small.save(p, optimize=True)
    with ThreadPoolExecutor() as pool:
        list(pool.map(save, jobs))
    shutil.copy(ROOT/"assets/cards/README.md", dest/"COURT-CARDS.md")
    licences(dest)
    print(f"{len(jobs)} pieces in {dest}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*")
    ap.add_argument("--draft", action="store_true")
    ap.add_argument("--render", action="store_true")
    ap.add_argument("-j", type=int, default=2)
    ap.add_argument("--worker", help=argparse.SUPPRESS)
    a = ap.parse_args()
    from games import AREA, DRAWN
    if a.worker:
        import render
        from emojikit import canvas, lines
        render.RUNS_OFF |= {n for n in a.names if AREA[n]}      # these fill the frame on purpose
        bad = 0
        for n in a.names:
            render.AREA = AREA[n] and AREA[n][:2]
            lines.SHADOW = 0 if AREA[n] or n.startswith("jester") else .34
            canvas.outline.__defaults__ = (.0045 if n.startswith("back-") else .0075,)       # fine lines for fine detail
            bad |= work([n], Path(a.worker), DRAWN)
        sys.exit(bad)
    if a.draft or a.render:
        if a.render:
            from games import CARD
            names = a.names or list(DRAWN)
            whole = [n for n in names if AREA[n] == CARD]        # cards may be shown large on fine screens
            os.environ["EMOJI_SIZE"] = "2048"
            os.environ.setdefault("EMOJI_SAMPLES", "12")
            bad = render_all(whole, False, a.j, "games", __file__)
            os.environ["EMOJI_SIZE"] = "1024"
            os.environ["EMOJI_SAMPLES"] = "24"
            sys.exit(bad | render_all([n for n in names if n not in whole], False, a.j, "games", __file__))
        sys.exit(render_all(a.names or list(DRAWN), True, a.j, "games", __file__))
    assemble(ROOT/"dist/games")


if __name__ == "__main__":
    main()
