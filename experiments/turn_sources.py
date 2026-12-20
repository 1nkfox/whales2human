"""T-59 follow-up. Match on gaps alone. Keep pulse values and roles out of alignment."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median, mean
import runpy

p = runpy.run_path(str(Path(__file__).with_name("cumulative_turn.py")))
T, MS = p["T"], p["MS"]
DEVELOP = p["DEVELOP"]
EXTRA = ("106b", "114a", "119b", "078b", "078c", "090a")


def gaps(c):
    return tuple(v-u for u, v in zip(c.marks[:4], c.marks[1:5]))


def links(left, right):
    def starts(calls):
        return [(c, gaps(c)) for c in calls if len(c.marks) >= 5 and min(gaps(c)) >= 15*MS]
    a, b = starts(left), starts(right)
    all_edges = [(u.t-v.t, u, v) for u, x in a for v, y in b
                 if all(abs(i-j) <= 2*MS for i,j in zip(x,y))]
    if not all_edges:
        return [], [], 0
    count, start = max((sum(o <= q < o+T//2 for q,_,_ in all_edges), -o) for o,_,_ in all_edges)
    def unique(lo):
        edge = [(u, v) for off,u,v in all_edges if lo <= off < lo+T//2]
        n = Counter(c.row for pair in edge for c in pair)
        return [(u, v) for u, v in edge if n[u.row] == n[v.row] == 1]
    matches = unique(-start)
    decoy = [len(unique(-start + i*30*T)) for i in range(-10,11) if i]
    return matches, decoy, count


def lower(u, v):
    # For a putative source next to A, the A-to-B travel time should be
    # almost fully traversed. Compare the signed lags of two common arrivals.
    span = (abs(u) + abs(v)) / T
    error = .008 + .001*span
    return (1400*((u-v)/T-error) - 10*(span+error))/2


def measurements(root):
    calls = p['read_calls'](p['checked'](root, p['S59']), DEVELOP+EXTRA)
    refs = p['read_calls'](p['checked'](root,p['S01']),DEVELOP)
    for tag in DEVELOP:
        events = p['cases'](root, tag, calls[tag], refs[tag])
        choices = []
        for other in EXTRA:
            if other[:3] != tag[:3]:
                continue
            hits, null, n = links(calls[tag],calls[other])
            worst = max(null,default=0)
            print("link",tag,other,n,len(hits),sum(null),worst)
            if len(hits)>=5 and worst < 5 and len(hits)>=5*worst:
                choices.append((-len(hits), other, hits))
        if not choices:
            print("no peer",tag,len(events),sum(e.cue>.20 for e in events))
            continue
        _,other,hits = min(choices)
        left=p['Marks'](calls[tag])
        right=p['Marks'](calls[other])
        paired=dict((x.row,y) for x,y in hits)
        clean=[(x,y) for x,y in hits if not left.problem(x,x.marks[2]+50*MS)
               and not right.problem(y,y.marks[2]+50*MS)]
        bounds=[]
        counts=Counter()
        for e in events:
            a,b=e.current,e.previous
            if a.row in paired:
                counts["linked"]+=1
                aa=paired[a.row]
                if (a,aa) in clean:
                    for c,cc in clean:
                        u,v=a.t-c.t,aa.t-cc.t
                        if a.rec==c.rec and aa.rec==cc.rec and a.row!=c.row and max(abs(u),abs(v))<=5*T:
                            bounds.append((lower(u,v), a.row,aa.row,c.row,cc.row,u/T,v/T))
            if a.row not in paired or b.row not in paired:
                counts["no pair"]+=1
                continue
            x,y=paired[a.row],paired[b.row]
            cut = x.marks[2]+50*MS
            if y.t >= x.t or y.rec!=x.rec:
                counts["order"]+=1
            elif not (x.usable() and y.usable()):
                counts["quality"]+=1
            elif right.problem(x,cut) or right.problem(y,cut):
                counts["interference"]+=1
            elif any(gaps(q)==gaps(r) or q.pulses==r.pulses for q,r in ((a,x),(b,y))):
                counts["identical"]+=1
            else:
                counts["read"]+=1
                z=min(.5,abs(median(x.pulses)-median(y.pulses))/T)
                yield tag,a,b,x,y,e.cue,z
        print("funnel",tag,dict(counts))
        print("bounds",tag,len(bounds),len(set(k[1] for k in bounds)),max(bounds,default=None))


def score(data):
    groups=defaultdict(list)
    for tag,a,b,x,y,c,d in data:
        groups[tag,a.rec,x.rec].append((c,d))
        print("reading",tag,a.row,b.row,x.row,y.row,c,d,abs(c-d))
    for day in sorted({k[0] for k in groups}):
        rows=[g for k,g in groups.items() if k[0]==day]
        pairs=[v for g in rows for v in g]
        err=mean(abs(a-b) for a,b in pairs)
        null=sum(sum(abs(a-b) for a,_ in g for _,b in g)/len(g) for g in rows)/len(pairs)
        print("error",day,len(pairs),len(rows),sum(len(g)>1 for g in rows),err,null,
              Counter((a>.20,b>.20) for a,b in pairs))


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("inputs",type=Path)
    score(list(measurements(parser.parse_args().inputs)))
