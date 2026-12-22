"""Decompose held-out day losses from compare.py. No fitting."""
import csv
import sys
from collections import defaultdict
from pathlib import Path
from statistics import mean, pvariance


def parts(rows, before, after):
    y = [int(r['y']) for r in rows]
    a, b = ([float(r[k]) for r in rows] for k in (before, after))
    ea, eb = ([v - t for v, t in zip(p, y)] for p in (a, b))
    gain = mean(x*x - z*z for x, z in zip(ea, eb))
    offset = mean(ea)**2 - mean(eb)**2
    centered = pvariance(ea) - pvariance(eb)
    spread = pvariance(a) - pvariance(b)
    rate = mean(y)
    alignment = 2 * mean((z-x)*(t-rate) for x, z, t in zip(a, b, y))
    assert abs(gain - offset - centered) < 1e-12
    assert abs(centered - spread - alignment) < 1e-12
    return gain, offset, centered, spread, alignment


groups = defaultdict(list)
with (Path(sys.argv[1]) / 'predictions.csv').open() as f:
    for row in csv.DictReader(f):
        if row['split'] == 'day':
            groups[row['panel'], row['tag']].append(row)
print('panel baseline tag n gain offset centered spread alignment')
for panel, n in [('manual_history', 800), ('auto_history', 693)]:
    days = sorted((t, g) for (p, t), g in groups.items() if p == panel)
    assert len(days) == 6 and sum(len(g) for _, g in days) == n
    for a, b in [('rhythm', 'rhythm_now'), ('context', 'now')]:
        scores = []
        for tag, rows in days:
            assert len({r['code'] for r in rows}) == len(rows)
            scores.append(parts(rows, a, b))
            print(panel, a, tag, len(rows), *scores[-1])
        print(panel, a, 'mean', n, *map(mean, zip(*scores)))
        for key, col in [('centered', 2), ('alignment', 4)]:
            v = [s[col] for s in scores]
            omissions = [(sum(v)-x)/5 for x in v]
            print(key, 'positive dates', sum(x > 0 for x in v),
                  'omit range', min(omissions), max(omissions))
