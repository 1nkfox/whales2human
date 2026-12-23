"""Second reconstruction from clall.txt and a truncation check for movement-plan.md."""

import sys
from collections import defaultdict
from itertools import permutations
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify

# Deployment clocks transcribed separately, microseconds relative to the first recorder.
GROUPS = [
    ("pm10_222", "ab", 960000000),
    ("pm10_228", "ab", 6600000000),
    ("sw14_119", "ab", 1870170000),
    ("sw15_061", "bc", 3833840000),
    ("sw15_078", "ab", 1224220000),
    ("sw15_090", "ab", 1449720000),
    ("sw15_091", "ab", 2011470000),
    ("sw18_140", "ab", 2093460000),
    ("sw21_215", "ab", 13570050000),
    ("sw03_197", "ab", 4644000000),
    ("sw03_206", "ac", 4423000000),
    ("sw03_253", "abc", 582550000, 2363910000),
    ("sw14_106", "ab", 12898000000),
    ("sw14_114", "ab", 4286000000),
    ("sw15_100", "ab", 2751000000),
]


def rebuild(data, groups):
    records = defaultdict(list)
    for prefix, letters, *offsets in groups:
        time = dict(zip((prefix + c for c in letters), [0, *offsets], strict=True))
        for a, b in permutations(time, 2):
            shift = (time[a] - time[b]) / 1e6
            for key, (i, y, full, cue) in verify.direct(data, a, b, shift):
                _, j = key
                left, right = data[a][1], data[b][1]
                m = (left[i][2] - left[i - 1][2]) / 8
                older = (left[i - 1][2] - left[i - 2][2]) / 8 if i >= 2 else np.nan
                prev = right[j - 1][3]
                own = prev + (right[j][2] - right[j - 1][2]) / 4 + 100 * (right[j][1] - right[j - 1][1])
                cut = right[j][0][0] + 180000000
                prior = [v for marks, _, _, v in right[:j] if marks[0] + 1200000000 <= cut and np.isfinite(v)]
                usual = own + (np.mean(prior[-3:]) - prev) / 4
                later = [
                    k for k, op in enumerate(left) if op[0][0] + time[a] > right[j][0][0] + time[b] + 1200000000
                ]
                future = (left[later[0]][2] - left[later[0] - 1][2]) / 8 if later else np.nan
                # Depth audit. Work in common-clock midpoints, withholding the latest available A depth.
                mid = right[j][0][0] + time[b] + 900000000
                points = [(v[0][0] + time[a] + 900000000, v[3]) for v in left if np.isfinite(v[3])]
                known = [(t, d) for t, d in points if t + 420000000 <= cut + time[b]]
                ahead = [(t, d) for t, d in points if t > mid + 1200000000]
                old = known[-2][1] if len(known) > 1 else np.nan
                new = ahead[0][1] if known and ahead else np.nan
                smooth = np.interp(mid, *zip(known[-2], ahead[0])) if len(known) > 1 and ahead else np.nan
                rivals = own + (np.array([old, new, smooth]) - prev) / 4
                records[key].append([y, own, usual, full - m, full, full + 50 * cue, older, future, *rivals])
    return {k: np.mean(v, axis=0) for k, v in records.items()}


def report(rows):
    scored = {k: r for k, r in rows.items() if np.isfinite(r[0])}
    errors = defaultdict(list)
    wins = conflict = toward = 0
    for (tag, _), r in scored.items():
        y, own, _, h, f = r[:5]
        errors[tag[:-1]].append(np.abs(y - r[1:6]))
        wins += int(abs(y - f) < abs(y - h) - 1e-9)
        if (h - own) * (f - h) < 0:
            conflict += 1
            toward += int((y - h) * (f - h) > 0)
    losses = np.mean([np.mean(v, axis=0) for v in errors.values()], axis=0)
    print(
        "independent issued, scored, dates, wins, conflicts, toward",
        len(rows),
        len(scored),
        len(errors),
        wins,
        conflict,
        toward,
    )
    print("O usual H F F+beat MAE", *np.round(losses, 6))


def check(path):
    data = verify.rebuild(path, [root + c for root, letters, *_ in GROUPS for c in letters])
    original, extended = (rebuild(data, groups) for groups in [GROUPS[:9], GROUPS[9:]])
    report(original)
    report(extended)
    del data

    import depth_check
    import movement
    import score

    tracks = movement.read(path)
    for alt, group in [(original, movement.OLD), (extended, movement.NEW)]:
        screen = movement.screen(tracks, group)
        pred = movement.combine(tracks, screen)
        assert pred.keys() == alt.keys()
        for p, y, after in movement.evaluate(tracks, pred):
            rivals = depth_check.alternatives(p, tracks)
            row = np.array(
                [y, p.own, p.usual, p.h, p.full, p.full + p.beat, p.earlier, after, *rivals], dtype=float
            )
            np.testing.assert_allclose(alt[p.b, p.j], row, atol=1e-8, rtol=0)
        seen = 0
        for day, clocks in group.items():
            for b in clocks:
                for j, op in enumerate(tracks[b].opens):
                    truncated, decisions = {}, {}
                    now = op.start + 180000000 + round(clocks[b] * 1e6)
                    for tag, delta in clocks.items():
                        cut = now - round(delta * 1e6)
                        prefix = {t: z for t, z in tracks[tag].z.items() if t <= cut}
                        if prefix:
                            truncated[tag] = score.Track(tag, prefix)
                    for a, delta in clocks.items():
                        if a == b:
                            continue
                        seen += 1
                        key = b, j, a
                        if a not in truncated:
                            assert screen[key] in ("first_B", "no_A")
                            continue
                        shift = round(delta * 1e6) - round(clocks[b] * 1e6)
                        actual = score.issue(day, truncated[a], truncated[b], j, shift)
                        assert actual == screen[key], key
                        decisions[key] = actual
                    assert movement.combine(truncated, decisions).get((b, j)) == pred.get((b, j))
        assert seen == len(screen)
        print("agreed, including truncated histories at", seen, "directed decisions")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    check(Path(sys.argv[1]))
