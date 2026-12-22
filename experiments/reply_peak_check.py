"""Independent recount of the reply-peak holdout (S04 sheets + sw103a). Own parser, brute-force loops.

Usage: python3 -I experiments/reply_peak_check.py "$D" [LO HI] [--skip SHEET ...]   (default window 2.5 3.5 s)
Prints whole end window and start window (after A's end) observed/expected over the holdout.
"""
import csv
import glob
import sys
from pathlib import Path

import xlrd


def main():
    root = Path(sys.argv[1])
    args = sys.argv[2:]
    skip = args[args.index("--skip") + 1:] if "--skip" in args else []
    pos = args[:args.index("--skip")] if "--skip" in args else args
    lo, hi = (float(pos[0]), float(pos[1])) if len(pos) > 1 else (2.5, 3.5)
    recs = {}
    for f in sorted(glob.glob(str(root / "S04" / "sw14*_Coda_*.xls"))):
        name = Path(f).stem
        if name in ("sw140b_Coda_19", "sw140b_Coda_21", "sw140b_Coda_26"):
            continue  # overlapping views, not part of the launch inventory
        if name in skip:
            continue
        sh = xlrd.open_workbook(f).sheet_by_index(0)
        rows = []
        for j in range(1, sh.nrows):
            v = sh.row_values(j)
            t = [x for x in v[4:] if x != ""]
            if v[1] in (0, 1) and len(t) >= 2:
                rows.append((int(v[1]), t[0], t[-1]))
        if {r[0] for r in rows} == {0, 1} and all(sh.row_values(j)[1] in (0, 1) for j in range(1, sh.nrows)):
            recs[name] = rows
    with open(root / "dswp-2014-2016-retagged-maor-2025.csv", newline="", encoding="utf-8") as fh:
        for r in csv.DictReader(fh):
            if r["Tag"] == "sw103a":
                n = int(r["nClicks"])
                d = sum(float(r["ICI%d" % k]) for k in range(1, n))
                if d > 0:
                    recs.setdefault(r["REC"], []).append((int(r["Whale"]), float(r["TsTo"]), float(r["TsTo"]) + d))
    good = {}
    for k, rows in recs.items():
        t0 = min(r[1] for r in rows) - 1
        t1 = max(r[2] for r in rows) + 1
        if len({r[0] for r in rows}) > 1 and t1 - t0 >= 30:
            good[k] = (rows, t0, t1 - t0)
    durs = sorted(r[2] - r[1] for rows, _, _ in good.values() for r in rows)
    n = len(durs)
    m = durs[n // 2] if n % 2 else 0.5 * (durs[n // 2 - 1] + durs[n // 2])
    oe = ee = os_ = es = 0.0
    by_day = {}
    for name, (rows, t0, span) in good.items():
        o0, e0 = oe, ee
        for b in {r[0] for r in rows}:
            bs = [r[1] for r in rows if r[0] == b]
            shifts = [5 + k * (span - 10) / 200 for k in range(200)]
            for a, s, e in rows:
                if a == b:
                    continue
                w1 = (e + lo, e + hi)
                w2 = (max(s + m + lo, e + lo), s + m + hi)
                for t in bs:
                    oe += w1[0] < t <= w1[1]
                    os_ += w2[1] > w2[0] and w2[0] < t <= w2[1]
                    for d in shifts:
                        u = t0 + (t - t0 + d) % span
                        ee += (w1[0] < u <= w1[1]) / 200
                        es += (w2[1] > w2[0] and w2[0] < u <= w2[1]) / 200
        day = {"sw140": "20180520", "sw143": "20180523"}.get(name[:5], "20160412")
        a0, b0 = by_day.get(day, (0.0, 0.0))
        by_day[day] = a0 + oe - o0, b0 + ee - e0
    print(f"check: {len(good)} recordings, m = {m:.4f}, window {lo}-{hi} s")
    print(f"end {oe:.0f}/{ee:.2f} = {oe / ee:.3f}, start {os_:.0f}/{es:.2f} = {os_ / es:.3f}")
    for day, (o, x) in sorted(by_day.items()):
        print(f"date {day}: end {o:.0f}/{x:.2f} = {o / x:.3f}")


if __name__ == "__main__":
    main()
