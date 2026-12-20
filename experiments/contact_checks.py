"""Independent identity calculation and condition checks. See contact-guards.md."""
from itertools import combinations
from pathlib import Path
import sys

import numpy as np
import pandas as pd
from scipy.spatial.distance import cdist

G = ["ICI1","ICI2","ICI3","ICI4"]
TYPES = ["5R1", "1+1+3"]
D, HIST, OUT = map(Path, sys.argv[1:])
h = pd.read_csv(HIST, nrows=4930, dtype={"IDN":str})
z = h[h.IDN.str.fullmatch(r"[0-9]{4}", na=False) & h.Unit.notna() &
      h.nClicks.eq(5) & (h[G] > 0).all(axis=1)].copy()
z = z[z.groupby(["Date", *G]).IDN.transform("nunique").eq(1)]
z = z[z.CodaType.isin(TYPES)].reset_index(drop=True)
z["date"] = pd.to_datetime(z.Date,format="%d/%m/%Y")
ids = z.IDN.to_numpy()
gaps = z[G].to_numpy()


def shape(v):
    return np.log(v/v.sum(axis=-1, keepdims=True))


def compare(patterns, a, b, test):
    first = patterns[:, a].mean(axis=1, keepdims=True)
    second = patterns[:, b].mean(axis=1, keepdims=True)
    return (np.sign(((patterns[:, test]-second)**2).sum(axis=-1) -
                    ((patterns[:, test]-first)**2).sum(axis=-1))+1)/2


def folds(kind, how):
    sub = z[z.CodaType == kind]
    for (date, unit), group in sub.groupby(["date","Unit"]):
        library = sub[(sub.Unit==unit) & (sub.date!=date)]
        if how == "earlier":
            library = library[library.date < date]
        if how == "different_year":
            library = library[library.date.dt.year != date.year]
        train = {k: v.index.to_numpy() for k,v in library.groupby("IDN")
                 if len(v)>=3 and (how!="two_dates" or v.date.nunique()>=2)}
        keep = sorted(set(train).intersection(group.IDN))
        yield date, unit, group, keep, train


primary = pd.read_csv(OUT/"identity.csv", dtype={"caller":str,"rival":str})
primary = primary[primary.both==1].set_index(["code","rival"])
y = shape(gaps)[None]
rng = np.random.default_rng(311)
jittered = shape(gaps[None]+np.diff(rng.uniform(-.001,.001,(500,len(z),5)),axis=-1))
rows = []
total = 0
for kind in TYPES:
    for how in ["main","earlier","different_year","two_dates"]:
        tests = []
        for date, unit, group, keep, train in folds(kind,how):
            if len(keep) == 3 and how == "main":
                centers = np.array([y[0,train[k]].mean(axis=0) for k in keep])
                test = group[group.IDN.isin(keep)]
                nearest = np.argmin(cdist(y[0,test.index], centers),axis=1)
                acc = (test.IDN == np.asarray(keep)[nearest]).groupby(test.IDN).mean()
                print("three", kind, str(date.date()), acc.to_dict(), acc.mean())
            for a,b in combinations(keep,2):
                checks = []
                for i,j in [(a,b),(b,a)]:
                    test = group.index[group.IDN==i].to_numpy()
                    def run(p):
                        return compare(p,train[i],train[j],test)
                    result = run(y)
                    checks.append(result.mean())
                    if how != "main":
                        continue
                    full = run(np.log(gaps)[None])
                    dur = run(np.log(gaps.sum(axis=1,keepdims=True))[None])
                    for k,t in enumerate(test):
                        base = primary.loc[(z.at[t,"codaNUM2018"],j)]
                        assert [full[0,k], dur[0,k], result[0,k]] == list(base[["full","duration","shape"]])
                    total += len(test)
                    variants = [run(y[:,:,k:k+1]).mean() for k in range(4)]
                    rounded = [run(shape(np.rint(gaps/scale))[None]).mean() for scale in [.001,.005]]
                    rows.append([kind, str(date.date()), unit, a+"-"+b, i, len(test), result.mean(),
                                 *variants, *rounded, *run(jittered).mean(axis=1)])
                tests.append((date,np.mean(checks)))
        summary = pd.DataFrame(tests,columns=["date","score"]).groupby("date").score.mean()
        print(kind,how,len(tests),"pair days",len(summary),"dates",summary.mean())
assert total == len(primary)
print("verified",total,"test/rival decisions")
cols = ["kind","day","unit","pair","caller","n","shape","g1","g2","g3","g4","ms1","ms5"]
t = pd.DataFrame(rows,columns=cols+list(range(500)))
t[cols].to_csv(OUT/"caller-scores.csv",index=False)
u = t.groupby(["kind","day","unit","pair"])[cols[6:]+list(range(500))].mean()
target = u.loc["5R1"].reset_index()
def score(v):
    return v.groupby("day").shape_score.mean().mean()
target["shape_score"] = target["shape"]
print(target[["day","pair","shape","g1","g2","g3","g4"]].to_string(index=False))
daily = target.groupby("day")[cols[6:]+list(range(500))].mean()
print("by day", daily[cols[6:]].to_string())
print(daily[cols[6:]].mean())
print("jitter 2.5/50/97.5th",np.percentile(daily[list(range(500))].mean(),[2.5,50,97.5]))
print("drop largest pair",score(target[target.pair!="5562-6058"]))
for x in sorted(t[t.kind=="5R1"].caller.unique()):
    print("drop",x,score(target[~target.pair.str.contains(x)]))
print("common support",u.loc["5R1"].index.intersection(u.loc["1+1+3"].index))
for x in ["5562","6058","6035","5979","5987"]:
    med = np.median(np.exp(y[0,(ids==x) & (z.CodaType=="5R1")]),axis=0)
    print("shares", x,med.round(5))
