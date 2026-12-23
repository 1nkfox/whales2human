"""A second way to leave out the hours after a tag had come off, to check a result of cut.py.

  python3 inside.py PROGRAM [arguments]

The program runs on the inputs as they are. When it loads a record of S06, every array that is as long as `p` ends at the off time.
All tables stay whole, so calls and clicks after that time are still listed. The times are written here again, in whole seconds from
the start of the record: `off_whale_s` of T-1632, with 115b and 134a changed as in plan.md. 061a and 078b end on the whale.
"""
import re
import runpy
import sys
from pathlib import Path

import numpy as np
import scipy.io

OFF = {"106a": 30598, "106b": 32117, "114a": 27988, "114b": 23339, "119a": 33363, "119b": 31572, "061b": 26738, "061c": 21743,
       "078a": 35538, "078c": 36143, "085a": 34153, "090a": 36851, "090b": 32423, "090c": 30124, "091a": 31504, "091b": 29500,
       "097a": 23060, "100a": 20510, "100b": 33917, "103a": 22118, "115a": 16776, "115b": 3220, "133a": 22222, "133b": 16260,
       "134a": 13510}
real = scipy.io.loadmat


def loadmat(file, *a, **k):
    m = real(file, *a, **k)
    tag = re.search(r"sw1[456][ _](\d+[a-z])", str(getattr(file, "name", file)))
    if tag is None and not isinstance(file, (str, Path)):
        sys.exit("inside.py: a record without a name")
    if tag is None or tag[1] not in OFF or "prh" not in str(getattr(file, "name", file)):
        return m
    whole = m if "p" in m and "fs" in m else real(file, variable_names=["p", "fs"])
    n, end = whole["p"].size, int(OFF[tag[1]] * float(np.ravel(whole["fs"])[0]))
    return {name: (np.take(v, range(end), axis=v.shape.index(n)) if isinstance(v, np.ndarray) and n in v.shape else v)
            for name, v in m.items()}


if __name__ == "__main__":
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        sys.exit(__doc__)
    scipy.io.loadmat = scipy.io.matlab.loadmat = loadmat
    sys.argv = sys.argv[1:]
    sys.path.insert(0, str(Path(sys.argv[0]).resolve().parent))
    runpy.run_path(sys.argv[0], run_name="__main__")
