"""Two binary controls for the continuation forecast. No new data."""
from collections import defaultdict
from pathlib import Path
from runpy import run_path
import sys
from typing import NamedTuple

import numpy as np


cal = run_path(str(Path(__file__).with_name('continuation_calibration.py')))
api = cal['api']


def fast(c):
    return int(5*api['issue'](c)[0]<=api['SEC'])


def quick(c):
    return int(api['waits'](c)[0][0]<=.2)


class Record(NamedTuple):
    i: int
    truth: int
    typ: str
    m: int
    ratio: int
    cue: tuple
    other_agrees: int

    def keys(self):
        return [(self.typ,self.ratio), (self.typ,self.m),
                (self.typ,self.m,self.ratio), (self.typ,self.m,self.ratio,self.cue)]


def collect(e,j):
    prior = quick(e.b)
    a = quick(e.a)
    m = int(fast(e.target)==(prior if j else fast(e.b)))
    truth = int(quick(e.target)==prior if j else e.target.typ==e.b.typ)
    return Record(e.target.i,truth,e.b.typ,m,api['bucket'](e),(fast(e.a),a),int(a==prior))


def forecast(training,test):
    tables = [defaultdict(list) for _ in range(4)]
    types = defaultdict(list)
    for r in training:
        types[r.typ].append(r.truth)
        for t,k in zip(tables,r.keys()):
            t[k].append(r.truth)
    subset = [r.truth for r in training]
    out = []
    skipped = np.zeros(5,dtype=int)
    for r in test:
        source = types[r.typ] or subset
        skipped[0] += not types[r.typ]
        p0 = (1+sum(source))/(2+len(source))
        values = [1.,r.m,p0]
        for j,(t,k) in enumerate(zip(tables,r.keys())):
            y = t[k]
            parent = p0 if j<2 else values[-1]
            values.append((sum(y)+5*parent)/(len(y)+5))
            skipped[j+1] += not y
        z = values[5]
        forecasts = values+[z+.07*(r.other_agrees-z)]
        out.append([(x-r.truth)**2 for x in forecasts]+[
            (r.truth-z)*(r.other_agrees-z), (r.other_agrees-z)**2])
    return np.array(out),skipped


def compare(mean,wait):
    yes,m,p0,p,c,b,a,fixed,num,den = mean
    gains = [p0-c,c-p,c-b,b-a]
    if wait:
        w = np.clip(num/den,0.,1.) if den else 0.
        gains.extend([b-fixed,2*w*num-w*w*den,w])
        assert gains[-2]+1e-12>=max(gains[-3],0)
    return gains


def selftest():
    test = Record(99,0,'t',1,0,(0,1),1)
    train = [test._replace(truth=1,ratio=1),test._replace(m=0),test._replace(cue=(1,1))]
    a,miss = forecast(train,[test])
    assert np.array_equal(miss,[0,0,0,0,1])
    c = (1+5*.4)/7
    b = 5*c/6
    assert np.allclose(a[0,:8]**.5,[1,1,.4,2/7,c,b,b,b+.07*(1-b)])
    a,miss = forecast(train,[test._replace(typ='z')])
    assert miss.all() and np.allclose(a[0,2:7],.4**2)


def main(root):
    selftest()
    _,groups,names = api['build'](root)
    dev = cal['choices'](api['DEV'])
    later = cal['choices'](api['LATER'])
    for j in (0,1):
        print('target',('label','wait')[j])
        print('losses yes, M, p0, p, C, B, A, [fixed]')
        print('gains C over p0, p over C, B over C, A over B, [fixed and best over B, best weight]')
        byday = {t:[collect(e,j) for e in es] for t,es in groups.items()}
        runs = defaultdict(list)
        for exclude in [False,True]:
            for i,train in enumerate(dev):
                for test in [train]+later:
                    panel = 'earlier' if train==test else 'later'
                    detailed = not exclude and ((train==dev[0] and test in (dev[0],later[0]))
                                                or (train==dev[-1] and test in (dev[-1],later[-1])))
                    if detailed:
                        print('study',panel,i)
                    missing = np.zeros(5,dtype=int)
                    series = []
                    for t in test:
                        if not byday[t]:
                            continue
                        ref = [r for d in train if d[:3]!=t[:3] and
                               (not exclude or names[d[:3]].isdisjoint(names[t[:3]])) for r in byday[d]]
                        risk,counts = forecast(ref,byday[t])
                        series.append(risk)
                        missing += counts
                        if detailed:
                            print('day',t,len(risk),sum(r.truth for r in byday[t]),api['fmt'](compare(risk.mean(0),j)))
                            if panel=='later' and i==0:
                                for r,v in zip(byday[t],risk):
                                    if r.m!=r.truth:
                                        print('M missed',r.i,r.m,r.truth,api['fmt'](v[4:7]))
                    daily = np.array([v.mean(0) for v in series])
                    main_risk = daily.mean(0)
                    gains = compare(main_risk,j)
                    if detailed:
                        print('losses',api['fmt'](main_risk[:7+j]))
                        print('unsupported p0 p C B A',*missing)
                        print('gains',api['fmt'](gains))
                    runs[panel,'exclude' if exclude else 'main'].append(gains)
                    if not exclude:
                        runs[panel,'pooled'].append(compare(np.concatenate(series).mean(0),j))
                        for v in daily:
                            runs[panel,'omit'].append(compare((daily.sum(0)-v)/(len(daily)-1),j))
        for (panel,kind),rows in runs.items():
            a = np.array(rows)
            print('summary',panel,kind,len(a))
            print('min',api['fmt'](a.min(0)))
            print('max',api['fmt'](a.max(0)))
            print('positive',*(a>1e-12).sum(0))


if __name__=='__main__':
    main(Path(sys.argv[1]))
