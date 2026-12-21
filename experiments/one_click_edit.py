"""T-21. How far from a shifted copy with one free mark? Units are ns."""
import argparse
import csv
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from itertools import accumulate, combinations
from pathlib import Path
from runpy import run_path
from statistics import mean

S19A = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"
ROWS = "eda4968bac2a3ffd6ce0c72a577d86ed6ac20a361df7ce198523ae7074abe61e"
SAMPLE = F(10**9, 120000)
LIMITS = {"exact": (0, 0), "print": (100, 0), "main": (100, 2*SAMPLE),
          "wide": (100, 100000)}


def difference(a, b):
    return tuple(y-x for x, y in zip(a, b, strict=True))


def widths(gaps, q):
    """Extra spread needed with zero and at most one free click."""
    d = tuple(accumulate(gaps, initial=0))
    edges = [(max(0, abs(d[j]-d[i]) - (j-i)*q), i, j)
             for i, j in combinations(range(len(d)), 2)]
    # Only removing one end of a worst span can possibly help.
    worst, a, b = max(edges)
    best = min(max((v for v, i, j in edges if k != i and k != j), default=0)
               for k in (a, b))
    return worst, best


def planted():
    def trial(offsets):
        steps = difference(offsets[:-1], offsets[1:])
        assert max(map(abs, steps)) <= 10**6
        return widths(steps, 100)

    assert trial([0]*5) == (0, 0)
    for i in range(5):
        assert trial([400000*(j == i) for j in range(5)]) == (399900, 0)
    assert trial([0, 400000, 0, -400000, 0]) == (799800, 399900)
    assert trial([0, 100, 200, 300, 400]) == (0, 0)
    print("synthetic checks passed")


def audit(path, details):
    parent = run_path(str(Path(__file__).with_name("role_audit.py")))
    tags, conflict, _ = parent["load"](path)
    strict = parent["audit"](tags, conflict, 10**6, False)
    double = [(a, b) for a, b in strict if a.role == b.role == 1]
    measured = [(a, b) for a, b in double if parent["distance"](a, b) >= 100000]
    tri = parent["triples"](measured)
    assert (len(strict), len(double), len(tri)) == (225, 42, 22)
    gaps = {(a.row, b.row): difference(a.gaps, b.gaps) for a, b in strict}
    dates = {(a.row, b.row): parent["DATES"][a.tag] for a, b in strict}
    runs = set(p for t in tri for p in t)
    panels = dict(strict=list(gaps), double=[(a.row, b.row) for a, b in double],
                  measured=[(a.row, b.row) for a, b in measured], triple=sorted(runs))

    for q in (0, 100):
        bounds = {p: widths(g, q) for p, g in gaps.items()}
        controls = {p: [widths(g[k:]+g[:k], q)[1] for k in range(1, len(g))]
                    for p, g in gaps.items()}
        if details:
            for p, (raw, one) in sorted(bounds.items()):
                print("link", q, *p, dates[p], raw, one, int(p in runs))
        scores = [(min(bounds[p][1] for p in t), t) for t in tri]
        for w, t in sorted(scores, key=lambda s: (-s[0], s[1])):
            if details:
                print("triple", q, w, t)
        best, witness = min(scores, key=lambda s: (-s[0], s[1]))
        print("best minimum", q, best, witness, [bounds[p][1] for p in witness])
        for label, (quantum, spread) in LIMITS.items():
            if quantum != q:
                continue
            survive = [t for v, t in scores if v > spread]
            print(label, "triples outside", len(survive), "/", len(tri), "links",
                  len({p for t in survive for p in t}), "without April 29",
                  sum(dates[t[0]] != "2014-04-29" for t in survive))
            for name, ids in panels.items():
                for date in [None, *sorted(set(dates.values()))]:
                    part = [p for p in ids if date is None or dates[p] == date]
                    if not part:
                        continue
                    control = mean(mean(v <= spread for v in controls[p]) for p in part)
                    print(label, name, date or "all", len(part), "fit zero, one",
                          *(sum(bounds[p][k] <= spread for p in part) for k in (0, 1)),
                          "rotated fraction", round(control, 7))


def timing(log, table, details):
    # Read only row locators. Regenerate the scores from the decimal gaps.
    locators = []
    for line in log.read_text().splitlines():
        if line.startswith("timing 3 "):
            s = line.split()
            locators.append(" ".join(s[2:4]+s[5:9])+"\n")
    if sha256("".join(locators).encode()).hexdigest() != ROWS:
        raise ValueError("Expected the original #616 --details output in order")
    if sha256(table.read_bytes()).hexdigest() != S19A:
        raise ValueError("Expected the pinned S19A table")
    with table.open(encoding="utf-8-sig", newline="") as f:
        calls = dict(enumerate(csv.DictReader(f), 2))

    @lru_cache(None)
    def times(i):
        c = calls[i]
        intervals = tuple(F(c[f"ICI{k}"])*10**9 for k in range(1, int(c["nClicks"])))
        return intervals, F(c["TsTo"])*10**9 + sum(intervals)

    @lru_cache(None)
    def link(a, b):
        g = difference(times(a)[0], times(b)[0])
        return {q: widths(g, q) for q in (0, 100)}

    rows = []
    tick = 100000000
    for row in locators:
        ids = list(map(int, row.split()))
        pairs = list(zip(ids[::2], ids[1::2]))
        a, b = pairs[0]
        target = times(b)[1] // tick
        pred, pen = [], []
        for u, v in pairs[1:]:
            end = times(a)[1]+times(v)[1]-times(u)[1]
            pred.append(end // tick)
            pen.append((end-times(v)[0][-1]+times(u)[0][-1]) // tick)
        scores = [link(*p) for p in pairs]
        if details:
            print("case", *ids, *(s[100][1] for s in scores), target, *pred, *pen)
        rows.append((calls[a]["Tag"][:5], pairs, scores, target, pred, pen))
    assert len(rows) == 104
    for name, (q, w) in {"original": (0, -1), **LIMITS}.items():
        for day in [None, *sorted({r[0] for r in rows})]:
            pool = [r for r in rows if day is None or r[0] == day]
            kept = [r for r in pool if all(s[q][1] > w for s in r[2])]
            links = {tuple(sorted(p)) for r in kept for p in r[1]}
            print(name, day or "all", "kept dropped links", len(kept), len(pool)-len(kept),
                  len(links), "target fits", sum(r[2][0][q][1] <= w for r in pool),
                  "hits", *(sum(r[4][i] == r[3] for r in kept) for i in (0, 1)),
                  "different", sum(r[4][0] != r[4][1] for r in kept),
                  "penultimate changes", *(sum(r[4][i] != r[5][i] for r in kept) for i in (0, 1)),
                  "hits", *(sum(r[5][i] == r[3] for r in kept) for i in (0, 1)))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dialogue", type=Path)
    parser.add_argument("--details", action="store_true")
    parser.add_argument("--timing", type=Path)
    parser.add_argument("--table", type=Path)
    args = parser.parse_args()
    if bool(args.timing) != bool(args.table):
        parser.error("Use --timing and --table together")
    planted()
    audit(args.dialogue, args.details)
    if args.timing:
        timing(args.timing, args.table, args.details)
