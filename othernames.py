"""The names of Material Symbols and Segoe Fluent Icons for the pictures of sf/, from sf/other-names.txt."""
from functools import lru_cache
from pathlib import Path

import icons
import sf
from emoji import REGISTRY, key

LIBRARIES = ("material", "fluent")
TABLE = Path(sf.__file__).with_name("other-names.txt")


def lines():
    """-> [(what is drawn, names in Material Symbols, names in Segoe Fluent Icons)]"""
    out = []
    for line in TABLE.read_text().splitlines():
        if line and line[0] != "#":
            ours, _, fluent = line.partition("|")
            what, *material = ours.split()
            out.append((what, material, fluent.split()))
    return out


def picture(what):
    """Key of the picture of something in the first column."""
    if sf.resolve(what):
        return sf.picture(what)
    return icons.ICONS[what] if what in icons.ICONS else key(what)


@lru_cache(None)
def names():
    """-> ({library: {its name: file without ending}}, {file that only these names need: key of its picture})"""
    ours = {n for n in sf.NAMES if sf.resolve(n)}
    shown, full = {}, {}
    for n in sorted(ours, key=lambda n: (len(n), n)):
        if sf.filled(n):
            full.setdefault(sf.plain(n), n)
        else:
            shown.setdefault(sf.picture(n), n)
    tables, files = {k: {} for k in LIBRARIES}, {}

    def put(library, name, file):
        if name in tables[library]:
            raise ValueError(f"{library} {name} is in {TABLE.name} twice")
        tables[library][name] = file

    for what, material, fluent in lines():
        if not material + fluent:
            raise ValueError(f"{what} has no names in {TABLE.name}")
        pic = picture(what)
        if pic not in REGISTRY and pic not in icons.DRAWN and not sf.resolve(what):
            raise ValueError(f"no drawing for {what}")
        file = solid = what if what in ours else shown.get(pic)
        if file:
            solid = file if sf.filled(file) else full.get(sf.plain(file), file)
        else:
            file = solid = f"material/{material[0]}" if material else f"fluent/{fluent[0]}"
            files[file] = pic
            if material and sf.resolve(what) and sf.both_forms(what):
                solid = f"{file}.fill"
                files[solid] = sf.picture(f"{what}.fill")
        for n in material:
            put("material", n, file)
            put("material", f"{n}.fill", solid)
        for n in fluent:
            put("fluent", n, file)
    return tables, files


def links():
    """[(link, where it leads from its folder)], without endings, for names that are not files of their own."""
    tables, files = names()
    return [(f"{k}/{n}", f"../{file}") for k, t in tables.items() for n, file in t.items() if f"{k}/{n}" != file]
