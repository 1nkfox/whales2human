"""Assign one newly marked click after two clicks per known track."""
import argparse
import subprocess
from collections import Counter
from hashlib import file_digest
from itertools import combinations
from pathlib import Path

import numpy as np
import xlrd

HERE = Path(__file__).resolve().parent
MS = 60  # samples per ms
NAMES = 'level rhythm shape arbitration earlier'.split()


def manifest(name):
    entries = (line.split() for line in (HERE / name).read_text().splitlines())
    return {Path(f).stem: (f, sha) for sha, f in entries if f.startswith('S04/')}


def checked(root, entry):
    name, sha = entry
    path = root / name
    with path.open('rb') as stream:
        if file_digest(stream, 'sha256').hexdigest() != sha:
            raise ValueError(f'Input mismatch: {name}')
    return path


def pulses(audio, t):
    marks = audio[t[:, None] + np.arange(-120, 121)]
    heights = abs(marks - marks.mean(axis=1, keepdims=True))
    centers = t + heights.argmax(axis=1) - 120
    shapes = audio[centers[:, None] + np.arange(-60, 61)]
    shapes -= shapes.mean(axis=1, keepdims=True)
    norms = np.linalg.norm(shapes, axis=1)
    peaks = heights.max(axis=1)
    if min(norms) == 0 or min(peaks) == 0:
        return None
    return shapes / norms[:, None], peaks


def preference(a, b):
    if abs(a - b) <= 1e-9:
        return '-'
    return 'A' if a > b else 'B'


def correlation(shapes):
    return np.array([max(abs(np.correlate(s, shapes[-1], 'full')[105:136]))
                     for s in shapes[:-1]])


def classify(t, past, present, earlier):
    """No target track, future mark or eventual track length enters."""
    shapes, peaks = present
    cues = np.column_stack((-abs(np.log(peaks[:-1] / peaks[-1])),
                            correlation(shapes), correlation(earlier[0])))
    scores = []
    for row in past[:2]:
        i, j = np.flatnonzero(np.array(past) == row)
        rhythm = -abs(np.log((t[-1] - t[j]) / (t[j] - t[i])))
        scores.append([rhythm, *cues[[i, j]].mean(axis=0)])
    rhythm, level, shape, before = map(lambda pair: preference(*pair), zip(*scores))

    def decide(vote):
        if '-' in (level, rhythm):
            return '-'
        return level if level == rhythm else vote

    return level + rhythm + shape + decide(shape) + decide(before)


def replay(root, counts):
    audio = manifest('may-audio.sha256')
    books = manifest('inputs.sha256')
    assert books.keys() == audio.keys() and len(books) == 27
    for clip, entry in books.items():
        sheet = xlrd.open_workbook(str(checked(root, entry))).sheet_by_index(0)
        counts['rows'] += sheet.nrows - 1
        marks = sorted((round(x * 60000), i + 1)
                       for i in range(1, sheet.nrows)
                       for x in sheet.row_values(i)[4:] if x != '')
        counts['marks'] += len(marks)
        path = checked(root, audio[clip])
        raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(path),
                                       '-f', 's16le', '-'])
        signal = np.frombuffer(raw, '<i2').astype(float)
        used = set()
        for k in range(4, len(marks)):
            counts['windows'] += 1
            past = [row for _, row in marks[k-4:k]]
            if len(set(past[:2])) != 2 or set(past[:2]) != set(past[2:]):
                counts['history'] += 1
                continue
            t = np.array([x for x, _ in marks[k-4:k+1]])
            if max(t[3] - t[0], t[4] - t[3]) > 600 * MS:
                counts['span'] += 1
                continue
            if min(np.diff(t)) <= 6 * MS:
                counts['close'] += 1
                continue
            if t[0] < 33 * MS or t[-1] + 3 * MS >= len(signal):
                counts['edge'] += 1
                continue
            current = pulses(signal, t)
            previous = pulses(signal, t - 30 * MS)
            if current is None or previous is None:
                counts['energy'] += 1
                continue
            if used.intersection(past):
                counts['reuse'] += 1
                continue
            used.update(past)
            answers = classify(t, past, current, previous)
            noise = signal[t[:, None] + np.arange(-1200, -300)].std(axis=1)
            clip_flag = abs(signal[t[:, None] + np.arange(-180, 181)]).max() >= .999 * 32768
            weak = np.any(current[1] < 5 * noise)
            key = dict(zip(past[:2], 'AB'))
            ref = key.get(marks[k][1], 'X')
            counts['kept'] += 1
            quality = ('C' if clip_flag else '') + ('W' if weak else '') or '.'
            yield clip, k, t, past, ref, answers, quality


def report(events, details):
    flagged = set()
    for (i, a), (j, b) in combinations(enumerate(events), 2):
        if a[0] != b[0] and a[0][:5] == b[0][:5]:
            if max(abs(np.diff(a[2]) - np.diff(b[2]))) <= 2 * MS:
                flagged.update((i, j))
    print('cross-file flags', len(flagged))
    print('clip, target rank (1-based), sample (0-based), rows, ref, choices, flags')
    for clip, k, t, past, ref, pred, quality in events:
        if details or pred[3] != ref:
            print(clip, k + 1, t[-1], *past, ref, pred, quality)

    def show(label, subset):
        hits = Counter()
        for _, _, _, _, ref, pred, _ in subset:
            hits.update(name for name, choice in zip(NAMES, pred) if choice == ref)
        print(label, len(subset), *(hits[name] for name in NAMES))

    print('group N correct:', *NAMES)
    show('all', events)
    show('disagree', [e for e in events if e[5][0] != e[5][1] and '-' not in e[5][:2]])
    show('clean', [e for e in events if e[-1] == '.'])
    show('unique', [e for i, e in enumerate(events) if i not in flagged])
    print('targets', dict(Counter(e[4] for e in events)), 'abstentions',
          [sum(e[5][i] == '-' for e in events) for i in range(len(NAMES))])
    print('quality flags', dict(Counter(e[-1] for e in events)))
    for size in (5, 6, None):
        for group in sorted({e[0][:size] for e in events}):
            show(group, [e for e in events if e[0][:size] == group])
            if size:
                show('without_' + group, [e for e in events if e[0][:size] != group])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('--details', action='store_true')
    args = parser.parse_args()
    counter = Counter()
    records = list(replay(args.root, counter))
    print('selection', dict(counter))
    report(records, args.details)
