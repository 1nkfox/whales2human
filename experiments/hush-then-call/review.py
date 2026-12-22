"""After review of #1442 by @yesetsissenov: without the whale of 085a, and without the unplanned limit of 30 m. review.py clall.txt retag.csv"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import hush as h  # noqa: E402

clicks, codas = h.load(sys.argv[1], sys.argv[2], h.NEW)
r = h.rows(clicks, codas)
print("without 085a: ", end="")
h.show([x for x in r if x[0] != "sw15_085a"])
print(f"no listed coda in either window: {sum(not a and not b for _, a, b in r)} of {len(r)}")


def dives(tag, v):
    t, z = v.T
    cut = np.flatnonzero(np.diff(t) > h.SILENT) + 1
    return np.array([t[a] - z[a] / h.SPEED for a, b in zip(cut, np.r_[cut[1:], len(t)]) if b - a >= h.ENOUGH and z[a:b].max() >= h.DEEP])


h.dives = dives
print("first click at any depth: ", end="")
h.show(h.rows(clicks, codas))
