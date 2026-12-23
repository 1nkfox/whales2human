"""After the score: what the ending rule can and cannot tell about hunting buzzes. Nothing here was planned.
Most of it answers two checks of the first draft, see the result page.

Usage: python3 -I experiments/ending-without-listener/after.py INPUTS     (needs NumPy)
"""
import csv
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


def everything():
    """Every Dominica buzz of 60 clicks or more: whale, click times, silence after it."""
    ev = {r["event_id"]: r for r in csv.DictReader(open(D / "buzz_events.csv"))}
    t = defaultdict(list)
    for r in csv.DictReader(open(D / "buzz_clicks.csv")):
        t[r["event_id"]].append(float(r["click_time_from_buzz_start_s"]))
    return [(ev[e]["individual_id"], np.sort(np.array(x)), float(ev[e]["post_buzz_pause_s"])) for e, x in t.items() if len(x) >= 60 and ev[e]["post_buzz_pause_s"]]


def laid(b, backwards=False, least=9):
    out = defaultdict(list)
    for w, t in b:
        t = -t[::-1] if backwards else t
        out[w] += [r for r in score.lay(t, len(t) - 1) if r[0] >= least]
    return out


def rate(pieces, version):
    """Right, counting by the lengths of the calls, counting on the same pieces, share that cannot be wrong. Whales equally."""
    base, col = version
    v = []
    for rows in pieces.values():
        a = np.array(rows, float)
        a = a if base is None else a[a[:, base] > 0]
        f = a[a[:, col] > 0]
        if len(f) < 20:
            continue
        n, k = f[:, 0], f[:, col]
        same = {q: np.mean(a[a[:, 0] >= q, 0] <= q + 2) for q in np.unique(k)}
        v.append((np.mean(n - k <= 2), np.mean([score.COUNT[int(q)] for q in k]), np.mean([same[q] for q in k]), np.mean(n <= 11)))
    return np.array(v)


every = everything()
quiet, goes = [(w, t) for w, t, p in every if p >= 1], [(w, t) for w, t, p in every if p < 1]
nor = list(buzzes.norway(D / "ds1.zip", [D / "ds2.zip", D / "ds3.zip"]))
azo = list(buzzes.azores(D / "sw17_196a_data.mat"))

print("1. Right against counting alone")
print(f"   {'':46}{'100 ms, fast opening':>22}{'units of the pace':>20}")
for name, pieces in (("Dominica, silence follows", laid(quiet)), ("   pieces of 12 clicks or more", laid(quiet, least=12)), ("   starts of the same buzzes read backwards", laid(quiet, True)),
                     (f"Dominica, the whale clicks on within 1 s ({len(goes)})", laid(goes)), ("Norway", laid(nor)), ("   starts read backwards", laid(nor, True)),
                     ("Azores, one whale", laid(azo)), ("   starts read backwards", laid(azo, True))):
    a, b = rate(pieces, MS).mean(0), rate(pieces, PACE).mean(0)
    print(f"   {name:46}{a[0]:>12.0%} / {a[1]:.0%}{b[0]:>15.0%} / {b[1]:.0%}")
long_ = [(score.fire(g, .1 / p), len(g) + 1) for g, p in score.CALLS if len(g) >= 11]
fired = [(k, n) for k, n in long_ if k]
count = [np.mean([m <= k + 2 for _, m in long_ if m >= k]) for k, _ in fired]
print(f"   {'calls of 12 clicks or more':46}{np.mean([n - k <= 2 for k, n in fired]):>12.0%} / {np.mean(count):.0%}")
v = rate(laid(quiet, least=12), MS)
rng = np.random.default_rng(2)
s = lambda x: (x[:, 0].mean() - x[:, 1].mean()) / (1 - x[:, 1].mean())
print("   skill off Dominica, 100 ms, pieces of 12 clicks or more: %.2f (%.2f to %.2f)" % (s(v), *np.quantile([s(v[rng.integers(len(v), size=len(v))]) for _ in range(4000)], [.025, .975])))

print("2. The rule with its own opening of 30 to 60 ms, Dominica")
a, whole = rate(laid(quiet), OWN).mean(0), np.array([r for x in laid(quiet).values() for r in x], float)
print(f"   {np.mean(whole[:, 2] > 0):.0%} of the pieces qualify, right {a[0]:.0%}, counting by the lengths of the calls {a[1]:.0%}, counting on the same pieces {a[2]:.0%}, {a[3]:.0%} of the forecasts cannot be wrong")


def live(t):
    """Clicks left after the forecast in a whole buzz, or None. Wait for six gaps with a median up to 60 ms, then for 100 ms."""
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

print("4. The last nine gaps, ms: median in a date or whale, geometric mean over these")
for name, units in (("calls of 16 clicks or more, Dominica", [[np.array(g) for g in c if rule.pace(g) and len(g) >= 15] for c in rule.dominica(D / "S01.csv").values()]),
                    ("buzzes, Dominica, silence follows", None), ("buzzes, Dominica, the whale clicks on", None)):
    if units is None:
        w = defaultdict(list)
        for a, t in quiet if "silence" in name else goes:
            w[a].append(np.diff(t))
        units = w.values()
    u = [np.median(np.log([g[-9:] for g in x]), 0) for x in units if len(x) >= 3]
    print(f"   {name:40}", " ".join(f"{1000 * x:4.0f}" for x in np.exp(np.mean(u, 0))))

print("5. Each of the last four gaps longer than the one before. In random order under 1%")
print(f"   {'':46}{'all together':>16}   dates or whales with 5 or more equally, 95% interval")
steady = lambda g: bool(np.all(np.diff(g[-5:]) > 0))


def by_whale(b):
    out = defaultdict(list)
    for w, t in b:
        out[w].append(np.diff(t))
    return out


long_calls, short_calls, ocean = defaultdict(list), [], defaultdict(list)
for day, c in rule.dominica(D / "S01.csv").items():
    for g in c:
        if rule.pace(g):
            (long_calls[day] if len(g) >= 15 else short_calls).append(np.array(g))
for day, c in rule.pacific(D / "S02.csv").items():
    ocean[day] += [np.array(g) for g in c if rule.pace(g) and len(g) >= 15]
sets = {"calls of 16 clicks or more, Dominica": long_calls, "calls of 16 clicks or more, Pacific": ocean, "buzzes, Dominica, silence follows": by_whale(quiet),
        "buzzes, Dominica, the whale clicks on": by_whale(goes), "buzzes, Norway": by_whale(nor), "buzzes, Azores, one whale": by_whale(azo)}
rng = np.random.default_rng(3)
for name, units in sets.items():
    x = [steady(g) for u in units.values() for g in u]
    v = np.array([np.mean([steady(g) for g in u]) for u in units.values() if len(u) >= (1 if "calls" in name else 5)])
    lo, hi = np.quantile([v[rng.integers(len(v), size=len(v))].mean() for _ in range(4000)], [.025, .975])
    print(f"   {name:46}{np.mean(x):>8.0%} of {len(x):<6}" + (f"  {v.mean():.0%} ({lo:.0%} to {hi:.0%}), {len(v)} of them from {v.min():.0%} to {v.max():.0%}" if len(v) > 1 else ""))
print("   dates count from one call on. Dominica by date:", ", ".join(f"{day} {sum(map(steady, c))} of {len(c)}" for day, c in sorted(long_calls.items())))
print(f"   calls of 9 to 15 clicks, Dominica: {sum(map(steady, short_calls))} of {len(short_calls)}, and {sum(rule.trigger(g) is None for g in short_calls)} of these have no gap of 100 ms from click nine on")
flat = [g for c in long_calls.values() for g in c]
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

print("6. Does the slowdown tell that the whale will click on? Dominica, chance to pick the right one of two buzzes of a whale, 50% = no information")


def pick(f):
    a, b, v = by_whale(goes), by_whale(quiet), []
    for w in a.keys() & b.keys():
        d = np.array([f(g) for g in a[w]], float)[:, None] - np.array([f(g) for g in b[w]], float)
        v.append(np.mean(d > 0) + np.mean(d == 0) / 2)
    v = np.sort(v)
    lo, hi = np.quantile([v[rng.integers(len(v), size=len(v))].mean() for _ in range(4000)], [.025, .975])
    return f"{np.mean(v):.0%} ({lo:.0%} to {hi:.0%})"


print("   last gap", pick(lambda g: g[-1]), "| last gap over the five before it", pick(lambda g: g[-1] / np.median(g[-6:-1])), "| growth over the last four steps", pick(lambda g: g[-1] / g[-5]), "| last four gaps growing", pick(steady))

print("7. Counts")
runs = [b - a + 1 for f in ("ds2.zip", "ds3.zip") for z in [zipfile.ZipFile(D / f)] for n in z.namelist() for a, b in buzzes.series(np.unique(buzzes.load(z.read(n))["sfromtot"].ravel()))]
print(f"   Norway: {len(nor)} of {sum(r >= buzzes.SHORTEST for r in runs)} fast series of 60 clicks or more qualify")
print(f"   pace of a Dominica buzz in its middle third, median whale: {1000 * np.median([np.median([np.median(g[len(g) // 3:2 * len(g) // 3]) for g in u]) for u in by_whale(quiet).values()]):.1f} ms")
r = score.table(score.collect(quiet)[0], 5, lambda a: a[:, 4] > 0)
print(f"   100 ms after a fast opening, Dominica, share right in single whales: {min(x[1] for x in r.values()):.0%} to {max(x[1] for x in r.values()):.0%}")
