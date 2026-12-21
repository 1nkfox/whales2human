"""How many unmarked trains have shared peaks with S120? See second-table-plan.md."""
import argparse
import hashlib
import runpy
from bisect import bisect_left
from collections import Counter
from functools import lru_cache
from itertools import combinations
from pathlib import Path

import numpy as np
import openpyxl
import xlrd
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

NAME = 'CETI23-225'
FS, S, MS = 96000, 10**9, 10**6
HERE = Path(__file__).resolve().parent
BOOK = '8e54f3e28d422e004c0f9be8ede57bc4be7744584ef63f45cf6561229749927e'
# External functions from @storozhukkk's #579, 45724424, reviewed before use.
A = 'f675a629371460c5c3332338f6873d68ad90b9e5607abcf399f084436b77d3aa'
B = '2d3e1bde7d91044675cea07ecfff54ebdb458f44ebd345080b5379ff8ca1b056'


def require(test, message):
    if not test:
        raise ValueError(message)


def checked(path, expected):
    with path.open('rb') as f:
        require(hashlib.file_digest(f, 'sha256').hexdigest() == expected, path.name)
    return path


def ns(t):
    return round(t*S)


def candidates(directory, audio):
    """Run each pinned audio search on the full clip, reproducing its CSV precision."""
    a = runpy.run_path(str(checked(directory/'quiet_detect.py', A)))
    b = runpy.run_path(str(checked(directory/'quiet_spectral.py', B)))
    trains = {
        'A': [tuple(ns(float(f'{t:.7f}')) for t in r['times'])
              for r in a['detect'](audio)[0]],
        'B': [tuple(ns(float(f'{k/FS:.6f}')) for k in ticks)
              for _, _, ticks in b['runs'](list(b['events'](audio)))]
    }
    for label, count in [('A', 61), ('B', 63)]:
        calls = trains[label]
        marks = [t for row in calls for t in row]
        require(len(calls) == count and len(marks) == len(set(marks)), label)
        digest = hashlib.sha256(''.join(' '.join(map(str, row))+'\n'
                                         for row in calls).encode()).hexdigest()
        print('detector', label, len(calls), 'clicks', len(marks), 'ns hash', digest)
    return trains


def sheets(path, book):
    sheet = xlrd.open_workbook(str(path)).sheet_by_index(0)
    rows = [tuple(ns(t) for t in sheet.row_values(i) if t and t > 0)
            for i in range(sheet.nrows)]
    unique = list(dict.fromkeys(rows))
    starts = openpyxl.load_workbook(book, read_only=True, data_only=True)
    marks = {}
    try:
        for line, row in enumerate(starts['R'].iter_rows(min_row=2, values_only=True), 2):
            year, kind, day, name, toa = row[:5]
            if str(name).strip() == NAME:
                require((year, day.month, day.day, kind) == (2023, 3, 13, '1st clicks'), line)
                t = ns(toa)-20*S
                if 0 <= t < 130*S:
                    marks[line] = t
    finally:
        starts.close()
    print('XLS rows', len(rows), 'unique', len(unique), 'S120 in range', len(marks))
    return unique, marks


def peak_reader(audio):
    raw = np.abs(audio.astype(np.int32))
    filt = butter(4, [2000, 20000], btype='bandpass', fs=FS, output='sos')
    level = np.abs(sosfilt(filt, audio.astype(float)/32768))

    @lru_cache(None)
    def peaks(t):
        center = round(t*FS/S)
        lo, hi = max(center-192, 0), min(center+193, len(raw))
        return tuple(lo+int(x[lo:hi].argmax()) for x in (raw, level))

    def height(t):
        return level[peaks(t)[1]]
    return peaks, height


def screen(rows, marks, peaks, height):
    """Replay #126 at its fixed offset. Exclude existing sheet peaks before the join."""
    xls = np.unique([t for row in rows for t in row])
    raw, filtered = map(set, zip(*(peaks(t) for t in xls)))
    held, totals = Counter(), Counter()
    shared = set()
    excluded = set()
    for line, t in marks.items():
        if 252*MS <= t and (t+252*MS)*FS < (130*FS+1)*S:
            totals[t//S % 2] += 1
            if all(height(t) > height(t+i*50*MS) for i in range(-5, 6) if i):
                held[t//S % 2] += 1
        neighbor = min(xls, key=lambda u: abs(t-u))
        r, f = peaks(t)
        if abs(t-neighbor) <= 2*MS:
            if (r, f) == peaks(neighbor):
                shared.add(f)
            excluded.add(line)
        if r in raw or f in filtered:
            excluded.add(line)
    test = [(held[i], totals[i]) for i in (0, 1)]
    print('clock even odd', test, 'shared peaks', len(shared), 'all excluded', len(excluded))
    require(test == [(80, 87), (86, 92)] and len(shared) == 56 and len(marks) == 180,
            'Fixed clock did not replay')
    return xls, {i: t for i, t in marks.items() if i not in excluded}


def possible_copy(train, rows):
    """Three ordered, one-to-one offsets in a 3 ms band, either direction."""
    for row in rows:
        edges = [(i, j, t-u) for i, t in enumerate(train) for j, u in enumerate(row)
                 if abs(t-u) <= 350*MS]
        for (i, a, x), (j, b, y), (k, c, z) in combinations(edges, 3):
            if i < j < k and a < b < c and max(x, y, z)-min(x, y, z) <= 3*MS:
                return True
    return False


def links(trains, marks, peaks, tolerance=2, shift=0):
    # Compare peak sample indices on each signal separately. Reject all conflicting edges.
    lookup = {}
    for line, t in marks.items():
        t += shift*MS
        if 0 <= t < 130*S:
            lookup.setdefault(peaks(t), []).append((line, t))
    edges = [(t, line, *peaks(t)) for seq in trains.values() for t in seq
             for line, u in lookup.get(peaks(t), ()) if abs(t-u) <= tolerance*MS]
    freq = list(map(Counter, zip(*edges)))
    keep = {t: i for t, i, r, f in edges
            if all(h[x] == 1 for h, x in zip(freq, (t, i, r, f)))}
    return keep, len(edges)-len(keep)


def counts(trains, match):
    return {i: sum(t in match for t in seq) for i, seq in trains.items()}


def rotations(trains, match):
    points = sorted((t, i) for i, seq in trains.items() for t in seq)
    rng = np.random.default_rng(225579)
    tallies = {i: np.zeros(999, dtype=int) for i in trains}
    for block in range(13):
        group = [(t, i) for t, i in points if t//(10*S) == block]
        n = len(group)
        stream = np.array([int(t in match) for t, _ in group])
        shift = rng.integers(n, size=999) if n >= 2 else 0
        for j, (_, i) in enumerate(group):
            tallies[i] += stream[(j-shift) % n]
    return sum((v >= 3 for v in tallies.values()), start=np.zeros(999, dtype=int))


def score(name, trains, marks, peaks, rows, xls, cutoff, tolerance, details):
    far = {i: seq for i, seq in enumerate(trains, 1)
           if all(np.min(abs(xls-t)) > cutoff*MS for t in seq)}
    clean = {i: seq for i, seq in far.items() if not possible_copy(seq, rows)}
    before, conflict0 = links(far, marks, peaks, tolerance)
    match, conflicts = links(clean, marks, peaks, tolerance)
    hits = counts(clean, match)
    good = {i for i in clean if hits[i] >= 3}
    print('screen', name, 'XLS ms', cutoff, 'link ms', tolerance, 'eligible', len(far),
          'before >=3', sum(x >= 3 for x in counts(far, before).values()),
          'possible copies', sorted(set(far)-set(clean)), 'conflicts', conflict0, conflicts)
    print('score', len(good), '/', len(clean), 'click matches', len(match),
          '/', sum(map(len, clean.values())), 'histogram', dict(sorted(Counter(hits.values()).items())),
          'complete', sum(hits[i] == len(clean[i]) for i in good),
          'including first', sum(clean[i][0] in match for i in good))
    if details:
        for i, seq in clean.items():
            print('train', name, i, 'hits', hits[i], 'of', len(seq))
            for k, t in enumerate(seq, 1):
                if t in match:
                    print(' link', k, 'R', match[t], 'samples', *peaks(t))
    if (name, cutoff, tolerance) != ('A', 5, 2) or not clean:
        return
    starts = sorted(set(seq[0] for seq in rows))
    for i in sorted(good):
        t = clean[i][0]
        if t in match:
            j = bisect_left(starts, t)
            if 0 < j < len(starts):
                print('gap', i, 'start_s', t/S, 'worksheet_s', (starts[j]-starts[j-1])/S,
                      'elapsed_s', (t-starts[j-1])/S, 'earlier_s', (starts[j]-t)/S)
            else:
                print('unbracketed', i)
    shifts = []
    for shift in range(-1000, 1001, 50):
        if shift:
            alt, _ = links(clean, marks, peaks, tolerance, shift)
            n = sum(k >= 3 for k in counts(clean, alt).values())
            shifts.append(n)
            if details:
                print('shift_ms', shift, 'trains', n, 'clicks', len(alt))
    print('shift histogram', dict(Counter(shifts)))
    null = rotations(clean, match)
    print('roll histogram', dict(sorted(Counter(map(int, null)).items())),
          'beaten', int(sum(null < len(good))), 'of', len(null))
    block = {i: seq[0]//(10*S) for i, seq in clean.items()}
    for b in sorted(set(block.values())):
        rest = [i for i in clean if block[i] != b]
        print('omit onset block', b, 'remaining', sum(i in good for i in rest), '/', len(rest))


def main(root, code, details):
    manifest = (HERE/'coda-sonar.sha256').read_text().splitlines()
    pins = {name: h for h, name in (row.split() for row in manifest)}
    wav = 'Remote/'+NAME+'.WAV'
    xls = 'Remote/'+NAME+'.xls'
    fs, audio = wavfile.read(checked(root/wav, pins[wav]), mmap=True)
    require(fs == FS and audio.shape == (130*FS+1,) and audio.dtype == np.int16, 'audio')
    groups = candidates(code, audio)
    rows, marks = sheets(checked(root/xls, pins[xls]), checked(root/'IPI_dataset.xlsx', BOOK))
    peaks, height = peak_reader(audio)
    sheet, marks = screen(rows, marks, peaks, height)
    for name, calls in groups.items():
        for cutoff, tol in [(5, 2), (1, 2), (5, 1)]:
            score(name, calls, marks, peaks, rows, sheet, cutoff, tol, details)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('data', type=Path)
    cli.add_argument('reviewed_detectors', type=Path)
    cli.add_argument('--details', action='store_true')
    args = cli.parse_args()
    main(args.data, args.reviewed_detectors, args.details)
