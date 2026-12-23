"""Count disjoint comparisons from existing metadata before any waveform scoring."""
from hashlib import sha256
from pathlib import Path
from itertools import combinations
import math
import csv
import sys

here=Path(__file__).resolve().parent
root=Path(sys.argv[1])


def read(name,digest):
    p=root/name
    if sha256(p.read_bytes()).hexdigest()!=digest:
        raise ValueError(f'Unexpected digest for {name}')
    with p.open() as f:
        return list(csv.DictReader(f))


anchors=read('marks.csv','49dbaee7947871d3cac8b937578d8ec59dd616494d4ae4b8bc791c8508a3fb02')
timing=read('closure.csv','b8911eba1486c27983e874e55e0d97fa7de2c4aede73f5a7284690c31b2de54c')
index={(r['day'],int(r['t']),r['tag']):r for r in timing if r['tag'] in ('peak','after')}
assert len(index)==732
marks={}
for r in anchors:
    day,t=r['file'][8:16],int(r['sample'])
    peak,tail=(index[day,t,k] for k in ('peak','after'))
    marks[day,t]=dict(group=r['group'],level=20*float(r['log_rms3'])/math.log(10),
                      lags=[float(peak['us'+s]) for s in ('12','13','14','23','24','34')],
                      ok=int(peak['consistent']),after=int(tail['consistent']) and
                      float(tail['peak_delta_us'])<=62.5)
assert sum(m['ok'] and m['after'] for m in marks.values())==46
print('day eligible_tails any_neighbor same_group both_peaks similar_lags within_3dB selected both_late_edges both_selected one_dB_selected')
output=[]
for day in sorted(set(d for d,t in marks)):
    m={t:v for (d,t),v in marks.items() if d==day}
    edges=[(b-a,a,b) for a,b in combinations(sorted(m),2) if 480<=b-a<=16000
           and any(m[k]['after'] and m[k]['ok'] for k in (a,b))]
    counts=[sum(r['ok'] and r['after'] for r in m.values()),len(edges)]
    edges=[e for e in edges if m[e[1]]['group']==m[e[2]]['group']]
    counts.append(len(edges))
    edges=[e for e in edges if m[e[1]]['ok'] and m[e[2]]['ok']]
    counts.append(len(edges))
    lag=lambda a,b:max(abs(x-y) for x,y in zip(m[a]['lags'],m[b]['lags']))
    db=lambda a,b:abs(m[a]['level']-m[b]['level'])
    edges=[e for e in edges if lag(*e[1:])<=62.5]
    counts.append(len(edges))
    edges=[e for e in edges if db(*e[1:])<=3]

    def disjoint(options):
        used=set()
        keep=[]
        for _,a,b in sorted(options):
            if a not in used and b not in used:
                used.update([a,b])
                keep.append((a,b))
        return keep

    primary=disjoint(edges)
    both=[e for e in edges if all(m[t]['after'] for t in e[1:])]
    one=[e for e in edges if db(*e[1:])<=1]
    print(day,*counts,len(edges),len(primary),len(both),len(disjoint(both)),len(disjoint(one)))
    for a,b in primary:
        output.append(dict(day=day,t1=a,t2=b,after1=int(m[a]['after']),after2=int(m[b]['after']),
                           group=m[a]['group'],max_us=lag(a,b),level_db=db(a,b)))
with (here/'id-delaytail-support.csv').open('w') as f:
    writer=csv.DictWriter(f, fieldnames=output[0],lineterminator='\n')
    writer.writeheader()
    writer.writerows(output)
