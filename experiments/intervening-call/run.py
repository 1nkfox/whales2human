"""Role crossover, two-lag conditioning and repertoire controls."""
from collections import Counter,defaultdict
import csv
from decimal import Decimal as D
from itertools import combinations
from pathlib import Path
from runpy import run_path
import sys
import numpy as np
from scipy.stats import binom

base=Path(__file__).resolve().parents[1]
core=run_path(str(base/'fourth-return/run.py'))
tags=set('sw'+n for n in '106a 114b 119a 061b 078a 085a 090a 091a 097a 100b 103a 115b 133a 134a'.split())


def sources(root):
    data=core['inputs'](root)
    by=defaultdict(list)
    for (day,tag,*_),rows in data['S19A'].items():
        for _,i,g,r,_ in rows:
            if core['symbol'](g,'main') is not None:
                by[day,len(g)].append((tag,i,g,r))
    bad,dup=set(),set()
    for group in by.values():
        for (ta,i,g,x),(tb,j,h,y) in combinations(group,2):
            if ta!=tb and all(abs(a-b)<D('.002') for a,b in zip(g,h)):
                dup.update([i,j])
                if x==y==1:
                    bad.update([i,j])
    with (root/'roles.csv').open() as f:
        extra={(r['Tag'],r['REC']) for r in csv.DictReader(f) if int(r['Whale'])>2}
    print('all tags disputed and any match',len(bad),len(dup))
    return data,bad,dup,extra


def blocks(src,mode):
    data,bad,dup,extra=src
    for label,table in data.items():
        roster=defaultdict(set)
        for day,file,*_ in table:
            roster[day].add(file.split('_')[0])
        for k,rows in sorted(table.items()):
            day,file=k[:2]
            tag=file.split('_')[0]
            panel=label
            if label=='S19A':
                panel='early' if day<'2015-04-01' else 'late'
                if mode=='two' and k[1:3] in extra:
                    continue
                if mode in ('min','max'):
                    if tag!=dict(min=min,max=max)[mode](roster[day]):
                        continue
                elif tag not in tags:
                    continue
            elif label=='S04':
                if file in ('sw140b_Coda_27','sw143a_Coda_8'):
                    continue
                if mode!='both' and tag==('sw140b' if mode=='min' else 'sw140a'):
                    continue
            elif mode!='main':
                continue
            omit=(dup if mode=='strict' else bad) if label=='S19A' else set()
            yield panel,k,sorted(rows),omit


def windows(src,mode='main'):
    out=defaultdict(list)
    audit=defaultdict(Counter)
    for panel,key,rows,omit in blocks(src,mode):
        flow=audit[panel]
        flow.update(blocks=1,rows=len(rows))
        segments=[[]]
        for t,i,g,role,animal in rows:
            y=core['symbol'](g,'main')
            if y is None or i in omit:
                flow['invalid' if y is None else 'disputed']+=1
                segments.append([])
                continue
            if segments[-1] and not 0<t-segments[-1][-1][0]<=10:
                segments.append([])
            segments[-1].append((t,t+sum(g),role,y,animal,i))
        for part in segments:
            if not part:
                continue
            flow['streams']+=1
            flow['no_history']+=min(2,len(part))
            ids=[]
            for j in range(2,len(part)):
                b,c,d=part[j-2:j+1]
                if max(b[1],c[1])>d[0]-D('.1') or (mode=='clear' and b[1]>=c[0]):
                    flow['guard']+=1
                    continue
                ids.append(j)
            if not ids:
                continue
            flow['triples']+=len(ids)
            roles=np.array([r[2] for r in part])
            y=np.array([r[3] for r in part],dtype=np.int8)
            t=np.array(ids)
            quad=[j for j in ids if j>=3 and part[j-3][1]<=part[j][0]-D('.1')]
            order=roles[t-2]*100+roles[t-1]*10+roles[t]
            out[panel].append(dict(key=key,r=roles,y=y,t=t,q=np.array(quad,int),order=order,
                                   animal=[part[j][4] for j in ids],part=part))
    return out,audit


def support(w):
    counts=defaultdict(Counter)
    for z in w:
        day=z['key'][0]
        n=counts[day]
        n['all']+=len(z['t'])
        last=defaultdict(lambda:-3)
        for j,k in zip(z['t'],z['order']):
            if z['y'][j-2]!=z['y'][j-1]:
                n[k]+=1
                if j-last[k]>=3:
                    n[-k]+=1
                    last[k]=j
    for day,n in sorted(counts.items()):
        print(day,n['all'],n[121],n[-121],n[211],n[-211])
    for k in [121,211]:
        n=sum(r[-k] for r in counts.values())
        need=int(binom.ppf(.95,n,.5))+1
        print('support',k,sum(r[k] for r in counts.values()),n,
              sum(r[-k]>=5 for r in counts.values()),need,round(binom.sf(need-1,n,.65),4))


if __name__=='__main__':
    src=sources(Path(sys.argv[1]))
    panels,audit=windows(src)
    for p,w in panels.items():
        print(p,dict(audit[p]))
        if p in ('early','late','S04'):
            support(w)
