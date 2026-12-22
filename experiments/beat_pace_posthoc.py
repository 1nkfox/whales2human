"""Usage: python3 -I experiments/beat_pace_posthoc.py DATA_DIR [--control | --mix | --figure] [--moves N] [--procs N]

What stands behind the readings of beat_pace.py, which it imports unchanged.

--control is the control that beat-pace-plan.md asks for. Every recording was added to itself 13, 17, 21 and 25 minutes
later and sent through the unchanged detector. Whales of the two halves never heard each other, so any coupling between
them is made by the method. Needs DATA_DIR/S08K/mix/DATE-MINUTES.npy, which --mix makes from the audio of beat_clicks.py.
By default (post hoc): the statistics with stricter rules, echoes that the scorer's rule may have missed, and how widely
the beat's excess is spread over the pair-minutes. --figure draws beat-pace-tracks.svg.
"""

import argparse
import hashlib
import multiprocessing
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import beat_pace as bp

LATER = (13, 17, 21, 25)  # minutes; far enough apart that no move of 2 to 10 minutes brings a whale back to itself
EACH = (0.001, 0.1)  # s and ms within which a click of a mixture is a known one
MATCH, ALIEN = 0.7, 0.1  # least share of a track's clicks from one half, and largest from the other


# ---------------------------------------------------------------- control


def mixed(job):
    """Clicks of one minute added to a later one."""
    import beat_clicks as bc

    data, date, start, one, two = job
    ac = bc.detector(data)
    x, y = ac.audio(data, *one), ac.audio(data, *two)
    n = min(x.shape[1], y.shape[1])
    c, _ = ac.clicks(x[:, :n] + y[:, :n], bc.WIRING[date])
    t = c[:, 0] - ac.MARGIN
    keep = (t >= 0) & (t < ac.MINUTE) & (c[:, 3] < ac.HIGH)
    return np.column_stack([np.rint((start + t[keep]) * 1e5), np.rint(c[keep, 2] * 1e4)]).astype("<i4")


def mix(data, procs):
    import beat_clicks as bc

    ac = bc.detector(data)
    (data / "S08K" / "mix").mkdir(exist_ok=True)
    with multiprocessing.get_context("fork").Pool(procs) as pool:
        for date in bp.HELD_OUT:
            stems = [stem for stem, *_ in bc.manifest()[date]]
            for later in LATER:
                jobs = []
                for part in ac.segments(stems):
                    near = ac.neighbours(part)
                    starts = [(ac.when(x[0]) - ac.when(stems[0])).total_seconds() for x in near]
                    jobs += [(data, date, s, x, y) for s, x, y in zip(starts, near, near[later:], strict=False)]
                clicks = np.concatenate(pool.map(mixed, jobs, chunksize=2))
                path = data / "S08K" / "mix" / f"{date}-{later}.npy"
                np.save(path, clicks[np.argsort(clicks[:, 0], kind="stable")])
                print(f"{hashlib.sha256(path.read_bytes()).hexdigest()}  mix/{path.name}", flush=True)


def known(time, delay, t0, d0):
    """Which clicks are also in a table, within EACH?"""
    lo, hi = np.searchsorted(t0, time - EACH[0]), np.searchsorted(t0, time + EACH[0])
    out = np.zeros(len(time), bool)
    for k in range(int((hi - lo).max())):
        i = np.minimum(lo + k, len(t0) - 1)
        out |= (lo + k < hi) & (np.abs(d0[i] - delay) < EACH[1])
    return out


def halves(data, date, later):
    """Tracks of a mixture, each with the half it comes from (0 if unclear)."""
    path = data / "S08K" / "mix" / f"{date}-{later}.npy"
    pinned = dict(x.split()[::-1] for x in Path(__file__).with_name("beat-pace-mix.sha256").read_text().splitlines())
    if hashlib.sha256(path.read_bytes()).hexdigest() != pinned[f"mix/{path.name}"]:
        raise SystemExit(f"SHA-256 mismatch for {path.name}")
    time, delay = (np.load(path) / (1e5, 1e4)).T
    t0, d0 = (np.load(data / "S08K" / f"{date}.npy") / (1e5, 1e4)).T
    one, two = known(time, delay, t0, d0), known(time, delay, t0 - 60 * later, d0)
    out = []
    for n, i in enumerate(bp.follow(time, delay)):
        a, b = (one[i] & ~two[i]).mean(), (two[i] & ~one[i]).mean()
        x = bp.Train(n, time[i], delay[i])
        x.half = 1 if a >= MATCH and b <= ALIEN else 2 if b >= MATCH and a <= ALIEN else 0
        if x.windows or x.pace:
            out.append(x)
    return out


def across(trains, move, every=bp.pairs):
    """Only pairs of whales from different halves."""
    return ((A, B) for A, B in every(trains, move) if A.half and B.half and A.half != B.half)


def control(data, procs):
    encounters = []
    for date in bp.HELD_OUT:
        for later in LATER:
            trains = halves(data, date, later)
            n = np.bincount([x.half for x in trains], minlength=3)
            print(
                f"  {date} plus itself {later} min later: {n[1]} and {n[2]} tracks from the two halves, {n[0]} unclear"
            )
            encounters.append((trains, bp.memory(trains)))
    bp.pairs = across
    print("== Whales of different halves at the same time in the mixture, against moves of 2 to 10 minutes")
    show(encounters, procs)


# ---------------------------------------------------------------- post hoc


def show(encounters, procs):
    bp._JOB["encounters"] = encounters
    base = bp.null(procs)[:, 0]
    skip = [{(A.name, B.name) for A, B in bp.pairs(t, 0) if bp.copy(A, B)} for t, _ in encounters]
    rows, seen = bp.measure(encounters, [0] * len(encounters), skip=skip)
    print(f"  {len(rows[0][0])} pair-minutes, {len(rows[0][1])} pace rows")
    for j, name in enumerate(bp.NAMES[: bp.DECIDE]):
        y, x = base[:, j], seen[0, j]
        worse = np.abs(y - y.mean()) >= abs(x - y.mean()) if bp.TWO_SIDED[j] else y >= x
        p = (1 + worse.sum()) / (1 + len(y))
        print(
            f"  {name}: {x:+.4f}; {y.mean():+.4f} ({y.std():.4f}); z {(x - y.mean()) / y.std():+.2f}, p {p:.4f}",
            flush=True,
        )


def common_lag(A, B, window, move, wide=0.003, reach=15.0):
    """The largest share of B's clicks in a window that have a click of A at one common lag."""
    lo = window * bp.WINDOW * bp.BIN
    b = B.t[(B.t >= lo) & (B.t < lo + bp.WINDOW * bp.BIN)] - move * bp.BIN
    near = [A.t[slice(*np.searchsorted(A.t, (x - reach, x + reach)))] - x for x in b]
    lag = np.sort(np.concatenate(near))
    return (np.searchsorted(lag, lag + wide, "right") - np.arange(len(lag))).max(initial=0) / len(b)


def terms(encounters, moves):
    """Per pair-minute: score, expectation, information, and the share of clicks at one lag."""
    out = []
    for (trains, mem), move in zip(encounters, moves, strict=True):
        for A, B in bp.pairs(trains, move):
            out += [(*q[:3], common_lag(A, B, int(q[6]), move)) for q in bp.beat_terms(A, B, mem, move)]
    return np.array(out)


def rank_z(x, y):
    """Rank test of two samples, as if independent."""
    both = np.concatenate([x, y])
    rank = np.empty(len(both))
    rank[np.argsort(both)] = np.arange(1, len(both) + 1)
    n, m = len(x), len(y)
    return (rank[:n].sum() - n * (n + m + 1) / 2) / (n * m * (n + m + 1) / 12) ** 0.5


def post_hoc(data, procs):
    encounters = []
    for date in bp.HELD_OUT:
        trains = bp.load(data, date)
        encounters.append((trains, bp.memory(trains)))
    for name, value, words in (
        ("COINCIDE", 0.03, "30 ms instead of 15 ms around coinciding clicks"),
        ("APART", 1.0, "whales at least 1 ms apart instead of 0.5"),
    ):
        usual = getattr(bp, name)
        setattr(bp, name, value)
        print(f"== {words}")
        show(encounters, procs)
        setattr(bp, name, usual)
    bp._JOB["encounters"] = encounters
    rng = np.random.default_rng(1)
    real, moved = terms(encounters, [0] * 3), np.concatenate([terms(encounters, bp.draw(rng)) for _ in range(6)])
    print("== Echoes: share of B's clicks with a click of A at one common lag, 3 ms wide, up to 15 s either way")
    print(
        f"  median, 99th percentile and largest: real {np.percentile(real[:, 3], (50, 99, 100)).round(3)}, moved {np.percentile(moved[:, 3], (50, 99, 100)).round(3)}"
    )
    kept = real[real[:, 3] < 0.2]
    print(
        f"  without the {len(real) - len(kept)} pair-minutes at 0.2 or more: beat {bp.amplitude2(kept):+.2f} instead of {bp.amplitude2(real):+.2f}"
    )
    print("== How the beat's excess is spread")
    order = np.argsort(-real[:, 2])
    held = np.cumsum(real[order, 2]) / real[:, 2].sum()
    print(
        f"  the most informative 1%, 5% and 20% of {len(real)} pair-minutes hold {', '.join(f'{100 * held[int(q * len(real)) - 1]:.0f}%' for q in (0.01, 0.05, 0.2))} of the information"
    )
    print(
        f"  score over expectation, median: real {np.median(real[:, 0] / real[:, 1]):.2f}, moved {np.median(moved[:, 0] / moved[:, 1]):.2f}; rank test z {rank_z(real[:, 0] / real[:, 1], moved[:, 0] / moved[:, 1]):+.2f}"
    )


def figure(data):
    """The tracks of half an hour on 16 July 2017 with a regular rhythm: direction against time, one line per track."""
    first, last, axis, colours = (
        45,
        73,
        38.05 / 1.538,
        ("#1f77b4", "#d62728", "#2ca02c", "#9467bd", "#ff7f0e", "#17becf"),
    )
    time, delay = (np.load(data / "S08K" / "2017-07-16.npy") / (1e5, 1e4)).T
    angle = np.degrees(np.arccos(np.clip(delay / axis, -1, 1)))
    lines, n = [], 0
    for i in bp.follow(time, delay):
        if bp.Train(0, time[i], delay[i]).windows and time[i[0]] < last * 60 and time[i[-1]] > first * 60:
            t, a = time[i], angle[i]
            step = (t // 2).astype(int)
            points = [(t[step == s].mean() / 60, np.median(a[step == s])) for s in np.unique(step)]
            points = [p for p in points if first <= p[0] <= last]
            for part in np.split(np.array(points), np.flatnonzero(np.diff([p[0] for p in points]) > 0.2) + 1):
                xy = " ".join(f"{60 + 28.5 * (x - first):.1f},{20 + 3.3 * (y - 55):.1f}" for x, y in part)
                lines.append(f'<polyline points="{xy}" stroke="{colours[n % len(colours)]}"/>')
            n += 1
    text = [f'<text x="{60 + 28.5 * m}" y="402" text-anchor="middle">{m + first}</text>' for m in range(0, 29, 5)]
    text += [f'<text x="52" y="{24 + 3.3 * (d - 55):.0f}" text-anchor="end">{d}°</text>' for d in range(60, 151, 30)]
    text += ['<text x="460" y="424" text-anchor="middle">minutes since 03:30 UTC, 16 July 2017</text>']
    text += [
        '<text x="14" y="200" text-anchor="middle" transform="rotate(-90 14 200)">direction from the array\'s axis</text>'
    ]
    grid = [
        f'<line x1="60" x2="860" y1="{20 + 3.3 * (d - 55):.0f}" y2="{20 + 3.3 * (d - 55):.0f}"/>'
        for d in range(60, 151, 30)
    ]
    Path(__file__).with_name("beat-pace-tracks.svg").write_text(
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 432" font-family="sans-serif" font-size="13" fill="#777">\n'
        f'<g stroke="#999" stroke-width="0.4">{"".join(grid)}</g>\n'
        '<g fill="none" stroke-width="1.6" stroke-linejoin="round">\n'
        + "\n".join(lines)
        + "\n</g>\n"
        + "".join(text)
        + "\n</svg>\n"
    )
    print(f"beat-pace-tracks.svg: {n} tracks, minutes {first} to {last} of 16 July 2017")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data", type=Path)
    ap.add_argument("--control", action="store_true")
    ap.add_argument("--mix", action="store_true")
    ap.add_argument("--moves", type=int, default=999)
    ap.add_argument("--procs", type=int, default=1)
    ap.add_argument("--figure", action="store_true")
    args = ap.parse_args()
    bp.SHIFTS = args.moves
    if args.figure:
        figure(args.data)
    elif args.mix:
        mix(args.data, args.procs)
    elif args.control:
        control(args.data, args.procs)
    else:
        post_hoc(args.data, args.procs)


if __name__ == "__main__":
    main()
