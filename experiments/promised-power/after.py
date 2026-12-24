"""Looks after the score. None of this was planned. Uses score.py, prints after.txt.

after.py
"""
import math, os, sys
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import score as S

# rows where another reading of our rule gives another count
FOR = {'M01': 'yes',    # passed as first scored (p .024), withdrawn after a correction
       'M20': 'yes',    # passes by the words of its plan, not by its frozen program
       'P04': 'yes'}    # stopped by its own gate, but its one pair gave p .0001
AGAINST = {'M04': 'no',     # the promised test was met, the plan as a whole failed
           'M09': 'no',     # two of its five dates had been used before, without them p .0625
           'M37': 'no', 'P11': 'no', 'P14': 'no',    # stopped by their own gates
           'P08': ''}       # its owner calls it a repeat on recordings known in outline


def pick(sample=None, flip={}):
    out = {o['id']: o for o in S.rows('outcomes.csv')}
    t = []
    for r in S.rows('promises.csv'):
        v = flip.get(r['id'], out[r['id']]['passed'])
        if v and not r['seed'] and sample in (None, r['sample']):
            t.append((r, v == 'yes', out[r['id']]))
    return t


print('BY OWNER, both samples: tests, promised, passed')
by = defaultdict(list)
for x in pick():
    by[x[0]['owner']].append(x)
for who, t in sorted(by.items(), key=lambda x: -len(x[1])):
    n, w, k, _ = S.few(t)
    print(f'  {who:20}{n:3} {w:5.1f} {k:3}')

print('\nBY PROMISE, both samples')
for lo, hi in (0, .5), (.5, .8), (.8, 1):
    S.say(f'  {lo} to {hi}', [x for x in pick() if lo <= S.read(x[0])[0] < hi])

print('\nOTHER READINGS OF DOUBTFUL ROWS')
for name, flip in ('as scored', {}), ('all of them towards a pass', FOR), ('all of them against', AGAINST):
    for sample in 'main', 'open', None:
        S.say(f'  {name}, {sample or "both"}', pick(sample, flip))

print('\nNO PROMISE TAKEN ABOVE .9')
for sample in 'main', 'open':
    t = pick(sample)
    w = [min(S.read(r)[0], .9) for r, _, _ in t]
    k = sum(y for _, y, _ in t)
    print(f'  {sample}: {sum(w):.1f} promised, {k} passed, chance of so few {S.tails(w, k)[0]:.1e}')

# sizes: part of the size seen that came back, with the error that the promise implies
D = []
for r, y, o in pick():
    b = S.came_back(r, o)
    if b is not None:
        w = S.read(r)[0]
        D.append((b, 1 / (S.z(1 - float(r['none'])) + S.z(w)), w, y, r['id']))


def like(mu, tau):
    return sum(-.5 * math.log(tau ** 2 + s * s) - .5 * (b - mu) ** 2 / (tau ** 2 + s * s) for b, s, *_ in D)


grid = {(m, t): like(m / 100, t / 100) for m in range(0, 81) for t in range(0, 81)}
(m, t), top = max(grid.items(), key=lambda x: x[1])
ms = [a for (a, b), v in grid.items() if v > top - 1.92]
ts = [b for (a, b), v in grid.items() if v > top - 1.92]
same = max(v for (a, b), v in grid.items() if b == 0)
MU, TAU = m / 100, t / 100
print(f'\nSIZES THAT CAME BACK, {len(D)} tests, as parts of the size seen')
print(f'  mean {MU:.2f} ({min(ms) / 100:.2f} to {max(ms) / 100:.2f}), true parts spread by {TAU:.2f}',
      f'({min(ts) / 100:.2f} to {max(ts) / 100:.2f}); one part for all is worse by {top - same:.1f} in log likelihood')
sharp = sorted(x for x in D if x[2] >= .95)
print(f'  the {len(sharp)} sharpest, promise .95 or more:', ' '.join(f'{b:.2f}{"*" if y else ""}' for b, _, _, y, _ in sharp), '(* passed)')
for name, v in ('passed', [b for b, _, _, y, _ in D if y]), ('no pass', [b for b, _, _, y, _ in D if not y]):
    print(f'  {name}: {len(v)}, median {S.median(v):.2f}')


def passes(p, part, limit=.025):
    """chance of a pass if the plan promises p for the size seen and the true size is a part of it"""
    d = S.N.inv_cdf(1 - limit)
    return S.N.cdf((d + S.N.inv_cdf(p)) * part - d)


print('\nWHAT A PROMISE FOR THE SIZE SEEN IS WORTH, limit .025 one-sided')
print('  promise   at half   at .36   at a quarter | half or more still there: before, after a miss, after a pass')
G = [(g / 100, math.exp(-.5 * ((g / 100 - MU) / TAU) ** 2)) for g in range(-150, 251)]
for p in .5, .8, .9, .95, .99:
    all_, miss, hit = ([(g, w * f(g)) for g, w in G] for f in (lambda g: 1, lambda g: 1 - passes(p, g), lambda g: passes(p, g)))
    big = [sum(w for g, w in x if g >= .5) / sum(w for g, w in x) for x in (all_, miss, hit)]
    print(f'  {p:6.0%} {passes(p, .5):9.0%} {passes(p, .36):8.0%} {passes(p, .25):11.0%}      |', ' '.join(f'{b:8.0%}' for b in big))
print('  more data for 80% at half the size: x4, at .36: x{:.0f}'.format(1 / .36 ** 2))
