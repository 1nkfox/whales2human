"""Independent stdlib recount of T-2048; does not import rareform_effort.py."""
import csv, hashlib, math, sys
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
EXPECTED='53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45'
p=Path(sys.argv[1]); b=p.read_bytes(); assert hashlib.sha256(b).hexdigest()==EXPECTED
rows=[]; exclusions=Counter()
for r in csv.DictReader(b.decode('utf-8-sig').splitlines()):
    try: d=datetime.strptime(r['Date'].replace('-','/'),'%d/%m/%Y').date()
    except ValueError: exclusions['date']+=1; continue
    u=r['Unit'].strip(); c=r['CodaType'].strip()
    if u in ('','NA','N/A','#N/A'): exclusions['unit']+=1; continue
    if c in ('','NA','N/A','#N/A','i','NOISE') or c.endswith('-NOISE'): exclusions['type']+=1; continue
    n=int(r['nClicks'])
    if n<3: exclusions['short']+=1; continue
    gaps=[float(r['ICI'+str(i)]) for i in range(1,n)]
    if any(not math.isfinite(g) or g<.015 for g in gaps): exclusions['gap']+=1; continue
    rows.append((d,u,c,n,gaps))
cell=defaultdict(list)
for d,u,c,n,g in rows: cell[u,d].append(c)
units=defaultdict(dict)
for (u,d),cs in cell.items(): units[u][d]=cs
units={u:ds for u,ds in units.items() if len(ds)>=3 and min(len(x) for x in ds.values())>=2}
def ranks(x):
    # Average rank derived from all strict-lower and tied pairs, independent of sort ranking code.
    return [1+sum(a<v for a in x)+(sum(a==v for a in x)-1)/2 for v in x]
def cor(x,y):
    rx,ry=ranks(x),ranks(y); mx=sum(rx)/len(rx); my=sum(ry)/len(ry)
    xx=sum((v-mx)**2 for v in rx); yy=sum((v-my)**2 for v in ry)
    return sum((a-mx)*(b-my) for a,b in zip(rx,ry))/math.sqrt(xx*yy) if xx and yy else 0.
def richness(cs,k):
    n=len(cs); ct=Counter(cs); total=0.
    for f in ct.values():
        # direct product for probability that a sample misses this type
        miss=1.0
        if n-f<k: miss=0.0
        else:
            for q in range(k): miss *= (n-f-q)/(n-q)
        total += 1-miss
    return total
scores=[]
for u,ds in units.items():
    k=min(map(len,ds.values())); ns=[]; obs=[]; exp=[]
    for d,cs in sorted(ds.items()): ns.append(len(cs)); obs.append(len(set(cs))); exp.append(richness(cs,k))
    scores.append((u,cor(ns,obs),cor(ns,exp)))
med=lambda xs: sorted(xs)[len(xs)//2] if len(xs)%2 else sum(sorted(xs)[len(xs)//2-1:len(xs)//2+1])/2
print('rows',len(rows),'excluded',dict(exclusions),'cells',sum(len(ds) for ds in units.values()),'dates',len({d for ds in units.values() for d in ds}),'units',len(units))
print('median_raw',f'{med([x[1] for x in scores]):.6f}','median_rarefied',f'{med([x[2] for x in scores]):.6f}')
for u,a,b in sorted(scores): print(u,f'{a:.6f}',f'{b:.6f}')
print('rare_signs_gt_zero_eq_zero_lt_zero',sum(x[2]>0 for x in scores),sum(x[2]==0 for x in scores),sum(x[2]<0 for x in scores))
pn=[]; ps=[]; pr=[]
for u,ds in units.items():
    k=min(map(len,ds.values()))
    for cs in ds.values(): pn.append(len(cs)); ps.append(len(set(cs))); pr.append(richness(cs,k))
print('cell_weighted_rho',f'{cor(pn,ps):.6f}',f'{cor(pn,pr):.6f}')
for u,ds in sorted(units.items()): print('scope',u,'dates',len(ds),'k',min(map(len,ds.values())))
date_units=defaultdict(set)
for u,d in cell: date_units[d].add(u)
eligible_dates={d for ds in units.values() for d in ds}
print('date_coverage_all',len(date_units),sum(len(v)>1 for v in date_units.values()),'eligible',len(eligible_dates),sum(sum(d in ds for ds in units.values())>1 for d in eligible_dates))
match_groups=defaultdict(list)
for d,u,c,n,g in rows: match_groups[d,u,n].append(g)
near_pairs=exact_pairs=0; by_unit=Counter()
for (d,u,n),gs in match_groups.items():
    for i in range(len(gs)):
        for j in range(i+1,len(gs)):
            if all(abs(x-y)<=.00101 for x,y in zip(gs[i],gs[j])):
                near_pairs+=1; by_unit[u]+=1
                if all(x==y for x,y in zip(gs[i],gs[j])): exact_pairs+=1
print('near_pairs_101ms',near_pairs,'by_unit',dict(sorted(by_unit.items())),'exact_gap_pairs',exact_pairs)
