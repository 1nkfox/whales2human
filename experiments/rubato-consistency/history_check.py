"""Independent reverse scan of B's older calls and ordered bootstrap check."""
from collections import defaultdict
from itertools import product
from pathlib import Path
from statistics import fmean
import math
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from history import panel, parent, limits  # noqa: E402

recs = parent.load(Path(sys.argv[1]))
calls = {c['line']:c for seq in recs.values() for c in seq}
for lead in (.3, 0., 1.):
    rows = panel(recs, lead)
    by_date = defaultdict(list)
    for r in rows:
        t,p,h = (calls[i] for i in r['lines'])
        seen = []
        for c in reversed(recs[t['rec']]):
            if c['t0'] < t['t0']-300:
                break
            if c['t0'] >= p['t0'] or c['role'] != p['role'] or c['n'] != p['n']:
                continue
            if 0 < c['dur'] and c['dur']+c['t0'] < t['t0']:
                seen.append(c)
                if len(seen)==3:
                    break
        assert [c['line'] for c in seen] == list(reversed(r['old']))
        x = r['x']+(fmean(math.log(c['dur']) for c in (seen or [p])),)
        by_date[t['date']].append((x+(math.log(h['dur']),),math.log(t['dur'])))
    gains = []
    for day, test in sorted(by_date.items()):
        train = [pair for d,session in by_date.items() if day!=d for pair in session]
        errors = []
        for width in [7,8]:
            b = parent.ols([x[:width] for x,_ in train], [y for _,y in train])
            errors.append(fmean((y-math.fsum(u*v for u,v in zip(x,b)))**2 for x,y in test))
        gains.append(errors[0]-errors[1])
    draws = sorted(fmean(v) for v in product(gains,repeat=6))
    ci = tuple(draws[int(p*len(draws))] for p in (.025,.975))
    assert all(abs(x-y)<1e-12 for x,y in zip(ci,limits(gains)))
    print(lead,len(rows),sum(bool(r['old']) for r in rows),
          'gain %.7f interval %.7f %.7f' % (fmean(gains),*ci))
