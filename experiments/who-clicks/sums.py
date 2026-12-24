"""sums.py CLICKS_DIR SHA256SUMS.txt FILES.txt: were the sounds the published ones, and ten minutes long?"""
import sys
from pathlib import Path

import numpy as np

want = {line.split()[-1].split("/")[-1]: line.split()[0] for line in open(sys.argv[2]) if "BottomHydrophones/flac/" in line}
names, bad = Path(sys.argv[3]).read_text().split(), []
for n in names:
    p = Path(sys.argv[1]) / (n[:-5] + ".npz")
    if not p.exists():
        bad.append((n, "missing"))
        continue
    with np.load(p) as z:
        if str(z["sha256"]) != want[n]:
            bad.append((n, "differs"))
        elif abs(float(z["seconds"]) - 600) > .1:
            bad.append((n, float(z["seconds"])))
print(len(names), "files,", len(names) - len(bad), "as published and 600 s long;", bad[:20])
