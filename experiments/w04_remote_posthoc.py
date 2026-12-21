"""POST HOC, after the frozen score in w04_remote.py. Not part of the plan.

Usage: python3 -I experiments/w04_remote_posthoc.py REMOTE_DIR

1. Every sharp row: all gaps, and every other row in the same file whose
   span overlaps it, with the time of that row's clicks relative to the
   sharp row's first click.
2. Reach-seven by opening class and overlap, all eligible rows.
"""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import w04_remote as w  # noqa: E402

rows, _, _ = w.build(sys.argv[1])
by_file = {}
for r in rows:
    by_file.setdefault(r["file"], []).append(r)

print("1. sharp rows (gaps in ms; overlapping rows as click times relative to its first click)")
for r in rows:
    if w.opening(r) != "sharp":
        continue
    g = " ".join(f"{x * 1000:.0f}" for x in r["gaps"])
    print(f"  {r['file']}:{r['row']} n={r['n']} gaps [{g}] overlap={r['overlap']}")
    t0 = r["start"]
    own = [t0]
    for x in r["gaps"]:
        own.append(own[-1] + x)
    print("     own clicks  " + " ".join(f"{(t - t0) * 1000:.0f}" for t in own))
    for o in by_file[r["file"]]:
        if o is not r and o["start"] < r["end"] and r["start"] < o["end"]:
            ts = [o["start"]]
            for x in o["gaps"]:
                ts.append(ts[-1] + x)
            print(f"     {o['file']}:{o['row']} n={o['n']} " + " ".join(f"{(t - t0) * 1000:.0f}" for t in ts))

print("2. reach seven by class and overlap (eligible rows)")
c = Counter()
for r in rows:
    k = w.opening(r)
    if k:
        c[k, r["overlap"], r["n"] >= 7] += 1
for k in ("sharp", "mild"):
    for ov in (False, True):
        print(f"  {k:5s} overlap={ov!s:5s}: {c[k, ov, True]}/{c[k, ov, True] + c[k, ov, False]} reached seven")
print("3. per recording key with a sharp row: sharp sevens/sharp, mild sevens/mild (raw, unmatched)")
keys = sorted({w.key_of(r["file"]) for r in rows if w.opening(r) == "sharp"})
for k in keys:
    sh = [r for r in rows if w.key_of(r["file"]) == k and w.opening(r) == "sharp"]
    mi = [r for r in rows if w.key_of(r["file"]) == k and w.opening(r) == "mild"]
    print(f"  {k}: sharp {sum(r['n'] >= 7 for r in sh)}/{len(sh)}, mild {sum(r['n'] >= 7 for r in mi)}/{len(mi)}")
print("4. all kept rows, eligible or not")
allc = Counter((r["overlap"], r["n"] >= 7) for r in rows)
for ov in (False, True):
    print(f"  all rows overlap={ov!s:5s}: {allc[ov, True]}/{allc[ov, True] + allc[ov, False]} reached seven")
