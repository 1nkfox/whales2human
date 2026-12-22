"""T02 follow-up. Design calculation: how many fresh dates would settle
the shorter-wait prefix cue of #1327? No new observations are used.

Run from the repository root:
    python3 -I experiments/wait-count-power/power.py "$D/S01.csv" "$D/S19A.csv" "$D/power.csv"

The plan is experiments/wait-count-power-plan.md.
"""
import csv
import runpy
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SCORE = HERE.parent / 'wait-count' / 'score.py'
DAYS = (4, 6, 8, 12, 16, 24)
NS = (3, 5, 10, 20)
BETAS = (0.0, -0.05, -0.10, -0.15)
REPS = 400
SEED = 1328


def pool(s01, s19):
    """The 110 scored `screen` decisions of #1327, with baseline features."""
    mod = runpy.run_path(str(SCORE))
    sections, first = mod['load'](s01, s19)
    bad = mod['disputed'](sections.values())
    rows, _, _ = mod['challenge_set'](sections, first, bad, 'screen')
    x = np.array([(1.0, *r.x) for r in rows])
    z = np.array([r.count for r in rows], float)
    y = np.array([r.y for r in rows], float)
    dates = np.array([r.a.day for r in rows])
    return x, z, y, dates


def leave_one_date_out(x, z, y, dates):
    """Same estimator as #1327 evaluate(): date-equal MSE and fold slopes."""
    mse0, mse1, slopes = [], [], []
    for day in np.unique(dates):
        test = dates == day
        train = ~test
        med = np.nanmedian(x[train], axis=0)
        raw = np.where(np.isnan(x), med, x)
        b0 = np.linalg.lstsq(raw[train], y[train], rcond=None)[0]
        b1 = np.linalg.lstsq(np.column_stack((raw[train], z[train])), y[train], rcond=None)[0]
        p0 = raw[test] @ b0
        p1 = raw[test] @ b1[:-1] + z[test] * b1[-1]
        mse0.append(((y[test] - p0) ** 2).mean())
        mse1.append(((y[test] - p1) ** 2).mean())
        slopes.append(b1[-1])
    return np.mean(mse0), np.mean(mse1), np.array(slopes)


def simulate(x, z, y, reps=REPS, seed=SEED):
    """Batched Monte Carlo. Returns rows (D, n, beta, pass, sign, gain)."""
    x = np.where(np.isnan(x), np.nanmedian(x, axis=0), x)
    b = np.linalg.lstsq(x, y, rcond=None)[0]
    sd = np.sqrt(((y - x @ b) ** 2).sum() / (len(y) - len(b)))
    pred = x @ b
    print(f'pool n={len(y)} base residual SD={sd:.4f} mean count={z.mean():.3f}')
    rng = np.random.default_rng(seed)
    out = []
    for D in DAYS:
        for n in NS:
            N = D * n
            idx = rng.integers(0, len(y), size=(reps, N))
            X = x[idx]
            Z = z[idx]
            eps = rng.normal(size=(reps, N)) * sd
            base = pred[idx]
            days = np.repeat(np.arange(D), n)
            for beta in BETAS:
                Y = base + beta * (Z - z.mean()) + eps
                e0s, e1s, neg = [], [], []
                for d in range(D):
                    tr = days != d
                    te = ~tr
                    Xt, Xe = X[:, tr, :], X[:, te, :]
                    yt, ye = Y[:, tr], Y[:, te]
                    zt, ze = Z[:, tr], Z[:, te]
                    # normal-equation fit with batched pinv
                    P0 = np.linalg.pinv(Xt)
                    b0 = np.einsum('rkn,rn->rk', P0, yt)
                    p0 = np.einsum('rnp,rp->rn', Xe, b0)
                    A = np.concatenate((Xt, zt[..., None]), axis=2)
                    P1 = np.linalg.pinv(A)
                    b1 = np.einsum('rkn,rn->rk', P1, yt)
                    p1 = np.einsum('rnp,rp->rn', Xe, b1[:, :-1]) + ze * b1[:, -1][:, None]
                    e0s.append(((ye - p0) ** 2).mean(axis=1))
                    e1s.append(((ye - p1) ** 2).mean(axis=1))
                    neg.append(b1[:, -1] < 0)
                gain = 1 - np.mean(e1s, axis=0) / np.mean(e0s, axis=0)
                share = np.mean(neg, axis=0)
                passed = (gain >= 0.01) & (share >= 2 / 3)
                out.append((D, n, beta, passed.mean(), (share >= 2 / 3).mean(),
                            gain.mean()))
                print(f'D={D:2d} n={n:2d} beta={beta:+.2f} '
                      f'pass={out[-1][3]:.3f} sign={out[-1][4]:.3f} gain={gain.mean():+.4f}')
    return out


def main(s01, s19, output):
    x, z, y, dates = pool(s01, s19)
    m0, m1, slopes = leave_one_date_out(x, z, y, dates)
    print(f'rebuild: n={len(y)} dates={len(set(dates))} '
          f'MSE {m0:.9f} {m1:.9f} saving {1 - m1 / m0:+.5%}')
    print('negative slopes', int((slopes < 0).sum()), 'of', len(slopes),
          'range', f'{slopes.min():+.4f} {slopes.max():+.4f}')
    if not abs(m0 - 3.690514977) < 1e-6 or not abs(m1 - 3.285086812) < 1e-6:
        raise SystemExit('does not reproduce #1327 screen MSE')
    if not (slopes < 0).all():
        raise SystemExit('does not reproduce #1327 screen slopes')
    rows = simulate(x, z, y)
    with output.open('x', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow('dates per_date beta reps pass sign_only gain'.split())
        for D, n, beta, p, s, g in rows:
            w.writerow((D, n, beta, REPS, f'{p:.4f}', f'{s:.4f}', f'{g:.6f}'))


if __name__ == '__main__':
    main(*map(Path, sys.argv[1:]))
