"""Checks chosen after the score of companion_stop.py. They decide nothing.

checks.py clall.txt [own | power | moved | events | settings | twice]   without a part, all of them
"""
import contextlib
import io
import sys
from itertools import combinations, permutations
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
import companion_stop as cs  # noqa: E402

MEASURED = [d for d in cs.DEPTH | cs.SHARED_CLICKS if d != "sw15_090"]
SETS = {"measured clocks": MEASURED, "dates D3 did not score": cs.OUTSIDE, "both sets": MEASURED + list(cs.NOMINAL)}
TRUE = {n: np.zeros((1, n)) for n in (2, 3)}


def build(clicks):
    with contextlib.redirect_stdout(io.StringIO()):
        pool, bias = cs.reference(clicks)
    groups = {d: [cs.Group(d, i, g, clicks) for i, g in enumerate(gs)]
              for d, gs in (cs.DEPTH | cs.SHARED_CLICKS | cs.NOMINAL).items()}
    return pool, bias, groups, {d: [g.tables(pool, bias) for g in gs] for d, gs in groups.items()}


def find(g, tables, shift, event="end", near=0, far=np.inf, ends=None):
    """Per ordered pair: listener, its dive and age column at the companion's events, their times, which are cases.

    near, far: seconds between the first clicks of the two dives."""
    for i, j in permutations(range(len(g.tags)), 2):
        w, p, end = g.whale[i], g.whale[j], (ends or g.ends)[j]
        move = (g.offset[j] - g.offset[i] + shift[:, j] - shift[:, i])[:, None]
        use = g.useful[j] & (p.seen_start | (event == "end" and near == 0 and far == np.inf))
        when = {"end": end, "start": p.start, "middle": (p.start + end) / 2}[event][use] + move
        dive = np.searchsorted(w.start, when, "right") - 1
        age = np.floor(when - w.start[dive]).astype(int)
        column = np.clip(age - cs.AGE[0], 0, len(cs.AGE) - 1)
        gap = np.abs(w.start[dive] - p.start[use] - move)
        ok = (dive >= 0) & (age == column + cs.AGE[0]) & (gap >= near) & (gap < far)
        yield i, dive, column, when, ok & ~np.isnan(tables[i][dive, column])


def same_minute(groups, tables, rng, n, shift=TRUE, ends=None, **how):
    """Mean over a date's cases of the dive's value minus that of the whale's other dives alive at that age, the same
    for a dive drawn at random among all of them, and the number of cases that have another dive."""
    dives = {}
    for k, (g, t) in enumerate(zip(groups, tables)):
        for i, dive, column, _, ok in find(g, t, shift[len(g.tags)], ends=ends and ends[k], **how):
            for d, c in zip(dive[ok], column[ok]):
                dives.setdefault((k, i, d), []).append(c)
    real, drawn, cases = 0, np.zeros(n), 0
    for (k, i, d), c in dives.items():
        values = tables[k][i][:, c].sum(1)
        alive = (~np.isnan(values)).sum()
        if alive > 1:
            gap = (alive * values - np.nansum(values)) / (alive - 1)
            real, drawn, cases = real + gap[d], drawn + rng.choice(gap[~np.isnan(gap)], n), cases + len(c)
    return (real / cases, drawn / cases, cases) if cases else None


def compare(rows):
    s, s0 = np.mean([r[0] for r in rows]), np.mean([r[1] for r in rows], 0)
    return s, s0.mean(), (1 + (s0 <= s).sum()) / (1 + len(s0))


def own(groups, tables):
    print("same whale, same minute: the dive with the stop against its other dives still going, if it has one")
    rng = np.random.default_rng(6)
    length = {d: [[np.where(np.isnan(x), x, (w.end - w.start)[:, None] / 60) for w, x in zip(g.whale, t)]
                  for g, t in zip(gs, tables[d])] for d, gs in groups.items()}
    for value, source in (("minutes against the forecast", tables), ("minutes of dive", length)):
        print(" ", value)
        for name, dates in SETS.items():
            for label, how in (("all", {}), ("dives begun 15+ min apart", {"near": 900}),
                               ("dives begun under 15 apart", {"far": 900})):
                rows = [r for d in dates if (r := same_minute(groups[d], source[d], rng, 9999, **how))]
                s, _, p = compare(rows)
                print(f"    {name:23s} {label:26s} {len(rows)} dates {sum(r[2] for r in rows):2d} cases  "
                      f"effect {s:+.2f}  p {p:.3f}")
    print("listeners that end within 130 s, against the lengths of their other dives (three or more still going)")
    for name, dates in SETS.items():
        seen = expected = cases = 0
        for g, t in ((g, t) for d in dates for g, t in zip(groups[d], tables[d])):
            for i, dive, column, _, ok in find(g, t, TRUE[len(g.tags)]):
                length = np.where(g.whale[i].whole, g.whale[i].end - g.whale[i].start, 0)
                for d, a in zip(dive[ok], column[ok] + cs.AGE[0]):
                    going, soon = length > a + 10, (length > a + 10) & (length <= a + 130)
                    if going.sum() > 3:
                        cases, seen = cases + 1, seen + soon[d]
                        expected += (soon.sum() - soon[d]) / (going.sum() - 1)
        print(f"  {name:23s} {seen} of {cases}, expected {expected:.1f}")


def power(pool, bias, groups, tables):
    print("same whale, same minute: how often a planted effect is found on the measured clocks (moved clocks only)")
    rng = np.random.default_rng(9)
    for share in (0, .1, .2, .3):
        found = []
        for _ in range(200):
            rows = []
            for d in MEASURED:
                cases = 0
                while cases < cs.LEAST:
                    base = [cs.shifts(len(g.tags), 1, rng) for g in groups[d]]
                    hits = [list(find(g, t, b)) for g, t, b in zip(groups[d], tables[d], base)]
                    cases = sum(ok.sum() for h in hits for *_, ok in h)
                ends = [[e.copy() for e in g.ends] for g in groups[d]]
                for new, h in zip(ends, hits):
                    for i, dive, _, when, ok in h:
                        for k, w in zip(dive[ok], when[ok]):
                            if rng.random() < share:
                                new[i][k] = min(new[i][k], w + rng.uniform(15, 120))
                planted = [g.tables(pool, bias, ends=e) for g, e in zip(groups[d], ends)]
                parts = [same_minute([g], [t], rng, 199, {len(g.tags): b}, [e])
                         for g, t, b, e in zip(groups[d], planted, base, ends)]
                parts = [r for r in parts if r]
                if parts:
                    n = sum(r[2] for r in parts)
                    rows.append((sum(r[0] * r[2] for r in parts) / n, sum(r[1] * r[2] for r in parts) / n))
            found.append(compare(rows)[2] <= .05)
        print(f"  {share:.0%} of listeners follow: found in {np.mean(found):.0%}")


def enough(m, k):
    return m >= cs.LEAST


def moved(name, dates, groups, tables, keep=enough, change=lambda x: x, weigh=False, n=1999, **how):
    """As the score of companion_stop.py, with one thing changed."""
    rng, rows, size = np.random.default_rng(5), [], []
    for d in dates:
        def values(n):
            shift = [cs.shifts(len(g.tags), n, rng) if n else TRUE[len(g.tags)] for g in groups[d]]
            return change(np.concatenate([np.where(ok, t[i][dive, c], np.nan)
                                          for g, t, s in zip(groups[d], tables[d], shift)
                                          for i, dive, c, _, ok in find(g, t, s, **how)], 1))
        real, chance = values(0), np.zeros(0)
        k = (~np.isnan(real)).sum()
        if k < cs.LEAST:
            continue
        while len(chance) < n:
            v = values(n)
            m = (~np.isnan(v)).sum(1)
            fits = keep(m, k) & (m > 0)
            chance = np.r_[chance, np.nansum(v[fits], 1) / m[fits]]
        rows.append((np.nanmean(real), chance[:n]))
        size.append(k)
    if weigh:
        rows = [(s * k * len(size) / sum(size), s0 * k * len(size) / sum(size)) for (s, s0), k in zip(rows, size)]
    s, other, p = compare(rows)
    print(f"  {name:62s} {len(rows)} dates {sum(size):2d} cases  true {s:+.2f}  moved {other:+.2f}  "
          f"effect {s - other:+.2f}  p {p:.3f}")


def clocks(groups, tables):
    print("moved clocks, one thing changed")
    for name in ("measured clocks", "both sets"):
        for label, how in (("as scored", {}), ("moved clocks with one or two cases count", {"keep": lambda m, k: m > 0}),
                           ("moved clocks within one of the true number", {"keep": lambda m, k: abs(m - k) <= 1}),
                           ("every case weighs the same", {"weigh": True}),
                           ("minutes capped at 5 either way", {"change": lambda x: np.clip(x, -5, 5)}),
                           ("-1 for sooner than forecast, else 0", {"change": lambda x: np.where(x < 0, -1, 0 * x)})):
            moved(f"{name}, {label}", SETS[name], groups, tables, **how)
        known = {d: [[np.where((~np.isnan(x)).sum(0) > 1, x, np.nan) for x in t] for t in ts] for d, ts in tables.items()}
        moved(f"{name}, listeners with another dive at that minute", SETS[name], groups, known)

    print("how far into its dive the listener is at the stop, in minutes (p for earlier)")
    age = {d: [[np.where(np.isnan(x), x, cs.AGE / 60) for x in t] for t in ts] for d, ts in tables.items()}
    for name in SETS:
        moved(name, SETS[name], groups, age)


def events(groups, tables):
    print("another moment of the companion's dive in place of its stop")
    for name in ("measured clocks", "both sets"):
        for event in ("start", "middle"):
            moved(f"{name}, the {event} of its dive", SETS[name], groups, tables, event=event)


def settings(clicks):
    print("other settings")
    usual = {k: getattr(cs, k) for k in ("forecast", "AGE", "SILENCE", "DEPTH")}

    def weight(k):
        def forecast(length, alive, pool):
            total = alive * length[:, None]
            return (k * pool + np.cumsum(total, 0) - total) / (k + np.cumsum(alive, 0) - alive)
        return forecast

    def gulf(late):
        return {"sw02_254": [{k: v + late * (k != "sw02_254a") for k, v in cs.DEPTH["sw02_254"][0].items()}]}

    for label, change in (("the average dive counts half", {"forecast": weight(.5)}),
                          ("the average dive counts three times", {"forecast": weight(3)}),
                          ("a silence is 5 min", {"SILENCE": 300}), ("a silence is 12 min", {"SILENCE": 720}),
                          ("listener at least 10 min into its dive", {"AGE": np.arange(600, 3601)}),
                          ("2002 clocks of b and c a minute earlier", {"DEPTH": gulf(-60)}),
                          ("2002 clocks of b and c a minute later", {"DEPTH": gulf(60)})):
        for k, v in (usual | change).items():
            setattr(cs, k, v)
        _, _, groups, tables = build(clicks)
        for name in ("measured clocks", "both sets"):
            moved(f"{name}, {label}", SETS[name], groups, tables)
    for k, v in usual.items():
        setattr(cs, k, v)


def twice(clicks):
    print("runs of four gaps that both tags list to 2 ms: most at one offset (1 s wide), within 90 s of the clock used")
    for date, groups in ({"sw14_119": cs.SHARED_CLICKS["sw14_119"]} | cs.DEPTH | cs.NOMINAL).items():
        for (a, x), (b, y) in combinations(groups[0].items(), 2):
            x, y = clicks[a][0] + x, clicks[b][0] + y
            runs = [cKDTree(np.lib.stride_tricks.sliding_window_view(np.diff(v), 4)) for v in (x, y)]
            pairs = runs[0].query_ball_tree(runs[1], .002, p=np.inf)
            lag = np.sort(np.concatenate([x[i] - y[h] for i, h in enumerate(pairs) if h]))
            lag = lag[np.abs(lag) < 90]
            print(f"  {a} and {b[-1]}: {(np.searchsorted(lag, lag + 1, 'right') - np.arange(len(lag))).max()}")


def main():
    clicks, chosen = cs.read(sys.argv[1]), sys.argv[2:]
    ready = build(clicks)
    for name, f, given in (("own", own, ready[2:]), ("power", power, ready), ("moved", clocks, ready[2:]),
                           ("events", events, ready[2:]), ("settings", settings, (clicks,)), ("twice", twice, (clicks,))):
        if not chosen or name in chosen:
            f(*given)


if __name__ == "__main__":
    main()
