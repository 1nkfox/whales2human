from __future__ import annotations
import argparse, hashlib, math, re
from pathlib import Path
from statistics import median
import numpy as np
from scipy.io import loadmat

FILES={
 'sw14_106aprh10.mat','sw14_106bprh10.mat','sw14_114aprh10.mat','sw14_114bprh10.mat','sw14_119aprh10.mat','sw14_119bprh10.mat',
 'sw15_061bprh10.mat','sw15_078aprh10.mat','sw15_078bprh10.mat','sw15_078cprh10.mat','sw15_085aprh10.mat','sw15_090aprh10.mat',
 'sw15_090bprh10.mat','sw15_091aprh10.mat','sw15_091bprh10.mat','sw15_097aprh10.mat','sw15_100aprh10.mat','sw15_100bprh10.mat',
 'sw16_103aprh10.mat','sw16_115bprh10.mat','sw16_133aprh10.mat','sw16_134aprh13.mat'}

def verify_and_load(folder):
    pins={}
    for line in (Path(__file__).with_name('inputs.sha256')).read_text().splitlines():
        m=re.fullmatch(r'([0-9a-f]{64})  S06/(.+)',line)
        if m:pins[m.group(2)]=m.group(1)
    paths=sorted(folder.glob('*.mat'))
    assert {p.name for p in paths}==FILES
    series={}; counts={}; fsmap={}
    for p in paths:
        h=hashlib.sha256(p.read_bytes()).hexdigest(); assert pins.get(p.name)==h,p.name
        data=loadmat(p,squeeze_me=True,variable_names=['p','fs'])
        pressure=list(map(float,np.asarray(data['p']).reshape(-1))); fs=float(data['fs'])
        assert all(math.isfinite(x) for x in pressure)
        need=math.ceil(5*fs)
        filt=[None]*len(pressure)
        for i in range(2,len(pressure)-2): filt[i]=median(pressure[i-2:i+3])
        # Find all uninterrupted runs of filtered depth <= 10 m.
        runs=[]; i=2; n=len(filt)-2
        while i<n:
            if filt[i] is None or filt[i]>10: i+=1; continue
            a=i
            while i<n and filt[i] is not None and filt[i]<=10: i+=1
            if i-a>=need:runs.append((a,i))
        maxima=[]
        for j in range(len(runs)-1):
            a,b=runs[j]; c,d=runs[j+1]
            if b>=c:continue
            v=max(filt[b:c])
            if v>=200:maxima.append(v)
        maxima=maxima[1:]
        if len(maxima)>=4:
            ordered=sorted(maxima); rank=[]; i=0
            while i<len(ordered):
                j=i+1
                while j<len(ordered) and ordered[j]==ordered[i]:j+=1
                rank.extend([(i+j+1)/2]*(j-i)); i=j
            where={v:r for v,r in zip(ordered,rank)}
            r=np.array([where[v] for v in maxima],float); z=(r-r.mean())/r.std(ddof=0)
            series[p.name]=z; counts[p.name]=len(maxima); fsmap[p.name]=fs
    return series,counts,fsmap

def tag_score(z,lag=1):return float(sum(z[i]*z[i+lag] for i in range(len(z)-lag))/(len(z)-lag))
def date_scores(data):
    by={}
    for name,z in data.items(): by.setdefault(name[:8],[]).append(tag_score(z))
    return {d:sum(x)/len(x) for d,x in by.items()}

def run(folder):
    series,counts,fsmap=verify_and_load(folder)
    dates=sorted({name[:8] for name in series})
    print(f'INDEPENDENT eligibility: {len(dates)} date codes; {len(series)} deployments')
    print('\n'.join(f'{f} dives={counts[f]} fs={fsmap[f]:g}' for f in sorted(counts)))
    if len(dates)<10:print('HOLD; not scored');return
    obs=date_scores(series); observed=sum(obs.values())/len(obs)
    rng=np.random.default_rng(20261223); ge=0; total=0; means=0.0
    names=list(series)
    for _ in range(4999):
        p={n:rng.permutation(series[n]) for n in names}
        v=date_scores(p); s=sum(v.values())/len(v)
        ge+=s>=observed; means+=s; total+=1
    print(f'INDEPENDENT primary={observed:.8f}; nullmean={means/total:.8f}; ge={ge}/4999; p={(1+ge)/5000:.4f}')
    for d in sorted(obs):print(f'date {d}: {obs[d]:.8f}')
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('directory',type=Path);ap.add_argument('--details',action='store_true');run(ap.parse_args().directory)
