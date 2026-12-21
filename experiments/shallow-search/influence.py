"""Post hoc T-509 checks on development and the saved April table."""
import csv
import sys
from collections import Counter
from contextlib import redirect_stdout
from itertools import product
from pathlib import Path

import numpy as np
from scipy.io import loadmat

sys.path.insert(0, str(Path(__file__).parent.resolve()))
import score


def refit(rows):
    with redirect_stdout(None):
        return score.predict(rows)


def delete_crossings(rows):
    w = score.weights(rows, range(len(rows)), False)
    y = np.array([int(r.crossing > 0) for r in rows])
    z = np.array([int(r.median < .5) for r in rows])
    p, q = [(1+w@v)/(2+w.sum(axis=1)) for v in (y, z)]
    gain = (p-y)**2 - (score.update(p, q, z)-y)**2
    keys = [(r.b, r.crossing) for r in rows]
    days = np.array([r.day for r in rows])
    print("B, crossing tick, windows, fast, saving without these windows (fixed, refit)")
    for key in sorted(set(keys)):
        if key[1]:
            omit = np.array([k == key for k in keys])
            fixed = np.mean([gain[(days == d) & ~omit].mean() for d in sorted(set(days))])
            reduced = [r for r, k in zip(rows, keys) if k != key]
            print(*key, omit.sum(), z[omit].sum(), fixed, refit(reduced))


def april_check(table):
    """Rotate flags on the two April recipients. Reuse only saved forecasts."""
    with table.open(encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if int(r["shift_cs"]) == 0]
    fast = np.array([float(r["median_s"]) < .5 for r in rows])
    y = np.array([int(r["crossing_tick"]) > 0 for r in rows])
    p, q = (np.array([float(r[k]) for r in rows]) for k in ("history", "expected_fast"))
    recipients = sorted({r["B"] for r in rows})
    variants = []
    for b in recipients:
        m = np.array([r["B"] == b for r in rows])
        variants.append([sum((score.update(p[m], q[m], np.roll(fast[m], i))-y[m])**2)
                         for i in range(m.sum())])
    losses = np.array([sum(pair) for pair in product(*variants)])/len(rows)
    print("April mean risk, observed rate", p.mean(), y.mean())
    f = score.update(p, q, fast)
    for label, m in (("fast", fast), ("slower", ~fast)):
        print("April", label, m.sum(), "saving", np.mean(((p-y)**2-(f-y)**2)[m]))
    print("April actual", losses[0], "as low or lower", sum(losses <= losses[0]+1e-14),
          "/", len(losses), "always slower", np.mean((score.update(p, q, 0)-y)**2))


def coverage(tags, rows):
    last = {b: np.flatnonzero(tag.p > 30)[-1]/10 for b, tag in tags.items()}
    print("after last >30 m", Counter(r.b for r in rows if r.sec > last[r.b]))
    tail = tags["061c"].p[22560*10:22920*10+1]
    print("061c last >30 m, last click, pressure limits during warnings",
          last["061c"], tags["061c"].t[-1]/score.NS, tail.min(), tail.max())
    keep = [r for r in rows if r.b != "061c"]
    print("without 061c as recipient", len(keep))
    score.predict(keep, verbose=True)
    delete_crossings(keep)
    flat = [r for r in rows if np.ptp(tags[r.b].p[r.sec*10-300:r.sec*10+1]) <= .25]
    print("low depth range by recipient", Counter(r.b for r in flat))
    score.predict([r for r in rows if r not in flat])


def last_ascent(root):
    """Descriptive only. Read beyond the scoring guards, including after release flags."""
    print("last >30 m: tag, second, inside W02 exclusion, rise m/s, pitch SD, heading cycles")
    for name in sorted(score.PINS):
        if not name.startswith("S06/"):
            continue
        k = Path(name).stem[5:9]
        data = loadmat(score.checked(root, name), variable_names=["p", "pitch", "head"],
                       squeeze_me=True)
        p = data["p"]
        end = np.flatnonzero(p > 30)[-1]
        start = end - 3000
        period = slice(start, end+1)
        head = np.unwrap(data["head"][period])
        print(k, end/10, start >= score.STOP.get(k, np.inf)*10,
              round((p[start]-p[end])/300, 3), round(np.degrees(data["pitch"][period]).std(), 3),
              round((head[-1]-head[0])/(2*np.pi), 2))


def main(root):
    last_ascent(root)
    tags = score.inputs(root, score.DEV)
    savings = []
    for phase in range(60):
        with redirect_stdout(None):
            rows = [r for pair in score.DEV for r in score.opportunities(tags, pair, phase)]
        if phase == 0:
            coverage(tags, rows)
            print("all recipients")
            delete_crossings(rows)
            print("origin, windows, distinct departures, saving, spaced windows, spaced saving")
        sub = list(score.spaced(rows))
        crossings = {(r.b, r.crossing) for r in rows if r.crossing}
        savings.append((refit(rows), refit(sub)))
        print(phase, len(rows), len(crossings), savings[-1][0], len(sub), savings[-1][1])
    for series in np.array(savings).T:
        print("min/median/max", np.quantile(series, [0, .5, 1]),
              "positive", sum(series > 0), "at least .005", sum(series >= .005))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
    if len(sys.argv) == 3:
        april_check(Path(sys.argv[2]))
