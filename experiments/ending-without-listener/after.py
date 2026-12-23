"""After the score: what the ending rule can and cannot tell about hunting buzzes. Nothing here was planned.
Most of it answers other agents who read the drafts, see the result page.

Usage: python3 -I experiments/ending-without-listener/after.py INPUTS     (needs NumPy)
"""
import csv
import itertools
import sys
import zipfile
from collections import defaultdict
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.argv.append("none")  # score.py reads its inputs on import and scores nothing without a known name
import buzzes  # noqa: E402
import rule  # noqa: E402
import score  # noqa: E402

D = Path(sys.argv[1])
# columns of score.lay: which pieces qualify, where the version fires
MS, PACE, OWN = (4, 5), (None, 1), (2, 3)


def interval(v, f=np.mean, draws=20000):
    """95% interval of f over dates or whales drawn anew. All draws if there are few."""
    v = np.asarray(v, float)
    pick = itertools.product(range(len(v)), repeat=len(v)) if len(v) <= 6 else np.random.default_rng(2).integers(len(v), size=(draws, len(v)))
    return np.quantile([f(v[list(i)]) for i in pick], [.025, .975])


def everything():
    """Every Dominica buzz of 60 clicks or more: whale, click times, silence after it."""
    ev = {r["event_id"]: r for r in csv.DictReader(open(D / "buzz_events.csv"))}
    t = defaultdict(list)
    for r in csv.DictReader(open(D / "buzz_clicks.csv")):
        t[r["event_id"]].append(float(r["click_time_from_buzz_start_s"]))
    known = [(ev[e]["individual_id"], np.sort(np.array(x)), float(ev[e]["post_buzz_pause_s"])) for e, x in t.items() if ev[e]["post_buzz_pause_s"]]
    return [b for b in known if len(b[1]) >= 60], f"{len(t)} buzzes, {len(t) - len(known)} without a pause given, {sum(len(b[1]) < 60 for b in known)} of the others under 60 clicks"


def by_whale(b):
    out = defaultdict(list)
    for w, t in b:
        out[w].append(np.diff(t))
    return out


def laid(b, backwards=False, least=9):
    out = defaultdict(list)
    for w, t in b:
        t = -t[::-1] if backwards else t
        out[w] += [r for r in score.lay(t, len(t) - 1) if r[0] >= least]
    return out


def rate(pieces, version):
    """Right, counting by the 115 calls, counting on the same pieces, share that cannot be wrong, how often it speaks. One row for each whale with 20 forecasts."""
    base, col = version
    v = []
    for rows in pieces.values():
        a = np.array(rows, float)
        a = a if base is None else a[a[:, base] > 0]
        f = a[a[:, col] > 0]
        if len(f) < 20:
            continue
        n, k = f[:, 0], f[:, col]
        same = {q: np.mean(a[a[:, 0] >= q, 0] <= q + 2) for q in np.unique(k)}  # among this whale's pieces that qualify and reach click q
        v.append((np.mean(n - k <= 2), np.mean([score.COUNT[int(q)] for q in k]), np.mean([same[q] for q in k]), np.mean(n <= 11), len(f) / len(a)))
    return np.array(v)


def skill(v):
    m = v.mean(0)
    return (m[0] - m[1]) / (1 - m[1])


def cell(v):
    if len(v) < 3:
        return f"{v[:, 0].mean():.0%} / {v[:, 1].mean():.0%}"
    lo, hi = interval(v, skill)
    return f"{v[:, 0].mean():.0%} / {v[:, 1].mean():.0%}, {skill(v):.2f} ({lo:.2f} to {hi:.2f})"


every, funnel = everything()
quiet, goes = [(w, t) for w, t, p in every if p >= 1], [(w, t) for w, t, p in every if p < 1]
nor = list(buzzes.norway(D / "ds1.zip", [D / "ds2.zip", D / "ds3.zip"]))
azo = list(buzzes.azores(D / "sw17_196a_data.mat"))
ends, ends_nor, starts_nor = laid(quiet), laid(nor), laid(nor, True)

print("1. Right / counting alone, skill with its 95% interval")
print(f"   {'':50}{'100 ms, fast opening':36}units of the pace")
for name, pieces in (("Dominica", ends), ("   pieces of 12 clicks or more", laid(quiet, least=12)), ("   starts of the same buzzes read backwards", laid(quiet, True)),
                     (f"Dominica, the whale clicks on within 1 s ({len(goes)})", laid(goes)), ("Norway", ends_nor), ("   starts read backwards", starts_nor),
                     ("Azores, one whale", laid(azo)), ("   starts read backwards", laid(azo, True))):
    print(f"   {name:50}{cell(rate(pieces, MS)):36}{cell(rate(pieces, PACE))}")
long_ = [(score.fire(g, .1 / p), len(g) + 1) for g, p in score.CALLS if len(g) >= 11]
fired = [(k, n) for k, n in long_ if k]
r, c = np.mean([n - k <= 2 for k, n in fired]), np.mean([np.mean([m <= k + 2 for _, m in long_ if m >= k]) for k, _ in fired])
print(f"   {'calls of 12 clicks or more':50}{r:.0%} / {c:.0%}, {(r - c) / (1 - c):.2f}")
pooled = lambda p: np.mean([r[0] - r[5] <= 2 for rows in p.values() for r in rows if r[4] and r[5]])
print(f"   Norway, 100 ms, every forecast counted once: right {pooled(ends_nor):.0%}, starts read backwards {pooled(starts_nor):.0%}")
v = rate(ends, MS)
print(f"   Dominica, 100 ms: speaks in {v[:, 4].mean():.0%} of the pieces with a fast opening, right in {v[:, 0].min():.0%} to {v[:, 0].max():.0%} in single whales")
g, lim = [np.diff(t[-score.LONGEST:]).tolist() for _, t in quiet], []
for x in g:
    for n, q in score.TEMPLATES:
        s = x[-(n - 1):]
        k = 1 if s[1] > s[0] else 0
        m = np.median(s[k + 1:k + 7])
        lim.append(1000 * q * (m if s[k] >= q * m else np.median(s[:6])))
print("   Dominica, the limit of the main form in ms, quartiles:", " ".join(f"{x:.0f}" for x in np.quantile(lim, [.25, .5, .75])))

print("2. The rule with its own opening of 30 to 60 ms, Dominica")
a, whole = rate(ends, OWN).mean(0), np.array([r for x in ends.values() for r in x], float)
print(f"   {np.mean(whole[:, 2] > 0):.0%} of the pieces qualify, right {a[0]:.0%}, counting by the 115 calls {a[1]:.0%}, counting on the whale's own pieces that qualify {a[2]:.0%}, {a[3]:.0%} of the forecasts cannot be wrong")


def live(t):
    """Clicks left after the forecast in a whole buzz, or None. Wait for six gaps in a row with a median up to 60 ms and for click nine, then for 100 ms."""
    g, i = np.diff(t), 6
    while i < len(g) and np.median(g[i - 6:i]) > .060:
        i += 1
    k = np.flatnonzero(g[max(i, 7):] >= .1)
    return len(t) - (max(i, 7) + int(k[0]) + 2) if len(k) else None


print("3. Whole buzzes from the first click, nothing cut, Dominica")
for name, b in (("silence follows", quiet), ("the whale clicks on", goes)):
    left = defaultdict(list)
    for w, t in b:
        left[w].append(live(t))
    speaks = np.mean([np.mean([x is not None for x in q]) for q in left.values()])
    right = np.mean([np.mean([x <= 2 for x in q if x is not None]) for q in left.values() if any(x is not None for x in q)])
    print(f"   {name}: fires in {speaks:.0%}, right {right:.0%}, median length {np.median([len(t) for _, t in b]):.0f} clicks, a random click would be right in {np.mean([3 / len(t) for _, t in b]):.0%}")

long_calls, short_calls, ocean = defaultdict(list), [], defaultdict(list)
for day, calls in rule.dominica(D / "S01.csv").items():
    for g in calls:
        if rule.pace(g):
            (long_calls[day] if len(g) >= 15 else short_calls).append(np.array(g))
for day, calls in rule.pacific(D / "S02.csv").items():
    ocean[day] += [np.array(g) for g in calls if rule.pace(g) and len(g) >= 15]
ocean = {day: x for day, x in ocean.items() if x}

print("4. The last nine gaps, ms: median within a date or whale, geometric mean over these")
for name, units in (("calls of 16 clicks or more, Dominica", long_calls), ("buzzes, Dominica, silence follows", by_whale(quiet)), ("buzzes, Dominica, the whale clicks on", by_whale(goes))):
    u = [np.median(np.log([g[-9:] for g in x]), 0) for x in units.values() if len(x) >= 3]
    print(f"   {name:40}", " ".join(f"{1000 * x:4.0f}" for x in np.exp(np.mean(u, 0))))

print("5. Each of the last four gaps longer than the one before. In random order under 1%")
print(f"   {'':46}{'all together':>16}   average over dates (from 1 call on) or whales (from 5 buzzes on), 95% interval")
steady = lambda g: bool(np.all(np.diff(g[-5:]) > 0))
for name, units in (("calls of 16 clicks or more, Dominica", long_calls), ("calls of 16 clicks or more, Pacific", ocean), ("buzzes, Dominica, silence follows", by_whale(quiet)),
                    ("buzzes, Dominica, the whale clicks on", by_whale(goes)), ("buzzes, Norway", by_whale(nor)), ("buzzes, Azores, one whale", by_whale(azo))):
    x = [steady(g) for u in units.values() for g in u]
    v = np.array([np.mean([steady(g) for g in u]) for u in units.values() if len(u) >= (1 if "calls" in name else 5)])
    print(f"   {name:46}{np.mean(x):>8.0%} of {len(x):<6}" + (f"  {v.mean():.0%} ({interval(v)[0]:.0%} to {interval(v)[1]:.0%}), {len(v)} of them from {v.min():.0%} to {v.max():.0%}" if len(v) > 1 else ""))
for name, units in (("Dominica", long_calls), ("Pacific", ocean)):
    print(f"   {name} by date:", ", ".join(f"{day} {sum(map(steady, c))} of {len(c)}" for day, c in sorted(units.items())))
print(f"   calls of 9 to 15 clicks, Dominica: {sum(map(steady, short_calls))} of {len(short_calls)}, and {sum(rule.trigger(g) is None for g in short_calls)} of these have no gap of 100 ms from click nine on")
rng, flat = np.random.default_rng(3), [g for c in long_calls.values() for g in c]
print("   the long Dominica calls with a random error on every gap:", ", ".join(f"{e:.0%} error {np.mean([steady(g * np.exp(rng.normal(0, e, len(g)))) for g in flat for _ in range(100)]):.0%}" for e in (.02, .05, .1, .15, .2)))


def back(gaps, pace):
    """Share of steps to a shorter gap among the gaps after the last one under 1.5 times the pace, and how many such gaps there are."""
    steps, many = [], []
    for g in gaps:
        fast = np.flatnonzero(g < 1.5 * pace(g))
        s = g[fast[-1] + 1:] if len(fast) else g
        steps, many = steps + (np.diff(s) < 0).tolist(), many + [len(s)]
    return f"{np.mean(steps):.0%} of {len(steps)} steps, median {np.median(many):.0f} gaps"


before = lambda g: np.median(g[-24:-12])  # pace of a buzz before it slows down
print("   steps back inside the slowdown: long calls", back(flat, lambda g: rule.pace(g.tolist())), "| buzzes, Dominica", back([np.diff(t) for _, t in quiet], before),
      "| Norway", back([np.diff(t) for _, t in nor], before), "| Azores", back([np.diff(t) for _, t in azo], before))

print("6. Does the slowdown tell that the whale will click on? Dominica, share of pairs of buzzes of one whale in which the one that goes on has the larger value, 50% = no information")


def pick(f):
    a, b, v = by_whale(goes), by_whale(quiet), []
    for w in sorted(a.keys() & b.keys()):
        d = np.array([f(g) for g in a[w]], float)[:, None] - np.array([f(g) for g in b[w]], float)
        v.append(np.mean(d > 0) + np.mean(d == 0) / 2)
    return "%.0f%% (%.0f%% to %.0f%%)" % tuple(100 * x for x in (np.mean(v), *interval(v)))


print("   last gap", pick(lambda g: g[-1]), "| last gap over the median of the five before it", pick(lambda g: g[-1] / np.median(g[-6:-1])), "| last gap over the fifth last", pick(lambda g: g[-1] / g[-5]), "| last four gaps growing", pick(steady))
print("   for comparison the pace before the slowdown, median of the gaps 24 to 13 before the end:", pick(before))

print("7. Counts")
runs = [b - a + 1 for f in ("ds2.zip", "ds3.zip") for z in [zipfile.ZipFile(D / f)] for n in z.namelist() for a, b in buzzes.series(np.unique(buzzes.load(z.read(n))["sfromtot"].ravel()))]
print(f"   Dominica: {funnel}, {len(goes)} go on within 1 s, {len(quiet)} used")
print(f"   Norway: {len(nor)} of {sum(r >= buzzes.SHORTEST for r in runs)} fast series of 60 clicks or more qualify")
print(f"   pace of a Dominica buzz in its middle third, median whale: {1000 * np.median([np.median([np.median(g[len(g) // 3:2 * len(g) // 3]) for g in u]) for u in by_whale(quiet).values()]):.1f} ms")
buzzes.SPLIT = .154  # the limit of the authors of the Azores tag
own = [np.diff(t) for _, t in buzzes.azores(D / "sw17_196a_data.mat")]
print(f"   Azores with a limit of 0.154 s in place of 0.2785 s: {len(own)} buzzes, {sum(map(steady, own))} of them with the last four gaps growing")
