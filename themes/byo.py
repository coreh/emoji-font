"""The parts BYO/OS draws its own controls with, under its own names, sizes and slices: no signs, no text, the look of Meadow."""
from .kit import dk, lt, mix
from .meadow import SCHEMES, band, gloss, grip_colors, shell

FADES = {"scroll-thumb", "scroll-thumb-hover", "scroll-thumb-pressed"}   # from one colour to another from left to right, also when stretched
PARTS = {}                                                # name -> (width, height, slice, stretch, drawing)


def part(name, w, h, cut, states=("",), stretch="both"):
    def deco(fn):
        for s in states:
            PARTS[f"{name}-{s}" if s else name] = (w, h, cut, stretch, lambda a, p, s=s: fn(a, p, s))
        return fn
    return deco


@part("button", 21, 21, (4, 4, 4, 4), ("", "hover", "pressed", "primary", "primary-hover", "primary-pressed"))
def button(a, p, s):
    shell(a, p, {"": "normal", "primary": "default", "primary-hover": "default", "primary-pressed": "pressed"}.get(s, s))
    if s in ("primary-hover", "primary-pressed"):
        k = p["select"]
        a.put(a.rr(1, 1, 20, 20, 2), k, .1)
        a.put(a.ring(1, 1, 20, 20, 2, 2), a.down(0, 21, lt(k, .5), lt(k, .25), k) if s == "primary-hover" else a.down(0, 21, k, lt(k, .25), lt(k, .45)))


@part("titlebar", 32, 28, (6, 6, 4, 6), ("active", ""))
def titlebar(a, p, s):
    c = p["frame"] if s else p["idle"]
    a.put(a.rr(0, 0, 32, 28, (4, 4, 0, 0)), a.down(0, 28, *gloss(c)))
    a.put(a.ring(0, 0, 32, 40, (4, 4, 0, 0), 1), dk(c, .34), .55)


def window_button(red):
    def draw(a, p, s):
        c = p["close"] if red else p["frame"]
        c = {"": c, "inactive": mix(c, p["idle"], .62 if red else .8), "hover": lt(c, .2), "pressed": dk(c, .28)}[s]
        a.put(a.rr(0, 0, 21, 21, 4), "#FFFFFF", .55 if s == "inactive" else .95)
        a.put(a.rr(1, 1, 20, 20, 3), a.down(1, 20, (0, dk(c, .22)), (.2, dk(c, .06)), (.8, lt(c, .06)), (1, lt(c, .16))) if s == "pressed" else
              a.down(1, 20, (0, lt(c, .56)), (.16, lt(c, .36)), (.5, lt(c, .08)), (.82, c), (1, dk(c, .2))))
    return draw


part("window-button", 21, 21, (4, 4, 4, 4), ("", "inactive", "hover", "pressed"))(window_button(False))
part("window-button-close", 21, 21, (4, 4, 4, 4), ("", "inactive", "hover", "pressed"))(window_button(True))


@part("taskbar", 16, 30, (4, 0, 4, 0))
def taskbar(a, p, s):
    a.put(a.rr(0, 0, 16, 30), band(a, p["bar"]))


@part("start-button", 48, 24, (4, 12, 4, 4), ("", "hover", "pressed"), "x")
def start(a, p, s):
    c = {"": p["start"], "hover": lt(p["start"], .14), "pressed": dk(p["start"], .2)}[s]
    r = (0, 11, 11, 0)
    a.put(a.rr(0, 0, 48, 24, r), dk(c, .45), .6)
    a.put(a.rr(0, 0, 47, 24, r), a.down(0, 24, (0, dk(c, .34)), (.12, dk(c, .14)), (.5, c), (1, lt(c, .08))) if s == "pressed" else
          a.down(0, 24, (0, dk(c, .06)), (.07, lt(c, .5)), (.17, lt(c, .24)), (.42, lt(c, .04)), (.72, dk(c, .05)), (.9, dk(c, .18)), (1, dk(c, .4))))


@part("taskbar-button", 24, 24, (4, 4, 4, 4), ("", "hover", "pressed"))
def task(a, p, s):
    b = p["bar"]
    c = {"": lt(b, .2), "hover": lt(b, .36), "pressed": dk(b, .24)}[s]
    a.put(a.rr(0, 0, 24, 24, 4), dk(b, .42), .8)
    a.put(a.rr(1, 1, 23, 23, 3), a.down(0, 24, dk(c, .22), c, lt(c, .06)) if s == "pressed" else a.down(0, 24, (0, lt(c, .5)), (.14, lt(c, .16)), (.5, c), (1, dk(c, .1))))


def grip(a, p, s, across):
    c = grip_colors(p, s or "normal")
    run = (lambda *k: a.across(2, a.w-2, *k)) if across else (lambda *k: a.down(2, a.h-2, *k))
    a.put(a.rr(0, 0, a.w, a.h, 3), "#FFFFFF"); a.put(a.rr(1, 1, a.w-1, a.h-1, 2), dk(c, .16))
    a.put(a.rr(2, 2, a.w-2, a.h-2, 1.4), run(dk(c, .06), c, lt(c, .12)) if s == "pressed" else run(lt(c, .5), lt(c, .1), c, dk(c, .03)))


part("scroll-thumb", 15, 24, (4, 4, 4, 4), ("", "hover", "pressed"))(lambda a, p, s: grip(a, p, s, True))
part("scroll-button", 15, 15, (4, 4, 4, 4), ("", "pressed"))(lambda a, p, s: grip(a, p, s, False))


@part("progress-fill", 10, 11, (2, 0, 2, 0), stretch="tile-x")
def fill(a, p, s):
    k = "#35C235" if p is not SCHEMES["silver"] else "#46B84A"
    a.put(a.rr(0, 0, 8, 11), a.down(0, 11, lt(k, .72), lt(k, .3), k, lt(k, .22), lt(k, .66)))
