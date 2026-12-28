"""Puts the vectors together: an icon theme, and the symbols by their names."""
import json, os, pickle, re, shutil
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from shapely import wkb

from .record import Layer
from .vector import svg_color, svg_mono

ROOT = Path(__file__).resolve().parent.parent


def load(f):
    found = pickle.loads(f.read_bytes())
    return None if isinstance(found, str) else [Layer(wkb.loads(g), k, how) for g, k, how in found]


def draw(job):
    """-> (key, picture in one colour or None, picture in flat colours or None)"""
    f, plain = job
    big = load(f)
    if not big:
        return f.stem, None, None
    small = load(plain) if plain else None
    try:
        return f.stem, svg_mono(small or big), svg_color(big)
    except Exception as e:
        return f.stem, None, f"{e!r}"
