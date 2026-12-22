"""Sperm whale click trains on the two hydrophones of OOI Oregon Offshore (HYDBBA105 and HYDBBA110, 64 kHz). No command line.

read() streams one five-minute file, hear() finds clicks and drops the package's sonar pings, delays() matches them on the
other hydrophone, chains() links them into trains, whales() says which trains are whales. README.md gives every rule in words.
Needs numpy, scipy, numba and obspy. Sound is kept in memory only.
"""

import io
import re
import time
import urllib.error
import urllib.request

import numba
import numpy as np
from scipy import ndimage, signal

ROOT = "https://rawdata.oceanobservatories.org/files/CE04OSBP/LJ01C/"
FS = 64000
BAND, LOUD, MOST = (3000.0, 8000.0), 3.3, 2500  # Hz; click over the median envelope; clicks kept in a file
MATCH = 0.4  # least match of a click's wave on the other hydrophone
ONE, TWO, ROUGH = 25.0, 50.0, 120.0  # scores a train needs: on one hydrophone, on both, on both with uneven intervals
UNEVEN, MACHINE, THIN, TILT, DROP = 0.05, 0.002, 2.5, 3.0, -4.0  # see whale()
KNOCK, KNOCKS, SURE = 0.31, 200.0, 1000.0  # ms, delay of the package's knocking; score that shows it; score that outweighs it
REPEAT, REACH = 2.76, (-0.45, 0.95)  # ms: the ping repeats itself; delays a whale can have
APART, ECHO = 0.03, 0.5  # ms between two whales; share of repeated clicks that makes a train an echo
SHORT, LONG, REST, FOUND = 0.28, 1.7, 4.0, 0.85  # s: shortest and longest interval, longest gap; chance to hear a click


# ---------------------------------------------------------------- reading


def get(path, tries=6):
    for k in range(tries):
        try:
            with urllib.request.urlopen(ROOT + path, timeout=180) as f:
                return f.read()
        except urllib.error.HTTPError as e:
            if e.code == 404 or k == tries - 1:
                raise
        except OSError:
            if k == tries - 1:
                raise
        time.sleep(2**k)


def read(unit, date, minute):
    """Samples of the file that starts at this minute, and how many seconds after it they begin. None if there is no file.
    Time stamps inside a file are rounded to 10 ms while the samples run on, so the packets are joined, not placed."""
    import obspy

    day = f"HYDBBA{unit}/{date.replace('-', '/')}/"
    try:
        page = get(day).decode()
    except urllib.error.HTTPError:
        return None
    names = [x.replace("%3A", ":").removeprefix("./") for x in re.findall(r'href="([^"]*mseed)"', page)]
    names = [x for x in names if f"T{minute}:" in x]
    if not names:
        return None
    parts = obspy.read(io.BytesIO(get(day + names[-1])))
    x = np.concatenate([p.data for p in parts]).astype("f4")
    return x - np.median(x), float(parts[0].stats.starttime - obspy.UTCDateTime(f"{date}T{minute}:00"))


def line_up(y, late):
    """Move the second hydrophone's samples when its file starts a lost packet (0.25 s) later or earlier than the first's."""
    n = round(abs(late) * FS)
    if abs(late) <= 0.02:
        return y
    return np.r_[np.zeros(n, "f4"), y] if late > 0 else y[n:]


# ---------------------------------------------------------------- clicks


def analytic(x, lo, hi, edge=300.0):
    """The band as a complex signal, evened out by the file's own median spectrum."""
    n = len(x)
    f = np.fft.rfftfreq(n, 1 / FS)
    at, power = signal.welch(x, FS, nperseg=2048, average="median")
    keep = np.clip((f - lo + edge) / edge, 0, 1) * np.clip((hi + edge - f) / edge, 0, 1)
    keep = keep / np.sqrt(np.interp(f, at, ndimage.median_filter(power, 5)) + 1e-12)
    full = np.zeros(n, "c8")
    full[: len(f)] = np.fft.rfft(x) * keep * 2
    return np.fft.ifft(full).astype("c8")


def peaks(a, least, most):
    """Samples and levels (dB over the median envelope) of peaks that are the largest within 5 ms."""
    e = ndimage.uniform_filter1d(np.abs(a), 17)
    b = 2 * FS
    floor = np.median(e[: len(e) // b * b : 16].reshape(-1, b // 16), 1)
    floor = ndimage.median_filter(floor, 5, mode="nearest")
    e /= np.interp(np.arange(len(e)), np.arange(len(floor)) * b + b / 2, floor).astype("f4")
    i = np.flatnonzero((e >= least) & (e == ndimage.maximum_filter1d(e, 2 * int(0.005 * FS) + 1)))
    if len(i) > most:
        i = np.sort(i[np.argsort(e[i])[-most:]])
    return i, 20 * np.log10(e[i])


@numba.njit(cache=True)
def fold(t, periods, width):
    best, period, phase = 0, 0.0, 0.0
    for p in periods:
        n = int(p / width) + 1
        h = np.zeros(n + 1, np.int64)
        for s in t:
            h[int((s % p) / width)] += 1
        for q in range(n):
            c = h[q] + h[(q + 1) % n]
            if c > best:
                best, period, phase = c, p, (q + 1) * width
    return best, period, phase


def beat(t, seconds):
    """The strictest period between 1.42 and 1.46 s: share of its beats that have a pulse, period, phase."""
    if len(t) < 20:
        return 0.0, 0.0, 0.0
    n, p, phase = fold(t, np.arange(1.42, 1.46, 8e-6), 0.002)
    return n * p / seconds, p, phase


def off(t, p, phase):
    return (t - phase + p / 2) % p - p / 2


def hear(x):
    """Click times (s) and levels, the band signal, and (period, phase) of the strongest sonar ping or None. The pings are found
    above 26 kHz, where these whales have little sound; clicks from 7 ms before to 13 ms after a ping are dropped, and so are
    clicks that keep a strict period of their own."""
    seconds = len(x) / FS
    high = peaks(analytic(x, 26500.0, 30500.0), 5.0, 1500)[0] / FS
    a = analytic(x, *BAND)
    i, level = peaks(a, LOUD, MOST)
    t, keep, ping = i / FS, np.ones(len(i), bool), None
    for _ in range(4):  # the package sends more than one pulse per cycle
        s, p, phase = beat(high, seconds)
        if s < 0.35:
            break
        ping = ping or (p, phase)
        high = high[np.abs(off(high, p, phase)) >= 0.004]
        keep &= np.abs(off(t, p, phase) - 0.003) >= 0.010
    for _ in range(4):
        s, p, phase = beat(t[keep], seconds)
        if s < 0.25:
            break
        keep &= np.abs(off(t, p, phase)) >= 0.004
    return t[keep], level[keep], a, ping


def spectra(x, t):
    """Each click and the noise 10 ms before it, in 2 kHz bands from 2 to 28 kHz, half dB."""
    w, f = np.hanning(256), np.fft.rfftfreq(256, 1 / FS)
    bands = np.array([(f >= a) & (f < a + 2000) for a in range(2000, 30000, 2000)], float).T
    out, p = np.zeros((len(t), 2, bands.shape[1]), "u1"), np.pad(x, (1000, 1000))
    for q, s in enumerate(t):
        i = int(s * FS) + 1000
        for k, j in ((0, i - 96), (1, i - 900)):
            out[q, k] = np.clip(20 * np.log10(np.abs(np.fft.rfft(p[j : j + 256] * w)) ** 2 @ bands + 1), 0, 255)
    return out


def delays(t, a, b, before=0.001, after=0.004, reach=0.015):
    """For each click on a, the delay (ms) of the best match of its wave on b, and the match from 0 to 1."""
    n0, n1, r = int(before * FS), int(after * FS), int(reach * FS)
    a, b, one = a.real, b.real, np.ones(n0 + n1)
    out = np.full((len(t), 2), np.nan)
    for q, s in enumerate(t):
        i = int(round(s * FS))
        if i - n0 - r < 0 or i + n1 + r >= min(len(a), len(b)):
            continue
        u, v = a[i - n0 : i + n1], b[i - n0 - r : i + n1 + r]
        c = signal.fftconvolve(v, u[::-1], "valid") / np.sqrt((u @ u) * np.convolve(v * v, one, "valid") + 1e-9)
        j, d = int(np.argmax(np.abs(c))), 0.0
        if 0 < j < len(c) - 1:
            y = np.abs(c[j - 1 : j + 2])
            bend = y[0] - 2 * y[1] + y[2]
            d = 0.5 * (y[0] - y[2]) / bend if bend < 0 else 0.0
        out[q] = (j + d - r) / FS * 1000, abs(c[j])
    return out


def clock(ping, x, y):
    """The shift between the two recordings, as a line through the delays of the pings. None if it cannot be drawn."""
    if ping is None:
        return None
    t = np.arange(ping[1], len(x) / FS, ping[0])
    got = delays(t, analytic(x, 8000.0, 24000.0), analytic(y, 8000.0, 24000.0), 0.004, 0.012)
    return line(np.column_stack([t, got]).astype("f4"))


def line(pings):
    """The ping repeats itself every 2.76 ms, so its best match may be one repeat off: take the repeat that matches best."""
    t, z, match = pings[pings[:, 2] > 0.3].astype(float).T
    best = None
    for m in np.unique(np.round(z * 10) / 10):
        q = np.abs(z - m) < 0.15
        if q.sum() >= 15 and (best is None or match[q].mean() > best[0]):
            best = match[q].mean(), q
    if best is None:
        return None
    t, z = t[best[1]], z[best[1]]
    for _ in range(4):
        c = np.polyfit(t, z, 1)
        e = z - np.polyval(c, t)
        k = np.abs(e) < max(3 * 1.48 * np.median(np.abs(e)), 0.002)
        t, z = t[k], z[k]
    return c


# ---------------------------------------------------------------- trains


@numba.njit(cache=True)
def mix(d, near, far, share):
    a, b = (1 - share) * np.exp(-0.5 * (d / near) ** 2) / near, share * np.exp(-0.5 * (d / far) ** 2) / far
    return (a + b) / 2.5066


@numba.njit(cache=True)
def link(t, level, delay, two, rate, usual, low, used):
    """The best chain. A link (i, j, m) says that j is the m-th click after i. It gains the log of how much better 'the next click of
    this whale' explains click j than the usual rate, levels and delays of clicks do."""
    n = len(t)
    first = np.zeros(n + 1, np.int64)
    I = []
    J = []
    M = []
    for j in range(n):
        first[j] = len(I)
        if used[j]:
            continue
        for i in range(j - 1, -1, -1):
            dt = t[j] - t[i]
            if dt > REST:
                break
            if used[i]:
                continue
            for m in (1, 2, 3):
                if SHORT <= dt / m <= LONG:
                    I.append(i)
                    J.append(j)
                    M.append(m)
    N = len(I)
    first[n] = N
    score, prev, best, at = np.zeros(N), np.full(N, -1), 0.0, -1
    for k in range(N):
        i, j, m = I[k], J[k], M[k]
        dt = t[j] - t[i]
        g = np.log(mix(level[j] - level[i], 3.0, 9.0, 0.1) / usual[int(level[j] - low)])
        if two:
            g += np.log(mix(delay[j] - delay[i], 0.012 * max(1.0, dt) ** 0.5, 0.08, 0.05) * 30.0)
        g += np.log(FOUND) + (m - 1) * np.log(1 - FOUND) - np.log(rate[j])
        b, back = g + np.log(1 / (LONG - SHORT) / m) - 2.0, -1  # a start: any interval, at a price
        for h in range(first[i], first[i + 1]):
            d = np.log((dt / m) / ((t[i] - t[I[h]]) / M[h]))
            if abs(d) < 0.4:
                v = score[h] + g + np.log(mix(d, 0.05, 0.15, 0.1) / dt)
                if v > b:
                    b, back = v, h
        score[k], prev[k] = b, back
        if b > best:
            best, at = b, k
    path = []
    if at >= 0:
        path.append(J[at])
        while at >= 0:
            path.append(I[at])
            at = prev[at]
    return best, path


def chains(t, level, delay=None, price=TWO, most=20):
    """(score, clicks) of the trains, best first, each of ten clicks or more. A train takes its clicks and all within 12 ms."""
    if len(t) < 10:
        return []
    near = np.searchsorted(t, t + 10) - np.searchsorted(t, t - 10)
    low = level.min()
    bins = int(level.max() - low) + 1
    usual = np.bincount((level - low).astype(int), minlength=bins).astype(float)
    usual = ndimage.gaussian_filter1d(usual, 1.5, mode="nearest") + 0.5
    usual /= usual.sum()
    used = np.zeros(len(t), bool) if delay is None else ~np.isfinite(delay)
    out = []
    for _ in range(most):
        two = delay is not None
        s, p = link(t, level, delay if two else t, two, np.maximum(near / 20.0, 0.15), usual, low, used)
        p = np.array(p[::-1], int)
        if s < price or len(p) < 10:
            break
        out.append((s, p))
        for k in p:
            used[np.abs(t - t[k]) < 0.012] = True
    return out


def steady(t):
    """Median change of the interval from one click to the next, as a share."""
    x = np.diff(t)
    d = np.abs(np.diff(np.log(x)))
    d = d[d < 0.3]
    return float(np.median(d)) if len(d) > 4 else 0.0


def whale(t, spec, thin=False):
    """Is a train a sperm whale's? Its intervals change by 0.2 to 5% from one to the next (or by more, if `thin`: a high score and few clicks at its delay),
    its clicks stand out by 3 dB more at 4 to 10 kHz than at 18 to 26 kHz, and at most 4 dB less at 6 to 8 kHz than at 4 to 6 kHz."""
    s = spec.astype(float) / 2
    s = np.median(s[:, 0], 0) - np.median(s[:, 1], 0)
    even = MACHINE < steady(t) and (steady(t) < UNEVEN or thin)
    return bool(even and s[1:4].mean() - s[8:12].mean() >= TILT and s[2] - s[1] >= DROP)


def whales(t, level, spec, got, fit):
    """Trains on both hydrophones: a list of dicts, and whether the package's knocking is there."""
    z = got[:, 0] - (np.polyval(fit, t) if fit is not None else 0)
    ok, out = got[:, 1] >= MATCH, []
    for s, p in chains(t, level, np.where(ok, z, np.nan)):
        k = ok & (t >= t[p[0]]) & (t <= t[p[-1]])
        mine = np.interp(t[k], t[p], ndimage.median_filter(z[p], 9, mode="nearest"))
        few = (np.abs(z[k] - mine) < 0.03).sum() / (t[p[-1]] - t[p[0]]) <= THIN
        thin = fit is not None and s >= ROUGH and few
        out.append(dict(score=s, t=t[p], delay=z[p], level=level[p], whale=whale(t[p], spec[p], thin)))
    if fit is None or not out:
        return out, False
    m = float(np.median(np.concatenate([x["delay"] for x in out if x["whale"]] or [[0.0]])))
    for step in (-REPEAT, REPEAT):
        if not REACH[0] <= m <= REACH[1] and REACH[0] <= m + step <= REACH[1]:
            for x in out:
                x["delay"] = x["delay"] + step
            break
    here = [abs(np.median(x["delay"]) - KNOCK) < 0.05 for x in out]
    uneven = [steady(x["t"]) >= UNEVEN for x in out]
    knocking = any(h and u and x["score"] >= KNOCKS for h, u, x in zip(here, uneven, out))
    for h, u, x in zip(here, uneven, out):
        if h and (u or knocking and x["score"] < SURE):
            x["whale"] = False
    return out, knocking


def share(a, b, sign):
    """Largest share of a's clicks with a partner in b 5 to 790 ms later (sign 1) or earlier (-1), at one lag drifting by up to 2 ms/s."""
    if min(len(a), len(b)) < 8:
        return 0.0
    d = sign * (b[None] - a[:, None])
    i, j = np.nonzero((d > 0.005) & (d < 0.79))
    if not len(i):
        return 0.0
    d, at, most = d[i, j], a[i] - a.mean(), 0
    for v in np.arange(-2, 2.01, 0.2) / 1000:
        x = np.sort(d - v * at)
        most = max(most, int((np.searchsorted(x, x + 0.004, "right") - np.arange(len(x))).max()))
    return most / len(a)


def minutes(trains, seconds):
    """Whales at different delays in each whole minute. A train counts with ten clicks in it, unless it repeats a better one."""
    out = []
    for m in range(int(seconds // 60)):
        kept = []
        for x in sorted((x for x in trains if x["whale"]), key=lambda x: -x["score"]):
            k = (x["t"] >= 60 * m) & (x["t"] < 60 * m + 60)
            a = x["t"][k]
            if len(a) >= 10 and not any(max(share(a, b, -1), share(b, a, 1)) >= ECHO for _, b in kept):
                kept.append((float(np.median(x["delay"][k])), a))
        n, last = 0, -np.inf
        for z in sorted(z for z, _ in kept):
            if z - last >= APART:
                n, last = n + 1, z
        out.append(n)
    return out


def slot(date, minute):
    """One five-minute file of each hydrophone: a row of files.csv."""
    first, second = read(105, date, minute), read(110, date, minute)
    if first is None or second is None:
        return None
    x, y = first[0], line_up(second[0], second[1] - first[1])
    t, level, a, ping = hear(x)
    spec = spectra(x, t)
    t, level = t.astype("f4").astype(float), level.astype("f4").astype(float)
    alone = [p for s, p in chains(t, level, price=8.0, most=5) if s >= ONE and whale(t[p], spec[p])]
    got = delays(t, a, analytic(y, *BAND)).astype("f4").astype(float)
    trains, knocking = whales(t, level, spec, got, clock(ping, x, y))
    n = minutes(trains, len(x) / FS)
    return dict(
        alone=int(bool(alone)),
        knocking=int(knocking),
        whale=int(any(x["whale"] for x in trains)),
        minutes=len(n),
        whale_minutes=sum(v >= 1 for v in n),
        two_plus=sum(v >= 2 for v in n),
        most=max(n, default=0),
    )
