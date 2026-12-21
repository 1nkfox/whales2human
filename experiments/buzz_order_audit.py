"""Exploratory challenges after T-613. Keep the primary forecasts fixed."""

import sys
from dataclasses import replace
from pathlib import Path
from runpy import run_path
from types import SimpleNamespace

import numpy as np

study = SimpleNamespace(**run_path(str(Path(__file__).with_name("buzz_order.py"))))
base = study.base


def reuse(group, rows, gain):
    # Link by the positive A minute and require consecutive B targets.
    early = {(r.a, r.b, r.rows[0], r.t): i for i, r in enumerate(rows) if not r.x}
    links = []
    for i, r in enumerate(rows):
        j = early.get((r.a, r.b, r.rows[1], r.t + study.MINUTE))
        if r.x and j is not None:
            links.append((i, j))
    used = np.zeros(len(rows), dtype=bool)
    y = np.array([r.y for r in rows])
    x = np.array([r.x for r in rows])
    first, second = np.array(links, dtype=int).reshape(-1, 2).T
    used[first] = used[second] = True
    assert used.sum() == 2*len(links)
    gap = np.array([not any(r.own[-4:]) for r in rows])
    print("reuse", group, "links, first, second, first-only, second-only", len(links),
          y[first].sum(), y[second].sum(), sum(y[first] > y[second]), sum(y[first] < y[second]),
          "linked and remaining gain", gain[used].mean(), gain[~used].mean())
    for flag in (1, 0):
        k = gap & (x == flag)
        print("gap", group, "01" if flag else "10", y[k].sum(), "/", k.sum())


def sensitivity(tags, train, offset, original):
    scores = []
    for g, names in base.LATE.items():
        b = names[1]
        moved = replace(tags[b], t=tags[b].t + offset*10)
        rows = study.decisions({**tags, b: moved}, g, names)
        keys = {(r.a, r.b, *r.rows) for r in rows}
        common = len(keys & original.setdefault(g, keys))
        p, q = (base.logistic(base.forecast(train, rows, "both", k)) for k in ("y", "x"))
        x, y = (np.array([getattr(d, key) for d in rows]) for key in ("x", "y"))
        step = p*(1-p)*(x-q)
        gain = (y-p)**2 - (y-p-.5*step)**2
        scores.append([gain.mean(), 2*np.mean((y-p)*step), np.mean(step**2)])
        print("clock", offset, g, "same lost new gain", common, len(original[g])-common,
              len(keys)-common, gain.mean())
        if offset == 0:
            reuse(g, rows, gain)
    saved, a, b = np.mean(scores, axis=0)
    print("equal", offset, saved)
    if offset == 0:
        _, slope, curvature = scores[0]  # 241 must improve
        limit = slope/curvature
        w = np.clip(a/(2*b), 0, min(1., limit))
        print("241 break-even", limit, "equal-pair upper bound with 241", a*w-b*w*w)


if __name__ == "__main__":
    tags = base.read(Path(sys.argv[1]), False)
    train = [r for g, names in base.EARLY.items() for r in study.decisions(tags, g, names)]
    original = {}
    for shift in (0, -10, 10):
        sensitivity(tags, train, shift, original)
