#!/usr/bin/env python3
"""A PDF with every picture and its name, for looking things up: emoji, icons, symbols, games, crayons and the icons for Wine.

  build_catalog.py                  -> dist/NudgeCatalog.pdf, from build/ and the assembled sets in dist/
  build_catalog.py --out other.pdf --only symbols games

What has no picture yet is left out, and its chapter says so.
"""
import argparse, functools, io, json, re, sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from reportlab import rl_config
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

ROOT = Path(__file__).resolve().parent
rl_config.useA85 = 0
PAGE = W, H = 595.28, 841.89
MARGIN, TOP, BOTTOM = 40, H-52, 44
INK, SOFT = HexColor("#262A3A"), HexColor("#6F7690")
TONES = {f"1f3f{x}" for x in "bcdef"}


# ---------------------------------------------------------------- type

def inter(weight):
    """Inter as TrueType outlines, which is what reportlab can embed; Helvetica where Inter is not installed."""
    src = Path(f"/usr/share/fonts/opentype/inter/Inter-{weight}.otf")
    if not src.exists():
        return {"Regular": "Helvetica"}.get(weight, "Helvetica-Bold")
    to = ROOT/"build/fonts"/f"Inter-{weight}.ttf"
    if not to.exists():
        from fontTools.pens.cu2quPen import Cu2QuPen
        from fontTools.pens.ttGlyphPen import TTGlyphPen
        from fontTools.ttLib import TTFont as Font, newTable
        to.parent.mkdir(parents=True, exist_ok=True)
        f = Font(src)
        glyphs, order, out = f.getGlyphSet(), f.getGlyphOrder(), {}
        for n in order:
            pen = TTGlyphPen(glyphs)
            glyphs[n].draw(Cu2QuPen(pen, 1.0, reverse_direction=True))
            out[n] = pen.glyph()
        f["loca"], f["glyf"] = newTable("loca"), newTable("glyf")
        f["glyf"].glyphOrder, f["glyf"].glyphs = order, out
        m = f["maxp"]
        m.tableVersion = 0x00010000
        for k in ("maxZones maxTwilightPoints maxStorage maxFunctionDefs maxInstructionDefs maxStackElements maxSizeOfInstructions "
                  "maxComponentElements maxPoints maxContours maxCompositePoints maxCompositeContours maxComponentDepth").split():
            setattr(m, k, 1 if k == "maxZones" else 0)
        for t in ("CFF ", "VORG", "GPOS", "GSUB", "GDEF"):
            if t in f:
                del f[t]
        f["post"].formatType, f["post"].extraNames, f["post"].mapping, f["post"].glyphOrder = 2.0, [], {}, order
        f.sfntVersion = "\0\1\0\0"
        f.save(to)
    pdfmetrics.registerFont(TTFont(f"Inter-{weight}", str(to)))
    return f"Inter-{weight}"


pdfmetrics.registerFont(TTFont("Round", str(ROOT/"assets/fonts/MPLUSRounded1c-Black.ttf")))
TEXT, BOLD = inter("Regular"), inter("SemiBold")
width = functools.lru_cache(None)(pdfmetrics.stringWidth)


def fold(text, font, size, room, most=3):
    """Break a label into lines, after a space, dot, hyphen or underscore, or anywhere if need be."""
    rows, row = [], ""
    for part in re.findall(r"[^ .\-_]*[ .\-_]?", text):
        while part:
            if width((row+part).rstrip(), font, size) <= room:
                row += part; part = ""
            elif row:
                rows.append(row.rstrip()); row = ""
            else:
                n = max(1, next(i for i in range(len(part), 0, -1) if i == 1 or width(part[:i], font, size) <= room))
                rows.append(part[:n]); part = part[n:]
    rows.append(row.rstrip())
    rows = [r for r in rows if r]
    if len(rows) > most:
        rows = rows[:most-1]+[rows[most-1][:-1]+"…"]
    return rows


# ---------------------------------------------------------------- pictures

def picture(path, px, ground="#FFFFFF"):
    return (make_picture if isinstance(path, Image.Image) else stored_picture)(path, px, ground)


def make_picture(path, px, ground):
    """A picture on the colour of the paper, as JPEG: a few KB each, which matters when there are thousands."""
    im = path if isinstance(path, Image.Image) else Image.open(path)
    if getattr(im, "ico", None):
        sizes = sorted(im.ico.sizes())
        im = im.ico.getimage(next((s for s in sizes if s[1] >= px), sizes[-1]))
    im = im.convert("RGBA").convert("RGBa")
    if im.height > px:
        im = im.resize((max(1, round(im.width*px/im.height)), px), Image.LANCZOS)
    im = im.convert("RGBA")
    flat = Image.new("RGBA", im.size, ground); flat.alpha_composite(im)
    out = io.BytesIO()
    flat.convert("RGB").save(out, "JPEG", quality=82, subsampling=0, optimize=True)
    out.seek(0)
    return ImageReader(out), im.width/im.height


stored_picture = functools.lru_cache(None)(make_picture)


def built(k, *places):
    return next((p for d in places if (p := ROOT/"build"/d/f"{k}.png").exists()), None)


# ---------------------------------------------------------------- pages

class Book:
    def __init__(self, out, toc):
        self.c = Canvas(str(out), pagesize=PAGE, pageCompression=1)
        self.c.setTitle("Nudge Emoji: the catalog"); self.c.setSubject("Every picture and its name")
        self.toc, self.marks = toc, []                              # marks of the pass before, and of this one
        self.chapter, self.color, self.y = None, None, TOP

    def text(self, x, y, s, size=9, font=TEXT, color=INK, align="left"):
        self.c.setFont(font, size); self.c.setFillColor(color)
        {"left": self.c.drawString, "center": self.c.drawCentredString, "right": self.c.drawRightString}[align](x, y, s)

    def draw(self, path, x, y, h, px, ground="#FFFFFF"):
        """Draw a picture of height h with its lower left corner at x, y."""
        im, k = picture(path, px, ground)
        self.c.drawImage(im, x, y, h*k, h)
        return h*k

    def page(self):
        """End this page, and head the next one."""
        if self.chapter:
            self.text(W-MARGIN, 24, str(self.c.getPageNumber()), 8, BOLD, SOFT, "right")
        self.c.showPage()
        self.y = TOP
        if self.chapter:
            self.c.setFillColor(self.color); self.c.roundRect(MARGIN, H-34, 5, 11, 2.5, stroke=0, fill=1)
            self.text(MARGIN+11, H-31.5, self.chapter, 8.5, BOLD, SOFT)

    def mark(self, title, level):
        key = f"m{len(self.marks)}"
        self.c.bookmarkHorizontal(key, 0, min(H, self.y+30)); self.c.addOutlineEntry(title, key, level, closed=level == 0)
        self.marks.append((title, level, self.c.getPageNumber(), key, self.color))

    def open(self, title, color, about, heroes):
        """Start a chapter: a coloured panel with a few of its pictures, then what it holds."""
        if self.chapter:
            self.page()
        self.chapter, self.color = title, HexColor(color)
        self.c.setFillColorRGB(1, 1, 1); self.c.rect(0, H-46, W, 46, stroke=0, fill=1)
        self.y = H-30
        self.mark(title, 0)
        top, tall = H-40, 118
        self.c.setFillColor(self.color); self.c.roundRect(MARGIN, top-tall, W-2*MARGIN, tall, 16, stroke=0, fill=1)
        self.text(MARGIN+22, top-tall/2-10, title, 30, "Round", HexColor("#FFFFFF"))
        x = W-MARGIN-18
        for p in heroes[::-1]:
            if p:
                im, k = picture(p, 220, color)
                x -= 62*k; self.c.drawImage(im, x, top-tall/2-31, 62*k, 62); x -= 8
        self.y = top-tall-22
        self.paragraph(about)

    def paragraph(self, text, size=9.5, lead=14):
        for row in fold(text, TEXT, size, W-2*MARGIN, 99):
            self.need(lead)
            self.text(MARGIN, self.y-size, row, size, TEXT, INK); self.y -= lead
        self.y -= 6

    def need(self, h):
        if self.y-h < BOTTOM:
            self.page()

    def heading(self, title, room=70, note="", mark=True, size=14):
        self.need(room+30)
        if self.y < TOP:
            self.y -= 8
        if mark:
            self.mark(title, 1)
        self.text(MARGIN, self.y-size, title, size, "Round", self.color)
        if note:
            self.text(MARGIN+width(title, "Round", size)+8, self.y-size, note, 8, TEXT, SOFT)
        self.y -= size+12

    def grid(self, items, cols, h, px, size=5.6, most=3, ground="#FFFFFF", gap=5):
        """Rows of (picture, label); each row is as high as its longest label asks."""
        cell, lead = (W-2*MARGIN)/cols, size*1.22
        rows = [items[i:i+cols] for i in range(0, len(items), cols)]
        for row in rows:
            labels = [fold(n, TEXT, size, cell-4, most) if n else [] for _, n in row]
            tall = h + max(map(len, labels))*lead + (3 if any(labels) else 0) + gap
            self.need(tall)
            for i, ((p, _), rs) in enumerate(zip(row, labels)):
                mid = MARGIN+cell*(i+.5)
                im, k = picture(p, px, ground)
                t = min(h, (cell-4)/k, h*max(1.5*im.getSize()[1]/px, .4))           # not wider than its cell, nor a tiny one blown up
                self.c.drawImage(im, mid-t*k/2, self.y-(h+t)/2, t*k, t)
                for j, r in enumerate(rs):
                    self.text(mid, self.y-h-3-size*.9-j*lead, r, size, TEXT, INK, "center")
            self.y -= tall
        self.y -= 6


# ---------------------------------------------------------------- what is in it

def emoji_groups():
    """[(group, [(key, name)], [key of a version in a skin tone])], in the order of keyboards."""
    out, seen = [], set()
    for line in (ROOT/"assets/unicode/emoji-test.txt").read_text().splitlines():
        if line.startswith("# group:"):
            out.append((line.split(":", 1)[1].strip(), [], []))
        elif m := re.match(r"([0-9A-F ]+?)\s*; (fully-qualified|component)\s*# \S+ E[\d.]+ (.*)", line):
            codes = [f"{int(c, 16):x}" for c in m[1].split() if c != "FE0F"]
            k = "-".join(codes)
            if k in seen or not built(k, "png"):
                continue
            seen.add(k)
            toned = len(codes) > 1 and TONES & set(codes)
            out[-1][2 if toned else 1].append(k if toned else (k, m[3]))
    rest = sorted(p.stem for p in (ROOT/"build/png").glob("*.png") if p.stem not in seen)
    return [g for g in out if g[1]], rest


def emoji_chapter(b):
    groups, rest = emoji_groups()
    E = lambda s: built(key(s), "png")
    plain, toned = sum(len(g[1]) for g in groups), sum(len(g[2]) for g in groups)
    b.open("Emoji", "#F2A20C", f"{plain:,} emoji with their Unicode names, in the order of an emoji keyboard, and {toned:,} versions in other skin tones, "
           "which follow each group. This is what NudgeEmoji.ttf holds.", [E(s) for s in "😎🥳😺"])
    for name, items, tones in groups:
        b.heading(name, note=f"{len(items)}" + (f" and {len(tones):,} in skin tones" if tones else ""))
        b.grid([(built(k, "png"), n) for k, n in items], 9, 36, 112)
        if tones:
            b.heading(f"{name}: skin tones", 30, mark=False, size=10)
            b.grid([(built(k, "png"), "") for k in tones], 24, 18, 64, gap=3)
    if rest:
        print(f"{len(rest)} pictures in build/png are in no group: {' '.join(rest[:8])}")


def theme(name, size=128):
    return next((ROOT/f"dist/icons/Nudge/{size}x{size}").glob(f"*/{name}.png"), None)


def names_in(context):
    return sorted(p.stem for p in (ROOT/"dist/icons/Nudge/128x128"/context).glob("*.png"))


def icons_chapter(b):
    titles = {"places": "Places and folders", "mimetypes": "Kinds of files", "apps": "Applications", "categories": "Categories", "actions": "Actions",
              "devices": "Devices", "status": "Status", "emblems": "Emblems", "emotes": "Emotes", "intl": "Flags"}
    total = sum(len(names_in(c)) for c in titles)+1
    b.open("Desktop icons", "#2F7DE0", f"NudgeIcons is a freedesktop.org icon theme. These are its {total} standard names, from 16 to 256 px, files and applications "
           "also at 512. Names that are our own have the next chapter.", [theme(n) for n in ("folder-pictures", "system-file-manager", "web-browser")])
    for c, title in titles.items():
        ns = names_in(c)
        b.heading(title, note=str(len(ns)))
        b.grid([(theme(n), n) for n in ns], *((12, 28, 88, 5, 2) if c == "intl" else (9, 36, 112)))
    b.heading("Small sizes", 60, note="up to 24 px, files, folders and applications have a plainer drawing: here the same icons at 16, 24, 48 and 128 px")
    x = MARGIN+6
    b.need(70)
    for n in ("folder-music", "application-pdf", "utilities-terminal"):
        for s, h in ((16, 12), (24, 18), (48, 36), (128, 64)):
            x += b.draw(theme(n, s), x, b.y-64, h, s) + 7
        x += 14
    b.y -= 74


def byo_chapter(b):
    ns = names_in("byo")
    signs = [n for n in ns if n.startswith("license-")]
    b.open("BYO", "#7A4DF0", f"The {len(ns)} names in the theme that no specification has. They are in a directory of their own, byo/.",
           [theme(n) for n in ("org.byo.Agents", "org.byo.ColorPicker", "org.byo.Solitaire")])
    b.heading("Applications and others", note=str(len(ns)-len(signs)))
    b.grid([(theme(n, 512) or theme(n), n) for n in ns if n not in signs], 7, 48, 170, 6.2)
    kinds = [n for n in ("permissive", "weak-copyleft", "copyleft", "strong-copyleft", "public-domain", "restricted", "proprietary", "other", "cc", "cc-attribution",
                         "cc-share-alike", "cc-noncommercial", "cc-no-derivatives") if f"license-{n}" in signs]
    b.heading("Kinds of licences", note="round, each kind with a colour of its own")
    b.grid([(theme(f"license-{n}"), f"license-{n}") for n in kinds], 7, 44, 128, 6.2)
    b.heading("Licences", note="buttons in the colour of their kind")
    b.grid([(theme(n), n) for n in signs if n.removeprefix("license-") not in kinds], 8, 42, 128, 6)


def symbols_chapter(b):
    import sf
    names = {n: built(sf.picture(n), "symbols", "icons", "png") for n in sorted(sf.NAMES) if sf.resolve(n)}
    have = [(p, n) for n, p in names.items() if p]
    less = "" if len(have) == len(names) else f" This edition shows {len(have):,} of them; the others are still being rendered."
    b.open("Symbols", "#12A594", f"NudgeSymbols has pictures for {len(names):,} SF Symbols names, in alphabetical order here. Only the names and what they mean are shared with "
           "Apple's set: every drawing is original. Names that mean the same thing share a picture." + less,
           [names.get(n) for n in ("heart.circle.fill", "folder.badge.plus", "display.2")])
    letters = {}
    for p, n in have:
        letters.setdefault(n[0].upper() if n[0].isalpha() else "0 to 9", []).append((p, n))
    for a, items in letters.items():
        b.heading(a, note=f"{len(items):,}")
        b.grid(items, 10, 30, 92, 4.7, gap=4)


def games_chapter(b):
    d = ROOT/"dist/games"
    if not (d/"cards/768").exists():
        print("no games: run build_games.py first")
        return
    card = lambda n: d/"cards/768"/f"{n}.png"
    b.open("Games", "#D9363E", "NudgeGames has a deck of cards from 96 to 2,048 px high, with backs after those of the old card games, and the pieces of a Minesweeper board "
           "from 16 to 256 px. The court figures, letters and numbers are by Adrian Kennard (CC0).",
           [card(n) for n in ("spades-a", "hearts-q", "back-robot")])
    ranks = "a 2 3 4 5 6 7 8 9 10 j q k".split()
    b.heading("Court cards, aces and jokers")
    b.grid([(card(f"{s}-{r}"), f"{s}-{r}") for s in ("spades", "hearts", "diamonds", "clubs") for r in ("a", "j", "q", "k")]
           + [(card(f"joker-{k}"), f"joker-{k}") for k in ("red", "black")], 6, 108, 420, 6.5)
    b.heading("Number cards")
    b.grid([(card(f"{s}-{r}"), f"{s}-{r}") for s in ("spades", "hearts", "diamonds", "clubs") for r in ranks[1:10]], 9, 72, 260, 6)
    backs = sorted(p.stem for p in (d/"cards/768").glob("back-*.png"))
    hands = [n for n in backs if "sleeve" in n]
    b.heading("Backs", note="-2 is the second picture of an animation, except for the fish, vines and weaves, which are two designs")
    b.grid([(card(n), n) for n in backs if n not in hands], 5, 130, 540, 6.5)
    b.heading("The hand, in every skin tone")
    b.grid([(card(n), n) for t in ("", "-light", "-medium-light", "-medium", "-medium-dark", "-dark") for f in ("", "-2") if (n := f"back-sleeve{t}{f}") in hands], 6, 108, 420, 6.5)
    felt = "#2F8F58"
    b.heading("Places for cards on the table", 110)
    b.need(104)
    b.c.setFillColor(HexColor(felt)); b.c.roundRect(MARGIN, b.y-104, W-2*MARGIN, 104, 10, stroke=0, fill=1)
    slots = sorted(p.stem for p in (d/"cards/768").glob("slot-*.png"))
    for i, n in enumerate(slots):
        mid = MARGIN+(W-2*MARGIN)*(i+.5)/len(slots)
        im, k = picture(card(n), 300, felt)
        b.c.drawImage(im, mid-76*k/2, b.y-84, 76*k, 76)
        b.text(mid, b.y-96, n, 6.2, TEXT, HexColor("#FFFFFF"), "center")
    b.y -= 116
    b.heading("Minesweeper")
    b.grid([(p, p.stem) for p in sorted((d/"mines/256").glob("*.png"))], 10, 38, 128, 6)


def crayons_chapter(b):
    d = ROOT/"dist/crayons"
    if not d.exists():
        return
    red = [Image.open(d/"512"/f"crayon-{i}.png").convert("RGBA") for i in range(10)]

    def paint(im, color):
        """What the shader does: red holds the light on white wax, green the light on black wax."""
        a = np.asarray(im).astype(float)
        c = np.array([int(color[i:i+2], 16)/255 for i in (1, 3, 5)])
        return Image.fromarray(np.dstack([a[..., 1:2]*(1-c)+a[..., :1]*c, a[..., 3]]).round().astype(np.uint8), "RGBA")
    b.open("Crayons", "#E8488B", "NudgeCrayons has one crayon for a colour picker at ten stages of wear, from 128 to 1,024 px. It is red so that a shader can give it any colour: "
           "rgb = mix(tex.ggg, tex.rrr, color.rgb). Only the top wears down, so rows of them can stand in front of each other.",
           [paint(red[i], c) for i, c in ((0, "#FFD21E"), (3, "#2E9BF0"), (8, "#49B84F"))])
    b.heading("Ten stages", 170)
    b.grid([(im, f"crayon-{i}") for i, im in enumerate(red)], 10, 140, 420, 6.5)
    b.heading("Recoloured and stacked", 260)
    tones = ["#F9E04B #FFB02E #F9782E #E5352C #C41E4A #E8488B #B04BD0 #6A48D7 #2F56D9 #2E9BF0 #27B8C4 #1E9E6A #49B84F #9CCB3B".split(),
             "#FFF1A8 #FFD9A0 #FFBC9A #F7A09A #F49AB4 #F6B6DA #DDB3F0 #B9AAF2 #A3B8F7 #A6D8FA #A6E8EA #A5E3C4 #B4E5B0 #DCEFA8".split(),
             "#8A6A14 #8C5A1E #7A3A1C #74201C #661230 #7A2450 #5A2470 #352470 #1C2F74 #1A4F80 #14606A #10543A #2A6030 #55702A".split()]
    room, tall, step = W-2*MARGIN, 150, 46
    b.need(tall+step*2+20)
    rng = np.random.default_rng(4)
    n = len(tones[0])
    sheet = Image.new("RGBA", (round(room*3), (tall+step*2)*3))
    for r, row in enumerate(tones):
        for i, color in enumerate(row):
            im = paint(red[int(rng.integers(0, 10))], color)
            im = im.resize((round(im.width*tall*3/im.height), tall*3), Image.LANCZOS)
            sheet.alpha_composite(im, (round((i+.5)*sheet.width/n-im.width/2), r*step*3))
    im, k = picture(sheet, sheet.height)
    b.c.drawImage(im, MARGIN, b.y-sheet.height/3, room, sheet.height/3)
    b.y -= sheet.height/3+10


def wine_chapter(b):
    d = ROOT/"dist/wine/by-number"
    if not d.exists():
        return
    table = json.loads((d/"numbers.json").read_text())
    ico = lambda m, i: d/table[m][str(i)]
    b.open("Wine", "#8E2A4B", f"NudgeWine replaces the icons of Wine: {sum(map(len, table.values()))} of them, by the file and number that Windows programs ask for. pifmgr.dll, moricons.dll "
           "and imageres.dll don't exist in Wine and are added. A number without a picture is blank in Wine, too.", [ico("shell32.dll", 4), ico("shell32.dll", 16), ico("pifmgr.dll", 27)])
    few = [m for m in table if len(table[m]) < 12]
    for m in ["shell32.dll", *sorted((m for m in table if m not in few and m != "shell32.dll"))]:
        items = sorted(table[m], key=lambda i: (not i.isdigit(), int(i) if i.isdigit() else 0, i))
        b.heading(m, note=str(len(items)))
        b.grid([(ico(m, i), i) for i in items], 12, 32, 96, 6.5)
    b.heading("Other files", note="file and number")
    b.grid([(ico(m, i), f"{m} {i}") for m in sorted(few) for i in table[m]], 9, 32, 96, 5.8)


def cover(b):
    E = lambda s: built(key(s), "png")
    c = b.c
    sky, deep = np.array((0x3B, 0x8E, 0xF3)), np.array((0x1B, 0x4F, 0xC4))
    for i in range(120):
        t = i/119
        c.setFillColorRGB(*((sky*(1-t)+deep*t)/255)); c.rect(0, H-H*(i+1)/120, W, H/120+1, stroke=0, fill=1)

    def put(p, x, y, s):
        im = Image.open(p).convert("RGBA")
        out = io.BytesIO(); im.save(out, "PNG"); out.seek(0)
        c.drawImage(ImageReader(out), x-s/2, y-s/2, s, s, mask="auto")
    rows = ["😀🐱🍕🚀🎈", "🥳🌸🎸🦊⏰", None, "🍓😎🐙🎁🌍", "📷🍄😍⚽🦋", "🎨🐢🍩🤖🌈"]
    ys = [H-88, H-196, 0, 296, 188, 80]
    for r, (row, y) in enumerate(zip(rows, ys)):
        for i, s in enumerate(row or ""):
            if p := E(s):
                put(p, W*(i+.5)/5, y + (10 if (i+r) % 2 else -10), 84)
    white = HexColor("#FFFFFF")
    b.text(W/2, H/2+62, "Nudge Emoji", 60, "Round", white, "center")
    b.text(W/2, H/2+20, "The catalog", 22, "Round", HexColor("#CFE3FF"), "center")
    b.text(W/2, H/2-8, "Emoji, icons, symbols, games, crayons and Wine: every picture and its name", 10.5, TEXT, white, "center")
    c.showPage()


def contents(b):
    b.text(MARGIN, H-86, "Contents", 30, "Round", INK)
    y, col, x = H-122, 0, MARGIN
    wide = (W-2*MARGIN-28)/2
    for title, level, page, k, color in b.toc:
        if level and (len(title) == 1 or title == "0 to 9"):          # the letters of the symbols are only in the sidebar
            continue
        size, lead = (12.5, 25) if level == 0 else (9, 14)
        if y-(60 if level == 0 else 0) < BOTTOM and col == 0:
            col, x, y = 1, MARGIN+wide+28, H-122
        if level == 0:
            y -= 8
        b.text(x + (0 if level == 0 else 10), y, title, size, "Round" if level == 0 else TEXT, color if level == 0 else INK)
        b.text(x+wide, y, str(page), size if level else 11, BOLD if level == 0 else TEXT, color if level == 0 else SOFT, "right")
        b.c.linkRect("", k, (x, y-4, x+wide, y+size), Border="[0 0 0]")
        y -= lead if level else 18
    b.c.showPage()


def key(s):
    return "-".join(f"{ord(ch):x}" for ch in s if ch != "\ufe0f")


CHAPTERS = {"emoji": emoji_chapter, "icons": icons_chapter, "byo": byo_chapter, "symbols": symbols_chapter, "games": games_chapter, "crayons": crayons_chapter, "wine": wine_chapter}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=ROOT/"dist/NudgeCatalog.pdf")
    ap.add_argument("--only", nargs="+", choices=CHAPTERS, default=list(CHAPTERS))
    a = ap.parse_args()
    toc = []
    for _ in range(2):                                              # the second time the page numbers are known
        b = Book(a.out, toc)
        cover(b)
        contents(b)
        for n in a.only:
            CHAPTERS[n](b)
        b.page()
        toc = b.marks
    b.c.save()
    print(f"{b.c.getPageNumber()-1} pages, {a.out.stat().st_size/1e6:.1f} MB: {a.out}")


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))
    main()
