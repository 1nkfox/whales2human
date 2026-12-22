"""Replay T-1395 and test within-click lags. See id-pulse.md."""
import hashlib
from pathlib import Path
import runpy
import sys

import numpy as np

source = Path(sys.argv[2]).resolve()
if hashlib.sha256(source.read_bytes()).hexdigest() != (
        "a4f185b37c72a44081863ea133dcfd6650b6a512edfacc90f2294ae30d3fcda3"):
    raise ValueError("Use the pinned T-1395 script")
g = runpy.run_path(str(source))
assert len(g["labels"]) == 231 and g["support"] == (190, 4, 6)
lags = np.arange(89, 221)
bins = lags * 10000 // 44100 - 20
starts = np.flatnonzero(np.diff(bins, prepend=-1))
assert len(starts) == 30


def peaks(i):
    # Reconstruct the frozen spectral experiment's matching anchors.
    line, t = g["links"][i]
    pred = g["pattern"](g["dc"][line]["ici"])
    offsets = np.arange(.495, .505125, .00025)
    _, scale, offset = max((int(n), s, o) for s in g["SCALES"]
                           for n, o in zip(g["match_counts"](
                               t, pred*s, offsets, g["TOL"]), offsets))
    for q in pred*scale + offset:
        a = t[np.argmin(abs(t-q))]
        if abs(a-q) <= g["TOL"]:
            yield int(round(a*44100))


def curve(x):
    assert len(x) == 441
    v = x - x.mean()
    c = np.correlate(v, v, "full")[440:]
    return abs(c[lags]) / c[0] if c[0] else np.zeros(len(lags))


def extract(i):
    x = g["audio"][i]
    k = list(peaks(i))
    assert len(set(k)) == len(k) >= 4
    a = np.array([curve(x[j-88:j+353]) for j in k])
    b = np.array([curve(x[j-1411:j-970]) for j in k])
    half = [lags[a[r::2].mean(0).argmax()] for r in range(2)]
    return (np.maximum.reduceat(a.mean(0), starts),
            np.maximum.reduceat(b.mean(0), starts),
            lags[a.mean(0).argmax()], abs(half[0]-half[1]), len(k))


profile, early, peak, gap, count = map(np.array, zip(*(extract(i) for i in g["idx"])))
days, keep = g["days"], g["keep"]
for mask in (np.ones_like(keep), keep):
    print("clips, clicks, agreed", mask.sum(), count[mask].sum(),
          sum(gap[mask] <= 4.41))


def score(features, name=None):
    if name:
        print("model", name)
    return g["evaluate"](np.c_[g["rhythm"], features], name is not None)


base = g["base"]
single = score(peak, "peak")
control = score(early, "early")
full = score(profile, "profile")
delta = full - base
for j, date in enumerate(g["score_days"]):
    mask = (days == date) & keep
    n = mask.sum()
    print("misses", date, n, [round(n*(1-x[j])) for x in (base, single, control, full)],
          "agree", sum(gap[mask] <= 4.41))
print("accuracy", [x.mean() for x in (base, single, control, full)])
print("gain", delta.mean(), "omit", (delta.sum()-delta)/(len(delta)-1))
rng = np.random.RandomState(105)
null = []
for _ in range(199):
    shuffled = profile.copy()
    for d in g["dates"]:
        shuffled[days == d] = rng.permutation(profile[days == d])
    null.append((score(shuffled)-base).mean())
print("profile shuffle mean, p95, >= gain", np.mean(null), np.percentile(null, 95),
      sum(null >= delta.mean()))
