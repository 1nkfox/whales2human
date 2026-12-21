"""Opening mismatch at a marked return. See second-attempt-plan.md."""
import argparse
import csv
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from decimal import Decimal as D
from itertools import product
from pathlib import Path
from statistics import mean

sys.path.insert(0, str(Path(__file__).resolve().parent))
from continuation import DEV, LATER, check

GUARD = D('.1')


@dataclass(frozen=True)
class Call:
    line: int
    role: str
    start: D
    gaps: tuple

    def end(self):
        return self.start + sum(self.gaps)

    def mismatch(self, other):
        return 500 * sum(abs(x-y) for x, y in zip(self.gaps[:2], other.gaps[:2]))


@dataclass(frozen=True)
class Case:
    p: Call
    x: Call
    y: Call
    others: tuple

    def lag(self):
        return self.y.start - self.x.start

    def rows(self):
        return {c.line for c in (self.p, self.x, self.y)}

    def clean(self):
        return all(self.x.end() < c.start and c.end()+GUARD <= self.y.start
                   for c in self.others)

    def distances(self):
        return self.x.mismatch(self.y), self.p.mismatch(self.x)


def select(root, dates):
    groups = defaultdict(list)
    recs = defaultdict(list)
    flow = Counter()
    with check(root, 'S01/sperm-whale-dialogues.csv').open(newline='') as f:
        for i, r in enumerate(csv.DictReader(f), 2):
            if r['REC'][2:6] in dates:
                gaps = tuple(D(r[f'ICI{j}']) for j in range(1, int(r['nClicks'])))
                recs[r['REC']].append(Call(i, r['Whale'], D(r['TsTo']), gaps))
                flow['calls'] += 1
                flow['clicks'] += len(gaps)+1
    for rec, calls in sorted(recs.items()):
        day = dates[rec[2:6]]
        seen = defaultdict(list)
        counts = Counter(c.start for c in calls)
        calls.sort(key=lambda c: (c.start, c.line))
        for i, y in enumerate(calls):
            history = seen[y.role]
            history.append(i)
            if len(history) < 3:
                flow['no history'] += 1
                continue
            j, k = history[-3:-1]
            p, x = calls[j], calls[k]
            others = tuple(calls[k+1:i])
            case = Case(p, x, y, others)
            if any(counts[c.start] > 1 for c in (p, x, y)):
                flow['tie'] += 1
            elif any(len(c.gaps) < 2 or min(c.gaps[:2]) <= 0 for c in (p, x, y)):
                flow['no opening'] += 1
            elif max(case.lag(), x.start-p.start) > 8:
                flow['late'] += 1
            elif min(y.start-x.end(), x.start-p.end()) < GUARD:
                flow['spacing'] += 1
            elif any(counts[c.start] > 1 or y.start-c.start < GUARD for c in others):
                flow['other timing'] += 1
            else:
                flow['some' if others else 'none'] += 1
                groups[day, rec, y.role].append(case)
    print('excerpts', len(recs), dict(sorted(flow.items())))
    return groups


def match(groups, mode):
    edges = []
    for (day, rec, role), cases in groups.items():
        if mode == 'clean':
            cases = [c for c in cases if c.clean()]
        flags = [bool(c.others) for c in cases]
        if mode == 'decoy':
            flags = flags[-1:] + flags[:-1]
        arms = [[], []]
        for c, flag in zip(cases, flags):
            arms[flag].append(c)
        for a, b in product(*arms):
            if 4*max(a.lag(), b.lag()) > 5*min(a.lag(), b.lag()) or a.rows() & b.rows():
                continue
            key = abs(a.lag()-b.lag()), abs(a.x.start-b.x.start), a.y.line, b.y.line
            edges.append((key, day, a, b))
    used = set()
    for key, day, a, b in sorted(edges):
        rows = {a.y.line, b.y.line}
        if mode == 'disjoint':
            rows |= a.rows() | b.rows() | {c.line for c in a.others+b.others}
        if used.isdisjoint(rows):
            used.update(rows)
            yield day, a, b


def summarize(groups, mode, details):
    scores = defaultdict(list)
    for day, a, b in match(groups, mode):
        u, v = a.distances()
        w, z = b.distances()
        scores[day].append((u, w, w-u, z-v, w-u-z+v))
        if details:
            for arm, c in enumerate((a, b)):
                print(mode, day, arm, c.p.line, c.x.line, c.y.line,
                      ','.join(str(o.line) for o in c.others) or '-',
                      c.lag(), *c.distances())
    daily = []
    for day, rows in sorted(scores.items()):
        daily.append(tuple(map(mean, zip(*rows))))
        print(mode, day, len(rows), *(f'{x:.4f}' for x in daily[-1]))
    if not daily:
        print(mode, 'no pairs')
        return
    print(mode, 'pairs', sum(map(len, scores.values())), 'days', len(daily),
          'equal-day', *(f'{mean(xs):.4f}' for xs in zip(*daily)))
    if len(daily) > 1:
        for ix, label in ((2, 'forward'), (4, 'net')):
            values = [d[ix] for d in daily]
            omit = [(sum(values)-v)/(len(values)-1) for v in values]
            print(mode, label, 'omit-day', f'{min(omit):.4f}', f'{max(omit):.4f}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('root', type=Path)
    ap.add_argument('--details', action='store_true')
    ap.add_argument('--later', action='store_true')
    args = ap.parse_args()
    for split in ([DEV, LATER] if args.later else [DEV]):
        groups = select(args.root, split)
        print('mode day pairs no-B with-B forward prior net (ms)')
        for mode in ('main', 'disjoint', 'clean', 'decoy'):
            summarize(groups, mode, args.details)
