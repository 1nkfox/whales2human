"""Locate the six W03 May triplets on the S04 mono sample clock."""
import argparse
import csv
import subprocess
from collections import defaultdict
from decimal import Decimal
from hashlib import file_digest
from pathlib import Path

import numpy as np
import xlrd

HERE = Path(__file__).resolve().parent
STEM = 'S04/sw140b_Coda_27'
MS = 60                  # 60 kHz mono
TOL = 2*MS


def checked(root, ext, manifest):
    rel = STEM + ext
    hashes = {n: h for h, n in (line.split() for line in (HERE/manifest).read_text().splitlines())}
    path = root/rel
    with path.open('rb') as f:
        if file_digest(f, 'sha256').hexdigest() != hashes[rel]:
            raise ValueError(f'Check {rel} against {manifest}')
    return path


def load(root):
    sheet = xlrd.open_workbook(str(checked(root, '.xls', 'inputs.sha256'))).sheet_by_index(0)
    labels = defaultdict(list)
    for i in range(1, sheet.nrows):
        for j, value in enumerate(sheet.row_values(i)[4:], 1):
            if value != '':
                labels[round(value*60000)].append(f'{i+1}.{j}')
    path = checked(root, '.flac', 'may-audio.sha256')
    raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(path), '-f', 's16le', '-'])
    audio = np.frombuffer(raw, '<i2').astype(float)/32768
    print('sheet rows, marks, unique samples, audio samples', sheet.nrows-1,
          sum(map(len, labels.values())), len(labels), len(audio))
    return labels, audio


def triples():
    with (HERE/'paired-starts.csv').open(newline='') as f:
        for r in csv.DictReader(f):
            if r['recording'] == Path(STEM).name:
                lag = Decimal(r['lag_ms'])
                gap = lag - Decimal(r['margin_ms'])
                yield f"{r['earlier']}/{r['later']}", np.array([0, round(MS*lag), round(MS*gap)])


def clusters(origins):
    """Candidate indices in original order, grouped by consecutive positions."""
    if len(origins):
        yield from np.split(np.arange(len(origins)), np.flatnonzero(np.diff(origins) > 2*TOL)+1)


def peaks(audio, centers, width):
    """Return sample times, peak amplitudes, ratios and near-limit flags."""
    radius = width*MS
    local = audio[centers[:, None]+np.arange(-radius, radius+1)]
    noise = audio[centers[:, None]+np.arange(-20*MS, -5*MS)]
    levels = abs(local-local.mean(1, keepdims=True))
    t = centers + levels.argmax(1) - radius
    a = levels.max(1)
    sd = noise.std(1)
    r = np.divide(a, sd, out=np.zeros_like(a), where=sd > 0)
    return t, a, r, abs(local).max(1) >= .999


def locate(times, offsets):
    origins = np.unique(times[:, None]-offsets)
    pos = origins[:, None]+offsets
    k = np.clip(np.searchsorted(times, pos), 1, len(times)-1)
    nearest = np.where(pos-times[k-1] <= times[k]-pos, times[k-1], times[k])
    errors = abs(nearest-pos)
    return origins, errors, nearest


def describe(origin, near, offsets, labels, audio):
    print('  origin', origin, 'nearest row.click',
          *['/'.join(labels[t]) for t in near], 'samples', *near)
    for width in (2, 5):
        t, a, r, clip = peaks(audio, origin+offsets, width)
        lag, lead = t[1]-t[0], t[2]-t[1]
        print('  width', width, 'shifts', *(t-origin-offsets), 'peak', *a.round(5),
              'ratio', *r.round(3), 'clip', *map(int, clip), 'pass',
              bool(min(r) >= 5 and min(a) >= .01 and not any(clip)))
        print('  lag and lead (samples)', lag, lead, 'ms', round(lag/MS, 6),
              round(lead/MS, 6), 'safe errors (samples)',
              (200*MS-lag-1)//2, (lead-1)//2)


def audit(name, offsets, labels, audio):
    times = np.array(sorted(labels))
    print(name, 'offsets', *offsets)
    for shift in (0, -40, -20, 20, 40):
        adjusted = offsets + [0, shift*MS, 0]
        origins, errors, near = locate(times, adjusted)
        good = np.flatnonzero(errors.max(1) <= TOL)
        groups = [good[g] for g in clusters(origins[good])]
        pos = origins[:, None]+adjusted
        covered = (pos.min(1) >= 20*MS) & (pos.max(1)+5*MS < len(audio))
        print(' shift', shift, 'sheet exact, locations', sum(errors.max(1) == 0), len(groups),
              'audio available', sum(covered), '/', len(origins))
        # Avoid decoding the same window multiple times for different anchors.
        centers, inverse = np.unique(pos[covered].ravel(), return_inverse=True)
        for width in (2, 5):
            _, a, r, clip = peaks(audio, centers, width)
            loud = (a[inverse].reshape(-1, 3) >= .01).all(1)
            ratio = r[inverse].reshape(-1, 3).min(1)
            valid = loud & (ratio >= 5)
            hits = origins[covered][valid]
            clipped = clip[inverse].reshape(-1, 3).any(1)[valid]
            print('  width', width, 'locations, unclipped locations, best minimum ratio',
                  len(list(clusters(hits))), len(list(clusters(hits[~clipped]))),
                  round(ratio[valid].max(initial=0.), 3))
        if shift == 0:
            for group in groups:
                i = min(group, key=lambda j: (errors[j].max(), errors[j].sum(), origins[j]))
                if covered[i]:
                    describe(origins[i], near[i], offsets, labels, audio)
                else:
                    print('  incomplete audio at', origins[i])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('root', type=Path)
    labels, audio = load(p.parse_args().root)
    for name, offsets in triples():
        audit(name, offsets, labels, audio)


if __name__ == '__main__':
    main()
