"""Usage: python3 -I experiments/adeon_coupling_score.py ROWS.npz PLANTED.npz [--power SIMS] | --test

The beat of T-1171 on ADEON, from the rows of adeon_coupling.py --moved. Implements adeon-coupling-plan.md. Without --power,
ROWS must hold the pairs at the same moment (--real); they are compared with the turned ones and the reading is printed.
"""

import argparse
from pathlib import Path

import numpy as np

FLOOR, CAP = 8.0, 6.0  # ms, and roots of the information: no pair-minute may count for more
ALPHA, LEFT, CLAIM, DRAWS, SEED = 0.05, 0.10, 2.2, 9999, 20261224
SHARP = 1.95  # ms2, the largest SD of the turned data sets that finds CLAIM four times in five (CLAIM ** 2 / 2.49)


def sums(rows, files, floor=FLOOR, cap=CAP):
    """Files by turns by (twice the weighted excess, weighted information)."""
    n, k = np.searchsorted(files, rows[:, 0].astype(int)), rows[:, 1].astype(int)
    k -= k.min(initial=0)
    w = np.minimum(1, (rows[:, 6] / floor) ** 4)
    more = np.minimum(rows[:, 4], cap * np.sqrt(rows[:, 5]))
    out = np.zeros((len(files), k.max(initial=0) + 1, 2))
    np.add.at(out, (n, k, 0), 2 * w * more)
    np.add.at(out, (n, k, 1), w * rows[:, 5])
    return out


def draw(table, day, dates, count, rng):
    """Data sets by dates by sums: every file takes one of its turns at random."""
    out = np.zeros((count, dates, 2))
    for f, d in zip(table, day, strict=True):
        out[:, d] += f[rng.integers(0, len(f), count)]
    return out


def beat(x):
    return x[..., 0] / np.maximum(x[..., 1], 1e-30)


def p_value(seen, base):
    return (1 + (base >= seen).sum()) / (1 + len(base))


def verdict(real, null, planted):
    """real is dates by sums; null and planted are data sets by dates by sums."""
    base = beat(null.sum(1))
    v = {"beat": beat(real.sum(0)), "mean": base.mean(), "sd": base.std(), "left": []}
    v["p"], v["smaller"] = p_value(v["beat"], base), (beat(planted.sum(1)) <= v["beat"]).mean()
    for d in np.flatnonzero(real[:, 1] > 0.005 * real[:, 1].sum()):
        rest = np.arange(len(real)) != d
        v["left"].append((d, p_value(beat(real[rest].sum(0)), beat(null[:, rest].sum(1)))))
    return v


def reading(v, clean=True):
    if v["sd"] > SHARP:
        return "undetermined, too few cases"
    if v["p"] <= ALPHA:
        return "found" if clean and max(p for _, p in v["left"]) <= LEFT else "undetermined"
    return "not found" if v["smaller"] <= 0.05 else "undetermined"


def load(path):
    z = np.load(path)
    return z["rows"], [d.split()[2] for d in z["days"]], bool(z["real"])


def frame(rows):
    """Files and the date of each."""
    files, at = np.unique(rows[:, 0].astype(int), return_index=True)
    return files, rows[at, 3].astype(int)


def tables(rows, planted, names):
    dates = sorted(set(names))
    files, day = frame(np.concatenate([rows, planted]))
    day = np.array([dates.index(names[d]) for d in day])
    push = {s: sums(planted[planted[:, 2] == s], files) for s in np.unique(planted[:, 2])}
    return files, day, dates, sums(rows[rows[:, 1] >= 0], files), push


def power(rows, planted, names, sims):
    """Dates are drawn with replacement, so that a run of poor or rich dates shows."""
    rng = np.random.default_rng(SEED)
    _, day, dates, null, push = tables(rows, planted, names)
    base = draw(null, day, len(dates), 999, rng)
    near = draw(push[CLAIM], day, len(dates), 999, rng)
    print(f"{len(dates)} dates; turned beat {beat(base.sum(1)).mean():+.2f} ({beat(base.sum(1)).std():.2f}) ms2")
    for size, table in {-1.0: null, **push}.items():
        got, readings, p = draw(table, day, len(dates), sims, rng), [], []
        for x in got:
            d = rng.integers(0, len(dates), len(dates))
            v = verdict(x[d], base[:, d], near[:, d])
            readings.append(reading(v))
            p.append(v["p"])
        parts = ", ".join(f"{r} {readings.count(r) / sims:.2f}" for r in sorted(set(readings)))
        print(f"  {'no push, all turns' if size < 0 else f'push {size} ms'}: p <= {ALPHA} in {np.mean(np.array(p) <= ALPHA):.2f}; {parts}", flush=True)


def score(rows, planted, names):
    rng = np.random.default_rng(SEED)
    files, day, dates, null, push = tables(rows, planted, names)
    base = draw(null, day, len(dates), DRAWS, rng)
    near = draw(push[CLAIM], day, len(dates), 999, rng)
    now = rows[rows[:, 1] < 0]
    one = sums(now, files)[:, 0]
    real = np.zeros((len(dates), 2))
    np.add.at(real, day, one)
    v = verdict(real, base, near)
    print(f"{len(now)} pair-minutes on {len(np.unique([dates[day[np.searchsorted(files, f)]] for f in now[:, 0]]))} dates")
    print(f"BEAT {v['beat']:+.3f} ms2; turned {v['mean']:+.3f} ({v['sd']:.3f}); p {v['p']:.4f}; {100 * v['smaller']:.1f}% of planted sets give no more")
    for d, p in v["left"]:
        b = beat(base[:, d])
        print(f"  {dates[d]}: {100 * real[d, 1] / real[:, 1].sum():.0f}% of the information, beat {beat(real[d]):+.2f}, turned {b.mean():+.2f} ({b.std():.2f}); without it p {p:.4f}")
    for floor, cap in ((1e-9, 1e9), (1e-9, CAP), (FLOOR, 1e9), (15.0, CAP)):
        b = beat(draw(sums(rows[rows[:, 1] >= 0], files, floor, cap), day, len(dates), 1999, rng).sum(1))
        s = beat(sums(now, files, floor, cap).sum((0, 1)))
        print(f"  floor {floor:.0f} ms, cap {cap:.0f} (secondary): {s:+.2f}; {b.mean():+.2f} ({b.std():.2f}); p {p_value(s, b):.4f}")
    print(f"READING, if the control is clean: {reading(v)}")


def self_test():
    rng = np.random.default_rng(0)

    def fake(push):
        out = [(f, k, 0, f // 5, rng.normal() * 0.03 + 0.5e-3 * (push if k < 0 else 0), 1e-3, 20.0, 0, 0) for f in range(40) for k in range(-1, 12) for _ in range(30)]
        return np.array(out)

    names = [f"d{i}" for i in range(8)]
    for push, want in ((0, False), (12, True)):
        rows = fake(push)
        files, day, dates, null, _ = tables(rows, rows[:0], names)
        base = draw(null, day, 8, 999, rng).sum(1)
        s = beat(sums(rows[rows[:, 1] < 0], files).sum((0, 1)))
        assert (p_value(s, beat(base)) <= 0.01) == want
    ok = {"sd": 1, "p": 0.04, "left": [(0, 0.09)], "smaller": 0.5}
    assert reading(ok) == "found" and reading(ok, False) == "undetermined" and reading({**ok, "left": [(0, 0.2)]}) == "undetermined"
    assert reading({**ok, "p": 0.3, "smaller": 0.01}) == "not found" and reading({**ok, "sd": 2}).endswith("cases")
    print("self-tests passed")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("rows", type=Path, nargs="?")
    ap.add_argument("planted", type=Path, nargs="?")
    ap.add_argument("--power", type=int, metavar="SIMS")
    ap.add_argument("--test", action="store_true")
    a = ap.parse_args()
    if a.test:
        return self_test()
    rows, names, real = load(a.rows)
    planted, same, _ = load(a.planted)
    if names != same:
        raise SystemExit("the two tables hold different days")
    if a.power:
        return power(rows, planted, names, a.power)
    if not real:
        raise SystemExit("no pairs at the same moment in these rows")
    score(rows, planted, names)


if __name__ == "__main__":
    main()
