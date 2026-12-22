"""The planned checks. python checks.py clall.txt six|warm 10|180"""
import sys

import numpy as np

import strangers as s

tags = s.singles(sys.argv[1])
if sys.argv[2] == "warm":
    tags = {k: t for k, t in tags.items() if not k.startswith(s.cs.NORWAY)}
rng = np.random.default_rng(11)
made = s.make(tags, rng, s.POOL, int(sys.argv[3]))
print({"six": "six pairs in place of 14", "warm": f"without the Norwegian tags, {len(tags)} whales"}[sys.argv[2]] + f", first hunts up to {sys.argv[3]} minutes apart")
s.show(s.alarms(*made, rng, 6 if sys.argv[2] == "six" else s.PAIRS))
