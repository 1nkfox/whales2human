"""Independent decimal clocks, reverse enumeration and exact count convolution."""
import csv
import hashlib
import sys
from collections import Counter, defaultdict
from decimal import Decimal as D
from fractions import Fraction
from itertools import product
from pathlib import Path
import xlrd

root = Path(sys.argv[1])
exp = Path(__file__).resolve().parents[1]


def manifest(name, prefix, size):
    rows = [line.split() for line in (exp/name).read_text().splitlines() if line.strip()]
    files = {f: h for h, f in rows if f.startswith(prefix) and f.endswith('.xls')}
    if len(files) != size:
        raise ValueError(f'Expected {size} files under {prefix}')
    return files


may = manifest('inputs.sha256', 'S04/', 27)
remote = manifest('paired-opening.sha256', 'Remote/', 33)
pins = {'roles.csv': '17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856',
        'dialogues.csv': '1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2',
        'birth.csv': 'a5be2fc8c5f35efd3b5f815de7c9fcd4791e1e1e1e7eda8c116e399372f1e5b7'}
for name, digest in {**pins, **may, **remote}.items():
    if hashlib.sha256((root/name).read_bytes()).hexdigest() != digest:
        raise ValueError(f'Unexpected input {name}')
print('verified SHA-256', len(pins)+len(may)+len(remote), 'files')


def read(path):
    with path.open(encoding='utf-8-sig') as f:
        return list(csv.DictReader(f))


def symbol(gaps):
    if not 2 <= len(gaps) <= 40 or any(not g.is_finite() or g <= 0 for g in gaps):
        return None
    r = round(gaps[-1]*(len(gaps)-1)/sum(gaps[:-1]), 9)
    return 0 if r < D('.8') else 2 if r > D('1.25') else 1


dates = {'sw'+v[5:]: r['date'] for r in read(exp.parent/'tools/encounters.csv')
         for v in r['views'].split() if v.startswith('S19A:')}
parts = [(D(r['TsTo']), r['REC'][6:9]) for r in read(root/'dialogues.csv')
         if r['REC'].startswith('sw061b')]
blocks = defaultdict(list)
for i, r in enumerate(read(root/'roles.csv'), 2):
    if int(r['Whale']) not in (1, 2):
        continue
    tag, rec, t = r['Tag'], r['REC'], D(r['TsTo'])
    if rec == 'sw061b00':
        part, = {v for u, v in parts if abs(u-t) <= D('.0001')}
        rec += '_'+part
    n = int(r['nClicks'])
    gaps = [D(r['ICI'+str(j)]) for j in range(1, n)] if 3 <= n <= 41 else []
    blocks['S19A', dates[tag], tag+'_'+rec].append((t, i, symbol(gaps)))

days = {'CETI22-027': '2022-07-09'}
for number, day in [(70, 1), (86, 2), (104, 3), (109, 4), (116, 4), (157, 7),
                    (184, 10), (192, 10), (205, 13), (221, 13), (225, 13), (232, 15)]:
    days[f'CETI23-{number:03d}'] = f'2023-03-{day:02d}'
for name in [*may, *remote]:
    tag = Path(name).stem
    sh = xlrd.open_workbook(str(root/name)).sheet_by_index(0)
    if name in may:
        if not set(sh.col_values(1)[1:]) <= {0, 1}:
            continue
        key = ('S04', '2018-05-23' if tag.startswith('sw143') else '2018-05-20', tag)
    else:
        key = ('S62R' if tag in days else 'undated', days.get(tag, 'unknown'), tag)
    for j in range(int(name in may), sh.nrows):
        start = 4 if name in may else 0
        clicks = [D(str(t)) for t in sh.row_values(j)[start:] if t != '']
        if not clicks or (name in remote and len(clicks)<2):
            continue
        if name in may:
            clicks.sort()
        s = symbol([b-a for a,b in zip(clicks,clicks[1:])])
        if name in may and sh.cell_value(j, 0) != len(clicks):
            s = None
        blocks[key].append((clicks[0], j+1, s))

for i, r in enumerate(read(root/'birth.csv'), 2):
    gaps = [D(r['ICI'+str(j)] or 'NaN') for j in range(1, 40)]
    while gaps and (gaps[-1].is_nan() or gaps[-1] == 0):
        gaps.pop()
    blocks['S05', '2023-07-08', r['Recording']].append((D(r['TfS']), i, symbol(gaps)))


def pieces(events):
    seq = []
    previous = None
    for t, i, s in sorted(events):
        if s is None or (previous is not None and t-previous > 10):
            if len(seq) >= 4:
                yield tuple(seq)
            seq.clear()
        previous = t
        if s is not None:
            seq.append(s)
            if len(seq) == 24:
                yield tuple(seq)
                seq.clear()
    if len(seq) >= 4:
        yield tuple(seq)


def hits(seq):
    return sum(a == d and len({a,b,c}) == 3 for a,b,c,d in zip(seq,seq[1:],seq[2:],seq[3:]))


def enumerate_back(seq):
    # Build right to left. All copies of a triple share a single branch.
    edges = Counter(zip(seq, seq[1:], seq[2:]))
    heads = defaultdict(list)
    for a,b,c in edges:
        heads[b,c].append(a)
    hist = Counter()

    def visit(b,c,d,left,total):
        if not left:
            if (b,c) == seq[:2]:
                hist[total] += 1
            return
        for a in heads[b,c]:
            edge = (a,b,c)
            if edges[edge]:
                edges[edge] -= 1
                visit(a,b,c,left-1,total+int(a==d and a!=b and b!=c and c!=a))
                edges[edge] += 1

    visit(*seq[-2:], None, len(seq)-2, 0)
    return hist


def combine(rows):
    counts = Counter({0:1})
    for _, _, h in rows:
        new = Counter()
        for (a,n), (b,m) in product(counts.items(), h.items()):
            new[a+b] += n*m
        counts = new
    return counts


def summary(label, rows):
    hist = combine(rows)
    n = sum(hist.values())
    obs = sum(v for _,v,_ in rows)
    expectation = Fraction(sum(k*v for k,v in hist.items()), n)
    tail = sum(v for k,v in hist.items() if k >= obs)
    tilted = sum(v << k for k,v in hist.items())
    rejected = running = 0
    for k in sorted(hist, reverse=True):
        running += hist[k]
        if running*20 <= n:
            rejected += hist[k] << k
    print(label, 'pieces', len(rows), 'movable', sum(len(h)>1 for _,_,h in rows),
          'windows', sum(w for w,_,_ in rows), 'observed', obs, 'expected', float(expectation),
          'range', min(hist), max(hist), 'tail', tail/n, 'best', hist[max(hist)]/n, 'power', rejected/tilted)
    return obs-expectation


# Check all margins on seven-symbol sequences by literal enumeration.
short = defaultdict(Counter)
for seq in product(range(3), repeat=7):
    key = seq[:2], seq[-2:], tuple(sorted(zip(seq,seq[1:],seq[2:])))
    short[key][hits(seq)] += 1
for seq in product(range(3), repeat=7):
    key = seq[:2], seq[-2:], tuple(sorted(zip(seq,seq[1:],seq[2:])))
    if enumerate_back(seq) != short[key]:
        raise ValueError(seq)

panels = defaultdict(lambda: defaultdict(list))
for (panel, day, block), events in sorted(blocks.items()):
    rows = panels[panel][day]  # Retain sampled dates without eligible pieces.
    for seq in pieces(events):
        h = enumerate_back(seq)
        if not h[hits(seq)]:
            raise ValueError((day, block, seq))
        rows.append((len(seq)-3, hits(seq), h))
for panel, dates in panels.items():
    delta = [summary(day, rows) for day, rows in dates.items()]
    total = summary(panel, [r for rows in dates.values() for r in rows])
    if len(delta)>1:
        print('date deletion range', float(total-max(delta)), float(total-min(delta)))
