"""Reproduce the adult cepstral contrast, T-1544."""
from contextlib import redirect_stdout
from hashlib import sha256
import io
from pathlib import Path
import runpy
import sys

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler


def cepstrum(samples):
    assert len(samples) == 441
    magnitude = np.abs(np.fft.rfft(samples - samples.mean(), 1024))
    if magnitude.max() == 0:
        return np.zeros(1024)
    return np.fft.irfft(np.log(np.maximum(magnitude, magnitude.max()*1e-6)), 1024)


def profile(p, i, offset):
    audio = p["g"]["audio"][i]
    curves = [cepstrum(audio[k+offset:k+offset+441])[p["lags"]] for k in p["peaks"](i)]
    return np.maximum.reduceat(np.mean(curves, axis=0), p["starts"])


def evaluate(data, mask, features):
    y, days = data["y"], data["days"]
    labels = ("5560", "5561")
    dates = sorted(set.intersection(*(set(days[mask & (y == a)]) for a in labels)))
    assert len(dates) == 3
    cohort = np.isin(days, dates) & np.isin(y, labels) & mask
    scores, robust = [], []
    for day in dates:
        train = cohort & (days != day)
        test = cohort & (days == day)
        w = np.zeros(len(y))
        for t in dates:
            if t == day:
                continue
            for label in labels:
                cell = train & (days == t) & (y == label)
                w[cell] = train.sum() / (4 * cell.sum())
        assert np.isclose(w.sum(), train.sum())
        errors = []
        for x in features:
            z = StandardScaler().fit(x[train]).transform(x)
            model = LogisticRegression(solver="liblinear", C=1, max_iter=500, random_state=1)
            model.fit(z[train], y[train], sample_weight=w[train])
            errors.append(model.predict(z[test]) != y[test])
        cells = [y[test] == label for label in labels]
        for label, cell in zip(labels, cells):
            print(day, label, cell.sum(), "errors", np.array(errors)[:, cell].sum(axis=1))
        scores.append(1 - np.mean([np.array(errors)[:, c].mean(axis=1) for c in cells], axis=0))
        robust.append(all(c.sum() >= 3 for c in cells))
    s = np.array(scores)
    print("daily", s, "mean", s.mean(axis=0))
    print("omissions", (s.sum(axis=0)-s)/2)
    print("minimum three", sum(robust), s[robust].mean(axis=0) if any(robust) else None)


if __name__ == "__main__":
    path = Path(__file__).with_name("id_pair.py")
    assert sha256(path.read_bytes()).hexdigest() == (
        "9ebede2516ef071cbdbe942016d940de86db95b039e369439e8e7fc0bb9a17d6")
    sys.argv = [str(path), sys.argv[1], str(path.with_name("id_waveform.py")),
                str(path.with_name("id_pulse.py"))]
    with redirect_stdout(io.StringIO()):
        data = runpy.run_path(str(path))
    p = data["p"]
    r = data["r"]
    features = [r, np.c_[r, p["profile"]]]
    for offset in (-1411, -88):
        matrix = np.array([profile(p, i, offset) for i in p["g"]["idx"]])
        assert matrix.shape == (231, 30) and np.isfinite(matrix).all()
        features.append(np.c_[r, matrix])
    print("1+1+3 R A E C")
    evaluate(data, data["keep"] & data["same"], features)
    print("all R A E C")
    evaluate(data, data["keep"], features)
