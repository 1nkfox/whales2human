"""Exact conditional power if both binary labels were free. No sensor data."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
import json
import runpy
import sys


def laws(no, yes):
    """Enumerate possible conditional null distributions on a fixed W vector."""
    if min(no, yes) < 2:
        return {(1,)}
    # Only three small tables across the two schedules need enumeration.
    if no + yes > 7:
        raise ValueError("This exhaustive replay is for the pinned tables only")
    groups = defaultdict(Counter)
    # A two-bit number records (X,M). The first no rows all have W=0.
    for labels in product(range(4), repeat=no+yes):
        a = Counter(labels[:no])
        b = Counter(labels[no:])
        x0, x1 = a[2]+a[3], b[2]+b[3]
        m0, m1 = a[1]+a[3], b[1]+b[3]
        # With W totals fixed these five numbers fix all three pairwise tables.
        groups[x0, x1, m0, m1, a[3]+b[3]][b[3]] += 1
    result = set()
    for counts in groups.values():
        hist = [counts[j] for j in range(min(counts), max(counts)+1)]
        assert min(hist) > 0
        # The counts start at zero after removing a constant from the statistic.
        divisor = gcd(*hist)
        result.add(tuple(u//divisor for u in hist))
    return result


def combine(a, b):
    hist = [0]*(len(a)+len(b)-1)
    for i, u in enumerate(a):
        for j, v in enumerate(b):
            hist[i+j] += u*v
    return tuple(hist)


def power(hist, ratio):
    """Most powerful upper tail including fractional mass at the boundary."""
    assert ratio >= 1
    remaining = F(sum(hist), 20)
    alt = [v*ratio**j for j, v in enumerate(hist)]
    rejected = F(0)
    for mass, tilted in reversed(list(zip(hist, alt))):
        take = min(remaining, mass)
        rejected += F(take, mass)*tilted
        remaining -= take
    assert remaining == 0
    return rejected / sum(alt)


def limits(cells):
    options = {(1,)}
    eligible = []
    for tag, (a, b, c, d) in cells:
        no, yes = a+c, b+d
        if min(no, yes) < 2:
            continue
        eligible.append((tag, no, yes))
        choices = laws(no, yes)
        options = {combine(v, w) for v in options for w in choices}
    # Reversing the motion labels reverses the interaction and its ordering.
    assert {v[::-1] for v in options} == options
    best = {k: str(max(power(v, k) for v in options)) for k in (3, 9)}
    return dict(eligible=eligible, width=max(map(len, options))-1, power=best)


def test():
    assert laws(3, 1) == {(1,)}
    assert laws(2, 2) == {(1,), (1, 1)}
    assert combine((2, 3), (1, 2)) == (2, 7, 6)
    assert power((1,), 9) == F(1, 20)
    assert power((1, 1), 3) == F(3, 40)
    assert power((19, 1), 3) == F(3, 22)
    assert power((1, 2, 1), 1) == F(1, 20)
    print("Conditional table, convolution and randomized tail checks passed")


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Require assertions and --test or DATA")
    if sys.argv[1] == "--test":
        test()
    else:
        lib = runpy.run_path(str(Path(__file__).with_name("section_roster.py")))
        source = lib["read"](sys.argv[1])
        rows = {tag: lib["select"](source[tag])[0] for tag in lib["TAGS"]}
        for spaced in (False, True):
            sample = lib["census"](rows, spaced)
            print(json.dumps(dict(spaced=spaced, **limits(sample["cells"]))))
