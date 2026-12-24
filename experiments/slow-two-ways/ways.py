"""Does the average of T-2038 hide a reaction of hunting whales to the first slow click of another whale?

    python3 -I ways.py count DIR 2022 2023 2024          cases of each season, no click of a listener is decoded
    python3 -I ways.py score DIR 2023                    the development season: scores, null check, verdicts, checks
    python3 -I ways.py plant DIR 2023                    what the test can see, effects put into data with no reaction
    python3 -I ways.py score DIR 2022 2024 --frozen      the test, once, after the plan commit and the owner's word

Standard library only, Python 3.9 or later. DIR is experiments/slow-listeners with its
SEASON-bouts.csv, SEASON-listeners.csv and SEASON-recordings.csv, unchanged. The rules are in plan.md.
Version 3 of 2026-12-24. Version 1 is commit 506b1caac, version 2 is 4657723e2."""
import csv
import hashlib
import random
import re
import sys
from datetime import datetime, timezone
from pathlib import Path

BIN = 500          # hundredths of a second in a step, as in the tables
K = 12             # steps in a minute
QUIET = 9000       # hundredths of a second between bout beginnings that count apart, from slow.py
EDGE = 6000        # hundredths of a second from both ends of the recording, from slow.py
ACTIVE = 2         # clicks in a step, from slow.py
APART = 30         # degrees between the two listeners of a pair
LIVE = 3           # active steps before of each whale: a pair that can move apart
CLEAN = 37         # steps before the onset step without a slow click of another bout: the two minutes scored and the minute before them
SHORT = 400        # seconds: recordings below are "short" (about 5 minutes), the others "long" (about 9)
LIMIT = {"A": 0.030, "B": 0.060}   # sizes called small, in the units of each score. Written before the first run of version 3
LEAST = {"A": (300, 12), "B": (40, 10)}   # A: cases, weeks. B: beginnings with a live pair, weeks
VOTE = ("A",)      # B has no vote, for the reasons in plan.md. It is printed with its null scores
CANCEL = 0.04      # the mean change with its sign counts as none inside this, the margin of T-2038
REPS = 4000        # draws of whole weeks
NULLS = 500        # rotations
BIAS = 0.25        # the mean null score may be this share of LIMIT at most
FALSE = 25         # of 500 rotations: one direction of a rule is called at most this often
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
# Every score is a sum of whole numbers over cases, divided by the cases and by this number
PER = {"A": K, "S": K, "F": K, "B": K, "P": K, "H": 1}
KEYS = tuple(PER)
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


def fits(i, seconds):
    """Two whole minutes before step i and one after it lie inside the recording"""
    return i >= 2 * K + 1 and (i + K + 1) * 5 <= seconds


def filled(bouts):
    """Steps with a slow click: from the step of the first click of a bout to the step of its last"""
    return {k for b, e, _ in bouts for k in range(b // BIN, e // BIN + 1)}


def beginnings(R, B, every=False):
    """Recording, onset step, clear bout or not, no other bout in the minute after or not.
    every: also those that only T-2038 counts, with the reason why this plan leaves them out, or None."""
    for name in sorted(B):
        last, rows = None, sorted(B[name])
        for at, (b, e, clear) in enumerate(rows):
            i = b // BIN
            if (last is None or b - last > QUIET) and EDGE <= b <= R[name] * 100 - EDGE:
                others = filled(rows[:at] + rows[at + 1:])
                why = ("too early or too late in the recording" if not fits(i, R[name]) else
                       "a slow click of another bout in the three minutes before" if any(k in others for k in range(i - CLEAN, i)) else None)
                if every:
                    yield name, i, why
                elif why is None:
                    yield name, i, clear, not any(k in others for k in range(i, i + K + 1))
            last = b


def away(a, b):
    """Tenths of a degree between two bearings, the short way round"""
    return abs((a - b + 1800) % 3600 - 1800)


# ------------------------------------------------------------------ three minutes of a recording
def minutes(s, i):
    """Earlier, before, after. Steps i - 13 and i are left out."""
    return s[i - 2 * K - 1:i - K - 1], s[i - K:i], s[i + 1:i + K + 1]


def together(x, y):
    """Twelve times: steps with both active, beyond the number that their own activity gives. A whole number."""
    return K * sum(p and q for p, q in zip(x, y)) - sum(x) * sum(y)


def handover(x, y):
    """Steps k and k + 1 of one minute where only one whale is active in the first and only the other in the second"""
    s = [1 if p and not q else 2 if q and not p else 0 for p, q in zip(x, y)]
    return sum(1 for u, v in zip(s, s[1:]) if u and v and u != v)


def moved(x, y):
    """Rule B plant: the second whale keeps its number of active steps and moves them to the steps where the first is silent, earliest first. If these are too few, to the earliest steps where the first is active."""
    order = [j for j in range(K) if not x[j]] + [j for j in range(K) if x[j]]
    return [j in order[:sum(y)] for j in range(K)]


def around(ls, i, apart=APART, plant=None, share=0.0, rng=None, full=()):
    """The cases of one recording at onset step i: for every score the sum over its cases and their number, and the live pairs.
    plant: "A", "B" or "drop", put into these three minutes only."""
    steps = [s for _, s in ls]
    if plant == "drop":                                                   # some clicks are lost in steps with a slow click
        steps = [[sum(rng.random() >= share for _ in range(c)) if k in full and i - 2 * K - 1 <= k <= i + K else c for k, c in enumerate(s)] for s in steps]
    on = [[c >= ACTIVE for c in s] for s in steps]
    out = {k: [0, 0] for k in KEYS}
    out["live"] = 0

    def add(key, value):
        out[key][0] += value
        out[key][1] += 1

    for s, o in zip(steps, on):
        e, a, b = map(sum, minutes(o, i))
        if plant == "A":
            r = rng.random()
            b = b if r >= share else 0 if r < share / 2 else K
        add("A", abs(b - a) - abs(a - e))
        add("S", b - a)
        if sum(s) - sum(s[i + 1:i + K + 1]) >= 30:                        # enough clicks to be a listener without the minute after
            add("F", abs(b - a) - abs(a - e))
    for u in range(len(ls)):
        for v in range(u + 1, len(ls)):
            if away(ls[u][0], ls[v][0]) < apart * 10:
                continue
            (xe, xa, xb), (ye, ya, yb) = minutes(on[u], i), minutes(on[v], i)
            live = min(sum(xa), sum(ya)) >= LIVE
            out["live"] += live
            if plant == "B" and live and rng.random() < share:
                yb = moved(xb, yb)
            add("B", together(xb, yb) - together(xa, ya))
            add("P", together(xa, ya) - together(xe, ye))
            add("H", handover(xb, yb) - handover(xa, ya))
    return out


def prepare(R, L):
    """around() for every recording and every step that fits, so that a rotation only has to look up"""
    return {name: {i: around(ls, i) for i in range(2 * K + 1, R[name] // 5 + 1) if fits(i, R[name])} for name, ls in L.items()}


EMPTY = dict({k: [0, 0] for k in KEYS}, live=0)


def measure(R, S, B, L, T=None, apart=APART, plant=None, share=0.0, rng=None):
    """One row for each beginning. With T and no plant the rows are looked up."""
    rows = []
    for name, i, clear, alone in beginnings(R, B):
        if name not in L:
            got = EMPTY
        elif T is not None and plant is None and apart == APART:
            got = T[name][i]
        else:
            got = around(L[name], i, apart, plant, share, rng, filled(B[name]))
        rows.append(dict(got, week=week(name), season=S[name], clear=clear, alone=alone))
    return rows


# ------------------------------------------------------------------ scores, intervals and verdicts
DRAWS = {}


def point(rows, key):
    n = sum(r[key][1] for r in rows)
    return sum(r[key][0] for r in rows) / n / PER[key] if n else None


def interval(rows, key):
    """Score: the sum over all cases, divided by their number. 95% interval from whole weeks. Cases, beginnings with a case, weeks,
    lowest and highest score when one week is left out, share of the largest week, weeks by weight.
    Sums are whole numbers and every score is one division of them, as in point(), so that equal scores are equal to the last digit."""
    x = [(r["week"], r[key]) for r in rows if r[key][1]]
    if not x:
        return None
    weeks = sorted({w for w, _ in x})
    tot = [[sum(v[0] for u, v in x if u == w), sum(v[1] for u, v in x if u == w)] for w in weeks]
    n, per = len(weeks), PER[key]
    if n not in DRAWS:
        rng = random.Random(0)
        DRAWS[n] = [[rng.randrange(n) for _ in range(n)] for _ in range(REPS)]
    low, high = middle([sum(tot[k][0] for k in pick) / sum(tot[k][1] for k in pick) / per for pick in DRAWS[n]])
    s, m = sum(t[0] for t in tot), sum(t[1] for t in tot)
    out = [(s - t[0]) / (m - t[1]) / per for t in tot if m > t[1]] or [s / m / per]
    return dict(score=s / m / per, low=low, high=high, cases=m, beginnings=len(x), weeks=n,
                least=min(out), most=max(out), largest=max(t[1] for t in tot) / m, weight=m * m / sum(t[1] ** 2 for t in tot))


def verdict(rule, rows, null):
    """(direction, small), or (None, reason) when no verdict can be given. null: the scores of the rotations of the same tables.
    A direction needs three things: the week interval leaves out 0, no single week carries the sign, and the score lies outside 95% of the null scores.
    Small needs the week interval, every score with one week left out and the score minus 95% of the null scores inside the limit, and a null mean near 0."""
    r = interval(rows, rule)
    cases = r and (r["cases"] if rule == "A" else sum(x["live"] > 0 for x in rows))
    if r is None or cases < LEAST[rule][0] or r["weeks"] < LEAST[rule][1]:
        return None, "too few cases"
    if len(null) != NULLS:
        return None, "a rotation without a score"
    lim, (bottom, top) = LIMIT[rule], middle(null)
    up = r["low"] > 0 and r["least"] > 0 and r["score"] > top
    down = r["high"] < 0 and r["most"] < 0 and r["score"] < bottom
    small = (-lim < min(r["low"], r["least"], r["score"] - top) and max(r["high"], r["most"], r["score"] - bottom) < lim
             and abs(mean(null)) <= BIAS * lim)
    return (1 if up else -1 if down else 0), small


WORDS = {"A": {1: "MORE CHANGE THAN IN THE MINUTE BEFORE", -1: "LESS CHANGE THAN IN THE MINUTE BEFORE", 0: "NO HIDDEN CHANGE OF {} OR MORE"},
         "B": {1: "MORE AT ONCE THAN BEFORE", -1: "LESS AT ONCE THAN BEFORE", 0: "NOT REARRANGED BY {} STEPS OR MORE"}}


def words(rule, v):
    if v[0] is None:
        return f"no verdict, {v[1]}"
    if v[0]:
        return WORDS[rule][v[0]] + (f", and small: within {LIMIT[rule]}" if v[1] else "")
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
    group = lambda n: (S[n], R[n] < SHORT)
    for g in sorted({group(n) for n in B}):
        names = sorted(n for n in B if group(n) == g)
        if len(names) > 1:
            k = rng.randrange(1, len(names))
            for j, n in enumerate(names):
                out[n] = B[names[(j + k) % len(names)]]
    return out


def nulls(R, S, B, L, T, seeds):
    """Scores of rotations. A rotation without a case of a rule gives no score for it."""
    out = {k: [] for k in KEYS}
    for seed in seeds:
        rows = measure(R, S, rotated(R, S, B, seed), L, T)
        for k in out:
            if point(rows, k) is not None:
                out[k].append(point(rows, k))
    return out


def trials(R, S, B, L, T, seeds, ref, plant=None, share=0.0):
    """Scores and verdicts of rotations, read against the null scores ref of other rotations"""
    out = []
    for seed in seeds:
        rows = measure(R, S, rotated(R, S, B, seed), L, T, plant=plant if plant != "AB" else "A", share=share, rng=random.Random(10000 + seed))
        a = point(rows, "A"), verdict("A", rows, ref["A"])
        if plant == "AB":
            rows = measure(R, S, rotated(R, S, B, seed), L, T, plant="B", share=share, rng=random.Random(10000 + seed))
        out.append(dict(A=a[0], vA=a[1], B=point(rows, "B"), vB=verdict("B", rows, ref["B"])))
        print(f"\r  trial {len(out)} of {len(seeds)}     ", end="", file=sys.stderr)
    print("\r" + " " * 40 + "\r", end="", file=sys.stderr)
    return out


def tally(t, rule):
    """Every pair of direction and size, counted"""
    v = [x["v" + rule] for x in t]
    f = lambda d, s: sum(1 for x in v if x[0] == d and bool(x[1]) == s)
    return (f"above {f(1, False)}, above and small {f(1, True)}, below {f(-1, False)}, below and small {f(-1, True)}, "
            f"small {f(0, True)}, open {f(0, False)}, no verdict {sum(1 for x in v if x[0] is None)}")


def check(R, S, B, L, T, ref):
    """The null check: the rotations of seeds 0 to 499, read against those of seeds 500 to 999. May a rule be read?"""
    t = trials(R, S, B, L, T, range(NULLS), nulls(R, S, B, L, T, range(NULLS, 2 * NULLS)))
    print(f"Null check: {NULLS} rotations of the bouts among recordings of the same season and length, read against {NULLS} other rotations")
    ok = {}
    for rule in "AB":
        v = [x["v" + rule][0] for x in t]
        whole = len(ref[rule]) == NULLS
        bias = whole and abs(mean(ref[rule])) <= BIAS * LIMIT[rule]
        ok[rule] = bool(bias) and max(v.count(1), v.count(-1)) <= FALSE
        if whole:
            print(f"  {rule}. null scores: mean {mean(ref[rule]):+.4f}, 95% of them from {middle(ref[rule])[0]:+.4f} to {middle(ref[rule])[1]:+.4f}. "
                  f"Bias limit {BIAS * LIMIT[rule]:.4f}: {'holds' if bias else 'FAILS'}")
        else:
            print(f"  {rule}. only {len(ref[rule])} of {NULLS} rotations have a score: FAILS")
        print(f"     verdicts: {tally(t, rule)}. Limit {FALSE} for a direction: {'holds' if max(v.count(1), v.count(-1)) <= FALSE else 'FAILS'}")
    return ok


def plant(folder, seasons):
    R, S, B, L = read(folder, seasons)
    T = prepare(R, L)
    ref = nulls(R, S, B, L, T, range(NULLS, 2 * NULLS))
    print(f"{'+'.join(seasons)}: an effect put into data with no reaction, 100 rotations each, read against {NULLS} other rotations")
    for share in (0.05, 0.1, 0.2, 0.25, 0.3, 0.5):
        t = trials(R, S, B, L, T, range(100), ref, "AB", share)
        print(f"  in {share:.0%}: A {mean([x['A'] for x in t]):+.4f}, verdicts: {tally(t, 'A')}")
        print(f"          B {mean([x['B'] for x in t]):+.4f}, verdicts: {tally(t, 'B')}")
    print(f"{DROP:.0%} of the clicks removed in steps with a slow click, the same 100 rotations with and without")
    t, d = trials(R, S, B, L, T, range(100), ref), trials(R, S, B, L, T, range(100), ref, "drop", DROP)
    for rule in "AB":
        print(f"  {rule}: {mean([x[rule] for x in t]):+.4f} without, {mean([x[rule] for x in d]):+.4f} with, mean difference {mean([y[rule] - x[rule] for x, y in zip(t, d)]):+.4f}")
        print(f"     verdicts without: {tally(t, rule)}")
        print(f"     verdicts with:    {tally(d, rule)}")


# ------------------------------------------------------------------ the score
def score(folder, seasons):
    R, S, B, L = read(folder, seasons)
    T = prepare(R, L)
    rows = measure(R, S, B, L, T)
    ref = nulls(R, S, B, L, T, range(NULLS))
    every = list(beginnings(R, B, every=True))
    print(f"{'+'.join(seasons)}: {len(every)} beginnings of T-2038, {sum(w is not None and w.startswith('too') for _, _, w in every)} too early or too late in the recording, "
          f"{sum(w is not None and w.startswith('a slow') for _, _, w in every)} with a slow click of another bout in the three minutes before")
    print(f"  {len(rows)} beginnings in {len({r['week'] for r in rows})} weeks, {sum(r['A'][1] for r in rows)} listeners at them, "
          f"{sum(r['B'][1] for r in rows)} pairs at {sum(r['B'][1] > 0 for r in rows)}, {sum(r['live'] for r in rows)} live pairs at {sum(r['live'] > 0 for r in rows)}")
    ok = check(R, S, B, L, T, ref)
    for rule, name, unit in (("A", "A. change after the onset minus change before it", "of the minute"), ("B", "B, without a vote. Both at once, after minus before", "steps of 12")):
        r = interval(rows, rule)
        show(name, r, unit)
        if r:
            print(f"     one week left out: from {r['least']:+.4f} to {r['most']:+.4f}. Largest week {r['largest']:.0%} of the cases, {r['weight']:.1f} weeks by weight")
        v = verdict(rule, rows, ref[rule])
        if rule not in VOTE:
            print(f"    -> no vote, as the plan says. Its null check here {'holds' if ok[rule] else 'fails'}, and with a vote it would read: {words(rule, v)}")
        else:
            print("    ->", words(rule, v) if ok[rule] else f"NO VERDICT, the null check fails. Without it: {words(rule, v)}")
        if rule == "A":
            s = interval(rows, "S")
            show("   change with its sign, after minus before", s, "of the minute")
            if s:
                print(f"     {'inside' if -CANCEL < s['low'] and s['high'] < CANCEL else 'NOT inside'} {CANCEL}: "
                      f"{'the changes cancel' if -CANCEL < s['low'] and s['high'] < CANCEL else 'the changes do not cancel'}")
    print("Weeks: first day, cases and score for A, for B")
    for w in sorted({r["week"] for r in rows}):
        a, b = ((sum(r[k][0] for r in rows if r["week"] == w), sum(r[k][1] for r in rows if r["week"] == w)) for k in "AB")
        print(f"  {first_day(w)}  " + "  ".join(f"{v[1]:3d} {v[0] / v[1] / K:+.3f}" if v[1] else "  0       " for v in (a, b)))
    print("Without a vote")
    for key, name in (("P", "B one minute earlier: before minus the minute earlier"), ("H", "handovers, after minus before"), ("F", "A, listeners with 30 clicks outside the minute after")):
        show(name, interval(rows, key))
        if key != "F":
            print(f"     null scores: mean {mean(ref[key]):+.4f}, 95% of them from {middle(ref[key])[0]:+.4f} to {middle(ref[key])[1]:+.4f}")
    for y in seasons if len(seasons) > 1 else []:
        show(f"{y} alone: A", interval([r for r in rows if r["season"] == y], "A"))
        show(f"{y} alone: B", interval([r for r in rows if r["season"] == y], "B"))
    show("pairs 60 degrees apart or more: B", interval(measure(R, S, B, L, apart=60), "B"))
    for key, name in (("clear", "clear bouts only"), ("alone", "no other bout in the minute after either")):
        show(f"{name}: A", interval([r for r in rows if r[key]], "A"))
        show(f"{name}: B", interval([r for r in rows if r[key]], "B"))
    print("For a recount, in full")
    for key in KEYS:
        r = interval(rows, key)
        print(f"  {key} {r['cases']} cases, score {r['score']!r}, interval {r['low']!r} {r['high']!r}, one week left out {r['least']!r} {r['most']!r}" if r else f"  {key} no cases")
    for rule in "AB":
        print(f"  {rule} null scores: {len(ref[rule])}, mean {mean(ref[rule])!r}, 13th {middle(ref[rule])[0]!r}, 488th {middle(ref[rule])[1]!r}, seeds 0 to 4 " + " ".join(f"{v:+.6f}" for v in ref[rule][:5]))


def count(folder, seasons):
    """What a season holds, from the bouts, the lengths and the bearings. No click of a listener is decoded."""
    for y in seasons:
        R, S, B, L = read(folder, [y], clicks=False)
        rows = list(beginnings(R, B))
        apart = lambda n: sum(1 for u in range(len(L.get(n, []))) for v in range(u + 1, len(L[n])) if away(L[n][u][0], L[n][v][0]) >= APART * 10)
        print(f"  {y}: {sum(1 for _ in beginnings(R, B, every=True))} beginnings of T-2038, {len(rows)} of this plan in {len({week(r[0]) for r in rows})} weeks, {sum(r[2] for r in rows)} of clear bouts, "
              f"{sum(len(L.get(r[0], [])) for r in rows)} listeners at them, {sum(apart(r[0]) for r in rows)} pairs {APART} degrees apart at {sum(apart(r[0]) > 0 for r in rows)}")


if __name__ == "__main__":
    what, folder, *rest = sys.argv[1:]
    seasons = [x for x in rest if not x.startswith("--")]
    if what != "count" and TEST & set(seasons) and "--frozen" not in rest:
        sys.exit("2022 and 2024 are the test. Run them once, after the plan commit and the owner's word, with --frozen.")
    {"score": score, "plant": plant, "count": count}[what](folder, seasons)
