"""Timing checks on the second rendering, coverage and illustrative fixed sources."""
from pathlib import Path
import sys
import numpy as np

from .irish_pass import images, predict, read, summary, trials


def check_journal(journal, events):
    # Vertical order in the embedded grayscale stream is reversed.
    gray = np.asarray(journal.convert('L'))[::-1]
    x = (np.arange(gray.shape[1])-118)*1200/1910
    y = (np.arange(gray.shape[0])-100)*180/550

    def aligned(points, shift):
        n = 0
        for e in points:
            patch = gray[np.ix_(abs(y-e.actual) <= 3, abs(x-e.time-shift) <= 3)]
            n += ((patch < 246).any(0).sum() >= 3)
        return n

    ok = [e for e in events if np.isfinite(e.actual)]
    common = [e for e in ok if 123 <= e.time <= 1077]
    print('journal', len(ok), aligned(ok, 0), 'common', len(common),
          *(aligned(common, dt) for dt in [-120, -60, 0, 60, 120]))
    # Selected click at 09:00:09.318 from 08:47:11 UTC.
    print('ring', 778.318, (888-69)*1200/1262, (1358-118)*1200/1910)


def artificial(tracks, common):
    synthetic = {}
    for c, obs in tracks.items():
        data = [(15*j+7.5, v) for j, (_, v) in obs.items()]
        synthetic[c] = {}
        for j in obs:
            t = 15*j+7.5
            v = predict(data, t) + common*np.sin(t*np.pi/150)
            if 10 <= v <= 170:
                synthetic[c][j] = (t, v)
    events = list(trials(synthetic))
    summary('shared' if common else 'straight', events)
    if common:
        for c in sorted({r.b for r in events}):
            summary(c, [r for r in events if r.b == c])


if __name__ == '__main__':
    report, journal = images(Path(sys.argv[1]))
    tracks = read(report)
    events = list(trials(tracks))
    check_journal(journal, events)
    summary('strict', list(trials(read(report, 5, 100))))
    summary('loose', list(trials(read(report, 9, 60))))
    summary('isolated', [r for r in events if not r.close])
    summary('actual-time', list(trials(tracks, exact_time=True)))
    artificial(tracks, 0)
    artificial(tracks, 1)
