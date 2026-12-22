"""Do T-1298's six negative slopes survive missed and extra clicks? See missed-click-slope-plan.md.

  python -s -E missed_click_slope.py DominicaCodas.csv pacific_coda_data.csv data_MedSpermWhales_RawCodas.csv --count | --errors | --screen | --power | --score
  python -s -E missed_click_slope.py --rates sperm-whale-dialogues.csv dswp-2014-2016-retagged-maor-2025.csv DominicaCodas.csv

Rows, date rule, slope and sign-flip test come unchanged from longer_faster.py (T-1298). Needs NumPy.
Only --score computes a slope with real tempo that T-1298 has not published. --errors, --screen and --power shuffle tempo within every date first.
"""
import collections
import csv
import hashlib
import pathlib
import sys

import numpy as np

import longer_faster as lf
import ornament_agreement as views

SIX = ("EC1", "PALI", "PO", "RI", "SH", "SI")
TOLERANCE = .1  # every gap within 10%, from T-1489
LIMIT = .05  # share of codas with a wrong click count, from --rates
DETECTOR = .3  # share left incomplete by the published automatic detector
RATES = (.01, LIMIT, .1, .2, DETECTOR)
SHA = ("53dd44fbfb0040da93656aa44883954f3abe18dd6539e90c625af86a96db6b45",
       "96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf",
       "67148f6eed6d8373755eabe9409941e4fc033d34c365949d3a77897f5ebe2d71")


# --- marking errors: gaps of one coda (and of another coda of its date) -> gaps as they would be marked

def merge(g, i):
    return np.r_[g[:i], g[i] + g[i + 1], g[i + 2:]]


def miss_inner(g, other, rng):
    return merge(g, rng.integers(len(g) - 1))


def miss_end(g, other, rng):
    return g[1:] if rng.random() < .5 else g[:-1]


def extra_inner(g, other, rng):
    i, u = rng.choice(len(g), p=g / g.sum()), rng.random()
    return np.r_[g[:i], g[i] * u, g[i] * (1 - u), g[i + 1:]]


def extra_end(g, other, rng):
    return np.r_[g, rng.choice(other)]


def joined(g, other, rng):
    return np.r_[g, 2 * max(g.max(), other.max()), other]


def overlapped(g, other, rng):
    return np.diff(np.sort(np.r_[0, np.cumsum(g), rng.random() * g.sum() + np.r_[0, np.cumsum(other)]]))


ERRORS = {f.__name__: f for f in (miss_inner, miss_end, extra_inner, extra_end, joined, overlapped)}
ERRORS["miss_inner_long"] = miss_inner  # the same, but a coda's chance grows with its number of inner clicks


def damage(rows, kind, rate, rng):
    """Rows with one marking error in a share of codas, and which rows were hit. T-1298's 3 to 10 clicks still apply."""
    days, out, hit = by_date(rows), [], []
    for index in days.values():
        n = np.array([len(rows[i][3]) for i in index])
        p = rate * (n - 1) / (n - 1).mean() if kind == "miss_inner_long" else np.full(len(n), rate)
        for i, bad in zip(index, rng.random(len(n)) < p):
            r = rows[i]
            if bad:
                r = r[:3] + (ERRORS[kind](r[3], rows[rng.choice(index)][3], rng),)
            if 2 <= len(r[3]) <= 9:
                out.append(r)
                hit.append(bad)
    return out, np.array(hit)


def by_date(rows):
    days = collections.defaultdict(list)
    for i, r in enumerate(rows):
        days[r[0], r[2]].append(i)
    return days


def shuffled(rows, rng, b=0, spread=None):
    """Tempo dealt out again among the codas of each date, each keeping its rhythm. Then a slope b, plus a draw from spread, is planted."""
    out = list(rows)
    for (name, _), index in by_date(rows).items():
        tempo = rng.permutation([rows[i][3].mean() for i in index])
        s = b + (rng.choice(spread[name]) if spread and name in spread else 0)
        for i, m in zip(index, tempo):
            g = rows[i][3]
            out[i] = rows[i][:3] + (g / g.mean() * m * len(g) ** s,)
    return out


# --- screens

def near(short, long):
    """For lists of gap vectors: which short ones equal, gap by gap, some long one, and which long ones equal some short one."""
    if not len(short) or not len(long):
        return np.zeros(len(short), bool), np.zeros(len(long), bool)
    a, b = np.array(short), np.array(long)
    ok = (np.abs(b[None] / a[:, None] - 1) <= TOLERANCE).all(2)
    return ok.any(1), ok.any(0)


def suspects(rows):
    """Flags over rows: 'missed' equals another coda of its group and date with one inner click taken out (the screen of T-1489),
    'extra' is that other coda, 'joined' splits at its longest gap, 10% above any other, into two codas that each equal another coda of the date."""
    flag = {k: np.zeros(len(rows), bool) for k in ("missed", "extra", "joined")}
    for index in by_date(rows).values():
        size = collections.defaultdict(list)
        for i in index:
            size[len(rows[i][3])].append(i)
        for k, longer in size.items():
            whole = [rows[i][3] for i in longer]
            short = size.get(k - 1, [])
            for j in range(k - 1):
                a, b = near([rows[i][3] for i in short], [merge(g, j) for g in whole])
                flag["missed"][np.array(short, int)[a]] = True
                flag["extra"][np.array(longer, int)[b]] = True
            for j in range(2, k - 2):
                left = near([g[:j] for g in whole], [rows[i][3] for i in size.get(j, [])])[0]
                right = near([g[j + 1:] for g in whole], [rows[i][3] for i in size.get(k - j - 1, [])])[0]
                pause = np.array([g[j] >= (1 + TOLERANCE) * np.delete(g, j).max() for g in whole])
                flag["joined"][np.array(longer, int)[left & right & pause]] = True
    return flag


def without(rows, flag):
    return [r for r, f in zip(rows, flag) if not f]


def placebo(rows, flag, rng):
    """As many codas taken out at random from the same date and click count."""
    out = np.zeros(len(rows), bool)
    cells = collections.defaultdict(list)
    for i, r in enumerate(rows):
        cells[r[0], r[2], len(r[3])].append(i)
    for index in cells.values():
        out[rng.permutation(index)[:flag[index].sum()]] = True
    return out


# --- the rule

def slopes(rows):
    return {k: np.array([lf.slope(x, y) for x, y in v]) for k, v in lf.by_day(rows).items()}


def tested(b, rng, draws=20000):
    """T-1298's sign flips and Holm step on given date slopes."""
    return lf.test({k: [(v, 0) for v in d] for k, d in b.items()}, rng, lambda v, _: v, draws)


def passes(result):
    return {k for k in SIX if k in result and result[k][0] < 0 and result[k][3] <= .05}


def error_slope(rows, rate, rng, worlds=100):
    """{kind: {group: mean slope that this marking error alone makes when tempo is shuffled}}"""
    clean = [slopes(shuffled(rows, rng)) for _ in range(worlds)]
    zero = {k: np.mean([w[k].mean() for w in clean]) for k in clean[0]}
    out = {}
    for kind in ERRORS:
        v = [slopes(damage(shuffled(rows, rng), kind, rate, rng)[0]) for _ in range(worlds)]
        out[kind] = {k: np.mean([w[k].mean() for w in v if k in w]) - zero[k] for k in zero}
    return out


def worst(table):
    return {k: min(0, min(t[k] for t in table.values())) for k in next(iter(table.values()))}


def survivors(rows, bias, rng, draws=20000):
    """(all three, T-1298's test, after the screen, after taking off the slope that errors alone make)"""
    b = slopes(rows)
    raw = passes(tested(b, rng, draws))
    screen = passes(tested(slopes(without(rows, suspects(rows)["missed"])), rng, draws))
    offset = passes(tested({k: v - bias[k] for k, v in b.items()}, rng, draws))
    return raw & screen & offset, raw, screen, offset


# --- commands

def line(d, form="{:+.3f}"):
    return "  ".join(f"{k} " + form.format(v) for k, v in d.items())


def rates(dialogues, retagged, catalogue):
    source = list(csv.DictReader(open(dialogues, newline="")))
    times = collections.defaultdict(list)
    for i, r in enumerate(source):
        times[r["REC"][2:6]].append(i)
    total, wrong = collections.Counter(), collections.Counter()
    for a in sorted(times):
        for b in sorted(times):
            if a < b and a[:3] == b[:3]:
                # any window of five starts, 20 ms, as in ornament-agreement.md
                for i, j in links(source, times[a], times[b]):
                    n, m = int(source[i]["nClicks"]), int(source[j]["nClicks"])
                    if min(n, m) <= 10 and max(n, m) >= 3:
                        total[a[:3]] += 1
                        wrong[a[:3]] += n != m
    n, k = sum(total.values()), sum(wrong.values())
    z, p = 1.96, k / n
    high = (p + z * z / 2 / n + z * (p * (1 - p) / n + z * z / 4 / n / n) ** .5) / (1 + z * z / n)
    print(f"one call marked on two tags, 3 to 10 clicks on either: click count differs in {k} of {n} = {p:.1%}, 95% upper limit {high:.1%}")
    print("  by day of year:", {d: f"{wrong[d]} of {total[d]}" for d in total})
    old = {r["codaNUM2018"]: int(r["nClicks"]) for r in csv.DictReader(open(catalogue, encoding="utf-8-sig", newline=""))}
    change = collections.Counter()
    for r in csv.DictReader(open(retagged, newline="")):
        if 3 <= old.get(r["codaNUM2018"], 0) <= 10:
            change[int(float(r["nClicks"])) - old[r["codaNUM2018"]]] += 1
    print(f"later release of 2014-2016 against DominicaCodas, same coda number: change of click count {dict(change)}, "
          f"{1 - change[0] / sum(change.values()):.1%} of {sum(change.values())}")


def links(source, a, b):
    n, r = 5, 20000
    pairs, _, _ = views.match(views.starts(source, a), views.starts(source, b), n, r)
    return {(a[i], b[j]) for i, j in pairs}


def errors(rows, rng):
    print("slope made by one marking error when tempo is shuffled (100 worlds)")
    for rate in RATES:
        table = error_slope(rows, rate, rng)
        for kind, t in table.items():
            print(f"  {rate:4.0%} {kind:16s} {line(t, '{:+.2f}')}", flush=True)
        if rate == LIMIT:
            bias = worst(table)
    print("taken off in the rule:", line(bias), flush=True)


def screen_check(rows, rng):
    b = slopes(rows)
    print("screen on shuffled tempo without errors (100 worlds): share removed, slope before, after, after random removal")
    seen = collections.defaultdict(list)
    for _ in range(100):
        world = shuffled(rows, rng)
        flag = suspects(world)
        base = slopes(world)
        for name in flag:
            kept, random = slopes(without(world, flag[name])), slopes(without(world, placebo(world, flag[name], rng)))
            for k in b:
                share = np.mean([f for r, f in zip(world, flag[name]) if r[0] == k])
                if k in kept and k in random:
                    seen[name, k].append((share, base[k].mean(), kept[k].mean(), random[k].mean()))
    for (name, k), v in seen.items():
        print(f"  {name:7s} {k:5s} " + "{:.1%}  {:+.3f}  {:+.3f}  {:+.3f}".format(*np.mean(v, 0)) + f"  ({len(v)} worlds)", flush=True)

    print("\nreal codas, errors planted in 5%, counts only: share of the planted ones that a screen finds")
    for kind, name in (("miss_inner", "missed"), ("extra_inner", "extra"), ("joined", "joined")):
        world, hit = damage(rows, kind, LIMIT, rng)
        flag = suspects(world)[name]
        print(f"  {kind:12s} " + line({k: np.mean([f for r, f, h in zip(world, flag, hit) if h and r[0] == k] or [np.nan]) for k in b}, "{:.0%}"), flush=True)


def power(rows, rng):
    spread = {k: v - v.mean() for k, v in slopes(rows).items()}
    bias = worst(error_slope(rows, LIMIT, rng))
    print("share of 100 worlds in which each group passes. Dates vary as in T-1298")
    for kind, rate, slope in [(None, 0, 0), ("miss_inner", LIMIT, 0), ("miss_inner_long", LIMIT, 0), ("extra_inner", LIMIT, 0),
                              ("overlapped", LIMIT, 0), ("miss_inner", .1, 0), ("miss_inner", DETECTOR, 0)] + \
                             [("miss_inner", LIMIT, s) for s in (-.1, -.2, -.3, -.4, -.6, -1)]:
        seen = [collections.Counter() for _ in range(4)]
        for _ in range(100):
            world = shuffled(rows, rng, slope, spread)
            if kind:
                world, _ = damage(world, kind, rate, rng)
            for c, s in zip(seen, survivors(world, bias, rng, 2000)):
                c.update(s)
        print(f"  planted {slope:+.1f}, {kind or 'no error'} {rate:.0%}")
        for title, c in zip(("survives", "T-1298", "screen", "offset"), seen):
            print(f"    {title:9s}" + line({k: c[k] / 100 for k in SIX}, "{:.2f}"), flush=True)


def count(rows):
    """How many codas and dates are left. No slope."""
    print("codas, dates used by T-1298", {k: (sum(r[0] == k for r in rows), len(v)) for k, v in lf.by_day(rows).items()})
    for name, f in suspects(rows).items():
        left = lf.by_day(without(rows, f))
        print(f"{name:7s} removed", {k: sum(bool(x) for r, x in zip(rows, f) if r[0] == k) for k in lf.by_day(rows)}, "dates left", {k: len(v) for k, v in left.items()})


def score(rows, rng):
    b = slopes(rows)
    table = {rate: error_slope(rows, rate, rng) for rate in RATES}
    bias = worst(table[LIMIT])
    lf.show("T-1298 again", tested(b, rng))
    flag = suspects(rows)
    lf.show("MAIN 1, without codas that look like another one with a missed click", tested(slopes(without(rows, flag["missed"])), rng))
    print("\nslope that errors alone make at the limit:", line(bias))
    lf.show("MAIN 2, that slope taken off", tested({k: v - bias[k] for k, v in b.items()}, rng))
    both, raw, screen, offset = survivors(rows, bias, rng)
    for k in SIX:
        print(f"  {k:5s} " + ("SURVIVES" if k in both else "falls: " + ", ".join(t for t, s in (("T-1298", raw), ("screen", screen), ("offset", offset)) if k not in s)))
    print(f"READING: {len(both)} of 6 survive")
    for rate in RATES:
        w = worst(table[rate])
        print(f"errors in {rate:.0%}: pass with the slope taken off", sorted(passes(tested({k: v - w[k] for k, v in b.items()}, rng))), " taken off", line(w))
    for name in ("extra", "joined"):
        lf.show(f"without suspects: {name}", tested(slopes(without(rows, flag[name])), rng))
    lf.show("without all three kinds of suspects", tested(slopes(without(rows, flag["missed"] | flag["extra"] | flag["joined"])), rng))
    for name, f in flag.items():
        v = [slopes(without(rows, placebo(rows, f, rng))) for _ in range(200)]
        print(f"as many codas removed at random, {name}: ", line({k: np.mean([w[k].mean() for w in v if k in w]) for k in b}))


def main():
    if sys.argv[1] == "--rates":
        return rates(*sys.argv[2:5])
    for path, digest in zip(sys.argv[1:4], SHA):
        if hashlib.sha256(pathlib.Path(path).read_bytes()).hexdigest() != digest:
            sys.exit(f"unexpected version of {path}")
    rows = [r[:3] + (np.array(r[3]),) for r in lf.load(sys.argv[1:4])[0]]
    rng = np.random.default_rng(lf.SEED)
    if "--count" in sys.argv:
        count(rows)
    for name, step in (("--errors", errors), ("--screen", screen_check), ("--power", power), ("--score", score)):
        if name in sys.argv:
            step(rows, rng)


if __name__ == "__main__":
    main()
