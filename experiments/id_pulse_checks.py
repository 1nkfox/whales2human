"""Exploratory follow-ups to T-1399. Same arguments as id_pulse.py."""
from pathlib import Path
import runpy

import numpy as np
from sklearn.pipeline import make_pipeline

p = runpy.run_path(str(Path(__file__).with_name("id_pulse.py")))
g = p["g"]
days, keep = g["days"], g["keep"]


def shifted(start):
    lags = np.arange(441)
    bins = lags * 10000 // 44100 - start
    use = (bins >= 0) & (bins < 30)
    starts = np.flatnonzero(np.diff(bins[use], prepend=-1))
    assert len(starts) == 30
    rows = []
    for i in g["idx"]:
        curves = []
        for j in p["peaks"](i):
            x = g["audio"][i][j-88:j+353]
            assert len(x) == 441
            v = x - x.mean()
            c = np.correlate(v, v, "full")[440:]
            curves.append(abs(c[use]) / c[0] if c[0] else c[use])
        rows.append(np.maximum.reduceat(np.mean(curves, axis=0), starts))
    return np.array(rows)


features = [shifted(s) for s in (1, 20, 50)]
np.testing.assert_array_equal(features[1], p["profile"])
models = [g["rhythm"]] + [np.c_[g["rhythm"], f] for f in features]
acc = np.array([g["evaluate"](x) for x in models])
print("date clips rhythm short original long (errors)")
for d, scores in zip(g["score_days"], acc.T):
    n = sum((days == d) & keep)
    print(d, n, *np.rint(n*(1-scores)).astype(int))
print("mean", *acc.mean(axis=1))
print("gain", *(acc-acc[0]).mean(axis=1))
print("omit rhythm short original long original-short original-long")
for d in sorted(set(days)):
    r, a, b, c = [p["refit"](x, d) for x in models]
    print(d, r, a, b, c, b-a, b-c)

y, days, keep = g['y'], g['days'], g['keep']
idx = np.array(g['idx'])
x = np.c_[g['rhythm'], p['profile']]


def halves(i):
    a = np.array([p['curve'](g['audio'][i][j-88:j+353]) for j in p['peaks'](i)])
    return [np.maximum.reduceat(a[r::2].mean(0), p['starts']) for r in range(2)]


profiles = np.array([halves(i) for i in idx])
rows = []
print('date n accepted full_errors consensus_errors ranked_errors overlap omitted_date_gain_pp')
for j, date in enumerate(g['score_days']):
    train = days != date
    test = ~train & keep
    model = make_pipeline(g['StandardScaler'](), g['LogisticRegression'](
        solver='liblinear', multi_class='ovr', class_weight='balanced',
        C=1, random_state=1, max_iter=500)).fit(x[train], y[train])
    a, b = [model.predict(np.c_[g['rhythm'][test], profiles[test, r]]) for r in range(2)]
    full = model.predict(x[test])
    truth = y[test]
    assert np.isclose(np.mean(full == truth), p['full'][j])
    ok = a == b
    k = ok.sum()
    confidence = model.predict_proba(x[test]).max(axis=1)
    top = np.lexsort((idx[test], -confidence))[:k]
    rows.append([len(a), k, sum(full != truth), sum(a[ok] != truth[ok]),
                 sum(full[top] != truth[top]), sum(ok[top])])

n, k, f, c, r, overlap = np.array(rows).T
assert f.sum() == 48
gain = 100 * (r-c) / k
for d, row, omit in zip(g['score_days'], rows, (gain.sum()-gain)/5):
    print(d, *row, round(omit, 3))
print('total', *np.sum(rows, axis=0))
print('equal-date precision', *(np.mean(1-errors/k) for errors in (c,r)))
print('pooled precision', *(1-errors.sum()/k.sum() for errors in (c,r)))
