"""Check whether Gulf click-table depths identify a plotted tag profile and origin."""
import argparse
import hashlib
import math
import re
from collections import Counter, defaultdict
from decimal import Decimal
from itertools import permutations
from pathlib import Path
from statistics import mean, median

CLICKS = "266067769bb2265945480ff9ab85028fa4ed2055f4a096410525f5f87a808eb2"
LATTE = "764f42ccabc5e98badad5d228d0218704b97c6f7f75de16ca23ab0a7522da963"
LAYER = "de556953517b2fc44c3dc3b46c4297f3cc283186f22e4580e07e38fea7776b2e"
STARTS = {"10:13": (36780, 37680, 38040), "11:09": (40140, 37680, 38040)}
SHIFTS = (0, -1800, 1800, -120, 120)
SPANS = (("early", 40500, 55800), ("late", 56700, 78000))
LABELS = "abc"
PROFILES = "ABC"
HYPOTHESIS = ("11:09", "ABC", 0)
RULES = [(clock, "".join(p), shift) for shift in SHIFTS
         for clock in STARTS for p in permutations(PROFILES)]


def require(path, digest):
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != digest:
            raise ValueError(f"unexpected input {path.name}")


def clicks(path):
    require(path, CLICKS)
    table = [defaultdict(list) for _ in LABELS]
    counts, bad = Counter(), Counter()
    tags = {f'"sw02_254{c}"'.encode(): i for i, c in enumerate(LABELS)}
    with path.open("rb") as stream:
        next(stream)
        for row in stream:
            if b"sw02_254" not in row:
                continue
            _, sec, tag, z = row.split()
            if tag not in tags:
                continue
            i = tags[tag]
            counts[i] += 1
            if sec in (b"NA", b"NaN") or z in (b"NA", b"NaN"):
                bad[i] += 1
                continue
            t, depth = Decimal(sec.decode()), float(z)
            if not (t.is_finite() and t >= 0 and math.isfinite(depth)):
                bad[i] += 1
                continue
            table[i][t].append(depth)
    for i, pairs in enumerate(table):
        print(LABELS[i], "rows", counts[i], "bad", bad[i], "times", len(pairs),
              "repeats", counts[i]-bad[i]-len(pairs),
              "discordant times", sum(min(v) != max(v) for v in pairs.values()))
    return [{t: median(v) for t, v in pairs.items()} for pairs in table]


def profiles(path, layer_only):
    # Axis calibration and complete B grid from @vezmenov, #344.
    if layer_only:
        raw = path.read_bytes()
    else:
        from pypdf import PdfReader
        require(path, LATTE)
        figure = PdfReader(path).pages[378]["/Resources"]["/XObject"]["/Fm0"]
        raw = figure.get_data()
    if hashlib.sha256(raw).hexdigest() != LAYER:
        raise ValueError("different LATTE figure stream")
    # Consecutive filled rectangles form one plotted series.
    pattern = rb"(?:(?:[0-9.]+ ){4}re\nf\n)+"
    blocks = []
    for match in re.finditer(pattern, raw):
        points = {}
        for line in match.group().splitlines()[::2]:
            left, bottom, width, height = map(float, line.split()[:4])
            if left in points:
                raise ValueError("duplicate plotted column")
            points[left] = (1829.88 - bottom - height/2)*800/(1829.88 - 1029.55)
        blocks.append(points)
    sizes = list(map(len, blocks))
    print("LATTE counts", sizes)
    if sizes != [13739, 13749, 13743, 6958, 7527, 7041]:
        raise ValueError("unexpected LATTE layers")
    grid = sorted(blocks[1])
    if any(set(d).difference(grid) for d in blocks[:3]):
        raise ValueError("unmatched abscissa")
    return [tuple(d.get(x) for d in blocks[:3]) for x in grid]


def indices(t, tag, begin, end):
    keys = {(starts[tag], s) for starts in STARTS.values() for s in SHIFTS}
    if not all(begin <= t+base+shift < end for base, shift in keys):
        return None
    # 11:09:42 = 40,182 seconds. Eligible offsets are positive.
    return {k: int((t+sum(k)-40182+Decimal("1.5")) // 3) for k in keys}


def ledger(tag, points, grid, begin, end):
    """A minute gets one vote, computed on a common set for all hypotheses."""
    bins = defaultdict(lambda: defaultdict(list))
    outside = gaps = eligible = 0
    for t, depth in points.items():
        cols = indices(t, tag, begin, end)
        if cols is None:
            outside += 1
            continue
        if any(None in grid[j] for j in cols.values()):
            gaps += 1
            continue
        eligible += 1
        minute = int(t // 60)
        for k, j in cols.items():
            for series, y in zip(PROFILES, grid[j]):
                bins[minute][(*k, series)].append(abs(y-depth))
    print("tag", LABELS[tag], "outside", outside, "missing", gaps,
          "times", eligible, "minutes", len(bins))
    return {m: {k: mean(v) for k, v in d.items()} for m, d in bins.items()}


def key(rule, i):
    clock, perm, shift = rule
    return STARTS[clock][i], shift, perm[i]


def errors(tables, omit_bin=None):
    out = []
    for table in tables:
        minutes = [d for m, d in table.items() if m//30 != omit_bin]
        if not minutes:
            return None
        out.append({k: mean(d[k] for d in minutes) for k in minutes[0]})
    return out


def tag_errors(means, rule, keep):
    return tuple(means[i][key(rule, i)] for i in keep)


def overall(means, rule, keep=range(3)):
    return mean(tag_errors(means, rule, keep))


def ranked(means, shifts, keep=range(3)):
    return sorted((overall(means, r, keep), r) for r in RULES if r[2] in shifts)


def margin(means, keep=range(3)):
    # On dropping a, the two clocks describe the same prediction on b and c.
    def signature(rule):
        return tuple(key(rule, i) for i in keep)
    rivals = ((v, rule) for v, rule in ranked(means, (0,), keep)
              if signature(rule) != signature(HYPOTHESIS))
    best, r = min(rivals)
    return best - overall(means, HYPOTHESIS, keep), r


def analyze(label, start, end, clicks_by_tag, grid):
    print("span", label)
    tables = [ledger(i, d, grid, start, end) for i, d in enumerate(clicks_by_tag)]
    if min(map(len, tables)) < 10:
        print("insufficient support")
        return None
    means = errors(tables)
    for entry, rule in ranked(means, (0,)):
        vals = tag_errors(means, rule, range(3))
        print(*rule, *(f"{v:.3f}" for v in (*vals, entry)))
    candidate = overall(means, HYPOTHESIS)
    gap, best = margin(means)
    decoy, decoy_rule = ranked(means, (-1800, 1800))[0]
    print(f"later ABC {candidate:.3f} nominal gap {gap:.3f}", best,
          f"decoy gap {decoy-candidate:.3f}", decoy_rule)
    passed = (gap >= 10 and decoy - candidate >= 10
              and max(tag_errors(means, HYPOTHESIS, range(3))) <= 25)
    for lag in SHIFTS[1:]:
        winner, runner = ranked(means, (lag,))[:2]
        same = overall(means, ("11:09", "ABC", lag))
        print("shift", lag, winner[1], f"best {winner[0]:.3f} next {runner[0]:.3f}",
              f"later ABC {same:.3f}")
        if abs(lag) == 120:
            passed &= same < runner[0]
    for i, table in enumerate(tables):
        k = key(HYPOTHESIS, i)
        worst = max(table, key=lambda m: table[m][k])
        spread, rival = margin(means, [j for j in range(3) if i != j])
        print("tag", LABELS[i], "worst minute", worst, f"MAE {table[worst][k]:.3f}",
              f"drop tag gap {spread:.3f}", rival)
    blocks = sorted({m//30 for table in tables for m in table})
    gaps = [(margin(r)[0], b) for b in blocks if (r := errors(tables, b))]
    if gaps:
        lo, hi = min(gaps), max(gaps)
        print("half-hours removed in turn", len(gaps), "of", len(blocks),
              f"gap {lo[0]:.3f} at {lo[1]} to {hi[0]:.3f} at {hi[1]}")
    print("span pass", passed)
    return passed


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("clall", type=Path)
    parser.add_argument("latte", type=Path)
    parser.add_argument("--layer-only", action="store_true", help="verified Fm0 in place of PDF")
    args = parser.parse_args()
    grid = profiles(args.latte, args.layer_only)
    rows = clicks(args.clall)
    tests = [analyze(*s, rows, grid) for s in SPANS]
    print("decision", "inconclusive" if None in tests else "pass" if all(tests) else "fail")
