"""Check the negative slope learned in T-1955 on separate recording dates."""
import sys
from collections import Counter
from itertools import product
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import rise
from rise import fixed

S = fixed.S
TRAIN = ("14_114b", "15_061b", "15_078a", "15_085a", "15_090a")
A = ("14_106b", "14_119b", "16_133a")
B = ("15_078c", "15_090b", "15_091b", "15_100a")
C = ("16_133b",)
SPLITS = {"A": (TRAIN, A), "B": (("14_114b", "15_061b", "15_085a"), B), "C": (TRAIN, C)}
STOPS = {d: fixed.DAYS.get(d) for d in TRAIN+A+B+C+("15_078b",)}
STOPS.update({"14_106b": 32145, "14_119b": 31590, "15_090b": 32455})


def timing_audit(events, views, tables):
    """Retrospective full-train checks, including the nine previously seen matches."""
    for e in events:
        if e.day in TRAIN:
            continue
        tag = e.day[-4:]
        tags = tables[1] if tag[:3] == "133" else tables[0]
        t = next(t for t, i, _, _ in tags[tag] if i == e.line)
        siblings = [name for name in tags if name[:3] == tag[:3] and name != tag]
        matches = [(j, role) for name in siblings for u, j, _, role in tags[name]
                   if len(t) == len(u) and max(abs(np.diff(t)-np.diff(u))) <= S//500]
        print("copies", e.day, e.line, matches)
    view, d = views[C[0]]
    # Match IDs from the earlier clock audit. Only use IDs after selection.
    for t, i, _, _ in view[1]:
        if i not in (3750, 3751, 3752, 3886, 3887, *range(3889, 3893)):
            continue
        j = t[2]//S
        while j >= 3 and d[j] > 1 and d[j-2]-d[j] >= .2:
            j -= 1
        same = [e.line for e in events if e.day == C[0] and e.start == j+1
                and j+1 <= t[0]//S]
        print("paired", i, "run", j+1 if j+1 <= t[0]//S else None, "forecast", same)


def test_panel(label, train, test, cap, detail):
    if not train or not test:
        print(label, "fit", len(train), "test", len(test), "no score")
        return
    assert {e.day[:-1] for e in train}.isdisjoint(e.day[:-1] for e in test)
    predict, raw, beta, slope = rise.fit(train, cap)
    pred = predict(test)
    y = np.array([e.y for e in test])
    q = np.array([e.x[-1] for e in test])
    swapped = (raw(test)-2*slope*q).clip(0, cap)
    loss = abs(np.column_stack([pred, swapped])-y[:, None])
    days = list(dict.fromkeys(e.day for e in test))
    print(label, "fit", len(train), "slope", round(beta, 6), end=" ")
    rise.summary("score", test, loss)
    if not detail:
        return

    for e, p, rev in zip(test, pred, swapped):
        print("case", label, e.day, e.line, e.start, e.issue/S, round(e.x[-1], 6), e.end,
              *(f"{v:.8f}" for v in (e.y, p[2], p[3], rev)))

    def subset(name, sel):
        return rise.summary(name, [e for e, ok in zip(test, sel) if ok], loss[sel])

    by_day = []
    for day in days:
        sel = np.array([e.day == day for e in test])
        by_day.append(subset(day, sel))
        subset("omit "+day, ~sel)
    subset("faster", q > 0)
    subset("other", q <= 0)
    for reason in ("surface", "slower"):
        subset(reason, np.array([e.end == reason for e in test]))
    daily = np.array(by_day)
    gain = daily[:, 2]-daily[:, 3]
    flips = [np.mean(daily[:, 2]-daily[np.arange(len(days)), cols])
             for cols in product((3, 4), repeat=len(days))]
    print("flips", len(flips), "at least observed", sum(x >= gain.mean()-1e-10 for x in flips),
          "p95", np.percentile(flips, 95))
    if len(days) > 1:
        boot = np.mean(list(product(gain, repeat=len(days))), axis=1)
        print("date interval", np.percentile(boot, [2.5, 97.5]))


def main(s01, folder, s19):
    original, extra = fixed.annotations(s01), fixed.annotations(s19, extra=True)
    views = {v[0]: (v, rise.grid(v)) for v in fixed.inputs({**original, **extra}, folder, STOPS)}
    print("MAE seconds: projection, training median, unordered, signed, swapped")

    def collect(detail=False, **kwargs):
        all_rows = []
        for day, (v, depth) in views.items():
            flow = Counter()
            rows = list(rise.select(v, depth, flow, **kwargs))
            assert sum(flow.values()) == sum(r[3] > 1 for r in v[1])
            if detail:
                print("flow", day, dict(flow), "faster", sum(r.x[-1] > 0 for r in rows))
            all_rows.extend(rows)
        return all_rows

    def compare(data, name, cap=np.inf, detail=False):
        for panel, (fit_days, test_days) in SPLITS.items():
            train = [e for e in data if e.day in fit_days]
            test = [e for e in data if e.day in test_days]
            test_panel(name+panel, train, test, cap, detail)
            if detail:
                largest = Counter(e.day for e in train).most_common(1)[0][0]
                repeat = "15_085a" if panel == "B" else "14_114b"
                for drop in (largest, repeat):
                    test_panel(panel+" drop "+drop, [e for e in train if e.day != drop],
                               test, cap, False)
                if panel == "B":
                    test_panel("B no 091b", train, [e for e in test if e.day != "15_091b"], cap, False)
                    alt = [e for e in data if e.day in B[1:]+("15_078b",)]
                    test_panel("B with 078b", train, alt, cap, False)

    data = collect(detail=True, cap=np.inf)
    compare(data, "", detail=True)
    timing_audit(data, views, (original, extra))
    compare(collect(), "60s ", cap=60)
    compare(collect(cap=np.inf, drop=.4), "strong ")
    for seconds in (-10, -.5, .5):
        other = collect(cap=np.inf, shift=round(seconds*S))
        compare(other, f"offset {seconds} ")
        old, new = [{(e.day, e.line) for e in group if e.day not in TRAIN}
                    for group in (data, other)]
        print("removed", sorted(old-new), "added", sorted(new-old))


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
