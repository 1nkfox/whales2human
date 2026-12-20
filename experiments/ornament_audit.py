"""Exploratory check of the pairing proxy only. No ornament labels or outcomes."""
import csv
import hashlib
from pathlib import Path
import sys

src = Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest() == "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
dates = "106ab 114ab 119ab 061b 078abc 085a 090ab".split()
dev = {"sw" + d[:3] + x: d[:3] for d in dates for x in d[3:]}
with src.open(encoding="utf-8-sig", newline="") as f:
    rows = list(enumerate(csv.DictReader(f), 2))
assert sum(r["REC"][:6] in dev for i,r in rows) == 3030
# The original block loop ends one coda before the full table ends.
obs = [(i,r["REC"][:6],float(r["TsTo"]),int(r["Whale"])) for i,r in rows[:-1] if r["REC"][:6] in dev]
blocks = []
for a in obs:
    if not blocks or a[0]!=prev[0]+1 or a[1]!=prev[1] or a[2]-prev[2]>=12:
        blocks.append([])
    blocks[-1].append(a)
    prev = a
pairs = []
for group in blocks:
    j = 0
    while j < len(group):
        if j+1 < len(group) and group[j+1][2]-group[j][2] < 2:
            pairs.append((group[j],group[j+1]))
            j += 2
        else:
            j += 1
# A second traversal needs neither blocks nor a look-ahead.
check = []
pending = None
for b in obs:
    if pending and pending[0]+1==b[0] and pending[1]==b[1] and b[2]-pending[2]<2:
        check.append((pending,b))
        pending = None
    else:
        pending = b
assert pairs == check
print("rows, pairs, same role, both 1, nonpositive onset difference")
for key in [d[:3] for d in dates]+["all"]:
    ps = [(a,b) for a,b in pairs if key in ("all",dev[a[1]])]
    print(key,sum(key in ("all",dev[a[1]]) for a in obs),len(ps),sum(a[3]==b[3] for a,b in ps),
          sum(a[3]==b[3]==1 for a,b in ps),sum(b[2]<=a[2] for a,b in ps))
print("First increasing role 1 pair (CSV rows)",next((a[0],b[0]) for a,b in pairs if a[3]==b[3]==1 and a[2]<b[2]))
