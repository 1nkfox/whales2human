"""Settlement and controls for the two-bin forecast. Read the plan before use."""
from bisect import bisect_left
from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
from itertools import pairwise
from math import fsum, log, log1p
from pathlib import Path
import runpy
import sys
from types import SimpleNamespace
from typing import NamedTuple


def library():
    lib = Path(__file__).with_name("two_bin.py")
    digest = "5d79d8738fbd83a4b6ccd448ec9154e88884f460b395d7dff3b78bb6a9bb9810"
    if (not __debug__ or lib.is_symlink() or lib.stat().st_size > 100_000
            or sha256(lib.read_bytes()).hexdigest() != digest):
        raise ValueError("Check interpreter and input module")
    return SimpleNamespace(**runpy.run_path(str(lib)))


def settlement(gap, ms):
    if gap is None or gap < 15*ms or gap > 500*ms:
        return 8
    return bisect_left([n*ms for n in (60, 85, 110, 140, 180, 240, 320, 500)], gap)


def outcome(c, groups, ms):
    _, seq = groups[c.key[:2]][c.key[2]]
    j = c.key[3]
    assert seq[j-1] == c.time
    return settlement(seq[j]-c.time if len(seq) > j else None, ms)


def disputed(groups, ms):
    """Match both roles on another tag before choosing a scoring view."""
    bucket = defaultdict(list)
    for (tag, rec), rows in groups.items():
        for i, (role, seq) in rows.items():
            if len(seq) >= 2:
                bucket[tag[:3], len(seq)].append(((tag, rec, i), role, [b-a for a, b in pairwise(seq)]))
    suspect = set()
    for calls in bucket.values():
        for key, role, gaps in calls:
            if role and any(k[0] != key[0] and all(abs(x-y) <= 2*ms for x, y in zip(gaps, other))
                            for k, _, other in calls):
                suspect.add(key)
    return suspect


def closest(c, groups, ms):
    rows = groups[c.key[:2]]
    a, r = c.anchor
    b, j = c.key[2:]
    end = c.time + 500*ms
    best = 11*ms
    for row, n in ((a, r+c.present), (b, j+1)):
        times = rows[row][1][:n]
        for k, (_, seq) in rows.items():
            if row == k or seq[0] > end:
                continue
            for t in times:
                if t > end:
                    continue
                i = bisect_left(seq, t)
                for u in seq[max(0, i-1):i+1]:
                    if u <= end:
                        best = min(best, abs(u-t))
    return best


class Law(NamedTuple):
    p: tuple
    pi: F
    u: tuple


def model(donors, y):
    counts = Counter(y[d.key] for d in donors)
    n = len(donors)
    p = tuple(F(2*counts[k]+1, 2*n+9) for k in range(9))
    pi = F(2*sum(d.early == 1 for d in donors)+1, 2*n+2)
    q = [v/(1-p[8]) for v in p[:8]]
    u = tuple(sum(q[i+1:])-sum(q[:i]) for i in range(8)) + (F(0),)
    assert sum(p) == 1 and sum(a*b for a, b in zip(p, u)) == 0
    return Law(p, pi, u)


def forecast(law, half, strength):
    if half == -1:
        return law.p
    result = tuple(p*(1+strength*(half-law.pi)*u) for p, u in zip(law.p, law.u))
    assert min(result) > 0 and result[8] == law.p[8] and sum(result) == 1
    return result


class Score(NamedTuple):
    issue: tuple
    y: int
    law: Law
    r: F
    active: bool

    @property
    def gain(self):
        return log1p(float(self.r)/2)

    @property
    def absolute(self):
        return log(self.law.p[self.y]) + self.gain


def run(api, cases, y, mode, exclude=frozenset()):
    if mode.startswith("first-"):
        cases = list(api.select(cases, mode))
    get = api.neighbors([c for c in cases if c.key not in exclude], mode)
    result = {}
    for c in cases:
        donors = get(c)
        law = model(donors, y)
        # Issue before settling. The selected training set has no current date.
        assert all(d.tag in api.FIRST and d.tag != c.tag for d in donors)
        active = c.key not in exclude
        x = c.early if active and mode != "B" else -1
        prediction = forecast(law, x, F(1, 2))
        observed = y[c.key]
        r = (x-law.pi)*law.u[observed] if x != -1 else F(0)
        assert prediction[observed] / law.p[observed] == 1+r/2
        result[c.key] = Score(c, observed, law, r, active)
    assert len(result) == len(cases)
    return result


def weights(rows):
    by_call = Counter(c.issue.key[:3] for c in rows)
    calls = Counter(k[0] for k in by_call)
    w = [F(1, len(calls)*calls[c.issue.tag]*by_call[c.issue.key[:3]]) for c in rows]
    assert sum(w) == 1
    return w


def avg(values, w):
    return fsum(x*float(y) for x, y in zip(values, w))


def report(name, rows, value=lambda v: v.gain):
    if not rows:
        print(name, "empty")
        return
    w = weights(rows)
    values = [value(v) for v in rows]
    count = sum(v.active and v.issue.present and v.y != 8 for v in rows)
    print(name, len(rows), sum(v.y == 8 for v in rows), count,
          "%.10f %.10f" % (avg(values, w), fsum(values)/len(values)))


def strength(rows, label, goal=.001):
    w = weights(rows)
    slope = sum(x*v.r for x, v in zip(w, rows))
    values = [float(v.r) for v in rows]

    def gain(z):
        return avg([log1p(z*r) for r in values], w)

    def root(lo, hi, below):
        for _ in range(65):
            z = (lo+hi)/2
            if below(z):
                lo = z
            else:
                hi = z
        return (lo+hi)/2

    if slope <= 0:
        best = 0.
    else:
        best = root(0., 1., lambda z: avg([r/(1+z*r) for r in values], w) > 0)
    interval = None
    if gain(best) >= goal:
        interval = (root(0., best, lambda z: gain(z) < goal),
                    root(best, 1., lambda z: gain(z) >= goal))
    print(label, "derivative, best strength and gain, threshold interval",
          "%.10f %.10f %.10f" % (float(slope), best, gain(best)), interval)
    return interval


def panel(name, tags, all_scores):
    def take(mode):
        return [s for s in all_scores[mode].values() if s.issue.tag in tags]

    active = take("main")
    report(name, active)
    print("density and half", sorted(Counter((min(2, v.issue.count), v.issue.early)
                                             for v in active).items()))
    by_anchor = defaultdict(set)
    for v in active:
        if v.issue.present:
            by_anchor[v.issue.key[:2], v.issue.anchor].add(v.issue.early)
    print("distinct revealed anchors, both halves", len(by_anchor),
          sum(len(x) == 2 for x in by_anchor.values()))
    report("over reverse", active, lambda v: v.gain-log1p(-float(v.r)/2))
    report("over B", active, lambda v: v.absolute-all_scores["B"][v.issue.key].absolute)
    report("B started first", [v for v in active if v.issue.b_first])
    for key in ("first-A", "first-B", "density", "credit", "near2", "near10"):
        sub = take(key)
        report(key, sub)
        if key in ("credit", "near2", "near10"):
            report(key+" clean", [v for v in sub if v.active])
        if key == "density":
            report("density m=1", [v for v in sub if v.issue.count == 1])
    stale = all_scores["stale"]
    matched = [v for v in active if v.issue.key in stale]
    for label, rows in (("matched", matched), ("both", [v for v in matched if v.issue.present
                                                        and stale[v.issue.key].issue.present])):
        report(label+" main", rows)
        report(label+" stale", [stale[v.issue.key] for v in rows])
        report(label+" difference", rows, lambda v: v.gain-stale[v.issue.key].gain)
    for tag in tags:
        by_day = [v for v in active if v.issue.tag == tag]
        report("day "+tag, by_day)
        if tag in ("140b", "143a") and by_day:
            strength(by_day, tag)
    if name == "later":
        for tag in tags:
            report("omit "+tag, [v for v in active if v.issue.tag != tag])
        for seg in sorted({v.issue.key[:2] for v in active}):
            report("omit "+str(seg), [v for v in active if v.issue.key[:2] != seg])
    if "115b" in tags:
        strength([v for v in active if v.issue.tag != "115b"], name+" minus 115b")
    for mode in ("main", "density"):
        sub = take(mode)
        w = weights(sub)
        print(mode, "contributions m=1, multiple",
              *["%.10f" % avg([v.gain*int(min(v.issue.count, 2) == m) for v in sub], w)
                for m in (1, 2)])
        if name == "later":
            for v in sub:
                if v.issue.tag == "115b":
                    print("leverage", v.issue.key, v.issue.anchor, v.issue.count, v.y,
                          v.law.pi, v.law.p[v.y], v.r)
    return strength(active, name)


def check(api):
    assert [settlement(t, 1) for t in (None, 14, 15, 60, 61, 500, 501)] == [8, 8, 0, 0, 1, 7, 8]
    blank = model([], {})
    assert blank.pi == F(1, 2) and set(blank.p) == {F(1, 9)}
    assert forecast(blank, -1, 1) == blank.p
    for x in (0, 1):
        assert forecast(blank, x, 1)[8] == F(1, 9)
    api.self_test()


def main():
    api = library()
    check(api)
    groups = api.read(Path(sys.argv[1]))
    current, _ = api.roster(groups)
    old, _ = api.roster(groups, 650)
    disputed_ids = disputed(groups, api.MS)
    close = {c.key: closest(c, groups, api.MS) for c in current}
    outcomes = {c.key: outcome(c, groups, api.MS) for c in current+old}
    scores = {}
    for name in ("main", "B", "density", "first-A", "first-B", "stale", "credit", "near2", "near10"):
        bad = set()
        if name == "credit":
            bad = {c.key for c in current if c.key[:3] in disputed_ids}
        if name.startswith("near"):
            bad = {k for k, v in close.items() if v <= int(name[4:])*api.MS}
        scores[name] = run(api, old if name == "stale" else current, outcomes, name, bad)
    print("N, missing, active measurable with reveal, weighted mean, pooled mean")
    intervals = {name: panel(name, tags, scores) for name, tags in api.PANELS.items()}
    a, b = intervals["later"], intervals["May"]
    print("common strength reaches .001", bool(a and b and max(a[0], b[0]) <= min(a[1], b[1])))


if __name__ == "__main__":
    main()
