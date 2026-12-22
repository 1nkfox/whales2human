"""Does a long interruption improve prediction of count persistence?"""
import csv
import sys
from collections import Counter, defaultdict
from fractions import Fraction as F
from pathlib import Path
from statistics import mean

from experiments.return_identity import EARLY, LATER, S, events, load
from experiments.return_identity_transfer import sheets

PANELS = (EARLY, LATER, ['140', '143'], ['103a'])
DAYS = sum(PANELS, [])
DISPUTED = {'sw140b_Coda_27', 'sw143a_Coda_8'}


def group(rows, key):
    out = defaultdict(list)
    for x in rows:
        out[key(x)].append(x)
    return out


def dec(values):
    return ' '.join(f'{float(x):.6f}' for x in values)


def repertoire(rows, size):
    # Average over all target permutations analytically, with fixed points.
    for d in DAYS:
        strata = group([e for e in rows if e.b.tag == d], lambda e: (e.b.rec, e.b.role))
        total = 0
        weight = F()
        sums = [F()] * 4
        for g in strata.values():
            arms = [[e for e in g if e.long == bit] for bit in (True, False)]
            if min(map(len, arms)) < 2:
                continue
            total += len(g)
            w = F(len(arms[0])*len(arms[1]), len(g))
            weight += w
            for j, arm in enumerate(arms):
                hist = Counter(size[e.b] for e in arm)
                n = len(arm)
                sums[2*j] += w * F(sum(size[e.p] == size[e.b] for e in arm), n)
                sums[2*j+1] += w * F(sum(hist[size[e.p]] for e in arm), n*n)
        if weight:
            a, b, c, f = [x/weight for x in sums]
            print('shuffle', d, total, dec([a, b, c, f, (a-b)-(c-f)]))


def run(root):
    tags, _ = load(root)
    tags.update(sheets(root))
    with (root/'retagged/codas.csv').open() as f:
        counts = {i: int(r['nClicks']) for i, r in enumerate(csv.DictReader(f), 2)}
    marks = [c for d in DAYS for c in tags[d]]
    size = {c: len(c.gaps)+1 if c.tag in PANELS[2] else counts[c.row] for c in marks}
    streak = defaultdict(bool)
    for g in group(marks, lambda c: (c.tag, c.rec, c.role)).values():
        g.sort(key=lambda c: (c.start, c.row))
        for q, p in zip(g, g[1:]):
            streak[p] = (q.end is not None and q.end <= p.start
                         and 0 < p.start-q.start <= 60*S and size[p] == size[q])

    def key(e, cue):
        return size[e.p] == 5, streak[e.p], cue and size[e.a] == size[e.p]

    def hit(e):
        return size[e.b] == size[e.p]

    rows = []
    for d in DAYS:
        part, skip = events(tags, [d])
        rows.extend(part)
        print('sample', d, len(tags[d]), sum(size[c] for c in tags[d]),
              len(set(c.rec for c in tags[d])), len(part), dict(skip))

    train = {}
    for d in DAYS:
        for cue in (False, True):
            eligible = [e for e in rows if e.b.tag in EARLY and e.b.tag != d]
            cells = group(eligible, lambda e: key(e, cue))
            train[d, cue] = {k: F(1+sum(map(hit, g)), 2+len(g)) for k, g in cells.items()}

    def losses(e):
        costs = []
        for cue in (False, True):
            p = train[e.b.tag, cue].get(key(e, cue), F(1, 2))
            q = p/(2-p) if e.long else p
            costs.extend([(p-hit(e))**2, (q-hit(e))**2])
            if cue and '--rows' in sys.argv and e in rows:
                print('case', e.b.tag, e.b.rec, e.b.row, e.p.row, e.a.row,
                      int(e.long), int(hit(e)), p, q)
        return costs

    def score(label, sample):
        result = {}
        for d, g in group(sample, lambda e: e.b.tag).items():
            values = [losses(e) for e in g]
            longs = [v for e, v in zip(g, values) if e.long]
            if label == 'primary':
                print('all', d, len(g), dec(map(mean, zip(*values))))
            if longs:
                u, v, b, q = map(mean, zip(*longs))
                result[d] = b-q
                print(label, d, sum(hit(e) for e in g if e.long), len(longs),
                      dec([b, q, b-q, u, v]))
        for panel in PANELS:
            gains = [result[d] for d in panel if d in result]
            if not gains:
                continue
            flips = [F()]
            for x in gains:
                flips = [s+y for s in flips for y in (x, -x)]
            drop = [(sum(gains)-x)/(len(gains)-1) for x in gains] if len(gains)>1 else []
            print('gain', label, panel[0], len(gains), dec([mean(gains)]),
                  'tail', sum(x >= sum(gains) for x in flips), len(flips),
                  'drop', dec([min(drop), max(drop)]) if drop else '-')

    score('primary', rows)
    repertoire(rows, size)
    if '--rows' in sys.argv:
        return
    score('idle', [e for e in rows if not e.busy])
    score('clean', [e for e in rows if e.b.rec not in DISPUTED])
    score('full', [e for e in rows if e.b.rec != 'sw061b00'])
    score('role1', [e for e in rows if e.b.role == 1])
    for dt in (-S//10, S//10):
        score(str(dt), events(tags, DAYS, shift=dt)[0])


if __name__ == '__main__':
    run(Path(sys.argv[1]))
