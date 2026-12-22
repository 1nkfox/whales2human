"""T-1230. Rejoin nominal minutes and marginalize whole stretches.

Share the T-368 reader and T-547 regression solver only.
"""

import argparse
from itertools import permutations
from pathlib import Path
import runpy

import numpy as np


def histories(tag):
    valid = tag.base & np.isfinite([tag.z, tag.stroke, tag.mark]).all(axis=0)
    return np.flatnonzero(np.convolve(valid, np.ones(5), 'valid') == 5) + 4


def join(tags, members):
    rows, stretches = {}, []
    for a, b in permutations(members, 2):
        donor, rec = tags[a], tags[b]
        # On two complete minute grids, each A slot maps to just one B start.
        usable = set(histories(rec) + 1)
        last = None
        for j in histories(donor):
            i = (donor.t[j] + 900 - rec.t[0] + 599) // 600
            if i not in usable or i >= len(rec.t) or not rec.base[i]:
                continue
            if not (rec.z[i] >= 20 and np.isfinite(rec.mark[i])):
                continue
            lag = (rec.t[i] - donor.t[j]) / 10 - 60
            assert 30 <= lag < 90
            if last != i - 1:
                stretches.append([])
            last = i
            z, s, m = rec.z, rec.stroke, rec.mark
            d, u, x = donor.z, donor.stroke, donor.mark
            f = (z[i], z[i]-z[i-1], z[i]-z[i-5], s[i-1], sum(s[i-5:i])/5,
                 m[i-1], m[i-2], sum(m[i-5:i]), d[j], d[j]-d[j-1],
                 d[j]-d[j-4], u[j], sum(u[j-4:j+1])/5, sum(x[j-4:j]),
                 x[j-1], abs(z[i]-d[j]), lag)
            stretches[-1].append(len(rows))
            rows[b, rec.row[i], a] = (f, x[j], m[i], donor.row[j])
    return rows, stretches


def check(train, test, stretches, fit, details):
    x, y = np.array([(v[1], v[2]) for v in test.values()]).T
    h, c = (fit(train, test, n, 2) for n in (8, 17))
    update = np.log(1.5) * (x - 1/(1 + np.exp(-fit(train, test, 17, 1))))
    odds = np.exp(np.column_stack([h, h+update, c, c+update]))
    odds = odds[:, :, None] * np.array([.25, .5, 1, 2, 4])
    p = odds / (1 + odds)
    hit = np.where(y[:, None, None], p, 1-p)
    loss = np.zeros(4)
    pred = np.empty((len(y), 4))
    for run in stretches:
        # Marginal likelihood of each observed prefix, including the empty one.
        marginal = np.cumprod(hit[run], axis=0).mean(axis=2)
        loss -= np.log(marginal[-1])
        ratio = marginal / np.vstack([np.ones(4), marginal[:-1]])
        pred[run] = np.where(y[run, None], ratio, 1-ratio)
    if details:
        for ((b, rb, a), (_, cue, target, ra)), probs in zip(test.items(), pred):
            print(a, ra, b, rb, int(cue), int(target), *probs)
    print('minutes, stretches, A and B starts', len(y), len(stretches),
          int(x.sum()), int(y.sum()), 'misses', ((pred >= .5) != y[:, None]).sum(axis=0))
    return loss/len(y)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--details', action='store_true')
    args = parser.parse_args()
    ref = runpy.run_path(str(Path(__file__).resolve().parents[1] / 'buzz-within/score.py'))
    tags = ref['source']['read'](args.folder, False)
    train = {}
    for names in ref['EARLY'].values():
        train.update(join(tags, names)[0])
    print('training rows, targets', len(train), len({k[:2] for k in train}))
    losses = []
    for group, names in ref['LATE'].items():
        scores = check(train, *join(tags, names), ref['fit'], args.details)
        print(group, 'adaptive H D C C+cue', *scores)
        losses.append(scores)
    means = np.mean(losses, axis=0)
    print('equal pairs', *means, 'saving', means[0]-means[1])


if __name__ == '__main__':
    main()
