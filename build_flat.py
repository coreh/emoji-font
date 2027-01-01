#!/usr/bin/env python3
"""The icons and symbols as flat vectors, from the same drawings as the 3D pictures.

  build_flat.py --record        runs every drawing and keeps its outlines in build/flat (some 10 minutes; only what is missing)
  build_flat.py                 assembles dist/flat from them
"""
import argparse, os, pickle, signal, subprocess, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
KEEP = ROOT/"build/flat"


def drawings():
    """Key -> the drawing, for every picture of the symbols and the icon theme; flags stay as they are."""
    import icons, sf
    from build_symbols import all_names
    from emoji import REGISTRY
    from flat import own                                    # noqa: F401  (replaces a few drawings)
    keys = set(all_names().values()) | {k for n, k in icons.ICONS.items() if n not in icons.FLAGS} | {f"{n}@small" for n in icons.SMALL} | set(own.MONO)
    return {k: own.MONO.get(k) or icons.DRAWN.get(k) or REGISTRY.get(k) or sf.drawing(k) for k in sorted(keys)}


def worker(part, of):
    from flat.record import record

    class Late(Exception):
        pass

    def late(*_):
        raise Late()
    signal.signal(signal.SIGALRM, late)
    for i, (k, fn) in enumerate(drawings().items()):
        f = KEEP/f"{k}.pkl"
        if i % of != part or f.exists():
            continue
        signal.alarm(60)
        try:
            found = [(q.shape.wkb, q.color, q.kind) for q in record(fn)]

        except Late:
            found = "took too long"
        except Exception as e:
            found = repr(e)
        signal.alarm(0)
        f.write_bytes(pickle.dumps(found))
        if isinstance(found, str):
            print(k, found, flush=True)


def record_all(n):
    KEEP.mkdir(parents=True, exist_ok=True)
    t = time.time()
    ps = [subprocess.Popen([sys.executable, "-W", "ignore", __file__, "--worker", f"{i}/{n}"], env={**os.environ, "OMP_NUM_THREADS": "1"}) for i in range(n)]
    bad = sum(p.wait() != 0 for p in ps)
    print(f"{len(list(KEEP.glob('*.pkl')))} of {len(drawings())} recorded in {time.time()-t:.0f} s, {bad} workers failed")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--record", action="store_true")
    ap.add_argument("-j", type=int, default=4)
    ap.add_argument("--worker", help=argparse.SUPPRESS)
    a = ap.parse_args()
    if a.worker:
        return worker(*map(int, a.worker.split("/")))
    if a.record:
        return record_all(a.j)
    from flat.assemble import assemble
    assemble(ROOT/"dist/flat", KEEP)


if __name__ == "__main__":
    main()
