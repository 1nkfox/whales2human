"""Bracket every cumulative directional score using integers and fractions.

T ticks per second for input, S per second after multiplying by the pace ratio.
Each score row uses the following additive fields.
0:4       lower/upper bounds for slope and absolute cue displacement
4:10      three coordinate slope intervals
10:OFF    five ordered timing perturbation intervals
OFF:...   12 fields per coordinate, then 4 suffix increments and a witness record.
The final witness fields are kept per trial for the missing-mark challenge.
"""
from collections import Counter, defaultdict
from csv import DictReader
from fractions import Fraction as F
from hashlib import sha256
from itertools import product, takewhile
from math import isqrt, lcm
from pathlib import Path
import sys


EARLY = '106a 114b 119b 061b 078a 085a 090b'.split()
LATE = '091b 097a 100b 115b 133b 134a 103a'.split()
ALT = {'106a':'106b','119b':'119a','078a':'078c','090b':'090a',
       '091b':'091a','100b':'100a','133b':'133a'}
S01 = '1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2'
S19A = '17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856'
T = 10**18
Q = 10**15
S = T*Q
H = 3*S//2
LEVELS = (100,1000,5000,10000,50000)  # microseconds


def table(path,pin):
    if not __debug__ or path.is_symlink() or path.stat().st_size>5000000:
        raise ValueError('Check flags and path')
    raw = path.read_bytes()
    if sha256(raw).hexdigest()!=pin:
        raise ValueError('Check source')
    return DictReader(raw.decode().splitlines())


def tick(value):
    v = F(value)*T
    assert v.denominator==1
    return v.numerator


def timing(a):
    t = 0
    marks = []
    for gap in takewhile(lambda x:x>0,a):
        t += gap
        marks.append(t)
    deadline = T*3//5
    late = not marks or marks[0]>deadline
    g = deadline if late else marks[0]
    waits = tuple(min(H,(marks[i]-g)*Q) if i<len(marks) else H for i in (1,2,3))
    return g,late,waits,tuple(i>=len(marks) for i in (1,2,3))


def examples(root):
    sections = defaultdict(set)
    for r in table(root/'S01/sperm-whale-dialogues.csv',S01):
        if r['REC'].startswith('sw061b'):
            sections[tick(r['TsTo'])].add(r['REC'])
    groups,ids = defaultdict(list),defaultdict(set)
    restored = 0
    for i,r in enumerate(table(root/'S19A/retagged.csv',S19A),2):
        tag,rec = r['Tag'][2:],r['REC']
        if r['Focal']=='1.0' and r['IDN']!='9999':
            ids[tag[:3]].add(r['IDN'])
        start = tick(r['TsTo'])
        if rec=='sw061b00':
            rec, = sections[start]
            restored += 1
        n = int(r['nClicks'])
        raw = [tick(r[f'ICI{j}']) for j in range(1,max(5,min(n,41)))]
        gaps = raw[:n-1]
        groups[tag,rec].append((start,i,start+sum(gaps),r['Whale'],r['guy_coda_type'],
                                n,gaps,timing(raw[:4])))
    assert restored==838
    bank = defaultdict(list)
    for (tag,_),seq in groups.items():
        seen = []
        for v in sorted(seq):
            t,role = v[0],v[3]
            own = [z for z in seen if z[3]==role]
            seen.append(v)
            if not own or not 0<t-own[-1][0]<=15*T or max(z[2] for z in own)>t-T//2:
                continue
            b = own[-1]
            a = max((z for z in seen if z[3]!=role and z[4]==b[4] and z[0]>=b[0]
                     and z[2]<=t-T//2),key=lambda z:(z[2],z[1]),default=None)
            if not a or (b[5]==a[5] and all(abs(x-y)<T//500 for x,y in zip(b[6],a[6]))):
                continue
            g0,late0,o,_ = b[7]
            g,late,y,missing = v[7]
            k = 3 if late0 or late else (0 if g*5<g0*4 else 2 if g*4>g0*5 else 1)
            terms = bracket(o,a[7][2],y,g,g0,k==3,missing) if tag[:3] in {u[:3] for u in LATE} else ()
            bank[tag].append((b[4],k,v[4]==b[4],terms+(v[1],)))
    return bank,ids


def product_limits(a,y,pace):
    # Independent enclosures of the two differences are conservative.
    data = [(a-p)*(y-q) for p in pace for q in pace]
    return min(data),max(data)


def ordered(a,y,pace,eps):
    # With censored entries fixed, enumerate vertices of the ordered wait box.
    box = [(max(0,t-eps),min(H,t+eps)) if t<H else (H,H) for t in y]
    cuts = {v for interval in box for v in interval}
    options = [[v for v in cuts if lo<=v<=hi] for lo,hi in box]
    votes = [tuple(sum(col) for col in zip(*(product_limits(x,t,p)
               for x,t,p in zip(a,z,pace)))) for z in product(*options) if z[0]<=z[1]<=z[2]]
    return tuple(map(max,zip(*votes)))


def bracket(o,a,y,g,g0,timeout,missing):
    n = Q if timeout else isqrt(g*Q**2//g0)
    m = n+int(not timeout and n*n*g0!=g*Q**2)
    assert timeout or n*n*g0<=g*Q**2<=m*m*g0
    pace = [(min(H,u//Q*n),min(H,u//Q*m)) if u<H else (H,H) for u in o]
    dims = [product_limits(v,t,p) for v,t,p in zip(a,y,pace)]
    slope = tuple(map(sum,zip(*dims)))
    lo = sum(max(0,l-x,x-h) for x,(l,h) in zip(a,pace))
    hi = sum(max(abs(l-x),abs(h-x)) for x,(l,h) in zip(a,pace))
    # Entries 0..3 are slope and the absolute-magnitude bounds. Three coordinate
    # intervals and five perturbation intervals follow.
    out = [*slope,lo,hi,*(v for pair in dims for v in pair),
           *(q for u in LEVELS for q in ordered(a,y,pace,u*(S//1000000)))]
    assert len(out)==OFF
    for x,t,(l,h),absent in zip(a,y,pace,missing):
        def square(z):
            return max(0,l-z,z-h)**2,max(abs(z-l),abs(z-h))**2
        assert h<H or l>=H, 'ambiguous cap'
        s = product_limits(x,t,(l,h))
        out.extend((*s,*square(x),*square(t),
                    *(s if t<H else (0,0)),
                    *(s if max(t,h,x)<H else (0,0)),
                    int(absent),int(t==H and not absent)))
    # Gains from a completion are linear in the change to Y with P held fixed.
    for suffix in (1,3):
        start = next((i for i in range(3-suffix,3) if missing[i]),3)
        floor = y[start-1] if start else 0
        for side in (0,1):
            # Lowering the first k unknown marks to the floor, leaving the rest at H.
            out.append(max((floor-H)*sum(a[i]-pace[i][side] for i in range(start,stop))
                           for stop in range(start,4)))
    # For single-mark thresholds, store the available motion and its signed slope.
    out.extend((H-y[1] if missing[2] else 0,pace[2][0]-a[2],pace[2][1]-a[2]))
    return tuple(out)


def fitted(train):
    stats = Counter()
    wins = Counter()
    for kind,k,repeats,_ in train:
        for index in (None,kind,(kind,k)):
            stats[index] += 1
            wins[index] += repeats
    def p(kind,k):
        group = kind if stats[kind] else None
        base = F(wins[group]+1,stats[group]+2)
        return (wins[kind,k]+5*base)/(stats[kind,k]+5)
    return p


OFF = 10+2*len(LEVELS)


def optimum(values,ordered):
    # Maximize sum(2 A w - B w²) for 0 <= w <= 1, pooling violations if ordered.
    # This maximization is increasing in A and decreasing in B.
    def weight(a,b):
        if a<=0:
            return F(0)
        return F(a,b) if a<b else F(1)
    groups = []
    for a,b in values:
        groups.append((a,b))
        while ordered and len(groups)>1 and weight(*groups[-2])>weight(*groups[-1]):
            u,v = groups.pop()
            c,d = groups.pop()
            groups.append((u+c,v+d))
    return sum((2*a-b*weight(a,b))*weight(a,b) for a,b in groups)


def separate(score):
    rows = [score[k] for k in sorted(score)]
    ordered_gain = []
    free_gain = []
    baseline = []
    censored = []
    for j in range(3):
        i = OFF+12*j
        for group,order in ((ordered_gain,True),(free_gain,False)):
            group.append([optimum(((r[i+k],r[i+3-k]) for r in rows),order) for k in (0,1)])
        baseline.append([sum(r[i+4+k] for r in rows) for k in (0,1)])
        for k in (6,8):
            # A tail with no remaining terms contributes zero.
            censored.append([max(sum(r[i+k+d] for r in rows[z:]) for z in range(len(rows)))
                             for d in (0,1)])
    output = []
    for group in (ordered_gain,free_gain):
        for which in ((0,),(1,),(2,),(0,1,2)):
            output.append([sum(group[j][k] for j in which)/sum(baseline[j][1-k] for j in which)
                           for k in (0,1)])
    return output+censored


def critical(score,options):
    # For each threshold compare the most favorable k changes to its original sum.
    result = []
    for mode in (0,1):
        need = []
        for side in (0,1):
            best = None
            initial = 0
            choices = []
            for p in sorted(score,reverse=True):
                initial += score[p][side]
                choices.extend(v[2*mode+side] for v in options[p] if v[2*mode+side]>0)
                total = initial
                for rank,v in enumerate(sorted(choices,reverse=True),1):
                    total += v
                    if total>0:
                        if best is None or rank<best:
                            best = rank
                        break
            need.append(best)
        assert need[0]==need[1], 'count ambiguous at this precision'
        result.append(need[0])
    return tuple(result)


def witness(score,options):
    # Smallest movement of one fifth wait, sufficient under one nonempty upper tail.
    bounds = []
    scheduled = []
    for side in (0,1):
        choices = []
        best = []
        base = 0
        total = F()
        improvements = [[],[]]
        for p in sorted(score,reverse=True):
            terms = score[p]
            base += terms[side]
            choices.extend(options[p])
            for row in choices:
                if row[side]+base>0:
                    shift = F(-base,row[5+side])
                    assert 0<shift<row[4]
                    best.append((shift/S,row[7],p,(row[4]-shift)/S))
            # Fixed 7% times p. Directional positivity need not rescue this update.
            w = F(7,100)*p
            square = sum(terms[OFF+12*j+3-side] for j in range(3))
            total += 2*w*terms[side]-w*w*square
            for k,items in enumerate(improvements):
                items.extend(2*w*r[2*k+side] for r in options[p] if r[2*k+side]>0)
        bounds.append(min(best))
        ranks = []
        for items in improvements:
            value = total
            rank = 0
            for v in sorted(items,reverse=True):
                if value>0:
                    break
                value += v
                rank += 1
            ranks.append(rank if value>0 else None)
        scheduled.append(tuple(ranks))
    assert bounds[1][0]<=bounds[0][0] and scheduled[0]==scheduled[1]
    return bounds[1][0],bounds[0][0],bounds[0][1:],scheduled[0]


def certify(bank,ids,training,testing,exclude):
    score = defaultdict(Counter)
    options = defaultdict(list)
    days = [t for t in testing if bank[t]]
    den = lcm(*(len(bank[t]) for t in days))
    for day in days:
        train = [r for t in training if not exclude or ids[t[:3]].isdisjoint(ids[day[:3]])
                 for r in bank[t]]
        p = fitted(train)
        for kind,k,repeats,terms in bank[day]:
            weight = den//len(bank[day])
            level = p(kind,k)
            tally = score[level]
            options[level].append((*(weight*v for v in terms[-8:-4]),terms[-4],
                                   weight*terms[-3],weight*terms[-2],terms[-1]))
            assert len(terms)==OFF+36+8
            for j,x in enumerate(terms[:OFF+36]):
                tally[j] += weight*x
    size = 3*len(days)*den*S*S
    margins = []
    cumulative = Counter()
    for p in sorted(score,reverse=True):
        cumulative.update(score[p])
        lo,hi,a,b = (cumulative[j] for j in range(4))
        assert lo<=hi<0 and 0<a<=b
        # Times in seconds. Divide by the common evaluation weights only here.
        margins.append((F(lo,size),F(hi,size),F(-hi,b*S),F(-lo,a*S),
                        *(F(cumulative[j],size) for j in range(4,10+len(LEVELS)*2))))
    best = [min(v) if j in (2,3) else max(v) for j,v in enumerate(zip(*margins))]
    return best,separate(score),critical(score,options),witness(score,options)


def self_test():
    assert timing([T*3//5,0,T])[1:]==(False,(H,H,H),(True,True,True))
    assert timing([T*3//5+1,T,T,T])[1]
    # Explicit enumeration as a check on the ordered-box vertex optimization.
    y = (3,5,7)
    for a in ((1,7,9),(3,2,1),(10,9,2)):
        pace = ((2,2),(4,4),(6,6))
        lo,hi = ordered(a,y,pace,3)
        example = max(sum((x-p[0])*(t-p[0]) for x,t,p in zip(a,z,pace))
                      for z in product(*(range(v-3,v+4) for v in y)) if z[0]<=z[1]<=z[2])
        assert lo==example==hi
    assert optimum([(1,1),(0,1)],True)==F(1,2)
    assert optimum([(1,1),(0,1)],False)==1
    assert optimum([(-1,1),(-1,1)],True)==0


def main(root):
    self_test()
    bank,ids = examples(root)
    def variants(tags):
        return list(product(*[(d,ALT[d]) if d in ALT else (d,) for d in tags]))
    train,tests = variants(EARLY),variants(LATE)
    assert [sum(len(bank[d]) for d in tags) for tags in
            (train[0],tests[0],train[-1],tests[-1])]==[490,110,465,67]
    for sub in (False,True):
        panels,split,counts,examples_seen = zip(*(certify(bank,ids,a,b,sub) for a,b in product(train,tests)))
        assert len(panels)==128
        print('exclude known wearers',sub)
        print('fewest fifth or suffix changes',counts[0],Counter(counts))
        l,h,(line,p,room),rank = examples_seen[0]
        print('single fifth primary',float(l),float(h),line,p,'room',float(room),'fixed',rank)
        print('range',float(min(v[0] for v in examples_seen)),float(max(v[1] for v in examples_seen)),
              'lines',Counter(v[2][0] for v in examples_seen),'fixed',Counter(v[3] for v in examples_seen))
        for k,name in enumerate(['full','box seconds','third','fourth','fifth',*LEVELS]):
            intervals = [(v[2*k],v[2*k+1]) for v in panels]
            assert all(l<=h for l,h in intervals)
            print(name,'primary',list(map(float,intervals[0])),
                  'range',float(min(l for l,h in intervals)),float(max(h for l,h in intervals)),
                  'positive',sum(l>0 for l,h in intervals),
                  'uncertain',sum(l<=0<=h and (l or h)!=0 for l,h in intervals))
        for j,vals in enumerate(zip(*split)):
            assert all(l<=h for l,h in vals)
            pos = sum(l>0 for l,h in vals)
            assert all(l>0 or h<=0 for l,h in vals)
            if j<8:
                print('gain',('ordered' if j<4 else 'free'),(3,4,5,'combined')[j%4],
                      'primary',list(map(float,vals[0])),'range',
                      float(min(l for l,h in vals)),float(max(h for l,h in vals)),'positive',pos)
            else:
                print('direction',(j-8)//2+3,'exclude',('target cap','any cap')[j%2],
                      'primary',vals[0][0]>0,'positive',pos)
    for tags in (tests[0],tests[-1]):
        for j in range(3):
            terms = [v for tag in tags for *_,v in bank[tag]]
            print('missing and late',tags[0],j+3,len(terms),
                  [sum(v[OFF+12*j+k] for v in terms) for k in (10,11)])
    print('All nonempty upper tails strictly negative on original three waits')


if __name__=='__main__':
    main(Path(sys.argv[1]))
