"""Load the Gero, Whitehead & Rendell identity-cue workbook (S24G) and check it.

    python3 -I experiments/gero2016_identity_load.py DATA_DIR

DATA_DIR holds S24G/gero2016_identity_cues_ici.xlsx (Zenodo 4963528, same MD5
as Dryad doi:10.5061/dryad.ck4h0) and S01/DominicaCodas.csv.

1. Verifies SHA-256 of both inputs.
2. Compares with the abstract (Gero et al. 2016): 21 coda types, '1+1+3' and
   '5R1' = 65% of codas, nine units, six years. The 4,116 row count is the
   workbook's, not a published figure. Excluding NOISE for the 65% was a
   choice made after seeing 0.612 over all rows (post hoc, labelled).
3. Matches each workbook row to S01 DominicaCodas on date, click count,
   duration and ICIs, then compares WhaleID with S01 IDN. This tells whether
   the caller labels are new or already in S01.
"""
import csv
import datetime as dt
import hashlib
import os
import sys
from collections import Counter

import pandas as pd

SHA = {
    "S24G/gero2016_identity_cues_ici.xlsx": "832718e7a5802bfcd050b1146c04efff6baa59dd752018847f8c37b57d6ad6bc",
    "S01/DominicaCodas.csv": "53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45",
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def main(root):
    for rel, want in SHA.items():
        got = sha256(os.path.join(root, rel))
        print(f"{rel}: {'OK' if got == want else 'MISMATCH ' + got}")
        if got != want:
            sys.exit(1)

    g = pd.read_excel(os.path.join(root, "S24G/gero2016_identity_cues_ici.xlsx"))
    g["day"] = [dt.date(1899, 12, 30) + dt.timedelta(days=int(d)) for d in g["Date"]]
    n = len(g)
    types = Counter(g["CodaName"])
    real = {k: v for k, v in types.items() if str(k).upper() != "NOISE"}
    share = (types.get("1+1+3", 0) + types.get("5R1", 0)) / n
    share_real = (types.get("1+1+3", 0) + types.get("5R1", 0)) / sum(real.values())
    print(f"\nrows {n}; coda names {len(types)}; excluding NOISE {len(real)} types, "
          f"{sum(real.values())} codas")
    print(f"1+1+3 {types.get('1+1+3', 0)}, 5R1 {types.get('5R1', 0)}: "
          f"{share:.3f} of all rows, {share_real:.3f} of typed codas")
    assigned = g[g["WhaleID"].astype(str) != "0"]
    print(f"assigned to a whale (WhaleID != 0): {len(assigned)} codas, "
          f"{assigned['WhaleID'].nunique()} whales; units {g['Unit'].nunique()}; "
          f"dates {g['day'].nunique()}; years {sorted({d.year for d in g['day']})}")

    # Match to S01 on date + nClicks + duration + ICIs (3-decimal values in both)
    s01 = {}
    with open(os.path.join(root, "S01/DominicaCodas.csv"), encoding="utf-8-sig") as f:
        for r in csv.DictReader(f):
            d = dt.datetime.strptime(r["Date"].replace("-", "/"), "%d/%m/%Y").date()
            key = (d, int(r["nClicks"]), round(float(r["Duration"]), 3)) + tuple(
                round(float(r[f"ICI{i}"]), 3) for i in range(1, 10))
            s01.setdefault(key, []).append(r)
    hit = amb = 0
    agree = Counter({"same ID": 0, "different ID": 0})
    for _, r in g.iterrows():
        key = (r["day"], int(r["nClicks"]), round(float(r["Length"]), 3)) + tuple(
            round(float(r[f"ICI{i}"]), 3) for i in range(1, 10))
        m = s01.get(key, [])
        if not m:
            continue
        hit += 1
        if len(m) > 1:
            amb += 1
        idn = {x["IDN"] for x in m}
        w = str(r["WhaleID"])
        if w == "0":
            agree["workbook unassigned; S01 IDN " + ("0" if idn == {"0"} else "set")] += 1
        elif w in idn:
            agree["same ID"] += 1
        elif idn == {"0"}:
            agree["workbook assigned; S01 IDN 0"] += 1
        else:
            agree["different ID"] += 1
    print(f"\nmatched to S01: {hit}/{n} rows ({amb} with >1 S01 candidate); "
          f"S01 dates {len({k[0] for k in s01})}")
    for k, v in sorted(agree.items()):
        print(f"  {k}: {v}")
    # Post hoc after review: named codas among unmatched rows, and labels absent from S01.
    unmatched_named = n - hit - sum(1 for _, r in g.iterrows() if str(r["WhaleID"]) == "0" and not s01.get(
        (r["day"], int(r["nClicks"]), round(float(r["Length"]), 3)) + tuple(
            round(float(r[f"ICI{i}"]), 3) for i in range(1, 10))))
    print(f"post hoc: unmatched rows with a WhaleID {unmatched_named}; workbook labels not in S01 "
          f"{agree['workbook assigned; S01 IDN 0'] + unmatched_named} of {len(assigned)}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
