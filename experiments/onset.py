"""Held-date onset prediction in annotated dialogues. See onset-plan.md."""
import argparse
from bisect import bisect_left
from collections import Counter, defaultdict
import csv
import hashlib
from pathlib import Path

import numpy as np
from scipy.special import expit
from scipy.optimize import minimize
import xlrd

DEV = "106a 114b 119b 061b 078a 085a 090b".split()
LATER = "103a 140 143".split()
S = 1000000
EDGES = [200000, 500000, S, 1500000, 2500000, 3500000, 5*S]
MANIFEST = Path(__file__).with_name("inputs.sha256")


def us(s):
    return round(float(s)*S)


def check(p, sha):
    if hashlib.sha256(p.read_bytes()).hexdigest() != sha:
        raise ValueError(p)
    return p


def read(d, transfer):
    sets, peer, block = defaultdict(list), defaultdict(list), set()
    for name, sha in [('dialogues.csv', '1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2'),
                      ('roles.csv', '17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856')]:
        if not transfer and name == 'roles.csv':
            continue
        with check(d/name, sha).open(newline="") as src:
            for n, r in enumerate(csv.DictReader(src), 2):
                tag = r["REC"][2:6]
                if name == "roles.csv":
                    if r["Tag"] != "sw103a":
                        continue
                    tag = '103a'
                    b = float(r["Focal"]) == 1
                else:
                    if tag[:3] not in {v[:3] for v in DEV}:
                        continue
                    b = float(r["Whale"]) == 1
                gaps = [us(r[f"ICI{k}"]) for k in range(1, int(float(r["nClicks"])))]
                if b and gaps and name == 'dialogues.csv':
                    others = peer[tag[:3],len(gaps)]
                    for a, j, other in others:
                        if tag != a and all(abs(x-y) <= 2000 for x,y in zip(gaps, other)):
                            block.update([n, j])
                    others.append((tag,n,gaps))
                if tag in DEV + ['103a']:
                    clicks = np.cumsum([us(r['TsTo']), *gaps]).tolist()
                    sets[tag,r['REC']].append((clicks[0],n,b,clicks))
    print("S01 blocked across views",len(block))
    if transfer:
        for line in MANIFEST.read_text().splitlines():
            sha, name = line.split()
            if not name.startswith("S04/"):
                continue
            p = check(d/name,sha)
            tab = xlrd.open_workbook(str(p)).sheet_by_index(0)
            if (not set(tab.col_values(1)[1:]) <= {0,1}
                    or p.stem in ('sw140b_Coda_27','sw143a_Coda_8')):
                print('excluded sheet',p.stem,tab.nrows-1)
                continue
            for i in range(1,tab.nrows):
                c = [us(x) for x in tab.row_values(i)[4:] if x != '']
                sets[p.stem[2:5],p.stem].append((c[0],i+1,tab.cell_value(i,1)==1,c))
    return sets,block


def collect(sets,block,delay):
    ids, X, age, end = [], [], [], []
    counts = defaultdict(Counter)
    for (day,rec),calls in sorted(sets.items()):
        cnt = counts[day]
        cnt.update(records=1,codas=len(calls),clicks=sum(len(c) for _,_,_,c in calls))
        marks = sorted((x,n) for _,n,_,c in calls for x in c)
        b, a, bad = [], [], set(block) if day in DEV else set()
        for t,n,focal,c in sorted(calls):
            j = bisect_left(marks,(t-2000,))
            while j < len(marks) and marks[j][0] <= t+2000:
                if n != marks[j][1]:
                    bad.add(n)
                j += 1
            if focal:
                b.append((t,n,c))
            elif n not in bad:
                a.append(t+delay)
            else:
                cnt['bad_A'] += 1
        starts = [t for t,_,_ in b]
        for i,(t,n,clicks) in enumerate(b):
            if i+1 == len(b):
                cnt['last'] += 1
                continue
            target,m,_ = b[i+1]
            if target-t <= S or target-t > 10*S:
                cnt['outside'] += 1
                continue
            k = bisect_left(starts,t-20*S)
            if m in bad or any(r in bad for _,r,_ in b[k:i+1]):
                cnt['bad_B'] += 1
                continue
            cnt['returns'] += 1
            prior = (t-starts[i-1])/S if k<i else 0
            ids.append((day,rec,n,m))
            for tick in range(10,100):
                now = t+tick*100000
                if now >= target or tick == 99:
                    break
                j = bisect_left(a,now)
                recent = bisect_left(a,now-5*S)
                older = bisect_left(a,now-20*S)
                p = bisect_left(clicks,now)
                dt = tick/10
                X.append([tick*2//5, prior/5, prior==0, min(4,abs(dt-prior)),
                          abs(dt-prior)<.5, i-k, p/5, min(4,(now-clicks[p-1])/S),
                          j-recent, recent-older])
                age.append(bisect_left(EDGES,now-a[j-1]) if j>recent else 7)
            end.append(len(X))
    if not delay:
        for day in DEV+LATER:
            if day in counts:
                print(day,dict(counts[day]))
    X = np.asarray(X)
    age = np.eye(8)[age,:7]
    h = np.column_stack([np.ones(len(X)),np.eye(40)[X[:,0].astype(int),4:],X[:,1:]])
    return ids,h,age,np.array(end)


def fit(x,y):
    def loss(w):
        s = x@w
        reg = w.copy()
        reg[0] = 0
        return np.sum(np.logaddexp(0,s)-s*y)+2*(reg@reg), x.T@(expit(s)-y)+4*reg
    opt = minimize(loss,np.zeros(x.shape[1]),method="BFGS",jac=True,options={'gtol':1e-6})
    if np.max(abs(opt.jac)) > 1e-4:
        raise RuntimeError(opt.message)
    return opt.x


def score(sets,block,delay,transfer,details):
    ids,h,z,end = collect(sets,block,delay)
    starts = np.r_[0,end[:-1]]
    days = np.array([i[0] for i in ids])
    bin_days = np.repeat(days,end-starts)
    lookup = {(d,r,n):t for (d,r),calls in sets.items() for t,n,_,_ in calls}
    y = np.zeros(len(h))
    y[end-1] = [lookup[d,r,m]-lookup[d,r,n] <= 9900000 for d,r,n,m in ids]
    x = np.column_stack([h,z])
    per = np.zeros(len(ids))
    null = np.zeros((len(ids),999))
    rng = np.random.default_rng(20261220)
    weights = {}
    for d in DEV + (['transfer'] if transfer else []):
        train = np.isin(bin_days,DEV) & (bin_days!=d)
        weights[d] = fit(h[train],y[train]),fit(x[train],y[train])
    for d in DEV + (LATER if transfer else []):
        w,v = weights[d if d in DEV else 'transfer']
        base = h@w
        common,extra = h@v[:-7],z@v[-7:]
        nll = lambda a: np.logaddexp(0,a)-a*y
        loss0,loss1 = nll(base),nll(common+extra)
        ix = np.flatnonzero(days==d)
        for i in ix:
            sl = slice(starts[i],end[i])
            per[i] = (loss0[sl]-loss1[sl]).sum()/np.log(2)
            sel = np.flatnonzero(z[sl].sum(1))+starts[i]
            if len(sel):
                # For each possible timing label, loss at each exposed bin.
                s = common[sel,None]+v[None,-7:]
                cost = np.logaddexp(0,s)-s*y[sel,None]
                col = z[sel].argmax(1)
                index = np.arange(len(sel))
                losses = cost[index[None,:],col[(index[:,None]+index)%len(sel)]].sum(1)
                null[i] = per[i] + (losses[0]-rng.choice(losses,999))/np.log(2)
            else:
                null[i] = per[i]
            if details and not delay:
                print('case',*ids[i],len(y[sl]),int(y[sl][-1]),loss0[sl].sum()/np.log(2),
                      loss1[sl].sum()/np.log(2),per[i])
        mask = bin_days==d
        print(d,len(ix),'bits',round(loss0[mask].sum()/len(ix)/np.log(2),5),
              round(loss1[mask].sum()/len(ix)/np.log(2),5),'gain',round(per[ix].mean(),6),
              'helped',sum(per[ix]>0),'age terms',np.round(v[-7:],3))
    for group in [DEV]+([LATER] if transfer else []):
        means = np.array([per[days==d].mean() for d in group])
        sims = np.mean([null[days==d].mean(0) for d in group],0)
        omit = (means.sum()-means)/(len(group)-1)
        print("delay",delay,"group",group,"gain",means.mean(),"omit",omit,
              "shifts >= actual",sum(sims>=means.mean()-1e-12),"mean",sims.mean())


if __name__ == '__main__':
    arg = argparse.ArgumentParser()
    arg.add_argument('d',type=Path)
    arg.add_argument('--transfer',action='store_true')
    arg.add_argument('--details',action='store_true')
    args = arg.parse_args()
    sets,block = read(args.d,args.transfer)
    for delay in (0,100000):
        score(sets,block,delay,args.transfer,args.details)
