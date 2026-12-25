#!/usr/bin/env python3
"""coverage.py [--missing GROUP]: progress against Unicode's emoji-test.txt (downloaded to reference/ on first use)."""
import sys, urllib.request
from collections import Counter
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from emoji import REGISTRY
f = ROOT/"reference/emoji-test.txt"
if not f.exists():
    f.parent.mkdir(exist_ok=True)
    urllib.request.urlretrieve("https://unicode.org/Public/emoji/latest/emoji-test.txt", f)
total, done, group, sub = Counter(), Counter(), "", ""
want = sys.argv[2].lower() if len(sys.argv) > 2 else None
missing = {}
for line in f.read_text().splitlines():
    if line.startswith("# group:"):
        group = line[8:].strip()
    elif line.startswith("# subgroup:"):
        sub = line[11:].strip()
    elif "; fully-qualified" in line or "; component" in line:
        k = "-".join(c.lower() for c in line.split(";")[0].split() if c != "FE0F")
        total[group] += 1
        done[group] += k in REGISTRY
        if k not in REGISTRY:
            missing.setdefault(f"{group} / {sub}", []).append("".join(chr(int(c, 16)) for c in line.split(";")[0].split()))
if want:
    for g, v in missing.items():
        if want in g.lower():
            print(f"{g} ({len(v)}): {' '.join(v)}")
    sys.exit()
for g in total:
    print(f"{done[g]:5}/{total[g]:<5} {g}")
print(f"{sum(done.values()):5}/{sum(total.values()):<5} total")
