"""What the grouping test finds in made-up series. No sound. Pace, pauses, clicks per voice and the share of lone clicks are
those of the Norway development week (16 to 22 December 2023), typed in below. Usage: slow_groups_power.py [SETS] [PROCESSES]
Prints, over made-up studies, D (and its 5% to 95% range), the share that pass the main rule and the share read as one preferred size, now and by the rule before 23 December 2026. Last rows: one date as rich as 14 July 2023."""
import sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import slow_groups as G

BEATS = [3.72, 4.26, 3.24, 4.09, 5.67, 4.12, 3.03, 6.21, 3.92, 4.26, 4.15, 4.25, 6.3, 4.47, 3.09, 3.96, 4.17, 2.57, 4.09, 4.19, 3.91,
         3.98, 4.2, 3.77, 2.56, 3.02, 3.98, 3.81, 4.72, 4.77, 4.0]
CLICKS = [22, 39, 22, 9, 10, 15, 34, 13, 17, 16, 13, 10, 12, 16, 17, 17, 22, 16, 13, 31, 25, 31, 22, 13, 8, 52, 18, 31, 13, 11, 34]
PAUSES = [1.23, 1.3, 1.37, 1.44, 1.49, 1.57, 1.65, 1.8, 1.89, 1.94, 1.98, 2.02, 2.03, 2.05, 2.18, 2.44, 2.72, 2.9, 3.11, 3.3, 3.68, 3.93,
          4.65, 5.39]   # in beats
JULY = [15, 72, 29, 34, 46, 27, 54, 36, 52, 37, 72, 15, 31, 22, 52, 57, 56, 49, 30, 19, 33, 40]   # clicks of the voices of 14 July 2023
LONG = [6, 7, 8, 12]                                                                                               # ends of trains
END, SPREAD, LONE = 600., .05, .45          # file length (s), spread of gaps (share of a beat), share of lone clicks


def series(rng, clicks, share=0., missed=0., false=0., kind="renewal"):
    """One voice in one file. share: groups of its own preferred size; the others have chance sizes."""
    m = rng.choice(BEATS); best = rng.choice([2, 3, 4], p=[.15, .7, .15]); t = [rng.uniform(5, 200)]
    if kind == "renewal":
        while len(t) < clicks:
            n = best if rng.random() < share else 1 if rng.random() < LONE else 1 + rng.geometric(.28)
            for _ in range(n - 1): t.append(t[-1] + m * (1 + SPREAD * rng.normal()))
            t.append(t[-1] + m * rng.choice(LONG if rng.random() < .085 else PAUSES))
        t = np.array(t[:-1])
    else:
        n = int(clicks * 1.6); t = t[0] + m * np.cumsum(1 + SPREAD * rng.normal(size=n))
        if kind == "even, 35% missed": t = t[rng.random(n) > .35]
        if kind == "even, fading":
            a = np.zeros(n); e = rng.normal(size=n)
            for i in range(n): a[i] = .7 * a[i - 1] + e[i] if i else e[i]
            t = t[a > np.quantile(a, .35)]
        if kind == "unsteady clock": t = np.sort(t[0] + m * (np.arange(n) + .12 * rng.normal(size=n)))
        if "every" in kind: t = t[np.cos(2 * np.pi * (np.arange(n) / int(kind[-1]) + rng.random()) + .5 * rng.normal(size=n)) > -.7]
    t = t[rng.random(len(t)) >= missed]
    if false: t = np.sort(np.r_[t, rng.uniform(t[0], t[-1], rng.poisson(false * len(t)))])
    return t[t < END]


def study(rng, dates, voices, draws=299, strong=0, rich=0, random=0, **how):
    """strong: that many dates hold `rich` voices with 80% of groups in one size. random: that many voices of every other date have chance groups."""
    E = []
    for i in range(dates):
        kinds = [dict(share=.8)] * rich if i < strong else [dict()] * random + [how] * (voices - random)
        v = [series(rng, rng.choice(CLICKS), **k) for k in kinds]; E.append(([G.voice(t, END) for t in v], [G.voice(t, END, sure=True) for t in v]))
    seed = int(rng.integers(1 << 31)); return G.test([a for a, _ in E], seed, draws), G.test([b for _, b in E], seed, draws)


def passes(a, b): return G.verdict(a, b) == "one preferred size"
def before(a, b): return G.main(a) and b["n"] >= 6 and b["p"] <= .05


def day(job):
    """One date as rich as 14 July 2023: D and sure D (10%, median, 90% of 200 dates) for a planted share."""
    share, missed = job; rng = np.random.default_rng([20230714, int(100 * share), int(100 * missed)]); r = []
    for _ in range(200):
        T = [series(rng, n, share=share, missed=missed) for n in JULY]
        r.append([e[0] if (e := G.encounter([v for t in T if (v := G.voice(t, END, sure=s))], rng, 299)) else 0 for s in (False, True)])
    a, b = np.quantile(r, [.1, .5, .9], 0).T
    return f"one date, 22 voices, {share:.0%} in one size, missed {missed:.0%}:  D " + " / ".join(f"{x:+.1f}" for x in a) + "   sure " + " / ".join(f"{x:+.1f}" for x in b)


ROWS = [("no preferred size: " + k, 8, dict(kind=k)) for k in ("renewal", "even, 35% missed", "even, fading", "unsteady clock", "even, fading every 4", "even, fading every 3")]
ROWS += [(f"{p:.0%} in one size; {v} voices a date", v, dict(share=p)) for v in (4, 8) for p in (.1, .2, .3)]
ROWS += [(f"{p:.0%}; 8 voices; missed {m:.0%}, false {f:.0%}", 8, dict(share=p, missed=m, false=f)) for m, f in ((.1, 0), (.2, 0), (.1, .1)) for p in (.2, .3, .5)]
ROWS += [(f"40% in one size; {v} voices a date", v, dict(share=.4)) for v in (4, 8)]
ROWS += [(f"40%; 8 voices; missed {m:.0%}, false {f:.0%}", 8, dict(share=.4, missed=m, false=f)) for m, f in ((.1, 0), (.2, 0), (.1, .1))]
ROWS += [(f"{s} strong dates of {r} voices; else {8 - c} fading, {c} random", 8, dict(kind="even, fading every 4", strong=s, rich=r, random=c))
         for c in (1, 2, 3, 4) for s, r in ((0, 0), (1, 8), (1, 24), (1, 48), (2, 24), (3, 24))]


def row(i, sets):
    name, voices, how = ROWS[i]; rng = np.random.default_rng([20261222, i]); r = [study(rng, 29, voices, **how) for _ in range(sets)]
    v = np.array([(a["n"], a.get("mean", 0), b.get("mean", 0), G.main(a), passes(a, b), b["n"], before(a, b)) for a, b in r], float); m = v.mean(0)
    return f"{name:56s} dates {m[0]:4.1f}  D {m[1]:+.2f} ({np.quantile(v[:, 1], .05):+.2f} to {np.quantile(v[:, 1], .95):+.2f})  sure {m[2]:+.2f} on {m[5]:4.1f}  main {m[3]:.2f}  one size {m[4]:.2f}  (rule before 23 December {m[6]:.2f})"


if __name__ == "__main__":
    sets, cores = (int(x) for x in (sys.argv[1:] + ["100", "1"][len(sys.argv) - 1:]))
    with ProcessPoolExecutor(cores) as pool:
        for line in pool.map(row, range(len(ROWS)), [sets] * len(ROWS)): print(line, flush=True)
        for line in pool.map(day, [(p, m) for m in (0, .1) for p in (.2, .3, .4, .5, .6, .7)]): print(line, flush=True)
