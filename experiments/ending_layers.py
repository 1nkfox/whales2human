"""How many of S05's short links must follow W01 hits? See ending-interval-audit.md."""
import argparse
import importlib.util
from collections import defaultdict
from itertools import pairwise
from pathlib import Path

spec = importlib.util.spec_from_file_location("intervals", Path(__file__).with_name("ending_interval_audit.py"))
audit = importlib.util.module_from_spec(spec)
spec.loader.exec_module(audit)
MS = 10**6


def band(t):
    return int(t >= 300*MS) + int(t >= 600*MS)


def observed(rows):
    """Map noninitial starts to their actual predecessors. Check #159 separately."""
    layers, active = defaultdict(list), []
    for r in sorted(rows.values(), key=lambda c: (c.start, c.line)):
        active = [(t, n) for t, n in active if t >= r.start]
        level = 1+max((n for t, n in active), default=0)
        if level != int(r.label) or r.end < r.start:
            raise ValueError(f"Check row {r.line} against overlap ordering")
        active.append((r.end, level))
        layers[r.label].append(r.line)
    edges = {b: a for layer in layers.values() for a, b in pairwise(layer)}
    if any(rows[a].end >= rows[b].start for b, a in edges.items()):
        raise ValueError("Released edges not feasible")
    return edges


def counts(rows, edges, cutoff):
    short = [a for b, a in edges.items() if rows[b].start-rows[a].end < cutoff]
    return len(short), sum(rows[a].state == "hit" for a in short)


def bounds(rows, edges, cutoff, fixed):
    """Sweep successor starts. The only ends needing identities are recent unused ones."""
    starts = sorted(edges, key=lambda b: (rows[b].start, b))
    ends = sorted(edges.values(), key=lambda a: (rows[a].end, a))
    target, _ = counts(rows, edges, cutoff)
    horizon = 600*MS if fixed else cutoff
    # State: remaining recent ends, number of short links made. Each value holds
    # the least and greatest hit counts and a path to each, using None for any old end.
    states = {((), 0): [(0, None, None)]*2}
    released = 0
    for used, b in enumerate(starts):
        t = rows[b].start
        begin = released
        while released < len(ends) and rows[ends[released]].end < t:
            released += 1
        new = tuple(ends[begin:released])
        required = band(t-rows[edges[b]].end)
        following = {}
        for (prev, total), paths in states.items():
            recent = tuple(a for a in prev+new if t-rows[a].end < horizon)
            # Every previous choice used exactly one end. Older free ends
            # are interchangeable and cannot be short again.
            any_old = released-used > len(recent)
            for a in recent + ((None,) if any_old else ()):
                gap = horizon if a is None else t-rows[a].end
                if fixed and band(gap) != required:
                    continue
                n = total + (gap < cutoff)
                if n > target or n+len(starts)-used-1 < target:
                    continue
                key = (tuple(k for k in recent if k != a), n)
                hit = int(gap < cutoff and rows[a].state == "hit")
                best = following.setdefault(key, [None, None])
                for j, path in enumerate(paths):
                    score = path[0]+hit
                    if best[j] is None or (score < best[j][0] if j == 0 else score > best[j][0]):
                        best[j] = (score, path, a)
        states = following

    for score, path, a in states[(), target]:
        assigned = {}
        for b in reversed(starts):
            assigned[b] = a
            _, path, a = path
        # Fill placeholders chronologically with the oldest free end.
        chosen = set(assigned.values())
        free = iter(k for k in ends if k not in chosen)
        for b in starts:
            if assigned[b] is None:
                assigned[b] = next(free)
        if (set(assigned.values()) != set(ends) or counts(rows, assigned, cutoff) != (target, score)
                or any(rows[p].end >= rows[b].start for b, p in assigned.items())
                or fixed and any(band(rows[b].start-rows[p].end) != band(rows[b].start-rows[edges[b]].end)
                                 for b, p in assigned.items())):
            raise ValueError("Invalid extremal assignment")
        yield score, assigned


def swaps(rows, edges):
    """Try exchanging a hit's and a non-hit's successors, preserving each start's bin."""
    for b, a in edges.items():
        if rows[a].state != "hit":
            continue
        for d, c in edges.items():
            if rows[c].state == "hit":
                continue
            old = rows[b].start-rows[a].end, rows[d].start-rows[c].end
            new = rows[b].start-rows[c].end, rows[d].start-rows[a].end
            if min(new) > 0 and band(old[0]) != band(old[1]) and list(map(band, old)) == list(map(band, new)):
                yield a, b, c, d, *old, *new


def run(path, details):
    segments = defaultdict(dict)
    for r in audit.read(path, "birth"):
        segments[r.rec][r.line] = r
    by_cut = defaultdict(list)
    print("segment cutoff_ms hit_links other_links short short_hit min max fixed_min fixed_max")
    for name, rows in sorted(segments.items()):
        edges = observed(rows)
        nh = sum(rows[a].state == "hit" for a in edges.values())
        for ms in (300, 600):
            result = [nh, len(edges)-nh, *counts(rows, edges, ms*MS)]
            for fixed in (False, True):
                for side, (score, links) in enumerate(bounds(rows, edges, ms*MS, fixed)):
                    result.append(score)
                    if details:
                        for b in sorted(links):
                            print("link", name, ms, int(fixed), side, links[b], b)
            h, other, total, obs, lo, hi, flo, fhi = result
            if not (lo <= flo <= obs <= fhi <= hi):
                raise ValueError("Non-nested bounds")
            print(name, ms, *result)
            by_cut[ms].append((name, result))
        for pair in swaps(rows, edges):
            print("swap", name, *pair)
    for ms, parts in by_cut.items():
        for omit in [None]+[name for name, _ in parts]:
            values = [sum(col) for col in zip(*(v for name, v in parts if name != omit))]
            h, other, total, *scores = values
            # Percentage points, using fixed disjoint denominators.
            diff = [100*(k/h-(total-k)/other) for k in scores]
            print("omit" if omit else "all", omit or "-", ms, *values, "pp", *(f"{v:.6f}" for v in diff))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("birth", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    run(args.birth, args.details)
