"""Usage: python3 -I experiments/remote_shortage_posthoc.py DATA_DIR [--test | --c2 | --c3]

This script is post hoc, added after scoring; criteria frozen in remote-shortage-posthoc-plan.md before running.
Checks A, B1, B2, C and D of that plan try to break T-1056's scored result with two rivals: the
censoring rule removing quick starts, and missed or merged annotations. Imports remote_shortage.py
(the frozen scorer) unchanged and reuses its parser, IPI estimator, identity rule, timelines, model
and rotations. DATA_DIR is the scorer's. Nothing is written.

--test runs the self-tests of the new pieces (no recordings needed). --c2 and --c3 run only the addenda
written after the post hoc run and before running them, in remote-shortage-checks.md: C2 is check C with
T-404's click-by-click grouping, C3 asks whether C2's candidates carry a listener's IPI.
"""

import argparse
import bisect
import itertools
import math
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.ndimage import maximum_filter1d
from scipy.signal import find_peaks

sys.path.insert(0, str(Path(__file__).parent))
import remote_shortage as rs

# A: time from the latest other annotated end to a coda's start (s), as (lo, hi]
A_BINS = ((0, 0.25), (0.25, 2), (2, 4), (4, 10), (10, math.inf))
A_LIMIT = 1.5  # unreliable share in (0.25, 2] against (2, 10]
# B1: an unknown coda with an IPI within this many ms of the centre is the listener's own
B1_NEAR = 0.10
# C: click detection (T-404's reply_gap_audio.py, with this plan's parameters) and timing bins (s)
WINDOW, SPACING, PERCENTILE = 0.002, 0.030, 10
GROUP_GAP, CLICKS, SPAN, WIDEN = 0.7, (3, 15), 3.0, 0.05
C_BINS = ((0, 0.25), (0.25, 2), (2, 4), (4, 10))
C_COUNT, C_RATE = 13, 1.5  # (0.25, 2] needs >= the deficit E_own - O and >= 1.5 times the (2, 4] rate
# D: possible merged rows
MERGED_GAP, MERGED_FACTOR = 1.0, 3


def bin_of(age, bins):
    """Index of the (lo, hi] bin holding age, or None (no earlier end, zero, or beyond the last bin)."""
    if age is None:
        return None
    return next((k for k, (lo, hi) in enumerate(bins) if lo < age <= hi), None)


def age_at(ends, t):
    """t minus the latest of the sorted ends at or before t; None if there is none."""
    k = bisect.bisect_right(ends, t)
    return t - ends[k - 1] if k else None


def exposure(spans, duration, bins):
    """Seconds spent in each bin of time since the latest annotated end, over [0, duration] while no
    annotated row (start to last click) is running. Before the first row there is no earlier end."""
    out = [0.0] * len(bins)
    block = None

    def gap(g):
        for k, (lo, hi) in enumerate(bins):
            out[k] += max(0.0, min(hi, g) - lo)

    for a, b in sorted(spans):
        if block is not None and a > block:
            gap(a - block)
        block = b if block is None else max(block, b)
    if block is not None and duration > block:
        gap(duration - block)
    return out


def grouped(times, split):
    """Groups of times (gaps <= GROUP_GAP, never where split(previous, next)) with CLICKS picks, at most SPAN s long."""
    groups, cur = [], []
    for t in times:
        if cur and (t - cur[-1] > GROUP_GAP or split(cur[-1], t)):
            groups.append(cur)
            cur = []
        cur.append(t)
    if cur:
        groups.append(cur)
    return [g for g in groups if CLICKS[0] <= len(g) <= CLICKS[1] and g[-1] - g[0] <= SPAN]


def candidates(picks, spans):
    """C: groups of all picks that touch no span +- WIDEN."""
    return [
        g
        for g in grouped(picks, lambda a, b: False)
        if not any(g[0] <= b + WIDEN and g[-1] >= a - WIDEN for a, b in spans)
    ]


def loose(picks, spans):
    """C2 (T-404's click-by-click rule): drop picks within WIDEN of a span, regroup the rest, never across a span."""
    free = [t for t in picks if not any(a - WIDEN <= t <= b + WIDEN for a, b in spans)]
    return grouped(free, lambda t1, t2: any(t1 < a - WIDEN and b + WIDEN < t2 for a, b in spans))


def merged_row(times):
    gaps = [float(b - a) for a, b in itertools.pairwise(times)]
    return max(gaps) > MERGED_GAP or max(gaps) > MERGED_FACTOR * rs.median(gaps)


# ---------------------------------------------------------------- B: timelines with re-roled unknown codas


def never(c, centre):
    return False


def b1(c, centre):
    return c["ipi"] is not None and abs(c["ipi"] - centre) <= B1_NEAR


def b2(c, centre):
    return True


def timelines(oc, recs, as_own):
    """The scorer's timelines() under its primary rule, except that an unknown coda c with
    as_own(c, centre) is the listener's own coda; the other unknown codas still censor."""
    rows, tdate, unknown, found = [], {}, {}, []
    for name in sorted(recs):
        for centre, width in rs.listeners(recs[name]):
            tag = f"{name} {centre:.3f}"
            tdate[tag], unknown[tag], n = rs.encounter(name), [], Counter()
            for c in recs[name]:
                r = rs.role(c, centre, rs.PRIMARY[2])
                if r == "unknown" and as_own(c, centre):
                    r = "own"
                n[r] += 1
                if r == "unknown":
                    unknown[tag].append(int(c["times"][0] * oc.U))
                else:
                    rows.append(rs.make(oc, c, tag, int(r == "own"), tdate[tag]))
            unknown[tag].sort()
            found.append((name, tag, centre, width, n))
    return rows, tdate, unknown, found


def primary(oc, recs, as_own, label):
    """The scorer's primary block (its run(), rotations included) on the re-roled timelines."""
    rows, tdate, unknown, found = timelines(oc, recs, as_own)
    ivs, why, ctx, cause = rs.silences(oc, rows, tdate, unknown)
    rsets = oc.risk_sets(ivs)
    oth, own = rs.clocks(oc, ctx)
    rot_z, betas = [0] * len(rsets), []
    for rot in oc.rotation_shifts(ctx, oc.ROTATIONS):
        Dr = oc.design(ivs, rsets, {t: sorted(rot[t].values()) for t in ctx}, own)
        rot_z = [a + X[pos][0] for a, (_, X, pos) in zip(rot_z, Dr)]
        betas.append(oc.fit(Dr, oc.FULL)[0])
    E_rot = sum(rot_z) / len(betas)

    def build(iv):
        return oc.design(iv, oc.risk_sets(iv), oth, own)

    D = build(ivs)
    O, E_own = oc.observed(D), oc.e_own(D)
    print(
        f"== {label}: listeners {len(found)}; own {sum(x[4]['own'] for x in found)}, cue "
        f"{sum(x[4]['cue'] for x in found)}, unknown {sum(x[4]['unknown'] for x in found)}"
    )
    print("own codas: " + ", ".join(f"{k} {why[k]}" for k in oc.REASONS) + f"; sum {sum(why.values())}")
    print(
        f"silences {len(ivs)}, events {len(D)}, censored {len(ivs) - len(D)} ("
        + ", ".join(f"{k} {cause[k]}" for k in ("cluster end", "unknown coda", "other"))
        + ")"
    )
    print(f"O {O}; E_own {E_own:.6f} (O/E_own {rs.ratio(O, E_own)}); E_rot {E_rot:.6f} (O/E_rot {rs.ratio(O, E_rot)})")
    v, _ = rs.decide(oc, ivs, D, build, E_rot, betas)
    print(f"frozen decision rule applied to this variant (reported only): {v}")
    beta = oc.fit(D, oc.FULL)[0]
    R = len(betas)
    p_lower = (1 + sum(b <= beta for b in betas)) / (1 + R)
    return math.exp(beta), p_lower


# ---------------------------------------------------------------- checks


def check_a(recs, names):
    print(f"== A. Reliability by timing: codas in the {len(names)} recordings with a listener")
    n, bad, none = [0] * len(A_BINS), [0] * len(A_BINS), Counter()
    for name in names:
        for c in recs[name]:
            ends = sorted(o["times"][-1] for o in recs[name] if o is not c)
            k = bin_of(age_at(ends, c["times"][0]), A_BINS)
            if k is None:
                none[c["reliable"]] += 1
                continue
            n[k] += 1
            bad[k] += not c["reliable"]
    for (lo, hi), a, b in zip(A_BINS, n, bad):
        print(f"  ({lo}, {hi}] s: codas {a}, without a reliable IPI {b}, share {rs.ratio(b, a)}")
    print(f"  no earlier end (or zero gap): codas {sum(none.values())}, without a reliable IPI {none[False]}")
    quick = bad[1] / n[1]
    later = (bad[2] + bad[3]) / (n[2] + n[3])
    against = quick > A_LIMIT * later
    print(
        f"  criterion: share in (0.25, 2] {quick:.6f} against {A_LIMIT} x share in (2, 10] "
        f"({bad[2] + bad[3]}/{n[2] + n[3]} = {later:.6f}; limit {A_LIMIT * later:.6f}): "
        f"{'COUNTS AGAINST the result' if against else 'does not count against the result'}"
    )
    return against


def detected(data, recs, names, group):
    """Per recording with a listener: name, band-passed signal, rate, picks, candidates (group(picks, rows)),
    sorted annotated ends and C's exposure per bin."""
    digests = {k: v for k, v in rs.manifest("paired-opening.sha256").items() if k.startswith("Remote/")}
    for name in names:
        y, rate = rs.prep(rs.checked(data / f"Remote/{name}.WAV", digests[f"Remote/{name}.WAV"]))
        env = np.abs(y)
        maxed = maximum_filter1d(env, 2 * round(WINDOW * rate) + 1)
        clicks = np.array([float(t) for c in recs[name] for t in c["times"]])
        index = np.round(clicks * rate).astype(int)
        threshold = np.percentile(maxed[index[(index >= 0) & (index < len(env))]], PERCENTILE)
        picks = find_peaks(env, height=threshold, distance=round(SPACING * rate))[0] / rate
        spans = [(float(c["times"][0]), float(c["times"][-1])) for c in recs[name]]
        ends = sorted(b for _, b in spans)
        yield name, y, rate, picks, group(picks, spans), ends, exposure(spans, len(y) / rate, C_BINS)


def check_c(data, recs, names, group=candidates, label="C. Unannotated click groups"):
    print(
        f"== {label} in the {len(names)} recordings with a listener (threshold: "
        f"{PERCENTILE}th percentile of annotated clicks' +-{WINDOW * 1000:g} ms peak levels)"
    )
    count, expo, other = [0] * len(C_BINS), [0.0] * len(C_BINS), Counter()
    for name, y, rate, picks, groups, ends, ex in detected(data, recs, names, group):
        bins = [bin_of(age_at(ends, g[0]), C_BINS) for g in groups]
        for k in bins:
            if k is None:
                other[name] += 1
            else:
                count[k] += 1
        expo = [a + b for a, b in zip(expo, ex)]
        print(
            f"  {name}: duration {len(y) / rate:.1f} s, picks {len(picks)}, candidates {len(groups)}; per bin "
            + ", ".join(f"{sum(k == j for k in bins)} in {e:.1f} s" for j, e in enumerate(ex))
            + f"; outside the bins {other[name]}"
        )
    rates = [c / e if e else math.nan for c, e in zip(count, expo)]
    for (lo, hi), c, e, r in zip(C_BINS, count, expo, rates):
        print(f"  ({lo}, {hi}] s: candidates {c}, exposure {e:.3f} s, rate {r:.6f} per s")
    print(f"  candidates outside the bins (no earlier end, or more than 10 s after it): {sum(other.values())}")
    against = count[1] >= C_COUNT and rates[1] >= C_RATE * rates[2]
    print(
        f"  criterion: (0.25, 2] holds {count[1]} candidates (needs >= {C_COUNT}) and its rate is "
        f"{rs.ratio(rates[1], rates[2])} times that of (2, 4] (needs >= {C_RATE}): "
        f"{'COUNTS AGAINST the result' if against else 'does not count against the result'}"
    )
    return against


def c3_class(y, rate, group, centres):
    """C3: 'short' (< MIN_CLICKS picks), 'unreliable', 'reliable' or 'listener-like' (reliable and within the
    scorer's own window of a listener centre), with the scorer's IPI estimator on the picks as click times."""
    if len(group) < rs.MIN_CLICKS:
        return "short"
    ipi, agree, _ = rs.coda_ipi(y, rate, group)
    if ipi is None or agree < rs.MIN_AGREE:
        return "unreliable"
    return "listener-like" if any(abs(ipi - m) <= rs.PRIMARY[2] for m in centres) else "reliable"


def check_c3(data, recs, names):
    print(
        f"== C3. Are C2's candidates listener-like? Candidates with >= {rs.MIN_CLICKS} picks; reliable: click "
        f"agreement >= {rs.MIN_AGREE}; listener-like: reliable and within {rs.PRIMARY[2]} ms of a listener centre"
    )
    kinds = ("listener-like", "reliable")
    count = {k: [0] * len(C_BINS) for k in kinds}
    expo, total = [0.0] * len(C_BINS), Counter()
    for name, y, rate, _, groups, ends, ex in detected(data, recs, names, loose):
        centres = [m for m, _ in rs.listeners(recs[name])]
        here = {k: [0] * len(C_BINS) for k in kinds}
        seen = Counter()
        for g in groups:
            cls = c3_class(y, rate, g, centres)
            seen[cls] += 1
            b = bin_of(age_at(ends, g[0]), C_BINS)
            if b is None:
                seen[f"{cls} outside the bins"] += 1
                continue
            if cls == "listener-like":
                here["listener-like"][b] += 1
            if cls in kinds:
                here["reliable"][b] += 1
        total.update(seen)
        expo = [a + b for a, b in zip(expo, ex)]
        for k in kinds:
            count[k] = [a + b for a, b in zip(count[k], here[k])]
        print(
            f"  {name}: centres {', '.join(f'{m:.3f}' for m in centres)}; candidates {len(groups)}, short "
            f"{seen['short']}, unreliable {seen['unreliable']}, reliable {seen['reliable'] + seen['listener-like']} "
            f"(listener-like {seen['listener-like']}); per bin listener-like/reliable "
            + ", ".join(f"{a}/{b}" for a, b in zip(here["listener-like"], here["reliable"]))
        )
    for j, (lo, hi) in enumerate(C_BINS):
        e = expo[j]
        print(
            f"  ({lo}, {hi}] s: exposure {e:.3f} s; listener-like {count['listener-like'][j]}, rate "
            f"{count['listener-like'][j] / e:.6f} per s; all reliable {count['reliable'][j]}, rate "
            f"{count['reliable'][j] / e:.6f} per s"
        )
    print(
        f"  all candidates: short {total['short']}, unreliable {total['unreliable']}, reliable "
        f"{total['reliable'] + total['listener-like']} (listener-like {total['listener-like']}); outside the bins: "
        f"listener-like {total['listener-like outside the bins']}, other reliable "
        f"{total['reliable outside the bins']}"
    )
    against = count["listener-like"][1] >= C_COUNT
    print(
        f"  criterion: (0.25, 2] holds {count['listener-like'][1]} listener-like candidates (counts against if "
        f">= {C_COUNT}): {'COUNTS AGAINST the result' if against else 'does not count against the result'}"
    )
    return against


def check_d(recs, names, rows, ivs):
    print(
        f"== D. Possible merged rows: largest inter-click gap > {MERGED_GAP:g} s or > {MERGED_FACTOR} x the "
        "row's median gap (reported only)"
    )
    own = {r["line"] for r in rows if r["focal"] == 1}
    ends = {v["target"] for v in ivs if v["event"]}
    total = Counter()
    for name in sorted(recs):
        flagged = [c for c in recs[name] if merged_row(c["times"])]
        if not flagged:
            continue
        k_own = sum(c["line"] in own for c in flagged)
        k_end = sum(c["line"] in ends for c in flagged)
        listed = name in names
        total.update(rows=len(flagged), own=k_own, end=k_end, listener=len(flagged) * listed)
        print(
            f"  {name}{' (has a listener)' if listed else ''}: rows {len(flagged)} of {len(recs[name])} "
            f"(sheet rows {', '.join(str(c['row']) for c in flagged)}); own codas of a listener {k_own}, "
            f"of which end that listener's silence {k_end}"
        )
    print(
        f"  all: rows {total['rows']} of {sum(map(len, recs.values()))}, {total['listener']} in the recordings "
        f"with a listener; own codas of a listener {total['own']}, of which end a silence (event) {total['end']}"
    )


def setup(oc, data):
    recs = rs.load(data)
    rows, tdate, unknown, found = timelines(oc, recs, never)
    assert rows == rs.timelines(oc, recs)[0]
    names = sorted({x[0] for x in found})
    print(
        f"inputs: t465/own_cycle.py and the 66 Remote files match their SHA-256; codas {sum(map(len, recs.values()))}; "
        f"recordings with a listener {len(names)}"
    )
    return recs, rows, tdate, unknown, names


def run_c2(oc, data):
    recs, *_, names = setup(oc, data)
    c = check_c(data, recs, names, loose, "C2. Unannotated click groups, click by click (addendum)")
    print(f"READING C2: {'weakened by C2' if c else 'survives C2'}; the frozen verdict stays supported")


def run_c3(oc, data):
    recs, *_, names = setup(oc, data)
    c = check_c3(data, recs, names)
    print(f"READING C3: {'weakened by C3' if c else 'survives C3'}; the frozen verdict stays supported")


def run(oc, data):
    recs, rows, tdate, unknown, names = setup(oc, data)
    ivs, _, ctx, _ = rs.silences(oc, rows, tdate, unknown)
    D = oc.design(ivs, oc.risk_sets(ivs), *rs.clocks(oc, ctx))
    print(
        f"scored run reproduced (no re-roling): events {len(D)}, O {oc.observed(D)}, E_own {oc.e_own(D):.6f}, "
        f"beta cue {oc.fit(D, oc.FULL)[0]:.6f}"
    )
    print("-- Rival 1: the censoring rule removes quick starts")
    a = check_a(recs, names)
    hr, p_lower = primary(oc, recs, b1, f"B1. Unknown codas with an IPI within {B1_NEAR:.2f} ms of the centre as own")
    against_b1 = hr >= 0.90 or p_lower > 0.05
    print(
        f"  criterion: HR {hr:.6f} (counts against if >= 0.90), p_lower {p_lower:.4f} (counts against if > 0.05): "
        f"{'COUNTS AGAINST the result' if against_b1 else 'does not count against the result'}"
    )
    primary(oc, recs, b2, "B2. Every unknown coda as own (a bound, reported only)")
    print("-- Rival 2: missing or merged annotations")
    c = check_c(data, recs, names)
    check_d(recs, names, rows, ivs)
    failed = [k for k, x in (("A", a), ("B1", against_b1), ("C", c)) if x]
    print(
        "READING: "
        + (f"weakened by {', '.join(failed)}" if failed else "survives (no criterion counts against the result)")
        + "; the frozen verdict stays supported"
    )


# ---------------------------------------------------------------- self-tests


def self_test():
    # binning by time since the latest other end: ends at or before t count, (lo, hi] edges
    ends = [1.0, 3.0, 3.5]
    assert age_at(ends, 0.5) is None and age_at(ends, 3.0) == 0.0 and age_at(ends, 4.0) == 0.5
    assert [bin_of(x, A_BINS) for x in (None, 0.0, 0.25, 0.2500001, 2.0, 4.0, 10.0, 10.5)] == [
        None, None, 0, 1, 1, 2, 3, 4,
    ]  # fmt: skip
    assert bin_of(10.5, C_BINS) is None
    assert [bin_of(age_at(ends, t), A_BINS) for t in (0.9, 1.2, 3.4, 5.0, 8.0, 20.0)] == [None, 0, 1, 1, 3, 4]
    # exposure: rows 1-2 and 1.5-3 merge, 3.2-4 follows; nothing before the first row; file ends at 10 s
    got = exposure([(3.2, 4.0), (1.0, 2.0), (1.5, 3.0)], 10.0, C_BINS)
    assert np.allclose(got, [0.2 + 0.25, 1.75, 2.0, 2.0]), got
    assert exposure([(1.0, 2.0)], 2.0, C_BINS) == [0.0] * 4 and exposure([], 5.0, C_BINS) == [0.0] * 4
    assert np.allclose(exposure([(0.0, 1.0), (0.5, 1.1)], 1.6, C_BINS), [0.25, 0.25, 0, 0])
    # candidates: grouping by 0.7 s gaps, 3-15 picks, <= 3 s, no pick within 50 ms of a row
    picks = [5.0, 5.5, 6.1, 10.0, 10.1, 20.0, 20.6, 21.2, 21.8, 22.4, 23.0, 23.6, 30.0, 30.2, 30.4]
    assert candidates(picks, [(1.0, 2.0)]) == [[5.0, 5.5, 6.1], [30.0, 30.2, 30.4]]
    assert candidates(picks, [(6.14, 7.0), (29.0, 29.96)]) == []
    # C2: a pick inside a row is dropped, and groups never join across a row (C drops the whole group)
    picks, row = [5.0, 5.3, 5.6, 5.9, 6.05, 6.4, 6.7, 7.0], [(6.0, 6.1)]
    assert loose(picks, row) == [[5.0, 5.3, 5.6, 5.9], [6.4, 6.7, 7.0]] and candidates(picks, row) == []
    assert loose([5.0, 5.3, 5.96, 6.12, 6.5], row) == []  # 5.96 and 6.12 lie within 50 ms of the row
    # merged rows: one gap over 1 s, or over 3 x the median gap
    assert merged_row([0, 0.2, 0.4, 1.5]) and merged_row([0, 0.1, 0.2, 0.3, 0.7]) and not merged_row([0, 0.2, 0.5])
    # C3 on a synthetic click train with a 3.0 ms pulse interval, picks as click times
    rng = np.random.default_rng(1056)
    train = [0.01, 0.2, 0.4, 0.6, 0.8]
    y = rs.synth_train(96000, 3.0, train, rng)
    assert c3_class(y, 96000, train, [2.0, 3.03]) == "listener-like"
    assert c3_class(y, 96000, train, [3.07]) == "reliable" and c3_class(y, 96000, train, []) == "reliable"
    assert c3_class(y, 96000, train[:3], [3.0]) == "short"
    assert c3_class(rng.normal(0, 1e-3, 96000), 96000, train, [3.0]) != "listener-like"  # noise, no pulses
    # B rules on hand-made codas around a centre of 3.0 ms
    cs = [{"ipi": 3.07, "reliable": True}, {"ipi": 3.09, "reliable": False}, {"ipi": 3.2, "reliable": False}]
    assert [rs.role(c, 3.0, rs.PRIMARY[2]) for c in cs] == ["unknown"] * 3
    assert [b1(c, 3.0) for c in cs] == [True, True, False] and b2(cs[2], 3.0) and not never(cs[0], 3.0)
    print("self-tests passed")


def main():
    parser = argparse.ArgumentParser(
        description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("data_dir", type=Path)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--test", action="store_true")
    mode.add_argument("--c2", action="store_true")
    mode.add_argument("--c3", action="store_true")
    args = parser.parse_args()
    if args.test:
        return self_test()
    oc = rs.load_t465(args.data_dir / "t465")
    (run_c2 if args.c2 else run_c3 if args.c3 else run)(oc, args.data_dir)


if __name__ == "__main__":
    main()
