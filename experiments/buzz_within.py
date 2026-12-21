"""T-300. Does within-dive timing carry the small 2019 improvement?"""
from pathlib import Path
import sys

import numpy as np
import pandas as pd

from . import buzz_ffi as ffi
from . import buzz_level as level


def compare(out, tracks):
    dives = {}
    for who, (_, d, _, flags, rows, _) in tracks.items():
        groups = np.cumsum(~np.isfinite(d) | (d < 20))
        for i in range(2, len(d)):
            dives[rows[i]] = groups[i], flags[i-2], flags[i-1]
    data = out.copy()
    data[["dive", "first", "second"]] = np.array([dives[r] for r in data.b_row])
    data["down"] = data["last"] > 0

    w = level.weights(data)
    print("original", len(data), data.y.sum(), w @ data.B_only_loss, w @ data.cue_loss)
    keys = ["B", "dive", "down", "first", "second"]
    for cols in [keys[:2], keys[:3], keys]:
        groups = data.groupby(cols)
        p = groups.z.transform("mean")
        movable = (p > 0) & (p < 1)
        expected = np.zeros(len(data))
        for value in (0, 1):
            v = data.base + level.WEIGHT*(value-data.q)
            expected += ((p if value else 1-p)*(np.logaddexp(0, v)-v*data.y)).to_numpy()

        # Directly enumerate every rotation in each group separately.
        actual = 0.
        for _, g in groups:
            odds = g.history/(1-g.history)
            per_shift = []
            for k in range(len(g)):
                r = odds*1.5**(np.roll(g.z, k)-g.q)
                per_shift.append(-w[g.index] @ np.log(np.where(g.y, r/(1+r), 1/(1+r))))
            actual += np.mean(per_shift)
        np.testing.assert_allclose(actual, w @ expected, rtol=0, atol=1e-10)
        print(cols, "movable", movable.sum(), data.y[movable].sum(), "mean", actual)
        for k in data.pair.unique():
            subset = data.pair != k
            print("omit", k, level.weights(data[subset]) @ (expected[subset]-data.cue_loss[subset]))
        level.rotate(data.assign(hour=groups.ngroup()))


if __name__ == "__main__":
    modern, _ = ffi.inputs(*map(Path, sys.argv[1:]))
    for gap, black in [(3, False), (6.1, True)]:
        data = ffi.analyze(*modern, gap, black, 0, False)
        for prior in [False, True]:
            groups = list(ffi.split(data, prior, True))
            compare(pd.concat([level.forecast(t, v) for t, v in groups[:-1]], ignore_index=True), modern[0])
