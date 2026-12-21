"""S07J Phase 2 summary: confident unique matches, precision on positive controls
(odd = rule check, even = held out), size-matched null, structural checks on 48k.

usage: python -I phase2_summary.py phase2.csv DominicaCodas.csv S07_DIR overlaps.csv [OUT_MAP.csv]
"""
import csv
import os
import sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s07j_common import inventory, load_dc, wilson

P2, DCF, S07, OV = sys.argv[1:5]
OUTMAP = sys.argv[5] if len(sys.argv) > 5 else None
rows = list(csv.DictReader(open(P2)))
dc = load_dc(DCF)
inv = inventory(S07)
ORDER = ["44.1k mono", "120k", "96k", "44.1k stereo", "48k"]
by = defaultdict(list)
for r in rows:
    by[r["block"]].append(r)
ov = defaultdict(set)
for p in csv.DictReader(open(OV)):
    ov[int(p["a"])].add(int(p["b"]))
    ov[int(p["b"])].add(int(p["a"]))

for mode in ("anc", "free"):
    print(f"\n== {'FROZEN anchored' if mode == 'anc' else 'EXPLORATORY free placement'}: confident unique matches")
    for b in ORDER:
        rs = by[b]
        for sub in ("year", "ysm", "null"):
            hits = [r for r in rs if r[f"{mode}_{sub}_line"]]
            correct = [r for r in hits if int(r[f"{mode}_{sub}_line"]) == int(r["joined"])]
            line = f"  {b:13s} {sub:4s} clips {len(rs):4d} confident {len(hits):4d}"
            if sub != "null":
                line += f"  = joined row {len(correct)}"
                if b in ("44.1k mono", "120k"):
                    for half, par in (("odd", 1), ("even", 0)):
                        h = [r for r in hits if int(r["clip"]) % 2 == par]
                        k = sum(int(r[f"{mode}_{sub}_line"]) == int(r["joined"]) for r in h)
                        lo, hi = wilson(k, len(h))
                        line += f" | {half} precision {k}/{len(h)} [{lo:.2f}, {hi:.2f}]"
                if b in ("48k", "44.1k stereo", "96k") and hits:
                    durok = 0
                    for r in hits:
                        c = int(r["clip"])
                        fs, ch, fr = inv[c]
                        durok += abs(fr / fs - 1 - dc[int(r[f"{mode}_{sub}_line"])]["dur"]) <= 0.0006
                    dates = sum(dc[int(r[f"{mode}_{sub}_line"])]["date"] == dc[int(r["joined"])]["date"] for r in hits)
                    line += f" | recovered row Duration = clip length-1 s: {durok}/{len(hits)}; same date as joined row: {dates}/{len(hits)}"
            print(line)
    # joined row's own score distribution
    for b in ORDER:
        rs = by[b]
        full = sum(1 for r in rs if r[f"{mode}_joined"] != "" and int(r[f"{mode}_joined"]) >= 0.9 * dc[int(r["joined"])]["n"])
        print(f"  {b:13s} joined row matched >= 90% of clicks: {full}/{len(rs)}")

if OUTMAP:
    # corrected map: only written when the frozen held-out precision rule passes (PLAN.md)
    pass
