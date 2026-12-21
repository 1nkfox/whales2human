"""Trace #539 D2 and test support with #297 directed links. See companion-links-plan.md."""
import argparse
from collections import Counter, defaultdict
from datetime import date, timedelta
import hashlib
from pathlib import Path
from statistics import mean
import sys

import numpy as np
from scipy.io import loadmat
from scipy.ndimage import median_filter

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import pair_range as pr

# Keep the original tag iteration order when reproducing D2.
TAGS = ('106a 106b 114b 119a 119b 061b 078a 078b 078c 085a 090a 090b '
        '114a 091a 091b 097a 100a 100b 115b 133a').split()


def sensors(root):
    pins = {'S06/sw14_114aprh10.mat':
            'f01720a148eed19fbffafa9a29f5d683de84a584b377b4bb96771f73d7bb6d51'}
    for name in ['inputs.sha256', 'recipient/inputs.sha256', 'pair-range.sha256']:
        for line in (HERE / name).read_text().splitlines():
            if 'S06/' in line:
                digest, path = line.split()
                pins[path] = digest
    out = {}
    for tag in TAGS:
        path, = [p for p in pins if p.endswith('_'+tag+'prh10.mat')]
        with (root / path).open('rb') as f:
            if hashlib.file_digest(f, 'sha256').hexdigest() != pins[path]:
                raise ValueError(path)
        day = date(2000+int(Path(path).name[2:4]), 1, 1)+timedelta(days=int(tag[:3])-1)
        data = loadmat(root / path, squeeze_me=True, variable_names=['fs', 'p', 'pitch'])
        if data['fs'] != 10:
            raise ValueError(path)
        p = np.array(data['p'], dtype=float)
        p[0] = p[1]
        d = np.roll(median_filter(p, 5, mode='nearest'), 2)
        d[:4] = np.nan
        stop = max(np.flatnonzero(d > 10), default=-1)+1
        out[tag] = day, d[:stop], np.degrees(data['pitch'][:stop].astype(float))
    return out


def state(traces, tag, seconds):
    _, depth, angle = traces[tag]
    i = round(seconds*10)
    if i < 64 or i >= len(depth):
        return 'missing'
    speed = (depth[i-10]-depth[i-60])/5
    pitch = np.nanmean(angle[i-50:i])
    if speed >= .5 and pitch <= -20:
        return 'D'
    if abs(speed) < .3 and abs(pitch) < 20:
        return 'L'
    return 'other'


def regular(row):
    gaps = row['gaps'][:4]
    return all(.2 <= g/sum(gaps) <= .3 for g in gaps)


def contexts(rows, traces):
    """In original wearer order, then input order within REC."""
    carriers, others = defaultdict(set), defaultdict(list)
    for r in rows:
        if r['wearer']:
            carriers[round(r['t'], 1)].add(r['tag'])
        elif r['n'] >= 5:
            others[r['rec']].append(r)
    for tag in TAGS:
        for w in rows:
            if w['tag'] != tag or not w['wearer'] or w['n'] < 5:
                continue
            if len(carriers[round(w['t'], 1)]) != 1:
                continue
            if state(traces, tag, w['t']) in ('D', 'L'):
                for o in others[w['rec']]:
                    if abs(o['t']-w['t']) <= 60:
                        yield w, o


def h8(context, traces):
    best = {}
    for w, o in context:
        k = o['row']
        if k not in best or abs(w['t']-o['t']) < abs(best[k][0]['t']-o['t']):
            best[k] = (w, o)
    cells = defaultdict(lambda: defaultdict(list))
    for w, o in best.values():
        cells[w['tag']][state(traces, w['tag'], w['t'])].append(regular(o))
    for s in 'DL':
        values = [v for d in cells.values() for v in d[s]]
        print('H8', s, sum(values), '/', len(values))
    diffs = [mean(d['D'])-mean(d['L']) for d in cells.values() if min(map(len, d.values())) >= 3]
    print('H8 tags', len(diffs), 'mean difference', mean(diffs))
    return best


def directed(rows, shift):
    pairs, _, marks = pr.link(rows)
    windows = {}
    for key, (anchor, _, _) in pairs.items():
        # Rebuild eligible windows around the original mode for the two decoys.
        a, b = key
        left = [x for x in rows if x['tag'] == a and x['n'] >= 3 and min(x['gaps']) > 0]
        right = [x for x in rows if x['tag'] == b and x['n'] >= 3 and min(x['gaps']) > 0]
        keep = [(x, y) for x in left for y in right if x['n'] == y['n']
                and abs(y['t']-x['t']-anchor-shift) <= pr.WINDOW
                and all(abs(u-v) < pr.TOL for u, v in zip(x['gaps'], y['gaps']))]
        windows[key] = (anchor+shift, keep, 0)
    links, _ = pr.direct(windows, marks)
    ids = [(l['ra'], l['rb']) if l['s'] < 0 else (l['rb'], l['ra'])
           for group in links.values() for l in group]
    count = Counter(i for pair in ids for i in pair)
    print('shift', shift, 'directed', len(ids), 'reused rows', sum(n > 1 for n in count.values()))
    return pairs, ids, {a: b for a, b in ids if count[a] == count[b] == 1}


def d2(context, rows, traces, pairs, ids, full):
    seen, states = set(), Counter()
    date_ok = supported = 0
    for w, o in context:
        if o['row'] in seen:
            continue
        a = w['tag']
        for b in TAGS:
            same = traces[a][0] == traces[b][0]
            if a == b or not (same if full else a[:2] == b[:2]):
                continue
            candidates = [x for x in rows if x['tag'] == b and x['wearer']
                          and abs(o['t']-x['t']) < .2]
            own = state(traces, b, o['t'])
            if not candidates or own == 'missing':
                continue
            seen.add(o['row'])
            st = state(traces, a, w['t'])
            states[st, own, int(regular(o))] += 1
            date_ok += int(same)
            supported += int(any((o['row'], c['row']) in ids for c in candidates))
            key = tuple(sorted((a, b)))
            anchor = pairs[key][0]*(1 if a < b else -1) if key in pairs else None
            for c in candidates:
                print('D2', 'date' if full else 'original', w['row'], st, own, int(regular(o)),
                      'B-A', c['t']-o['t'], 'anchor', anchor)
                for x in (o, c):
                    print(x['row'], x['tag'], traces[x['tag']][0], x['t'], x['n'], x['gaps'][:4])
            break
    print('D2', 'date' if full else 'original', len(seen), 'same date', date_ok,
          'directed', supported, 'cells', dict(states))


def report(matches, traces, label, offsets=None):
    cells = defaultdict(lambda: defaultdict(list))
    for w, o, b in matches:
        tag = w['tag']
        delta = (offsets or {}).get(tag, 0)
        at = o['t'] if label == 'at companion' else w['t']
        first = state(traces, tag, at+delta)
        own = state(traces, b['tag'], b['t']+(offsets or {}).get(b['tag'], 0))
        cells[traces[tag][0]][first, own].append(regular(o))
        if label == 'native':
            print('rows', w['row'], o['row'], b['row'], tag, b['tag'], first, own,
                  'regular', int(regular(o)), int(regular(b)), 'wearer minus companion', w['t']-o['t'])
    diffs = []
    for day, d in sorted(cells.items()):
        print(label, day, {k: (sum(v), len(v)) for k, v in d.items()})
        if min(len(d['D', 'L']), len(d['L', 'L'])) >= 3:
            diffs.append(mean(d['D', 'L'])-mean(d['L', 'L']))
    print(label, 'eligible dates', len(diffs), 'differences', diffs,
          'mean' if len(diffs) >= 2 else 'inconclusive', mean(diffs) if len(diffs) >= 2 else '')


def main(root):
    rows, traces = pr.read(root), sensors(root)
    index = {r['row']: r for r in rows}
    context = list(contexts(rows, traces))
    best = h8(context, traces)
    for shift in (0, -30, 30):
        pairs, ids, mates = directed(rows, shift)
        kept = [(*best[k], index[m]) for k, m in mates.items()
                if k in best and index[m]['tag'] in traces]
        print('H8 matched', len(kept), 'of', len(best))
        if shift:
            continue
        for full in (False, True):
            d2(context, rows, traces, pairs, ids, full)
        print('later wearer', sum(w['t'] > o['t'] for w, o, _ in kept),
              'regularity disagreement', sum(regular(o) != regular(b) for _, o, b in kept))
        report(kept, traces, 'native')
        report(kept, traces, 'at companion')
        report(kept, traces, 'advance A', {'091a': 11.27})
        report(kept, traces, 'delay B', {'091b': -11.27})
        report([x for x in kept if not x[0]['tag'].startswith('091')], traces, 'without 091')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('data', type=Path)
    main(ap.parse_args().data)
