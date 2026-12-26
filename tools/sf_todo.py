#!/usr/bin/env python3
"""Progress of the symbol set: how many names have a picture, and which subjects are missing (-v lists them; -v WORD only those starting with it)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import sf                                                # noqa: E402

todo = sorted({sf.plain(n) for n in sf.NAMES if not sf.resolve(n)})
pics = {sf.plain(n) for n in sf.NAMES}
unknown = sorted({n for n in (*sf.DRAWN, *sf.SAME) if n not in pics})
print(f"{len(sf.NAMES)-sum(not sf.resolve(n) for n in sf.NAMES)}/{len(sf.NAMES)} names, {len(pics)-len(todo)}/{len(pics)} pictures")
if "-v" in sys.argv:
    print(*[n for n in todo if n.startswith(tuple(sys.argv[2:]) or "")], sep=" ")
if unknown:
    print("parts that are no name themselves:", *unknown)
