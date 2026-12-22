"""Separate decimal CSV reconstruction and explicit pair enumeration."""
from collections import Counter, defaultdict
import csv
from decimal import Decimal as D
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
from pathlib import Path
from statistics import mean
import sys

path = Path(sys.argv[1])/'retagged/codas.csv'
assert sha256(path.read_bytes()).hexdigest()=='17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856'
groups = defaultdict(list)
early = '106a 114b 119a 061b 078a 085a 090a'.split()
late = '091b 097a 100b 115b 133b 134a'.split()
start,end,role,kind,book,day = {},{},{},{},{},{}
with path.open() as f:
    for i,r in enumerate(csv.DictReader(f),2):
        day[i] = r['Tag'][2:]
        if day[i] not in early+late:
            continue
        groups[day[i],r['REC']].append(i)
        book[i], role[i], kind[i] = r['REC'],r['Whale'],r['guy_coda_type']
        start[i] = D(r['TsTo'])
        gaps = [D(r[f'ICI{j}']) for j in range(1,min(41,int(r['nClicks'])))]
        if int(r['nClicks'])<=40 and all(g>0 for g in gaps):
            end[i] = start[i]+sum(gaps)

ident = {i:int(k=='1+1+3') for i,k in kind.items()}
cases, streak, previous = {},set(),{}
for ids in groups.values():
    for b in sorted(ids,key=start.get):
        older = [i for i in ids if start[i]<start[b]]
        own = [i for i in older if role[i]==role[b]]
        if not own:
            continue
        p = max(own,key=start.get)
        previous[b] = p
        delta = start[b]-start[p]
        if delta>60 or p not in end or end[p]>start[b]:
            continue
        if any(start[i] in (start[b],start[p]) and role[i]!=role[b] for i in ids):
            continue
        others = [i for i in older if start[i]>start[p] and role[i]!=role[b]]
        if any(i not in end for i in others):
            continue
        eligible = sorted([i for i in others if end[i]<=start[b]-D('.25')],key=end.get)
        if not eligible or (len(eligible)>1 and end[eligible[-2]]==end[eligible[-1]]):
            continue
        a = eligible[-1]
        cases[b] = (p,a,int(delta>=10),ident[p],ident[a],ident[b])
        if p in previous and start[p]-start[previous[p]]<=60 and kind[p]==kind[previous[p]]:
            streak.add(b)

def compare(label, ids, repeat=False, exact=False, timing=False):
    bins = defaultdict(list)
    for b in sorted(ids):
        p,a,long,x,y,z = cases[b]
        age = start[b]-end[a]
        band = sum(age>=v for v in (1,3,10)) if timing else 0
        bins[day[b],book[b],role[b],kind[p] if exact else x,y,band].append(b)
    numer,denom = Counter(),Counter()
    used=set()
    seen=set()
    def outcome(i):
        return int(kind[i]==kind[cases[i][0]]) if repeat else ident[i]
    signs = Counter()
    for k, rows in bins.items():
        left = [b for b in rows if cases[b][2]]
        right = [b for b in rows if not cases[b][2]]
        for l,r in product(left,right):
            used.update((l,r))
            num = outcome(l)-outcome(r)
            signs[num]+=1
            numer[k[0]]+=F(num,len(rows))
            denom[k[0]]+=F(1,len(rows))
            if label=='all' and num and (k[0],num) not in seen:
                print('example',k[0],num,l,r,kind[l],kind[r],cases[l][:2],cases[r][:2])
                seen.add((k[0],num))
    rates = {k:numer[k]/denom[k] for k in denom}
    nums = [(sum(outcome(i) for i in used if cases[i][2]==v),
             sum(cases[i][2]==v for i in used)) for v in (1,0)]
    def pp(vals):return round(100*float(mean(vals)),5) if vals else None
    print(label,nums,'n dates',len(rates),'nonzero',sum(v!=0 for v in rates.values()),
          'pp',pp(list(rates.values())),'panels',
          *[pp([v for k,v in rates.items() if k in panel]) for panel in (early,late)],
          'discordance',signs[1],signs[-1])
    if label=='all':
        expected = {}
        for line in Path(sys.argv[2]).read_text().splitlines():
            if line.startswith('row '):
                parts = line.split()
                expected[int(parts[2])] = tuple(map(int,parts[3:]))
        assert expected=={i:cases[i]+(int(i in used),) for i in cases}
        print('verified',len(expected),'timing decisions, matched membership and labels')
        print('by B role',Counter(role[b] for b in used))
        print('by day', {k:float(v) for k,v in rates.items()})

compare('all',cases)
for x in (0,1):
    compare('prior '+str(x),[i for i,v in cases.items() if v[3]==x])
compare('repeat',cases,repeat=True)
compare('repeat fixed',cases,repeat=True,exact=True)
compare('full REC',[i for i in cases if book[i]!='sw061b00'])
compare('streak',streak)
compare('A age',cases,timing=True)
