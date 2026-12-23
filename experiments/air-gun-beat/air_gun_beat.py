"""Does an air-gun shot move a hunting sperm whale's next click? See plan.md.

  python3 -I air_gun_beat.py --self-test                       made-up sound and made-up studies, no download
  python3 -I air_gun_beat.py --scan development|test OUT       stream the recordings, keep shots and clicks (hours)
  python3 -I air_gun_beat.py --score OUT                       the verdict, from what --scan kept

Needs numpy, scipy and soundfile. A scan can be stopped and started again.
"""

import argparse
import concurrent.futures
import csv
import datetime
import io
import json
import pathlib
import re
import sys
import time
import urllib.parse
import urllib.request
import zlib

import numpy as np
from scipy import fft, signal

BUCKET = "noaa-passive-bioacoustic"
STATIONS = {"development": ("stn14", "stn16"), "test": ("stn13", "stn15", "stn17", "stn19")}
SEASONS = (("2015-08-14", "2015-11-07"), ("2016-05-19", "2016-11-14"), ("2017-05-17", "2017-07-20"))

PERIOD = (6.0, 16.0)  # s between shots
CLEAR, EACH, NO_SHOTS = 0.65, 0.40, 0.60  # how alike the cycles must be: the middle one, each one; and at most if there are no shots
RISE = 3.0  # dB within 0.3 s: a shot starts sharply, swell does not
LEAK = 0.5  # dB: above this the shot itself is heard in the click band
CLICK = (0.35, 2.2)  # s between clicks of a hunting whale
MIN_CLICKS, MAX_PEAKS = 25, 400
EDGE = (1.0, 0.5)  # s left out at the beginning and the end of a recording
WORTH = 1.5  # a chain must be worth this many times the best one in scrambled peaks
DEEP = 8.0  # dB by which clicks must be stronger in the click band than between 25 and 45 kHz
WRONG = np.array([0.71, 0.77, 0.83, 0.87, 1.15, 1.21, 1.29, 1.37])  # wrong shot intervals, for comparison
BINS = 8  # parts of the shot cycle
SMALL_DELAY, SMALL_PAUSE = 0.020, 0.10  # smallest reactions of interest: s, and share of shots
Z = 2.24  # one-sided 1.25%, for two questions together 2.5%
MIN_FILES, MIN_DAYS, MIN_DEAF = 500, 40, 300
DEAF, PER_STAGE = 2000, 3  # deaf whales wanted, and at most to a stage; every train is used once
OTHERS = 20  # whales of other days that get the same shots
SEED = 20261223


# ---------------------------------------------------------------- one recording


def bands(x, rate):
    """Level over time in the shot band (every 20 ms), the click band and the dolphin band (every 0.25 ms), without the edges."""
    n = len(x)
    spec = fft.rfft(np.asarray(x, np.float32) - np.float32(np.mean(x)))
    out = []
    for lo, hi, step in ((40.0, 160.0, 0.02), (4000.0, 16000.0, 0.00025), (25000.0, 45000.0, 0.00025)):
        if hi > rate / 2:
            out.append(None)
            continue
        a, b = int(lo * n / rate), int(hi * n / rate)
        size = int(2 ** np.ceil(np.log2(max((b - a) * 2, n / rate / step))))
        part = np.zeros(size, np.complex64)
        part[: b - a] = spec[a:b] * signal.windows.tukey(b - a, 0.1).astype(np.float32)
        env = np.abs(fft.ifft(part)) * (size / n * 2)
        tick = n / rate / size
        k = max(1, round(step / tick))
        m = size // k * k
        t, level = (np.arange(m // k) * k + (k - 1) / 2) * tick, np.sqrt(np.mean(env[:m].reshape(-1, k) ** 2, axis=1))
        w = slice(*np.searchsorted(t, (EDGE[0], n / rate - EDGE[1])))
        out.append((t[w], level[w]))
    return out


def shots(t, env):
    """Regular pulses: their times up to one offset, their interval, how alike the cycles are (middle, least), their rise."""
    none = np.array([]), 0.0, 0.0, 0.0, 0.0
    step = t[1] - t[0]
    y = np.convolve(np.pad(np.log(env + 1e-12), 2, "edge"), np.ones(5) / 5, "valid")
    y = np.clip(y - np.median(y), -1, 3)
    y -= y.mean()
    n = len(y)
    f = np.fft.rfft(y, 2 * n)
    ac = np.fft.irfft(f * np.conj(f))[:n] / np.arange(n, 0, -1)
    ac /= ac[0]
    lo, hi = int(PERIOD[0] / step), int(PERIOD[1] / step)
    k = lo + int(np.argmax(ac[lo:hi]))
    half = round(k / 2)
    if half >= lo:  # a pulse train also repeats at twice its interval
        w = slice(max(lo, half - 15), half + 16)
        if ac[w].max() > 0.8 * ac[k]:
            k = w.start + int(np.argmax(ac[w]))
    if not lo < k < hi - 1 or n // k < 4:
        return none

    def fold(p):
        return np.mean([np.interp(np.arange(k) + c * p, np.arange(n), y) for c in range(int((n - k) // p) + 1)], axis=0)

    p = max(np.arange(k - 6, k + 6.01, 0.25), key=lambda p: np.sum(fold(p) ** 2))
    shape = fold(p)
    ring = np.r_[shape, shape[:15]]
    rise = float(np.max(ring[15:] - ring[:-15])) * 8.686
    start = int(np.argmax(np.diff(np.r_[shape, shape[0]])))
    shape = np.roll(shape, -start)
    times, alike = [], []
    for c in range(int(n / p) + 1):
        at = [round(start + c * p + g) for g in range(-20, 21)]
        at = [a for a in at if 0 <= a and a + k // 2 <= n]
        if at:
            r = [np.corrcoef(shape[: n - a], y[a : a + k])[0, 1] for a in at]
            best = int(np.argmax(r))
            whole = at[best] + k <= n
            if whole:
                alike.append(r[best])
            if whole or r[best] >= EACH:  # the last cycle may be cut off by the end, if half of it is there and alike
                times.append(t[0] + at[best] * step)
    if len(alike) < 3:
        return none
    return np.array(times), p * step, float(np.median(alike)), float(min(alike)), rise


def cycle(s, times, period):
    """Place in the shot cycle, counted in shots. Follows the true shots, and keeps the pace before the first and after the last."""
    u = np.interp(s, times, np.arange(len(times)))
    return u + np.minimum(s - times[0], 0) / period + np.maximum(s - times[-1], 0) / period


def leak(t, env, times, period):
    """How far the shots stand out in the click band, in dB. The middle value over the cycles, so that clicks do not count."""
    k = round(0.05 / (t[1] - t[0]))
    m = len(env) // k * k
    e = 20 * np.log10(np.median(env[:m].reshape(-1, k), axis=1) + 1e-12)
    u = cycle(t[:m:k] + 0.025, times, period)
    grid = np.arange(0, 1, 0.05 / period)
    rows = []
    for c in range(int(np.ceil(u[0])), int(np.floor(u[-1]))):
        w = (u >= c) & (u <= c + 1)
        rows.append(np.interp(grid, u[w] - c, e[w]))
    if len(rows) < 3:
        return 0.0
    f = np.median(rows, axis=0)
    f = np.convolve(np.r_[f[-2:], f, f[:2]], np.ones(5) / 5, "valid")
    return float(f.max() - np.median(f))


def height(t, env):
    """Level over the background in dB, smoothed over 1 ms. The background is the middle level of blocks of 2 s."""
    step = t[1] - t[0]
    k = max(1, round(0.001 / step))
    e = np.sqrt(np.maximum(signal.convolve(np.asarray(env, float) ** 2, np.ones(k) / k, "same"), 0))
    b = round(2.0 / step)
    mid = np.array([np.median(e[i : i + b]) for i in range(0, len(e) - b // 2, b)])
    floor = np.interp(np.arange(len(e)), (np.arange(len(mid)) + 0.5) * b, mid)
    return 20 * np.log10(e / floor + 1e-9), floor


def clicks(t, env):
    """Peaks in the click band: time, and height over the background in dB."""
    q, _ = height(t, env)
    i, _ = signal.find_peaks(q, height=7.0, distance=round(0.03 / (t[1] - t[0])))
    if len(i) > MAX_PEAKS:
        i = np.sort(i[np.argsort(q[i])[-MAX_PEAKS:]])
    return t[i], q[i]


def train(t, q):
    """The best chain of clicks and its worth. Pace may drift, one click may be missed, pauses up to 10 s are allowed.

    Only the best way into each pair of clicks is kept, so this is a search and not a proof that no better chain exists.
    """
    n = len(t)
    if not n:
        return np.array([], int), 0.0
    gain = np.minimum(q, 30.0) / 15
    prev = [np.array([], int)] * n  # clicks i that may come just before j
    pace = [np.array([])] * n  # log of the interval, halved if one click was missed
    total = [np.array([])] * n  # best chain that ends with i, j
    back = [np.array([], int)] * n  # its entry in i's list, -1 if a stretch starts at i
    fresh, fresh_from = np.zeros(n), np.full(n, -1)  # best chain in which j starts a stretch, and the click before the pause
    top, top_at = np.zeros(n), np.full(n, -1)  # best chain that ends at j, and its entry
    lo, hi, far = np.searchsorted(t, t - CLICK[1]), np.searchsorted(t, t - CLICK[0], "right"), np.searchsorted(t, t - 10.0)
    for j in range(n):
        fresh[j] = gain[j]
        if lo[j] > far[j]:
            m = far[j] + int(np.argmax(top[far[j] : lo[j]]))
            if top[m] > 4:
                fresh[j] += top[m] - 4
                fresh_from[j] = m
        i = np.arange(lo[j], hi[j])
        d, s, h = np.log(t[j] - t[i]), fresh[i] - 1.0, np.full(len(i), -1)
        p = d.copy()
        for k, c in enumerate(i):
            if len(total[c]):
                for miss in (0, 1):
                    v = total[c] - np.minimum(((d[k] - miss * np.log(2) - pace[c]) / 0.10) ** 2 / 2, 4) - 1.5 * miss
                    w = int(np.argmax(v))
                    if v[w] > s[k]:
                        s[k], h[k], p[k] = v[w], w, d[k] - miss * np.log(2)
        s = s + gain[j] - np.minimum(((q[j] - q[i]) / 5) ** 2 / 2, 3)
        prev[j], pace[j], total[j], back[j], top[j] = i, p, s, h, fresh[j]
        if len(s) and s.max() > top[j]:
            top[j], top_at[j] = s.max(), int(np.argmax(s))
    j = int(np.argmax(top))
    e, out = top_at[j], [j]
    while True:
        if e >= 0:
            j, e = prev[j][e], back[j][e]
        elif fresh_from[j] >= 0:
            j = fresh_from[j]
            e = top_at[j]
        else:
            return np.array(out[::-1], int), float(top.max())
        out.append(j)


# ---------------------------------------------------------------- one train against the shots


def beat(tc):
    """Each interval against the middle of the three before and three after, in shares, with its start. And where pauses begin."""
    log = np.log(np.diff(tc))
    n = len(log)
    if n < 7:
        return np.array([]), np.array([]), np.array([])
    at = np.arange(n)[:, None] + np.array([-3, -2, -1, 1, 2, 3])
    y = log - np.nanmedian(np.where((at >= 0) & (at < n), log[np.clip(at, 0, n - 1)], np.nan), axis=1)
    keep = np.abs(y) < 0.45  # a missed click doubles an interval and is left out
    return tc[:-1][keep], y[keep], tc[:-1][y > np.log(2.5)]


def uneven(u, y):
    """Spread of the intervals between eight parts of the shot cycle, over what chance gives (1.0)."""
    b = (u % 1.0 * BINS).astype(int) % BINS
    n = np.bincount(b, minlength=BINS)
    s = np.bincount(b, y, minlength=BINS)
    g = n > 0
    held = np.sum(s[g] ** 2 / n[g])
    return (held - y.sum() ** 2 / len(y)) / (g.sum() - 1) / ((np.sum(y**2) - held) / (len(y) - g.sum()))


def together(u):
    """Do pauses begin at one moment of the shot cycle? Sum over pairs of the cosine of their distance."""
    return (abs(np.exp(2j * np.pi * u).sum()) ** 2 - len(u)) / 2


def react(tc, times, period):
    """Delay score, pause sum and number of pairs of pauses. All with the true shot interval minus the mean with wrong ones."""
    t0, y, gaps = beat(np.asarray(tc, float))
    if len(y) < MIN_CLICKS - 4:
        return None
    u, g = cycle(t0, times, period), cycle(gaps, times, period)
    d = uneven(u, y) - np.mean([uneven(u / r, y) for r in WRONG])
    pairs = len(g) * (len(g) - 1) // 2
    return d, (together(g) - np.mean([together(g / r) for r in WRONG])) if pairs else 0.0, pairs


def good_train(tc):
    """Long enough, and neither a machine nor a jumble."""
    if len(tc) < MIN_CLICKS:
        return False
    d = np.abs(np.diff(np.log(np.diff(tc))))
    return bool(tc[-1] - tc[0] > 20 and 0.004 < np.median(d) < 0.15)


def find_whale(t, q, seed):
    """The best chain, if it is a good train and worth 1.5 times the best one found after all peaks were moved by up to 0.5 s, five times."""
    k, worth = train(t, q)
    if not good_train(t[k]):
        return None
    rng = np.random.default_rng([SEED, seed])
    for _ in range(5):
        u = t + rng.uniform(-0.5, 0.5, len(t))
        o = np.argsort(u)
        if WORTH * train(u[o], q[o])[1] >= worth:
            return None
    return t[k], q[k]


def lay(env, t, tc, q, delay=0.0, pause=0.0, times=None, period=None, rng=None):
    """A train laid into the click-band level of another recording, at a fixed strength. It may be given a reaction to the shots there."""
    tc = np.array(tc, float)
    if delay or pause:
        arrive = np.arange(-2, 14) * period + times[0] + rng.uniform(0, period)
        for a in arrive:
            k = np.searchsorted(tc, a)
            if 0 < k < len(tc):
                tc[k:] += delay + (rng.uniform(1.5, 5) if rng.random() < pause else 0.0)
    _, floor = height(t, env)
    step = t[1] - t[0]
    out = np.asarray(env, float) ** 2
    k = max(1, round(0.001 / step))
    power = np.median(floor) ** 2 * (10 ** (np.asarray(q) / 10) - 1)  # above the background, the same all along
    for c, a in zip(tc, power):
        i = round((c - t[0]) / step - k / 2)
        if 0 <= i and i + k <= len(out):
            out[i : i + k] += a
    return np.sqrt(out)


def measure(x, rate, scale=1.0, seed=0):
    """Everything kept from one recording."""
    low, mid, high = bands(x, rate)
    times, period, clear, least, rise = shots(*low)
    tp, qp = clicks(*mid)
    whale = find_whale(tp, qp, seed)
    rec = {"clear": round(clear, 3), "least": round(least, 3), "rise": round(rise, 2), "period": round(float(period), 4)}
    rec["shots"] = [round(float(v), 3) for v in times]
    rec["peaks"] = len(tp)
    rec["leak"] = round(leak(*mid, times, period), 3) if len(times) >= 4 else 0.0
    rec["loud"], rec["quiet"] = (round(float(20 * np.log10(np.percentile(low[1], p) * scale + 1e-12)), 1) for p in (98, 10))
    if whale:
        tc, q = whale
        rec["tc"], rec["q"] = [round(float(v), 4) for v in tc], [round(float(v), 1) for v in q]
        if high is not None:  # how much stronger the clicks are in the click band than between 25 and 45 kHz
            above = []
            for t, env in (mid, high):
                h, floor = height(t, env)
                w = round(0.004 / (t[1] - t[0]))
                top = [h[max(0, i - w) : i + w + 1].max() for i in np.searchsorted(t, tc)]
                above.append(20 * np.log10(floor[np.searchsorted(t, tc)]) + 10 * np.log10(np.maximum(10 ** (np.array(top) / 10) - 1, 1e-3)))
            rec["deep"] = round(float(np.median(above[0] - above[1])), 1)
    return rec, mid


def has_shots(r):
    return r["clear"] >= CLEAR and r["least"] >= EACH and r["rise"] >= RISE and len(r["shots"]) >= 4


def is_whale(r):
    return "tc" in r and r.get("deep", 99) >= DEEP


# ---------------------------------------------------------------- the recordings


def listing(prefix, folders=False):
    out, token = [], None
    while True:
        q = {"prefix": prefix, "maxResults": 1000, "fields": "nextPageToken,prefixes,items(name,size)"}
        if folders:
            q["delimiter"] = "/"
        if token:
            q["pageToken"] = token
        with urllib.request.urlopen(f"https://storage.googleapis.com/storage/v1/b/{BUCKET}/o?{urllib.parse.urlencode(q)}", timeout=60) as r:
            d = json.load(r)
        out += d.get("prefixes", []) if folders else [i["name"] for i in d.get("items", [])]
        token = d.get("nextPageToken")
        if not token:
            return out


def fetch(name):
    for wait in (2, 10, 30, 90, None):
        try:
            with urllib.request.urlopen(f"https://storage.googleapis.com/{BUCKET}/{urllib.parse.quote(name)}", timeout=90) as r:
                return r.read()
        except OSError:
            if wait is None:
                raise
            time.sleep(wait)


def whale_days(station):
    """Days on which the authors of the archive found sperm whales at this station."""
    out = set()
    for folder in [f for f in listing("jasco/products/detections/jasco-esrf/", True) if re.fullmatch(station + "[ab]?", f.split("/")[-2])]:
        for name in listing(folder):
            if name.endswith("SpermWhale_Presence.csv"):
                for row in csv.reader(io.StringIO(fetch(name).decode("utf-8-sig"))):
                    if len(row) > 1 and row[1].strip() == "1":
                        day = row[0].strip()
                        for form in ("%y,%b,%d", "%Y-%m-%d", "%d-%b-%y", "%d-%b-%Y"):
                            try:
                                out.add(datetime.datetime.strptime(day, form).date().isoformat())
                                break
                            except ValueError:
                                pass
    return out


def choose(part):
    """All 250 kHz recordings in the survey seasons, on days with sperm whales. The first of every hour is marked for the second count."""
    out = []
    for station in STATIONS[part]:
        days = whale_days(station)
        for folder in listing(f"jasco/audio/jasco-esrf/{station}/", True):
            if ".9.250000." not in folder:
                continue
            hours, names = set(), []
            for name in sorted(listing(folder + "audio/")):
                m = re.search(r"\.(\d{4})(\d\d)(\d\d)T(\d\d)\d{4}Z\.flac$", name)
                if m:
                    day = "-".join(m.groups()[:3])
                    if day in days and any(a <= day <= b for a, b in SEASONS):
                        names.append((day, name, day + m[4] not in hours))
                        hours.add(day + m[4])
            info = [n for n in listing(folder + "docs/") if n.endswith("deploymentInfo.csv")]
            unit = re.search(r"amar\d+\.9\.250000[^/]*", folder)[0].upper()
            row = next(r for r in csv.reader(io.StringIO(fetch(info[0]).decode("utf-8-sig"))) if len(r) > 23 and r[1].upper() == unit)
            volts, sensitivity = float(row[21]), float(row[22])  # per bit, and dB re 1 V per micropascal
            scale = 32768 * volts / 10 ** (sensitivity / 20)  # full scale of the file in micropascal
            out += [(station, day, name, scale, first) for day, name, first in names]
    return out


def work(job):
    station, day, name, scale, first, keep = job
    import soundfile

    x, rate = soundfile.read(io.BytesIO(fetch(name)), dtype="float32")
    if len(x) < 60 * rate:
        return None
    file = name.split("/")[-1]
    rec, mid = measure(x, rate, scale, zlib.crc32(file.encode()))
    rec.update(station=station, day=day, file=file, first=first)
    if keep and has_shots(rec) and "tc" not in rec:  # real shots without a whale: a stage for deaf whales
        np.savez_compressed(keep / (rec["file"][:-5] + ".npz"), env=(mid[1] / np.median(mid[1])).astype(np.float16), t=(mid[0][0], mid[0][1] - mid[0][0]))
    return rec


def scan(part, out, workers):
    out = pathlib.Path(out)
    (out / "stages").mkdir(parents=True, exist_ok=True)
    plan = out / f"files-{part}.json"
    if not plan.exists():
        plan.write_text(json.dumps(choose(part)))
    jobs = json.loads(plan.read_text())
    table = out / f"{part}.jsonl"
    done = {json.loads(x)["file"] for x in table.read_text().splitlines()} if table.exists() else set()
    todo = [j for j in jobs if j[2].split("/")[-1] not in done]
    np.random.default_rng(SEED).shuffle(todo)
    print(f"{part}: {len(jobs)} recordings chosen, {len(done)} done", flush=True)
    with concurrent.futures.ProcessPoolExecutor(workers) as pool, table.open("a") as f:
        for n, r in enumerate(pool.map(work, [(*j, out / "stages") for j in todo], chunksize=4), 1):
            if r:
                f.write(json.dumps(r) + "\n")
                f.flush()
            if n % 500 == 0:
                print(f"{n} of {len(todo)} {time.strftime('%H:%M')}", flush=True)


# ---------------------------------------------------------------- the verdict


def mean(a):
    """Mean of the scores. Items are (value, weight, station day)."""
    return sum(v for v, _, _ in a) / max(sum(w for _, w, _ in a), 1e-9)


def excess(a, b):
    """Mean of a minus mean of b, and its error. Everything from one station and day is one draw, on both sides together."""
    got = {}
    for items, sign in ((a, 1), (b, -1)):
        m, total = mean(items), max(sum(w for _, w, _ in items), 1e-9)
        for v, w, day in items:
            got[day] = got.get(day, 0.0) + sign * (v - m * w) / total
    r = np.array(list(got.values()))
    return mean(a) - mean(b), float(np.sqrt(np.sum(r**2) * len(r) / max(len(r) - 1, 1)))


def deaf(job):
    """One whale that heard no shots, laid into real shot sound: as it was, with a small delay, with a few pauses."""
    stage, r, d, seed = job
    z = np.load(stage)
    env = z["env"].astype(float)
    t = z["t"][0] + np.arange(len(env)) * z["t"][1]
    times, period = np.array(r["shots"]), r["period"]
    out = []
    for delay, pause in ((0, 0), (SMALL_DELAY, 0), (0, SMALL_PAUSE)):
        rng = np.random.default_rng([SEED, seed])
        whale = find_whale(*clicks(t, lay(env, t, d["tc"], d["q"], delay, pause, times, period, rng)), seed)
        out.append(react(whale[0], times, period) if whale else None)
    return r["station"] + r["day"], out


def compare(rows, stages, donors, workers=5, say=print):
    """Whales that heard the shots against deaf whales, and against other whales with the same shots. Rows are scan records."""
    rng = np.random.default_rng(SEED)
    use = [r for r in rows if has_shots(r) and is_whale(r) and r["leak"] <= LEAK]
    heard = [(r, react(r["tc"], np.array(r["shots"]), r["period"])) for r in use]
    heard = [(r, s) for r, s in heard if s]
    day = [r["station"] + r["day"] for r, _ in heard]
    say(f"recordings with shots and a whale: {len(heard)} on {len(set(day))} station days")
    # the shots of each recording on whales of other days that heard another interval
    pace, date = np.log([r["period"] for r, _ in heard]), np.array([r["day"] for r, _ in heard])
    others = []
    for i, (r, _) in enumerate(heard):
        k = np.flatnonzero((np.abs(pace - pace[i]) > 0.12) & (date != date[i]))
        k = rng.choice(k, min(OTHERS, len(k)), replace=False) if len(k) else []
        others.append([s for s in (react(heard[j][0]["tc"], np.array(r["shots"]), r["period"]) for j in k) if s])
    n = min(DEAF, PER_STAGE * len(stages), len(donors))
    pick = rng.permutation(len(donors))[:n]
    jobs = [(*stages[i % len(stages)], donors[k], i) for i, k in enumerate(pick)]
    if workers > 1:
        with concurrent.futures.ProcessPoolExecutor(workers) as pool:
            fake = list(pool.map(deaf, jobs, chunksize=8))
    else:
        fake = [deaf(j) for j in jobs]
    out = {"files": len(heard), "days": len(set(day))}
    for name, col in (("delay", 0), ("pause", 1)):
        weigh = lambda s, col=col: (s[1], s[2]) if col else (s[0], 1)
        true = [(*weigh(s), d) for (_, s), d in zip(heard, day)]
        plain, planted = ([(*weigh(s[case]), d) for d, s in fake if s[case]] for case in (0, 1 + col))
        same = [(sum(weigh(s)[0] for s in o) / len(o), sum(weigh(s)[1] for s in o) / len(o), d) for o, d in zip(others, day) if o]
        own = [t for t, o in zip(true, others) if o]
        got = {"heard": mean(true), "deaf": mean(plain), "planted": mean(planted), "n_deaf": len(plain), "n_planted": len(planted)}
        got["over_deaf"], got["over_deaf_error"] = excess(true, plain)
        got["over_others"], got["over_others_error"] = excess(own, same)
        got["planted_over_heard"], got["planted_error"] = excess(planted, true)
        got["stations"] = {
            st: mean(v) - mean(plain) for st in sorted({r["station"] for r, _ in heard}) if len(v := [t for t in true if t[2].startswith(st)]) >= 100
        }
        up = [got[k] > Z * got[k + "_error"] for k in ("over_deaf", "over_others")]
        ready = min(len(plain), len(planted), len(own)) >= MIN_DEAF and sum(w for _, w, _ in true) > 0
        yes = ready and all(up) and sum(v > 0 for v in got["stations"].values()) > len(got["stations"]) / 2
        no = ready and got["planted_over_heard"] > Z * got["planted_error"]
        got["says"] = "yes, but less than the smallest reaction of interest" if yes and no else "yes" if yes else "no" if no else "undecided"
        out[name] = got
        say(
            f"{name}: heard {got['heard']:+.4f}, deaf {got['deaf']:+.4f} ({len(plain)}), planted {got['planted']:+.4f} ({len(planted)}). "
            + ", ".join(
                f"{t} {got[k]:+.4f} ± {got[e]:.4f} (z {got[k] / max(got[e], 1e-9):+.2f})"
                for t, k, e in (
                    ("over deaf whales", "over_deaf", "over_deaf_error"),
                    ("over other whales with the same shots", "over_others", "over_others_error"),
                    ("planted over heard", "planted_over_heard", "planted_error"),
                )
            )
            + f". By station {', '.join(f'{k} {v:+.3f}' for k, v in got['stations'].items())}. Says {got['says']}"
        )
    says = [out["delay"]["says"], out["pause"]["says"]]
    enough = out["files"] >= MIN_FILES and out["days"] >= MIN_DAYS
    out["verdict"] = "too few recordings" if not enough else "yes" if any(v.startswith("yes") for v in says) else "no" if says == ["no", "no"] else "undecided"
    say("verdict: " + out["verdict"])
    return out


def score(out, part="test", workers=5):
    out = pathlib.Path(out)
    rows = [json.loads(x) for x in (out / f"{part}.jsonl").read_text().splitlines()]
    shot = [r for r in rows if has_shots(r)]
    calm = [r for r in rows if r["clear"] < NO_SHOTS and is_whale(r)]
    print(
        f"{len(rows)} recordings, {len(shot)} with shots, {len(calm)} with a whale and no shots, {sum(r['leak'] > LEAK for r in shot)} with shots in the click band"
    )
    stages = [(out / "stages" / (r["file"][:-5] + ".npz"), r) for r in shot if "tc" not in r and r["leak"] <= LEAK]
    stages = [s for s in stages if s[0].exists()]
    got = compare(rows, stages, calm, workers)
    use = [r for r in shot if is_whale(r) and r["leak"] <= LEAK]
    loud = np.array([r["loud"] - r["quiet"] for r in use])
    third = np.argsort(np.argsort(loud, kind="stable"), kind="stable") * 3 // max(len(use), 1)
    for k in range(3 if len(use) > 30 else 0):
        s = [(react(r["tc"], np.array(r["shots"]), r["period"]), r["station"] + r["day"]) for r, g in zip(use, third) if g == k]
        a = [(v[0], 1, d) for v, d in s if v]
        print(
            f"shots {loud[third == k].min():.0f} to {loud[third == k].max():.0f} dB over the quiet between them: delay {mean(a):+.4f} ± {excess(a, [(0, 1, 'none')])[1]:.4f}, {len(a)} recordings"
        )
    (out / f"verdict-{part}.json").write_text(json.dumps(got, indent=1, default=float))
    return got


# ---------------------------------------------------------------- made-up whales


def made_whale(rng, arrive, delay=0.0, pause=0.0, wobble=0.035, drift=0.012, dur=64.0):
    """Click times. After a shot arrives at the whale, its next click comes `delay` s later than it would have."""
    b, t, d, out, k = rng.uniform(0.5, 1.2), rng.uniform(0, 1), 0.0, [], 0
    while t < dur:
        out.append(t)
        d = 0.97 * d + rng.normal(0, drift)
        n = t + b * np.exp(d + rng.normal(0, wobble)) + (rng.uniform(1.5, 6) if rng.random() < 0.02 else 0.0)
        while k < len(arrive) and arrive[k] < n:
            if arrive[k] >= t:
                n += delay + (rng.uniform(1.5, 5) if rng.random() < pause else 0.0)
            k += 1
        t = n
    return np.array(out)


def made_sound(rng, whales, guns, snr=26.0, shot_db=14.0, rate=50000, dur=64.32):
    """Sea noise that falls with frequency, clicks with pulses and a surface echo, shots with a long tail."""
    n = int(dur * rate)
    hz = np.fft.rfftfreq(n, 1 / rate)
    spec = (rng.normal(size=len(hz)) + 1j * rng.normal(size=len(hz))) / np.maximum(hz, 20) ** 0.8
    x = np.fft.irfft(spec, n)
    level = np.std(np.fft.irfft((np.abs(hz - 10000) < 6000) * spec, n))
    low = np.std(np.fft.irfft(((hz > 40) & (hz < 160)) * spec, n))
    s = np.arange(int(0.0012 * rate)) / rate
    pulse = np.sin(2 * np.pi * 9000 * s) * np.exp(-s / 0.0003)
    for tc, db in whales:
        gap, echo = rng.uniform(0.005, 0.008), rng.uniform(0.02, 1.5)
        for c in tc:
            a = level * 10 ** ((snr + db + rng.normal(0, 3)) / 20)
            for lag, g in ((0, 1.0), (gap, 0.5), (2 * gap, 0.2), (echo, 0.25), (echo + gap, 0.12)):
                i = int((c + lag) * rate)
                if i + len(pulse) < n:
                    x[i : i + len(pulse)] += a * g * pulse
    for s0 in guns:
        i = int(s0 * rate)
        if 0 <= i < n - rate // 10:
            m = min(int(4 * rate), n - i)
            burst = np.fft.irfft(np.fft.rfft(rng.normal(size=m)) * (np.fft.rfftfreq(m, 1 / rate) < 250), m)
            x[i : i + m] += low * 10 ** (shot_db / 20) * burst / burst.std() * np.exp(-np.arange(m) / rate / 0.8)
    return x


def made_shots(rng):
    period = rng.uniform(8, 13)
    guns = rng.uniform(0, period) + np.cumsum(np.r_[0, rng.normal(period, 0.06, 9)])
    return guns[guns < 64], period


def made_study(job):
    """A whole study from click times alone: does the rule say yes when nothing happens, and what does it find otherwise?"""
    seed, n, delay, pause, rhythm = job
    rng = np.random.default_rng([SEED, seed])
    got = {}
    for heard in (True, False):
        rows = []
        while len(rows) < n:
            guns, period = made_shots(rng)
            arrive = np.r_[guns[0] - 2 * period, guns[0] - period, guns] + rng.uniform(0, 8)
            tc = made_whale(rng, arrive, delay * heard, pause * heard)
            if rhythm:  # a slow swing of the whale's own pace
                tc = tc + 0.03 * np.sin(2 * np.pi * tc / rng.uniform(7, 14) + rng.uniform(0, 6))
            tc = tc[rng.random(len(tc)) > 0.03] + 0
            r = react(tc, guns, period) if good_train(tc) else None
            if r:
                rows.append(r)
        got[heard] = rows
    out = []
    for col in (0, 1):
        a, b = ([((r[1], r[2]) if col else (r[0], 1)) + (f"{h}{i // 8}",) for i, r in enumerate(got[h])] for h in (True, False))
        v, e = excess(a, b)
        out.append(v / e)
    return out


def self_test(studies, files, workers):
    rng = np.random.default_rng(SEED)
    # the chain on made-up sound: shots, whale, and no shots where there are none
    for k in range(6):
        guns, period = made_shots(rng)
        tc = made_whale(rng, guns)
        with_shots, _ = measure(made_sound(rng, [(tc, 0.0)], guns), 50000)
        without, _ = measure(made_sound(rng, [(tc, 0.0)], []), 50000)
        assert "tc" not in measure(made_sound(rng, [], guns), 50000)[0]
        assert has_shots(with_shots) and abs(with_shots["period"] / period - 1) < 0.02, with_shots["clear"]
        assert not has_shots(without) and without["clear"] < NO_SHOTS, without["clear"]
        for r in (with_shots, without):
            found = np.mean([np.min(np.abs(np.array(r["tc"]) - c)) < 0.004 for c in tc if EDGE[0] < c < 63])
            assert is_whale(r) and found > 0.8 and r["leak"] < LEAK, (found, r["leak"])
    # a train of the right clicks survives being laid into other sound, and a missed click is not a pause
    env = np.abs(rng.normal(size=262144)) + 0.5
    t = (np.arange(262144) + 0.5) * 64.32 / 262144
    tc = made_whale(rng, [])
    found = find_whale(*clicks(t, lay(env, t, tc, np.full(len(tc), 20.0))), 0)[0]
    assert np.mean([np.min(np.abs(found - c)) < 0.003 for c in tc]) > 0.9
    # peaks at random are no whale, nor is a machine
    jumbles = [find_whale(np.sort(rng.uniform(0, 64, n)), rng.uniform(8, 20, n), k) for k, n in enumerate((60, 120, 200, 300, 400, 500) * 5)]
    assert not any(jumbles), sum(j is not None for j in jumbles)
    assert find_whale(np.arange(0, 64, 1.016), np.full(63, 20.0), 0) is None
    steady = np.arange(0, 60, 0.8) + rng.normal(0, 0.01, 75)
    assert len(beat(np.delete(steady, [20, 40]))[2]) == 0 and len(beat(np.delete(steady, [20, 21, 22]))[2]) == 1
    print("the chain finds shots and clicks, and no shots where there are none")
    with concurrent.futures.ProcessPoolExecutor(workers) as pool:
        for name, *case in (
            ("nothing happens", 0.0, 0.0, False),
            ("nothing, but the whales swing by themselves", 0.0, 0.0, True),
            ("next click 20 ms later", 0.02, 0.0, False),
            ("next click 50 ms later", 0.05, 0.0, False),
            ("a pause after one shot in ten", 0.0, 0.1, False),
        ):
            z = np.array(list(pool.map(made_study, [(i, files, *case) for i in range(studies)])))
            print(
                f"{name}: delay says yes in {100 * np.mean(z[:, 0] > Z):.0f}% of {studies} studies of {files} recordings (mean z {z[:, 0].mean():+.1f}), pause in {100 * np.mean(z[:, 1] > Z):.0f}% ({z[:, 1].mean():+.1f})",
                flush=True,
            )


if __name__ == "__main__":
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--self-test", action="store_true")
    a.add_argument("--studies", type=int, default=40, help="made-up studies of each kind")
    a.add_argument("--files", type=int, default=1000, help="recordings in a made-up study, on each side")
    a.add_argument("--scan", nargs=2, metavar=("PART", "OUT"))
    a.add_argument("--score", nargs="+", metavar="OUT")
    a.add_argument("--workers", type=int, default=5)
    o = a.parse_args()
    if o.self_test:
        self_test(o.studies, o.files, o.workers)
    elif o.scan:
        scan(*o.scan, o.workers)
    elif o.score:
        score(*o.score[:2], workers=o.workers)
    else:
        sys.exit(a.format_help())
