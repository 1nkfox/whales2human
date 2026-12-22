"""T-1411. Arguments: data root, id_waveform.py, id_pulse.py."""
from contextlib import redirect_stdout
import hashlib
import io
from pathlib import Path
import runpy
import sys

import numpy as np
from sklearn.pipeline import make_pipeline

source = Path(sys.argv[3])
if hashlib.sha256(source.read_bytes()).hexdigest() != (
        "fc08fe9500aa6a4cb396340703cd7e09c65844794589035b309c1663a47b5e5e"):
    raise ValueError("Use T-1399 at 4a8b4ddde")
with redirect_stdout(io.StringIO()):
    p = runpy.run_path(str(source))
g = p["g"]
days, y = g["days"], g["y"]
rhythm = g["rhythm"]
features = [rhythm] + [np.c_[rhythm, p[k]] for k in ("peak", "early", "profile")]
dates = sorted(set(days))
assert len(dates) == 9 and len(y) == 231


def guesses(train, test):
    predictions = []
    for x in features:
        model = make_pipeline(g["StandardScaler"](), g["LogisticRegression"](
            solver="liblinear", multi_class="ovr", class_weight="balanced",
            C=1, random_state=1, max_iter=500))
        predictions.append(model.fit(x[train], y[train]).predict(x[test]))
    return np.array(predictions).T


folds = []
for d in dates:
    train, test = days < d, days == d
    prior = np.array([len(set(days[train & (y == label)])) for label in y[test]])
    supported = prior >= 2
    primary = len(set(y[test][supported])) >= 2
    folds.append((d, train, test, prior, primary))
assert [(d, sum(h >= 2)) for d, _, _, h, use in folds if use] == [
    ("2005-02-03", 47), ("2005-02-07", 12), ("2005-02-17", 16), ("2005-02-18", 28)]

scores, balanced, retrospective = [], [], []
for d, train, test, prior, primary in folds:
    print(d, "training", sum(train), "test", sum(test))
    if len(set(y[train])) < 2:
        print("abstain", sum(test))
        continue
    truth = y[test]
    pred = guesses(train, test)
    hit = pred == truth[:, None]
    for name, mask in zip(("absent", "one", "two+"), (prior == 0, prior == 1, prior >= 2)):
        if mask.any():
            print(name, sum(mask), "errors", (~hit[mask]).sum(0))
    assert not hit[prior == 0].any()
    if primary:
        assert (prior >= 2).all() and g["keep"][test].all()
        scores.append(hit.mean(0))
        balanced.append(np.mean([hit[truth == label].mean(0)
                                 for label in sorted(set(truth))], axis=0))
        old = guesses(~test, test) == truth[:, None]
        assert np.isclose(old[:, -1].mean(), p["full"][g["score_days"].index(d)])
        retrospective.append(old.mean(0))
        print("all other dates errors", (~old).sum(0))
        print("profile errors", [(i, a, b) for i, a, b in zip(
            np.array(g["idx"])[test], truth, pred[:, -1]) if a != b])

for label, values in (("earlier", scores), ("ID balanced", balanced),
                      ("all other dates", retrospective)):
    print(label, np.mean(values, axis=0))
delta = np.array(scores)[:, -1] - np.array(scores)[:, 0]
print("gain", delta.mean(), "omit", (delta.sum()-delta)/3)
