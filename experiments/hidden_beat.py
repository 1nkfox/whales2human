"""Usage: python3 -I experiments/hidden_beat.py DATA_DIR [--gate | --test] [--procs N]

Are codas labelled "another whale" that match the wearer's pulse interval really the wearer's? A hidden coda of the
wearer sits on its own beat: one usual interval after its last coda and one before its next. Implements
hidden-beat-plan.md on the recordings of T-1232, with the simulated recordings of miscredit.py, unchanged. DATA_DIR is
the one of miscredit.py. Nothing is written.

--gate prints how often hidden codas of the wearer and far codas sit on the beat, and the simulated recordings. It shows
nothing about the near codas. No flag prints the gate and then scores them. --test runs the self-tests.
"""

import argparse
import multiprocessing
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import miscredit as mc

AROUND, LEAST, BEAT = (
    3,
    3,
    (3 / 4, 4 / 3),
)  # wearer intervals on either side; how many must exist; parts of the usual one
JOINS, KEPT = mc.JOINS[1:], (0.8, 0.7, 0.6, 0.5)
WORLDS = 400  # per cell with wrong labels; half as many with holding back
NEAR, SILENCE = 0, 1  # columns of a world: share of near codas on the beat, log hazard ratio of T-465


def usual(start, bout):
    """For every interval between two starts of the wearer: the median of those around it in the bout, without itself."""
    gap = np.where(bout[1:] == bout[:-1], np.diff(start), np.nan)
    n = len(gap)
    around = np.full((n, 2 * AROUND), np.nan)
    for c, k in enumerate(k for k in range(-AROUND, AROUND + 1) if k):
        i = np.arange(max(0, -k), min(n, n - k))
        same = (bout[i] == bout[i + k]) & (bout[i + 1] == bout[i + k + 1])
        around[i, c] = np.where(same, gap[i + k], np.nan)
    known = (~np.isnan(around)).sum(1) >= LEAST
    out = np.full(n, np.nan)
    out[known] = np.nanmedian(around[known], 1)
    return out


def on_beat(tag):
    """Codas labelled another whale that lie clear between two codas of the wearer whose beat is known: whether they are
    far, and whether they sit on the beat."""
    s, e, b, o = tag.start, tag.end, tag.bout, tag.others
    if len(s) < 2 or not len(o):
        return np.empty((0, 2), bool)
    i = np.searchsorted(s, o[:, 0], "right") - 1
    inside = (i >= 0) & (i < len(s) - 1)
    i, x, y, far = i[inside], o[inside, 0], o[inside, 1], tag.far[inside]
    beat = usual(s, b)[i]
    clear = (b[i] == b[i + 1]) & (e[i] < x) & (y < s[i + 1]) & ~np.isnan(beat)
    before, after = (x - s[i])[clear] / beat[clear], (s[i + 1] - x)[clear] / beat[clear]
    hit = (np.minimum(before, after) > BEAT[0]) & (np.maximum(before, after) < BEAT[1])
    return np.column_stack((far[clear], hit))


def share(tags, far):
    """Number of clear near (or far) codas, and how many sit on the beat."""
    some = np.concatenate([on_beat(t) for t in tags])
    some = some[some[:, 0] == far]
    return len(some), int(some[:, 1].sum())


def hidden(tags):
    """The same for the wearer's own codas, each hidden in turn."""
    n = hit = 0
    for t in tags:
        s, b = t.start, t.bout
        for i in range(1, len(s) - 1):
            if b[i - 1] == b[i] == b[i + 1]:
                keep = np.arange(len(s)) != i
                beat = usual(s[keep], b[keep])[i - 1]
                if not np.isnan(beat):
                    parts = (s[i] - s[i - 1]) / beat, (s[i + 1] - s[i]) / beat
                    n, hit = n + 1, hit + (min(parts) > BEAT[0] and max(parts) < BEAT[1])
    return n, hit


_JOB = {}


def one(job):
    name, kind, level, joins, number = job
    rng = np.random.default_rng(
        (mc.SEED, 3, number, round(1000 * level), round(100 * joins), *kind.encode(), *name.encode())
    )
    how = {"share": level} if kind == "mistakes" else {"kept": level, "back": kind == "returns"}
    tags, got = mc.world(_JOB[name], rng, joins=joins, **how)
    n, hit = share(tags, False)
    return hit / max(n, 1), mc.measure(tags)[mc.ALL], got


def worlds(cohorts, procs):
    """{(set, kind, level, joins): share on the beat, log hazard ratio and realized share of wrong labels per world}"""
    _JOB.update(cohorts)
    size = {(name, "mistakes", f, j): WORLDS for name in cohorts for f in mc.SHARES for j in JOINS}
    size |= {(name, kind, k, j): WORLDS // 2 for name in cohorts for kind in mc.ANSWERS for k in KEPT for j in JOINS}
    jobs = [(*k, i) for k, n in size.items() for i in range(n)]
    with multiprocessing.get_context("fork").Pool(procs) as pool:
        got = iter(pool.map(one, jobs, chunksize=20))
    return {k: np.array([next(got) for _ in range(n)]) for k, n in size.items()}


def limits(made, name, seen):
    """Shares of wrong labels that give this share on the beat: 95% limits, the wider ones over the joins. The share on
    the beat stops growing at about 10% wrong labels, so the upper limit is searched from the top."""
    low, high = [], []
    for j in JOINS:
        cells = [made[name, "mistakes", f, j] for f in mc.SHARES]
        real = [w[:, 2].mean() for w in cells]
        up = np.maximum.accumulate([(1 + (w[:, NEAR] >= seen).sum()) / (1 + len(w)) for w in cells])
        down = [(1 + (w[:, NEAR] <= seen).sum()) / (1 + len(w)) for w in cells]
        down = np.maximum.accumulate(down[::-1])[::-1]
        low.append(0.0 if up[0] >= 0.025 else np.interp(0.025, up, real) if up[-1] >= 0.025 else real[-1])
        high.append(real[-1] if down[-1] >= 0.025 else np.interp(-0.025, -down, real))
    return min(low), max(high)


def reaches(made, name, level):
    """How often recordings with this share of wrong labels reach the published silence: the least and most over joins."""
    out = []
    for j in JOINS:
        cells = [made[name, "mistakes", f, j] for f in mc.SHARES]
        part = np.maximum.accumulate([(w[:, SILENCE] <= np.log(mc.PUBLISHED[name])).mean() for w in cells])
        out.append(np.interp(level, [w[:, 2].mean() for w in cells], part))
    return min(out), max(out)


def verdict(made, name, seen):
    low, high = limits(made, name, seen)
    if reaches(made, name, high)[1] <= 0.05:
        return low, high, "too few"
    return low, high, "enough" if reaches(made, name, low)[0] >= 0.05 else "undecided"


def held(made, name, seen):
    """How often a whale that holds back puts so many near codas on its beat: the most over all its cells."""
    cells = [w[:, NEAR] for k, w in made.items() if k[0] == name and k[1] in mc.ANSWERS]
    return max((1 + (w >= seen).sum()) / (1 + len(w)) for w in cells)


def gate(cohorts, procs):
    print("== On the wearer's beat")
    for name, tags in cohorts.items():
        (n, hit), (m, far) = hidden(tags), share(tags, True)
        print(
            f"  {name}: hidden codas of the wearer {hit} of {n} ({100 * hit / n:.0f}%); far codas {far} of {m} ({100 * far / m:.1f}%); near codas to be looked at: {share(tags, False)[0]}"
        )
    made = worlds(cohorts, procs)
    print("== Simulated recordings: near codas on the beat, median (5-95%), and how many reach the published silence")
    cut = lambda w: "{:.0f}% ({:.0f}-{:.0f})".format(*(100 * np.percentile(w[:, NEAR], (50, 5, 95))))
    for name in cohorts:
        for f in mc.SHARES:
            for j in JOINS if f in (0, 0.1) else (0.3,):
                w = made[name, "mistakes", f, j]
                print(
                    f"  {name}, {100 * w[:, 2].mean():4.1f}% wrong labels, {100 * j:.0f}% joins: {cut(w)}; {100 * (w[:, SILENCE] <= np.log(mc.PUBLISHED[name])).mean():.0f}%"
                )
        for kind in mc.ANSWERS:
            for k in KEPT:
                w = made[name, kind, k, 0.3]
                print(
                    f"  {name}, holds back, makes {k} of its starts, the rest {kind}: {cut(w)}; {100 * (w[:, SILENCE] <= np.log(mc.PUBLISHED[name])).mean():.0f}%"
                )
    print(
        "== How often each reading comes out, by the true share of wrong labels (30% joins): too few; undecided; enough"
    )
    for name in cohorts:
        for f in (0, 0.02, 0.04, 0.06, 0.1, 0.15):
            got = [verdict(made, name, x)[2] for x in made[name, "mistakes", f, 0.3][: WORLDS // 2, NEAR]]
            print(
                f"  {name}, {100 * f:.0f}%: "
                + "; ".join(f"{got.count(w) / len(got):.2f}" for w in ("too few", "undecided", "enough"))
            )
    return made


def score(cohorts, made):
    for name, tags in cohorts.items():
        n, hit = share(tags, False)
        (a, own), (b, far) = hidden(tags), share(tags, True)
        low, high, words = verdict(made, name, hit / n)
        print(f"== {name}, real: {hit} of {n} near codas sit on the beat ({100 * hit / n:.1f}%)")
        print(
            f"  so about {100 * (hit / n - far / b) / (own / a - far / b):.0f}% of these near codas are the wearer's, if its hidden codas and far codas are the measure"
        )
        print(
            f"  by the simulated recordings, wrong labels among all codas labelled another whale: {100 * low:.1f} to {100 * high:.1f}%"
        )
        c, d = reaches(made, name, low), reaches(made, name, high)
        print(
            f"  so many reach the published silence in {100 * c[0]:.0f}-{100 * c[1]:.0f}% (lower limit) and {100 * d[0]:.0f}-{100 * d[1]:.0f}% (upper limit) of the simulated recordings"
        )
        print(f"  a whale that holds back puts so many on the beat with p {held(made, name, hit / n):.4f}")
        print(f"  READING: {words if words == 'undecided' else words + ' wrong labels to explain the silence'}")


def self_test():
    rng = np.random.default_rng(1)
    t = mc.toy(rng, 400, 1)[0]
    t.start = np.cumsum(rng.uniform(4.5, 5.5, 400))  # a steady beat of 5 s
    t.end = t.start + 1
    assert (
        np.allclose(usual(np.arange(9.0) * 5, np.zeros(9, int)), 5)
        and np.isnan(usual(np.arange(3.0), np.zeros(3, int))).all()
    )
    n, hit = hidden([t])
    assert n > 380 and hit / n > 0.95
    s = np.sort(rng.uniform(0, t.start[-1], 400))
    t.others, t.far, t.their_bout = np.column_stack((s, s + 0.5)), np.zeros(400, bool), np.zeros(400, int)
    t.own_far = np.zeros(400, bool)
    n, hit = share([t], False)
    assert n > 100 and hit / n < 0.05  # a coda inside a normal interval cannot be a whole beat from both ends
    made, _ = mc.world([t], rng, share=0.2)
    n, hit = share(made, False)
    assert hit > 40  # most of the 80 hidden codas are found, not those beside another hidden one
    print("self-tests passed")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data", type=Path, nargs="?")
    ap.add_argument("--gate", action="store_true")
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--procs", type=int, default=1)
    args = ap.parse_args()
    if args.test:
        return self_test()
    cohorts = mc.load(args.data)
    made = gate(cohorts, args.procs)
    if not args.gate:
        score(cohorts, made)


if __name__ == "__main__":
    main()
