"""Does the average of T-2038 hide a reaction of hunting whales to the first slow click of another whale?

    python3 -I ways.py score DIR 2023                    the development season
    python3 -I ways.py null DIR 2023                     the same rules on data with no reaction: bias and false verdicts
    python3 -I ways.py plant DIR 2023                    what the test can see, effects put into data with no reaction
    python3 -I ways.py count DIR 2022 2023 2024          cases of each season, no click of a listener is decoded
    python3 -I ways.py score DIR 2022 2024 --frozen      the test, once, after the plan commit and the owner's word
    python3 -I ways.py null DIR 2022 2024 --frozen       its null check, with the test

Standard library only, Python 3.9 or later. DIR is experiments/slow-listeners with its
SEASON-bouts.csv, SEASON-listeners.csv and SEASON-recordings.csv, unchanged. The rules are in plan.md.
Version 2 of 2026-12-24. Version 1 is in commit 506b1caac."""
import csv
import hashlib
import random
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

BIN = 500          # hundredths of a second in a step, as in the tables
K = 12             # steps before and after, one minute each
QUIET = 9000       # hundredths of a second between bout beginnings that count apart, from slow.py
EDGE = 6000        # hundredths of a second from both ends of the recording, from slow.py
ACTIVE = 2         # clicks in a step, from slow.py
MIN_PRE = 3        # active steps before, for each whale of a pair
APART = 30         # degrees between the two listeners of a pair
SHORT = 400        # seconds: recordings below are "short" (about 5 minutes), the others "long" (about 9)
LIMIT = {"A": 0.029, "B": 0.21}    # sizes called small, in the units of each score: the mean scores of two plants on 2023
LEAST = {"A": (300, 12), "B": (40, 10)}   # cases (listeners with a reference, beginnings with a pair) and weeks
REPS = 4000        # draws of whole weeks
NULLS = 500        # rotations of the null check
BIAS = 0.25        # the mean null score may be this share of LIMIT at most
FALSE = (0.05, 0.075)   # null trials with one directional verdict, and with "A more" or "B less", at most
DROP = 0.2         # share of clicks removed in steps with a slow click, a strong version of the trap of T-2038
TEST = {"2022", "2024"}
SHA = {
    "2022-bouts.csv": "878f60ef1afe452a83ef5816ed780e85558904712715928db47b3d4b824498c4",
    "2022-listeners.csv": "01e179d55243d1827a63ee76e056ce7fdfdd1058361b3facabc45f975d35ddc4",
    "2022-recordings.csv": "22ec33ad9579764df90b7f5d3177e659757175592b4c7417262e843241182fa0",
    "2023-bouts.csv": "173ab1419467840f841c5035e98b006350da9f2a594736bb25e9c401c1a4456b",
    "2023-listeners.csv": "43efac6587e6ae61284d1f19120b24bb905b542831c3fabddf20fc2ed9d9a919",
    "2023-recordings.csv": "fdcc87b1291b2166dc0f486262f3da84774782bb155b7d290681914793d95c4d",
    "2024-bouts.csv": "65db8ffbea482673b53457f2f982d5a8b177654b8b3011293566818ab83c1c31",
    "2024-listeners.csv": "9c61016fb902dd0abf1f399e08a63284492d5b171a97932cc2da00efd3ee6e40",
    "2024-recordings.csv": "62cef8f0a606af10ee9e07f8a38aafa64662bd86eb1b370f0af50131019fa5e9",
}
hundredths = lambda text: int(round(float(text) * 100))
mean = lambda x: sum(x) / len(x) if x else None


def middle(x):
    """The two ends of the middle 95% of a list: as many values lie below the first as above the second"""
    x, k = sorted(x), int(0.025 * len(x))
    return x[k], x[len(x) - 1 - k]


# ------------------------------------------------------------------ the tables
def table(folder, name):
    data = (Path(folder) / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA[name]:
        sys.exit(f"{name} is not the file of the plan. Nothing was scored.")
    return csv.DictReader(data.decode().splitlines())


def read(folder, seasons, clicks=True):
    """R: seconds of a recording. S: its season. B: its bouts. L: its listeners, each a bearing in tenths of a degree and the clicks of every step"""
    R, S, B, L = {}, {}, {}, {}
    for y in seasons:
        for r in table(folder, f"{y}-recordings.csv"):
            if r["recording"] in R:
                sys.exit(f"{r['recording']} is in two tables. Nothing was scored.")
            R[r["recording"]], S[r["recording"]] = int(r["seconds"]), y
        for r in table(folder, f"{y}-bouts.csv"):
            clear = int(r["clicks"]) >= 7 and int(round(float(r["scatter"]) * 1000)) < 50
            B.setdefault(r["recording"], []).append((hundredths(r["begin"]), hundredths(r["end"]), clear))
        for r in table(folder, f"{y}-listeners.csv"):
            if r["who"] == "listener":
                steps = [int(c, 36) for c in r["clicks_in_5s"]] if clicks else None
                L.setdefault(r["recording"], []).append((int(round(float(r["bearing"]) * 10)), steps))
    return R, S, B, L


def week(name):
    d, t = re.search(r"(\d{8})T(\d{6})", name).groups()
    m = datetime(int(d[:4]), int(d[4:6]), int(d[6:]), int(t[:2]), int(t[2:4]), tzinfo=timezone.utc).timestamp() // 60
    return int(m // 10080)


def first_day(w):
    """A week begins on a Thursday, as 1970 did"""
    return datetime.fromtimestamp(w * 10080 * 60, timezone.utc).strftime("%Y-%m-%d")


def group(name, R, S):
    return S[name], R[name] < SHORT


def fits(i, seconds):
    return i >= K and (i + K + 1) * 5 <= seconds


def filled(bouts):
    """Steps with a slow click: from the step of the first click of a bout to the step of its last"""
    return {k for b, e, _ in bouts for k in range(b // BIN, e // BIN + 1)}


def beginnings(R, B):
    """Recording, onset step, clear bout or not, no other bout within the two minutes or not"""
    for name in sorted(B):
        last = None
        for b, e, clear in sorted(B[name]):
            i = b // BIN
            if (last is None or b - last > QUIET) and EDGE <= b <= R[name] * 100 - EDGE and fits(i, R[name]):
                others = filled([x for x in B[name] if x != (b, e, clear)])
                yield name, i, clear, not any(k in others for k in range(i - K, i + K + 1))
            last = b


def chance(name, R, B):
    """Steps of the recording whose 25 steps hold no slow click of any bout"""
    full = filled(B[name])
    return [j for j in range(K, R[name] // 5 + 1) if fits(j, R[name]) and not any(k in full for k in range(j - K, j + K + 1))]


def away(a, b):
    """Tenths of a degree between two bearings, the short way round"""
    return abs((a - b + 1800) % 3600 - 1800)


# ------------------------------------------------------------------ one minute before and one after
def halves(s, i):
    return s[i - K:i], s[i + 1:i + K + 1]


def together(x, y):
    """Steps with both active, beyond the number that their own activity gives"""
    return sum(p and q for p, q in zip(x, y)) - sum(x) * sum(y) / K


def handover(x, y):
    """Neighbouring steps of one minute where only one whale is active in the first and only the other in the second"""
    s = [1 if p and not q else 2 if q and not p else 0 for p, q in zip(x, y)]
    return sum(1 for u, v in zip(s, s[1:]) if u and v and u != v)


def pair(x, y, i):
    """Steps at once before, change of 'together', change of handovers. None if one of the two has fewer than 3 active steps before"""
    (xa, xb), (ya, yb) = halves(x, i), halves(y, i)
    if min(sum(xa), sum(ya)) < MIN_PRE:
        return None
    return sum(p and q for p, q in zip(xa, ya)), together(xb, yb) - together(xa, ya), handover(xb, yb) - handover(xa, ya)


def prepare(R, L):
    """For every listener and every step whose two minutes fit: active steps before and after. For every pair of listeners: pair()."""
    T = {}
    for name, ls in L.items():
        js = [j for j in range(K, R[name] // 5 + 1) if fits(j, R[name])]
        on = [[c >= ACTIVE for c in s] for _, s in ls]
        one = [{j: tuple(map(sum, halves(s, j))) for j in js} for s in on]
        two = [(away(ls[u][0], ls[v][0]), {j: pair(on[u], on[v], j) for j in js})
               for u in range(len(ls)) for v in range(u + 1, len(ls)) if away(ls[u][0], ls[v][0]) >= APART * 10]
        T[name] = on, one, two
    return T


# ------------------------------------------------------------------ the two rules
def by_turns(x, y, i):
    """Rule B plant: the second whale keeps its number of active steps after and moves them to steps where the first is silent, earliest first. If these are too few, to the first steps where the first is active."""
    y = list(y)
    after = range(i + 1, i + K + 1)
    order = [j for j in after if not x[j]] + [j for j in after if x[j]]
    n = sum(y[j] for j in after)
    for j in after:
        y[j] = False
    for j in order[:n]:
        y[j] = True
    return y


def measure(R, S, B, L, T, apart=APART, plant=None, share=0.0, rng=None):
    """One row for each beginning, with the sum of the excess over its cases and their number. plant: "A", "B" or "drop", put into the scored two minutes only."""
    free = {name: chance(name, R, B) for name in B}
    full = {name: filled(B[name]) for name in B}
    tot, own = {}, {}
    for name in B:                                                       # the reference: chance windows of every recording
        if name not in T:
            continue
        g, (_, one, two) = group(name, R, S), T[name]
        for l in one:
            for j in free[name]:
                a, b = l[j]
                for d in (tot.setdefault(("A", g, a), [0, 0, 0]), own.setdefault(("A", name, a), [0, 0, 0])):
                    d[0] += abs(b - a)
                    d[2] += 1
        for gap, w in two:
            for j in free[name] if gap >= apart * 10 else []:
                if w[j]:
                    for d in (tot.setdefault(("B", g, w[j][0]), [0, 0, 0]), own.setdefault(("B", name, w[j][0]), [0, 0, 0])):
                        d[0] += w[j][1]
                        d[1] += w[j][2]
                        d[2] += 1

    def other(rule, name, level):
        """Mean over the chance windows of the other recordings of the same season and length with the same level before"""
        t, o = tot.get((rule, group(name, R, S), level), (0, 0, 0)), own.get((rule, name, level), (0, 0, 0))
        return ((t[0] - o[0]) / (t[2] - o[2]), (t[1] - o[1]) / (t[2] - o[2])) if t[2] > o[2] else None

    rows = []
    for name, i, clear, alone in beginnings(R, B):
        on, one, two = T.get(name, ([], [], []))
        if plant == "drop":                                               # some clicks are lost in steps with a slow click
            on = [[sum(rng.random() >= share for _ in range(c)) if k in full[name] and abs(k - i) <= K else c for k, c in enumerate(s)] for _, s in L.get(name, [])]
            on = [[c >= ACTIVE for c in s] for s in on]
        early = [j for j in free[name] if j <= i - 2 * K - 1]
        a, a_own = [], []
        for u, s in enumerate(on):
            pre, post = map(sum, halves(s, i))
            if plant == "A":
                r = rng.random()
                post = post if r >= share else 0 if r < share / 2 else K
            ref = other("A", name, pre)
            if ref:
                a.append((abs(post - pre) - ref[0]) / K)
            same = [abs(one[u][j][1] - pre) for j in early if one[u][j][0] == pre]
            if same:
                a_own.append((abs(post - pre) - mean(same)) / K)
        b, h, b_own, pairs, k = [], [], [], 0, 0
        for u in range(len(on)):
            for v in range(u + 1, len(on)):
                if away(L[name][u][0], L[name][v][0]) < APART * 10:
                    continue
                gap, w = two[k]
                k += 1
                x = on[v]
                if plant == "B" and pair(on[u], x, i) and rng.random() < share:
                    x = by_turns(on[u], x, i)
                p = pair(on[u], x, i)
                if gap < apart * 10 or p is None:
                    continue
                pairs += 1
                ref = other("B", name, p[0])
                if ref:
                    b.append(p[1] - ref[0])
                    h.append(p[2] - ref[1])
                same = [w[j][1] for j in early if w[j] and w[j][0] == p[0]]
                if same:
                    b_own.append(p[1] - mean(same))
        rows.append(dict(week=week(name), season=S[name], clear=clear, alone=alone, listeners=len(on), pairs=pairs,
                         A=(sum(a), len(a)), B=(sum(b), len(b)), H=(sum(h), len(h)), A_own=(sum(a_own), len(a_own)), B_own=(sum(b_own), len(b_own))))
    return rows


# ------------------------------------------------------------------ intervals and verdicts
DRAWS = {}


def interval(rows, key):
    """Score: the excess summed over all cases, divided by their number. 95% interval from whole weeks. Cases, beginnings with a case, weeks,
    lowest and highest score when one week is left out, share of the largest week, weeks by weight"""
    x = [(r["week"], r[key]) for r in rows if r[key][1]]
    if not x:
        return None
    weeks = sorted({w for w, _ in x})
    tot = [[sum(v[0] for u, v in x if u == w), sum(v[1] for u, v in x if u == w)] for w in weeks]
    n = len(weeks)
    if n not in DRAWS:
        rng = random.Random(0)
        DRAWS[n] = [[rng.randrange(n) for _ in range(n)] for _ in range(REPS)]
    low, high = middle([sum(tot[k][0] for k in pick) / sum(tot[k][1] for k in pick) for pick in DRAWS[n]])
    s, m = sum(t[0] for t in tot), sum(t[1] for t in tot)
    out = [(s - t[0]) / (m - t[1]) for t in tot if m > t[1]] or [s / m]
    return dict(score=s / m, low=low, high=high, cases=m, beginnings=len(x), weeks=n,
                least=min(out), most=max(out), largest=max(t[1] for t in tot) / m, weight=m * m / sum(t[1] ** 2 for t in tot))


def point(rows, key):
    n = sum(r[key][1] for r in rows)
    return sum(r[key][0] for r in rows) / n if n else None


def verdict(rule, r, null):
    """(direction, small). Direction is +1, -1 or 0. None, None when the cases are too few. null: scores of rotations of the same tables.
    A direction needs three things: the week interval leaves out 0, no single week carries the sign, and the score lies outside 95% of the null scores.
    Small needs the week interval, every score with one week left out and the score minus 95% of the null scores inside the limit, and a null mean near 0."""
    if r is None or r["cases" if rule == "A" else "beginnings"] < LEAST[rule][0] or r["weeks"] < LEAST[rule][1]:
        return None, None
    lim, (bottom, top) = LIMIT[rule], middle(null)
    up = r["low"] > 0 and r["least"] > 0 and r["score"] > top
    down = r["high"] < 0 and r["most"] < 0 and r["score"] < bottom
    small = (-lim < min(r["low"], r["least"], r["score"] - top) and max(r["high"], r["most"], r["score"] - bottom) < lim
             and abs(mean(null)) <= BIAS * lim)
    return (1 if up else -1 if down else 0), small


def weeks_only(r):
    """The first reading of version 2, kept to show why it was left: a direction from the week interval alone"""
    return None if r is None else 1 if r["low"] > 0 else -1 if r["high"] < 0 else 0


WORDS = {"A": {1: "MORE CHANGE THAN BY CHANCE", -1: "LESS CHANGE THAN BY CHANCE", 0: "NO HIDDEN CHANGE OF {} OR MORE"},
         "B": {1: "MORE AT ONCE", -1: "LESS AT ONCE", 0: "NOT REARRANGED BY {} STEPS OR MORE"}}


def words(rule, v):
    if v[0] is None:
        return "no verdict, too few cases"
    if v[0]:
        return WORDS[rule][v[0]] + (f", and small: below {LIMIT[rule]}" if v[1] else "")
    return WORDS[rule][0].format(LIMIT[rule]) if v[1] else "open"


def show(name, r, unit=""):
    if r is None:
        print(f"  {name:50s} no cases")
    else:
        print(f"  {name:50s} {r['score']:+.4f}  95% [{r['low']:+.4f}, {r['high']:+.4f}] {unit}  {r['cases']} cases at {r['beginnings']} beginnings, {r['weeks']} weeks")


# ------------------------------------------------------------------ data with no reaction
def rotated(R, S, B, seed):
    """Every recording with a bout gets the bouts of another one of the same season and length, a number of places further in the order of the names"""
    rng, out = random.Random(seed), {}
    for g in sorted({group(n, R, S) for n in B}):
        names = sorted(n for n in B if group(n, R, S) == g)
        if len(names) > 1:
            k = rng.randrange(1, len(names))
            for j, n in enumerate(names):
                out[n] = B[names[(j + k) % len(names)]]
    return out


def nulls(R, S, B, L, T, seeds):
    """Scores of rotations, no intervals"""
    out = {"A": [], "B": [], "H": []}
    for seed in seeds:
        rows = measure(R, S, rotated(R, S, B, seed), L, T)
        for k in out:
            if point(rows, k) is not None:
                out[k].append(point(rows, k))
        print(f"\r  null score {len(out['A'])} of {len(seeds)}", end="", file=sys.stderr)
    return out


def trials(R, S, B, L, T, seeds, ref, plant=None, share=0.0):
    """Scores and verdicts of rotations, read against the null scores ref of other rotations"""
    out = []
    for seed in seeds:
        rows = measure(R, S, rotated(R, S, B, seed), L, T, plant=plant if plant != "AB" else "A", share=share, rng=random.Random(10000 + seed))
        a = interval(rows, "A")
        if plant == "AB":
            rows = measure(R, S, rotated(R, S, B, seed), L, T, plant="B", share=share, rng=random.Random(10000 + seed))
        b = interval(rows, "B")
        out.append(dict(A=a["score"] if a else None, B=b["score"] if b else None, wA=weeks_only(a), wB=weeks_only(b),
                        vA=verdict("A", a, ref["A"]), vB=verdict("B", b, ref["B"]),
                        A_own=point(rows, "A_own"), B_own=point(rows, "B_own"), H=point(rows, "H")))
        print(f"\r  trial {len(out)} of {len(seeds)}     ", end="", file=sys.stderr)
    print("\r" + " " * 40 + "\r", end="", file=sys.stderr)
    return out


def spread(t, key):
    x = [v[key] for v in t if v[key] is not None]
    return f"{mean(x):+.4f}, 95% of them from {middle(x)[0]:+.4f} to {middle(x)[1]:+.4f}"


def tally(t, rule):
    v = [x["v" + rule] for x in t]
    f = lambda test: sum(1 for d in v if test(d))
    return (f"{WORDS[rule][1].lower()} {f(lambda d: d[0] == 1)}, {WORDS[rule][-1].lower()} {f(lambda d: d[0] == -1)}, "
            f"small {f(lambda d: d[0] == 0 and d[1])}, open {f(lambda d: d[0] == 0 and not d[1])}, too few cases {f(lambda d: d[0] is None)}")


def null(folder, seasons):
    R, S, B, L = read(folder, seasons)
    T = prepare(R, L)
    ref = nulls(R, S, B, L, T, range(NULLS, 2 * NULLS))
    t = trials(R, S, B, L, T, range(NULLS), ref)
    print(f"{'+'.join(seasons)}: {NULLS} rotations of the bouts among recordings of the same season and length. No reaction is in these data.")
    print(f"Verdicts are read against the scores of {NULLS} other rotations.")
    ok = True
    for rule in "AB":
        m = mean([x[rule] for x in t if x[rule] is not None])
        v, w = [x["v" + rule][0] for x in t], [x["w" + rule] for x in t]
        ok = ok and abs(m) <= BIAS * LIMIT[rule] and max(v.count(1), v.count(-1)) <= FALSE[0] * NULLS
        print(f"  {rule}. null scores {spread(t, rule)}. Bias limit {BIAS * LIMIT[rule]:.4f}: {'FAILS' if abs(m) > BIAS * LIMIT[rule] else 'holds'}")
        print(f"     verdicts in {NULLS}: {tally(t, rule)}. Limit {FALSE[0] * NULLS:.0f} for a direction: {'FAILS' if max(v.count(1), v.count(-1)) > FALSE[0] * NULLS else 'holds'}")
        print(f"     the week interval alone, left: above 0 in {w.count(1)}, below 0 in {w.count(-1)}. Limit {FALSE[0] * NULLS:.0f}: {'FAILS' if max(w.count(1), w.count(-1)) > FALSE[0] * NULLS else 'holds'}")
    both = sum(1 for x in t if x["vA"][0] == 1 or x["vB"][0] == -1)
    ok = ok and both <= FALSE[1] * NULLS
    print(f"  'more change' for A or 'less at once' for B: {both} of {NULLS}. Limit {FALSE[1] * NULLS:.1f}: {'FAILS' if both > FALSE[1] * NULLS else 'holds'}")
    print(f"     the week interval alone, left: {sum(1 for x in t if x['wA'] == 1 or x['wB'] == -1)}")
    print("  ->", "THE RULES MAY BE SCORED" if ok else "THE RULES ARE BIASED ON THESE TABLES, no verdict")
    print("Without a vote")
    print(f"  handovers, null scores {spread(t, 'H')}")
    print(f"  chance windows of the same recording, at least 25 steps earlier: A {spread(t, 'A_own')}")
    print(f"                                                                    B {spread(t, 'B_own')}")
    t = trials(R, S, B, L, T, range(100), ref, "drop", DROP)
    print(f"  {DROP:.0%} of the clicks lost in steps with a slow click, 100 rotations: A {spread(t, 'A')}")
    print(f"     verdicts: {tally(t, 'A')}")
    print(f"                                                                    B {spread(t, 'B')}")
    print(f"     verdicts: {tally(t, 'B')}")


def plant(folder, seasons):
    R, S, B, L = read(folder, seasons)
    T = prepare(R, L)
    ref = nulls(R, S, B, L, T, range(NULLS, 2 * NULLS))
    print(f"{'+'.join(seasons)}: an effect put into data with no reaction, 100 rotations each, read against {NULLS} other rotations")
    for share in (0.05, 0.1, 0.2, 0.25, 0.3, 0.5):
        t = trials(R, S, B, L, T, range(100), ref, "AB", share)
        print(f"  in {share:.0%}: A {mean([x['A'] for x in t]):+.4f}, verdicts: {tally(t, 'A')}")
        print(f"          B {mean([x['B'] for x in t]):+.4f}, verdicts: {tally(t, 'B')}")


# ------------------------------------------------------------------ the score
def score(folder, seasons):
    R, S, B, L = read(folder, seasons)
    T = prepare(R, L)
    rows = measure(R, S, B, L, T)
    ref = nulls(R, S, B, L, T, range(NULLS))
    print("\r" + " " * 40 + "\r", end="", file=sys.stderr)
    print(f"{'+'.join(seasons)}: {len(rows)} beginnings in {len({r['week'] for r in rows})} weeks, {sum(r['listeners'] for r in rows)} listeners at them, "
          f"{sum(r['pairs'] for r in rows)} pairs at {sum(r['pairs'] > 0 for r in rows)}")
    for rule, name, unit in (("A", "A. change of a listener, either way, beyond chance", "of the minute"), ("B", "B. both clicking at once, beyond chance", "steps of 12")):
        r = interval(rows, rule)
        if rule == "A":
            print(f"  A: {sum(x['A'][1] for x in rows)} listeners have a reference, {sum(x['listeners'] - x['A'][1] for x in rows)} have none, "
                  f"{sum(x['listeners'] > 0 and x['A'][1] == 0 for x in rows)} beginnings with listeners lose all of them")
        else:
            print(f"  B: {sum(x['B'][1] for x in rows)} pairs have a reference, {sum(x['pairs'] - x['B'][1] for x in rows)} have none, "
                  f"{sum(x['pairs'] > 0 and x['B'][1] == 0 for x in rows)} beginnings with pairs lose all of them")
        show(name, r, unit)
        if r:
            print(f"     {NULLS} null scores of the same tables: mean {mean(ref[rule]):+.4f}, 95% of them from {middle(ref[rule])[0]:+.4f} to {middle(ref[rule])[1]:+.4f}")
            print(f"     one week left out: from {r['least']:+.4f} to {r['most']:+.4f}. Largest week {r['largest']:.0%} of the cases, {r['weight']:.1f} weeks by weight")
        print("    ->", words(rule, verdict(rule, r, ref[rule])))
    print("Weeks: first day, cases and score for A, for B")
    for w in sorted({r["week"] for r in rows}):
        a, b = ((sum(r[k][0] for r in rows if r["week"] == w), sum(r[k][1] for r in rows if r["week"] == w)) for k in "AB")
        print(f"  {first_day(w)}  " + "  ".join(f"{v[1]:3d} {v[0] / v[1]:+.3f}" if v[1] else "  0       " for v in (a, b)))
    print("Without a vote")
    show("handovers beyond chance", interval(rows, "H"), "in a minute")
    print(f"     {NULLS} null scores of the same tables: mean {mean(ref['H']):+.4f}, 95% of them from {middle(ref['H'])[0]:+.4f} to {middle(ref['H'])[1]:+.4f}")
    for y in seasons if len(seasons) > 1 else []:
        show(f"{y} alone: A", interval([r for r in rows if r["season"] == y], "A"))
        show(f"{y} alone: B", interval([r for r in rows if r["season"] == y], "B"))
    show("pairs 60 degrees apart or more: B", interval(measure(R, S, B, L, T, apart=60), "B"))
    for key, name in (("clear", "clear bouts only"), ("alone", "no other bout within the two minutes")):
        show(f"{name}: A", interval([r for r in rows if r[key]], "A"))
        show(f"{name}: B", interval([r for r in rows if r[key]], "B"))
    print("  chance windows of the same recording, at least 25 steps earlier, a reference that the null check finds biased")
    show("  A", interval(rows, "A_own"))
    show("  B", interval(rows, "B_own"))


def count(folder, seasons):
    """What a season holds, from the bouts, the lengths and the bearings. No click of a listener is decoded."""
    for y in seasons:
        R, S, B, L = read(folder, [y], clicks=False)
        rows = list(beginnings(R, B))
        apart = lambda n: sum(1 for u in range(len(L.get(n, []))) for v in range(u + 1, len(L[n])) if away(L[n][u][0], L[n][v][0]) >= APART * 10)
        print(f"  {y}: {len(rows)} beginnings in {len({week(r[0]) for r in rows})} weeks, {sum(r[2] for r in rows)} of clear bouts, {sum(r[3] for r in rows)} with no other bout within the two minutes, "
              f"{sum(len(L.get(r[0], [])) for r in rows)} listeners at them, {sum(apart(r[0]) for r in rows)} pairs {APART} degrees apart at {sum(apart(r[0]) > 0 for r in rows)}")


if __name__ == "__main__":
    what, folder, *rest = sys.argv[1:]
    seasons = [x for x in rest if not x.startswith("--")]
    if what != "count" and TEST & set(seasons) and "--frozen" not in rest:
        sys.exit("2022 and 2024 are the test. Run them once, after the plan commit and the owner's word, with --frozen.")
    {"score": score, "null": null, "plant": plant, "count": count}[what](folder, seasons)
