"""Recording days needed to notice a reaction to another whale's coda.

Usage: python3 -I experiments/listener-days/power.py S19A.csv S06_DIR [--drop DATE] [--cues]
Needs NumPy and SciPy. See plan.md. The real response to a call is never scored:
all noise comes from cues moved away from their true times.
"""
import collections
import csv
import hashlib
import pathlib
import sys

import numpy as np
import scipy.io
import scipy.stats

SHA = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"
MONTH = {"מרץ": "03", "מאי": "05"}
NAMES = ["Voice", "Dive", "Turn", "Effort"]
RATES = [0, .05, .10, .20, 1 / 3]
W, HZ, OFFSETS, DRAWS, MOST = 10, 10, 200, 4000, 200


def codas(path):
    raw = pathlib.Path(path).read_bytes()
    if hashlib.sha256(raw).hexdigest() != SHA:
        sys.exit("unexpected S19A version")
    out = collections.defaultdict(lambda: ([], []))
    for r in csv.DictReader(raw.decode("utf-8-sig").splitlines()):
        if r["Tag"] == "sw133b" or r["Focal"] == "":
            continue
        d, m, y = r["Date"].split("-")
        key = f"{y}-{MONTH.get(m, m)}-{d}", r["Tag"]
        start = float(r["TsTo"])
        if float(r["Focal"]) == 1:
            out[key][1].append(start)
        else:
            out[key][0].append(start + float(r["Duration"]))
    return {k: (np.sort(a), np.sort(b)) for k, (a, b) in sorted(out.items())}


def frames(pitch, roll, head):
    cp, sp, cr, sr, ch, sh = (f(a) for a in (pitch, roll, head) for f in (np.cos, np.sin))
    return np.stack([np.stack([cp * ch, cp * sh, sp], -1),
                     np.stack([sr * sp * ch - cr * sh, sr * sp * sh + cr * ch, -sr * cp], -1),
                     np.stack([-cr * sp * ch - sr * sh, -cr * sp * sh + sr * ch, cr * cp], -1)], -2)


def measures(mat, own):
    """Every measure at every 0.1 s time zero of one tag. NaN where a window is incomplete."""
    m = scipy.io.loadmat(mat)
    fs = float(m["fs"].squeeze())
    near = np.round(np.arange(int(len(m["p"]) / fs * HZ)) * fs / HZ).astype(int)
    near = near[near < len(m["p"])]
    p, pitch, roll, head = (m[k].astype(float).ravel()[near] for k in ("p", "pitch", "roll", "head"))
    n, k = len(p), W * HZ
    bad = ~np.isfinite(p + pitch + roll + head)
    R = frames(*(np.where(bad, 0, a) for a in (pitch, roll, head)))
    t = np.arange(k, n - k)
    voice = np.full(n, np.nan)
    voice[t] = np.searchsorted(own, t / HZ + W, "right") > np.searchsorted(own, t / HZ, "right")
    dive = np.full(n, np.nan)
    dive[t] = (p[t + k] - 2 * p[t] + p[t - k]) / W
    total = np.vstack([np.zeros(3), np.cumsum(R[:, 0], 0)])
    a, b = total[t] - total[t - k], total[t + k] - total[t]
    turn = np.full(n, np.nan)
    turn[t] = np.degrees(np.arccos(np.clip((a * b).sum(1) / np.linalg.norm(a, axis=1) / np.linalg.norm(b, axis=1), -1, 1)))
    cos = (np.einsum("nij,nij->n", R[:-HZ], R[HZ:]) - 1) / 2
    rate = np.concatenate([[0], np.cumsum(np.degrees(np.arccos(np.clip(cos, -1, 1))))])
    effort = np.full(n, np.nan)
    span = k - HZ
    effort[t] = np.log((rate[t + span] - rate[t] + 1e-6) / (rate[t - HZ] - rate[t - k] + 1e-6))
    holes = np.concatenate([[0], np.cumsum(bad)])
    out = np.stack([voice, dive, turn, effort])
    out[:, t[holes[t + k + 1] > holes[t - k]]] = np.nan
    return p, out


def shifted(rng, p, Y, cues, offset):
    """Outcomes and matched means of cues moved by one offset. Returns (4, cues) arrays."""
    n = len(p)
    z = np.round((cues + offset) * HZ).astype(int)
    z = z[(z >= W * HZ) & (z < n - W * HZ)]
    z = z[np.isfinite(Y[:, z]).all(0)]
    gap = rng.integers(10 * HZ, 300 * HZ + 1, (len(z), 60)) * rng.choice([-1, 1], (len(z), 60))
    c = z[:, None] + gap
    inside = (c >= W * HZ) & (c < n - W * HZ)
    c = np.where(inside, c, 0)
    ok = inside & (np.abs(p[c] - p[z][:, None]) <= np.maximum(5, .25 * np.abs(p[z]))[:, None])
    values = Y[:, c]
    ok &= np.isfinite(values).all(0)
    ok &= np.cumsum(ok, 1) <= 10
    has = ok.any(1)
    mean = np.where(ok, values, 0).sum(2)[:, has] / ok.sum(1)[has]
    return Y[:, z[has]], mean, z[has]


def library(tags, rng, first=None):
    """Date scores (dates, offsets, measures, rates, uniform or half reacting twice as often)."""
    rates = np.array(RATES)
    out, dates, used = [], sorted({k[0] for k in tags}), {}
    for date in dates:
        rows, counts = [], []
        for _ in range(OFFSETS):
            got = []
            for (d, _tag), (p, Y, top, cues) in tags.items():
                if d == date and len(cues):
                    y, mean, z = shifted(rng, p, Y, cues, rng.uniform(30, 600) * rng.choice([-1, 1]))
                    got.append((y, mean, np.repeat(top[:, None], y.shape[1], 1), z))
            y, mean, top = (np.concatenate([g[i] for g in got], 1) for i in range(3))
            if first:
                order = np.argsort(np.concatenate([g[3] for g in got]), kind="stable")[:first]
                y, mean, top = y[:, order], mean[:, order], top[:, order]
            counts.append(y.shape[1])
            if y.shape[1] < 5:
                rows.append(np.full((4, len(rates), 2), np.nan))
                continue
            u = rng.random(y.shape[1])
            gain = np.maximum(top - y, 0)
            base = (y - mean).mean(1)
            hit = np.stack([u[None] < rates[:, None], u[None] < 2 * rates[:, None]], -1)
            rows.append(base[:, None, None] + np.einsum("mc,rch->mrh", gain, hit) / y.shape[1])
        used[date] = int(np.median(counts))
        out.append(rows)
    out = np.array(out)
    keep = np.isfinite(out[:, :, 0, 0, 0]).mean(1) >= .5
    return out[keep], [d for d, k in zip(dates, keep) if k], used


def curves(lib, rng, half=False, signed=True):
    """Power at every N for each measure and rate."""
    dates = lib.shape[0]
    who = rng.integers(0, dates, (DRAWS, MOST))
    valid = [np.flatnonzero(np.isfinite(lib[d, :, 0, 0, 0])) for d in range(dates)]
    pick = np.empty_like(who)
    for d in range(dates):
        pick[who == d] = rng.choice(valid[d], (who == d).sum())
    x = lib[who, pick]
    if half:
        react = rng.random(who.shape) < .5
        x = np.where(react[..., None, None], x[..., 1], x[..., :1, 0])
    else:
        x = x[..., 0]
    n = np.arange(1, MOST + 1)[None, :, None, None]
    s, q = np.cumsum(x, 1), np.cumsum(x * x, 1)
    with np.errstate(all="ignore"):
        t = s / n / np.sqrt(np.maximum(q - s * s / n, 1e-30) / (n - 1) / n)
    limit = np.full(MOST, np.inf)
    limit[1:] = scipy.stats.t.ppf(.975, np.arange(1, MOST))
    limit = limit[None, :, None, None]
    return ((t > limit) if signed else (np.abs(t) > limit)).mean(0)


def n80(power):
    """Smallest N from 4 with at least 80% power there and at every larger N."""
    low = np.flatnonzero(power[3:] < .8)
    first = 4 if not len(low) else low[-1] + 5
    return int(first) if first <= MOST else None


def load(table, folder):
    tags = {}
    for (date, tag), (cues, own) in codas(table).items():
        p, Y = measures(next(pathlib.Path(folder).glob(f"sw??_{tag[2:]}prh*.mat")), own)
        if not len(cues):
            continue
        on = slice(max(0, int((cues[0] - 600) * HZ)), int((cues[-1] + 600) * HZ))
        top = np.nanpercentile(Y[:, on], 90, axis=1)
        top[0] = 1
        tags[date, tag] = p, Y, top, cues
    return tags


def main():
    drop = sys.argv[sys.argv.index("--drop") + 1] if "--drop" in sys.argv else None
    tags = {k: v for k, v in load(*sys.argv[1:3]).items() if k[0] != drop}
    rng = np.random.default_rng(20261222)
    if "--cues" in sys.argv:  # added after the first result
        for first in (10, 20, 40, 80, 160):
            power = curves(library(tags, rng, first)[0], rng)
            print("first", first, "cues", {n: [n80(power[:, i, j]) for j in (2, 3, 4)] for i, n in enumerate(NAMES)})
        return
    lib, dates, used = library(tags, rng)
    have = len(dates)
    print("cues per date", {d: used[d] for d in dates}, "left out", {d: c for d, c in used.items() if d not in dates})
    print("dates", have)
    alarm = curves(lib, rng, signed=False)[have - 1, :, 0]
    print("false alarms", dict(zip(NAMES, alarm.round(4).tolist())))
    print("noise SD of a date score", dict(zip(NAMES, np.nanstd(lib[:, :, :, 0, 0], (0, 1)).round(4).tolist())))
    ten, _, _ = library(tags, rng, 10)
    for label, power in (("all cues", curves(lib, rng)), ("half of dates react", curves(lib, rng, True)),
                         ("first 10 cues", curves(ten, rng))):
        print(label)
        for i, name in enumerate(NAMES):
            for j, q in enumerate(RATES[1:], 1):
                print(f"  {name:6} q {q:.2f}  N80 {n80(power[:, i, j])}  power at 3 6 {have} 30 dates",
                      *power[[2, 5, have - 1, 29], i, j].round(3))


if __name__ == "__main__":
    main()
