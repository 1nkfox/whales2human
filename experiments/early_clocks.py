"""T-596. Rebuild T-244 clocks using progressively available matches."""
import argparse
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vowel_move as vm


def links(a, b, codas):
    # Work in the parent's lexical tag order even on reverse forecasts.
    sign = 1 if a < b else -1
    return sorted((sign*(y.start-x.start), x.end, y.end, x.row, y.row)
                  for x in codas[a] if x.n >= 3 for y in codas[b] if vm.same(x, y))


def estimate(matches, sign):
    best = left = start = 0
    for right, link in enumerate(matches):
        while link[0] - matches[left][0] > 3:
            left += 1
        if right-left+1 > best:
            best, start = right-left+1, left
    group = matches[start:start+best]
    reused = any(len({r[k] for r in group}) < best for k in (3, 4))
    if best < 5:
        return None, best, reused, False
    mid = median(r[0] for r in group)
    tied = any(matches[k+best-1][0] - matches[k][0] <= 3 and
               median(r[0] for r in matches[k:k+best]) != mid
               for k in range(len(matches)-best+1))
    return sign*mid, best, reused, tied


def relocate(c, t, marks, flagged, sensor):
    b = c["pair"][1]
    hist = [r for r in marks if r.claimed and t-vm.HIST <= r.end <= t]
    if any((b, r.row) in flagged for r in hist):
        return None, "duplicate"
    good = sorted((r for r in marks if r.valid), key=lambda r: r.start)
    if not good[0].start <= t <= good[-1].end:
        return None, "span"
    p, q, fs = sensor
    k, h, ph = vm.index(fs, t), round(fs*vm.HORIZON), round(fs*vm.PITCH_H)
    if (k < h or k+h >= len(p) or
            not all(np.isfinite(v[k-h:k+h+1]).all() for v in (p, q))):
        return None, "coverage"
    x = [p[k], p[k]-p[k-h], q[k], abs(q[k]-q[k-ph]), *c["x"][4:-1],
         float(sum(r.valid for r in hist))]
    return dict(c, x=x, y=p[k+h]-p[k]), "kept"


def score(label, cases, details):
    if len({c["date"] for c in cases}) < 2:
        print(label, "too few dates", len(cases))
        return
    gain, folds, base, cue, _ = vm.lodo(
        cases, np.array([c["y"] for c in cases]), np.array([c["cue"] for c in cases]))
    print(label, len(cases), "gain", gain)
    for date, (n, b, f) in folds.items():
        print(label, date, n, b, f, b-f)
    print(label, "base cue", *(np.mean([v[k] for v in folds.values()]) for k in (1, 2)))
    print(label, "wins", int(sum(base > cue)), "ties", int(sum(base == cue)))
    print(label, "omit from average", *(np.mean([b-f for d, (_, b, f) in folds.items()
                                                if d != day]) for day in folds))
    if details:
        for c, x, y in zip(cases, base, cue):
            print("loss", label, c["row"], x, y)


def run(root, details):
    cases = vm.build(root)
    codas, dates = vm.load(root)
    flagged = vm.flags(codas, dates)
    starts = {r.row: r.start for records in codas.values() for r in records}
    counts = defaultdict(Counter)
    offsets, cache, sensors = {}, {}, {}
    kept = []
    for c in cases:
        a, b = pair = c["pair"]
        sign = 1 if a < b else -1
        if pair not in cache:
            cache[pair] = links(a, b, codas)
            offsets[pair], n, reused, tied = estimate(cache[pair], sign)
            lo, hi = sorted(pair)
            assert (sign*offsets[pair], n) == vm.clock(codas[lo], codas[hi])
            print("links", a, b, len(cache[pair]), n, reused, tied)
        if b not in sensors:
            sensors[b] = vm.sensors(root, b, dates[b])
        fs = sensors[b][2]
        ta, tb = c["t0"], c["t0"] + offsets[pair]
        ref = vm.index(fs, tb)
        check, _ = relocate(c, tb, codas[b], flagged, sensors[b])
        assert check["x"] == c["x"] and check["y"] == c["y"]
        begin = starts[c["row"]]
        cuts = {
            "strict": lambda x, y: x < ta and y < tb,
            "anyB": lambda x, y: x < ta,
            "inclusive": lambda x, y: x <= ta and y <= tb,
            "guard": lambda x, y: x < ta-30 and y < tb-30,
            "throughA": lambda x, y: x <= ta,
            "before": lambda x, y: x < begin and y < begin+offsets[pair],
        }
        for mode, accept in cuts.items():
            count = counts[mode, c["date"]]
            eligible = [r for r in cache[pair] if accept(r[1], r[2])]
            off, n, reused, tied = estimate(eligible, sign)
            count["N"] += 1
            status, shift = "absent", None
            if off is not None:
                shift = vm.index(fs, ta+off)-ref
                status = "earlier" if shift < 0 else "later" if shift > 0 else "same"
                count["reused"] += int(reused)
                count["tied"] += int(tied)
                count["max"] = max(count["max"], abs(shift))
            count[status] += 1
            reason = "-"
            if mode == "strict" and off is not None:
                revised = [r for r in cache[pair] if r[1] < ta and r[2] < ta+off]
                again = estimate(revised, sign)[0]
                count["unstable"] += int(again != off)
                new, reason = relocate(c, ta+off, codas[b], flagged, sensors[b])
                count[reason] += 1
                if new:
                    kept.append((c, new, off <= offsets[pair]))
            if details:
                print("anchor", mode, c["row"], a, b, ref, n, off, shift, reason)

    print("distinct rows", len({c["row"] for c in cases}))
    for key, count in sorted(counts.items()):
        print(*key, dict(count))
    strict = [v for (mode, _), v in sorted(counts.items()) if mode == "strict"]
    for i in range(len(strict)):
        rest = sum(strict[:i]+strict[i+1:], Counter())
        print("delete date", i+1, rest["same"], rest["N"])
    score("original", cases, details)
    for label, sample in [("common", kept), ("no_later", [r for r in kept if r[2]])]:
        score(label+"_full", [r[0] for r in sample], details)
        score(label+"_prefix", [r[1] for r in sample], details)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--rows", action="store_true")
    args = parser.parse_args()
    run(args.root, args.rows)
