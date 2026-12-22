"""After a coda, does a touch between whales begin sooner than at similar moments without one?

The rule was fixed before anyone here had opened a film log. See plan.md. Needs Python 3.11 or newer and numpy.

  python3 -I next_touch.py --self-test               check the counting against a plain second version
  python3 -I next_touch.py --example DIR             write a made-up log, to show the format
  python3 -I next_touch.py --log films.csv touches.csv codas.csv [blind.csv]
  python3 -I next_touch.py --simulate [--runs 200]   how often the rule is right on made-up logs

films.csv    film,day,length_s        one row per film; the day may be any label
touches.csv  film,start_s,stop_s      stop_s may be empty
codas.csv    film,start_s             every coda heard, whoever made it
blind.csv    film,start_s,stop_s      sound that could not be judged, or whales out of view

Only counts per day and the verdict are printed, no times and no names.
"""

import argparse
import collections
import csv
import multiprocessing as mp
import pathlib

import numpy as np

WIN, REST = 10, 3  # a coda counts for 10 s; a touch may be a new one 3 s after the last one
NEAR, FAR = 10, 14  # the comparison moves each film's codas by 10 to 14 s
EDGES = (15, 45)  # seconds since the last touch: up to 15, up to 45, longer; "none yet" is a class of its own
BAR, SMALLEST = 1.2, 1.5  # "yes" needs the whole range above BAR, "no" needs it below SMALLEST
MIN_TOUCHES, MIN_DAYS = 30, 8  # with fewer usable touches, or days that hold any, the answer is "cannot tell"


def recent(coda):
    """True where a coda started 1 to 10 s earlier."""
    t = np.arange(coda.shape[1])
    c = np.cumsum(np.pad(coda, ((0, 0), (1, 0))), 1)
    return c[:, t] - c[:, np.maximum(t - WIN, 0)] > 0


def tables(length, touching, onset, coda, blind, shifts):
    """Mantel-Haenszel parts per film. Rows: the log as it is, then one row per moved copy of the codas."""
    films, seconds = touching.shape
    t = np.arange(seconds)
    since = np.full((films, seconds), -1)  # seconds since the last touch stopped, -1 before the first one
    last = np.full(films, -(10**6))
    for s in range(seconds):
        since[:, s] = np.where(last > -(10**6), s - last, -1)
        last = np.where(touching[:, s], s + 1, last)
    unclear = np.cumsum(np.pad(blind, ((0, 0), (1, 0))), 1)
    clear = unclear[:, 1:] - unclear[:, np.maximum(t - WIN, 0)] == 0
    inside = t < length[:, None]
    risk = (~touching | onset) & clear & inside & (t >= WIN) & ((since == -1) | (since >= REST))
    kind = np.where(since == -1, 0, 1 + np.searchsorted(EDGES, since, side="left"))
    num, den, usable = np.zeros((len(shifts), films)), np.zeros((len(shifts), films)), np.zeros(films, int)
    for i, shift in enumerate(shifts):
        heard = recent(np.take_along_axis(coda, (t[None] - shift[:, None]) % length[:, None], 1) & inside)
        for k in range(4):
            m = risk & (kind == k)
            t1, t0 = (m & heard).sum(1), (m & ~heard).sum(1)
            a, b = (m & heard & onset).sum(1), (m & ~heard & onset).sum(1)
            n = np.maximum(t1 + t0, 1)
            num[i] += a * t0 / n
            den[i] += b * t1 / n
            if i == 0:
                usable += (a + b) * ((t1 > 0) & (t0 > 0))
    return num, den, usable, (risk & onset & recent(coda)).sum(1), (risk & onset).sum(1)


def verdict(day, num, den, usable, rng, boots=400):
    """Ratio of the log to the middle of its moved copies; days drawn again for the range; moved copies for p."""
    found = {"touches": int(usable.sum()), "days": np.unique(day[usable > 0]).size}
    if found["touches"] < MIN_TOUCHES or found["days"] < MIN_DAYS:
        return found | {"ratio": np.nan, "lo": np.nan, "hi": np.nan, "p": np.nan, "say": "cannot tell"}
    days, idx = np.unique(day, return_inverse=True)
    top, bottom = np.zeros((num.shape[0], days.size)), np.zeros((num.shape[0], days.size))
    np.add.at(top.T, idx, num.T)
    np.add.at(bottom.T, idx, den.T)

    def ratio(weight):
        r = (top @ weight + 0.25) / (bottom @ weight + 0.25)
        return r[0], np.median(r[1:]), r

    one = np.ones(days.size)
    seen, middle, r = ratio(one)
    p = (1 + (r[1:] >= seen).sum()) / r.size
    again = (ratio(rng.multinomial(days.size, one / days.size)) for _ in range(boots))
    lo, hi = np.exp(np.percentile([np.log(x / m) for x, m, _ in again], [2.5, 97.5]))
    say = "yes" if lo > BAR and p <= 0.05 else "no" if hi < SMALLEST else "cannot tell"
    return found | {"ratio": seen / middle, "lo": lo, "hi": hi, "p": p, "say": say}


def draw_shifts(films, copies, rng):
    moved = rng.integers(NEAR, FAR + 1, (copies, films)) * rng.choice([-1, 1], (copies, films))
    return np.vstack([np.zeros((1, films), int), moved])


def simulate(
    rng, films, days, mean_len, coda_rate, rate, effect=1.0, slow=0.6, burst=1.0, after_touch=1.4, closing=None
):
    """A made-up log.

    slow: films differ in how busy they are, for codas and touches alike. burst: half-minute spells that raise both.
    after_touch: codas are commoner while whales touch. effect: true rise of the rate for 10 s after a coda.
    closing: each touch follows an approach of 5 to 15 s, in which codas are this many times commoner. Then `rate` and
    `effect` act on the start of the approach.
    """
    length = np.clip(rng.gamma(1.6, mean_len / 1.6, films), 25, 370).astype(int)
    seconds = length.max()
    day = rng.choice(days, films, p=rng.dirichlet(np.full(days, 1.5)))
    busy = np.exp(rng.normal(0, slow, films) - slow**2 / 2)
    lively = rng.random((films, seconds // 30 + 2)) < 0.3
    coda, onset, touching, nearing = (np.zeros((films, seconds), bool) for _ in range(4))
    left = np.where(rng.random(films) < 0.35, rng.exponential(8, films), 0).astype(int)
    near = np.zeros(films, int)  # seconds of an approach still to go
    heard = np.full(films, -(10**6))
    phase = rng.integers(0, 30, films)
    for s in range(seconds):
        up = np.where(lively[np.arange(films), (s + phase) // 30], burst, 1.0)
        pull = np.where(s - heard <= WIN, effect, 1.0)
        start = (left == 0) & (near == 0) & (rng.random(films) < rate * busy * up * pull)
        if closing is not None:
            begun, start = start, near == 1
            near = np.where(begun, rng.integers(5, 16, films), np.maximum(near - 1, 0))
            nearing[:, s] = near > 0
        onset[:, s] = start
        left = np.where(start, 1 + rng.exponential(8, films).astype(int), np.maximum(left - 1, 0))
        touching[:, s] = left > 0
        rise = np.where(touching[:, s], after_touch, np.where(near > 0, closing or 1.0, 1.0))
        coda[:, s] = rng.random(films) < coda_rate * busy * up * rise
        heard = np.where(coda[:, s], s, heard)
    inside = np.arange(seconds) < length[:, None]
    return length, day, touching & inside, onset & inside, coda & inside, nearing & inside


CASES = [
    ("nothing links them", {}),
    ("busy half minutes: both x3", {"burst": 3.0}),
    ("busy half minutes: both x5", {"burst": 5.0}),
    ("touch makes codas 4x commoner", {"after_touch": 4.0}),
    ("a coda doubles the rate", {"effect": 2.0}),
    ("a coda triples the rate", {"effect": 3.0}),
    ("codas 4x commoner on approach", {"closing": 4.0}),
    ("a coda doubles new approaches", {"closing": 1.0, "effect": 2.0}),
]
THESIS = {"films": 224, "days": 72, "mean_len": 86, "coda_rate": 0.024}
PAPER = {"films": 1070, "days": 114, "mean_len": 86, "coda_rate": 0.0135}
LOGS = [
    ("size of the thesis log: 464 codas in 5 h 20 min on 72 days", THESIS, (5, 10, 20)),
    ("size of the 2020 log: 1,324 codas in 25 h 33 min on 114 days", PAPER, (5, 10)),
]
RATES = {5: 0.005, 10: 0.0105, 20: 0.0223}  # per second, for a start in 5, 10 or 20% of 10-second windows


def job(task):
    seed, log, case, rate, copies = task
    rng = np.random.default_rng(seed)
    length, day, touching, onset, coda, nearing = simulate(rng, rate=rate, **log, **case)
    readings = [(touching, onset, np.zeros_like(coda))]
    if case.get("closing"):  # second reading: the start of an approach, with touches as unclear picture
        readings.append((nearing, nearing & ~np.pad(nearing, ((0, 0), (1, 0)))[:, :-1], touching))
    out = []
    for event, start, blind in readings:
        num, den, usable, after, _ = tables(length, event, start, coda, blind, draw_shifts(length.size, copies, rng))
        v = verdict(day, num, den, usable, rng, 200)
        out.append((v["say"], v["ratio"], after.sum(), coda.sum()))
    return out


def run_simulation(runs, copies, procs):
    with mp.get_context("fork").Pool(procs) as pool:
        for log_name, log, rates in LOGS:
            print(f"\n{log_name}")
            print(f"{'starts in':10s} {'truth':30s} {'event':9s}  yes   no  cannot tell  ratio  after a coda  codas")
            for rate in rates:
                for name, case in CASES:
                    tasks = [(7919 * i + 13, log, case, RATES[rate], copies) for i in range(runs)]
                    readings = zip(*pool.map(job, tasks, chunksize=4), strict=True)
                    for event, results in zip(("touch", "approach"), readings, strict=False):
                        say, ratio, after, codas = zip(*results, strict=True)
                        yes, no, open_ = (say.count(k) / runs for k in ("yes", "no", "cannot tell"))
                        print(
                            f"{rate:2d}% of 10 s {name:30s} {event:9s} {yes:4.0%} {no:4.0%} {open_:12.0%} "
                            f"{np.nanmedian(ratio):6.2f} {np.median(after):13.0f} {np.median(codas):6.0f}",
                            flush=True,
                        )


def plain(length, touching, onset, coda, blind):
    """The same counts for one film, second by second, sharing no code with tables()."""
    cells = collections.defaultdict(lambda: [0, 0, 0, 0])
    last = None
    for s in range(length):
        gap = None if last is None else s - last
        under_way = touching[s] and not onset[s]
        if s >= WIN and not under_way and not any(blind[s - WIN : s + 1]) and (gap is None or gap >= REST):
            k = 0 if gap is None else 1 if gap <= EDGES[0] else 2 if gap <= EDGES[1] else 3
            heard = any(coda[s - WIN : s])
            cells[k][0 if heard else 1] += 1
            cells[k][2 if heard else 3] += bool(onset[s])
        if touching[s]:
            last = s + 1
    num = sum(a * t0 / (t1 + t0) for t1, t0, a, b in cells.values())
    den = sum(b * t1 / (t1 + t0) for t1, t0, a, b in cells.values())
    return num, den, sum(a + b for t1, t0, a, b in cells.values() if t1 and t0)


def self_test():
    rng = np.random.default_rng(5)
    checked = 0
    for _ in range(20):
        length, day, touching, onset, coda, _ = simulate(rng, 30, 8, 90, 0.05, 0.02, effect=2.0, burst=2.0)
        blind = (rng.random(coda.shape) < 0.01) & (np.arange(coda.shape[1]) < length[:, None])
        num, den, usable, _, _ = tables(length, touching, onset, coda, blind, draw_shifts(30, 2, rng))
        for f in range(30):
            n, d, u = plain(length[f], touching[f], onset[f], coda[f], blind[f])
            assert abs(n - num[0, f]) < 1e-9 and abs(d - den[0, f]) < 1e-9 and u == usable[f], f
            checked += 1
    # Every touch follows a coda by 5 s: it must count for "after a coda" only.
    one, no_blind = np.zeros((1, 200), bool), np.zeros((1, 200), bool)
    onset, coda = one.copy(), one.copy()
    onset[0, [50, 100, 150]] = coda[0, [45, 95, 145]] = True
    num, den, _, after, every = tables(np.array([200]), onset, onset, coda, no_blind, np.zeros((1, 1), int))
    assert after[0] == every[0] == 3 and num[0, 0] > 0 and den[0, 0] == 0
    # Logs with nothing to compare must never come out as "no" or "yes".
    length, day, touching, onset, coda, _ = simulate(rng, 120, 30, 90, 0.05, 0.02)
    none, full = np.zeros_like(coda), np.arange(coda.shape[1]) < length[:, None]
    blind = none
    empty = {
        "all blind": (day, touching, onset, coda, full),
        "no touches": (day, none, none, coda, blind),
        "no codas": (day, touching, onset, none, blind),
        "a coda every second": (day, touching, onset, full, blind),
        "one day only": (np.zeros(120, int), touching, onset, coda, blind),
    }
    for name, (d, *log) in empty.items():
        num, den, usable, _, _ = tables(length, *log, draw_shifts(120, 39, rng))
        assert verdict(d, num, den, usable, rng)["say"] == "cannot tell", name
    num, den, usable, _, _ = tables(length, touching, onset, coda, blind, draw_shifts(120, 39, rng))
    assert np.isfinite(verdict(day, num, den, usable, rng)["ratio"]), "the full log must be judged"
    print(
        f"self-test passed: {checked} films counted twice, one planted case, {len(empty)} logs with nothing to compare"
    )


def rows(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def read_log(paths):
    films = {r["film"]: (r["day"], int(float(r["length_s"]))) for r in rows(paths[0])}
    at = {name: i for i, name in enumerate(sorted(films))}
    length = np.array([films[name][1] for name in at])
    touching, onset, coda, blind = (np.zeros((len(at), length.max()), bool) for _ in range(4))

    def second(row, key):
        i, s = at.get(row["film"]), float(row[key])
        if i is None or not 0 <= s <= length[i]:
            raise SystemExit(f"this row does not fit any film in {paths[0]}: {row}")
        return i, min(int(s), length[i] - 1)

    for r in sorted(rows(paths[1]), key=lambda r: float(r["start_s"])):
        i, a = second(r, "start_s")
        onset[i, a] |= not touching[i, a]
        touching[i, a : max(a + 1, second(r, "stop_s")[1] if r["stop_s"] else 0)] = True
    for r in rows(paths[2]):
        coda[second(r, "start_s")] = True
    for r in rows(paths[3]) if len(paths) > 3 else []:
        i, a = second(r, "start_s")
        blind[i, a : second(r, "stop_s")[1] + 1] = True
    return length, np.array([films[name][0] for name in at]), touching, onset, coda, blind


def write_example(folder):
    """A made-up log in which a coda doubles the touch rate."""
    out = pathlib.Path(folder)
    out.mkdir(parents=True, exist_ok=True)
    length, day, touching, onset, coda, _ = simulate(np.random.default_rng(77), rate=RATES[20], effect=2.0, **THESIS)
    names = [f"f{i:03d}" for i in range(length.size)]
    touches = []
    for i, s in zip(*np.nonzero(onset), strict=True):
        stop = s + 1
        while stop < length[i] and touching[i, stop] and not onset[i, stop]:
            stop += 1
        touches.append((names[i], s, stop))
    files = {
        "films": [
            ("film", "day", "length_s"),
            *((n, f"d{d:02d}", x) for n, d, x in zip(names, day, length, strict=True)),
        ],
        "touches": [("film", "start_s", "stop_s"), *touches],
        "codas": [("film", "start_s"), *((names[i], s) for i, s in zip(*np.nonzero(coda), strict=True))],
        "blind": [("film", "start_s", "stop_s"), ("f003", 5, 20), ("f010", 0, 12)],
    }
    for name, table in files.items():
        with open(out / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows(table)
    print("wrote", ", ".join(f"{n}.csv ({len(x) - 1} rows)" for n, x in files.items()))


def score(paths):
    rng = np.random.default_rng(20261222)
    length, day, touching, onset, coda, blind = read_log(paths)
    shifts = draw_shifts(length.size, 999, rng)
    num, den, usable, after, every = tables(length, touching, onset, coda, blind, shifts)
    print("day  films  codas  touches  after a coda  usable")
    for d in np.unique(day):
        m = day == d
        print(d, m.sum(), coda[m].sum(), every[m].sum(), after[m].sum(), usable[m].sum())
    v = verdict(day, num, den, usable, rng, 2000)
    print(f"all  {length.size}  {coda.sum()}  {every.sum()}  {after.sum()}  {usable.sum()}")
    print(f"sums: {num[0].sum():.4f} after a coda, {den[0].sum():.4f} otherwise")
    print(f"usable touches: {v['touches']} on {v['days']} days (at least {MIN_TOUCHES} on {MIN_DAYS} are needed)")
    if np.isnan(v["ratio"]):
        print("too little to compare: cannot tell")
    else:
        found = f"{v['ratio']:.2f} ({v['lo']:.2f} to {v['hi']:.2f}), p {v['p']:.3f}"
        print(f"touches after a coda against similar moments: {found}: {v['say']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--example", metavar="DIR")
    ap.add_argument("--log", nargs="+", metavar="CSV")
    ap.add_argument("--simulate", action="store_true")
    ap.add_argument("--runs", type=int, default=200)
    ap.add_argument("--copies", type=int, default=39)
    ap.add_argument("--procs", type=int, default=4)
    a = ap.parse_args()
    if a.self_test:
        self_test()
    if a.example:
        write_example(a.example)
    if a.log:
        if len(a.log) not in (3, 4):
            ap.error("--log needs films.csv, touches.csv, codas.csv and, if there is one, blind.csv")
        score(a.log)
    if a.simulate:
        run_simulation(a.runs, a.copies, a.procs)


if __name__ == "__main__":
    main()
