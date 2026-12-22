"""Explore order under locally independent start trains."""
from collections import Counter, defaultdict
from pathlib import Path
from runpy import run_path
from statistics import fmean
from random import Random
import sys
import numpy as np

root = Path(sys.argv[1])
exp = Path(__file__).resolve().parents[1]
tag = run_path(str(exp/'onset-order/score.py'))
audit = run_path(str(exp/'half-second/sections.py'))
roles = root/'roles.csv'
data = tag['read'](roles,tag['DEV'],collapse_zeros=True,retagged=True)
meta = audit['rows'](roles,'17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856')
original = audit['rows'](root/'dialogues.csv','1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2')
keys = audit['crosswalk'](meta,original)
for i,event in data.pop('sw061b00').items():
    data.setdefault('sw061b00_'+keys[i],{})[i] = event
for rec in ('sw061b002_14375','sw085a001_1109','sw085a002_9376'):
    del data[rec]
S = tag['MS']*1000

W = 8*S
trio = (1, 2, 3)
blocks = {rec: sorted((x[0], a, i, x[-1]) for i, (a, x) in block.items())
          for rec, block in sorted(data.items()) if set(trio) <= {a for a, x in block.values()}}


def forecasts(events, detailed=False):
    last, ends = {}, {}
    n = wins = 0
    for j, (s, a, i, e) in enumerate(events):
        last[a] = s
        ends[a] = max(e, ends.get(a, e))
        if j == len(events)-1 or events[j+1][0] == s or (j and events[j-1][0] == s):
            continue
        if any(r not in last or last[r] < s-W for r in trio):
            continue
        t, b, k, _ = events[j+1]
        valid = t-s <= W and b in trio and (j+2 == len(events) or events[j+2][0] != t)
        order = sorted(trio, key=last.get)
        oldest = [r for r in trio if last[r] == last[order[0]]]
        hit = int(b in oldest)/len(oldest)
        if detailed and events[-1][0]-s >= W:
            covered.append((int(valid), hit if valid else 0))
        if not valid:
            continue
        n += 1
        wins += hit
        if detailed:
            def score(values):
                best = [r for r in trio if values[r] == min(values.values())]
                return int(b in best)/len(best)
            freq = Counter(r for u, r, _, _ in events[:j+1] if u >= s-W)
            end = score({r:min(s, ends[r]) for r in trio})
            middle = int(b == order[1]) if len(set(map(last.get,trio))) == 3 else None
            assert middle is not None
            row = (hit, end, middle, int(a != b)/(3-int(a in trio)),
                   score({r:-freq[r] for r in trio}))
            if a in trio and b != a:
                rivals.append(hit)
            finish = [min(s, ends[r]) for r in trio]
            if finish.count(min(finish)) == 1 and min(trio,key=ends.get) != order[0]:
                disagreements.append((hit,end))
            cases.append((rec, row))
            print('case', rec, i, k, b, *row)
    return n, wins


cases, covered, rivals, disagreements = [], [], [], []
for rec, events in blocks.items():
    forecasts(events, True)
for key in sorted({r for r,_ in cases} | {r[2:6] for r,_ in cases} | {'all'}):
    rows = [x for r,x in cases if key in (r, r[2:6], 'all')]
    print(key, len(rows), *map(sum,zip(*rows)))
print('rivals',len(rivals),sum(rivals))
print('distinct-end disagreements',len(disagreements),*map(sum,zip(*disagreements)))
print('covered', len(covered), *map(sum,zip(*covered)))
for shift in (-2, 2):
    def moved():
        for events in blocks.values():
            yield forecasts(sorted((s+shift*(S//1000)*{2:1,3:-1}.get(a,0),a,i,e)
                                   for s,a,i,e in events))
    print('shift', shift, *map(sum,zip(*moved())))


def split(events):
    starts = defaultdict(list)
    for s,a,_,_ in events:
        if starts and s-prev > W:
            yield starts
            starts = defaultdict(list)
        starts[a].append(s)
        prev = s
    yield starts


def simulate(bout, mode):
    lo = min(x[0] for x in bout.values())
    span = max(x[-1] for x in bout.values())-lo+1
    events = []
    for a,x in bout.items():
        if mode == 'rotate':
            delta = rng.randrange(span)
            times = [lo+(u-lo+delta)%span for u in x]
        else:
            gaps = [v-u for u,v in zip(x,x[1:])]
            if mode == 'local':
                for j in range(1, len(gaps), 2):
                    if rng.randrange(2):
                        gaps[j-1], gaps[j] = gaps[j], gaps[j-1]
            else:
                rng.shuffle(gaps)
            times = [x[0]]
            for gap in gaps:
                times.append(times[-1]+gap)
        events.extend((t,a,0,t) for t in times)
    return forecasts(sorted(events))


bouts = [(rec,b) for rec,events in blocks.items() for b in split(events) if set(trio)<=b.keys()]
for mode in ('permute','rotate','local'):
    rng = Random(1637)
    rates = defaultdict(list)
    for _ in range(999):
        draws = [(rec,*simulate(b,mode)) for rec,b in bouts]
        for omit in ('none','061b'):
            sub = [(n,w) for r,n,w in draws if r[2:6]!=omit]
            n,w = map(sum,zip(*sub))
            if n:
                rates[omit].append(w/n)
    for omit,vals in rates.items():
        observed = fmean(x[0] for r,x in cases if r[2:6]!=omit)
        print(mode,omit,len(vals),observed,fmean(vals),np.quantile(vals,[.025,.975]),
              (1+sum(v>=observed for v in vals))/(1+len(vals)))
