"""Rolling global rejection on named S01 calls."""
import csv
from collections import Counter, defaultdict
from datetime import datetime
from itertools import groupby
from math import dist
from hashlib import sha256
from pathlib import Path
from statistics import mean, median
import sys

here = Path(__file__).resolve().parent
root = Path(sys.argv[1])
s = root/'S01/DominicaCodas.csv'
assert sha256(s.read_bytes()).hexdigest()=='53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45'
def write(label,records):
    with (here/f'id-newreject-{label}.csv').open('w',newline='') as f:
        writer = csv.DictWriter(f,fieldnames=records[0],lineterminator='\n')
        writer.writeheader()
        writer.writerows(records)

rows = []
copies = Counter()
with s.open(encoding='utf-8-sig') as file:
    for r in csv.DictReader(file):
        d = datetime.strptime(r['Date'].replace('-','/'),'%d/%m/%Y').date()
        n = int(r['nClicks'])
        g = tuple(round(float(r[f'ICI{i}'] or 0),4) for i in range(1,n)) if 3<=n<=10 else ()
        copies[d,g]+=1
        rows.append((d,n,r['CodaType'].upper(),r['Unit'],r['IDN'],round(float(r['Duration']),4),g))


def center(v):
    return tuple(map(mean,zip(*v)))


def known(w):
    return len(w)==4 and w.isdigit() and int(w)>0
batches = defaultdict(lambda:defaultdict(list))
for d,n,t,u,w,length,g in rows:
    if (g and min(g)>0 and length>0 and copies[d,g]==1 and len(u)==1 and u.isalpha()
            and known(w) and t and 'NOISE' not in t):
        batches[d][u,t,n].append((w,(tuple(i/sum(g) for i in g),(length,))))
history = defaultdict(lambda:defaultdict(list))
first = {}
for d,n,t,u,w,length,g in rows:
    first[w] = min(d,first.get(w,d))


def measure(x, templates):
    if len(templates)<2:
        return None
    ranked = sorted((dist(x,v),i) for i,v in templates.items())
    raw, winner = ranked[0]
    if ranked[1][0]-raw <= 1e-12:
        return None
    radius = min(dist(templates[winner],v) for h,v in templates.items() if h!=winner)/2
    if radius>0:
        return winner,raw,raw/radius


calibration = defaultdict(list)
queries = []
for d,batch in sorted(batches.items()):
    updates = defaultdict(list)
    for (u,t,n),calls in batch.items():
        ref = history[t,n]
        templates = {i:center(group) for i,group in ref.items()}
        prior = calibration[t,n]
        dates = {z[0] for z in prior}
        assert not dates or max(dates)<d
        ready = len(dates)>=2
        a,b = [median(z[j] for z in prior) if ready else None for j in (1,2)]
        for w,(x,_) in calls:
            score = measure(x,templates)
            winner,raw,relative = score or ('',None,None)
            gate = int(bool(score and relative<1))
            common = int(bool(score and ready))
            use_raw = int(common and raw<=a)
            use_rel = int(common and relative<=b)
            status = 'known' if w in ref else 'first' if first[w]==d else 'other'
            queries.append(dict(day=d,kind=t,n=n,unit=u,name=w,status=status,
                                templates=len(ref),winner=winner,raw=raw,relative=relative,
                                past_dates=len(dates),past_calls=len(prior),raw_limit=a,
                                relative_limit=b,common=common,gate=gate,raw_rule=use_raw,
                                relative_rule=use_rel,gate_raw=gate*use_raw,gate_relative=gate*use_rel))
            if score and w in ref:
                updates[t,n,w].append((x,(d,raw,relative)))
            else:
                updates[t,n,w].append((x,None))
    for (t,n,w),values in updates.items():
        history[t,n][w].append(center([x for x,z in values]))
        calibration[t,n].extend(z for x,z in values if z)

assert len(queries)==2676
assert Counter(q['winner']==q['name'] for q in queries if q['gate'])=={True:65,False:173}
assert Counter(q['status'] for q in queries)=={'known':1610,'first':793,'other':273}
write('queries',queries)


def counts(qs,method):
    offers = [q for q in qs if q[method]]
    errors = Counter(q['status'] for q in offers if q['winner']!=q['name'])
    wrong = sum(errors.values())
    hits = len(offers)-wrong
    return dict(calls=len(qs),offers=len(offers),hits=hits,errors=wrong,
                wrong_known=errors['known'],wrong_first=errors['first'],wrong_other=errors['other'],
                withheld=len(qs)-len(offers),coverage=len(offers)/len(qs),
                precision=hits/len(offers) if offers else '',hit_rate=hits/len(qs),
                error_rate=wrong/len(qs))


def report(panel,scope,key,qs):
    if not qs:
        return
    for method in ('gate','raw_rule','relative_rule','gate_raw','gate_relative'):
        vals = [counts(list(group),method) for day,group in groupby(qs,key=lambda r:r['day'])]
        row = dict(panel=panel,scope=scope,key=key,method=method,days=len(vals),
                   issuing=sum(v['offers']>0 for v in vals),**counts(qs,method))
        for field in ('coverage','precision','hit_rate','error_rate'):
            vs = [v[field] for v in vals if v[field]!='']
            row['day_'+field] = mean(vs) if vs else ''
        summary.append(row)


summary = []
for panel,Q in [('all',queries),('common',[q for q in queries if q['common']])]:
    for era,qs in [('full',Q),('early',[q for q in Q if q['day'].year<2011]),
                    ('late',[q for q in Q if q['day'].year>2010])]:
        report(panel,era,'all',qs)
        for status in ('first','other','known'):
            report(panel,era,status,[q for q in qs if q['status']==status])
    for field in ('day','name','kind'):
        for key in sorted({q[field] for q in Q}):
            report(panel,field,key,[q for q in Q if q[field]==key])
write('summary',summary)
