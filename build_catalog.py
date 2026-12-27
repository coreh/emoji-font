#!/usr/bin/env python3
"""A PDF with every picture and its name, for looking things up: emoji, icons, symbols, games, crayons and the icons for Wine.

  build_catalog.py                  -> dist/NudgeCatalog.pdf, from build/ and the assembled sets in dist/
  build_catalog.py --out other.pdf --only symbols games

It looks like the catalogs of graphic arts suppliers and picture libraries of the early 1990s: Helvetica, hairlines and reference numbers. The typeface
comes from the package fonts-urw-base35. The pages have no colour of their own, which would change how the pictures look.
What has no picture yet is left out, and its chapter says so.
"""
import argparse, functools, io, json, re, sys
from pathlib import Path

import numpy as np
from PIL import Image
from reportlab import rl_config
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas

ROOT = Path(__file__).resolve().parent
rl_config.useA85 = 0
PAGE = W, H = 595.28, 841.89
MARGIN, TOP, BOTTOM = 40, H-78, 48
INK, SOFT, RULE, WHITE = HexColor("#111114"), HexColor("#6A6C74"), HexColor("#B9BBC2"), HexColor("#FFFFFF")
EDITION = "Edition 1, winter 2026\u201327"
TONES = {f"1f3f{x}" for x in "bcdef"}


# ---------------------------------------------------------------- type

def typeface(name, path, instead):
    """A typeface with TrueType outlines, which is what reportlab can embed; one of the built-in ones where it is not installed."""
    src = Path("/usr/share/fonts/opentype")/path
    if not src.exists():
        print(f"{src} is not installed, {instead} takes its place")
        return instead
    to = ROOT/"build/fonts"/f"{src.stem}.ttf"
    if not to.exists():
        from fontTools.pens.cu2quPen import Cu2QuPen
        from fontTools.pens.ttGlyphPen import TTGlyphPen
        from fontTools.ttLib import TTFont as Font, newTable
        to.parent.mkdir(parents=True, exist_ok=True)
        f = Font(src)
        glyphs, order, out = f.getGlyphSet(), f.getGlyphOrder(), {}
        for n in order:
            pen = TTGlyphPen(glyphs)
            glyphs[n].draw(Cu2QuPen(pen, f["head"].unitsPerEm/1000, reverse_direction=True))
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
    pdfmetrics.registerFont(TTFont(name, str(to)))
    return name


TEXT = typeface("Narrow", "urw-base35/NimbusSansNarrow-Regular.otf", "Helvetica")
BOLD = typeface("NarrowBold", "urw-base35/NimbusSansNarrow-Bold.otf", "Helvetica-Bold")
ROMAN = typeface("Sans", "urw-base35/NimbusSans-Regular.otf", "Helvetica")
HEAVY = typeface("SansBold", "urw-base35/NimbusSans-Bold.otf", "Helvetica-Bold")
TIGHT = {HEAVY: -.035}                                              # headlines are set tight, in parts of their size


@functools.lru_cache(None)
def width(s, font, size):
    return pdfmetrics.stringWidth(s, font, size) + (TIGHT.get(font, 0)*size*len(s) if size > 11 else 0)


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

COMMON = set("with and the for from fill circle square rectangle left right down badge slash inverse application".split())


class Book:
    def __init__(self, out, toc, words):
        self.c = Canvas(str(out), pagesize=PAGE, pageCompression=1)
        self.c.setTitle("Nudge Emoji: catalog"); self.c.setSubject("Every picture and its name")
        self.toc, self.marks = toc, []                              # marks of the pass before, and of this one
        self.index, self.words = words, {}                          # in the same way: word -> pages
        self.chapter, self.number, self.section, self.y = None, 0, "", TOP
        self.guide, self.count = [], 0

    def text(self, x, y, s, size=9, font=TEXT, color=INK, align="left"):
        x -= {"left": 0, "center": .5, "right": 1}[align]*width(s, font, size)
        t = self.c.beginText(x, y)
        t.setFont(font, size); t.setFillColor(color); t.setCharSpace(TIGHT.get(font, 0)*size if size > 11 else 0); t.textOut(s); t.setCharSpace(0)
        self.c.drawText(t)

    def rule(self, y, thick=.4, x=MARGIN, to=W-MARGIN, color=INK):
        self.c.setFillColor(color); self.c.rect(x, y, to-x, thick, stroke=0, fill=1)

    def block(self, rows, x, y, size=9.5, lead=13, font=ROMAN, color=INK):
        for r in rows:
            self.text(x, y, r, size, font, color); y -= lead
        return y

    def furniture(self, opening):
        """What every page has: the running head with the numbers on the page, the folio, and a tab with the number of the chapter at the edge."""
        n = self.c.getPageNumber()
        right = n % 2 == 1
        a, z, to = (MARGIN, W-MARGIN, "right") if right else (W-MARGIN, MARGIN, "left")
        if self.number:
            y = H-78-self.number*46
            self.c.setFillColor(INK); self.c.rect(W-15 if right else 0, y, 15, 34, stroke=0, fill=1)
            self.text(W-7.5 if right else 7.5, y+13, str(self.number), 11, HEAVY, WHITE, "center")
        if not opening:
            self.text(MARGIN, H-41, self.chapter, 10.5, HEAVY)
            if self.section:
                self.text(MARGIN+width(self.chapter, HEAVY, 10.5)+9, H-41, self.section, 10.5, ROMAN, SOFT)
            if self.guide:
                first, last = self.guide[0], self.guide[-1]
                self.text(W-MARGIN, H-41, first if first == last else f"{first}\u2013{last}", 9, ROMAN, INK, "right")
            self.rule(H-50, .9)
        self.text(z, 25, str(n), 10.5, HEAVY, INK, to)
        self.text(a, 25, "Nudge Emoji", 7.5, ROMAN, SOFT, "left" if right else "right")

    def page(self, opening=False):
        """End this page and go on to the next one."""
        if self.chapter:
            self.furniture(opening)
        self.c.showPage()
        self.y, self.guide = TOP, []

    def mark(self, title, level):
        key = f"m{len(self.marks)}"
        self.c.bookmarkHorizontal(key, 0, min(H, self.y+20)); self.c.addOutlineEntry(title, key, level, closed=level == 0)
        self.marks.append((title, level, self.c.getPageNumber(), key))

    def open(self, title, copy, facts, shown):
        """The first page of a chapter: its number, a few pictures at a good size, what it is, and the facts in a table. shown: (picture, name), three of them."""
        self.number = list(NUMBERS).index(title)+1
        self.chapter, self.section, self.count = title, "", 0
        self.y = H; self.mark(title, 0)
        self.text(MARGIN-9, H-236, str(self.number), 250, HEAVY)
        self.text(W-MARGIN, H-236, title, 46, HEAVY, INK, "right")
        cell, y = (W-2*MARGIN)/3, H-290
        for i, (p, name) in enumerate(shown):
            x = MARGIN+cell*i
            if p:
                im, k = picture(p, 420)
                t = min(146, (cell-20)/k)
                self.c.drawImage(im, x+(cell-14)/2-t*k/2, y-20-(146+t)/2, t*k, t)
            self.rule(y, .4, x, x+cell-14); self.text(x, y-11, name, 8.5, TEXT, SOFT)
        y -= 196
        self.rule(y, .9)
        col = (W-2*MARGIN-24)/2
        self.block(fold(copy, ROMAN, 10, col, 99), MARGIN, y-22, 10, 14.2)
        x, y = MARGIN+col+24, y-22
        for k, v in facts:
            self.text(x, y, k, 9.5, HEAVY); self.text(W-MARGIN, y, v, 9.5, ROMAN, INK, "right")
            self.rule(y-6.5, .4, x, W-MARGIN); y -= 20
        self.page(opening=True)

    def need(self, h):
        if self.y-h < BOTTOM:
            self.page()

    def heading(self, title, room=70, note="", mark=True, small=False):
        tall = 16 if small else 34
        if self.y-room-tall-14 < BOTTOM:
            self.page()
        if not small:
            self.section = title
        if self.y < TOP:
            self.y -= 4 if small else 14
        if mark:
            self.mark(title, 1)
        if small:
            self.text(MARGIN, self.y-9, title, 9, HEAVY)
        else:
            self.text(MARGIN, self.y-15, title, 19, HEAVY)
        self.text(W-MARGIN, self.y-(9 if small else 15), note, 9, ROMAN, SOFT, "right")
        self.y -= tall

    def grid(self, items, cols, h, px, size=6.8, most=3, numbers=True, plain=False):
        """Rows of (picture, name) between hairlines, as high as the longest name asks; every item has a number to refer to it by."""
        cell, lead, c = (W-2*MARGIN)/cols, size*1.12, self.c
        for start in range(0, len(items), cols):
            row = items[start:start+cols]
            labels = [fold(n, TEXT, size, cell-6, most) if n else [] for _, n in row]
            tall = h+5 if plain else h+13+(size if numbers else 0)+max(map(len, labels))*lead+5
            self.need(tall)
            if not plain:
                self.rule(self.y, .4)
            for i, ((p, name), rs) in enumerate(zip(row, labels)):
                x, top = MARGIN+cell*i, self.y-(0 if plain else 6)
                if p:
                    im, k = picture(p, px)
                    t = min(h, (cell-6)/k, h*max(1.5*im.getSize()[1]/px, .4))           # not wider than its cell, nor a tiny one blown up
                    c.drawImage(im, x, top-(h+t)/2, t*k, t)
                y = top-h-3-size
                if numbers:
                    self.count += 1
                    ref = f"{self.number*10000+self.count}"
                    self.text(x, y, ref, size-.6, BOLD); y -= lead
                    self.guide.append(ref)
                for r in rs:
                    self.text(x, y, r, size, TEXT); y -= lead
                if name and numbers:
                    for w in set(re.findall(r"[a-z]{3,}", name.lower())) - COMMON:
                        self.words.setdefault(w, set()).add(c.getPageNumber())
            self.y -= tall
        if not plain:
            self.rule(self.y, .4)
        self.y -= 8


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


def big(s):
    """An emoji, large if build/hero has it: EMOJI_SIZE=1024 python -c "import render; render.work(['1f60e'], False, 'hero')"."""
    return built(key(s), "hero", "png")


def emoji_chapter(b):
    groups, rest = emoji_groups()
    plain, toned = sum(len(g[1]) for g in groups), sum(len(g[2]) for g in groups)
    b.open("Emoji",
           f"The complete set of Unicode emoji as a colour font. Every picture is a three dimensional model, drawn in one style and lit from the upper left. The {plain:,} emoji "
           "are shown in the order of an emoji keyboard, with their Unicode names. Versions in other skin tones follow each group.",
           [("File", "NudgeEmoji.ttf"), ("Emoji", f"{plain:,}"), ("Versions in skin tones", f"{toned:,}"), ("Standard", "Unicode Emoji 18.0"), ("Sizes", "32, 64, 128 px"),
            ("Licence", "SIL Open Font License 1.1")],
           [(big("😎"), "smiling face with sunglasses"), (big("🦊"), "fox"), (big("🚀"), "rocket")])
    for name, items, tones in groups:
        b.heading(name, note=f"{len(items)}")
        b.grid([(built(k, "png"), n) for k, n in items], 9, 38, 116)
        if tones:
            b.heading(f"{name}: skin tones", 30, f"{len(tones):,}", mark=False, small=True)
            b.grid([(built(k, "png"), "") for k in tones], 24, 18, 64, numbers=False, plain=True)
    if rest:
        print(f"{len(rest)} pictures in build/png are in no group: {' '.join(rest[:8])}")
    b.page()


def theme(name, size=128):
    return next((ROOT/f"dist/icons/Nudge/{size}x{size}").glob(f"*/{name}.png"), None)


def names_in(context):
    return sorted(p.stem for p in (ROOT/"dist/icons/Nudge/128x128"/context).glob("*.png"))


def large(n):
    from icons import ICONS
    return built(ICONS[n], "icons", "png")


def icons_chapter(b):
    titles = {"places": "Places and folders", "mimetypes": "Kinds of files", "apps": "Applications", "categories": "Categories", "actions": "Actions",
              "devices": "Devices", "status": "Status", "emblems": "Emblems", "emotes": "Emotes", "intl": "Flags"}
    total = sum(len(names_in(c)) for c in titles)
    b.open("Desktop icons",
           "An icon theme for every desktop that follows the freedesktop.org standard. It covers the whole icon naming specification, and adds folders and kinds of files that are in "
           "daily use. Files, folders and applications have a second, plainer drawing for sizes from 16 to 24 px.",
           [("File", "NudgeIcons.tar.xz"), ("Names", f"{total}"), ("Sizes", "16\u2013256 px"), ("Files and applications", "16\u2013512 px"), ("Format", "PNG, icon theme"), ("Licence", "MIT")],
           [(theme("folder-pictures", 256), "folder-pictures"), (large("application-pdf"), "application-pdf"), (large("web-browser"), "web-browser")])
    for c, title in titles.items():
        ns = names_in(c)
        b.heading(title, note=f"{len(ns)}")
        b.grid([(theme(n), n) for n in ns], *((12, 28, 88, 6.4, 2) if c == "intl" else (9, 38, 116)))
    b.heading("Actual sizes", 110, "16, 24, 48 and 128 px")
    b.need(84)
    b.rule(b.y, .4)
    x = MARGIN
    for n in ("folder-music", "application-pdf", "utilities-terminal"):
        for s, h in ((16, 12), (24, 18), (48, 36), (128, 64)):
            im, k = picture(theme(n, s), s)
            b.c.drawImage(im, x, b.y-74, h*k, h); x += h*k+7
        x += 14
    b.y -= 84
    b.page()


def byo_chapter(b):
    ns = names_in("byo")
    signs = [n for n in ns if n.startswith("license-")]
    b.open("BYO",
           "Icons whose names are in no standard: applications of the BYO desktop, and signs for software licences. The general signs are round and have a colour for each kind of "
           "licence. The licences themselves are rectangular, in the colour of their kind. All are in a directory of their own, byo, in the icon theme.",
           [("File", "NudgeIcons.tar.xz"), ("Directory", "byo"), ("Applications and others", f"{len(ns)-len(signs)}"), ("Licence signs", f"{len(signs)}"), ("Sizes", "16\u2013512 px"), ("Licence", "MIT")],
           [(large("org.byo.Agents"), "org.byo.Agents"), (large("org.byo.ColorPicker"), "org.byo.ColorPicker"), (theme("license-gpl-3", 256), "license-gpl-3")])
    b.heading("Applications and others", note=f"{len(ns)-len(signs)}")
    b.grid([(theme(n, 512) or theme(n), n) for n in ns if n not in signs], 7, 50, 176, 7.2)
    kinds = [n for n in ("permissive", "weak-copyleft", "copyleft", "strong-copyleft", "public-domain", "restricted", "proprietary", "other", "cc", "cc-attribution",
                         "cc-share-alike", "cc-noncommercial", "cc-no-derivatives") if f"license-{n}" in signs]
    b.heading("Kinds of licences", note=f"{len(kinds)}")
    b.grid([(theme(f"license-{n}"), f"license-{n}") for n in kinds], 7, 44, 128, 7.2)
    b.heading("Licences", note=f"{len(signs)-len(kinds)}")
    b.grid([(theme(n), n) for n in signs if n.removeprefix("license-") not in kinds], 7, 44, 128, 7.2)
    b.page()


def sign(n):
    import sf
    return built(sf.picture(n), "symbols", "icons", "png")


def symbols_chapter(b):
    import sf
    names = {n: sign(n) for n in sorted(sf.NAMES) if sf.resolve(n)}
    have = [(p, n) for n, p in names.items() if p]
    less = "" if len(have) == len(names) else f" This edition shows {len(have):,} of them; the others are in preparation."
    b.open("Symbols",
           f"Pictures for {len(names):,} SF Symbols names, for use on any system. Only the names and their meaning are shared with Apple's set; every drawing is original. Signs are "
           "outlines, and solid when the name ends in .fill. Names with the same meaning share a picture."+less,
           [("File", "NudgeSymbols.tar.xz"), ("Names", f"{len(names):,}"), ("Sizes", "64, 128 px"), ("Format", "PNG, names.json"), ("Order", "Alphabetical"), ("Licence", "MIT")],
           [(names["calendar"], "calendar"), (names["10.circle"], "10.circle"), (names["camera.fill"], "camera.fill")])
    letters = {}
    for p, n in have:
        letters.setdefault(n[0].upper() if n[0].isalpha() else "0\u20139", []).append((p, n))
    for a, items in letters.items():
        b.heading(a, note=f"{len(items):,}")
        b.grid(items, 9, 30, 92, 6.4)
    b.page()


def games_chapter(b):
    d = ROOT/"dist/games"
    if not (d/"cards/768").exists():
        print("no games: run build_games.py first")
        return
    card = lambda n: d/"cards/768"/f"{n}.webp"
    backs = sorted(p.stem for p in (d/"cards/768").glob("back-*.webp"))
    b.open("Games",
           "Playing cards with a linen finish, and the pieces of a mine field. The deck has court cards, two jokers and a choice of backs; some backs come in two pictures that "
           "alternate. The hand that holds cards is available in every skin tone.",
           [("File", "NudgeGames.tar.xz"), ("Cards", "52, and 2 jokers"), ("Backs", str(len(backs))), ("Cards, height", "96\u20132,048 px"), ("Mine field", "16\u2013256 px"),
            ("Licence", "MIT; court figures CC0")],
           [(card("spades-a"), "spades-a"), (card("hearts-q"), "hearts-q"), (card("back-robot"), "back-robot")])
    ranks = "a 2 3 4 5 6 7 8 9 10 j q k".split()
    suits = ("spades", "hearts", "diamonds", "clubs")
    b.heading("Aces, court cards and jokers", 130, "18")
    b.grid([(card(f"{s}-{r}"), f"{s}-{r}") for s in suits for r in ("a", "j", "q", "k")] + [(card(f"joker-{k}"), f"joker-{k}") for k in ("red", "black")], 6, 104, 420, 7.5)
    b.heading("Number cards", 100, "36")
    b.grid([(card(f"{s}-{r}"), f"{s}-{r}") for s in suits for r in ranks[1:10]], 9, 70, 260, 7.2)
    hands = [n for n in backs if "sleeve" in n]
    b.heading("Backs", 150, f"{len(backs)-len(hands)}")
    b.grid([(card(n), n) for n in backs if n not in hands], 5, 128, 540, 7.5)
    b.heading("Backs with a hand", 130, f"{len(hands)}")
    b.grid([(card(n), n) for t in ("", "-light", "-medium-light", "-medium", "-medium-dark", "-dark") for f in ("", "-2") if (n := f"back-sleeve{t}{f}") in hands], 6, 104, 420, 7.5)
    slots = sorted(p.stem for p in (d/"cards/768").glob("slot-*.webp"))
    b.heading("Places on the table", 100, f"{len(slots)}")
    b.grid([(on(card(n), "#9A9A9A"), n) for n in slots], 8, 76, 300, 7.2)
    pieces = sorted((d/"mines/256").glob("*.png"))
    b.heading("Mine field", note=f"{len(pieces)}")
    b.grid([(p, p.stem) for p in pieces], 9, 38, 128, 6.8)
    b.page()


def on(p, color):
    """A picture that is see-through, on a ground of that colour."""
    im = Image.open(p).convert("RGBA")
    out = Image.new("RGBA", im.size, color); out.alpha_composite(im)
    return out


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
    b.open("Crayons",
           "A wax crayon for colour pickers, in ten stages of wear from new to blunt with a torn paper. It is supplied in red. A shader gives it any other colour: rgb = mix(tex.ggg, "
           "tex.rrr, color.rgb). Only the upper end wears down, so that rows of crayons can stand in front of each other.",
           [("File", "NudgeCrayons.tar.xz"), ("Stages of wear", "10"), ("Colours", "Any, with a shader"), ("Sizes", "128\u20131,024 px"), ("Format", "PNG"), ("Licence", "MIT")],
           [(paint(red[0], "#2E9BF0"), "crayon-0"), (paint(red[4], "#FFB02E"), "crayon-4"), (paint(red[9], "#49B84F"), "crayon-9")])
    b.heading("Stages of wear", 170, "10")
    b.grid([(im, f"crayon-{i}") for i, im in enumerate(red)], 10, 140, 420, 7.5)
    b.heading("Coloured and stacked", 270, "42 colours")
    tones = ["#F9E04B #FFB02E #F9782E #E5352C #C41E4A #E8488B #B04BD0 #6A48D7 #2F56D9 #2E9BF0 #27B8C4 #1E9E6A #49B84F #9CCB3B".split(),
             "#FFF1A8 #FFD9A0 #FFBC9A #F7A09A #F49AB4 #F6B6DA #DDB3F0 #B9AAF2 #A3B8F7 #A6D8FA #A6E8EA #A5E3C4 #B4E5B0 #DCEFA8".split(),
             "#8A6A14 #8C5A1E #7A3A1C #74201C #661230 #7A2450 #5A2470 #352470 #1C2F74 #1A4F80 #14606A #10543A #2A6030 #55702A".split()]
    room, tall, step = W-2*MARGIN, 150, 46
    rng = np.random.default_rng(4)
    n = len(tones[0])
    sheet = Image.new("RGBA", (round(room*3), (tall+step*2)*3))
    for r, row in enumerate(tones):
        for i, color in enumerate(row):
            im = red[int(rng.integers(0, 10))]
            im = paint(im.resize((round(im.width*tall*3/im.height), tall*3), Image.LANCZOS), color)
            sheet.alpha_composite(im, (round((i+.5)*sheet.width/n-im.width/2), r*step*3))
    im, k = picture(sheet, sheet.height)
    b.rule(b.y, .4)
    b.c.drawImage(im, MARGIN, b.y-8-sheet.height/3, room, sheet.height/3)
    b.y -= sheet.height/3+18
    b.page()


def wine_chapter(b):
    d = ROOT/"dist/wine/by-number"
    if not d.exists():
        return
    table = json.loads((d/"numbers.json").read_text())
    ico = lambda m, i: d/table[m][str(i)]
    W_ = lambda n: built(n, "wine")
    b.open("Wine",
           "Icons for Wine, which runs Windows programs on other systems. They are listed by the file and the number under which programs ask for them. pifmgr.dll, moricons.dll and "
           "imageres.dll are not part of Wine and are added. A number without a picture is blank in Wine as well.",
           [("File", "NudgeWine.tar.xz"), ("Icons", f"{sum(map(len, table.values()))}"), ("Before Wine is built", "apply.py"), ("After Wine is built", "by-number"), ("Format", "ICO"), ("Licence", "MIT")],
           [(W_("wizard-hat"), "pifmgr.dll 28"), (W_("wine-files"), "winefile.exe 100"), (W_("race-car"), "pifmgr.dll 29")])
    few = [m for m in table if len(table[m]) < 12]
    for m in ["shell32.dll", *sorted(m for m in table if m not in few and m != "shell32.dll")]:
        items = sorted(table[m], key=lambda i: (not i.isdigit(), int(i) if i.isdigit() else 0, i))
        b.heading(m, note=f"{len(items)}")
        b.grid([(ico(m, i), i) for i in items], 12, 32, 96, 7.5, numbers=False)
    b.heading("Toolbars")
    from wine.strips import HIST, STD, STRIPS, VIEW
    bars = dict.fromkeys(n for names in (HIST, STD, VIEW, *(n for _, n in STRIPS.values())) for n in names if n != ".")
    from build_wine import source
    b.grid([(source(n), n.removeprefix("bar-")) for n in bars], 12, 24, 96, 6.8, numbers=False)
    b.heading("Other files")
    b.grid([(ico(m, i), f"{m} {i}") for m in sorted(few) for i in table[m]], 9, 32, 96, 6.8, numbers=False)
    b.page()


def index(b):
    """Words of the names, and the pages they are on."""
    words = {w: sorted(p) for w, p in b.index.items() if len(p) < 16}
    b.number, b.chapter, b.section = 0, "Index", ""
    b.mark("Index", 0)
    b.text(MARGIN, b.y-15, "Index", 19, HEAVY); b.y -= 34
    cols, gap, size, lead = 6, 10, 6.6, 8.1
    wide = (W-2*MARGIN-gap*(cols-1))/cols

    def spans(p):
        out = []
        for n in p:
            if out and n == out[-1][1]+1:
                out[-1][1] = n
            else:
                out.append([n, n])
        return ", ".join(str(a) if a == z else f"{a}\u2013{z}" for a, z in out)
    col, y, letter = 0, b.y, ""

    def room(h):
        nonlocal col, y
        if y-h < BOTTOM:
            col += 1
            if col == cols:
                b.page(); col = 0
            y = b.y
    for w in sorted(words):
        if w[0] != letter:
            letter = w[0]
            room(26); y -= 6 if y < b.y else 0
            b.text(MARGIN+col*(wide+gap), y-9, letter.upper(), 9, HEAVY); y -= 13
        rows = fold(f"{w}  {spans(words[w])}", TEXT, size, wide, 4)
        room(len(rows)*lead)
        for j, r in enumerate(rows):
            b.text(MARGIN+col*(wide+gap)+(6 if j else 0), y-size, r, size); y -= lead
    b.page()


def cover(b):
    c = b.c
    b.text(MARGIN-6, H-116, "Nudge", 112, HEAVY)
    b.text(MARGIN, H-176, "Emoji, icons and symbols", 21, HEAVY)
    b.text(W-MARGIN, H-176, "Catalog", 21, HEAVY, INK, "right")
    b.text(MARGIN, H-193, EDITION, 10, ROMAN, SOFT)
    import sf
    rows = ["😀 🚀 🍓 🎸 🦊 🌍", "@folder-pictures 😎 @license-mit 🐙 #camera.fill 🍕", "🎈 @org.byo.Agents 🌸 ~wizard-hat 🐱 @application-pdf", "🎁 #10.circle 🤖 @org.byo.ColorPicker 🌈 ⏰",
            "@web-browser 🍩 ~race-car 🐢 @license-gpl-3 🥳", "📷 🦋 🏆 🍄 @org.byo.Maps ⚽"]
    cell = W/6
    top = cell*6
    for r, row in enumerate(rows):
        for i, s in enumerate(row.split()):
            p = large(s[1:]) if s[0] == "@" else sign(s[1:]) if s[0] == "#" else built(s[1:], "wine") if s[0] == "~" else big(s)
            if p:
                im, k = picture(p, 300)
                t = cell*.68
                c.drawImage(im, cell*(i+.5)-t*k/2, top-cell*(r+.5)-t/2, t*k, t)
    for i in range(6):
        b.rule(top-cell*i, .5, 0, W)
        if i:
            c.setFillColor(INK); c.rect(cell*i, 0, .5, top, stroke=0, fill=1)
    c.showPage()


NUMBERS = {"Emoji": "The font", "Desktop icons": "The icon theme", "BYO": "Our own names in the theme", "Symbols": "Pictures for SF Symbols names", "Games": "Playing cards and mine field",
           "Crayons": "For colour pickers", "Wine": "Icons by file and number"}


def contents(b):
    c = b.c
    b.text(MARGIN-2, H-92, "Contents", 46, HEAVY)
    heads = [i for i, m in enumerate(b.toc) if m[1] == 0]
    y, x = H-128, MARGIN+178
    for j, i in enumerate(heads):
        title, _, page, k = b.toc[i]
        subs = [m for m in b.toc[i+1:heads[j+1] if j+1 < len(heads) else None] if len(m[0]) > 1 and m[0] != "0\u20139"]
        b.rule(y, .9)
        n = list(NUMBERS).index(title)+1 if title in NUMBERS else ""
        b.text(MARGIN, y-17, str(n), 14, HEAVY); b.text(MARGIN+20, y-17, title, 14, HEAVY); b.text(W-MARGIN, y-17, str(page), 14, HEAVY, INK, "right")
        b.text(MARGIN+20, y-30, NUMBERS.get(title, ""), 9, ROMAN, SOFT)
        c.linkRect("", k, (MARGIN, y-34, x-10, y), Border="[0 0 0]")
        line, wide = y-16, 148                                      # the sections in two columns
        for q, (t, _, pg, kk) in enumerate(subs):
            at = x+(q % 2)*(wide+12)
            b.text(at, line, t, 9, ROMAN); b.text(at+wide-8, line, str(pg), 9, ROMAN, SOFT, "right")
            c.linkRect("", kk, (at, line-3, at+wide, line+9), Border="[0 0 0]")
            if q % 2:
                line -= 13
        if not subs:
            b.text(x, line, {"Symbols": "0\u20139, A to Z", "Index": "Words in the names"}.get(title, ""), 9, ROMAN)
            line -= 13
        y = min(y-44, line-(13 if len(subs) % 2 else 0)-6)
    b.rule(y, .9)
    b.text(MARGIN, 25, "2", 10.5, HEAVY)
    b.text(W-MARGIN, 25, "Nudge Emoji", 7.5, ROMAN, SOFT, "right")
    c.showPage()


def supply(b):
    """The last page: the files, how to use them, and the licences."""
    c = b.c
    b.number, b.chapter, b.section = 0, "Files and licences", ""
    b.y = H; b.mark("Files and licences", 0)
    b.text(MARGIN-1, H-92, "Files and licences", 46, HEAVY)
    goods = [("NudgeEmoji.ttf", "Emoji", "Install it as a font."), ("NudgeIcons.tar.xz", "Desktop icons, BYO", "Unpack it in ~/.local/share/icons and select the theme Nudge."),
             ("NudgeSymbols.tar.xz", "Symbols", "PNG files by name; names.json lists which names share a picture."), ("NudgeGames.tar.xz", "Games", "PNG files, the large cards WebP, in directories by height."),
             ("NudgeCrayons.tar.xz", "Crayons", "PNG files in directories by height."), ("NudgeWine.tar.xz", "Wine", "Run apply.py on the source of Wine, or take the files in by-number.")]
    x = [MARGIN, MARGIN+118, MARGIN+224, W-MARGIN]
    y = H-134
    for at, t in zip(x, ("File", "Chapter", "Use")):
        b.text(at, y, t, 9.5, HEAVY)
    b.text(x[3], y, "Size", 9.5, HEAVY, INK, "right")
    b.rule(y-7, .9); y -= 21
    for f, what, how in goods:
        size = (ROOT/"dist"/f).stat().st_size/1e6 if (ROOT/"dist"/f).exists() else 0
        rows = fold(how, ROMAN, 9.5, 230, 3)
        b.text(x[0], y, f, 9.5, ROMAN); b.text(x[1], y, what, 9.5, ROMAN); b.text(x[3], y, f"{size:.0f} MB" if size else "In preparation", 9.5, ROMAN, INK, "right")
        y = b.block(rows, x[2], y, 9.5, 12.5)+4
        b.rule(y, .4); y -= 14.5
    b.text(MARGIN, y-6, "All files are in the directory dist of github.com/coreh/emoji-font.", 9.5, ROMAN)
    c.linkURL("https://github.com/coreh/emoji-font", (MARGIN, y-10, MARGIN+300, y+6))
    y -= 58
    b.text(MARGIN, y, "Licences", 19, HEAVY); y -= 12
    for t, v in (("Font", "SIL Open Font License 1.1"), ("All other pictures, and the programs that make them", "MIT"), ("Flags", "flag-icons, MIT"),
                 ("Court figures, letters and numbers of the playing cards", "Adrian Kennard, CC0"), ("Lettering on signs", "M PLUS Rounded 1c, SIL Open Font License 1.1"), ("Names of emoji", "Unicode, Inc.")):
        b.rule(y, .4); y -= 13; b.text(MARGIN, y, t, 9.5, ROMAN); b.text(W-MARGIN, y, v, 9.5, ROMAN, INK, "right"); y -= 6
    b.rule(y, .4)
    note = ("SF Symbols is a trademark of Apple Inc., Windows is a trademark of Microsoft Corporation. Neither company is connected with this catalog. The five-digit numbers refer to "
            "this edition only.")
    b.block(fold(note, ROMAN, 8.5, W-2*MARGIN, 4), MARGIN, y-20, 8.5, 11.5, ROMAN, SOFT)
    b.page(opening=True)


def key(s):
    return "-".join(f"{ord(ch):x}" for ch in s if ch != "\ufe0f")


CHAPTERS = {"emoji": emoji_chapter, "icons": icons_chapter, "byo": byo_chapter, "symbols": symbols_chapter, "games": games_chapter, "crayons": crayons_chapter, "wine": wine_chapter}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=ROOT/"dist/NudgeCatalog.pdf")
    ap.add_argument("--only", nargs="+", choices=CHAPTERS, default=list(CHAPTERS))
    a = ap.parse_args()
    toc, words = [], {}
    for _ in range(3):                                              # the page numbers are known the second time, the length of the index the third
        b = Book(a.out, toc, words)
        cover(b)
        contents(b)
        for n in a.only:
            CHAPTERS[n](b)
        index(b)
        supply(b)
        toc, words = b.marks, b.words
    b.c.save()
    print(f"{b.c.getPageNumber()-1} pages, {a.out.stat().st_size/1e6:.1f} MB: {a.out}")


if __name__ == "__main__":
    sys.path.insert(0, str(ROOT))
    main()
