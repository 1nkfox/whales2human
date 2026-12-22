"""Usage: python3 -I experiments/vertical_line.py DATA_DIR [--procs N] [--figure]

Why do the delays on the 2018 vertical array not fit its published shape? Reads the 30 recordings of S06's deployment 1
in DATA_DIR/S06V (pinned by vertical.sha256): five channels at 288 kHz, channel 2 empty.

It prints (1) where the cable's sync pulse falls within each second on every channel; (2) the largest delays between
neighbouring hydrophones and the cable they need; (3) how well a straight line fits clicks matched on four channels, by
the length of its sections; (4) how many sources two delays alone keep apart, and how fast they click. Nothing here
compares when two whales click. Click tables are kept in DATA_DIR/S06V-clicks. --figure draws vertical-line.svg.
"""

import argparse
import hashlib
import multiprocessing
import wave
from itertools import pairwise
from pathlib import Path

import numpy as np
from scipy.ndimage import uniform_filter1d
from scipy.signal import butter, find_peaks, resample_poly, sosfiltfilt
from scipy.spatial import cKDTree

RATE, LOW = 288000, 48000  # Hz: the recordings, and what the clicks are matched at
USED = (2, 0, 3, 4)  # channels 3, 1, 4, 5, counted from 0; delays are relative to channel 3
BAND, STRONG, REACH = (2000, 20000), 20, 0.062  # Hz; peak over the local median; largest delay searched, s
SPEED, PUBLISHED = 1540.0, 20.0  # m/s in warm surface water; m between hydrophones, Jacobs et al. 2024, p. 3
KNOWN = (4 * 60 + 39.195667, 44.4722, -15.1944, 15.9306)  # the click of vertical-order.md: s, ms to channels 1, 4, 5
FILE, T, SNR, D1, R1, D4, R4, D5, R5 = range(9)  # columns: delay to channel 3 in ms and correlation


def read(path):
    with wave.open(str(path)) as w:
        assert (w.getframerate(), w.getnchannels(), w.getsampwidth()) == (RATE, 5, 2)
        return np.frombuffer(w.readframes(w.getnframes()), "<i2").reshape(-1, 5)


def pulse(x):
    """Sample of each whole second at which a channel jumps in most seconds, and how far it stands out."""
    out = []
    for c in range(5):
        jump = np.abs(np.diff(x[:, c].astype(np.float32), 2))
        n = len(jump) // RATE
        usual = np.median(jump[: n * RATE].reshape(n, RATE), 0)
        at = int(usual.argmax()) + 1
        out.append((at - RATE if at > RATE // 2 else at, usual.max() / usual.mean()) if usual.max() else (None, 0.0))
    return out


def clicks(x):
    """Clicks of channel 3 and the best match of each on the others: time, strength in dB, then delay and correlation."""
    low = np.stack([resample_poly(x[:, c].astype(np.float32), 1, RATE // LOW) for c in USED])
    y = sosfiltfilt(butter(4, BAND, "bandpass", fs=LOW, output="sos"), low, axis=1).astype(np.float32)
    power, block = uniform_filter1d(y[0] ** 2, 14), LOW // 2
    n = len(power) // block
    usual = np.median(power[: n * block].reshape(n, block), 1)
    loud = power / np.interp(np.arange(len(power)), (np.arange(n) + 0.5) * block, usual)
    wide, reach, out = int(0.0025 * LOW), int(REACH * LOW), []
    for p in find_peaks(loud, height=STRONG, distance=LOW // 100)[0]:
        a, b = p - wide // 3, p + wide
        if a < reach or b + reach > y.shape[1]:
            continue
        own, row = y[0, a:b], [p / LOW, 10 * np.log10(loud[p])]
        for other in y[1:]:
            near = other[a - reach : b + reach]
            size = np.convolve(near**2, np.ones(len(own)), "valid") * (own**2).sum()
            match = np.correlate(near, own, "valid") / np.sqrt(size + 1e-9)
            j = int(np.abs(match).argmax())
            row += [(j - reach) / LOW * 1000, match[j]]
        out.append(row)
    return np.array(out).reshape(-1, 8)


def one(job):
    """Pulse and clicks of one recording; the clicks from a table if it was made before."""
    path, number, digest, tables = job
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise SystemExit(f"SHA-256 mismatch for {path.name}")
    x, table = read(path), tables / f"{path.stem}.npy"
    if not table.exists():
        np.save(table, clicks(x))
    rows = np.load(table)
    rows[:, 0] += 60 * (number - 1)
    return pulse(x), np.column_stack([np.full(len(rows), number), rows])


def lengths(rows):
    print("== Delays between neighbouring hydrophones, clicks matched at 0.85 or better")
    print(f"  {PUBLISHED:.0f} m allow at most {1000 * PUBLISHED / SPEED:.1f} ms at {SPEED:.0f} m/s")
    edges, most = (0, 12, 13, 14, 15, 15.5, 16, 16.25, 16.5, 16.75, 17, 17.5, 18, 20), []
    print("  ms:        " + " ".join(f"{a:>5g}-{b:<5g}" for a, b in pairwise(edges)))
    for name, d, r in (("5 and 3", D5, R5), ("3 and 4", D4, R4)):
        size = np.abs(rows[np.abs(rows[:, r]) >= 0.85, d])
        n, _ = np.histogram(size, edges)
        print(f"  {name}:   " + " ".join(f"{k:^11d}" for k in n))
        most.append(np.percentile(size[(size >= 12) & (size < 18)], 99))
        print(
            f"    the edge (99% of those from 12 to 18 ms) at {most[-1]:.2f} ms needs {most[-1] * SPEED / 1000:.1f} m"
        )
    top = rows[(rows[:, D5] < -14) & (rows[:, D4] > 12) & (np.abs(rows[:, [R1, R4, R5]]).min(1) >= 0.75)]
    top = top[(top[:, D1] < -44) & (top[:, D1] > -52) & (top[:, D5] > -18) & (top[:, D4] < 18)]
    whole = np.median(top[:, D4] - top[:, D1])
    print(
        f"  {len(top)} sounds from the top end reach 1, 5, 3 and 4 in turn; from 1 to 4 they take {whole:.1f} ms (median), {whole * SPEED / 1000:.0f} m instead of {4 * PUBLISHED:.0f}"
    )
    return most


def straight(rows, section):
    """Misfit (ms, root mean square of three delays) of the best source around a straight line."""
    r, z = np.meshgrid(
        np.geomspace(5, 3000, 200), np.concatenate([-np.geomspace(1, 2500, 200)[::-1], np.linspace(0, 85, 60)])
    )
    far = [np.hypot(r, z - k * section) for k in (0, 3, -1, 1)]  # channels 3, 1, 4, 5 upwards from channel 3
    model = np.stack([1000 * (f - far[0]).ravel() / SPEED for f in far[1:]], 1)
    return cKDTree(model).query(rows[:, [D1, D4, D5]])[0] / 3**0.5


def shape(rows, most):
    good = rows[np.abs(rows[:, [R1, R4, R5]]).min(1) >= 0.75]
    good = good[(np.abs(good[:, [D4, D5]]).max(1) < 18) & (np.abs(good[:, D1]) < 55)]
    early = good[:, T] < 120
    print(f"== Straight? {len(good)} clicks matched on all four, {early.sum()} of them in the first 2 minutes")
    for section in (20, 25):
        miss = straight(good, section)
        print(
            f"  sections of {section} m: median misfit {np.median(miss[early]):.2f} ms in the first 2 minutes, {np.median(miss[~early]):.2f} later; within 0.5 ms {100 * (miss[early] < 0.5).mean():.0f}% and {100 * (miss[~early] < 0.5).mean():.0f}%"
        )
    pair = rows[np.abs(rows[:, [R4, R5]]).min(1) >= 0.75]
    along = pair[:, [D5, D4]] / np.array([most[0], -most[1]])  # cosine of the angle to either section, distant source
    fair = np.abs(along).max(1) < 0.9  # near the ends the angle is too uncertain
    turn = np.abs(np.degrees(np.arccos(along[fair, 0]) - np.arccos(along[fair, 1])))
    minute = pair[fair, T] / 60
    print("  least bend between the sections 5-3 and 3-4 that a distant source needs, degrees, 90th percentile:")
    blocks = [(m, turn[(minute >= m) & (minute < m + 2)]) for m in range(0, 20, 2)]
    print("    " + ", ".join(f"min {m}-{m + 2}: {np.percentile(x, 90):.0f}" for m, x in blocks if len(x) >= 20))


def sources(rows):
    """Chain clicks whose delays from channel 3 to 5 and to 4 both change slowly."""
    alive, done = [], []
    good = rows[(np.abs(rows[:, [R4, R5]]).min(1) >= 0.7) & (np.abs(rows[:, [D4, D5]]).max(1) < 18)]
    for row in good:
        best, score = None, 1.0
        for k in alive:
            wait = row[T] - k[0]
            miss = max(abs(row[D5] - k[1]), abs(row[D4] - k[2])) / (0.35 + 0.03 * wait)
            if wait <= 25 and miss < score:
                best, score = k, miss
        if best is None:
            alive.append([row[T], row[D5], row[D4], [row]])
        else:
            best[0], best[1], best[2] = row[T], *(0.6 * np.array(best[1:3]) + 0.4 * row[[D5, D4]])
            best[3].append(row)
        done += [k for k in alive if row[T] - k[0] > 25]
        alive = [k for k in alive if row[T] - k[0] <= 25]
    return [np.array(k[3]) for k in done + alive if len(k[3]) >= 25]


def crowd(rows):
    below = [s for s in sources(rows) if np.median(s[:, D5]) > -10]  # without the sounds from the top end
    print("== Sources told apart by the delays to 4 and 5 alone")
    counts = []
    for m in range(int(max(s[-1, T] for s in below) // 60) + 1):
        now = [s[(s[:, T] >= 60 * m) & (s[:, T] < 60 * m + 60)] for s in below]
        apart = []  # a chain that broke or split stays one source: only places 1 ms apart count
        for s in sorted((x for x in now if len(x) >= 5), key=len, reverse=True):
            place = np.median(s[:, [D5, D4]], 0)
            if all(np.abs(place - p).max() >= 1 for p in apart):
                apart.append(place)
        counts.append(len(apart))
    print("  at least 1 ms apart, with 5 or more clicks in the minute: " + " ".join(map(str, counts)))
    gaps = np.concatenate([np.diff(s[:, T]) for s in below])
    print(
        f"  between two clicks of a source: {100 * (gaps < 0.4).mean():.0f}% under 0.4 s, {100 * ((gaps > 0.8) & (gaps < 1.2)).mean():.0f}% 0.8 to 1.2 s, {100 * (gaps >= 1.2).mean():.0f}% longer (clicks missed or silence)"
    )


def figure(rows):
    """Both delays against time, with the largest that the published spacing allows."""
    wide, high, left, top = 960, 250, 62, 26
    good = rows[(np.abs(rows[:, [R4, R5]]).min(1) >= 0.75) & (np.abs(rows[:, [D4, D5]]).max(1) < 18)]
    good, end = good[good[:, T] < 1320], 22  # minutes; nobody is followed after that
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {wide} {2 * high + 108}" font-family="sans-serif" font-size="14">',
        f'<rect width="{wide}" height="{2 * high + 108}" fill="#fff"/>',
    ]
    for k, (name, d) in enumerate((("channel 5 after channel 3, ms", D5), ("channel 4 after channel 3, ms", D4))):
        y0 = top + k * (high + 34)
        x = left + good[:, T] / 60 / end * (wide - left - 14)
        y = y0 + (18 - good[:, d]) / 36 * high
        out.append(f'<text x="{left}" y="{y0 - 8}" fill="#222">{name}</text>')
        if not k:
            out.append(
                f'<text x="{wide - 14}" y="{y0 - 8}" text-anchor="end" fill="#c0392b">dashed: the most that 20 m allow</text>'
            )
        for v in (-15, 0, 15):
            at = y0 + (18 - v) / 36 * high
            out.append(f'<path d="M{left} {at:.1f}H{wide - 14}" stroke="#ddd"/>')
            out.append(f'<text x="{left - 8}" y="{at + 5:.1f}" text-anchor="end" fill="#555">{v}</text>')
        for v in (-1, 1):
            at = y0 + (18 - v * 1000 * PUBLISHED / SPEED) / 36 * high
            out.append(f'<path d="M{left} {at:.1f}H{wide - 14}" stroke="#c0392b" stroke-dasharray="6 5"/>')
        dots = "".join(f"M{a} {b}h2" for a, b in sorted({(round(a), round(b)) for a, b in zip(x, y, strict=True)}))
        out.append(f'<path d="{dots}" stroke="#1f5f8b" stroke-width="2" fill="none"/>')
    base = top + 2 * high + 34
    for m in range(0, end + 1, 5):
        x = left + m / end * (wide - left - 14)
        out.append(f'<text x="{x:.0f}" y="{base + 20}" text-anchor="middle" fill="#555">{m}</text>')
    out.append(
        f'<text x="{wide - 14}" y="{base + 40}" text-anchor="end" fill="#555">minutes from 18:57:42, 13 April 2018</text></svg>'
    )
    Path(__file__).with_name("vertical-line.svg").write_text("\n".join(out) + "\n")
    print(f"vertical-line.svg: {len(good)} clicks")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data", type=Path)
    ap.add_argument("--procs", type=int, default=1)
    ap.add_argument("--figure", action="store_true")
    args = ap.parse_args()
    tables = args.data / "S06V-clicks"
    tables.mkdir(exist_ok=True)
    pinned = [x.split() for x in Path(__file__).with_name("vertical.sha256").read_text().splitlines() if x]
    jobs = [(args.data / "S06V" / name, i + 1, digest, tables) for i, (digest, name) in enumerate(pinned)]
    with multiprocessing.get_context("spawn").Pool(args.procs) as pool:
        got = pool.map(one, jobs, chunksize=1)
    rows = np.concatenate([r for _, r in got])
    if args.figure:
        return figure(rows)
    print("== The cable's sync pulse: files in which it falls within a sample of the full second, and its height")
    for c in range(5):
        found = [p[c] for p, _ in got if p[c][0] is not None]
        on = [high for at, high in found if abs(at) <= 1]
        height = f", {min(on):.0f} to {max(on):.0f} times the usual jump" if on else " (an empty channel)"
        print(f"  channel {c + 1}: {len(on)} of {len(found)}{height}")
    print(f"== {len(rows)} clicks on channel 3 in {len(got)} files")
    same = rows[np.abs(rows[:, T] - KNOWN[0]).argmin(), [D1, D4, D5]]
    print(
        f"  the click of vertical-order.md, delays to 1, 4 and 5: {', '.join(f'{x:+.2f}' for x in same)} ms; published {', '.join(f'{x:+.2f}' for x in KNOWN[1:])}"
    )
    shape(rows, lengths(rows))
    crowd(rows)


if __name__ == "__main__":
    main()
