"""T-244 follow-up. Locating a marked ending on the other tag. See receiver-sample-plan.md."""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import accumulate
from pathlib import Path
from runpy import run_path

import numpy as np

vm = run_path(str(Path(__file__).with_name("vowel_move.py")))
index, same = vm["index"], vm["same"]
METHODS = ("direction", "recent", "median", "full")


def clock(x, y, ca, cb):
    if x < y:
        return vm["clock"](ca, cb)[0]
    off = vm["clock"](cb, ca)[0]
    return None if off is None else -off


def nonwearer(c):
    return c.focal_field == "0.0" and int(c.whale) > 1


def unique(links):
    freq = Counter(c.row for pair in links for c in pair)
    return [(u, v) for u, v in links if freq[u.row] == freq[v.row] == 1]


def earlier(a, ca, cb, full, guard):
    # The B cutoff uses the retrospective full offset, never the target B mark.
    left = [u for u in ca if u.end < a.start-guard]
    right = [v for v in cb if v.end < a.start+full-guard]
    mid = clock(a.tag, cb[0].tag, left, right)
    if mid is None:
        return None, []
    pairs = [(u, v) for u in left for v in right
             if abs(v.start-u.start-mid) <= 1.5 and same(u, v)]
    history = []
    for u, v in unique(pairs):
        if not all(3 <= w.n <= 41 and len(w.gaps) == w.n-1 and min(w.gaps) > 0
                   for w in (u, v)):
            continue
        if (u.valid and nonwearer(v)) or (v.valid and nonwearer(u)):
            # B minus A even when the earlier call is credited to B.
            history.append((u.end, u.row, v.row, u.valid, v.end-u.end))
    return mid, sorted(history)


def rhythm(calls, start):
    prev = max((r for r in calls if r.valid and r.end < start),
               key=lambda r: (r.end, r.row), default=None)
    if prev is None:
        return [30., 0.]
    return [min(30., start-prev.end), sum(prev.gaps)/max(1, len(prev.gaps))]


def clicks(c):
    return list(accumulate(c.gaps, initial=c.start))


def build(root, details):
    cases = vm["build"](root)
    calls, dates = vm["load"](root)
    flags = vm["flags"](calls, dates)
    lookup = {r.row: r for group in calls.values() for r in group}

    @lru_cache(None)
    def sensor(tag):
        return vm["sensors"](root, tag, dates[tag])

    @lru_cache(None)
    def reference(x, y):
        full = clock(x, y, calls[x], calls[y])
        shapes = [(u, v) for u in calls[x] for v in calls[y] if same(u, v)]
        timed = [(u, v) for u, v in shapes if abs(v.start-u.start-full) <= 1.5]
        return (full, {u.row: v for u, v in unique(timed)}, set(u.row for u, v in timed),
                {u.row for u, v in unique(shapes)})

    def one(c):
        x, y = c["pair"]
        a = lookup[c["row"]]
        ca, cb = calls[x], calls[y]
        full, linked, any_link, alone = reference(x, y)
        b = linked.get(a.row)
        if b is None:
            return "ambiguous" if a.row in any_link else "no match"
        if not nonwearer(b):
            return "credit"
        valid = sorted((v for v in cb if v.valid), key=lambda v: v.start)
        if not valid[0].start <= b.end <= valid[-1].end:
            return "span"
        hist = [v for v in cb if v.claimed and b.end-30 <= v.end <= b.end]
        if any((y, v.row) in flags for v in hist):
            return "disputed"
        p, q, fs = sensor(y)
        k, j, h = index(fs, b.end), index(fs, b.start), round(10*fs)
        if j < h or k+h >= len(p) or not all(np.isfinite(z[j-h:k+h+1]).all() for z in (p, q)):
            return "coverage"
        clear = not any(abs(t-s) <= .010 for v in cb if v is not b
                        for t in clicks(v) for s in clicks(b))
        # All depth forecasts use B's own local end. No estimated anchor supplies a feature.
        features = [p[k], p[k]-p[k-h], q[k], abs(q[k]-q[k-round(5*fs)]),
                    *c["x"][4:9], sum(v.valid for v in hist),
                    *rhythm(ca, a.start), *rhythm(cb, b.start)]
        fixed = dict(c, x=features, y=p[k+h]-p[k], before=p[j]-p[j-h], b=b.row,
                     end=b.end, k=k, alone=a.row in alone, clear=clear)
        return fixed, a, b, full

    samples = {3: [], 30: []}
    exclusions = Counter()
    for c in sorted(cases, key=lambda r: (r["date"], r["row"])):
        ref = one(c)
        if isinstance(ref, str):
            exclusions[c["date"], ref] += 1
            if details:
                print("excluded", c["row"], ref)
            continue
        fixed, a, b, full = ref
        exclusions[c["date"], "reference"] += 1
        p, _, fs = sensor(b.tag)
        h = round(10*fs)
        if details:
            print("reference", a.row, b.row, fixed["k"], int(fixed["alone"]), int(fixed["clear"]))
        for guard in samples:
            mid, hist = earlier(a, calls[a.tag], calls[b.tag], full, guard)
            directed = [link for link in hist if link[3]]
            if not directed:
                why = "no clock" if mid is None else "no direction"
                exclusions[c["date"], str(guard)+"s "+why] += 1
                if details:
                    print("abstain", guard, a.row, why)
                continue
            assert all(lookup[v].end < b.start and u != a.row and v != b.row
                       for _, u, v, _, _ in hist)
            last, recent = directed[-1], hist[-1]
            lags = (last[4], recent[4], mid, full)
            time = np.array([a.end+d for d in lags])
            pos = np.array([index(fs, t) for t in time])
            assert min(pos) >= 0 and max(pos)+h < len(p)
            delta = p[pos+h]-p[pos]
            assert np.isfinite(delta).all()
            err = pos-fixed["k"]
            dt = (time-b.end)*1000
            row = dict(fixed, err=err, dt=dt, movement=delta-fixed["y"], switch=not recent[3],
                       credits=np.array([r[3] for r in hist]),
                       hits=np.array([index(fs, a.end+r[4]) == fixed["k"] for r in hist]))
            samples[guard].append(row)
            if details:
                print("timing", guard, a.row, b.row, "previous", *last[1:3], *recent[1:3],
                      "sample", fixed["k"], *err, "ms", *np.round(dt, 5),
                      "depth errors", *np.round(row["movement"], 7))
    for key in sorted(exclusions):
        print("selection", *key, exclusions[key])
    return samples


def groups(rows):
    days = sorted({r["date"] for r in rows})
    return {d: [r for r in rows if r["date"] == d] for d in days}


def timing(label, rows):
    by_day = groups(rows)
    if not rows:
        print(label, "empty")
        return
    hits = []
    for d, sample in by_day.items():
        err = np.array([r["err"] for r in sample])
        hits.append((err == 0).mean(axis=0))
        print(label, d, len(sample), "hits", *(err == 0).sum(axis=0),
              "switch", sum(r["switch"] for r in sample),
              "different sample", sum(err[:, 0] != err[:, 1]))
    rates = np.mean(hits, axis=0)
    print(label, len(rows), "equal date", *np.round(rates, 6), "gain", round(rates[0]-rates[1], 6))
    if label != "main":
        return
    for field in ("dt", "movement"):
        mae = [np.abs([r[field] for r in part]).mean(axis=0) for part in by_day.values()]
        print(field, "equal-date MAE", *np.round(np.mean(mae, axis=0), 7))
    for field in ("err", "dt"):
        values = np.array([r[field] for r in rows])
        print(field, "early", *(values < 0).sum(axis=0), "later", *(values > 0).sum(axis=0))
    for i, day in enumerate(by_day):
        other = [p[0]-p[1] for j, p in enumerate(hits) if i != j]
        if other:
            print("omit", day, round(np.mean(other), 6))
    # A common rotation fraction per day keeps repeated prefixes coupled.
    rng = np.random.default_rng(244596)
    shifts = rng.random((999, len(by_day)))
    null = np.zeros_like(shifts)
    for j, part in enumerate(by_day.values()):
        for r in part:
            credit = r["credits"]
            k = (shifts[:, j]*len(credit)).astype(int)
            ids = np.array([np.flatnonzero(np.roll(credit, i))[-1] for i in np.unique(k)])
            picked = ids[np.searchsorted(np.unique(k), k)]
            null[:, j] += r["hits"][picked]/len(part)
    score = null.mean(axis=1)
    print("rolls beaten tied better", sum(score < rates[0]-1e-12),
          sum(abs(score-rates[0]) <= 1e-12), sum(score > rates[0]+1e-12))


def depth(label, rows, details):
    if len(groups(rows)) < 2:
        print(label, "too few dates for depth")
        return
    y = np.array([r["y"] for r in rows])
    cue = np.array([r["cue"] for r in rows])
    _, _, base, plus, _ = vm["lodo"](rows, y, cue)
    losses = np.column_stack((base, plus, (y-[r["x"][1] for r in rows])**2, y**2))
    daily = []
    for d in groups(rows):
        mask = np.array([r["date"] == d for r in rows])
        daily.append(losses[mask].mean(axis=0))
        print(label, "MSE", d, mask.sum(), *np.round(daily[-1], 7))
        for cat, v in enumerate("ai"):
            part = [r for r in rows if r["date"] == d and r["cue"] == cat]
            if part:
                print(label, d, v, len(part), "before after",
                      *[round(np.mean([r[f] for r in part]), 7) for f in ("before", "y")])
    print(label, "depth equal date", *np.round(np.mean(daily, axis=0), 7))
    if details:
        for r, loss in zip(rows, losses):
            print(label, "depth", r["row"], r["b"], r["y"], *loss)


def spaced(rows):
    keep, last = [], {}
    for r in sorted(rows, key=lambda r: (r["end"], r["row"])):
        b = r["pair"][1]
        if b not in last or r["end"]-last[b] >= 10:
            keep.append(r)
            last[b] = r["end"]
    return keep


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    result = build(args.root, args.details)
    main = result[3]
    print("methods", *METHODS)
    timing("main", main)
    for field in ("switch", "alone", "clear"):
        timing(field, [r for r in main if r[field]])
    timing("spaced", spaced(main))
    timing("guard30", result[30])
    print("depth MSE order history label carry zero")
    depth("main", main, args.details)
    depth("spaced", spaced(main), args.details)
