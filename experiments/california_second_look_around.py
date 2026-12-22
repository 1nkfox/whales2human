"""Usage: python3 -s -E experiments/california_second_look_around.py DATA_DIR AllDetections_wGPS.csv

What lies around the nine leads: the source of the table "What the surroundings show" in california-codas.md. Descriptive, read
after the marks, and it classifies nothing. Run california_second_look.py DATA_DIR S19A.csv first: this reads its item sounds,
its recordings, the finder's tables in DATA_DIR/held-out and NOAA's published detections (S285A). Prints for each lead
- the clicks within 45 s at its elevation (0.3 ms), with their level;
- the finder's other runs, within 3 s at another elevation and anywhere in the file at this one;
- NOAA's detections within 30 min on this buoy, and the nearest of species other than sperm, blue and fin whales;
- the energy of its clicks by band at the recorder's own rate, over the noise, beside other clicks of like level;
- whether its clicks have a surface copy: a companion at one lag (4 to 400 ms) and one other delay, against 400 random places.
The last check is repeated on the planted codas, where the copies are known. Needs numpy, scipy and the flac command.
"""

import csv
import re
import subprocess
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

import numpy as np

import california_second_look as sl

BANDS = [(2, 5), (5, 10), (10, 15), (15, 20), (20, 30), (30, 45), (45, 60), (60, 100)]  # kHz


def when(stem):
    m = re.search(r"(20\d{6})_(\d{6})$", stem) or re.search(r"\.(\d{6})(\d{6})$", stem)
    return datetime.strptime((m[1] + m[2])[-12:], "%y%m%d%H%M%S")


def copies(c, times, delay):
    """The largest number of clicks with a companion at one lag and one other delay, that lag (ms) and that delay."""
    best = (0, 0, 0)
    k = c[np.abs(c[:, 2] - delay) > 0.3]
    pairs = [(b[0] - v, b[2], i) for i, v in enumerate(times) for b in k[(k[:, 0] > v + 0.004) & (k[:, 0] < v + 0.4)]]
    for lag, d, _ in pairs:
        n = len({i for a, e, i in pairs if abs(a - lag) < 0.0025 and abs(e - d) < 0.12})
        if n > best[0]:
            best = (n, round(1000 * lag, 1), round(d, 2))
    return best


def spectrum(flac, times):
    """Energy by band in dB over the noise 3 to 7 ms before each click."""
    raw = flac.read_bytes()
    fs = int.from_bytes(raw[18:26], "big") >> 44
    flags = ["-d", "-c", "-s", "-F", "--force-raw-format", "--endian=little", "--sign=signed"]
    x = np.frombuffer(subprocess.run(["flac", *flags, str(flac)], capture_output=True, check=False).stdout, "<i2").reshape(-1, 2)[:, 0].astype(float)
    n = int(0.001 * fs)
    f, w = np.fft.rfftfreq(n, 1 / fs), np.hanning(n)
    out = []
    for some in times:
        s, b = [], []
        for q in (int(t * fs) for t in some):
            if q - 8 * n >= 0 and q + n <= len(x):
                s.append(np.abs(np.fft.rfft(x[q - n // 2 : q - n // 2 + n] * w)) ** 2)
                b += [np.abs(np.fft.rfft(x[q - k * n : q - k * n + n] * w)) ** 2 for k in range(3, 8)]
        r = np.mean(s, 0) / np.median(b, 0) * np.log(2)
        out.append(" ".join(f"{10 * np.log10(max(np.mean(r[(f >= a * 1e3) & (f < b * 1e3)]), 0.01)):.0f}" for a, b in BANDS))
    return out


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    data, rng = Path(sys.argv[1]), np.random.default_rng(3)
    with open(sys.argv[2], newline="") as f:
        noaa = [r for r in csv.DictReader(f) if r["DriftName"][:4] in ("PASC", "CCES")]
    items = [r for r in sl.rd(sl.ITEMS) if r["kind"] in ("lead", "real")]
    print("bands of the energy line, kHz:", *(f"{a}-{b}" for a, b in BANDS), end="\n\n")
    for it in sorted(items, key=lambda r: (r["kind"], int(r["lead"]), int(r["number"]))):
        z = np.load(data / "second-look" / f"item{int(it['number']):02d}.npz")
        c, t, d = z["c"], z["row"], float(z["delay"])
        if len(t) < 3:
            continue
        n, lag, other = copies(c, t, d)
        chance = []
        for _ in range(400):
            s = rng.uniform(0, float(z["seconds"]) - (t[-1] - t[0]) - 0.5) - t[0]
            if abs(s) > 1:
                chance.append(copies(c, t + s, d)[0])
        p = (1 + sum(v >= n for v in chance)) / (1 + len(chance))
        copy = f"copy of {n} of {len(t)} clicks after {lag} ms at {other} ms, p {p:.3f}"
        if it["kind"] == "real":
            print(f"planted coda, item {it['number']}, {float(it['level_db']):.0f} dB, {'copy planted after ' + it['copy_after_ms'] + ' ms' if it['copy_after_ms'] else 'no copy planted'}: {copy}")
            continue
        print(f"clip {it['lead']}, {it['file']} at {float(it['start_s']):.2f} s, delay {d:.2f} ms")
        same = c[(np.abs(c[:, 2] - d) <= 0.3) & (np.abs(c[:, 0] - t[0]) < 45)]
        print("  clicks at this elevation, s from the first (dB):", " ".join(f"{a - t[0]:+.2f}({b:.0f})" for a, b in same[:, :2]))
        with np.load(data / "held-out" / f"{it['file']}.npz") as h:
            runs = list(zip(h["codas"], h["gaps"], strict=True))
        a, b = float(it["start_s"]), float(it["end_s"])
        for name, some in (
            ("within 3 s at another elevation", [r for r in runs if r[0][0] < b + 3 and r[0][1] > a - 3 and abs(r[0][3] - d) > 0.5]),
            ("in the file at this elevation", [r for r in runs if abs(r[0][3] - d) <= 0.3 and abs(r[0][0] - a) > 0.1]),
        ):
            print(f"  finder runs {name}:", "; ".join(f"{q[0] - a:+.2f} s, {q[3]:.2f} ms, gaps {g}" for q, g in some) or "none")
        drift, number = it["file"].split("-")[2].split("_")
        at, near, nearest = when(it["file"]), Counter(), {}
        for r in noaa:
            if r["DriftName"] == f"{drift.upper()}_{int(number):03d}":
                gap = (datetime.fromisoformat(r["UTC"][:19]) - at).total_seconds() / 60
                spans = r["end"] not in ("", "NA") and gap <= 0 and datetime.fromisoformat(r["end"][:19]) >= at
                if -30 <= gap <= 32 or spans:
                    near[r["species"]] += 1
                if r["species"] not in ("Pm", "Bp", "Bm") and abs(gap) < 360:
                    nearest.setdefault(r["species"], []).append(gap)
        print("  NOAA within 30 min or spanning the file:", dict(near))
        sides = {s: [f"{x:+.0f}" for x in (max((g for g in v if g <= 0), default=None), min((g for g in v if g > 0), default=None)) if x is not None] for s, v in nearest.items()}
        print("  NOAA, other species, nearest start before and after within 6 h, min:", sides or "none")
        level = float(it["level_found_db"])
        like = c[(np.abs(c[:, 1] - level) < 4) & (np.abs(c[:, 2] - d) > 0.3), 0][:400]
        flac = next(q for q in (data / "second-look").glob("*.flac") if it["file"].endswith(q.stem))
        print("  energy by band, dB: lead {} | others {}".format(*spectrum(flac, (t, like))))
        print(f"  {copy}\n")


if __name__ == "__main__":
    main()
