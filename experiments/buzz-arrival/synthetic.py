"""Synthetic checks of boundaries, information cutoff and scoring. No tag data."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy

import numpy as np


api = runpy.run_path(str(Path(__file__).with_name("test_arrival.py")))
Mark = api["Mark"]
s = 65000000
t = s + 37000


def mark(k, who, start, end, buzz=False):
    return Mark(k, "182" + who, start, end, buzz, 250, -.3, 1, (0, 0, 0))


def select(caller, recipient):
    ticks = {"182" + tag: api["timeline"](seq, "182")
             for tag, seq in zip("ab", [caller, recipient])}
    return [d for d in api["decisions"](ticks, "182", 30) if d.t == t]


a = [mark(1, "a", s - 5000, s + 5000), mark(2, "a", s + 5000, s + 7001, True)]
b = [mark(3, "b", t - 5000, t + 5000)]
d, = select(a, b)
assert d.y and d.a.cue and d.a.buzz_key == 2
assert not select(a, [b[0]._replace(start=t - 4999)])
assert not select(a, [b[0]._replace(end=t)])
assert not select([a[0], a[1]._replace(end=s + 7000)], b)
assert not select([a[0]._replace(start=s - 4999), a[1]], b)
assert not select([a[0]._replace(end=s), a[1]], b)
assert not select([a[0]._replace(depth=float("nan")), a[1]], b)
# Change the answer, the active train's eventual speed, and the next train.
other, = select([a[0], a[1]._replace(end=t + 99000, speed=-9)],
                [b[0]._replace(end=t + 5001, speed=-2),
                 mark(4, "b", t + 5001, t + 9000, True)])
assert not other.y and d.both == other.both and d.a.cue == other.a.cue
# Continuing A is a control with exactly the same pre-transition features.
control, = select([a[0]._replace(end=s + 5001)], b)
assert control.a.cue == 0 and d.both == control.both

# 10% history risk, 15% warning risk. The forecast should gain .0025.
training = [d] + [other] * 9
cases = [d] * 3 + [other] * 17
p = api["fit"](training, "both")(cases)
assert np.allclose(p, .1)
assert abs(api["gain"](api["errors"](cases, p, p)[1]) - .0025) < 1e-12
assert api["gain"](api["errors"](training, p[:10], p[:10])[1]) < 0
with redirect_stdout(StringIO()) as out:
    api["boost_range"]("planted", p, np.array([v.y for v in cases], float))
assert "0.05000000 0.00250000" in out.getvalue()
print("Synthetic timing, cutoff, control, fit and boost checks passed.")
