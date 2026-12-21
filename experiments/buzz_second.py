"""T-300. Can the one-second Gulf profile check the middle whale's turns?"""
import sys
from pathlib import Path

import numpy as np
from pyreadr import read_r

from . import buzz_slowing as slow
from . import buzz_turn as turn

START = 10*3600+34*60
FIRST = 37732+2450  # LATTE first local second


def align(tracks, p):
    ix = FIRST-START+3*np.arange(5851)
    best = min((np.median(abs(tracks['C'][:2925]-p[ix[:2925]+s])), abs(s), s)
               for s in range(-60, 61))[2]
    for shift, bias in [*( (s, 0) for s in sorted({0, best}) ), (-15, -14.76)]:
        valid = True
        z = p[ix+shift]+bias
        for part in [slice(2925), slice(2925, None)]:
            errors = [abs(tracks[k][part]-z[part]) for k in 'CAB']
            med, p90 = np.percentile(errors[0], [50, 90])
            rivals = [np.median(x) for x in errors[1:]]
            print('clock', shift, len(errors[0]), 'C median p90, A B medians',
                  np.round([med, p90, *rivals], 4))
            valid &= med <= 5 and p90 <= 15 and med < min(rivals)
        print('accepted', shift, bias, bool(valid))
        if valid:
            yield shift, bias


def main(folder, profile):
    slow.check(profile, '638955234a5a44f64a9b82a1e9a96f3d32e237d8eea2240ab4594a060dfd6d1d')
    g = read_r(str(profile))['depthprof1']
    assert (g.tag == 'sw02_254c').all() and np.array_equal(g.second, np.arange(42289))
    p = g.depth.to_numpy()
    assert np.isfinite(p).all()
    tracks = turn.latte(folder/'latte.pdf')
    print('accepted shifts', list(align(tracks, p)))


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:]))
