"""Puts the vectors together: an icon theme, and the symbols by their names."""
import json, os, pickle, re, shutil
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from shapely import GEOSException, set_precision, wkb

from .record import Layer
from .vector import svg_color, svg_mono

ROOT = Path(__file__).resolve().parent.parent


def load(f):
    found = pickle.loads(f.read_bytes())
    return None if isinstance(found, str) else [Layer(wkb.loads(g), k, how) for g, k, how in found]


ONE_OF = re.compile(r"(square|circle)\.grid|dpad|arrowkeys")            # one of several is meant


def figure(k):
    """People are drawn as one silhouette in one colour."""
    return k.startswith("figure") or bool(re.match(r"(1f3c[2-4a-c]|1f6b[4-6]|1f93[4-e]|1f9d[0-f]|1f6a3|1f483|1f57a|26f9|1f9cd|1f46[7-f])", k))


def draw(job):
    """-> (key, picture in one colour or None, picture in flat colours or None)"""
    f, plain = job
    big = load(f)
    if not big:
        return f.stem, None, None
    small = load(plain) if plain else None
    for grid in (0, 1e-6, 1e-5, 1e-4):                      # rarely two outlines meet so closely that they need a grid
        fix = lambda ls: [q._replace(shape=set_precision(q.shape, grid)) for q in ls] if grid else ls
        try:
            return f.stem, svg_mono(fix(small or big), figure(f.stem), bool(ONE_OF.match(f.stem))), svg_color(fix(big))
        except GEOSException as e:
            problem = repr(e)
    return f.stem, None, problem


MOST = 60                                                   # one colour: with more pieces than this a picture is a tangle


def pieces(svg):
    return svg.count("M")


SKIP_MONO, SKIP_COLOR = ({n for n in (ROOT/"flat"/f).read_text().split() if n[0] != "#"} if (ROOT/"flat"/f).exists() else set() for f in ("skip-mono.txt", "skip-color.txt"))


def pictures(keep):
    """Key -> (one colour, flat colours); None where a picture does not work flat."""
    files = sorted(keep.glob("*.pkl"))
    jobs = [(f, p if (p := f.with_name(f.stem+"@small.pkl")).exists() else None) for f in files if not f.stem.endswith("@small")]
    out = {}
    with ProcessPoolExecutor(4) as ex:
        for k, mono, color in ex.map(draw, jobs, chunksize=16):
            if color and color[0] != "<":
                print("no picture:", k, color[:120]); color = None
            out[k] = (None if not mono or k in SKIP_MONO or pieces(mono) > MOST else mono, None if k in SKIP_COLOR else color)
    return out


def store(top, names, pics, which):
    """Every picture once, and a link for each name."""
    (top/"pictures").mkdir(parents=True)
    n = 0
    for k in sorted(set(names.values())):
        if pics.get(k) and pics[k][which]:
            (top/"pictures"/f"{k}.svg").write_text(pics[k][which])
    for name, k in names.items():
        if (top/"pictures"/f"{k}.svg").exists():
            (top/f"{name}.svg").parent.mkdir(exist_ok=True)
            (top/f"{name}.svg").symlink_to("../"*name.count("/")+f"pictures/{k}.svg"); n += 1
    return n


def assemble(dest, keep):
    import icons
    from build_symbols import all_names, other_libraries
    pics = pictures(keep)
    if dest.exists():
        shutil.rmtree(dest)
    top = dest/"NudgeFlat"
    dirs, count = [], [0, 0]
    for d, (context, names) in icons.CONTEXTS.items():
        for which, kind, tail in ((1, "scalable", ""), (0, "symbolic", "-symbolic")):
            done = [(n, pics[icons.ICONS[n]][which]) for n in names if icons.ICONS.get(n) in pics and pics[icons.ICONS[n]][which]]
            if done:
                (top/kind/d).mkdir(parents=True)
                dirs.append((f"{kind}/{d}", context))
                for n, svg in done:
                    (top/kind/d/f"{n}{tail}.svg").write_text(svg)
                count[which] += len(done)
    text = ["[Icon Theme]", "Name=NudgeFlat", "Comment=The Nudge icons as flat vectors", "Inherits=Nudge,Adwaita,breeze,hicolor", "Example=folder", "Directories="+",".join(d for d, _ in dirs), ""]
    for d, context in dirs:
        text += [f"[{d}]", "Size=24" if d.startswith("sc") else "Size=16", "MinSize=8", "MaxSize=1024", "Type=Scalable", f"Context={context}", ""]
    (top/"index.theme").write_text("\n".join(text))
    names = all_names()
    s = dest/"NudgeFlatSymbols"
    mono, color = store(s/"mono", names, pics, 0), store(s/"color", names, pics, 1)
    (s/"names.json").write_text(json.dumps({n: {"picture": k, "mono": bool(pics.get(k) and pics[k][0]), "color": bool(pics.get(k) and pics[k][1])} for n, k in sorted(names.items())}, indent=0))
    other_libraries(s, (s/"mono", s/"color"), ".svg")
    for t in (top, s):
        shutil.copy(ROOT/"LICENSE", t/"LICENSE")
    print(f"icons: {count[1]} in colour, {count[0]} symbolic; symbols: {mono} in one colour, {color} in colour, of {len(names)} names")
