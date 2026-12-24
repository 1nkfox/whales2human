"""T-2525. Run with the same clall.txt as T-1229. See hunt-slots-plan.md."""
from collections import defaultdict
from functools import partial
from itertools import permutations
from math import floor
from pathlib import Path
from statistics import fmean
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import checks as old
from checks import cs


def swap_times(date, number, g, a, k):
    """Exchange two retained lengths on A. Check room for both assignments."""
    w, offset = g.whale[a], g.offset[a]
    slots = np.flatnonzero(g.useful[a] & w.seen_start)
    flags = np.concatenate([
        cs.shared(w.t+offset, v.t+o)-offset for v, o in zip(g.whale, g.offset)
        if v is not w and date in cs.SHARED_CLICKS
    ] or [[]])
    high = cs.SPAN.get((date, number, g.tags[a]), (0, np.inf))[1]
    low = cs.QUIET.get(date, 0)-offset
    length = w.end-w.start
    for j in slots:
        if abs(length[j]-length[k]) < 60:
            continue
        pair = np.array([k, j])
        ends = w.start[pair]+length[pair[::-1]]
        if (np.all(ends+480 <= w.start[pair+1]+1e-7)
                and np.all((ends >= low) & (ends <= high))
                and not cs.beside(ends, flags).any()):
            yield j, ends[0]


def comparison(start, allowed, mask, minutes, d, at):
    c = floor(at-start)-300
    if 0 <= c < len(cs.AGE) and allowed[c]:
        others = tuple(np.flatnonzero(mask[:, c]))
        if others:
            return others, float(minutes[d])-fmean(minutes[j] for j in others)
    return None


def originals(date, groups, tables):
    own = old.joined(groups, tables)
    for number, (g, t) in enumerate(zip(groups, tables)):
        blocks = defaultdict(list)
        roles = range(len(g.tags))
        rows = old.find(g, t, old.TRUE[len(g.tags)], near=180, far=900)
        for (b, a), (i, dives, columns, times, ok) in zip(permutations(roles, 2), rows, strict=True):
            assert i == b
            stops = np.flatnonzero(g.useful[a] & g.whale[a].seen_start)
            for h in np.flatnonzero(ok[0]):
                col = columns[0, h]
                if np.isfinite(own[number][b][:, col]).sum() > 1:
                    blocks[b, dives[0, h]].append((a, stops[h], times[0, h], col))

        for (b, d), events in blocks.items():
            w, eligible = g.whale[b], np.isfinite(own[number][b])
            minutes = (w.end-w.start)/60
            for a, k, when, _ in events:
                # Hold any other stop in this B hunt at its original age.
                keep = np.ones(len(minutes), bool)
                keep[d] = False
                for x, y, _, c in events:
                    if (a, k) != (x, y):
                        keep &= eligible[:, c]

                evaluate = partial(comparison, w.start[d], np.isfinite(t[b][d]),
                                   keep[:, None] & eligible, minutes, d)
                observed = evaluate(when)
                if observed is None:
                    continue
                key = (g.tags[a], int(k)+1, g.tags[b], int(d)+1)
                delta = g.offset[a]-g.offset[b]
                yield date, key, observed, (number, g, a, k, delta, when, evaluate)


def main(path):
    if not __debug__:
        raise SystemExit("Run without -O so the input hash check is active")
    _, _, groups, tables = old.build(cs.read(path))
    rows = [r for date in sorted(old.MEASURED) for r in originals(date, groups[date], tables[date])]
    actual = defaultdict(list)
    for date, _, (_, score), _ in rows:
        actual[date].append(score)
    mean = fmean(map(fmean, actual.values()))
    print("recount", len(actual), len(rows), round(mean, 4))
    if len(actual) != 7 or len(rows) != 12 or round(mean, 2) != -5.74:
        raise ValueError("T-1229 recount differs")

    differences, affected = defaultdict(list), set()
    available = kept = changed = 0
    guards = {-60: [0, 0], 60: [0, 0]}
    print("A run B run | actual | available lost same different | min max | changes >=1 | -60 +60")
    for date, key, (others, score), refs in rows:
        number, g, a, k, delta, when, evaluate = refs
        moved = [evaluate(end+delta) for _, end in swap_times(date, number, g, a, k)]
        values = [r[1] for r in moved if r]
        same = sum(1 for r in moved if r and r[0] == others)
        large = sum(abs(x-score) >= 1 for x in values)
        available += bool(moved)
        kept += bool(values)
        if large:
            changed += 1
            affected.add(date)
        if values:
            differences[date].append(score-fmean(values))
        guard = []
        for shift, counts in guards.items():
            r = evaluate(when+shift)
            counts[0] += r is None
            counts[1] += bool(r and abs(r[1]-score) >= 1)
            guard.append(round(r[1], 4) if r else "lost")
        bounds = (round(min(values), 4), round(max(values), 4)) if values else ("-", "-")
        print(*key, round(score, 4), len(moved), len(moved)-len(values), same, len(values)-same,
              *bounds, large, *guard)
    by_date = {d: fmean(v) for d, v in differences.items()}
    for date, v in actual.items():
        leave = [x for d, x in by_date.items() if d != date]
        print(date, len(v), round(fmean(v), 4), "paired", len(differences[date]),
              round(by_date[date], 4) if date in by_date else "-",
              "without", round(fmean(leave), 4) if leave else "-")
    print("actual minus substitute", round(fmean(by_date.values()), 4) if by_date else "-")
    print("guards lost, changed by >=1", guards)
    print("available, retained, changed, dates changed", available, kept, changed, len(affected))
    print("insufficient" if available < 6 else "sensitive" if changed >= 6 else "failed")


if __name__ == "__main__":
    main(sys.argv[1])
