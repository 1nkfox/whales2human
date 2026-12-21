"""Verify every cell using sorted rank sums and the discrete CDF of a maximum."""
from collections import Counter, defaultdict
from csv import reader
from datetime import datetime
from decimal import Decimal
from fractions import Fraction as F
from hashlib import sha256
from pathlib import Path
from statistics import mean
import sys

SOURCES = [
    ("S782M","67148f6eed6d8373755eabe9409941e4fc033d34c365949d3a77897f5ebe2d71"),
    ("S02","96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf"),
]


def measure(triples):
    n = len(triples)
    edges = n*(n-1)//2
    r,s = Counter(),Counter()
    for i,(a,b,c) in enumerate(triples):
        for u,v,w in triples[:i]:
            r[abs(u-a)] += 1
            s[abs(v-b)] += 1
    acc = left = right = 0
    for stamp in sorted(r.keys() | s.keys()):
        old = left*right
        left += r[stamp]
        right += s[stamp]
        acc += (left*right-old)*stamp
    assert left == right == edges
    def mad(v):
        return F(sum((2*i+1-n)*t for i,t in enumerate(sorted(v))),edges*10**6)
    data = zip(*[(a,b,a+b,a+b+c) for a,b,c in triples])
    return [mad(v) for v in data] + [F(acc,edges*edges*10**6)]


def read(path,src):
    groups = defaultdict(list)
    with path.open(encoding="utf-8-sig") as f:
        table = reader(f)
        next(table)
        for r in table:
            if src=="S782M":
                if r[4]!="4":
                    continue
                day = datetime.strptime(r[18],"%m/%d/%Y").date()
                area, unit, label, g = r[3],r[1],r[22],r[6:9]
            else:
                if r[10]!="4":
                    continue
                try:
                    day = datetime.strptime(r[6],"%Y-%m-%d").date()
                except ValueError:
                    continue
                area, unit, label, g = r[4],r[3],r[2],r[12:15]
            assert all(x not in ("","NA","#N/A") for x in (area,unit,label))
            ticks = tuple(int(Decimal(x)*10**9) for x in g)
            assert min(ticks)>0
            for k in ("*",label):
                groups[day.year,str(day),area,unit,k].append(ticks)
    return {k:v for k,v in groups.items() if len(v)>1}


def summarize(rows):
    for keep in (4,3,1,0):
        layers = defaultdict(list)
        for key,v in rows.items():
            layers[key[:keep]].append(v)
        rows = {k:list(map(mean,zip(*v))) for k,v in layers.items()}
    print([round(float(x),8) for x in rows[()]])


with Path(sys.argv[3]).open() as f:
    table = reader(f,delimiter="\t")
    next(table)
    source = list(table)
    check = {tuple(row[:5]):row[5:] for row in source}
    assert len(check)==len(source)
for (src,digest),name in zip(SOURCES,sys.argv[1:3]):
    path = Path(name)
    assert sha256(path.read_bytes()).hexdigest()==digest
    results = {True:{},False:{}}
    for key,rows in read(path,src).items():
        score = measure(rows)
        n,*saved = check.pop((src,*key[1:]))
        assert int(n)==len(rows) and len(saved)==len(score)
        assert max(abs(float(x)-float(y)) for x,y in zip(score,saved))<1e-9
        results[key[-1]!="*"][key] = score
    for flag,z in results.items():
        print(src,"typed",flag,len(z),"cells")
        summarize(z)
    # Post hoc sensitivity to exact timing repetitions within typed cells.
    unique = {k: sorted(set(v)) for k,v in read(path,src).items() if k[-1]!="*"}
    subset = {k:measure(rows) for k,rows in unique.items() if len(rows)>1}
    print(src,"post hoc unique timings",len(subset),"cells",len({k[0] for k in subset}),"years")
    summarize(subset)
assert not check
