"""Post hoc label audit for T-161 (added in review of PR #161; not in the frozen plan).

Checks what the turn-length roles can and cannot mean. It changes no score.

1. Competing focal claims on S01 development dates. Each S01 development coda is
   matched to the S19A retagged table (same REC, onset within 1 ms). Its view on the
   simultaneous tag of the same date is found by identical click count, every
   inter-click interval within 0.5 ms, and a REC-pair clock offset shared by at
   least three such matches. A coda is "claimed twice" when S19A marks it Focal = 1
   on both tags with different IDN values, i.e. two different wearers are credited
   with the same sound. The within-segment 10 ms conflict rule of turn_length.py
   only looks at one tag and cannot see this.

Usage: python3 -I experiments/turn_length_labels.py D
D holds S01/sperm-whale-dialogues.csv, S05/Haifa_annotations.csv and
S19A/dswp-2014-2016-retagged-maor-2025.csv. Standard library only.
"""
import csv
import hashlib
import os
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import turn_length as tl  # noqa: E402  (our own analysis, same directory)

S19A = "S19A/dswp-2014-2016-retagged-maor-2025.csv"
S19A_SHA = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"


def s19a(D):
    with open(f"{D}/{S19A}", "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != S19A_SHA:
            sys.exit("hash mismatch for S19A")
    rows = []
    with open(f"{D}/{S19A}", newline="", encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            icis = tuple(float(r[f"ICI{k}"]) for k in range(1, 41) if float(r[f"ICI{k}"] or 0) > 0)
            rows.append(dict(tag=r["Tag"], rec=r["REC"], t=float(r["TsTo"]), icis=icis,
                             focal=r["Focal"], idn=r["IDN"]))
    return rows


def claimed_twice(D, segs):
    """Return {S01 row: (other REC, other IDN, own IDN)} for dev codas claimed by two wearers."""
    t19 = s19a(D)
    byrec = defaultdict(list)
    for r in t19:
        byrec[r["rec"]].append(r)
    # simultaneous tags: any S19A tag sharing the deployment day prefix (e.g. sw090a / sw090b)
    others = defaultdict(list)
    for r in t19:
        others[r["tag"][:5]].append(r)
    out = {}
    pair_hits = defaultdict(list)
    for seg, codas in segs.items():
        own = byrec.get(seg, [])
        for c in codas:
            m = [r for r in own if abs(r["t"] - c["start"]) < 0.001]
            if len(m) != 1:
                continue
            m = m[0]
            for o in others[m["tag"][:5]]:
                if o["tag"] == m["tag"] or len(o["icis"]) != len(m["icis"]):
                    continue
                if all(abs(a - b) < 0.0005 for a, b in zip(o["icis"], m["icis"])):
                    pair_hits[(seg, o["rec"])].append((c["row"], round(m["t"] - o["t"], 2), m, o))
    for (seg, orec), hits in pair_hits.items():
        off = Counter(h[1] for h in hits)
        best, n = off.most_common(1)[0]
        if n < 3:
            continue
        for row, o_off, m, o in hits:
            if abs(o_off - best) <= 0.01 and m["focal"] == "1.0" and o["focal"] == "1.0" \
                    and m["idn"] != o["idn"]:
                out[row] = (orec, o["idn"], m["idn"])
    return out


def runs_of_targets(segs, rows):
    """For each retained target, the S01 rows of A's run, B's run and B's previous run."""
    res = []
    for x in rows:
        codas = segs[x["seg"]]
        k = next(i for i, c in enumerate(codas) if c["row"] == x["row"])
        b = [k + i for i in range(x["nB"])]
        a, i = [], k - 1
        while i >= 0 and codas[i]["role"] == x["roleA"]:
            a.append(i)
            i -= 1
        res.append((x, {codas[i]["row"] for i in a + b}))
    return res


def main():
    D = sys.argv[1]
    s01, _ = tl.load(D)
    dev, _, _ = tl.targets(s01, 10.0)
    twice = claimed_twice(D, s01)
    ncod = sum(len(v) for v in s01.values())
    print(f"S01 development codas: {ncod}; claimed as wearer by two tags (S19A Focal=1, different IDN): {len(twice)}")
    by_date = Counter(c["date"] for codas in s01.values() for c in codas if c["row"] in twice)
    for d in sorted(by_date):
        print(f"  {d}: {by_date[d]}")
    for row in (2092, 2093):
        if row in twice:
            orec, oidn, idn = twice[row]
            print(f"  row {row}: own IDN {idn}; same coda on {orec} claimed by IDN {oidn}")
    hit = [x for x, rows in runs_of_targets(s01, dev) if rows & set(twice)]
    print(f"retained targets whose A or B run contains such a coda: {len(hit)} of {len(dev)}")
    print("  by date:", dict(Counter(x["date"] for x in hit)))


if __name__ == "__main__":
    main()
