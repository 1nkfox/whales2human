"""Steep or gentle: the type of call by the tilt of the nose while the whale sinks. Usage: steep.py S19A.csv S06_DIR S06_NEW_DIR

Calls below 5 m, sinking faster than 0.3 m/s, of whales with five calls of 5R1 or more.
"""
import collections
import importlib.util
import pathlib

import numpy as np

spec = importlib.util.spec_from_file_location("score", pathlib.Path(__file__).with_name("score.py"))
s = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s)
R, _ = s.load()
users = {k for k, n in collections.Counter(r[1] for r in R if r[2] == "5R1").items() if n >= 5}
for word, who in ((f"{len(users)} whales", users), ("ATWOOD alone", {"ATWOOD"})):
    for name, a, b in (("steeper than 60 degrees", -91, -60), ("45 to 60 degrees", -60, -45), ("less than 45 degrees", -45, 21)):
        v = [r for r in R if r[1] in who and r[3] > 5 and r[5] > .3 and a <= r[4] < b]
        if v:
            print(f"{word}, sinking, nose down {name}: {len(v)} calls, 5R1 {sum(r[2] == '5R1' for r in v)}, 1+1+3 {sum(r[2] == '1+1+3' for r in v)}, {len({r[1] for r in v})} whales, {len({(r[0], r[7]) for r in v})} dives, median depth {np.median([r[3] for r in v]):.0f} m, speed {np.median([r[5] for r in v]):.1f} m/s")
