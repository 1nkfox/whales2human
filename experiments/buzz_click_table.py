"""T-300. Screen recorded click times for shared rapid trains and sampled depth."""
from collections import defaultdict
from itertools import combinations
from pathlib import Path
import hashlib
import sys

import numpy as np
import pandas as pd
from scipy.spatial import cKDTree


def read(path):
    with path.open('rb') as f:
        digest = hashlib.file_digest(f, 'sha256').hexdigest()
    assert digest == '266067769bb2265945480ff9ab85028fa4ed2055f4a096410525f5f87a808eb2'
    table = pd.read_csv(path, sep=' ', names=['row', 'sss', 'tag', 'z'], skiprows=1,
                        usecols=['sss', 'tag', 'z'], dtype={'tag': 'category'})
    out = {}
    for key, g in table.groupby('tag', observed=True):
        valid = np.isfinite(g.sss)
        out[key] = (np.unique(g.sss[valid]), np.unique(g.sss[valid & np.isfinite(g.z)]))
    print('rows, tags, distinct times, with depth', len(table), len(out),
          sum(len(t) for t, _ in out.values()), sum(len(z) for _, z in out.values()))
    return out


def intervals(t, gap):
    if not len(t):
        return
    cuts = np.r_[0, np.flatnonzero(np.diff(t) > gap + 1e-9)+1, len(t)]
    yield from zip(cuts[:-1], cuts[1:])


def spans(t):
    parts = [(t[j-1]-t[i], t[i], t[j-1]) for i, j in intervals(t, 3)]
    return max((v[0] for v in parts), default=0.), [(a, b) for length, a, b in parts if length >= 300]


def trains(t, gap):
    return [t[i:j] for i, j in intervals(t, gap) if j-i >= 10]


def match(x, y, k):
    # Keep the two polarities separate. Test all offsets, including implausible ones.
    def windows(series):
        blocks = [np.lib.stride_tricks.sliding_window_view(t, k) for t in series if len(t) >= k]
        if not blocks:
            return None, None
        return np.concatenate(blocks), np.repeat(np.arange(len(blocks)), [len(v) for v in blocks])
    a, ix = windows(x)
    b, iy = windows(y)
    if a is None or b is None:
        return (0, 0)
    tree = cKDTree(np.diff(b, axis=1))
    raw, aligned = set(), set()
    for i in range(0, len(a), 512):
        hits = tree.query_ball_point(np.diff(a[i:i+512], axis=1), .002000001, p=np.inf)
        for j, ids in enumerate(hits, i):
            if ids:
                raw.update((ix[j], u) for u in np.unique(iy[ids]))
                ok = np.ptp(b[ids]-a[j], axis=1) <= .004000001
                aligned.update((ix[j], u) for u in np.unique(iy[np.asarray(ids)[ok]]))
    return len(raw), len(aligned)


def screen(data):
    by_day = defaultdict(list)
    for tag in sorted(data):
        by_day[tag[:-1]].append(tag)
    pairs = [pair for tags in by_day.values() for pair in combinations(tags, 2)]
    print('multi-tag prefixes, pairs', sum(len(v)>1 for v in by_day.values()), len(pairs))
    offsets = {'pm10_222': 960, 'pm10_228': 6600, 'sw03_197': 4644, 'sw03_206': 4423}
    for key, lag in offsets.items():
        a, b = by_day[key]
        x, y = data[a][1], data[b][1]+lag
        start, end = max(x[0], y[0]), min(x[-1], y[-1])
        first, second = [spans(t[(t >= start) & (t <= end)]) for t in (x, y)]
        both = max((min(f, h)-max(e, g) for e, f in first[1] for g, h in second[1]), default=0)
        print('nominal', key, 'span, longest A/B, joint >=300',
              *(round(v, 2) for v in [end-start, first[0], second[0], both if both >= 300 else 0]))
    for gap in [.05, .1, .2]:
        runs = {k: trains(v[0], gap) for k, v in data.items()}
        for k in sorted(set(t for pair in pairs for t in pair)):
            longest, valid = spans(data[k][1])
            print('tag', gap, k, len(data[k][1]), round(longest, 2), len(valid), len(runs[k]))
        for key, lo, hi in [('sw03_197a', 5400, 6300), ('sw03_206c', 4400, 5400)]:
            print('figure', gap, key, sum(t[0] <= hi and t[-1] >= lo for t in runs[key]))
        for a, b in pairs:
            if not runs[a] or not runs[b]:
                continue
            reverse = [-t[::-1] for t in runs[b]]
            print('pair', gap, a, b, len(runs[a]), len(runs[b]),
                  *(match(runs[a], v, k) for k in [10, 20] for v in [runs[b], reverse]), flush=True)


if __name__ == '__main__':
    screen(read(Path(sys.argv[1])))
