"""S07J shared helpers: inputs, blocks, click detector and pattern matching.

Own implementation (agent S07J). Reads S07 WAVs (orrp/DSWP a2e5d6dd), S01
DominicaCodas.csv, S19A (for the 120 kHz positive control) and the clip->row map
under test (IDS2 clip_source_map.csv, equal to R2's map). Writes nothing itself.
"""
import csv
import math
import os

import numpy as np
import soundfile as sf
from scipy.signal import butter, hilbert, sosfiltfilt, find_peaks

PAD = 0.5  # inferred crop rule: clip = coda (first to last click) + 0.5 s each side


def fl(x):
    try:
        return float(x)
    except (TypeError, ValueError):
        return 0.0


# ---------------------------------------------------------------- tables
def load_dc(path):
    """DominicaCodas rows keyed by file line (header = line 1)."""
    rows = {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        for i, r in enumerate(csv.DictReader(f), start=2):
            n = int(fl(r["nClicks"]))
            ici = [fl(r[f"ICI{k}"]) for k in range(1, 10)][: max(n - 1, 0)]
            ok = n >= 2 and len(ici) == n - 1 and all(g > 0 for g in ici)
            d, m, y = r["Date"].replace("-", "/").split("/")
            rows[i] = dict(line=i, num=r["codaNUM2018"], date=f"{y}-{m}-{d}", n=n,
                           dur=fl(r["Duration"]), ici=ici, ok=ok, unit=r["Unit"])
    return rows


def load_s19a_nums(path):
    """S19A file line -> codaNUM2018 (for the 120 kHz positive-control join)."""
    out = {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        for i, r in enumerate(csv.DictReader(f), start=2):
            out[i] = r["codaNUM2018"]
    return out


def load_map(ids2_map, ids2_chain, s19a_path, dc):
    """clip -> DC line. Clips 1-1203: the map under test (IDS2 = R2).
    120 kHz clips: DC chain line only where its codaNUM2018 equals the S19A
    line's codaNUM2018 (two independent joins agree; positive control)."""
    m = {}
    s19 = {}
    with open(ids2_map, newline="") as f:
        for r in csv.DictReader(f):
            c = int(r["clip"])
            src = r["source"]
            if src.startswith("DC:"):
                m[c] = int(src[3:])
            elif src.startswith("S19A:"):
                s19[c] = int(src[5:])
    nums = load_s19a_nums(s19a_path)
    with open(ids2_chain, newline="") as f:
        for r in csv.DictReader(f):
            c = int(r["clip"])
            if r["table"] == "DC" and c in s19:
                line = int(r["line"])
                if dc[line]["num"] == nums.get(s19[c]):
                    m[c] = line
    return m


def inventory(s07):
    inv = {}
    for name in os.listdir(s07):
        if name.endswith(".wav") and name[:-4].isdigit():
            info = sf.info(os.path.join(s07, name))
            inv[int(name[:-4])] = (info.samplerate, info.channels, info.frames)
    return inv


def block(clip, inv):
    fs, ch, _ = inv[clip]
    if fs == 120000:
        return "120k"
    if fs == 96000:
        return "96k"
    if fs == 44100:
        return "44.1k mono" if ch == 1 else "44.1k stereo"
    return "48k"


# ---------------------------------------------------------------- detector
_SOS = {}


def envelopes(x, fs, smooth_ms):
    """Per-channel band-passed Hilbert envelope, boxcar-smoothed; in units of
    the channel's median envelope."""
    key = fs
    if key not in _SOS:
        _SOS[key] = butter(4, (2000, min(20000, 0.45 * fs)), btype="bandpass", fs=fs, output="sos")
    y = sosfiltfilt(_SOS[key], x, axis=0)
    e = np.abs(hilbert(y, axis=0))
    k = max(1, int(round(smooth_ms * 1e-3 * fs)))
    if k > 1:
        ker = np.ones(k) / k
        e = np.stack([np.convolve(e[:, c], ker, "same") for c in range(e.shape[1])], axis=1)
    med = np.median(e, axis=0) + 1e-12
    return e / med


def detect(env_c, fs, k_mad, sep_ms, rel):
    """Click times (s) and heights (x median) on one channel envelope.
    Threshold: max(1 + k_mad * MAD, rel * channel max)."""
    mad = np.median(np.abs(env_c - 1.0)) + 1e-12
    thr = max(1.0 + k_mad * mad, rel * env_c.max())
    pk, pr = find_peaks(env_c, height=thr, distance=max(1, int(sep_ms * 1e-3 * fs)))
    return pk / fs, pr["peak_heights"]


def clip_detections(path, params):
    """Returns (fs, duration_s, [times per channel], [heights per channel], live)
    where live[c] says whether channel c carries signal (not silent / not a copy
    of a dead channel): channel max envelope >= 4 x median-normalised floor."""
    x, fs = sf.read(path, always_2d=True)
    e = envelopes(x, fs, params["smooth_ms"])
    ts, hs, live = [], [], []
    rms = np.sqrt(np.mean(x ** 2, axis=0)) + 1e-15
    for c in range(e.shape[1]):
        t, h = detect(e[:, c], fs, params["k_mad"], params["sep_ms"], params["rel"])
        ts.append(t)
        hs.append(h)
        live.append(bool(20 * np.log10(rms[c] / rms.max()) > -30))
    return fs, x.shape[0] / fs, ts, hs, live


# ---------------------------------------------------------------- matching
def pattern(ici):
    return np.concatenate([[0.0], np.cumsum(ici)])


def match_counts(det, pred, offsets, tol):
    """For each candidate offset (array), number of predicted times (pred +
    offset) with a detection within tol. det sorted."""
    if len(det) == 0:
        return np.zeros(len(offsets), int)
    q = offsets[:, None] + pred[None, :]
    j = np.clip(np.searchsorted(det, q), 1, max(len(det) - 1, 1))
    if len(det) == 1:
        d = np.abs(det[0] - q)
    else:
        d = np.minimum(np.abs(det[j] - q), np.abs(det[j - 1] - q))
    return (d <= tol).sum(axis=1)


def best_anchored(det, pred, anchor, win, step, tol, scales=(1.0,)):
    """Best number of matched clicks with the first predicted click within
    anchor +- win (crop rule), over scales. Returns (count, offset, scale)."""
    offs = np.arange(anchor - win, anchor + win + step / 2, step)
    best = (-1, None, None)
    for s in scales:
        cnt = match_counts(det, pred * s, offs, tol)
        i = int(cnt.argmax())
        if cnt[i] > best[0]:
            best = (int(cnt[i]), float(offs[i]), s)
    return best


def best_free(det, pred, dur, step, tol, scales=(1.0,)):
    """Best matched count with the pattern placed anywhere inside the clip."""
    best = (-1, None, None)
    for s in scales:
        span = pred[-1] * s
        if span >= dur:
            continue
        offs = np.arange(0.0, dur - span, step)
        cnt = match_counts(det, pred * s, offs, tol)
        i = int(cnt.argmax())
        if cnt[i] > best[0]:
            best = (int(cnt[i]), float(offs[i]), s)
    return best


def wilson(k, n, z=1.96):
    if n == 0:
        return (math.nan, math.nan)
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)
