#!/usr/bin/env python3
"""Calls and their depth lines from one microphone on the seabed.

Reads the 10 kHz PIPAN recordings (NOAA PIFSC, doi 10.25921/Z787-9Y54) from the
public NOAA bucket, finds isolated codas and follows the echo off the sea surface.
Prints counts only. One JSON file per recording goes to the output directory.

    python3 scan.py OUT PROCESSES SECONDS deployment [deployment ...]
"""
import datetime, io, json, os, re, struct, sys, time, urllib.parse, urllib.request
import numpy as np, soundfile as sf
from multiprocessing import Pool
from numba import njit
from scipy.signal import butter, sosfilt

BUCKET = "https://storage.googleapis.com/noaa-passive-bioacoustic/"
FS = 10000
BLOCK = 2250 * FS                 # decode in pieces of 37.5 min
BAND = butter(4, [1800, 4800], btype="band", fs=FS, output="sos")
# clicks
CLICK_DB, NEAR = 10.0, 60         # dB over the running median, 6 ms
# codas
LOW_DB, MID_DB = 16.0, 17.0       # each click, median click
GAP, QUIET, DROP, SPREAD = .55, .60, 10.0, 4.5
MIN_CLICKS, MAX_CLICKS, MAX_MEDIAN_GAP, MIN_MEDIAN_GAP = 5, 20, .30, .05
JUMP, TAIL = .35, .12
# echo of the sea surface
BIN = .002                        # s
LAGS, FIRST = 600, 15             # up to 1.2 s, from 30 ms
SPEEDS = np.round(np.arange(-2.5, 2.501, .1), 2)   # ms of delay per s
FOLLOW_DB, OWN_DB, CAP = 14.0, 8.0, 12.0
WINDOW, REACH = (3.0, 60.0), 75.0
OWN_Z = 3.5
MAX_FOLLOW = 250
# ordinary clicking, for comparison: two fixed minutes in every 37.5
MINUTES, LEAST = (600.0, 1500.0), 25
KEEP = os.environ.get("KEEP")     # directory for the sound around calls with a depth line, never published


# ---------------------------------------------------------------- the archive
def get(url, first=None):
    for k in range(5):
        try:
            r = urllib.request.Request(url, headers={"Range": f"bytes=0-{first - 1}"} if first else {})
            return urllib.request.urlopen(r, timeout=180).read()
        except Exception as e:
            err = e; time.sleep(1 + 2 * k)
    raise err


def listing(prefix):
    out, marker = [], ""
    while True:
        q = urllib.parse.urlencode({"prefix": prefix, "marker": marker, "max-keys": 1000})
        x = get(BUCKET + "?" + q).decode()
        k = re.findall(r"<Key>(.*?)</Key>.*?<Size>(\d+)</Size>", x, re.S)
        out += [(a, int(b)) for a, b in k]
        if "<IsTruncated>true" not in x or not k:
            return out
        marker = k[-1][0]


def timetable(b):
    """Start (s of the file) and UTC start of every raw piece, and the depth of the recorder (m),
    from the HARP header kept in the FLAC."""
    i, last = 4, False
    while not last and i + 4 <= len(b):
        last, kind, n = bool(b[i] & 128), b[i] & 127, int.from_bytes(b[i + 1:i + 4], "big")
        d = b[i + 4:i + 4 + n]; i += 4 + n
        if kind != 2 or d[:4] != b"riff" or d[4:8] != b"harp":
            continue
        h, rows, at = d[12:], [], 0.
        for k in range(struct.unpack("<H", h[36:38])[0]):
            r = h[56 + 32 * k:88 + 32 * k]
            if len(r) < 32: break
            y, mo, da, hh, mi, ss, ms = struct.unpack("<6BH", r[:8])
            _, size, _, rate = struct.unpack("<4I", r[8:24])
            t = datetime.datetime(2000 + y, mo, da, hh, mi, ss, tzinfo=datetime.timezone.utc).timestamp() + ms / 1e3
            rows.append((at, t)); at += size / 2 / rate
        return np.array(rows), struct.unpack("<h", h[46:48])[0]
    return None, None


def pieces(b):
    with sf.SoundFile(io.BytesIO(b)) as h:
        if h.samplerate != FS: raise ValueError(f"rate {h.samplerate}")
        for x in h.blocks(blocksize=BLOCK, dtype="float32", always_2d=True): yield x[:, 0]


# ---------------------------------------------------------------- clicks
@njit(fastmath=True)
def smooth_energy(y, n):
    N = len(y); out = np.empty(N, np.float32); s = 0.; h = n // 2
    for i in range(min(h, N)): s += y[i] * y[i]
    for i in range(N):
        if i + h < N: s += y[i + h] * y[i + h]
        if i - (n - h) >= 0: s -= y[i - (n - h)] * y[i - (n - h)]
        out[i] = s / n
    return out


@njit(fastmath=True)
def peaks(e, m, hop, ratio, w):
    out = []; lev = []; M = len(m); last = -10 * w
    for i in range(1, len(e) - 1):
        a = e[i]
        if a < e[i - 1] or a <= e[i + 1]: continue
        k = i / hop; j = int(k); nb = m[j] if j + 1 >= M else m[j] + (m[j + 1] - m[j]) * (k - j)
        if a < ratio * nb: continue
        if e[max(0, i - w):i + w + 1].max() > a: continue
        if i - last > w: out.append(i); lev.append(a / nb); last = i
    return np.array(out, np.int64), np.array(lev, np.float64)


def clicks(y):
    """Times (s) and levels (dB over the median energy within 1 s) of short sounds."""
    e = smooth_energy(y, 6); hop = 2500; c = np.arange(0, len(e), hop); m = np.empty(len(c))
    for k, i in enumerate(c): m[k] = np.median(e[max(0, i - FS):i + FS:14])
    p, r = peaks(e, np.maximum(m, 1e-20), hop, 10 ** (CLICK_DB / 10), NEAR)
    return p / FS, 10 * np.log10(r + 1e-12)


# ---------------------------------------------------------------- codas
def even(T):
    """Neighbouring gaps change by less than a third, with one jump allowed."""
    return np.sort(np.abs(np.diff(np.log(np.diff(T)))))[:-1].max() < JUMP


def codas(t, s):
    k = s >= LOW_DB; T, S, out = t[k], s[k], []
    if len(T) < MIN_CLICKS: return out
    for q in np.split(np.arange(len(T)), np.flatnonzero(np.diff(T) > GAP) + 1):
        if not MIN_CLICKS <= len(q) <= 120: continue
        lev = np.median(np.sort(S[q])[-4:]); keep = []
        for i in q[S[q] >= lev - DROP]:                 # one click per 30 ms, the louder
            if keep and T[i] - T[keep[-1]] < .03:
                if S[i] > S[keep[-1]]: keep[-1] = i
            else: keep.append(i)
        m = np.array(keep)
        if not MIN_CLICKS <= len(m) <= MAX_CLICKS: continue
        g = np.diff(T[m])
        if g.max() > GAP or not MIN_MEDIAN_GAP <= np.median(g) <= MAX_MEDIAN_GAP: continue
        a = (T >= T[m[0]] - QUIET) & (T < T[m[0]] - .03); b = (T <= T[m[-1]] + QUIET) & (T > T[m[-1]] + .03)
        if (S[a | b] >= lev - DROP).any() or S[m].std() > SPREAD or np.median(S[m]) < MID_DB or not even(T[m]): continue
        out.append((T[m], S[m]))
    return out


def tail(y, T):
    """Energy 2 to 10 ms after the main pulse, over the main pulse: whale clicks have more than one pulse."""
    W = []
    for u in T:
        i = int(round(u * FS)); j = max(0, i - 20) + int(np.argmax(np.abs(y[max(0, i - 20):i + 20])))
        if j >= 100 and j + 130 <= len(y): W.append(y[j - 100:j + 130] / np.abs(y[j]))
    if len(W) < 3: return np.nan
    E = np.array(W, float) ** 2; m = E.mean(0) - np.median(E[:, :60], 1).mean() / .455
    return float((m[120:200].sum() + m[70:80].sum()) / m[90:111].sum())


# ---------------------------------------------------------------- depth lines
def levels(y):
    """Energy in 2 ms bins, dB over the median of its 2 s."""
    n = int(BIN * FS); m = len(y) // n; E = (y[:m * n].astype("f8") ** 2).reshape(m, n).mean(1); b = 1000
    k = max(1, m // b); c = np.array([np.median(E[i * b:(i + 1) * b if i < k - 1 else m]) for i in range(k)])
    return 10 * np.log10(E / np.interp(np.arange(m), (np.arange(k) + .5) * b, np.maximum(c, 1e-20)) + 1e-3)


@njit
def rows(L, T, S, ct, cs, sign):
    """Level against delay after each click, minus the level around it. Bins near other clicks
    are left out. sign = -1 looks before the click, where no echo can be."""
    n = len(L); R = np.full((len(T), LAGS), np.nan); full = LAGS + 26
    for q in range(len(T)):
        raw = np.full(full, np.nan); i0 = int(round(T[q] / BIN))
        for j in range(full):
            i = i0 + sign * j
            if 0 <= i < n: raw[j] = min(L[i], CAP)
        for a in range(len(ct)):
            d = (ct[a] - T[q]) * sign
            if d < -.04 or d > full * BIN + .04 or abs(d) < .004 or cs[a] < S[q] - OWN_DB: continue
            k = int(round(d / BIN)); lo, hi = (k - 3, k + 16) if sign > 0 else (k - 16, k + 3)
            for j in range(max(0, lo), min(full, hi)): raw[j] = np.nan
        for j in range(FIRST, LAGS):
            c = b = 0.; nc = nb = 0
            for k in range(j - 1, j + 2):
                if raw[k] == raw[k]: c += raw[k]; nc += 1
            for k in range(max(5, j - 16), j - 4):
                if raw[k] == raw[k]: b += raw[k]; nb += 1
            for k in range(j + 14, j + 26):
                if raw[k] == raw[k]: b += raw[k]; nb += 1
            if nc >= 2 and nb >= 8: R[q, j] = c / nc - b / nb
    return R


@njit
def score(R, dt, V, least):
    """Mean over clicks along delay = d0 + v dt, in units of its chance spread."""
    n, m = R.shape; S = np.full((len(V), m), np.nan); s2 = 0.; c = 0
    for q in range(n):
        for j in range(FIRST, m):
            if R[q, j] == R[q, j]: s2 += R[q, j] ** 2; c += 1
    sd = np.sqrt(s2 / max(c, 1))
    for a in range(len(V)):
        for j in range(FIRST, m):
            x = 0.; w = 0
            for q in range(n):
                k = j + int(round(V[a] * dt[q] / (BIN * 1e3)))
                if FIRST <= k < m and R[q, k] == R[q, k]: x += R[q, k]; w += 1
            if w >= 3 and w >= least * n: S[a, j] = x / np.sqrt(w) / sd
    return S


def line(L, t, s, T, S, U, c, cS, uc, sign):
    """The caller's echo at the call and the line it follows before and after. Times are in s of
    the excerpt, U are the clock times of the clicks T, uc that of the call c."""
    tc = c.mean(); o = {}
    k = (t > c[0] - 1.5) & (t < c[-1] + 1.5)
    z = score(rows(L, c, cS, t[k], s[k], sign), c - tc, np.zeros(1), .4)[0]
    if not np.isfinite(z).any(): return o
    o["z0"], o["d0"] = round(float(np.nanmax(z)), 2), int(np.nanargmax(z)) * 2
    own = np.fmax(z, np.fmax(np.r_[np.nan, z[:-1]], np.r_[z[1:], np.nan]))
    for lab, a, b in (("after", WINDOW[0], WINDOW[1]), ("before", -WINDOW[1], -WINDOW[0])):
        q = np.flatnonzero((U - uc >= a) & (U - uc <= b)); r = dict(n=int(len(q))); o[lab] = r
        if len(q) < 5: continue
        if len(q) > MAX_FOLLOW: q = q[np.linspace(0, len(q) - 1, MAX_FOLLOW).astype(int)]
        dt = U[q] - uc; r["span"] = [round(float(np.percentile(dt, p)), 1) for p in (10, 90)]
        k = (t > T[q[0]] - 1.5) & (t < T[q[-1]] + 1.5)
        J = np.where(own[None] >= OWN_Z, score(rows(L, T[q], S[q], t[k], s[k], sign), dt, SPEEDS, .3), np.nan)
        if not np.isfinite(J).any(): continue
        i, j = np.unravel_index(np.nanargmax(J), J.shape); top = np.nanmax(J, 1) >= J[i, j] - 2
        r.update(v=float(SPEEDS[i]), d=int(j) * 2, z=round(float(J[i, j]), 2), own=round(float(own[j]), 2),
                 range=[float(SPEEDS[top].min()), float(SPEEDS[top].max())])
    return o


def anyone(L, t, s, T, S, U, sign):
    """The strongest line of a minute of ordinary clicking, whoever makes it."""
    q = np.arange(len(T)) if len(T) <= MAX_FOLLOW else np.linspace(0, len(T) - 1, MAX_FOLLOW).astype(int)
    Z = score(rows(L, T[q], S[q], t, s, sign), U[q] - U.mean(), SPEEDS, .3)
    if not np.isfinite(Z).any(): return {}
    i, j = np.unravel_index(np.nanargmax(Z), Z.shape)
    return dict(v=float(SPEEDS[i]), d=int(j) * 2, z=round(float(Z[i, j]), 2), n=int(len(T)))


# ---------------------------------------------------------------- one recording
def recording(job):
    name, out = job; f = os.path.join(out, os.path.basename(name).split(".")[0] + ".json")
    if os.path.exists(f): return 0., 0, 0, ""
    try:
        b = get(BUCKET + urllib.parse.quote(name)); tab, depth = timetable(b); at = 0; R = []; O = []; nclick = 0
        for x in pieces(b):
            if len(x) < 10 * FS: at += len(x); continue
            y = sosfilt(BAND, x).astype("f4"); t, s = clicks(y); nclick += len(t); base = at / FS; at += len(x)
            off = np.array([0.]) if tab is None else tab[:, 0] - base
            clock = (lambda u: np.asarray(u) + base) if tab is None else (
                lambda u, off=off: tab[np.clip(np.searchsorted(off, u, side="right") - 1, 0, len(off) - 1), 1]
                + u - off[np.clip(np.searchsorted(off, u, side="right") - 1, 0, len(off) - 1)])
            C = []
            for T, S in codas(t, s):
                i0 = max(0, int((T[0] - .3) * FS)); w = tail(y[i0:int((T[-1] + .4) * FS)], T - i0 / FS)
                if w > TAIL: C.append((T, S, w))
            near = np.zeros(len(t), bool)                        # the loudest click within 30 ms
            for i in np.flatnonzero(s >= FOLLOW_DB): near[i] = s[i] >= s[np.searchsorted(t, t[i] - .03):np.searchsorted(t, t[i] + .03)].max()
            for a in MINUTES:
                k = (t >= a) & (t < a + 57); m = k & near
                if m.sum() < LEAST: continue
                U = clock(t[m])
                if U[-1] - U[0] > 60: continue
                L = levels(y[int((a - 2) * FS):int((a + 60) * FS)])
                O.append(dict(utc=round(float(U[0]), 1), **{lab: anyone(L, t[k] - a + 2, s[k], t[m] - a + 2, s[m], U, sign) for lab, sign in (("echo", 1), ("null", -1))}))
            for T, S, w in C:
                a = max(0., T[0] - REACH); e = min(len(x) / FS, T[-1] + REACH); L = levels(y[int(a * FS):int(e * FS)])
                a = int(a * FS) / FS; k = (t >= a) & (t < e); m = k & near; uc = float(clock(T.mean()))
                U = clock(t[m])
                d = dict(utc=round(float(clock(T[0])), 3), at=round(base + float(T[0]), 3), gaps=[round(1e3 * float(g), 1) for g in np.diff(T)],
                         snr=round(float(np.median(S)), 1), tail=round(w, 3), left=round(len(x) / FS - float(T[-1]), 1))
                for lab, sign in (("echo", 1), ("null", -1)):
                    d[lab] = line(L, t[k] - a, s[k], t[m] - a, s[m], U, T - a, S, uc, sign)
                R.append(d)
                if KEEP and max(d["echo"].get(w, {}).get("z", 0) for w in ("after", "before")) >= 5:
                    sf.write(os.path.join(KEEP, f"{os.path.basename(name).split('.')[0]}_{d['at']:.2f}.flac"), x[int(a * FS):int(e * FS)], FS, subtype="PCM_16")
        json.dump(dict(file=name, hours=at / FS / 3600, clicks=nclick, table=tab is not None, depth=depth, calls=R, minutes=O), open(f + ".tmp", "w")); os.replace(f + ".tmp", f)
        return at / FS / 3600, len(R), sum(max(c["echo"].get(q, {}).get("z", 0) for q in ("after", "before")) >= 6 for c in R), ""
    except Exception as e:
        return 0., 0, 0, f"{os.path.basename(name)}: {e!r}"[:200]


def warm():
    """Compile once, before the pool starts."""
    x = np.random.default_rng(1).normal(size=3 * FS).astype("f4"); t, s = clicks(x); T = np.arange(5) * .2 + .5
    score(rows(levels(x), T, T, T, T, 1), T, SPEEDS, .3)


if __name__ == "__main__":
    warm()
    out, np_, limit = sys.argv[1], int(sys.argv[2]), time.time() + float(sys.argv[3])
    for dep in sys.argv[4:]:
        site = dep.rsplit("_", 1)[0]; d = os.path.join(out, dep); os.makedirs(d, exist_ok=True)
        I = [i for i in listing(f"pifsc/audio/pipan_10/{site}/pipan_{dep}/audio/") if i[0].endswith(".flac")]
        jobs = [(n, d) for n, _ in I if not os.path.exists(os.path.join(d, os.path.basename(n).split(".")[0] + ".json"))]
        h = c = r = 0; t0 = time.time(); bad = 0
        with Pool(np_) as p:
            for k, (a, b, e, err) in enumerate(p.imap_unordered(recording, jobs), 1):
                h += a; c += b; r += e
                if err: bad += 1; print("  skipped", err, flush=True)
                if time.time() > limit: p.terminate(); print("  time limit", flush=True); break
        print(f"{dep}: {len(I)} files {sum(i[1] for i in I) / 1e9:.1f} GB, read now {h:.0f} h, calls {c}, with a depth line {r}, skipped {bad}, {time.time() - t0:.0f} s", flush=True)
        if time.time() > limit: break
