"""Run one program with every random start moved. Plan: plan.md, step 5.

python3 -I experiments/discovery-numbers/seeds.py K PROGRAM ARGUMENTS      K = 0 leaves the starts alone
random.Random(x) becomes Random(x + 1000003 K), numpy's default_rng(x) becomes default_rng([x, K]). The program itself is not changed.
"""
import random
import runpy
import sys

K = int(sys.argv[1])
if K:
    plain = random.Random

    class Moved(plain):
        def __new__(cls, seed=0):
            return plain.__new__(cls)

        def __init__(self, seed=0):
            plain.__init__(self, seed + 1000003 * K)

    random.Random = Moved
    try:
        import numpy as np
        rng = np.random.default_rng
        np.random.default_rng = lambda seed=0: rng([seed, K])
    except ImportError:
        pass
sys.argv = sys.argv[2:]
sys.path.insert(0, sys.argv[0].rpartition("/")[0])
runpy.run_path(sys.argv[0], run_name="__main__")
