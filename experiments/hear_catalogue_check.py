"""Independent recount of the Hear . held re-check (hear_catalogue.py).

Written separately: plain csv module, own feature code, own pooled scale,
own date bootstrap. Recomputes P1-P4 and the verdict for the primary rows.
Usage: python3 -I hear_catalogue_check.py DominicaCodas.csv retag.csv
"""
import csv
import hashlib
import math
import random
import sys
from collections import Counter, defaultdict

DOM, RET = sys.argv[1], sys.argv[2]
for p, h in ((DOM, "53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45"),
             (RET, "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856")):
    assert hashlib.sha256(open(p, "rb").read()).hexdigest() == h, p


def vec(row, n, dur):
    gaps = [float(row["ICI%d" % k]) for k in range(1, n)]
    return [g / dur for g in gaps] + [math.log(dur)]


train = []
for r in csv.DictReader(open(DOM, newline="")):
    if int(r["Date"][-4:]) > 2012 or "NOISE" in r["CodaType"]:
        continue
    n = int(r["nClicks"])
    train.append((r["CodaType"], n, vec(r, n, float(r["Duration"]))))

tc = Counter(t for t, _, _ in train)
lib = {t for t, c in tc.items() if c >= 20}
mode_n = {t: Counter(n for u, n, _ in train if u == t).most_common(1)[0][0] for t in lib}
mean = {}
for t in lib:
    xs = [v for u, n, v in train if u == t and n == mode_n[t]]
    mean[t] = [sum(c) / len(xs) for c in zip(*xs)]
scale = {}
for n in set(mode_n.values()):
    types = [t for t in lib if mode_n[t] == n]
    ss, cnt = None, 0
    for t in types:
        for u, m, v in train:
            if u == t and m == n:
                d = [(a - b) ** 2 for a, b in zip(v, mean[t])]
                ss = d if ss is None else [a + b for a, b in zip(ss, d)]
                cnt += 1
    scale[n] = [math.sqrt(s / (cnt - len(types))) for s in ss]
major = {}
for t in lib:
    n = mode_n[t]
    if n not in major or (tc[t], t) > (tc[major[n]], major[n]):
        major[n] = t

MON = {"מרץ": "03", "מאי": "05"}
rows = []
for r in csv.DictReader(open(RET, newline="", encoding="utf-8")):
    lab = r["guy_coda_type"]
    if lab not in lib:
        continue
    d, m, y = r["Date"].split("-")
    date = "%s-%s-%s" % (y, MON.get(m, m), d)
    n = int(r["nClicks"])
    cands = [t for t in lib if mode_n[t] == n]
    if cands:
        v = vec(r, n, float(r["Duration"]))
        pred = min(cands, key=lambda t: (sum(((a - b) / s) ** 2 for a, b, s in zip(v, mean[t], scale[n])), t))
    else:
        pred = None
    rows.append((date, lab, pred, major.get(n)))

N = len(rows)
acc = sum(p == l for _, l, p, _ in rows) / N
accb = sum(b == l for _, l, _, b in rows) / N
dates = sorted({d for d, *_ in rows})
per = {d: [0, 0, 0] for d in dates}
for d, l, p, b in rows:
    per[d][0] += p == l; per[d][1] += b == l; per[d][2] += 1
rnd = random.Random(20261222)
A, G = [], []
for _ in range(9999):
    s = [per[rnd.choice(dates)] for _ in dates]
    k = sum(x[2] for x in s)
    A.append(sum(x[0] for x in s) / k)
    G.append((sum(x[0] for x in s) - sum(x[1] for x in s)) / k)
A.sort(); G.sort()
lo, glo = A[int(0.025 * 9999)], G[int(0.025 * 9999)]
fam = {"5R1": "5R", "5R2": "5R", "5R3": "5R", "4R1": "4R", "4R2": "4R",
       "7D1": "7D", "7D2": "7D", "1+31": "1+3", "1+32": "1+3"}
famlib = defaultdict(list)
for t in lib:
    if t in fam:
        famlib[fam[t]].append(t)
famlib = {k: v for k, v in famlib.items() if len(v) >= 2}
fm = {k: max(v, key=lambda t: (tc[t], t)) for k, v in famlib.items()}
fr = [(l, p) for _, l, p, _ in rows if fam.get(l) in famlib]
facc = sum(p == l for l, p in fr) / len(fr)
fmaj = sum(fm[fam[l]] == l for l, _ in fr) / len(fr)
p4 = all(per[d][0] / per[d][2] >= 0.80 for d in dates if per[d][2] >= 30)
print("rows %d dates %d accuracy %.4f (2.5%% %.4f) count-only %.4f gain %+.4f (2.5%% %+.4f)"
      % (N, len(dates), acc, lo, accb, acc - accb, glo))
print("tempo families %s n=%d accuracy %.4f family-majority %.4f" % (sorted(famlib), len(fr), facc, fmaj))
print("min date accuracy (n>=30) %.4f" % min(per[d][0] / per[d][2] for d in dates if per[d][2] >= 30))
P1 = acc >= 0.90 and lo >= 0.85
P2 = acc - accb >= 0.10 and glo > 0
P3 = facc >= 0.80 and facc - fmaj >= 0.10
print("P1", P1, "P2", P2, "P3", P3, "P4", p4)
v = "CONFIRMED" if P1 and P2 and P3 and p4 else ("BROKEN" if acc < 0.80 or glo <= 0 else "QUALIFIED")
print("RECOUNT VERDICT:", v)
