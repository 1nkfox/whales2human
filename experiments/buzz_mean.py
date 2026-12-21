"""T-300. Can minute means establish an advance followed by a retreat?"""
import argparse
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
import pandas as pd
import pyreadr

from . import buzz_grid as grid
from . import buzz_level as level


def witness(advance, net):
    return int(advance >= 3 and advance-net >= 10)


def compare(gulf, dominica, log):
    """Read each pressure window once. The three forecasts used the same labels."""
    _, tracks, _ = grid.inputs(gulf, dominica)
    series = {k: (p, fs, start) for day, k, p, fs, start, _, _ in tracks}
    counts = defaultdict(Counter)
    checked = set()
    for line in log:
        if not line.startswith('case '):
            continue
        _, n, day, k, sec, turn, strict, _, z, *_ = line.split()
        if int(n) % 3 != 1 or int(z) == 2:
            continue
        t = int(sec)
        assert (k, t) not in checked
        checked.add((k, t))
        p, fs, origin = series[k]
        i = (t-origin)//3 if origin else int(t*fs)
        step = round(fs*60)
        path = p[i:i+step+1]
        assert len(path) == step+1 and np.isfinite(path).all()
        forward = (path-p[i])*np.sign(p[i]-p[i-step])
        pos = witness(forward[:-1].mean(), forward[-1])
        if pos:
            assert forward.max() >= 3 and forward.max()-forward[-1] >= 10
        counts[day][pos, int(turn), int(strict)] += 1
    assert len(checked) == 3356
    for day, c in counts.items():
        print('mean, full, strict', day, sorted(c.items()))


def table(path):
    tracks = level.load(path, False)  # verifies the S148M file
    m = pyreadr.read_r(str(path))['mtab']
    rows = level.cases(tracks, level.TRAIN)
    assert len(rows) == 621
    out = []
    for case in rows.to_dict('records'):
        i = case['b_row']-1
        before, now, after = m.depth_first.iloc[i-1:i+2]
        past, future = m.depth_mean.iloc[i-1:i+1]
        if not np.isfinite([past, future]).all():
            continue
        assert np.allclose([now-before, after-now], [case['last'], case['delta']])
        sign = np.sign(case['last'])
        skew = sign*(past-(before+now)/2)
        ratio = abs(case['last']/case['prev'])
        extra = [skew/10, ratio]
        advance, net = sign*(future-now), sign*(after-now)
        case.update(own=case['own']+extra, both=case['both']+extra,
                    skew=skew, ratio=ratio, advance=advance, net=net,
                    y=witness(advance, net))
        out.append(case)
    return pd.DataFrame(out)


def test(data, cases):
    print('missing means', 621-len(data))
    pieces = []
    for day, held in data.groupby('pair'):
        train = data[data.pair != day]
        if train.y.nunique() == 2 and train.z.nunique() == 2:
            pieces.append(level.forecast(train, held))
        else:
            print('abstain', day, len(held))
    if not pieces:
        return
    d = pd.concat(pieces).sort_values(['B', 'b_row']).reset_index(drop=True)
    for field in ['B', 'pair']:
        for key, group in d.groupby(field):
            level.summary(key, group)
    level.summary('all', d)
    print('marked dates', d.loc[(d.y == 1) & (d.z == 1), 'pair'].nunique())
    print('overlap y, net reversal, small endpoint',
          sorted(Counter(zip(d.y, (d.net <= -10).astype(int),
                             (d.net.abs() <= 10).astype(int))).items()))
    for day in sorted(d.pair.unique()):
        level.summary('without '+day, d[d.pair != day])
    level.summary('first', d[d.groupby('B').b_row.diff() != 1])
    level.rotate(d)
    if cases:
        print('CASES')
        print(d.to_csv(index=False), end='')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('minute', type=Path)
    ap.add_argument('gulf', type=Path)
    ap.add_argument('dominica', type=Path)
    ap.add_argument('blocks', type=Path)
    ap.add_argument('--cases', action='store_true')
    args = ap.parse_args()
    with args.blocks.open() as f:
        compare(args.gulf, args.dominica, f)
    test(table(args.minute), args.cases)
