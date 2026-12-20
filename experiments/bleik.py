"""T02 #382. Paired pulse-spacing screen for the 2011 Bleik recording."""
import argparse
import hashlib
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy import ndimage, signal
import soundfile as sf

RATE = 44100
FPS = 2100  # 21 samples per RMS frame
PIN = "f05fe09a0aaa4d04685f986d94d3483f4cf9e1aa6ed902e1d59ae6ff5fa7f8c4"
IPI = np.array([5., 6.6, 9.75])


def verify(path):
    with path.open("rb") as f:
        digest = hashlib.file_digest(f, "sha256").hexdigest()
    if digest != PIN:
        raise ValueError("Check Whalesafari v2 WAV")


def block(path, start, length):
    x, rate = sf.read(path, start=start*RATE, frames=length*RATE)
    assert rate == RATE and x.shape == (length*RATE, 2)
    return x


@dataclass(frozen=True)
class Pulse:
    i: int
    level: float
    lag: float
    corr: float
    band: int
    clip: bool
    half: float


def peaks(x):
    sos = signal.butter(4, [1000, 12000], fs=RATE, btype="bandpass", output="sos")
    rms = np.sqrt(np.mean(signal.sosfilt(sos, x).reshape(-1, 21)**2, axis=1))
    loc = np.flatnonzero(rms == ndimage.maximum_filter1d(rms, 169))
    pulses = []
    for i in loc[(loc >= FPS) & (loc < len(rms)-126)]:
        bg = np.median(rms[i-FPS:i])
        if bg <= 0 or rms[i] < 5*bg:
            continue
        w = x[21*i-100:21*i+2000]
        ac = signal.correlate(w, w, method="fft")[2099:]
        if ac[0] <= 0:
            continue
        ac /= ac[0]
        j = np.argmax(ac[177:496])+177
        lag = j*1000/RATE
        band = np.argmin(abs(IPI-lag))
        if abs(IPI[band]-lag) > .65:
            band = -1
        half = ac[j//2-8:j//2+9].max()
        pulses.append(Pulse(int(i), rms[i]/bg, lag, ac[j], int(band),
                            np.max(abs(w)) >= .999, half))
    return pulses


def match(left, right, seconds=0):
    idx = np.array([p.i for p in right])+seconds*FPS
    for p in left:
        k = idx.searchsorted(p.i-15)
        if k == len(idx) or idx[k] > p.i+15:
            continue
        q = right[k]
        if p.clip or q.clip:
            reason = "clip"
        elif min(p.corr, q.corr) <= .12:
            reason = "weak"
        elif min(p.band, q.band) < 0:
            reason = "outside"
        elif p.band != q.band:
            reason = "different"
        elif abs(p.lag-q.lag) > .35:
            reason = "disagree"
        else:
            reason = "pass"
        yield p, q, reason


def detect(x, start, details=False):
    left, right = map(peaks, x.T)
    pairs = list(match(left, right))
    print("seconds, channel peaks, paired", start, len(left), len(right), len(pairs),
          dict(Counter(why for p, q, why in pairs)))
    found = []
    for p, q, why in pairs:
        t = max(p.i, q.i)+126  # observable 60 ms from the later peak frame
        if details:
            print("pair", round(start+t/FPS, 6), p.i, q.i, why, p.band, q.band,
                  *np.round([p.level, q.level, p.lag, q.lag, p.corr, q.corr,
                             p.half, q.half], 4))
        if why == "pass":
            suspect = max(p.half/p.corr, q.half/q.corr) > .75
            found.append((t, p.band, np.sqrt(p.level*q.level), suspect))
    counts = np.bincount([v[1] for v in found], minlength=3)
    shifted = np.array([np.bincount([p.band for p, q, why in match(left, right, s)
                                     if why == "pass"], minlength=3)
                        for s in range(-10, 11) if s])
    print("counts, shift total, max, half-lag rivals", counts, shifted.sum(0), shifted.max(0),
          sum(v[-1] for v in found))
    return found, counts > shifted.max(0)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("wav", type=Path)
    ap.add_argument("--details", action="store_true")
    args = ap.parse_args()
    verify(args.wav)
    detect(block(args.wav, 4320, 180), 4320, args.details)
