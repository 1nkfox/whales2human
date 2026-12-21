"""One marked onset and two earlier labelled examples. See first-handoff-plan.md."""
import argparse
from collections import Counter
from hashlib import file_digest
from pathlib import Path
from subprocess import check_output

import numpy as np
import xlrd

HERE = Path(__file__).parent
MS = 60  # samples in the 60 kHz mono archive


def inputs(root, manifest):
    found = {}
    for line in (HERE / manifest).read_text().splitlines():
        digest, name = line.split()
        if name.startswith('S04/'):
            path = root / name
            with path.open('rb') as stream:
                if file_digest(stream, 'sha256').hexdigest() != digest:
                    raise ValueError(f'Check {name}')
            found[path.stem] = path
    return found


def pulse(sound, t):
    search = sound[t-120:t+121]
    deviation = abs(search-search.mean())
    peak = t-120+deviation.argmax()
    shape = sound[peak-60:peak+61].copy()
    shape -= shape.mean()
    norm = np.linalg.norm(shape)
    return (shape / norm, np.log(deviation.max())) if norm and deviation.max() else None


def shape_score(x, y):
    # Zero-lag index 120. Include lags from -15 through +15.
    return abs(np.correlate(x, y, 'full')[105:136]).max()


def cases(root, losses):
    sheets = inputs(root, 'inputs.sha256')
    files = inputs(root, 'may-audio.sha256')
    assert sheets.keys() == files.keys() and len(files) == 27
    for name in sorted(files):
        tab = xlrd.open_workbook(str(sheets[name])).sheet_by_index(0)
        raw = check_output(['ffmpeg', '-v', 'error', '-i', str(files[name]),
                            '-f', 's16le', '-'])
        sound = np.frombuffer(raw, '<i2').astype(float)
        marks, clicks = [], Counter()
        for i in range(1, tab.nrows):
            times = [round(v*60000) for v in tab.row_values(i)[4:] if v != '']
            clicks.update(times)
            marks.append((times[0], i+1, tab.cell_value(i, 1)))
        occurrences = Counter(m[0] for m in marks)
        for t, row, y in sorted(marks):
            recent = sorted(m for m in marks if t-10000*MS <= m[0] <= t)
            if any(r not in (0, 1) or occurrences[u] > 1 for u, _, r in recent):
                losses['invalid or tied'] += 1
                continue
            history = {r: (u, j) for u, j, r in recent[:-1]}
            if len(history) != 2:
                losses['history'] += 1
                continue
            ref = [history[0], history[1], (t, row)]
            starts = [u for u, _ in ref]
            if min(starts) < 33*MS or t+3*MS >= len(sound):
                losses['edge'] += 1
                continue
            parts = [pulse(sound, u-d) for d in (0, 30*MS) for u in starts]
            if any(p is None for p in parts):
                losses['flat'] += 1
                continue
            recent_class = int(starts[1] > starts[0])
            decisions = []
            for i in (0, 1):
                decisions.append([shape_score(parts[i][0], parts[2][0]),
                                  -abs(parts[i][1]-parts[2][1]), 0,
                                  shape_score(parts[i+3][0], parts[5][0])])
            pred = [recent_class if a == b else int(b > a)
                    for a, b in zip(*decisions)]
            # Offline checks below, never used to select the primary decisions.
            clean = all(abs(sound[u-180:u+181]).max() < .999*32768
                        and sum(n for v, n in clicks.items() if abs(u-v) <= 360) == 1
                        for u in starts)
            close = abs(parts[0][1]-parts[1][1]) <= np.log(2)
            losses['tested'] += 1
            yield (name, row, ref[0][1], ref[1][1], int(y != recent_class),
                   *(int(r != recent_class) for r in pred), int(clean), int(close))


def report(label, data):
    counts = []
    for switch in [1, 0]:
        rows = [r for r in data if r[4] == switch]
        counts.append([len(rows)] + [sum(r[j] == switch for r in rows) for j in range(5, 9)])
    discord = [sum(r[5] != r[6] and r[j] == r[4] for r in data) for j in (5, 6)]
    ba = ['%.5f' % (sum(c[j]/c[0] for c in counts)/2) for j in range(1, 5)] if all(
        c[0] for c in counts) else ['undefined']
    print(label, 'counts', *counts, 'discordant wins', *discord, 'balanced', *ba)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('--details', action='store_true')
    args = parser.parse_args()
    losses = Counter()
    records = list(cases(args.root, losses))
    print('marks', sum(losses.values()), dict(losses))
    if args.details:
        print('file target ref0 ref1 switch shape level latest shifted clean close')
        for row in records:
            print(*row)
    print('switch then repeat. Each list is N and correct for shape, level, latest, shifted')
    for day in ['sw140', 'sw143']:
        rows = [r for r in records if r[0].startswith(day)]
        files = sorted({r[0] for r in rows})
        seen, first = set(), []
        for r in rows:
            keys = {(r[0], i) for i in r[1:4]}
            if seen.isdisjoint(keys):
                first.append(r)
                seen.update(keys)
        print(day, 'files', len(files), 'distinct rows',
              len({(r[0], i) for r in rows for i in r[1:4]}))
        report(day, rows)
        report('clean', [r for r in rows if r[9]])
        report('close', [r for r in rows if r[10]])
        report('nonreused', first)
        report('one tag', [r for r in rows if r[0].startswith(('sw140b', 'sw143a'))])
        for name in files:
            report(name, [r for r in rows if r[0] == name])
            report('without '+name, [r for r in rows if r[0] != name])


if __name__ == '__main__':
    main()
