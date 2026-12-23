"""Join reference metadata only after committing acoustic set scores."""
from collections import Counter,defaultdict
from statistics import mean
from pathlib import Path
import csv
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from id_fourtrains import ANCHOR, HERE, write
from common import load_map


def read(path):
    with path.open() as f:
        return list(csv.DictReader(f))


def winner(sets,key,mask=0):
    live = [r for r in sets if r[key]!='' and r['lines']-{mask}]
    if not live:
        return None,0
    best = max(float(r[key]) for r in live)
    first = [r for r in live if best-float(r[key])<=1e-12]
    if len(first)!=1:
        return None,0
    lines = first[0]['lines']-{mask}
    return first[0],next(iter(lines)) if len(lines)==1 else 0


def compare(x,y,key):
    d = float(x[key])-float(y[key])
    return .5 if abs(d)<=1e-12 else float(d>0)


def report(title,sub):
    print(title,len(sub),end=' ')
    for k in ('shape','level'):
        print(k,sum(r[k+'_set'] for r in sub),sum(r[k+'_row']==r['line'] for r in sub),
              round(mean(r[k+'_win'] for r in sub),4) if sub else '-',end=' ')
    print()


locator = load_map()
base = Path(sys.argv[2])
old = {int(r['clip']):r for r in read(base/'id-fourjoin-blind.csv')}
reference = {int(r['clip']):r for r in read(base/'id-fourjoin-audit.csv') if r['n']=='4'}
audit = {int(r['clip']):r for r in read(ANCHOR/'id-fouranchor-audit.csv') if r['ms']=='500'}
groups = defaultdict(list)
for r in read(HERE/'id-fourtrains-sets.csv'):
    r['lines'] = set(map(int,r['lines'].split('|')))
    r['samples'] = set(map(int,r['samples'].split('|')))
    groups[int(r['clip'])].append(r)
results = []
comparisons = []
for i in old:
    sets = groups[i]
    l = locator[i]
    lines = set().union(*(s['lines'] for s in sets))
    assert len(lines-{l})==int(audit[i]['full_others'])
    target = [s for s in sets if l in s['lines']]
    supported = [s for s in sets if s['shape']!='']
    ref = target[0] if len(target)==1 and target[0]['shape']!='' else None
    d = dict(clip=i,line=l,component=old[i]['component'],short=int(i in reference),
             day=reference.get(i,{}).get('day',''),focus=int(audit[i]['focus']),
             sets=len(sets),unsupported=len(sets)-len(supported),lines=len(lines),
             targets=len(target),target_rows=len(ref['lines']) if ref else 0,
             test=int(ref is not None and len(supported)>1))
    for k in ('shape','level'):
        best,d[k+'_row'] = winner(sets,k)
        d[k+'_set'] = int(ref is not None and best is ref)
        d[k+'_masked'] = winner(sets,k,l)[1]
        d[k+'_win'] = mean(compare(ref,s,k) for s in supported if s is not ref) if d['test'] else ''
    if d['test']:
        for s in supported:
            if s is not ref:
                comparisons.append((i,len(s['samples'] & ref['samples']),compare(ref,s,'shape'),compare(ref,s,'level')))
    results.append(d)
write('decisions',results)
for title,sub in [('overall',results),('short',[d for d in results if d['short']]),('seven',[d for d in results if d['focus']])]:
    print(title,'files, sets, unsupported, target multiplicity',len(sub),sum(d['sets'] for d in sub),
          sum(d['unsupported'] for d in sub),Counter(d['targets'] for d in sub))
    for k in ('shape','level'):
        print(k,'set hits, row claims, row hits, masked claims',sum(d[k+'_set'] for d in sub),
              sum(bool(d[k+'_row']) for d in sub),sum(d[k+'_row']==d['line'] for d in sub),
              sum(bool(d[k+'_masked']) for d in sub))
    report(title+' contested',[d for d in sub if d['test']])
print('single uncontested',sum(d['targets']==1 and d['sets']==1 for d in results))
for d in results:
    if d['short']:
        print('clip,sets,target_rows,shape,level',d['clip'],d['sets'],d['target_rows'],d['shape_set'],d['level_set'])
tested = [d for d in results if d['test']]
print('components',len({d['component'] for d in tested}))
for day in sorted({d['day'] for d in tested}):
    report(day,[d for d in tested if d['day']==day])
for share in range(4):
    pairs = [p for p in comparisons if p[1]==share]
    clips = sorted({p[0] for p in pairs})
    print('shared, comparisons, clips',share,len(pairs),len(clips),
          [round(mean(mean(p[k] for p in pairs if p[0]==i) for i in clips),4) for k in (2,3)] if clips else '-')
