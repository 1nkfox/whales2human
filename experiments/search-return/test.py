"""Synthetic edge cases. Run directly with -I from any directory."""
import runpy
from pathlib import Path

import numpy as np

s = runpy.run_path(str(Path(__file__).with_name("score.py")))
ns = s["NS"]
# The gap alone (or one regular gap after it) cannot trigger a flag.
gaps = np.array([2*ns, ns//5, 3*ns//2, 20*ns, ns, ns])
assert not s["returns"](gaps[:2])[1].size
assert s["returns"](gaps)[1].tolist() == [3, 6]
gaps[0] -= 1
gaps[3] += 1
assert not s["returns"](gaps)[1].size

x = np.arange(5)*ns
y = x + 3*ns
y[2] += 3_000_000
assert s["shared"](x, y).tolist() == [7*ns]
y[2] += 1
assert not s["shared"](x, y).size

tag = object.__new__(s["Tag"])
tag.times = np.arange(12)*ns
tag.reg, tag.gaps = tag.times[1:], np.full(11, ns)
tag.lines = np.arange(2, 14)
tag.flags = np.array([ns, 11*ns, 12*ns])
tag.loc = np.array([2, 3, 4])
assert tag.clicks(11*ns)[1:] == (1, 1, 13, 3, 1)
assert tag.clicks(13*ns) is None  # last mark exactly two seconds old
tag.offset = 17_000_000
tag.p = np.r_[np.zeros(10), np.full(20, np.nan)]
tag.axis = np.tile([1., 0., 0.], (30, 1))
assert tag.state(ns) is not None and tag.state(ns + tag.offset) is None

front, left = (0, np.array([1., 0., 0.])), (0, np.array([0., 1., 0.]))
assert np.isclose(np.expm1(s["movement"]([front, left, front])[-1]), 180)
# Doubling a training date's rows cannot change its weight or use a test outcome.
for n in (1, 2):
    x = np.array([[1.]]*n + [[2.], [1.5]])
    m = np.arange(len(x)) <= n
    p, _ = s["ridge"](x, np.array([0.]*n+[2., 999.]), m, ~m, x.ravel())
    assert np.isclose(p[0], 1.)
print("Passed return, copy, clock, motion and weighting checks.")
