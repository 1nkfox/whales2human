"""Usage: python3 -s -E experiments/monterey_accuracy.py DATA_DIR STEP

Is the public Monterey sperm whale click table (S470O) right? A stratified sample of half-minutes from 2015 to 2018 is
heard again on MBARI's public sound (S470M). DATA_DIR/clicks_soldeg.csv is the pinned table. Steps, in this order:

reserve  writes monterey-accuracy-reserved.csv, the visits of 2019-2022 kept for later plans, from dates alone
draw     draws the half-minutes by seed (add --pilot for the few used to set up the method)
fetch    streams their sound, finds clicks, keeps small numbered clips in DATA_DIR/clips (--procs N)
sheets   shuffles the marks to be judged, writes them to monterey-accuracy-key.csv and draws them under numbers alone
train    draws 24 pilot marks with their answers, planted clicks and empty moments only, to show a new judge first
pulses   added after the judging failed: what our finder and the table share without any judge, with a shifted control;
         needs the clips and DATA_DIR/raw, the authors' daily detections (see monterey_table_rule.py)
score    joins monterey-accuracy-marks.csv (number, one column per judge: click, unsure or no) to the key; no sound needed

Times after 2018 are cut to their date when the table is read. Needs numpy, scipy and matplotlib.
"""

import argparse
import csv
import datetime as dt
import multiprocessing
import re
import time
import urllib.request
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy.ndimage import uniform_filter1d
from scipy.signal import butter, find_peaks, resample_poly, sosfiltfilt, spectrogram

SEED = 470
HERE = Path(__file__).resolve().parent
LAST = dt.date(2018, 12, 10)  # the visit from 17 December 2018 runs on into January 2019 and is reserved whole
TOGETHER, BOUNDARY = 2, 6  # days: dates this close are one visit; the same across the turn of 2018
SPAN, MARGIN = 30, 6.0  # s
CLASSES = ("no visit", "silent", "1-9", "10-19", "20+")
PER = 3  # half-minutes per year, quarter of the day and class
FS = 50000  # Hz, after decimation from 256 kHz
BAND, LEVEL = (1400, 4000), 12.0  # Hz, the band of the table; dB of 0.5 ms of sound over the local noise
MERGE, SAME = 0.025, 0.030  # s: repeats of a click; a listed and an own click are one
START = 0.0047  # s from a listed time (the start of a box) to the peak of the click, median of the pilot
PLANTS, PLANT_DB = 40, (8.0, 22.0)
BLANKS = 50
AROUND, NEAR, SHEET = 4.0, 0.06, 12  # s on each side in the two pictures of a mark, marks per sheet
MATCHED = 0.3  # least correlation between the two recordings of a half-minute; all but one have 0.6 or more
STEPS = (12, 15, 18)  # dB, edges of the loudness groups
LOW = "https://pacific-sound-16khz.s3.amazonaws.com/"
HIGH = "https://pacific-sound-256khz-{}.s3.us-west-2.amazonaws.com/"


def get(url, first=None, last=None, tries=6):
    ask = urllib.request.Request(url, headers={} if first is None else {"Range": f"bytes={first}-{last}"})
    for k in range(tries):
        try:
            with urllib.request.urlopen(ask, timeout=60) as f:
                return f.read()
        except OSError:
            if k == tries - 1:
                raise
            time.sleep(2**k)


def table(data):
    """Every date in the table, and {date: seconds of the day} up to 2018 only."""
    days, clicks = set(), defaultdict(list)
    with (data / "clicks_soldeg.csv").open() as f:
        next(f)
        for line in f:
            stamp = line.split(",")[3].strip('"')
            day = dt.date.fromisoformat(stamp[:10])
            days.add(day)
            if day <= LAST:
                h, m, s = (stamp[11:] or "0:0:0").split(":")
                clicks[day].append(int(h) * 3600 + int(m) * 60 + float(s))
    return sorted(days), {d: np.sort(t) for d, t in clicks.items()}


def visits(days, gap=TOGETHER):
    out = [[days[0]]]
    for a, b in zip(days, days[1:]):
        out[-1].append(b) if (b - a).days <= gap else out.append([b])
    return out


def reserve(data):
    """Visits of 2019-2022, and the one that crosses the turn of the year, from the dates alone."""
    days = table(data)[0]
    kept = [d for d in days if d > LAST]
    if min(kept) != dt.date(2018, 12, 17) or any(
        v[0] <= LAST and v[-1].year > 2018 for v in visits(days, BOUNDARY)
    ):
        raise SystemExit("the boundary visit is not where the plan says")
    rows = visits(kept)
    with (HERE / "monterey-accuracy-reserved.csv").open("w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(["first", "last", "dates"])
        out.writerows([v[0], v[-1], " ".join(map(str, v))] for v in rows)
    print(len(rows), "visits,", len(kept), "dates reserved;", len(visits([d for d in days if d <= LAST])), "visits left")


def draw(data, pilot):
    """Half-minutes by year, quarter of the day and listed clicks, one per visit in a cell. Pilot visits are left out."""
    days, clicks = table(data)
    rng = np.random.default_rng(SEED)
    unit = {d: str(v[0]) for v in visits([d for d in days if d <= LAST]) for d in v}
    names = sorted(set(unit.values()))
    trial = set(rng.choice(names, 8, replace=False))
    every = [dt.date(2015, 8, 1) + dt.timedelta(i) for i in range((LAST - dt.date(2015, 8, 1)).days + 1)]
    cells = defaultdict(list)
    for d in every:
        u = unit.get(d, f"away {d:%Y-%m}")
        n = np.histogram(clicks.get(d, []), np.arange(0, 86401, SPAN))[0]
        kind = np.digitize(n, [1, 10, 20]) + 1 if d in unit else np.zeros(len(n), int)
        for i in range(1, len(n) - 1):
            cells[d.year, i * SPAN // 21600, kind[i]].append((u, d, i * SPAN, int(n[i])))
    rows = []
    for (year, block, kind), some in sorted(cells.items()):
        some = [q for q in some if (q[0] in trial) == pilot or kind == 0]
        used = set()
        want = 1 if pilot else PER * 3  # spares follow, for half-minutes without sound
        for k in rng.permutation(len(some)):
            u, d, s, n = some[k]
            if u not in used and len(used) < want:
                used.add(u)
                rows.append([len(rows), u, d, s, year, block, CLASSES[kind], n, len(some), len(used)])
    with (data / f"draw{'-pilot' * pilot}.csv").open("w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow("id visit date second year block kind listed cell order".split())
        out.writerows(rows)
    print(len(rows), "half-minutes drawn,", len({r[1] for r in rows}), "visits or empty months")


def pcm(url, start, seconds):
    """Samples of a public WAV file from start (s) on, and its rate. 24 or 16 bit, one channel."""
    head, k, form = get(url, 0, 4095), 12, b""
    while head[k : k + 4] != b"data":  # chunk by chunk: the word "data" also stands in the files' own description
        size = int.from_bytes(head[k + 4 : k + 8], "little")
        if head[k : k + 4] == b"fmt ":
            form = head[k + 8 : k + 8 + size]
        k += 8 + size + size % 2
    first, channels = k + 8, int.from_bytes(form[2:4], "little")
    rate, width = int.from_bytes(form[4:8], "little"), int.from_bytes(form[14:16], "little") // 8
    if channels != 1 or width not in (2, 3):
        raise ValueError(f"{channels} channels of {width} bytes in {url}")
    a = first + int(start * rate) * width
    raw = np.frombuffer(get(url, a, a + int(seconds * rate) * width - 1), "u1").reshape(-1, width)
    x = raw[:, -1].astype("i1").astype(np.int32) << 8 * (width - 1)
    for i in range(width - 1):
        x |= raw[:, i].astype(np.int32) << 8 * i
    return x.astype(np.float32), rate


def names(day):
    """[(start, address)] of the 256 kHz files of a day and the evening before."""
    out = []
    for d in (day - dt.timedelta(1), day):
        base, mark = HIGH.format(d.year), ""
        while True:
            page = get(f"{base}?list-type=2&prefix={d:%m}/MARS_{d:%Y%m%d}_&start-after={mark}").decode()
            keys = re.findall(r"<Key>([^<]+\.wav)</Key>", page)
            out += [(dt.datetime.strptime(k[-19:-4], "%Y%m%d_%H%M%S"), base + k) for k in keys]
            if "<IsTruncated>true" not in page or not keys:
                break
            mark = keys[-1]
    return sorted(out)


def loudness(x):
    """dB of 0.5 ms of sound over the local noise, in the band of the table."""
    y = sosfiltfilt(butter(4, BAND, "bandpass", fs=FS, output="sos"), x).astype(np.float32)
    e, half = uniform_filter1d(y**2, 25), FS // 2
    n = len(e) // half
    noise = np.maximum(np.median(e[: n * half].reshape(n, half), axis=1), 1e-9)
    return 10 * np.log10(np.maximum(e, 1e-9) / np.interp(np.arange(len(e)), (np.arange(n) + 0.5) * half, noise))


def finder(x):
    """Our clicks: seconds and dB. The loudest within MERGE stays."""
    db = loudness(x)
    peaks, _ = find_peaks(db, height=LEVEL, distance=int(MERGE * FS))
    return np.column_stack([peaks / FS, db[peaks]])


def shift(a, b):
    """Seconds by which the time of b runs ahead of a (both 16 kHz), and the correlation there."""
    f = butter(4, (1000, 6000), "bandpass", fs=16000, output="sos")
    a, b = (sosfiltfilt(f, q - q.mean()) for q in (a, b))
    n = len(a) + len(b)
    r = np.fft.irfft(np.fft.rfft(b, n) * np.conj(np.fft.rfft(a, n)), n)
    k = int(np.abs(r).argmax())
    return (k - n * (k > n // 2)) / 16000, float(np.abs(r[k]) / np.sqrt((a @ a) * (b @ b)))


def fetch_one(job):
    data, row = job
    out = data / "clips" / f"{row['id']}{row['set']}.npz"
    if out.exists():
        return out.stem, "there"
    day, start = dt.date.fromisoformat(row["date"]), int(row["second"]) - MARGIN
    long = SPAN + 2 * MARGIN
    try:
        low, rate = pcm(f"{LOW}{day:%Y/%m}/MARS-{day:%Y%m%d}T000000Z-16kHz.wav", start, long)
        at = dt.datetime.combine(day, dt.time()) + dt.timedelta(seconds=start)
        held = [q for q in names(day) if q[0] <= at]
        if not held:
            return out.stem, "no 256 kHz file"
        begun, url = held[-1]
        into = (at - begun).total_seconds()
        x, fast = pcm(url, into, long)
    except (OSError, ValueError) as e:
        return out.stem, f"failed {e}"
    if rate != 16000 or fast != 256000 or len(x) < long * fast or len(low) < long * rate:
        return out.stem, "file ends"
    if np.mean(low == low[0]) > 0.01 or low.std() == 0:
        return out.stem, "no sound"
    ahead, fit = shift(low, resample_poly(x, 1, 16))
    x = resample_poly(x, 25, 128).astype(np.float32)
    part = out.with_suffix(".part")
    with part.open("wb") as f:
        np.savez(f, x=x, shift=ahead, fit=fit, clicks=finder(x), start=start, url=url)
    part.rename(out)
    return out.stem, f"shift {ahead:.4f} fit {fit:.2f}"


def fetch(data, pilot, procs):
    (data / "clips").mkdir(exist_ok=True)
    rows = list(csv.DictReader((data / f"draw{'-pilot' * pilot}.csv").open()))
    for r in rows:
        r["set"] = "p" * pilot
    with multiprocessing.Pool(procs) as pool:
        for name, note in pool.imap_unordered(fetch_one, [(data, r) for r in rows if int(r["order"]) <= PER + 1 + (r["kind"] == CLASSES[0])]):
            print(name, note, flush=True)


def template(data):
    """Waveforms of the loudest pilot clicks, one per half-minute, to plant."""
    found = []
    for path in sorted((data / "clips").glob("*p.npz")):
        with np.load(path) as z:
            c = z["clicks"]
            c = c[(c[:, 0] > 1) & (c[:, 0] < 40)]
            if len(c) and c[:, 1].max() > 18:
                p = int(c[c[:, 1].argmax(), 0] * FS)
                w = sosfiltfilt(butter(4, 800, "highpass", fs=FS, output="sos"), z["x"])[p - 150 : p + 600]
                found.append(w * np.hanning(750) ** 0.1)
    return found


def plant(x, wave, rng):
    """A train of one pilot click, 0.45-1.9 s apart with 5% jitter, at a drawn loudness. Returns sound, a time, the dB."""
    x, pace = x.copy(), np.exp(rng.uniform(np.log(0.45), np.log(1.9)))
    want, t = rng.uniform(*PLANT_DB), [rng.uniform(1, 2)]
    while t[-1] < 40:
        t.append(t[-1] + pace * rng.normal(1, 0.05))
    alone = np.zeros(len(x), np.float32)
    at = (np.array(t[:-1]) * FS).astype(int)
    for p in at:
        alone[p - 150 : p + 600] += wave
    band = butter(4, BAND, "bandpass", fs=FS, output="sos")
    peak = uniform_filter1d(sosfiltfilt(band, alone) ** 2, 25).max()
    noise = np.median(uniform_filter1d(sosfiltfilt(band, x) ** 2, 25))
    x += alone * np.sqrt(10 ** (want / 10) * noise / peak)
    inside = at[(at > MARGIN * FS) & (at < (MARGIN + SPAN) * FS)]
    return x, rng.choice(inside) / FS, want


def picture(axes, x, db, t):
    """Left: 8 s around the mark, sound up to 12 kHz and above it the loudness trace, 0 to 20 dB. Right: 120 ms."""
    for ax, half, n, top in ((axes[0], AROUND, 256, 12), (axes[1], NEAR, 200, 8)):
        a = int((t - half) * FS)
        b = a + round(2 * half * FS)
        f, s, p = spectrogram(x[a:b], FS, nperseg=n, noverlap=n // 2 if half > 1 else n - 10, nfft=512)
        p = 10 * np.log10(p + 1e-9)
        p -= np.median(p, 1, keepdims=True)
        if half > 1:  # the loudest of neighbouring columns, or short clicks vanish between pixels
            k = p.shape[1] // 520
            p, s = p[:, : 520 * k].reshape(len(f), 520, k).max(2), s[: 520 * k].reshape(520, k).mean(1)
            line = db[a:b].reshape(800, -1).max(1)
            ax.plot((np.arange(800) + 0.5) / 100 - half, 12.3 + np.clip(line, 0, 20) * 0.3, color="black", lw=0.8)
            ax.axhline(12.3 + LEVEL * 0.3, color="grey", lw=0.4)
        f, p = f[f <= 1000 * top], p[f <= 1000 * top]
        ax.pcolormesh(s - half, f / 1000, p, vmin=5 if half > 1 else 0, vmax=22, cmap="magma", rasterized=True)
        high = 18.5 if half > 1 else top
        ax.set_ylim(0.3, high)
        ax.set_xlim(-half, half)
        ax.plot([0], [0.3], "^", color="red", ms=9, clip_on=False)
        ax.plot([0], [high], "v", color="red", ms=9, clip_on=False)
        ax.tick_params(labelsize=6)


def collect(data, pilot):
    """The marks to judge: number, kind, clip, time in the clip, dB, and what the table and our finder have there."""
    rng = np.random.default_rng(SEED + 1)
    clicks = table(data)[1]
    items, windows, held, spare = [], [], defaultdict(int), []
    for r in csv.DictReader((data / f"draw{'-pilot' * pilot}.csv").open()):
        path = data / "clips" / f"{r['id']}{'p' * pilot}.npz"
        cell = (r["year"], r["block"], r["kind"])
        if not path.exists():
            continue
        if held[cell] >= (1 if pilot else PER):
            spare += [path] * (r["kind"] == CLASSES[0])
            continue
        held[cell] += 1
        with np.load(path) as z:
            db, ahead, start, own = loudness(z["x"]), float(z["shift"]), float(z["start"]), z["clicks"]
            fit = float(z["fit"])
        t = clicks.get(dt.date.fromisoformat(r["date"]), np.array([]))
        t = t[(t >= int(r["second"])) & (t < int(r["second"]) + SPAN)] - start + ahead + START
        own = own[(own[:, 0] >= MARGIN + ahead) & (own[:, 0] < MARGIN + SPAN + ahead)]
        own = own[(own[:, 0] > AROUND) & (own[:, 0] < len(db) / FS - AROUND)]
        t = t[(t > AROUND) & (t < len(db) / FS - AROUND)]
        gap = np.abs(own[:, 0][:, None] - t[None]) if len(t) else np.full((len(own), 1), 9.0)
        extra = own[gap.min(1) > SAME]
        both = [own[k, 0] - u for u in t if len(own) and abs(own[(k := np.abs(own[:, 0] - u).argmin()), 0] - u) <= SAME]
        near = lambda u: float(db[int((u - 0.015) * FS) : int((u + 0.015) * FS)].max())
        windows.append([*r.values(), len(t), len(own), len(extra), len(both), f"{ahead:.4f}", f"{fit:.2f}"])
        windows[-1] += [" ".join(f"{1000 * v:.1f}" for v in both)]
        for kind, some in (("listed", t), ("own", extra[:, 0])):
            if len(some):
                u = float(rng.choice(some))
                items.append([kind, path.stem, u, near(u)])
        if rng.random() < BLANKS / 240:
            for u in rng.uniform(MARGIN + 1, MARGIN + SPAN - 1, 50):
                if all(np.abs(q - u).min(initial=9) > 0.1 for q in (own[:, 0], t)):
                    items.append(["blank", path.stem, float(u), near(u)])
                    break
    for k, path in enumerate((spare * 3)[: 6 if pilot else PLANTS]):
        items.append(["planted", path.stem, k, 0.0])
    return [items[i] for i in rng.permutation(len(items))], windows


def sheets(data, pilot):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    items, windows = collect(data, pilot)
    waves, rng = template(data), np.random.default_rng(SEED + 2)
    out = data / f"sheets{'-pilot' * pilot}"
    out.mkdir(exist_ok=True)
    for s in range(0, len(items), SHEET):
        fig, axes = plt.subplots(SHEET, 2, figsize=(17, 1.75 * SHEET), gridspec_kw={"width_ratios": [4, 1]})
        for k, item in enumerate(items[s : s + SHEET]):
            with np.load(data / "clips" / f"{item[1]}.npz") as z:
                x = z["x"]
            if item[0] == "planted":
                x, item[2], item[3] = plant(x, waves[item[2] % len(waves)], rng)
            picture(axes[k], x, loudness(x), item[2])
            axes[k, 0].set_ylabel(s + k + 1, fontsize=15, rotation=0, labelpad=18)
        for ax in axes[len(items[s : s + SHEET]) :].flat:
            ax.axis("off")
        fig.tight_layout(h_pad=0.4)
        fig.savefig(out / f"sheet{s // SHEET + 1:02d}.png", dpi=62)
        plt.close(fig)
    folder = data if pilot else HERE
    with (folder / "monterey-accuracy-key.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow("number kind clip second db".split())
        w.writerows([i + 1, q[0], q[1], f"{q[2]:.4f}", f"{q[3]:.1f}"] for i, q in enumerate(items))
    with (folder / "monterey-accuracy-windows.csv").open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow("id visit date second year block kind listed cell order table own extra both ahead fit offsets".split())
        w.writerows(windows)
    print(len(items), "marks on", -(-len(items) // SHEET), "sheets;", len(windows), "half-minutes;", len(waves), "waveforms")


def train(data):
    """Two sheets of planted clicks (10 to 20 dB) and empty moments in pilot sound without whales, answers in the title."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    rows = [r for r in csv.DictReader((data / "draw-pilot.csv").open()) if r["kind"] == CLASSES[0]]
    clips = [p for r in rows if (p := data / "clips" / f"{r['id']}p.npz").exists()]
    waves, rng, want = template(data), np.random.default_rng(SEED + 3), 0
    for s in range(2):
        fig, axes = plt.subplots(SHEET, 2, figsize=(17, 1.95 * SHEET), gridspec_kw={"width_ratios": [4, 1]})
        for k in range(SHEET):
            with np.load(clips[(s * SHEET + k) % len(clips)]) as z:
                x = z["x"]
            click = bool(rng.random() < 0.6)
            while click and not 10 <= want <= 20:
                y, t, want = plant(x, waves[rng.integers(len(waves))], rng)
            if not click:
                y, t, _ = plant(x, waves[rng.integers(len(waves))], rng)
                y, t = (y, t + 0.2) if rng.random() < 0.5 else (x, t)
            picture(axes[k], y, loudness(y), t)
            axes[k, 0].set_title(f"{'click, ' + format(want, '.0f') + ' dB' if click else 'no, an empty moment'}", fontsize=11)
            want = 0
        fig.tight_layout(h_pad=0.4)
        fig.savefig(data / f"train{s + 1}.png", dpi=62)
        plt.close(fig)


def pulses(data):
    """Listed clicks our finder has, against the same clicks moved by 0.2-0.4 s, and our pulses the table and the raw
    detections have, by class and loudness. Writes one row per half-minute, prints totals with limits by visit."""
    rng, rows = np.random.default_rng(SEED + 4), []
    clicks = table(data)[1]
    for w in csv.DictReader((HERE / "monterey-accuracy-windows.csv").open()):
        if float(w["fit"]) < MATCHED:
            continue
        with np.load(data / "clips" / f"{w['id']}.npz") as z:
            own = z["clicks"]
        day, second = dt.date.fromisoformat(w["date"]), int(w["second"])
        own = own + [second - MARGIN - float(w["ahead"]) - START, 0]  # on the clock of the table
        inside = own[(own[:, 0] >= second) & (own[:, 0] < second + SPAN)]
        t = clicks.get(day, np.array([]))
        part = t[(t >= second) & (t < second + SPAN)]
        path = data / "raw" / f"MARS-{day:%Y%m%d}T000000Z-16kHz.tsv.gz"
        raw = np.loadtxt(path, ndmin=2, delimiter="\t")[:, 0] if path.exists() else np.array([])
        has = lambda some, u: np.array([np.abs(some - q).min(initial=9) <= SAME for q in u], bool)
        moved = part + rng.uniform(0.2, 0.4, len(part)) * rng.choice([-1, 1], len(part))
        row = [w["id"], w["visit"], w["year"], w["kind"], len(part), has(own[:, 0], part).sum(), has(own[:, 0], moved).sum()]
        for a, b in zip(STEPS, (*STEPS[1:], 99)):
            u = inside[(inside[:, 1] >= a) & (inside[:, 1] < b), 0]
            row += [len(u), has(t, u).sum(), has(raw, u).sum()]
        rows.append(row)
    head = "id visit year kind listed found moved".split() + [f"{n}{a}" for a in STEPS for n in ("own", "listed", "raw")]
    with (HERE / "monterey-accuracy-pulses.csv").open("w", newline="") as f:
        out = csv.writer(f, lineterminator="\n")
        out.writerow(head)
        out.writerows(rows)
    column = {h: np.array([r[i] for r in rows]) for i, h in enumerate(head)}

    def share(top, bottom, use):
        units = defaultdict(lambda: np.zeros(2))
        for u, a, b in zip(column["visit"][use], column[top][use], column[bottom][use]):
            units[u] += (a, b)
        v = np.array(list(units.values()))
        some = v[rng.integers(0, len(v), (2000, len(v)))].sum(1)
        low, high = np.nanpercentile(some[:, 0] / np.maximum(some[:, 1], 1), [2.5, 97.5])
        a, b = v.sum(0)
        return f"{a:.0f}/{b:.0f} = {a / max(b, 1):.2f} ({low:.2f} to {high:.2f})"

    whole = np.ones(len(rows), bool)
    print("listed clicks where our finder has a pulse:", share("found", "listed", whole))
    print("the same moved by 0.2-0.4 s:", share("moved", "listed", whole))
    for y in ("2015", "2016", "2017", "2018"):
        print(" ", y, share("found", "listed", column["year"] == y))
    for a in STEPS:
        print(f"our pulses of {a} dB or more, up to the next step:")
        for k in CLASSES:
            use = column["kind"] == k
            print(f"  {k}: {column[f'own{a}'][use].sum() / use.sum():.1f} per half-minute, listed", end=" ")
            print(share(f"listed{a}", f"own{a}", use), "| raw detections", share(f"raw{a}", f"own{a}", use))


def real(marks, loose=False):
    """A mark is a click when the judges' mean is 0.75 or more: click 1, unsure 0.5, no 0. Loose: 0.5 is enough."""
    return np.mean([{"click": 1, "unsure": 0.5, "no": 0}[m] for m in marks]) >= (0.5 if loose else 0.75)


def rates(rows, pick=lambda q: True):
    """Weighted share of listed clicks that are real, and of real clicks that are listed. rows: visit, weight, listed
    clicks, their mark (real, dB) or None, unlisted own clicks, their mark."""
    right = total = missed = 0.0
    for _, w, n, a, m, b in rows:
        if a and pick(a[1]):
            total += w * n
            right += w * n * a[0]
        if b and pick(b[1]):
            missed += w * m * b[0]
    return right / total if total else np.nan, right / (right + missed) if right + missed else np.nan


def limits(rows, pick=lambda q: True, times=2000):
    """95% limits when whole visits are drawn again."""
    units = defaultdict(list)
    for r in rows:
        units[r[0]].append(r)
    units, rng = list(units.values()), np.random.default_rng(SEED)
    draws = [rates([r for k in rng.integers(0, len(units), len(units)) for r in units[k]], pick) for _ in range(times)]
    return np.nanpercentile(draws, [2.5, 97.5], axis=0).T


def score(judges, loose=False):
    """The result by the marks of these judges. Half-minutes whose two clocks could not be matched are left out."""
    read = lambda name: list(csv.DictReader((HERE / f"monterey-accuracy-{name}.csv").open()))
    marks = {r["number"]: [r[j] for j in judges] for r in read("marks")}
    windows = [w for w in read("windows") if float(w["fit"]) >= MATCHED]
    spoilt = {w["id"] for w in read("windows")} - {w["id"] for w in windows}
    key = [r for r in read("key") if r["clip"] not in spoilt]
    marks = {r["number"]: marks[r["number"]] for r in key}
    print(f"\n== {' and '.join(judges)}{', unsure counted as click' if loose else ''}; {len(spoilt)} half-minutes left out")
    by, flags = defaultdict(dict), {}
    tally = defaultdict(lambda: defaultdict(int))
    for r in key:
        tally[r["kind"]][" ".join(marks[r["number"]])] += 1
        flags[r["number"]] = real(marks[r["number"]], loose)
        by[r["clip"]][r["kind"]] = (flags[r["number"]], float(r["db"]))
    for kind, some in sorted(tally.items()):
        print(kind, dict(sorted(some.items())))
    loud = [flags[r["number"]] for r in key if r["kind"] == "planted" and float(r["db"]) >= LEVEL]
    faint = [flags[r["number"]] for r in key if r["kind"] == "planted" and float(r["db"]) < LEVEL]
    blank = [flags[r["number"]] for r in key if r["kind"] == "blank"]
    print(f"planted at 12 dB or more: {sum(loud)}/{len(loud)}, fainter: {sum(faint)}/{len(faint)}; blank: {sum(blank)}/{len(blank)}")
    print("judging usable:", np.mean(loud) >= 0.8 and np.mean(blank) <= 0.05)
    drawn = defaultdict(int)
    for w in windows:
        drawn[w["year"], w["block"], w["kind"]] += 1
    rows = []
    for w in windows:
        weight, got = int(w["cell"]) / drawn[w["year"], w["block"], w["kind"]], by.get(w["id"], {})
        rows.append((w["visit"], weight, int(w["table"]), got.get("listed"), int(w["extra"]), got.get("own"), w))
    show = lambda name, some, pick=lambda q: True: print(
        f"{name}: {len(some)} half-minutes, {len({r[0] for r in some})} units,",
        *(
            f"{what} {100 * v:.0f}% ({100 * a:.0f} to {100 * b:.0f})"
            for what, v, (a, b) in zip(
                ("listed are real", "real are listed"),
                rates([r[:6] for r in some], pick),
                limits([r[:6] for r in some], pick),
            )
        ),
    )
    show("all", rows)
    for y in ("2015", "2016", "2017", "2018"):
        show(y, [r for r in rows if r[6]["year"] == y])
    for k in CLASSES:
        show(k, [r for r in rows if r[6]["kind"] == k])
    edges = [-99, *STEPS, 99]
    for a, b in zip(edges, edges[1:]):
        show(f"{a} to {b} dB", rows, lambda q, a=a, b=b: a <= q < b)
    for k in CLASSES[:2]:
        some = [r for r in rows if r[6]["kind"] == k]
        print(k, "with a real click of ours:", sum(bool(r[5] and r[5][0]) for r in some), "of", len(some))
    off = [np.array(w["offsets"].split(), float) for w in windows if w["offsets"]]
    each = np.concatenate(off) + 1000 * START
    print(f"listed time to our peak: {len(each)} clicks, median {np.median(each):.1f} ms, SD {each.std():.1f}, ", end="")
    print("5 to 95%:", *np.round(np.percentile(each, [5, 95]), 1))
    print("listed clicks that our finder has:", sum(map(len, off)), "of", sum(int(w["table"]) for w in windows))
    whole = np.array([float(w["ahead"]) for w in windows])
    print("daily 16 kHz file against 256 kHz file, s:", {float(a): int(b) for a, b in zip(*np.unique(whole.round(3), return_counts=True))})


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data", type=Path)
    ap.add_argument("step", choices=("reserve", "draw", "fetch", "sheets", "train", "pulses", "score"))
    ap.add_argument("--pilot", action="store_true")
    ap.add_argument("--procs", type=int, default=2)
    a = ap.parse_args()
    if a.step == "fetch":
        fetch(a.data, a.pilot, a.procs)
    elif a.step == "score":
        for judges in (["judge3"], ["judge1"], ["judge2"], ["judge1", "judge2"]):  # judge3 decides, see the note
            score(judges)
        score(["judge3"], True)
    elif a.step == "pulses":
        pulses(a.data)
    elif a.step == "train":
        train(a.data)
    elif a.step == "sheets":
        sheets(a.data, a.pilot)
    elif a.step == "draw":
        draw(a.data, a.pilot)
    else:
        reserve(a.data)


if __name__ == "__main__":
    main()
