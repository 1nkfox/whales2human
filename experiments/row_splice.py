"""Can two complete annotation rows recover one row on another recorder?"""
import csv
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from decimal import Decimal
from hashlib import sha256
from itertools import accumulate, combinations, pairwise
from pathlib import Path

import xlrd

MS = 10**6
S = 1000*MS
HERE = Path(__file__).resolve().parent
PIN = '17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856'


@dataclass(frozen=True)
class Row:
    stream: str
    rec: str
    line: int
    t: tuple

    @property
    def key(self):
        return self.stream + '/' + str(self.line)


def checked(path, digest):
    if sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(f'Check bytes of {path.name}')
    return path


def read(root):
    def ns(x):
        return round(Decimal(str(x))*S)

    streams = defaultdict(lambda: defaultdict(list))
    counts = Counter()
    with checked(root/'S19A/roles.csv', PIN).open(encoding='utf-8', newline='') as f:
        for i, r in enumerate(csv.DictReader(f), 2):
            day = r['Date'].replace('מרץ', '03').replace('מאי', '05')
            n = int(r['nClicks'])
            gaps = [ns(r.get(f'ICI{j}') or 0) for j in range(1, n)]
            if n < 2 or min(gaps) <= 0:
                counts['S19A omitted'] += 1
                continue
            t = tuple(accumulate(gaps, initial=ns(r['TsTo'])))
            streams[day][r['Tag']].append(Row(r['Tag'], r['REC'], i, t))
            counts['S19A retained'] += 1
    sheets = {}
    for manifest in ('inputs.sha256', 'sensor-shape.sha256'):
        for line in (HERE/manifest).read_text().splitlines():
            h, rel = line.split()
            f = Path(rel).name
            if f.startswith('sw140') and f.endswith('.xls'):
                sheets[f] = h
    assert len(sheets) == 21
    for f, h in sorted(sheets.items()):
        p = checked(root/'S04'/f, h)
        sh = xlrd.open_workbook(str(p)).sheet_by_index(0)
        for i in range(1, sh.nrows):
            v = sh.row_values(i)
            t = tuple(ns(x) for x in v[4:] if x != '')
            if len(t) != int(v[0]) or len(t) < 2 or not all(a < b for a, b in pairwise(t)):
                counts['S04 omitted'] += 1
                continue
            streams['20-05-2018'][p.stem].append(Row(p.stem, p.stem, i+1, t))
            counts['S04 retained'] += 1
    print('input', dict(counts), len(streams), 'dates')
    return streams


def links(left, right):
    pairs = []
    for a in left:
        if len(a.t) < 4:
            continue
        for b in right:
            if len(a.t) == len(b.t) and all(abs((y-x)-(v-u)) <= 2*MS
                    for (x, y), (u, v) in zip(pairwise(a.t), pairwise(b.t))):
                pairs.append((a, b))
    n = Counter(z for pair in pairs for z in pair)
    return [(a, b) for a, b in pairs if n[a] == n[b] == 1]


def bracket(x, links):
    l = sorted((x.t[0]-a.t[0], b.t[0], b.line) for a, b in links if 0 < x.t[0]-a.t[0] <= 60*S)
    r = sorted((a.t[0]-x.t[0], b.t[0], b.line) for a, b in links if 0 < a.t[0]-x.t[0] <= 60*S)
    if not l or not r:
        return 'missing anchor'
    if any(len(z) > 1 and z[0][0] == z[1][0] for z in (l, r)):
        return 'tie'
    h, start, u = l[0]
    k, end, v = r[0]
    if start >= end or abs(end-start-h-k) > 100*MS:
        return 'clock'
    # Numerator and denominator of predicted time on the other recorder.
    return start*k+end*h, h+k, {u, v}


def span(x, y):
    d = [b-a for a, b in zip(x, y, strict=True)]
    return max(d)-min(d)


def test(x, y, size, pos, denominator, edit):
    """Return all integer-second shifts passing both tests."""
    if len(x) == len(y):
        trials = [(x, y)]
    elif edit and len(x) == len(y)+1:
        trials = [(x[:i]+x[i+1:], y) for i in range(len(x))]
    elif edit and len(y) == len(x)+1:
        trials = [(x, y[:i]+y[i+1:]) for i in range(len(y))
                  if not size or (size if i < size else len(y)-size) >= 3]
    else:
        return set()
    offsets = set()
    for a, b in trials:
        delta = (b[0]-a[0]+x[0])*denominator-pos
        unit = S*denominator
        shift = (delta+unit//2)//unit
        if abs(shift) <= 10 and abs(delta-shift*unit) <= 50*MS*denominator and span(a, b) <= 4*MS:
            offsets.add(shift)
    return offsets


def alternatives(rows, maximum):
    # Include overlapping and nonadjacent rows for the clock-free bound only.
    free = defaultdict(list)
    candidates = [((r,), r.t, 0) for r in rows]
    for u, v in combinations(sorted(rows, key=lambda r: r.t[0]), 2):
        n = len(u.t)+len(v.t)
        if n > maximum+1:
            continue
        t = tuple(sorted(u.t+v.t))
        free[n].append((t, u, v))
        if u.rec == v.rec and 0 < v.t[0]-u.t[-1] < 600*MS:
            candidates.append(((u, v), t, len(u.t)))
    return candidates, free


def run(root):
    for day, files in sorted(read(root).items()):
        counts, present, nearest = Counter(), set(), []
        for left, right in combinations(files.values(), 2):
            if left[0].stream[:6] == right[0].stream[:6]:
                continue
            found = links(left, right)
            counts['pairs'] += 1
            counts['anchors'] += len(found)
            for a, b, pairs in [(left, right, found), (right, left, [(y, x) for x, y in found])]:
                cands, free = alternatives(b, max(len(q.t) for q in a))
                for row in a:
                    if len(row.t) < 4:
                        continue
                    counts['queries'] += 1
                    n = len(row.t)
                    if free[n]:
                        best, u, v = min(((span(row.t, t), u, v) for t, u, v in free[n]),
                                         key=lambda z: z[0])
                        counts['count possible'] += 1
                        counts['free hit'] += best <= 4*MS
                        nearest.append((best, row.key, u.key, v.key))
                    place = bracket(row, pairs)
                    if isinstance(place, str):
                        counts[place] += 1
                        continue
                    pos, den, banned = place
                    present.add(row.key)
                    counts['placed'] += 1
                    counts['clicks'] += n
                    hits = defaultdict(list)
                    for rs, t, cut in cands:
                        if abs(len(t)-n) > 1 or any(z.line in banned for z in rs):
                            continue
                        kind = 'two' if cut else 'one'
                        if len(t) != n:
                            kind += ' edit'
                        for shift in test(row.t, t, cut, pos, den, True):
                            hits[kind, shift].append(rs)
                    single = hits['one', 0]
                    counts['whole'] += bool(single)
                    counts['multiple whole'] += len(single) > 1
                    for kind in ('one', 'two', 'one edit', 'two edit'):
                        counts[kind+' decoys'] += sum(bool(hits[kind, j]) for j in range(-10, 11) if j)
                    if single:
                        if len(single) == 1:
                            y = single[0][0].t
                            i = n//2
                            counts['plants'] += 1
                            counts['recovered'] += (0 < y[i]-y[i-1] < 600*MS and
                                                    0 in test(row.t, y, i, pos, den, False))
                        continue
                    counts['unmatched'] += 1
                    counts['unmatched counts possible'] += bool(free[n])
                    counts['structural'] += any(cut and len(t) == n and
                            not any(z.line in banned for z in rs) for rs, t, cut in cands)
                    for kind in ('two', 'one edit', 'two edit'):
                        z = hits[kind, 0]
                        if z:
                            decoys = sum(bool(hits[kind, j]) for j in range(-10, 11) if j)
                            counts[kind+' hit'] += 1
                            counts[kind+' clean'] += len(z) == 1 and not decoys
                            print('found', row.key, kind, [[r.key for r in rs] for rs in z], decoys)
        if counts['pairs']:
            print(day, dict(counts), 'placed source rows', len(present))
            if nearest:
                print('minimum free error ms', min(nearest)[0]/(2*MS), *min(nearest)[1:])


if __name__ == '__main__':
    run(Path(sys.argv[1]))
