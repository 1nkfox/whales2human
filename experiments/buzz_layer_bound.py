"""T-300. Could depth at the earlier cue rescue retreat forecasts?"""
import io
from pathlib import Path
import sys

import numpy as np
import pandas as pd
import pyreadr

from . import buzz_level as level
from .buzz_clock_check import MINUTE
from .buzz_slowing import check


def gaps(r, m):
    # Cue starts lag+60 s before B. Its endpoints and the two B minutes
    # flanking any interpolation time have already finished by the decision.
    a, b = r.cue_row-1, r.b_row-1
    assert np.isclose((m.Start_UTC.iloc[b]-m.Start_UTC.iloc[a]).total_seconds(), r.lag+60)
    depths = m.depth_first
    assert 60 <= r.lag < 120
    a_depth = np.interp([0, 30, 60], [0, 60], depths.iloc[a:a+2])
    b_depth = np.interp([r.lag+60, r.lag+30, r.lag], [60, 120, 180], depths.iloc[b-3:b][::-1])
    return [*abs(a_depth-b_depth), m.nBUZZ.iloc[b-3:b].sum() == 0]


def summarize(label, g):
    w = level.weights(g)
    benefit = -w*level.WEIGHT*g.slope
    prefix = benefit.groupby(g.gap).sum().sort_index().cumsum()
    upper = max(0, prefix.max())
    losses = [w @ g[c] for c in ['B_only_loss', 'history_loss', 'cue_loss', 'layer']]
    print(label, len(g), 'retreats, marked', int(g.y.sum()), int(g.y @ g.z),
          'losses B, histories, constant, depth', *(round(x, 8) for x in losses),
          'saving, ceiling, floor', round(losses[1]-losses[3], 8),
          round(upper, 8), round(losses[1]-upper, 8))
    assert losses[1]-losses[3] <= upper + 1e-12


def test(table, clock):
    g = table.copy()
    g['gap'] = g[clock]
    shift = level.WEIGHT*100/(100+g.gap)
    base = g.base-shift*g.q
    g['layer'] = np.logaddexp(0, base+shift*g.z)-g.y*(base+shift*g.z)
    summarize(clock, g)
    if clock != 'midpoint':
        return
    for date, group in g.groupby('pair'):
        summarize(date, group)
        summarize('omit '+str(date), g[g.pair != date])
    for name, sub in [('no prior starts', g[g.quiet]), ('within 100', g[g.gap <= 100]),
                      ('over 100', g[g.gap > 100])]:
        if len(sub):
            summarize(name, sub)
    rng = np.random.default_rng(321)
    w = level.weights(g).to_numpy()
    null = np.zeros(1999)
    for _, sub in g.groupby(['B', 'hour']):
        ix = sub.index
        offsets = rng.integers(len(sub), size=len(null))
        z = sub.z.to_numpy()[(np.arange(len(sub))-offsets[:, None]) % len(sub)]
        v = base.loc[ix].to_numpy() + shift.loc[ix].to_numpy()*z
        null += (np.logaddexp(0, v)-v*sub.y.to_numpy()) @ w[ix]
    n = int(np.sum(null <= w @ g.layer+1e-12))
    print('rotations as good', n, (1+n)/2000)


if __name__ == '__main__':
    folder = Path(sys.argv[1])
    minute = folder/'Manuscript_mtab_etab.Rd'
    check(minute, MINUTE)
    m = pyreadr.read_r(str(minute))['mtab']
    data = pd.read_csv(io.StringIO((folder/'bins.log').read_text().split('CASES\n')[1]))
    assert len(data) == data.b_row.nunique() == 621
    data[['start', 'midpoint', 'end', 'quiet']] = pd.DataFrame([gaps(r, m) for r in data.itertuples()])
    for clock in ['midpoint', 'start', 'end']:
        test(data, clock)
