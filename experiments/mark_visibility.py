"""Receiver labels versus shared annotation. See mark-visibility-plan.md."""
import argparse
from collections import Counter, defaultdict
from dataclasses import dataclass, replace
from decimal import Decimal as D
from hashlib import sha256
from itertools import permutations
from pathlib import Path

import openpyxl


@dataclass(frozen=True)
class Mark:
    row: int
    rec: str
    t: D
    gaps: tuple
    role: int | None
    urn: int | None


def source(path):
    if sha256(path.read_bytes()).hexdigest() != 'eafc86ec9aa42ecdfee20407cf0fd3b76e8719639d92e3a7e447365044d7bd29':
        raise ValueError('Expected the S82R workbook pinned in SOURCES.md')
    groups = defaultdict(lambda: defaultdict(list))
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)
    for i, r in enumerate(book['allcodas'].values, 1):
        if not isinstance(r[0], int) or not r[60]:
            continue
        gaps = tuple(D(str(x or 0)) for x in r[4:4+min(r[2]-1, 40)])
        if r[2] < 4 or len(gaps) != r[2]-1 or min(gaps) <= 0:
            gaps = ()
        groups[r[49].date().isoformat()][r[60]].append(
            Mark(i, r[1], D(str(r[58])), gaps, r[61], r[57]))
    book.close()
    return groups


def close(x, y):
    return all(abs(a-b) <= D('.002') for a, b in zip(x, y))


@dataclass(frozen=True)
class Case:
    direction: tuple
    a: Mark
    b: Mark
    age: D
    hits: tuple


def select(direction, aa, bb, show):
    a = sorted((x for x in aa if x.gaps), key=lambda x: (x.t, x.row))
    b = [y for y in bb if y.gaps]
    candidates = {x: [y for y in b if len(y.gaps) == len(x.gaps)
                      and close(x.gaps, y.gaps)] for x in a}
    degree = Counter(y for ys in candidates.values() for y in ys)
    anchors = [(x, ys[0]) for x, ys in candidates.items()
               if len(ys) == 1 and degree[ys[0]] == 1]
    flow = Counter(queries=len(a), anchors=len(anchors))
    cases = []
    for x in a:
        left = [(p, q) for p, q in anchors if 0 < x.t-p.t <= 60]
        right = [(p, q) for p, q in anchors if 0 < p.t-x.t <= 60]
        if not left or not right:
            flow['unbracketed'] += 1
            continue
        u, v = left[-1]
        w, z = right[0]
        l, r = v.t-u.t, z.t-w.t
        if v.t >= z.t or abs(l-r) > D('.1'):
            flow['clock'] += 1
            continue
        t = x.t + (l+r)/2
        near = [y for y in bb if abs(y.t-t) <= D('.1')]
        hits = tuple(y for y in near if y in candidates[x])
        flow['placed'] += 1
        flow['exact'] += bool(hits)
        flow['ambiguous'] += len(hits) > 1
        flow['two_focal'] += x.role == 1 and any(y.role == 1 for y in hits)
        flow['prefix'] += any(y.gaps and close(x.gaps[:3], y.gaps[:3]) for y in near)
        flow['time'] += bool(near)
        for shift in (-5, 5):
            flow[f'decoy{shift}'] += any(abs(y.t-t-shift) <= D('.1') for y in candidates[x])
        prior = [y for y in bb if y.role == 1 and D('.2') <= t-y.t <= 30]
        label = None
        if not prior:
            flow['no_prior'] += 1
        else:
            label = max(prior, key=lambda y: y.t)
            if label.urn not in (0, 1) or sum(y.t == label.t for y in prior) != 1:
                flow['unusable'] += 1
            else:
                cases.append(Case(direction, x, label, t-label.t, hits))
        if show:
            print('rows', *direction, x.row, u.row, v.row, w.row, z.row,
                  'projected', t, 'near', [y.row for y in near],
                  'exact', [y.row for y in hits], 'prior', label.row if label else '-')
    print(*direction, dict(flow), 'by class', counts(cases))
    return cases, flow


def counts(cases):
    return [(sum(bool(c.hits) for c in cases if c.b.urn == k),
             sum(c.b.urn == k for c in cases)) for k in (0, 1)]


def bounds(name, cases, key):
    groups = defaultdict(list)
    for c in cases:
        groups[c.direction, key(c)].append(c)
    totals = Counter()
    by_day = defaultdict(Counter)
    for (direction, _), g in groups.items():
        (x, a), (y, b) = counts(g)
        n = min(a, b)
        if n:
            # Choose n members of each class. Pair order cancels in the sum.
            low = max(0, n-a+x) - min(n, y)
            high = min(n, x) - max(0, n-b+y)
            result = dict(pairs=n, low=low, high=high)
            totals.update(result)
            by_day[direction[0]].update(result)
    print(name, len(cases), counts(cases), dict(totals) or 'no pairs',
          'days', {d: dict(c) for d, c in by_day.items()})
    for day, day_sum in by_day.items():
        left = totals['pairs'] - day_sum['pairs']
        if left:
            print('omit', day, left, *(totals[k]-day_sum[k] for k in ('low', 'high')))


def main(path, show):
    groups = source(path)
    rows = [m for tags in groups.values() for marks in tags.values() for m in marks]
    print('tagged, complete, tags, dates', len(rows), sum(bool(x.gaps) for x in rows),
          sum(map(len, groups.values())), len(groups))
    total = Counter()
    cases, sham = [], []
    for day, tags in sorted(groups.items()):
        for a, b in permutations(sorted(tags), 2):
            block, flow = select((day, a, b), tags[a], tags[b], show)
            total.update(flow)
            cases.extend(block)
            for i, c in enumerate(block):
                sham.append(replace(c, b=block[i-1].b))
    print('total', dict(total))
    print('labelled distinct A, A clicks, B priors, B hits',
          len({c.a for c in cases}), sum(len(x.gaps)+1 for x in {c.a for c in cases}),
          len({c.b for c in cases}), len({y for c in cases for y in c.hits}))

    def key(c):
        return c.a.role, len(c.a.gaps)

    bounds('planned', cases, key)
    bounds('same excerpt', cases, lambda c: (key(c), c.a.rec))
    bounds('10 seconds', [c for c in cases if c.age <= 10], key)
    bounds('rotation', sham, key)
    bounds('direction only', cases, lambda c: ())


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('workbook', type=Path)
    p.add_argument('--details', action='store_true')
    args = p.parse_args()
    main(args.workbook, args.details)
