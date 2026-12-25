"""Every colour in the set. Shaded materials are (shadow, body, light) ramps."""

RAMPS = {
    # faces
    "yellow":  ("#E48A08", "#FFD21E", "#FFF27C"),
    "angry":   ("#C01A0A", "#F64A26", "#FF9A78"),
    "devil":   ("#4B2A94", "#8A5CD0", "#C6A6F2"),
    "sick":    ("#5C8A1C", "#A2C940", "#DDEE92"),
    "scared":  ("#E48A08", "#FFD21E", "#FFF27C"),
    # hands: default + Fitzpatrick 1-2 .. 6
    "skin0":   ("#D87C08", "#FFC81E", "#FFEA70"),
    "skin1":   ("#DDA184", "#FBD9BE", "#FFF1E2"),
    "skin2":   ("#BE8A54", "#E9C08E", "#FBE2BE"),
    "skin3":   ("#95623A", "#C6915F", "#E6BE92"),
    "skin4":   ("#6C3F20", "#A16A3E", "#C99968"),
    "skin5":   ("#38221A", "#694537", "#987061"),
    # materials
    "white":   ("#A4AECE", "#E6EAF8", "#FFFFFF"),
    "steel":   ("#7082A8", "#C2CDE4", "#F6F9FF"),
    "dark":    ("#08080C", "#16161C", "#5C6078"),
    "flame":   ("#E0480C", "#FF8A26", "#FFD07A"),
    "red":     ("#B31E14", "#EC4632", "#FF9C84"),
    "orange":  ("#D65A10", "#F98F2C", "#FFCB7E"),
    "gold":    ("#C98A12", "#F8CC3C", "#FFF3A2"),
    "sun":     ("#F2B40C", "#FFE01E", "#FFF67A"),
    "green":   ("#23683A", "#4FA55A", "#A2DA9A"),
    "blue":    ("#3F6CB0", "#78A8E2", "#C6E0FC"),
    "indigo":  ("#26266E", "#5558B4", "#ABB0EE"),
    "purple":  ("#6A3AA6", "#A678DC", "#DEC4FA"),
    "lavender": ("#8088CC", "#BEC4F2", "#EEF0FF"),
    "water":   ("#3286D2", "#7CC6F6", "#DDF5FF"),
    "pink":    ("#C83C62", "#F47E94", "#FFC2CA"),
    "tongue":  ("#CC4424", "#F27048", "#FFB08E"),
    "paper":   ("#8E9AC0", "#CDD5EA", "#EEF1FB"),
    "hair":    ("#3E1E0C", "#7E4A22", "#B87C46"),
    "hairdark": ("#0E0A0C", "#2E2426", "#6A5A5E"),
    "blond":   ("#B8761C", "#EDB848", "#FFE69A"),
    "bulb":    ("#DDA83A", "#FBE48A", "#FFFBDC"),
    "cream":   ("#DDA848", "#FBE09A", "#FFF6D2"),
    "crust":   ("#9C5A1C", "#DB9A44", "#F6CE86"),
    "cheese":  ("#E39A1E", "#FBCB4A", "#FFE99A"),
    "coffee":  ("#2E1408", "#5A2E16", "#8A5232"),
    "fur":     ("#8088A0", "#DCE0EC", "#FFFFFF"),
}

# Outlines are a deep shade of the object's own hue, never black.
LINES = {
    "yellow": "#B07A10", "angry": "#8A130C", "devil": "#38207A", "sick": "#4A7214",
    "scared": "#A87C1C",
    "skin0": "#A2660C", "skin1": "#AE6E50", "skin2": "#8E5E30", "skin3": "#6A4020",
    "skin4": "#48260F", "skin5": "#22120C",
    "white": "#7E88AC", "steel": "#4E5E86", "dark": "#0A0A10", "red": "#8E140C", "flame": "#B83A08",
    "orange": "#AE420A", "gold": "#94600A", "sun": "#E08A08", "green": "#174A28",
    "blue": "#2A4C86", "indigo": "#18184E", "purple": "#4A2480", "lavender": "#6068AE",
    "water": "#1E66AC", "pink": "#98243E", "bulb": "#A87824", "hair": "#30160A", "hairdark": "#0A0608", "blond": "#8E5810", "tongue": "#A63418", "paper": "#6A749A", "cream": "#9C6C1E",
    "crust": "#74400E", "cheese": "#A8660E", "coffee": "#200C04", "fur": "#30303C",
}

TOP_TINT = {"scared": "#7FA6F2"}

INK = "#4A1808"      # pupils, eye rims
BROW = "#6A1A0C"     # eyebrows
EYE = "#5E3A0A"      # eye outline
MOUTH = "#7E3408"    # line mouths
THROAT = "#74180E"   # inside of open mouths
TONGUE = "#F2704C"
WHITE = "#FFFFFF"
BLUSH = "#F25A2A"


def tint(body, shadow=None, light=None, line=None):
    """Shaded material from any hex colour, with a warm-shifted ramp in the MSN manner. Returns its name."""
    import colorsys
    name = "tint" + "_".join(c[1:] for c in (body, shadow, light, line) if c)
    if name not in RAMPS:
        r, g, b = (int(body[i:i+2], 16)/255 for i in (1, 3, 5))
        h, l, s = colorsys.rgb_to_hls(r, g, b)

        def tone(dl, ds, dh=0.0):
            c = colorsys.hls_to_rgb((h+dh) % 1, min(max(l*dl if dl < 1 else l+(1-l)*(dl-1), 0), 1), min(max(s*ds, 0), 1))
            return "#" + "".join(f"{round(v*255):02X}" for v in c)
        dh = -.03 if .08 < h < .2 else 0               # yellows fall towards orange, not olive
        RAMPS[name] = (shadow or tone(.62, 1.05, dh), body, light or tone(1.5, 1))
        LINES[name] = line or tone(.42, 1.1, dh)
    return name


GLASSES = {}


def glass(color="#E2EDFA", alpha=.05):
    """See-through material: clear face-on, denser and coloured towards the rim."""
    name = f"glass{color[1:]}_{round(alpha*100)}"
    base = tint(color)
    GLASSES[name], RAMPS[name], LINES[name] = alpha, RAMPS[base], LINES[base]
    return name


SHINY = {}


def shiny(name, strength=.8):
    """Glazed version of a material (a palette name or a hex colour): soft highlights where the lights reflect."""
    if name.startswith("#"):
        name = tint(name)
    new = f"{name}~{round(strength*100)}"
    SHINY[new], RAMPS[new], LINES[new] = strength, RAMPS[name], LINES[name]
    if name in GLASSES:
        GLASSES[new] = GLASSES[name]
    return new


MISTS = {}


def mist(color="#F4F7FF", alpha=.7):
    """Vapour: densest where it is thick, thinning out to nothing at its edges."""
    name = f"mist{color[1:]}_{round(alpha*100)}"
    base = tint(color)
    MISTS[name], GLASSES[name], RAMPS[name], LINES[name] = alpha, alpha, RAMPS[base], LINES[base]
    return name
