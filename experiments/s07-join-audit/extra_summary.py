"""S07J summaries of group_search.csv (artefact 3b), edge_rank.csv (3c) and, if
present, phase2_date.csv (exploratory per-date recovery).

usage: python -I extra_summary.py RUN_DIR DominicaCodas.csv S07_DIR
"""
import csv
import os
import statistics as st
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s07j_common import inventory, load_dc, wilson

D, DCF, S07 = sys.argv[1:4]
ORDER = ["44.1k mono", "120k", "96k", "44.1k stereo", "48k"]
blk = {int(r["clip"]): r["block"] for r in csv.DictReader(open(f"{D}/score.csv"))}

print("== 3b: joined row searched in the stitched exact-overlap group (free placement)")
by = defaultdict(list)
for r in csv.DictReader(open(f"{D}/group_search.csv")):
    by[r["block"]].append(r)
for b in ORDER:
    rs = by[b]
    grp = [r for r in rs if int(r["group_size"]) > 1]
    fc = [r for r in rs if float(r["f_clip_free"]) >= 0.8]
    fg = sum(float(r["f_group_free"]) >= 0.8 for r in rs)
    offs = [float(r["off_clip"]) for r in fc if r["off_clip"] != ""]
    print(f"{b:13s} clips {len(rs)}, in groups {len(grp)} (span median "
          f"{st.median(float(r['group_span']) for r in grp) if grp else 0:.2f} s, max "
          f"{max((float(r['group_span']) for r in grp), default=0):.2f} s) | clip f_free>=0.8 {len(fc)} | group {fg} "
          f"(decoys {st.mean(float(r['q_group']) for r in rs):.3f}) | offsets within 5 ms of the 0.5 s anchor "
          f"{sum(abs(o) <= 0.005 for o in offs)}/{len(offs)}, within 15 ms {sum(abs(o) <= 0.015 for o in offs)}")

print("\n== 3c: threshold-free crop-edge rank (envelope max within 5 ms of the edge vs 36 displaced positions)")
by = defaultdict(list)
for r in csv.DictReader(open(f"{D}/edge_rank.csv")):
    c = int(r["clip"])
    by[blk.get(c, f"unjoined {r['fs']} Hz x{r['ch']}")].append(r)
for b in ORDER + sorted(k for k in by if k not in ORDER):
    rs = by[b]
    s = [float(r["start_rank"]) for r in rs]
    e = [float(r["end_rank"]) for r in rs]
    k = sum(v >= 0.9 for v in s)
    lo, hi = wilson(k, len(s))
    print(f"{b:22s} clips {len(rs):4d} | start rank>=0.9 {k / len(s):.3f} [{lo:.3f}, {hi:.3f}] | end {sum(v >= 0.9 for v in e) / len(e):.3f} | "
          f"both {sum(a >= 0.9 and c >= 0.9 for a, c in zip(s, e)) / len(s):.3f} (chance 0.10 / 0.10 / 0.01)")

p = f"{D}/phase2_date.csv"
if os.path.exists(p):
    dc = load_dc(DCF)
    inv = inventory(S07)
    print("\n== Phase 2 exploratory, candidates = DC rows of the clip's own date; null = same number of impossible-year rows")
    by = defaultdict(list)
    for r in csv.DictReader(open(p)):
        by[r["block"]].append(r)
    for b in ORDER:
        rs = by[b]
        for mode in ("anc", "free"):
            hd = [r for r in rs if r[f"{mode}_date_line"]]
            hn = [r for r in rs if r[f"{mode}_null_line"]]
            corr = sum(int(r[f"{mode}_date_line"]) == int(r["joined"]) for r in hd)
            durok = sum(abs(inv[int(r['clip'])][2] / inv[int(r['clip'])][0] - 1 - dc[int(r[f'{mode}_date_line'])]['dur']) <= 0.0006 for r in hd)
            gap = Counter(abs(int(r[f"{mode}_date_line"]) - int(r["joined"])) for r in hd)
            print(f"{b:13s} {mode:4s} clips {len(rs):4d} | confident same-date {len(hd):3d} (= joined {corr}, Duration fits clip {durok}) "
                  f"| null {len(hn):3d} | |row - joined| {sorted(gap.items())[:12]}")
