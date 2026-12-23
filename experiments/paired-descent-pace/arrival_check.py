"""T-2126. Recheck all six decisions with disjoint clock references. See arrival-plan.md."""

import argparse
import sys
from bisect import bisect_left, bisect_right
from collections import Counter
from itertools import chain
from pathlib import Path

import numpy as np
from scipy.spatial import cKDTree

sys.path.insert(0, str(Path(__file__).resolve().parent))
import movement as m
import score as s
from arrival import assess

U = s.SEC
CONTROL = ("sw19_248a", "sw19_248b")


def signatures(t):
    # Seven gaps in integer microseconds. Compare variance without square roots.
    if len(t) < 8:
        return np.array([], int), np.empty((0, 7))
    gaps = np.lib.stride_tricks.sliding_window_view(np.diff(t), 7)
    ids = np.flatnonzero((gaps.min(1) >= 200_000) & (gaps.max(1) <= 3 * U))
    g = gaps[ids]
    keep = 7 * (g * g).sum(1) - g.sum(1) ** 2 > (7 * 25_000) ** 2
    return ids[keep], g[keep]


def reciprocal(left, right):
    i, a = signatures(left)
    j, b = signatures(right)
    near = cKDTree(a).query_ball_tree(cKDTree(b), 2000, p=np.inf)
    uses = Counter(chain.from_iterable(near))
    return [(int(i[k]), int(j[x[0]])) for k, x in enumerate(near) if len(x) == 1 and uses[x[0]] == 1]


def runs(starts, n):
    result = []
    for i, j in sorted(starts, key=lambda v: (v[0] - v[1], v[0])):
        seq = [(i + k, j + k) for k in range(n)]
        if result and (i, j) in result[-1][1 - n :]:
            result[-1].extend(seq[result[-1][-1][0] - i + 1 :])
        else:
            result.append(seq)
    return sorted(result)


def references(a, b, start, first):
    left = a.t[: bisect_left(a.t, start)]
    right = b.t[: bisect_left(b.t, first - 300 * U)]
    matches = reciprocal(left, right)
    times = sorted({(left[i + k], right[j + k]) for i, j in matches for k in range(8)})
    bouts = []
    last = None
    for u, v in times:
        if last is None or u - last > 60 * U:
            bouts.append([])
        bouts[-1].append((u / U, v / U))
        last = u
    return len(matches), bouts


def data(a, b, pairs):
    return [(a.t[i] / U, b.t[j] / U, abs(a.z[a.t[i]] - b.z[b.t[j]]) / 1600) for i, j in pairs]


def nominal(run, shift, cap):
    return assess(run, clock=(shift, shift), error=0, ppm=0, cap=cap)


def control(tracks):
    a, b = (tracks[tag] for tag in CONTROL)
    pairs = reciprocal(a.t, b.t)
    nearby = [(i, j) for i, j in pairs if abs(b.t[j] + 6586 * U - a.t[i]) <= 2_500_000]
    groups = runs(nearby, 8)
    print(
        "one animal: unique, near, runs, paired marks",
        len(pairs),
        len(nearby),
        len(groups),
        sum(map(len, groups)),
    )
    for cap in [1.0, 2.5]:
        counts = Counter()
        for group in groups:
            obs = data(a, b, group)
            fit = nominal(obs, 6586, cap)
            key = "early" if max(obs[-1][0], obs[-1][1] + 6586) < 36900 else "other"
            counts[key, fit.first, fit.paths] += 1
        print("point order, paths", cap, dict(counts))


def query(a, b, f, history, delta):
    op = a.opens[f.history if history else f.i]
    marks = op.marks
    if history:
        end = min(op.start + 1200 * U, next((u for u in a.starts if u > op.start), a.t[-1] + 1))
        marks = a.t[bisect_left(a.t, op.start + 600 * U) : bisect_left(a.t, end)]
    return op.start, m.matches(a, b, f, delta, marks, indices=True)


def relative(dt):
    return "before" if dt < -20000 else "after" if dt > 20000 else "touch"


def inspect(a, b, f, start, starts, history):
    groups = runs(starts, 6)
    pairs = set(chain.from_iterable(groups))
    reused = [sum(n > 1 for n in Counter(p[k] for p in pairs).values()) for k in (0, 1)]
    clean = not any(reused)
    first = b.t[min(j for i, j in pairs)]
    refs, bouts = references(a, b, start, first)
    onset = b.opens[f.j].start
    offset = a.opens[f.i].start + f.lag - onset  # add to B for A's local scale
    label = f"{a.tag}.{(f.history if history else f.i) + 1}>{b.tag}.{f.j + 1}"
    print(
        label,
        "starts/runs/pairs",
        len(starts),
        len(groups),
        len(pairs),
        "competing",
        not clean,
        "earlier starts/bouts",
        refs,
        len(bouts),
    )
    passed = clean and len(bouts) >= 2
    earlier = list(chain.from_iterable(bouts))
    if clean:
        for cap in [1.0, 2.5]:
            all_marks = data(a, b, sorted(pairs))
            result = assess(all_marks, earlier, cap=cap, error=0, ppm=0)
            print(
                "  joint",
                cap,
                "changes to B in ms",
                {
                    k: tuple(round((end - offset / U) * 1000, 3) for end in bounds)
                    for k, bounds in result.offsets.items()
                },
            )
    else:
        print("  reused marks A, B", *reused)
    for group in groups:
        obs = data(a, b, group)
        times = [b.t[group[k][1]] for k in [0, -1]]
        beat = not history and any(120 * U < a.t[i] - start <= 180 * U for i, j in group[1:])
        print(
            "  marks",
            len(group),
            "beat",
            beat,
            "vs start/decision",
            *[relative(t - onset) for t in times],
            relative(times[-1] - onset - 180 * U),
            "B span s",
            *(round((t - onset) / U, 3) for t in times),
        )
        for cap in [1.0, 2.5]:
            point = nominal(obs, offset / U, cap)
            fit = assess(obs, earlier, cap=cap)
            witness = assess(obs, earlier, cap=cap, error=0, ppm=0)
            fits = [fit] + [
                assess(obs, chain.from_iterable(bouts[:k] + bouts[k + 1 :]), cap=cap) for k in range(len(bouts))
            ]
            passed &= all(r.first == "A" and "A" in r.paths for r in fits)
            print(
                "  cap",
                cap,
                "point",
                point.first,
                point.paths,
                "prior",
                fit.first,
                fit.paths,
                "exact",
                witness.paths,
                "lag s",
                *(round(x, 6) for x in fit.delay),
                "drop",
                dict(Counter((r.first, r.paths) for r in fits[1:])),
            )
    print("  robust A", passed)
    return passed


def cases(tracks, days, history, may, march):
    counts, passed = Counter(), Counter()
    for f in m.screen(tracks, days, admit=not history).values():
        if isinstance(f, str) or (history and f.history is None):
            continue
        a, b = tracks[f.a], tracks[f.b]
        counts["issues"] += 1
        start, hits = query(a, b, f, history, 0)
        counts[0] += bool(hits)
        for delta in [-60, 60]:
            counts[delta] += bool(query(a, b, f, history, delta)[1])
        if not hits:
            continue
        # Replace later rows with a far-future sentinel. Rebuild the issue and all clock inputs.
        cutoff = b.opens[f.j].start + 180 * U
        shift = b.opens[f.j].start - f.lag - a.opens[f.i].start

        def changed(tag, end):
            return s.Track(
                tag.tag, {**{t: tag.z[t] for t in tag.t[: bisect_right(tag.t, end)]}, end + 86400 * U: 0.0}
            )

        left, right = changed(a, cutoff - shift), changed(b, cutoff)
        check = s.issue(f.day, left, right, f.j, shift, not history)
        assert check == f and query(left, right, check, history, 0) == (start, hits)
        first = min(b.t[j] for i, j in hits)
        assert references(left, right, start, first) == references(a, b, start, first)
        if inspect(a, b, f, start, hits, history):
            passed[f.day] += 1
        if f.day == "2018-05-20":
            for i, j in hits:
                query_pair = {tag.tag[-1]: tuple(t / U for t in tag.t[k : k + 6]) for tag, k in [(a, i), (b, j)]}
                may.add((query_pair["a"], query_pair["b"]))
        if f.day == "2015-03-02":
            march[f.a[-1]] = [
                tuple(t / U for t in (a.t[i : i + 6] if a.tag.endswith("b") else b.t[j : j + 6])) for i, j in hits
            ]
    print("history" if history else "opening", dict(counts), "passed", dict(passed))


if __name__ == "__main__":
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("clall", type=Path)
    args.add_argument("may_audio", type=Path, nargs="?", help="S04 folder for 20 May audio and annotations")
    args.add_argument("--stereo", type=Path, help="root with S07 and S19A for the March coverage check")
    opts = args.parse_args()
    tracks = s.read(opts.clall, chain(CONTROL, *(d.keys() for d in m.NEW.values())))
    may, march = set(), {}
    for days in [m.OLD, m.NEW]:
        for history in [False, True]:
            cases(tracks, days, history, may, march)
    control(tracks)
    if opts.stereo:
        from clip_check import check_stereo

        check_stereo(opts.stereo, march)
    if opts.may_audio:
        from clip_check import check_audio

        check_audio(opts.may_audio, sorted(may))
