"""A desktop put together from the finished files, only by what theme.toml says: shows whether the parts stretch and fit."""
import tomllib
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from .kit import stretch

ROOT = Path(__file__).resolve().parent.parent


def desktop(top, scheme, k, W=1000, H=680, paper=None):
    t = tomllib.loads((top/"theme.toml").read_text())
    C = t["colors"][scheme]
    im = Image.new("RGBA", (W*k, H*k), C["desktop"])
    if paper:
        im.paste(Image.open(paper).convert("RGB").resize((W*k, H*k)), (0, 0))
    d = ImageDraw.Draw(im)
    base = lambda s: ImageFont.truetype(str(next((ROOT/"assets/fonts").glob("*.ttf"))), int(s*k))

    def put(name, x, y, w=None, h=None):
        p = t["parts"][name]
        w, h = w or p["size"][0], h or p["size"][1]
        assert p["stretch"] == "both" or (w == p["size"][0] or p["stretch"] == "x") and (h == p["size"][1] or p["stretch"] == "y"), name
        a = stretch(Image.open(top/scheme/f"{k}x"/f"{name}.png"), w, h, p["slice"], k)
        im.alpha_composite(a, (round(x*k), round(y*k)))

    def say(x, y, s, col="text", size=11.5, shadow=None, mid=False):
        f = base(size)
        x, y = x*k, y*k
        if mid: x -= d.textlength(s, f)/2
        if shadow: d.text((x+k, y+k), s, C[shadow], f, anchor="lm")
        d.text((x, y), s, C.get(col, col), f, anchor="lm")

    def icon(name, x, y, s):
        f = next((ROOT/f"dist/icons/Nudge/{'48x48' if s*k <= 48 else '256x256'}").glob(f"*/{name}.png"), None)
        if f:
            im.alpha_composite(Image.open(f).convert("RGBA").resize((round(s*k),)*2, Image.LANCZOS), (round(x*k), round(y*k)))

    def window(x, y, w, h, title, on=True, pic=None, kind="window", buttons=("minimize", "maximize", "close")):
        st = "active" if on else "inactive"
        bar = t["parts"][f"{kind}-{st}"]["slice"]
        d.rectangle([(x+4)*k, (y+bar[0])*k, (x+w-4)*k, (y+h-3)*k], C["window-background"])
        put(f"{kind}-{st}", x, y, w, h)
        if pic: icon(pic, x+7, y+7, 16)
        say(x+(28 if pic else 9), y+bar[0]/2, title, f"title-text-{st}", 13, "title-text-shadow" if on else None)
        for i, b in enumerate(reversed(buttons)):
            put(f"{b}-{'normal' if on else 'inactive'}", x+w-27-23*i, y+(bar[0]-21)/2)

    def button(x, y, w, s, st="normal"):
        put(f"button-{st}", x, y, w, 23); say(x+w/2, y+11, s, "text-disabled" if st == "disabled" else "text", mid=True)

    # a folder behind
    x, y, w, h = 30, 24, 560, 380
    window(x, y, w, h, "Pictures", False, "folder-pictures", buttons=("minimize", "restore", "close"))
    put("toolbar", x+4, y+30, w-8)
    for i, n in enumerate(("go-previous", "go-next", "go-up", "edit-find")):
        if i == 2: put("toolbutton-hover", x+10+i*30, y+34)
        icon(n, x+14+i*30, y+38, 16)
    d.rectangle([(x+4)*k, (y+62)*k, (x+w-4)*k-1, (y+h-4)*k-1], "#FFFFFF")
    for yy in range(y+62, y+h-4):
        q = (yy-y-62)/(h-66)
        a, b = (tuple(int(C[c][i:i+2], 16) for i in (1, 3, 5)) for c in ("sidebar-top", "sidebar-bottom"))
        d.rectangle([(x+4)*k, yy*k, (x+180)*k, (yy+1)*k-1], tuple(round(m*(1-q)+n*q) for m, n in zip(a, b)))
    for j, (head, kind, rows) in enumerate((("Picture tasks", "primary", ("Show as slides", "Print pictures")), ("Other places", "normal", ("Desktop", "Music", "This computer")))):
        yy = y+74+j*88
        put(f"sidebox-header-{kind}", x+14, yy, 156); put("sidebox-body", x+14, yy+25, 156, 18*len(rows)+10)
        say(x+24, yy+13, head, "#FFFFFF" if kind == "primary" else "panel-text", 11.5); put("sidebox-toggle-open", x+147, yy+3)
        for i, r in enumerate(rows): say(x+26, yy+39+i*18, r, "link", 11)
    for i, n in enumerate(("folder", "folder-pictures", "folder-music", "image-x-generic", "video-x-generic", "text-x-generic")):
        X, Y = x+200+(i % 3)*106, y+82+(i//3)*110
        icon(n, X+22, Y, 48); say(X+46, Y+62, ("Holiday", "Garden", "Songs", "Meadow.png", "Film", "Notes")[i], mid=True, size=11)
    sx, sy, sh = x+w-21, y+62, h-66
    put("scroll-track-vertical", sx, sy, None, sh); put("scroll-up-normal", sx, sy); put("scroll-down-hover", sx, sy+sh-17)
    put("scroll-thumb-vertical-normal", sx, sy+17, None, 120); put("scroll-grip-vertical", sx+5, sy+73)

    # controls in front
    x, y, w, h = 420, 120, 440, 410
    window(x, y, w, h, "Display settings", True, "preferences-system", "dialog", ("help", "close"))
    X = x+14
    for n, st, xx, ww in (("Theme", "normal", 0, 64), ("Screen saver", "hover", 142, 92)): put(f"tab-{st}", X+xx, y+36, ww); say(X+xx+ww/2, y+48, n, mid=True)
    put("tab-page", X, y+56, w-28, h-104)
    put("tab-active", X+62, y+35, 82, 22); say(X+103, y+47, "Appearance", mid=True)
    X, Y = X+16, y+74
    put("group", X, Y, 180, 92); d.rectangle([(X+8)*k, (Y-3)*k, (X+66)*k, (Y+5)*k], "#FCFCFA"); say(X+11, Y, "Options", "link")
    for i, (n, st) in enumerate((("Menu shadows", "on-normal"), ("Large icons", "off-hover"), ("Some of them", "mixed-normal"), ("Not possible", "on-disabled"))):
        put(f"checkbox-{st}", X+12, Y+14+i*18); say(X+31, Y+20.5+i*18, n, "text-disabled" if "dis" in st else "text")
    put("group", X+196, Y, 184, 92); d.rectangle([(X+204)*k, (Y-3)*k, (X+252)*k, (Y+5)*k], "#FCFCFA"); say(X+207, Y, "Colour", "link")
    for i, (n, st) in enumerate((("Blue", "on-normal"), ("Olive", "off-hover"), ("Silver", "off-normal"), ("None", "off-disabled"))):
        put(f"radio-{st}", X+208, Y+14+i*18); say(X+227, Y+20.5+i*18, n, "text-disabled" if "dis" in st else "text")
    Y += 106
    put("field-normal", X, Y, 180, 21); d.rectangle([(X+3)*k, (Y+3)*k, (X+160)*k, (Y+18)*k], C["selection"]); say(X+7, Y+10.5, "Meadow", "selection-text"); put("dropdown-normal", X+162, Y+1)
    put("field-normal", X+196, Y, 70, 21); say(X+203, Y+10.5, "24"); put("spin-up-normal", X+249, Y+.5); put("spin-down-hover", X+249, Y+10.5)
    put("slider-track", X+280, Y+9, 100); put("slider-thumb-normal", X+318, Y)
    Y += 34
    put("progress", X, Y, 180, 16)
    for i in range(11): put("progress-block", X+3+i*10, Y+3)
    put("scroll-track-horizontal", X+196, Y, 184); put("scroll-left-normal", X+196, Y); put("scroll-right-disabled", X+363, Y); put("scroll-thumb-horizontal-hover", X+213, Y, 80); put("scroll-grip-horizontal", X+249, Y+5)
    Y += 28
    put("field-normal", X, Y, 380, 62)
    for i, (n, st, ww) in enumerate((("Name", "normal", 150), ("Size", "hover", 100), ("Changed", "normal", 128))):
        xx = X+1+(0, 150, 250)[i]; put(f"header-{st}", xx, Y+1, ww); say(xx+8, Y+10, n)
    d.rectangle([(X+1)*k, (Y+22)*k, (X+379)*k-1, (Y+40)*k], C["selection"]); say(X+9, Y+31, "Meadow", "selection-text"); say(X+159, Y+31, "2 MB", "selection-text"); say(X+9, Y+50, "Lake")
    Y += 76
    for i, (n, st) in enumerate((("Normal", "normal"), ("Hover", "hover"), ("Pressed", "pressed"), ("Off", "disabled"))): button(X+i*97, Y, 89, n, st)
    button(x+w-180, y+h-37, 80, "OK", "default"); button(x+w-94, y+h-37, 80, "Cancel")
    put("tooltip", x+230, y+h-12, 128, 20); say(x+238, y+h-2, "Closes this window", size=11)

    # start menu
    mx, my, mw = 0, H-30-330, 340
    put("start-menu-header", mx, my, mw); icon("avatar-default", mx+10, my+7, 46); say(mx+66, my+31, "Guest", "#FFFFFF", 17, "title-text-shadow")
    put("start-menu-left", mx, my+62, 180, 228); put("start-menu-right", mx+180, my+62, 160, 228); put("start-menu-footer", mx, my+290, mw)
    for i, (n, s) in enumerate((("web-browser", "Browser"), ("org.byo.Mail", "Mail"), ("org.byo.Notes", "Notes"), ("org.byo.Solitaire", "Solitaire"), ("org.byo.Maps", "Maps"))):
        yy = my+68+i*42
        if i == 1: put("menu-highlight", mx+4, yy, 172, 40)
        icon(n, mx+10, yy+4, 32); say(mx+50, yy+20, s, "selection-text" if i == 1 else "text", 12.5)
    for i, s in enumerate(("Documents", "Pictures", "Music", "This computer", "Settings", "Help")): say(mx+194, my+82+i*30, s, "start-menu-right-text", 12.5)
    say(mx+mw-70, my+310, "Turn off", "#FFFFFF", 12, mid=True)

    # taskbar and the states of the buttons
    put("taskbar", 0, H-30, W); put("start-pressed", 0, H-30, 104); say(46, H-15, "start", "#FFFFFF", 17, "title-text-shadow", True)
    for i, (s, st) in enumerate((("Pictures", "normal"), ("Display settings", "pressed"), ("Mail", "flashing"), ("Notes", "hover"))): put(f"task-{st}", 112+i*150, H-27, 146, 24); say(124+i*150, H-15, s, "taskbar-text", 12)
    put("tray", W-90, H-30, 90); say(W-42, H-15, "12:30", "taskbar-text", 12, mid=True)
    for i, st in enumerate(("normal", "hover", "pressed", "inactive")):
        for j, b in enumerate(("minimize", "maximize", "restore", "close", "help")): put(f"{b}-{st}", 870+j*24, 30+i*25)
    for i, st in enumerate(("normal", "hover", "pressed")): put(f"start-{st}", 880, 140+i*34, 90)
    return im.convert("RGB")
