"""Independent replay of one power cell. Plain loops with lstsq, own draws.

Run: python3 -I experiments/wait-count-power/check_power.py "$D/S01.csv" "$D/S19A.csv" "$D/power.csv"
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import power  # noqa: E402  (only the data pool is reused)

D, N, BETA, REPS, SEED = 12, 20, -0.10, 400, 777


def main(s01, s19, table):
    x, z, y, _ = power.pool(s01, s19)
    x = np.where(np.isnan(x), np.nanmedian(x, axis=0), x)
    b = np.linalg.lstsq(x, y, rcond=None)[0]
    pred = x @ b
    sd = np.sqrt(((y - pred) ** 2).sum() / (len(y) - len(b)))
    rng = np.random.default_rng(SEED)
    passed = 0
    for _ in range(REPS):
        idx = rng.integers(0, len(y), size=D * N)
        X, Z, base = x[idx], z[idx], pred[idx]
        Y = base + BETA * (Z - z.mean()) + rng.normal(size=D * N) * sd
        e0, e1, neg = [], [], 0
        for d in range(D):
            te = np.zeros(D * N, bool)
            te[d * N:(d + 1) * N] = True
            tr = ~te
            b0 = np.linalg.lstsq(X[tr], Y[tr], rcond=None)[0]
            b1 = np.linalg.lstsq(np.column_stack((X[tr], Z[tr])), Y[tr], rcond=None)[0]
            e0.append(((Y[te] - X[te] @ b0) ** 2).mean())
            e1.append(((Y[te] - np.column_stack((X[te], Z[te])) @ b1) ** 2).mean())
            neg += b1[-1] < 0
        gain = 1 - np.mean(e1) / np.mean(e0)
        passed += (gain >= 0.01) and (neg >= 2 * D / 3)
    rate = passed / REPS
    print(f'independent cell D={D} n={N} beta={BETA}: {passed}/{REPS} = {rate:.3f}')
    row = [r for r in csv.DictReader(table.open(encoding='utf-8'))
           if (int(r['dates']), int(r['per_date']), float(r['beta'])) == (D, N, BETA)]
    if row:
        other = float(row[0]['pass'])
        se = (rate * (1 - rate) / REPS + other * (1 - other) / REPS) ** 0.5
        print(f'power.py {other:.3f}, difference {rate - other:+.3f}, 2 SE {2 * se:.3f}, '
              f'within={abs(rate - other) <= 2 * se}')
    else:
        print('no table row to compare')


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:]))
