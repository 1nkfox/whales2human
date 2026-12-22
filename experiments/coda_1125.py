"""T-1125. Conditional comparisons of Pacific catalogue labels. No audio input."""
import csv
import hashlib
import math
import random
import sys
from collections import Counter, defaultdict, namedtuple
from datetime import date
from decimal import Decimal
from itertools import combinations
from pathlib import Path
from statistics import fmean

PIN = "96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf"
Call = namedtuple("Call", "clan area day group key duration line")


def read(path, copies):
    if hashlib.sha256(path.read_bytes()).hexdigest() != PIN:
        raise ValueError("Expected S02 version 2")
    kept = defaultdict(list)
    count = Counter()
    data = []
    with path.open(encoding="utf-8-sig") as stream:
        for line, row in enumerate(csv.DictReader(stream), 2):
            try:
                d = date.fromisoformat(row["date"])
                n = int(row["nclicks"])
                code = int(row["coda_type"])
                gaps = [Decimal(row[f"ICI{i}"]) for i in range(1, n)]
                valid = (int(row["year"]) == d.year and 3 <= n <= 10
                         and row["clan_name"] not in ("", "#N/A", "NA")
                         and all(x.is_finite() and x > 0 for x in gaps))
            except (ValueError, ArithmeticError):
                valid = False
            if not valid:
                count["ineligible"] += 1
                continue
            earlier = kept[d, n]
            if not copies and any(all(abs(x-y) < Decimal(".002") for x,y in zip(gaps,v))
                                  for v in earlier):
                count["near"] += 1
                continue
            earlier.append(gaps)
            data.append(Call(row["clan_name"], row["loc"], d, row["grpvar"],
                             (n,code), sum(gaps), line))
    print("rows", len(data), "dates", len({r.day for r in data}),
          "removed", dict(count))
    return data


def mean(rows):
    return tuple(fmean(v) for v in zip(*rows))


def matching(test, label):
    cells = defaultdict(lambda: [[], []])
    for r in test:
        side = label(r.key)
        if side is not None:
            cells[r.day, r.key[0], int(10*r.duration)][side].append(r)
    return [(a,b) for halves in cells.values() for a,b in zip(*halves)]


def posterior(seq, counts, denom):
    # True label is first in counts. Equal prior odds.
    odds, old = 1., .5
    gains = []
    for k in seq:
        odds *= ((1+counts[0][k])*denom[1][k[0]] /
                 ((1+counts[1][k])*denom[0][k[0]]))
        new = odds/(1+odds)
        gains.append(math.log2(new/old))
        old = new
    return gains


def summarize(tag, results, verbose=True):
    areas = defaultdict(lambda: defaultdict(list))
    for (loc,yr,a,b), value in results.items():
        areas[loc][yr].append(value)
    by_area = {loc:mean([mean(v) for v in seasons.values()]) for loc,seasons in areas.items()}
    n = sum(map(len,areas.values()))
    if verbose:
        print(tag, "pairs",len(results),"areas",len(areas),"area-years",n)
        for loc in by_area:
            omit = mean([v for k,v in by_area.items() if k != loc])
            print("area",tag,loc,fmt(by_area[loc]),"omit",fmt(omit))
        print("overall",tag,fmt(mean(list(by_area.values()))))
    return mean(list(by_area.values()))


def fmt(v):
    return " ".join(f"{x:.8f}" for x in v)


def evaluate(data, changed_only=False):
    seasons = defaultdict(lambda:defaultdict(list))
    for r in data:
        seasons[r.area,r.day.year][r.clan].append(r)
    rng = random.Random(42)
    ablations, rare, extra = {}, {}, {}
    candidates = 0
    for (loc,year), test in sorted(seasons.items()):
        train = defaultdict(list)
        local = Counter()
        for r in data:
            if r.day.year < year:
                if r.area != loc:
                    train[r.clan].append(r)
                else:
                    local[r.key] += 1
        for a,b in combinations(sorted(test.keys() & train.keys()), 2):
            candidates += 1
            key = (loc,year,a,b)
            seen = defaultdict(set)
            for c in (a,b):
                for r in test[c]:
                    seen[r.day].add(c)
            history = {c:Counter(r.key for r in train[c]) for c in (a,b)}
            days = defaultdict(set)
            for c in (a,b):
                for r in train[c]:
                    days[r.key].add(r.day)
            shared = history[a].keys() & history[b].keys()
            special = {k for k in history[a].keys() ^ history[b].keys() if len(days[k])>=2}
            pool = history[a]+history[b]
            replace = {k[0]:k for k in sorted(shared,key=lambda k:(pool[k],-k[1]))}
            sizes = Counter(k[0] for k in pool)
            totals = {c:{n:sum(v for k,v in history[c].items() if k[0]==n)+sizes[n]+1
                         for n in range(3,11)} for c in (a,b)}
            local_n = Counter()
            for k,v in local.items():
                local_n[k[0]] += v

            def scarce(k):
                if 0 < 20*local[k] <= local_n[k[0]]:
                    return 0
                if local[k] and 5*local[k] >= local_n[k[0]]:
                    return 1
                return None

            baseline = Counter()
            edits = defaultdict(lambda:[Counter(),Counter()])
            matches, gains, increments = [], [], []
            for c,d in ((a,b),(b,a)):
                rows = [r for r in test[c] if len(seen[r.day])==1]
                nc = Counter(r.day for r in rows)
                def w(r):
                    return (1 if c==a else -1)/(len(nc)*nc[r.day])
                for r in rows:
                    baseline[r.key] += w(r)
                paired = matching(rows,lambda k:int(k not in special) if k[0] in replace else None)
                if changed_only:
                    # Post-score diagnostic. Otherwise a control already equal
                    # to the replacement can remain completely unchanged.
                    paired = [(x,y) for x,y in paired if y.key != replace[y.key[0]]]
                matches.append(len(paired))
                for pair in paired:
                    for i,r in enumerate(pair):
                        delta = edits[r.day][i]
                        delta[r.key] -= w(r)
                        delta[replace[r.key[0]]] += w(r)
                counts = (history[c],history[d])
                den = (totals[c],totals[d])
                def score(seq):
                    return posterior(seq, counts, den)
                local_pairs = matching(rows,scarce)
                if local_pairs:
                    halves = [[r for r in side] for side in zip(*local_pairs)]
                    bits = [sum(score([r.key])[0] for r in side) for side in halves]
                    seconds = [float(sum(r.duration for r in side)) for side in halves]
                    gains.append((bits[0]/seconds[0],bits[1]/seconds[1],sum(bits)/sum(seconds)))
                    print("local",*key,c,len(local_pairs),*(r.line for r in local_pairs[0]))
                groups = defaultdict(set)
                for r in rows:
                    groups[r.group,r.day].add(r.key)
                available = {n:sorted(k for k in history[c] if k[0]==n) for n in range(3,11)}
                group_values = []
                for g,types in sorted(groups.items()):
                    need = Counter(k[0] for k in types)
                    if len(types)<3 or any(len(available[n])<min(3,v) for n,v in need.items()):
                        continue
                    draws = []
                    for _ in range(128):
                        seq = rng.sample(sorted(types),3)
                        ref = []
                        for n,_ in seq:
                            ref.append(rng.choice([k for k in available[n] if k not in ref]))
                        draws.append(score(seq)+score(ref)+score([seq[0]]*3))
                    group_values.append(mean(draws))
                if group_values:
                    increments.append(mean(group_values))
                print("support",*key,c,len(rows),len(nc),len(paired),len(local_pairs),len(group_values))
            if min(matches)>0:
                ablations[key] = (baseline,edits)
            if len(gains)==2:
                rare[key] = mean(gains)
            if len(increments)==2:
                extra[key] = mean(increments)
    print("candidate pairs",candidates)
    return ablations, rare, extra


def tv(counter):
    return .5*sum(map(abs,counter.values()))


def remove(baseline, edits, flip):
    after = baseline.copy()
    for day,choices in edits.items():
        after.update(choices[flip[day]])
    return tv(after)


def report(tables, rare, extra):
    obs = {}
    days = sorted({d for _,e in tables.values() for d in e})
    for k,(base,edits) in tables.items():
        before = tv(base)
        x,y = [remove(base,edits,dict.fromkeys(days,i)) for i in (0,1)]
        obs[k] = (before,x,y,y-x)
        print("TV",*k,fmt(obs[k]),"retained",round(x/before,6) if before else "undefined")
    values = summarize("replace",obs)
    if values:
        rand = random.Random(48)
        null = []
        for _ in range(999):
            flip = {d:rand.randrange(2) for d in days}
            result = {k:(tv(base)-remove(base,edits,flip),) for k,(base,edits) in tables.items()}
            null.append(summarize("",result,False)[0])
        rank = (1+sum(v>=values[0]-values[1]-1e-12 for v in null))/1000
        print("rank",rank,"95th",sorted(null)[949])
    if rare is not None:
        summarize("rare",rare)
        summarize("sequence",extra)


if __name__=="__main__":
    for copies in (False,True):
        print("retain near copies",copies)
        report(*evaluate(read(Path(sys.argv[1]),copies)))
    print("post-score check, both labels must change")
    limited, _, _ = evaluate(read(Path(sys.argv[1]),False),True)
    report(limited,None,None)
