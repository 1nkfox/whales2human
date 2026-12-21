"""Post hoc T-509 checks on development only. Keep the minute rule fixed."""
import sys
from contextlib import redirect_stdout
from pathlib import Path

import numpy as np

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


def main(root):
    tags = score.inputs(root, score.DEV)
    savings = []
    for phase in range(60):
        with redirect_stdout(None):
            rows = [r for pair in score.DEV for r in score.opportunities(tags, pair, phase)]
        if phase == 0:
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
