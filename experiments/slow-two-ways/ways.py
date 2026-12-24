"""Does the average of T-2038 hide a reaction of hunting whales to the first slow click of another whale?

    python3 -I ways.py score DIR 2023                    the development season
    python3 -I ways.py plant DIR 2023                    what the test can see, on the development season
    python3 -I ways.py count DIR 2022 2023 2024          cases of each season, read from the minute before only
    python3 -I ways.py score DIR 2022 2024 --frozen      the test, once, after the plan commit

Standard library only, Python 3.9 or later. DIR is experiments/slow-listeners with its
SEASON-bouts.csv, SEASON-listeners.csv and SEASON-recordings.csv, unchanged. The rules are in plan.md."""
import csv
import random
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

BIN = 5            # s, as in the tables
K = 12             # bins before and after, one minute each
QUIET = 90         # s between bout beginnings that count apart, from slow.py
EDGE = 60          # s from both ends of the recording, from slow.py
ACTIVE = 2         # clicks in a bin, from slow.py
MIN_PRE = 3        # active bins before, for each whale of a pair
APART = 30         # degrees between the two listeners of a pair
LIMIT_A = 0.032    # rule A: what one reacting listener in ten adds, from the plant on 2023
LIMIT_B = 0.18     # rule B: what one pair in four taking turns removes, from the plant on 2023
LEAST_A = (300, 12)   # listeners with a matched window, weeks
LEAST_B = (40, 10)    # beginnings with a pair, weeks
TEST = {"2022", "2024"}
turn = lambda x: (x + 180) % 360 - 180


def read(folder, seasons):
    R, B, L = {}, {}, {}
    for y in seasons:
        for r in csv.DictReader(open(Path(folder) / f"{y}-recordings.csv")):
            R[r["recording"]] = int(r["seconds"])
        for r in csv.DictReader(open(Path(folder) / f"{y}-bouts.csv")):
            B.setdefault(r["recording"], []).append((float(r["begin"]), float(r["end"])))
        for r in csv.DictReader(open(Path(folder) / f"{y}-listeners.csv")):
            if r["who"] == "listener":
                L.setdefault(r["recording"], []).append((float(r["bearing"]), [int(c, 36) >= ACTIVE for c in r["clicks_in_5s"]]))
    return R, B, L


def week(name):
    d, t = re.search(r"(\d{8})T(\d{6})", name).groups()
    m = datetime(int(d[:4]), int(d[4:6]), int(d[6:]), int(t[:2]), int(t[2:4]), tzinfo=timezone.utc).timestamp() // 60
    return int(m // 10080)


def fits(i, seconds):
    return i >= K and (i + K + 1) * BIN <= seconds


def beginnings(R, B):
    for name in sorted(B):
        last = -1e9
        for begin, _ in sorted(B[name]):
            i = int(begin // BIN)
            if begin - last > QUIET and EDGE <= begin <= R[name] - EDGE and fits(i, R[name]):
                yield name, i
            last = begin


def shams(name, R, B, strict):
    """Bins of the recording whose window of 25 bins holds no slow click of any bout (strict) or no bout beginning"""
    out = []
    for i in range(K, R[name] // BIN):
        if not fits(i, R[name]):
            continue
        if strict:
            free = all(int(e // BIN) < i - K or int(b // BIN) > i + K for b, e in B[name])
        else:
            free = all(abs(int(b // BIN) - i) > K for b, _ in B[name])
        if free:
            out.append(i)
    return out


def counts(s, i):
    return sum(s[i - K:i]), sum(s[i + 1:i + K + 1])


def apart(b, c, i):
    """Bins with both active, minus the number expected from how many each has, before and after"""
    out = []
    for x, y in ((b[i - K:i], c[i - K:i]), (b[i + 1:i + K + 1], c[i + 1:i + K + 1])):
        out.append(sum(p and q for p, q in zip(x, y)) - sum(x) * sum(y) / K)
    return out[1] - out[0]


def handovers(b, c, i):
    out = []
    for x, y in ((b[i - K:i], c[i - K:i]), (b[i + 1:i + K + 1], c[i + 1:i + K + 1])):
        s = [1 if p and not q else 2 if q and not p else 0 for p, q in zip(x, y)]
        out.append(sum(1 for u, v in zip(s, s[1:]) if u and v and u != v))
    return out[1] - out[0]


def measure(R, B, L, strict=True, plant=0.0, rng=None, rule=""):
    """One row for each beginning: week, rule A excess or None, rule B excess or None, counts"""
    rows = []
    for name, i in beginnings(R, B):
        free = shams(name, R, B, strict)
        ls = L.get(name, [])
        if plant and rule == "A":
            ls = [(c, planted(s, i, plant, rng)) for c, s in ls]
        a = []
        for _, s in ls:
            pre, post = counts(s, i)
            same = [abs(q - p) for p, q in (counts(s, j) for j in free) if p == pre]
            if same:
                a.append(abs(post - pre) / K - sum(same) / len(same) / K)
        b, h = [], []
        for u in range(len(ls)):
            for v in range(u + 1, len(ls)):
                (cu, su), (cv, sv) = ls[u], ls[v]
                if abs(turn(cu - cv)) < APART or min(counts(su, i)[0], counts(sv, i)[0]) < MIN_PRE:
                    continue
                if plant and rule == "B" and rng.random() < plant:
                    sv = by_turns(su, sv, i)
                ok = [j for j in free if min(counts(su, j)[0], counts(sv, j)[0]) >= MIN_PRE]
                if ok:
                    b.append(apart(su, sv, i) - sum(apart(su, sv, j) for j in ok) / len(ok))
                    h.append(handovers(su, sv, i) - sum(handovers(su, sv, j) for j in ok) / len(ok))
        mean = lambda x: sum(x) / len(x) if x else None
        rows.append((week(name), mean(a), mean(b), mean(h), len(ls), len(a), len(b), len(free)))
    return rows


def count(folder, seasons):
    """What the test will have, from the bearings and the minute before each beginning only. Nothing after a beginning is read."""
    for y in seasons:
        R, B, L = read(folder, [y])
        n = ls = pairs = withpair = 0
        weeks = set()
        for name, i in beginnings(R, B):
            n += 1
            weeks.add(week(name))
            pre = [(c, sum(s[i - K:i])) for c, s in L.get(name, [])]
            ls += len(pre)
            k = sum(1 for u in range(len(pre)) for v in range(u + 1, len(pre))
                    if abs(turn(pre[u][0] - pre[v][0])) >= APART and min(pre[u][1], pre[v][1]) >= MIN_PRE)
            pairs += k
            withpair += k > 0
        print(f"  {y}: {n} beginnings in {len(weeks)} weeks, {ls} listeners, {pairs} pairs at {withpair} beginnings")


def planted(s, i, share, rng):
    """Rule A plant: half of the share fall silent for the minute after, half click through it"""
    r = rng.random()
    if r >= share:
        return s
    s = list(s)
    s[i + 1:i + K + 1] = [r >= share / 2] * K
    return s


def by_turns(b, c, i):
    """Rule B plant: the second whale keeps its number of active bins after and moves them to bins where the first is silent"""
    c = list(c)
    n = sum(c[i + 1:i + K + 1])
    free = [j for j in range(i + 1, i + K + 1) if not b[j]] + [j for j in range(i + 1, i + K + 1) if b[j]]
    for j in range(i + 1, i + K + 1):
        c[j] = False
    for j in free[:n]:
        c[j] = True
    return c


def interval(rows, col, reps=4000, seed=0):
    x = [(r[0], r[col]) for r in rows if r[col] is not None]
    if not x:
        return None
    weeks = sorted({w for w, _ in x})
    tot = {w: [0.0, 0] for w in weeks}
    for w, v in x:
        tot[w][0] += v
        tot[w][1] += 1
    rng, draws = random.Random(seed), []
    for _ in range(reps):
        pick = [tot[rng.choice(weeks)] for _ in weeks]
        draws.append(sum(p[0] for p in pick) / sum(p[1] for p in pick))
    draws.sort()
    return sum(v for _, v in x) / len(x), draws[int(0.025 * reps)], draws[int(0.975 * reps) - 1], len(x), len(weeks)


def show(name, r, unit=""):
    if r is None:
        print(f"  {name:52s} no cases")
    else:
        print(f"  {name:52s} {r[0]:+.4f}  95% [{r[1]:+.4f}, {r[2]:+.4f}] {unit}  {r[3]} beginnings, {r[4]} weeks")


def score(folder, seasons):
    R, B, L = read(folder, seasons)
    for strict in (True, False):
        rows = measure(R, B, L, strict)
        print(f"{'+'.join(seasons)}: {len(rows)} beginnings in {len({r[0] for r in rows})} weeks. "
              f"{'THE RULES. Chance windows hold no slow click of any bout' if strict else 'WITHOUT A VOTE. Chance windows hold no bout beginning'}: "
              f"{sum(r[7] > 0 for r in rows)} beginnings have one, median {sorted(r[7] for r in rows)[len(rows) // 2]} for a beginning")
        print(f"  listeners {sum(r[4] for r in rows)}, with a matched window {sum(r[5] for r in rows)}; pairs with a window {sum(r[6] for r in rows)} at {sum(r[6] > 0 for r in rows)} beginnings")
        a, b = interval(rows, 1), interval(rows, 2)
        show("A. change of a listener, either way, beyond chance", a, "of the minute")
        if strict and a:
            few = sum(r[5] for r in rows) < LEAST_A[0] or a[4] < LEAST_A[1]
            print("    ->", "no verdict, too few cases" if few else "A HIDDEN REACTION" if a[1] > 0 else
                  f"NOTHING HIDDEN, fewer than one listener in ten (below {LIMIT_A})" if a[2] < LIMIT_A else "open")
        show("B. both clicking at once, beyond chance", b, "bins of 12")
        if strict and b:
            few = b[3] < LEAST_B[0] or b[4] < LEAST_B[1]
            print("    ->", "no verdict, too few cases" if few else "BY TURNS" if b[2] < 0 else "TOGETHER" if b[1] > 0 else
                  f"NOT REARRANGED, fewer than one pair in four (within {LIMIT_B})" if -LIMIT_B < b[1] and b[2] < LIMIT_B else "open")
        show("   without a vote: handovers", interval(rows, 3), "in a minute")


def plant(folder, seasons):
    R, B, L = read(folder, seasons)
    for share in (0.05, 0.1, 0.2, 0.3, 0.5):
        a, b = [], []
        for seed in range(100):
            ra = interval(measure(R, B, L, True, share, random.Random(seed), "A"), 1, 400)
            rb = interval(measure(R, B, L, True, share, random.Random(seed), "B"), 2, 400)
            a.append((ra[0], ra[1] > 0))
            b.append((rb[0], rb[2] < 0))
        print(f"  planted in {share:.0%}: A {sum(x for x, _ in a) / 100:+.4f}, interval above 0 in {sum(y for _, y in a)} of 100; B {sum(x for x, _ in b) / 100:+.4f}, interval below 0 in {sum(y for _, y in b)} of 100")


if __name__ == "__main__":
    what, folder, *rest = sys.argv[1:]
    seasons = [x for x in rest if not x.startswith("--")]
    if what != "count" and TEST & set(seasons) and "--frozen" not in rest:
        sys.exit("2022 and 2024 are the test. Run them once, after the plan commit, with --frozen.")
    {"score": score, "plant": plant, "count": count}[what](folder, seasons)
