"""Cross-date screening of terminal ascents. See last-ascent-plan.md."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from last_ascent import FLAG, records, spread


def ascents(tag, p, pitch, acc):
    cut = (min(len(p)//10, FLAG.get(tag, len(p)//10))-30)*10
    deep = np.flatnonzero(p >= 100)
    surface = np.flatnonzero(p <= 10)
    anchors = np.flatnonzero(p > 30)
    flow = Counter()
    pos = 0
    while pos < len(deep):
        start = deep[pos]
        where = np.searchsorted(surface, start)
        if where == len(surface):
            flow['no surface'] += 1
            break
        end = surface[where]
        pos = np.searchsorted(deep, end)
        i = anchors[np.searchsorted(anchors, end)-1]
        left = i-3000
        w = slice(left, i+1)
        if left < start:
            flow['short'] += 1
            continue
        if not all(np.isfinite(x).all() for x in (acc[w], pitch[w], p[start:end+1])):
            flow['missing'] += 1
            continue
        if i == anchors[-1] and tag in FLAG and left >= FLAG[tag]*10:
            kind = 'proxy'
        elif i == anchors[-1] and tag == '061c':
            kind = 'disputed'
        elif pos < len(deep) and deep[pos]+100 < cut:
            k = deep[pos]
            if not np.isfinite(p[end:k+101]).all() or not (p[k+1:k+101] > 20).all():
                flow['follow-up failed'] += 1
                continue
            kind = 'control'
        else:
            flow['no eligible follow-up'] += 1
            continue
        flow[kind] += 1
        values = []
        for size in (3000, 600):
            s = slice(i-size, i+1)
            speed = np.diff(p[i-size:i+1:100])/10
            values.append([spread(acc[s]), pitch[s].std(), speed.std()])
        yield tag, kind, i, np.array(values)
    print('cycles', tag, dict(flow))


def report(rows, col):
    """A mean for each tag, then a mean for each date, separately by label."""
    terminals = {t: x[col] for t, kind, _, x in rows if kind == 'proxy'}
    rates = defaultdict(lambda: defaultdict(list))
    for date in sorted({t[:3] for t, *_ in rows}):
        train = {t: x for t, x in terminals.items() if t[:3] != date}
        if len({t[:3] for t in train}) < 3:
            print('insufficient training dates', date)
            continue
        limit = np.max(list(train.values()), axis=0)
        print('cutoffs', date, *limit)
        for tag, kind, i, x in rows:
            if tag[:3] == date:
                flags = (x[col] <= limit).astype(int)
                print(kind, tag, i/10, *x[col], 'flags', *flags)
                rates[kind][tag].append(flags)
    scores = {}
    for kind in ('proxy', 'control', 'disputed'):
        table = rates[kind]
        if not table:
            print('no rows', kind)
            return
        values = np.vstack([x for block in table.values() for x in block])
        dates = defaultdict(list)
        for tag, block in sorted(table.items()):
            dates[tag[:3]].append(np.mean(block, axis=0))
            print('tag', kind, tag, len(block), *np.sum(block, axis=0))
        scores[kind] = {d: np.mean(v, axis=0) for d, v in dates.items()}
        print('raw', kind, len(values), 'tags', len(table), 'dates', len(dates),
              'flagged', *values.sum(axis=0))
    days = sorted(set(scores['proxy']) | set(scores['control']))
    for skip in [None, *days]:
        hit, loss = [np.mean([v for d, v in scores[k].items() if d != skip], axis=0)
                     for k in ('proxy', 'control')]
        print('omit', skip, 'hit', *hit, 'loss', *loss, 'difference', *(hit-loss))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('data', type=Path)
    rows = [row for record in records(parser.parse_args().data) for row in ascents(*record)]
    for col, seconds in enumerate((300, 60)):
        print('seconds', seconds, 'acceleration, pitch, vertical speed')
        report(rows, col)
