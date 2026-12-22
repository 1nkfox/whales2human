"""Second calculation, no shared code. Usage: check.py S02.csv S01.csv  (standard library)

On how many days does a type occur, against the number if the calls of a group were dealt out over its days?
Ranks inside the group; mean product over pairs of groups; chance deals the types of a group anew.
"""
import csv
import random
import statistics as st
import sys
from collections import Counter, defaultdict
from itertools import combinations

random.seed(5)
seas = {"Pacific": defaultdict(list), "Dominica": defaultdict(list)}
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig", errors="replace", newline="")):
    if len(r["date"]) == 10 and r["clan_name"] not in ("", "NA", "#N/A") and r["coda_type"] not in ("", "NA", "#N/A"):
        seas["Pacific"][r["clan_name"], r["loc"] + r["date"][:4], r["date"]].append(r["coda_type"])
for r in csv.DictReader(open(sys.argv[2], encoding="utf-8-sig", errors="replace", newline="")):
    if r["Clan"] == "EC1" and "NOISE" not in r["CodaType"] and r["Unit"] not in ("", "ZZZ", "NA"):
        seas["Dominica"][r["Unit"], "", r["Date"].replace("-", "/")].append(r["CodaType"])
for sea, days in seas.items():
    days = {k: v for k, v in days.items() if len(v) >= 20}
    per = Counter(k[:2] for k in days)
    days = {k: v for k, v in days.items() if per[k[:2]] >= 3}
    value = defaultdict(dict)
    for g in sorted({k[0] for k in days}):
        strata = defaultdict(list)
        for k, v in sorted(days.items()):
            if k[0] == g:
                strata[k[1]].append(v)
        total = Counter(t for s in strata.values() for v in s for t in v)
        keep = [t for t in total if total[t] >= 15]
        if len(keep) < 5:
            continue
        seen = Counter(t for s in strata.values() for v in s for t in set(v))
        deals = defaultdict(list)
        for _ in range(200):
            now = Counter()
            for s in strata.values():
                pool = [t for v in s for t in v]
                random.shuffle(pool)
                i = 0
                for v in s:
                    now.update(set(pool[i:i + len(v)]))
                    i += len(v)
            for t in keep:
                deals[t].append(now[t])
        lack = {t: (st.fmean(deals[t]) - seen[t]) / st.fmean(deals[t]) for t in keep}
        # against the four types of nearest frequency, so that rare types are compared with rare ones
        order = sorted(keep, key=lambda t: total[t])
        for i, t in enumerate(order):
            near = sorted((x for x in order if x != t), key=lambda x: abs(order.index(x) - i))[:4]
            value[t][g] = sum(lack[t] > lack[x] for x in near) / 4 + .5 * sum(lack[t] == lack[x] for x in near) / 4 - .5
    groups = sorted({g for v in value.values() for g in v})

    def score(mix):
        v = value
        if mix:
            v = defaultdict(dict)
            for g in groups:
                names = [t for t in value if g in value[t]]
                for t, u in zip(names, random.sample(names, len(names))):
                    v[t][g] = value[u][g]
        p = [x[a] * x[b] for x in v.values() for a, b in combinations(sorted(x), 2)]
        return st.fmean(p)

    real, fake = score(False), [score(True) for _ in range(3000)]
    print(f"{sea}: groups {len(groups)}, types {sum(len(v) > 1 for v in value.values())}, mean product {real:+.4f} (chance {st.fmean(fake):+.4f}), one-sided p {(1 + sum(f >= real for f in fake)) / 3001:.4f}")
