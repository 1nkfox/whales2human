"""T-59 audit. Link without roles or pulse values, then remeasure the fixed contrast."""
import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median, mean
from runpy import run_path
from types import SimpleNamespace

import numpy as np


def sibling(file):
    return SimpleNamespace(**run_path(str(Path(__file__).with_name(file))))


turn = sibling("cumulative_turn.py")
T, MS = turn.T, turn.MS
EXTRA = ("106b", "114a", "119b", "078b", "078c", "090a")
TAGS = turn.DEVELOP + EXTRA


def gaps(c):
    return tuple(v - u for u, v in zip(c.marks[:4], c.marks[1:5]))


def links(left, right):
    def starts(calls):
        return [(c, gaps(c)) for c in calls if len(c.marks) >= 5 and min(gaps(c)) >= 15 * MS]

    a, b = starts(left), starts(right)
    edges = [
        (u.t - v.t, u, v) for u, x in a for v, y in b if max(abs(i - j) for i, j in zip(x, y)) <= 2 * MS
    ]
    if not edges:
        return [], []
    _, start = max((sum(o <= q < o + T // 2 for q, _, _ in edges), -o) for o, _, _ in edges)

    def unique(lo):
        edge = [(u, v) for off, u, v in edges if lo <= off < lo + T // 2]
        n = Counter(c.row for pair in edge for c in pair)
        return [(u, v) for u, v in edge if n[u.row] == n[v.row] == 1]

    matches = unique(-start)
    decoy = [len(unique(-start + i * 30 * T)) for i in range(-10, 11) if i]
    return matches, decoy


def lower(u, v):
    # Signed margin in metres, to be floored at zero. Constant clock offsets cancel.
    span = (abs(u) + abs(v)) / T
    error = 0.008 + 0.001 * span
    return (1400 * ((u - v) / T - error) - 10 * (span + error)) / 2


def strict(a, b, x, y, marks, refs):
    """Post hoc. Unique over the entire other deployment, all five marks clean."""

    def clean(q, table):
        return not table.problem(q, float("inf")) and all(
            row == q.row or abs(t - u) > 2 * MS for t in q.marks[:5] for u, row in table.clicks
        )

    for u, v in ((a, x), (b, y)):
        for q, r in ((u, v), (v, u)):
            i, j = q.rec[2:6], r.rec[2:6]
            options = [
                c.row
                for c in marks[j].calls
                if len(c.marks) >= 5 and max(abs(m - n) for m, n in zip(gaps(c), gaps(q))) <= MS // 10
            ]
            if options != [r.row]:
                return "gap"
            s = refs[i].match(q, float("inf"))
            if (
                not s
                or len(s.marks) < 5
                or any(abs(m - n) > 2 * MS for m, n in zip(gaps(q), gaps(s)))
                or not (clean(q, marks[i]) and clean(s, refs[i]))
            ):
                return "marks"
    return "strict" if abs((a.t - b.t) - (x.t - y.t)) <= 10 * MS else "drift"


def agreement(readings):
    """Expected error over all circular rotations including zero, by segment."""
    groups = defaultdict(list)
    for key, c, d in readings:
        groups[key].append((c, d))
    n = len(readings)
    err = mean(abs(a - b) for _, a, b in readings)
    null = sum(sum(abs(a - b) for a, _ in g for _, b in g) / len(g) for g in groups.values()) / n
    table = Counter((a > 0.20, b > 0.20) for _, a, b in readings)
    return n, len(groups), err, null, dict(table)


def compare(tag, other, hits, events, marks, refs, raw):
    left, right = marks[tag], marks[other]
    paired = {x.row: y for x, y in hits}
    clean = [
        (x, y)
        for x, y in hits
        if not left.problem(x, x.marks[2] + 50 * MS) and not right.problem(y, y.marks[2] + 50 * MS)
    ]
    bounds, rows, stress = [], [], []
    counts = Counter()
    values = {}
    for e in events:
        a, b = e.current, e.previous
        if a.row in paired:
            counts["linked"] += 1
            aa = paired[a.row]
            if (a, aa) in clean:
                for c, cc in clean:
                    u, v = a.t - c.t, aa.t - cc.t
                    if (
                        a.rec == c.rec
                        and aa.rec == cc.rec
                        and a.row != c.row
                        and max(abs(u), abs(v)) <= 5 * T
                    ):
                        bounds.append((lower(u, v), a.row, aa.row, c.row, cc.row, u / T, v / T))
        if a.row not in paired or b.row not in paired:
            counts["no pair"] += 1
            continue
        x, y = paired[a.row], paired[b.row]
        cut = x.marks[2] + 50 * MS
        if y.t >= x.t or y.rec != x.rec:
            counts["order"] += 1
        elif not (x.usable() and y.usable()):
            counts["quality"] += 1
        elif right.problem(x, cut) or right.problem(y, cut):
            counts["interference"] += 1
        elif any(gaps(q) == gaps(r) or q.pulses == r.pulses for q, r in ((a, x), (b, y))):
            counts["identical"] += 1
        else:
            status = strict(a, b, x, y, marks, refs)
            counts[status] += 1
            z = min(0.5, abs(median(x.pulses) - median(y.pulses)) / T)
            values[a.row] = z
            rows.append(((a.rec, x.rec), e.cue, z))
            if status == "strict":
                stress.append(rows[-1])
            print("reading", tag, a.row, b.row, x.row, y.row, e.cue, z, abs(e.cue - z), status)
            if (e.cue > 0.2) != (z > 0.2):
                show_difference(a, b, x, y, raw)
    print("funnel", tag, dict(counts))
    best = max(bounds, default=None)
    print(
        "bounds",
        tag,
        len(bounds),
        len({k[1] for k in bounds}),
        "max m",
        max(0, best[0]) if best else None,
        "signed",
        best,
    )
    print("agreement", tag, *agreement(rows))
    if stress:
        print("strict", tag, *agreement(stress))
    return values, rows


def show_difference(a, b, x, y, raw):
    def change(q, r, n):
        def spacing(c):
            return median(float(raw[c.row][f"IPI{i}"]) for i in range(1, n + 1))

        return round(abs(spacing(q) - spacing(r)), 7)

    delay = abs((a.t - b.t) - (x.t - y.t)) / MS
    gap = max(abs(m - n) / MS for u, v in ((a, x), (b, y)) for m, n in zip(gaps(u), gaps(v)))
    print(
        "flip",
        a.row,
        "max gap error and drift ms",
        gap,
        delay,
        "uncapped 3 then 5, A B",
        *(change(u, v, n) for n in (3, 5) for u, v in ((a, b), (x, y))),
    )


def peers(events, calls, refs, raw):
    marks = {k: turn.Marks(v) for k, v in calls.items()}
    tables = {k: turn.Marks(v) for k, v in refs.items()}
    readings, daily, values = [], [], {}
    for tag in turn.DEVELOP:
        choices = []
        for other in EXTRA:
            if other[:3] != tag[:3]:
                continue
            hits, null = links(calls[tag], calls[other])
            worst = max(null, default=0)
            print("link", tag, other, len(hits), sum(null), worst)
            if len(hits) >= 5 and worst < 5 and len(hits) >= 5 * worst:
                choices.append((-len(hits), other, hits))
        if choices:
            _, other, hits = min(choices)
            d, rows = compare(tag, other, hits, [e for e in events if e.tag == tag], marks, tables, raw)
            readings.extend(rows)
            daily.append(agreement(rows)[2:4])
            values.update(d)
    print("date means", *np.mean(daily, axis=0))
    print("without April cluster", *agreement([r for r in readings if r[0][0] != raw[3551]["REC"]]))
    return values


def sensitivity(events, tag_values, audio_values):
    """What could correcting only the held-out contrast buy? No future-aware refitting."""
    days = np.array([e.tag for e in events])
    y = np.array([e.turn for e in events])
    base = np.array([e.baseline for e in events])
    x = np.column_stack((base, [e.cue for e in events]))
    assert tag_values.keys().isdisjoint(audio_values)

    def predict(values, keep):
        result = np.empty_like(y)
        for day in np.unique(days[keep]):
            test = days == day
            alt = x.copy()
            alt[test, -1] = values[test]
            result[test] = turn.ridge(alt, y, keep & ~test, test)[0]
        return result[keep]

    def oracle(keep):
        # The response is monotone in this one input even after clipping.
        ends = [predict(np.full_like(y, z), keep) for z in (0.0, 0.5)]
        lo, hi = np.sort(ends, axis=0)
        return abs(y[keep] - y[keep].clip(lo, hi))

    all_rows = np.ones(len(days), dtype=bool)
    best = oracle(all_rows)
    errors = abs(turn.folds(base, y, days) - y)
    original = abs(turn.folds(x, y, days) - y)
    assert np.all(best <= original + 1e-10)
    print("original error", turn.average(errors, days), turn.average(original, days))
    print("set, n, savings with observed alternatives, perfect covered inputs, perfect all")
    for label, d in (("tag", tag_values), ("clips", audio_values), ("union", tag_values | audio_values)):
        if not d:
            continue
        changed = np.array([e.current.row in d for e in events])
        values = np.array([d.get(e.current.row, e.cue) for e in events])
        alt = abs(predict(values, all_rows) - y)
        scores = [errors - v for v in [alt, np.where(changed, best, original), best]]
        print(label, len(d), *(f"{turn.average(s,days):.9f}" for s in scores))
    for day in np.unique(days):
        keep = days != day
        err = abs(turn.folds(base[keep], y[keep], days[keep]) - y[keep])
        print(
            "date",
            day,
            sum(changed[~keep]),
            *(f"{s[~keep].mean():.9f}" for s in scores),
            "omit, fixed / retrained",
            turn.average(scores[-1][keep], days[keep]),
            turn.average(err - oracle(keep), days[keep]),
        )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("inputs", type=Path)
    opt = parser.add_mutually_exclusive_group()
    opt.add_argument("--audio", action="store_true", help="also measure S07 clips 1204–1422")
    opt.add_argument("--example", action="store_true", help="only S59 and clips 1411–1412")
    args = parser.parse_args()
    root = args.inputs
    path = turn.checked(root, turn.S59)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        raw = {i: r for i, r in enumerate(csv.DictReader(stream), 2) if r["Tag"][2:] in TAGS}
    if args.example:
        sibling("turn_clips.py").measure(root, raw, [], agreement, example=True)
        return
    calls = turn.read_calls(path, TAGS)
    refs = turn.read_calls(turn.checked(root, turn.S01), TAGS)
    events = [e for tag in turn.DEVELOP for e in turn.cases(root, tag, calls[tag], refs[tag])]
    tag_values = peers(events, calls, refs, raw)
    audio_values = sibling("turn_clips.py").measure(root, raw, events, agreement) if args.audio else {}
    sensitivity(events, tag_values, audio_values)


if __name__ == "__main__":
    main()
