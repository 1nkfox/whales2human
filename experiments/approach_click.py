"""Reconstruct the T-451 training set and transport its two frozen models."""
from bisect import bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
from decimal import Decimal
from hashlib import sha256
from itertools import accumulate, combinations
import csv
import math
from pathlib import Path
import sys

import numpy as np

M = 10**6
S = 1000*M


def ns(t):
    return round(Decimal(str(t))*S)


def files(root):
    pins = {}
    for name in ['inputs.sha256', 'paired-opening.sha256', 'may-audio.sha256']:
        for line in Path(__file__).with_name(name).read_text().splitlines():
            if line and not line.startswith('#'):
                digest, key = line.split()
                pins[key] = digest

    def checked(key):
        path = root/key
        assert sha256(path.read_bytes()).hexdigest() == pins[key]
        return path
    return pins, checked


@dataclass(eq=False)
class Row:
    line: int
    times: list
    n: int
    wear: bool
    bad: bool = False
    copy: bool = False
    echo: bool = False
    tiny: bool = False

    def gaps(self):
        return [v-u for u, v in zip(self.times, self.times[1:])]

    def same(self, other):
        return (self.n == other.n and self.n >= 2 and not self.bad and not other.bad
                and all(abs(x-y) <= 2*M for x, y in zip(self.gaps(), other.gaps())))


def flag(records, width):
    by_day = defaultdict(list)
    for name, calls in records.items():
        by_day[name[:5]].extend((name[:width], c) for c in calls)
        for c in calls:
            if not c.wear:
                c.echo = any(b.wear and abs(b.times[0]-c.times[0]) <= S and c.same(b)
                             for b in calls)
    for calls in by_day.values():
        for (u, a), (v, b) in combinations(calls, 2):
            if u != v and (a.wear or b.wear) and a.same(b):
                a.copy = b.copy = True
    print('flags', sum(c.copy for rows in records.values() for c in rows),
          sum(c.echo for rows in records.values() for c in rows))


def training(root):
    pins, checked = files(root)
    records = defaultdict(list)
    with checked(next(k for k in pins if k.startswith('dswp-'))).open() as f:
        for i, r in enumerate(csv.DictReader(f), 2):
            n = int(r['nClicks'])
            times = [ns(r['TsTo'])]
            stored = [ns(r['ICI'+str(j)]) for j in range(1, min(n, 41))]
            for d in stored:
                if d <= 0:
                    break
                times.append(times[-1]+d)
            records[r['Tag']].append(Row(i, times, n, r['Focal'] == '1.0',
                                         n > 40 or len(times) != n, tiny=any(d <= M for d in stored)))
    flag(records, 6)
    return records


def choose(b, k, calls, mode):
    if b.bad:
        return 'unknown'
    t = b.times[k]
    prev = [r for r in calls if t-10*S <= r.times[0] <= t and r is not b]
    if b.copy:
        return 'duplicate'
    if any(r.copy for r in prev):
        return 'history'
    anon = mode == 'anonymous'
    if any((b.same(r) and abs(b.times[0]-r.times[0]) <= S) if anon else r.echo for r in prev):
        return 'echo'
    if any(r.wear and (r.bad or r.times[-1] >= t) for r in prev):
        return 'second'
    if any(r.bad and (mode != 'train' or r.times[-1] < t) for r in prev):
        return 'other'
    last = t-b.times[k-1]
    pool = []
    for r in prev:
        if r.wear:
            continue
        j = bisect_right(r.times, t)
        if j >= 2:
            left = 2*r.times[j-1]-r.times[j-2]-t
            if left > 0:
                pool.append((left, r.line, j, r))
    pool.sort(key=lambda v: v[1])
    lead, _, j, a = min(pool, key=lambda v: abs(v[0]-last), default=(0, 0, 0, None))
    shared = a and sum(any(abs(x-y) <= M for y in b.times[:k+1])
                       for x in a.times[:j]) >= 2
    if mode != 'train':
        if min(b.gaps()[:k]) <= M or (a and min(a.gaps()[:j-1]) <= M):
            return 'tiny'
        if shared:
            return 'shared'
    near = max(0, 25*M-abs(lead-last))/(25*M) if a else 0
    x = math.copysign(near, last-lead) if last != lead else 0.
    z = [math.log(last/S), math.log(last/(b.times[k-1]-b.times[k-2])) if k > 1 else 0,
         float(k == 1), math.log(k), float(bool(pool)), near, x]
    y = (b.times[k+1]-t-last)/M
    omit = bool((near and shared) or b.tiny or (a and a.tiny))
    return Trial(b, k, a, j, [v[0] for v in pool], z, y, omit)


@dataclass
class Trial:
    b: Row
    k: int
    a: Row | None
    j: int
    pool: list
    z: list
    y: float
    omit: bool
    file: str = ''


def gather(records, mode):
    cases, totals = [], Counter()
    for name in sorted(records):
        counts = Counter()
        calls = records[name]
        for b in calls:
            if not b.wear and mode != 'anonymous':
                continue
            for k in range(1, b.n-1):
                r = choose(b, k, calls, mode)
                if isinstance(r, str):
                    counts[r] += 1
                else:
                    counts['keep'] += 1
                    r.file = name
                    cases.append(r)
        print('flow', name, dict(counts))
        totals.update(counts)
    print('counts', mode, sum(totals.values()), dict(totals))
    return cases


def design(rows):
    return np.array([[1]+r.z for r in rows]), np.clip([r.y for r in rows], -40, 40)


def fit(x, y):
    raw = x[:, 1:]
    m, s = raw.mean(0), raw.std(0)
    s[s == 0] = 1
    z = (raw-m)/s
    beta = np.linalg.solve(z.T@z+np.eye(len(m)), z.T@(y-y.mean()))
    return np.r_[y.mean()-m@(beta/s), beta/s], beta[-1]


def learn(root):
    cases = gather(training(root), 'train')
    outputs = []
    for strict in (False, True):
        sample = [r for r in cases if not strict or not r.omit]
        day = np.array([r.file[:5] for r in sample])
        print('learn', strict, len(sample), len(set(day)), sum(r.z[-1] != 0 for r in sample))
        x, y = design(sample)
        for width in (7, 8):
            z = x[:, :width]
            cv = np.empty_like(y)
            for d in sorted(set(day)):
                tr = day != d
                w, _ = fit(z[tr], y[tr])
                cv[~tr] = z[~tr]@w
            w, std = fit(z, y)
            print('cv', width, np.mean((y-cv)**2), std)
            print('model', int(strict), width, *w)
            outputs.append(np.pad(w, (0, 8-width)))
    return np.array(outputs)


if __name__ == '__main__':
    learn(Path(sys.argv[1]))
