"""Separate recount of unfamiliar calls, their twins and the shuffled dates. Standard library, no shared code. Usage: pacific|dominica TABLE [SHUFFLES]"""
import csv, hashlib, random, sys
from collections import defaultdict

kind, path = sys.argv[1:3]
times = int(sys.argv[3]) if len(sys.argv) > 3 else 200
raw = open(path, "rb").read()
want = {"pacific": "96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf",
        "dominica": "53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45"}[kind]
if hashlib.sha256(raw).hexdigest() != want:
    sys.exit("refused: not the pinned table")
calls = []
for r in csv.DictReader(raw.decode("utf-8-sig").splitlines()):
    if kind == "pacific":
        n, day, group = int(r["nclicks"]), r["date"], (r["clan_name"], r["loc"])
        if len(day) != 10:                     # 36 calls carry only the year 1992
            continue
    else:
        a = r["Date"].split("-" if "-" in r["Date"] else "/")
        n, day, group = int(r["nClicks"]), "%04d%02d%02d" % tuple(int(v) for v in a[::-1]), (r["Clan"], r["Unit"])
    if 3 <= n <= (11 if kind == "pacific" else 10):
        g = [float(r["ICI%d" % k]) for k in range(1, n)]
        if all(v > 0 for v in g):
            calls.append((n, group, day, g))
order = {d: k for k, d in enumerate(sorted({c[2] for c in calls}))}


def alike(a, b):
    room = .15 * (sum(a) + sum(b)) / (2 * len(a))
    return all(abs(x - y) <= room for x, y in zip(a, b))


bins = defaultdict(list)                       # look up by length, since alike calls differ by at most 15% in the whole
for c in calls:
    bins[c[0], order[c[2]] % 2].append((sum(c[3]), c[3]))
for v in bins.values():
    v.sort()
from bisect import bisect_left


def familiar(c):
    v, s = bins[c[0], 1 - order[c[2]] % 2], sum(c[3])
    k = bisect_left(v, (s * .86, []))
    while k < len(v) and v[k][0] <= s * 1.17:
        if alike(c[3], v[k][1]):
            return True
        k += 1
    return False


known = defaultdict(list)
odd = []
for c in calls:
    if familiar(c):
        known[c[1], c[2], c[0]].append(c[3])
    elif 4 <= c[0] <= 10:
        odd.append(c)


def without_one(g):
    yield g[1:]
    yield g[:-1]
    for k in range(len(g) - 1):
        yield g[:k] + [g[k] + g[k + 1]] + g[k + 2:]


def explained(c):
    n, where, day, g = c
    return any(alike(s, y) for y in known[where, day, n - 1] for s in without_one(g)) or \
        any(alike(g, s) for y in known[where, day, n + 1] for s in without_one(y))


print(f"{sum(4 <= c[0] <= 10 for c in calls)} calls, {len(odd)} unfamiliar")
rng = random.Random(8)
for name, kept in (("without explained calls", [c for c in odd if not explained(c)]), ("all unfamiliar calls", odd)):
    strata = defaultdict(list)
    for k, c in enumerate(kept):
        strata[c[1], c[0]].append(k)
    pairs = [(i, j) for s in strata.values() for x, i in enumerate(s) for j in s[:x]
             if alike(kept[i][3], kept[j][3]) and max(abs(a - b) for a, b in zip(kept[i][3], kept[j][3])) > .002 + 1e-9]

    def share(day):
        hit = set()
        for i, j in pairs:
            if day[i] == day[j]:
                hit |= {i, j}
        return len(hit) / len(kept)
    real, chance = [c[2] for c in kept], []
    for _ in range(times):
        day = real[:]
        for s in strata.values():
            for k, v in zip(s, rng.sample(s, len(s))):
                day[k] = real[v]
        chance.append(share(day))
    print(f"{name}: {len(kept)}, with a twin {share(real):.3f}, dates shuffled mean {sum(chance) / times:.3f} max {max(chance):.3f}")
