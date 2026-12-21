"""Predict the order of two observed returns. See both-return-plan.md."""
import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from decimal import Decimal
from hashlib import sha256
from itertools import accumulate, combinations
from pathlib import Path
from statistics import mean

PIN = '17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856'
DEV = 'sw106a sw114b sw119a sw061b sw078a sw085a sw090a'.split()
LATE = 'sw091a sw097a sw100b sw103a sw115b sw133a sw134a'.split()
S = 10**9
MS = S//1000


@dataclass(frozen=True)
class Row:
    line: int
    tag: str
    rec: str
    role: int
    marks: tuple
    complete: bool
    focal: bool
    pulse: tuple

    @property
    def t(self):
        return self.marks[0]

    @property
    def gap(self):
        return self.marks[1]-self.t if len(self.marks) >= 2 else None


def read(path, tags):
    if sha256(path.read_bytes()).hexdigest() != PIN:
        raise ValueError('Use the pinned S19A table')
    days = {t[2:5] for t in tags}  # unique in this file
    with path.open(encoding='utf8', newline='') as f:
        for line, r in enumerate(csv.DictReader(f), 2):
            if r['Tag'][2:5] not in days:
                continue
            n = int(r['nClicks'])
            gaps = []
            for j in range(1, n):
                g = round(Decimal(r.get(f'ICI{j}') or 0)*S)
                if g <= 0:
                    break
                gaps.append(g)
            marks = tuple(accumulate(gaps, initial=round(Decimal(r['TsTo'])*S)))
            pulse = tuple(Decimal(r.get(f'IPI{j}') or 0) for j in (1, 2))
            yield Row(line, r['Tag'], r['REC'], int(r['Whale']), marks, len(marks) == n,
                      r['Focal'] == '1.0', pulse)


def screen(rows):
    # Retrospective only. Competing marks and similar focal views need not be copies.
    groups, marks = defaultdict(list), defaultdict(list)
    dispute, crowded = set(), set()
    for r in rows:
        if r.focal and r.complete:
            groups[r.tag[2:5], len(r.marks)].append(r)
        marks[r.tag].extend((t, r.line) for t in r.marks)
    for group in groups.values():
        for a, b in combinations(group, 2):
            if a.tag == b.tag:
                continue
            diff = [x-y for x, y in zip(a.marks, b.marks)]
            if all(abs(v-u) <= 2*MS for u, v in zip(diff, diff[1:])):
                dispute.update((a.line, b.line))
    for seq in marks.values():
        seq.sort()
        for j, (t, i) in enumerate(seq):
            for k in range(j+1, len(seq)):
                u, line = seq[k]
                if u-t > 2*MS:
                    break
                if line != i:
                    crowded.update((line, i))
    return dispute, crowded


@dataclass
class Case:
    a: Row
    b: Row
    c: Row
    prior: int | None
    x: tuple
    outcome: tuple | None
    audit: tuple
    rotations: tuple = ()

    @property
    def y(self):
        b, c = self.outcome
        return int(b.t < c.t)


def features(h, a, b, c):
    # Integer units of 1/(60 seconds in ns) to avoid distance rounding at ties.
    def history(r):
        own = [z for z in h if z.role == r.role]
        last = h.index(r)
        return (2*(a.t-r.t), 2*(a.t-r.marks[-1]), min(10, len(own))*6*S,
                2*(r.t-own[-2].t if len(own) >= 2 else 30*S),
                60*min(S, r.gap), 60*S*int(last > 0 and h[last-1].role == a.role))
    own = [z for z in h if z.role == a.role]
    gap = own[-1].gap if own else None
    shared = (min(10, len(own))*6*S, 60*min(S, gap or S),
              60*S*int(c.marks[-1] >= b.t), min(20, len(h))*3*S)
    return gap, history(b)+history(c)+shared


def generate(seq, count, dispute, crowded):
    for a in seq:
        count['starts'] += 1
        decision = a.t+600*MS
        h = [z for z in seq if a.t-30*S <= z.t < a.t]
        others = {z.role: z for z in h if z.role != a.role}
        if len(others) < 2:
            count['fewer roles'] += 1
            continue
        b, c = sorted(others.values(), key=lambda z: (-z.t, z.line))[:2]
        # Take the first start after A for each role, including premature ones.
        waits = tuple(next((z for z in seq if z.t > a.t and z.role == r.role), None)
                      for r in (b, c))
        issue = ''
        if any(z and z.t < decision+100*MS for z in waits):
            issue = 'early'
        elif any(z is None or z.t > decision+12*S for z in waits):
            issue = 'missing pair'
        elif abs(waits[0].t-waits[1].t) <= 25*MS:
            issue = 'near tie'
        count['loose bound'] += not issue
        if len({z.t for z in h}) != len(h) or any(not z.complete or not z.gap or
                                                    z.marks[-1] >= a.t for z in h):
            count['unclean history'] += 1
            continue
        if not a.gap or a.marks[1] > decision:
            count['late cue'] += 1
            continue
        if any(a.t <= z.t <= decision and z != a for z in seq):
            count['start by decision'] += 1
            continue
        prior, x = features(h, a, b, c)
        count['issued'] += 1
        count[issue or 'scored'] += 1
        flags = []
        if not issue:
            target = min(z.t for z in waits)
            if any(decision < z.t < target for z in seq):
                flags.append('intervening')
            if abs(waits[0].t-waits[1].t) <= S:
                flags.append('close')
            if c.marks[-1] >= b.t:
                flags.append('overlap')
            ids = {z.line for z in (a, b, c, *waits)}
            if not ids & dispute:
                flags.append('undisputed')
            if not ids & crowded:
                flags.append('uncrowded')
            pulses = [r.pulse for r in (a, b, c)]
            if (all(min(p) > 0 and abs(p[0]-p[1]) <= Decimal('.1') for p in pulses)
                    and all(abs(mean(u)-mean(v)) > Decimal('.1') for u, v in combinations(pulses, 2))):
                flags.append('pulse')
        yield Case(a, b, c, prior, x, None if issue else waits, tuple(flags))


def cases(path, tags):
    rows = list(read(path, tags))
    screen_sets = screen(rows)
    streams = defaultdict(list)
    counts = Counter()
    for z in rows:
        if z.tag in tags:
            streams[z.tag, z.rec].append(z)
    result = []
    for seq in streams.values():
        seq.sort(key=lambda z: (z.t, z.line))
        issued = list(generate(seq, counts, *screen_sets))
        for q in issued:
            if q.outcome:
                q.rotations = tuple(z.a.gap for z in issued if z.a.role == q.a.role and z != q)
                result.append(q)
    print('support', len(streams), 'excerpts', dict(counts))
    used = set()
    result.sort(key=lambda q: (q.a.tag, q.a.t, q.a.line))
    for q in result:
        ids = {z.line for z in q.outcome}
        if not ids & used:
            q.audit += ('disjoint',)
            used.update(ids)
    print('distinct outcome starts', len({z.line for q in result for z in q.outcome}))
    return result


def vote(q, opening):
    # Compare absolute log ratios by comparing multiplicative distances exactly.
    b, c = q.b.gap, q.c.gap
    delta = max(opening, c)*min(opening, b) - max(opening, b)*min(opening, c)
    return (delta > 0)-(delta < 0)


def forecast(q, train):
    def distance(z):
        return sum(abs(u-v) for u, v in zip(q.x, z.x)), z.a.line

    selected = sorted((z for z in train if z.a.tag != q.a.tag), key=distance)[:25]
    b = sum(z.y for z in selected)+1
    c = len(selected)+2-b

    def predict(gap):
        side = vote(q, gap)
        return b*(1+(side > 0))/(b*(1+(side > 0))+c*(1+(side < 0)))

    def loss(p):
        return (p-q.y)**2

    base, cue = b/(b+c), predict(q.a.gap)
    previous = loss(predict(q.prior)) if q.prior else None
    rotated = mean(loss(predict(g)) for g in q.rotations) if q.rotations else None
    return q, base, cue, (loss(base), loss(cue), previous, rotated), len(selected)


def scores(records, idx=(0, 1)):
    dates = defaultdict(list)
    for q, _, _, losses, _ in records:
        if all(losses[i] is not None for i in idx):
            dates[q.a.tag].append(losses)
    if not dates:
        return 'no cases'
    a, b = [mean(mean(z[i] for z in group) for group in dates.values()) for i in idx]
    return (sum(map(len, dates.values())), len(dates), round(a, 6), round(b, 6), round(a-b, 6))


def report(cases, train, details):
    preds = [forecast(q, train) for q in cases]
    if not preds:
        return
    print('cases dates history cue gain', scores(preds))
    for tag in sorted({q.a.tag for q in cases}):
        group = [z for z in preds if z[0].a.tag == tag]
        print(tag, scores(group), 'B first', sum(z[0].y for z in group))
    print('prior vs cue', scores(preds, (2, 1)), 'rotated vs cue', scores(preds, (3, 1)))
    for flag in 'disjoint close intervening overlap undisputed uncrowded pulse'.split():
        print(flag, scores([z for z in preds if flag in z[0].audit]))
    print('no intervening', scores([z for z in preds if 'intervening' not in z[0].audit]))
    print('minimum train', min(z[-1] for z in preds))
    print('correct recent, closer (tie B), history, updated',
          sum(q.y for q in cases), sum((vote(q, q.a.gap) >= 0) == q.y for q in cases),
          sum((p >= .5) == q.y for q, p, _, _, _ in preds),
          sum((p >= .5) == q.y for q, _, p, _, _ in preds))
    print('prefers C', scores([z for z in preds if vote(z[0], z[0].a.gap) < 0]))
    for tag in sorted({q.a.tag for q in cases}):
        keep = [z for z in train if z.a.tag != tag]
        print('without', tag, scores([forecast(q, keep) for q in cases if q.a.tag != tag]))
    if details:
        print('A B C B-return C-return B-first vote history cue audit')
        for q, base, cue, _, _ in preds:
            print(*(r.line for r in (q.a, q.b, q.c, *q.outcome)), q.y, vote(q, q.a.gap),
                  f'{base:.8f}', f'{cue:.8f}', *q.audit)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('path', type=Path)
    parser.add_argument('--later', action='store_true')
    parser.add_argument('--rows', action='store_true')
    opt = parser.parse_args()
    dev = cases(opt.path, DEV)
    report(dev, dev, opt.rows)
    if opt.later:
        late = cases(opt.path, LATE)
        report(late, dev, opt.rows)
