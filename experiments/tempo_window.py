"""Audit what an overlap condition selects. No role identification from audio."""
from collections import Counter, defaultdict
from csv import DictReader
from dataclasses import dataclass
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
import sys

import numpy as np


DEV = '106a 114b 119b 061b 078a 085a 090b'.split()
LATE = '091b 097a 100b 115b 133b 134a 103a'.split()
OTHER = dict(zip('106a 119b 078a 090b 091b 100b 133b'.split(),
                 '106b 119a 078c 090a 091a 100a 133a'.split()))
S19 = '17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856'
S01 = '1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2'
SEC = 10**18


def read(path,key):
    if not __debug__ or path.is_symlink() or path.stat().st_size>5000000:
        raise ValueError('Check input or flags')
    raw = path.read_bytes()
    if sha256(raw).hexdigest()!=key:
        raise ValueError('Unexpected table')
    return DictReader(raw.decode().splitlines())


def tick(v):
    x = Decimal(v)*SEC
    assert x==int(x)
    return int(x)


@dataclass(frozen=True)
class Call:
    line: int
    start: int
    role: str
    kind: str
    count: int
    gaps: tuple

    @property
    def d(self):
        return sum(self.gaps)

    @property
    def end(self):
        return self.start+self.d

    def suspect(self):
        return self.count!=len(self.gaps)+1 or min(self.gaps,default=0)<=0

    def same(self,x):
        return self.count==x.count and all(abs(i-j)<SEC//500 for i,j in zip(self.gaps,x.gaps))


def dataset(root,repair):
    names = defaultdict(list)
    for x in read(root/'S01/sperm-whale-dialogues.csv',S01):
        if x['REC'].startswith('sw061b'):
            names[tick(x['TsTo'])].append(x['REC'])
    groups = defaultdict(list)
    assigned = Counter()
    for i,x in enumerate(read(root/'S19A/retagged.csv',S19),2):
        n = int(x['nClicks'])
        c = Call(i,tick(x['TsTo']),x['Whale'],x['guy_coda_type'],n,
                 tuple(tick(x['ICI'+str(j)]) for j in range(1,min(n,41))))
        assert c.kind and 'noise' not in c.kind.lower()
        tag,rec = x['Tag'][2:],x['REC']
        if repair and rec=='sw061b00':
            assert tag=='061b'
            rec, = set(names[c.start])
            assigned[rec] += 1
        groups[tag,rec].append(c)
    if repair:
        print('restored',assigned)
    print('suspect',sum(c.suspect() for g in groups.values() for c in g))
    return groups


@dataclass(frozen=True)
class Trial:
    tag: str
    u: Call
    v: Call
    p: Call
    f: Call | None
    prior: tuple
    ready: bool

    def window(self,rule):
        if rule=='start':
            return self.ready
        if self.u.kind!=self.v.kind:
            return False
        if rule=='repeat':
            return True
        if not self.f or self.f.same(self.v):
            return False
        lag = self.f.start-self.v.start
        if rule=='original':
            return lag<self.v.d
        scale,n = rule
        return 4*lag<n*(self.u.d if scale=='old' else SEC)

    def inputs(self):
        m = (self.u.d-sum(c.d for c in self.prior)/len(self.prior))/SEC if self.prior else 0
        return [1,m,self.u.d/SEC,(self.p.d-self.u.d)/SEC,
                (self.f.d-self.u.d)/SEC if self.f else float('nan')]


def candidates(groups):
    by_tag = defaultdict(list)
    for (tag,rec),group in groups.items():
        prev = defaultdict(list)
        for v in sorted(group,key=lambda x:(x.start,x.line)):
            own = prev[v.role]
            own.append(v)
            if len(own)==1:
                continue
            u = own[-2]
            if not 0<v.start-u.start<=15*SEC:
                continue
            recent = tuple(a for a in own[:-2] if a.kind==u.kind and u.start-a.start<=60*SEC)[-3:]
            p = max((x for x in group if x.role!=u.role and x.kind==u.kind
                     and x.start>=u.start and x.end<=v.start-SEC//2),
                    key=lambda x:(x.end,x.line),default=None)
            if p is None or u.same(p):
                continue
            f = min((x for x in group if x.role==p.role and x.kind==u.kind and x.start>=v.start),
                    key=lambda x:(x.start,x.line),default=None)
            by_tag[tag].append(Trial(tag,u,v,p,f,recent,
                                      all(c.end<=v.start-SEC//2 for c in own[:-1])))
    return by_tag


def matrices(train,test,n):
    means = defaultdict(list)
    for r in train:
        means[r.u.kind].append(r.u.d)
    means = {k:sum(v)/len(v)/SEC for k,v in means.items()}
    def xy(rows):
        matrix = np.array([r.inputs()[:n] for r in rows])
        matrix[:,2] -= [means.get(r.u.kind,r.u.d/SEC) for r in rows]
        return matrix,np.array([(r.v.d-r.u.d)/SEC for r in rows])
    return xy(train),xy(test)


def fit(x,y):
    beta,_,rank,_ = np.linalg.lstsq(x,y,rcond=None)
    if rank!=x.shape[1]:
        raise ArithmeticError('singular fit')
    return beta


def delta(rows):
    if len(rows)<15:
        return None
    (x,y),_ = matrices(rows,rows,5)
    try:
        beta = fit(x,y)
    except ArithmeticError:
        return None
    return float(beta[3]-beta[4])


def predictive(train,test,ctrl):
    folds = []
    for tag in sorted({z.tag for z in test}):
        rows = [z for z in test if z.tag==tag]
        known = [z for z in train if z.tag!=tag]
        (x,y),(a,b) = matrices(known,rows,5 if ctrl else 4)
        errs = [b]
        for col in ([0,1,2],[0,1,2,3])+(([0,1,2,4],) if ctrl else ()):
            errs.append(b-a[:,col]@fit(x[:,col],y))
        folds.append((tag,rows,np.stack(errs,axis=1)))
    return folds


def sample(bank,tags,rule):
    return [r for tag in tags for r in bank[tag] if r.window(rule)]


def score(train,test,ctrl,verbose):
    fs = predictive(train,test,ctrl)
    if not fs:
        return
    for power in (2,1):
        loss = [abs(e)**power for _,_,e in fs]
        means = np.array([a.mean(axis=0) for a in loss])
        avg = means.mean(axis=0)
        print('MSE' if power==2 else 'MAE',len(fs),avg.round(9).tolist(),
              'gain vs history, repeat',np.round(1-avg[2]/avg[[1,0]],8).tolist())
        if not verbose:
            continue
        omitted = []
        removed = []
        for (tag,rows,_),ll,m in zip(fs,loss,means):
            other = means.sum(axis=0)-m
            if len(fs)>1:
                omitted.append((1-other[2]/other[1],tag))
            if len(ll)>1:
                er = other+(ll.sum(axis=0)-ll)/(len(ll)-1)
                removed.extend((1-v[2]/v[1],r.v.line) for v,r in zip(er,rows))
            elif len(fs)>1:
                removed.append((1-other[2]/other[1],rows[0].v.line))
            if power==2:
                print(tag,len(rows),m.round(8).tolist())
        if omitted:
            print('omit date',min(omitted),max(omitted),'omit test',min(removed),max(removed))


def footprint(rows):
    for sub in (rows,[r for r in rows if r.v.role=='1']):
        for ms in (0,10,50):
            for rank in (0,1,-1):
                counts = Counter()
                for r in sub:
                    if rank==1 and not r.f.gaps:
                        continue
                    t = [r.f.start,r.f.start+sum(r.f.gaps[:1]),r.f.end][rank]
                    before = t-ms*SEC//1000-r.v.start
                    count = sum(sum(r.v.gaps[:j])<before for j in range(len(r.v.gaps)+1))
                    counts[count] += 1
                print('before',len(sub),ms,rank,sorted(counts.items()),
                      'b1 ended',sum(r.v.end+ms*SEC//1000<r.f.end for r in sub))


def audit(bank,dev,test,detail=True):
    rules = ['original',('old',4),'repeat','start']
    if detail:
        rules += [('old',i) for i in (2,3,5)]+[('fixed',i) for i in (2,4,6)]
    for tags in (dev,test):
        old,new = [sample(bank,tags,rule) for rule in rules[:2]]
        print('original only and replacement only',
              [[r.v.line for r in a if r not in b] for a,b in [(old,new),(new,old)]])
        common = [r for r in old if r in new]
        print('intersection',len(common),delta(common))
        for tag in sorted({z.tag for z in old+new}):
            print('slope omit',tag,*(delta([r for r in group if r.tag!=tag]) for group in (old,new)))
        for rule in rules:
            train,rows = (sample(bank,t,rule) for t in (dev,tags))
            ctrl = isinstance(rule,tuple) or rule=='original'
            bad = sorted({c.line for r in rows for c in
                          (r.u,r.v,r.p,*r.prior,*([r.f] if ctrl else [])) if c.suspect()})
            print('panel',tags[0],rule,len(rows),'suspect',bad,
                  'slope',delta(rows) if ctrl else None,
                  'after',sum(z.f.start>=z.v.end for z in rows) if ctrl else None)
            if rule in rules[:4]:
                score(train,rows,ctrl,detail and rule=='start')
            if rule=='original' and detail:
                footprint(rows)
                if tags==DEV:
                    assert len(rows)==164 and abs(delta(rows)+.03858)<1e-5
                    assert sum(abs(z.v.d-z.p.d)<abs(z.v.d-z.f.d) for z in rows)==84


def main(root):
    bank = candidates(dataset(root,False))
    audit(bank,DEV,LATE)
    audit(bank,*[[OTHER.get(t,t) for t in tags] for tags in (DEV,LATE)],detail=False)
    fixed = candidates(dataset(root,True))
    for rule in ('original',('old',4),'repeat','start'):
        a,b = [sample(k,DEV,rule) for k in (bank,fixed)]
        print('REC changes',rule,len(set(a)^set(b)))
        if set(a)!=set(b):
            score(b,b,rule in ('original',('old',4)),False)


if __name__=='__main__':
    main(Path(sys.argv[1]))
