#!/usr/bin/env python3
"""The SF Symbols names in the style of the emoji.

  build_symbols.py --draft a.circle folder.badge.plus     quick, small, into build/symbols-draft
  build_symbols.py --render -j 4                          final renders of every picture that has none yet, into build/symbols
"""
import argparse, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from build_icons import render_all, work              # noqa: E402


def pictures():
    """Every picture only this set needs, each under one of its names."""
    import sf
    from emoji import REGISTRY
    from icons import DRAWN
    keys = {sf.picture(n) for n in sf.NAMES if sf.resolve(n)}
    return sorted(k for k in keys if k not in REGISTRY and k not in DRAWN)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("names", nargs="*")
    ap.add_argument("--draft", action="store_true")
    ap.add_argument("--render", action="store_true")
    ap.add_argument("-j", type=int, default=2)
    ap.add_argument("--worker", help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.worker:
        import sf
        sys.exit(work(a.names, Path(a.worker), {n: sf.resolve(n) for n in a.names}))
    if not (a.draft or a.render):
        ap.error("say --draft or --render")
    names = a.names or pictures()
    if bad := [n for n in names if __import__("sf").resolve(n) is None]:
        sys.exit("no drawing: " + " ".join(bad))
    sys.exit(render_all(names, a.draft, a.j, "symbols", __file__))


if __name__ == "__main__":
    main()
