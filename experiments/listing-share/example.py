"""Two uses of listing.py on the dives of T-1442. Reads depth only, no coda table.

example.py S06     whole dives below 200 m, ten minutes or more under 5 m, windows 150 to 30 s before and 30 to 150 s after leaving
"""
import re
import sys
from pathlib import Path

import numpy as np
from scipy.io import loadmat
from scipy.stats import binom, poisson

from listing import expected, share

TAGS = "106a 106b 114a 114b 085a 100a 100b 103a".split()
before, after, day = [], [], []
for f in sorted(Path(sys.argv[1]).glob("sw*prh*.mat")):
    tag = re.match(r"sw\d\d_(\d+[a-z])prh", f.name)[1]
    if tag not in TAGS:
        continue
    m = loadmat(f, variable_names=["p", "fs"])
    fs = float(m["fs"].squeeze())
    p = np.nan_to_num(m["p"].ravel().astype(float))
    p = p[(np.arange(int(len(p) / fs)) * fs).astype(int)]
    worn = np.flatnonzero(p > 20)
    day.append(p[worn[0]:worn[-1]])
    under = np.r_[False, p >= 5, False].astype(int)
    dives = [(i, j) for i, j in zip(np.flatnonzero(np.diff(under) == 1), np.flatnonzero(np.diff(under) == -1))
             if j - i >= 600 and p[i:j].max() >= 200 and i - 150 >= worn[0] and j < len(p)]
    before += [p[i - 150:i - 30] for i, _ in dives]
    after += [p[i + 30:i + 150] for i, _ in dives]

b, a, d = (np.concatenate(x) for x in (before, after, day))
print(f"{len(before)} dives on {len(day)} tags. Expected share listed, middle (low to high):")
for name, z in (("150 to 30 s before leaving", b), ("30 to 150 s after leaving", a), ("whole day on the whale", d)):
    print("  {:27} {:.2f} ({:.2f} to {:.2f})".format(name, *expected(z)))

print("If whales call equally often everywhere, the table alone gives, against T-1442 (7 only after, 1 only before; 1.8 at random times):")
# the contrast is widest with a low share above 2 m and a high one below, and narrowest the other way round
for name, top, below in (("middle rates", 0, 0), ("widest contrast", 1, 2), ("narrowest contrast", 2, 1)):
    before_, after_, day_ = (np.where(z < 2, share(z, column=top), share(z, column=below)).mean() for z in (b, a, d))
    only, mean = after_ / (after_ + before_), 1.8 * after_ / day_
    print(f"  {name:18}  'only after' in {only:.0%} of one-sided dives, 7 or more of 8 by luck {binom.sf(6, 8, only):.2f}"
          f" | {mean:.1f} dives with a coda after leaving, 7 or more by luck {poisson.sf(6, mean):.2f}")
