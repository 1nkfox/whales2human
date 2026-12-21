"""Does one sperm whale's clicking predict another's next click, pace or pause?

See experiments/next-click-plan.md. Reads only click times (seconds since each tag's start).
  next_click.py clall.txt --calibrate   sensitivity, wrong clocks only
  next_click.py clall.txt --score       the frozen score
"""
import bisect
import math
import sys

import numpy as np

# (first, second): seconds to add to the second tag's clock to get the first tag's clock.
CLOCK = {("sw14_119a", "sw14_119b"): 1870.16, ("sw15_078a", "sw15_078b"): 1224.22,
         ("sw15_078a", "sw15_078c"): 2466.84, ("sw15_078b", "sw15_078c"): 1242.62,
         ("sw15_090a", "sw15_090b"): 1449.72, ("sw15_091a", "sw15_091b"): 2000.20}
WRONG = [s * k for k in range(120, 1200, 10) for s in (1, -1)]
WINDOW = 60.0


def read(path, tags):
    out = {t: [] for t in tags}
    with open(path) as f:
        next(f)
        for line in f:
            _, t, tag, _ = line.split()
            tag = tag.strip('"')
            if tag in out:
                out[tag].append(float(t))
    return {k: np.unique(v) for k, v in out.items()}


def steady(gaps, i):
    """The three gaps before gap i are ordinary clicking at an even pace."""
    past = np.stack([gaps[i - j] for j in (1, 2, 3)])
    mid = np.median(past, 0)
    return (mid > .25) & (mid < 1.5) & (np.abs(past / mid - 1) < .3).all(0), mid


def listener(t):
    """Click times and the change of the next gap from the last one, pauses left out."""
    g = np.diff(t)
    i = np.arange(3, len(g))
    ok, mid = steady(g, i)
    i = i[ok & (g[i] < 1.5 * mid)]
    return t[i], np.clip(g[i] - g[i - 1], -.05, .05)


def partner(t):
    g = np.diff(t, prepend=t[0] - 9)
    ratio = np.r_[9, g[1:] / g[:-1]]
    return t, g, (g > .25) & (g < 1.5) & (np.abs(ratio - 1) < .3)


def timing(heard, sent, shift, lags):
    """How far the next gap depends on where in the partner's rhythm the listener stands.

    The position uses only partner clicks that have already arrived. Within each minute any
    fixed preferred position counts, so an unknown constant delay does not matter."""
    t, change = heard
    a, g, ok = sent
    out = []
    for lag in lags:
        k = np.searchsorted(a, t - shift - lag, "right") - 1
        since = t - shift - lag - a[k]
        m = (k > 0) & ok[k] & (since < 1.5)
        minute = (t[m] // WINDOW).astype(int)
        n = np.maximum(np.bincount(minute), 1)
        e = change[m] - (np.bincount(minute, change[m]) / n)[minute]
        z = np.exp(2j * np.pi * since[m] / g[k[m]])
        own = np.bincount(minute, e ** 2)
        both = np.bincount(minute, e * z.real) ** 2 + np.bincount(minute, e * z.imag) ** 2
        out.append((both - own).sum() / np.sqrt((own ** 2).sum()) if m.sum() > 50 else np.nan)
    return np.mean(out)


def pace(t, step=5, span=10):
    """Every 5 s, the change of median log gap over the last 10 s from the 10 s before."""
    g = np.diff(t)
    ok = (g > .25) & (g < 1.5)
    s, lg = t[1:][ok], np.log(g[ok])
    grid = np.arange(0, t[-1] + step, step)
    lo, hi = np.searchsorted(s, grid - span), np.searchsorted(s, grid)
    m = np.array([np.median(lg[i:j]) if j - i >= 8 else np.nan for i, j in zip(lo, hi)])
    return np.clip(np.r_[np.full(span // step, np.nan), m[span // step:] - m[:-(span // step)]], -.2, .2)


def follow(heard, sent, shift, ahead=10, step=5):
    """Correlation of the listener's change of pace with the partner's change `ahead` s earlier."""
    k = np.round(np.arange(len(heard)) - (ahead + shift) / step).astype(int)
    m = (k >= 0) & (k < len(sent))
    x, y = sent[k[m]], heard[m]
    u = np.isfinite(x) & np.isfinite(y)
    return np.corrcoef(x[u], y[u])[0, 1] if u.sum() > 50 else np.nan


def pauses(t):
    """Last click before a gap of 2.5 to 60 s that is at least three times the usual gap."""
    g = np.diff(t)
    i = np.arange(5, len(g))
    mid = np.median(np.stack([g[i - j] for j in range(1, 6)]), 0)
    return t[i[(mid > .25) & (mid < 1.5) & (g[i] >= np.maximum(2.5, 3 * mid)) & (g[i] <= 60)]]


def joins(t, own, other, shift, lo=0, hi=15):
    """Share of partner pauses, met while the listener was clicking, with a listener pause lo-hi s later."""
    at = other + shift
    at = at[np.searchsorted(t, at) - np.searchsorted(t, at - 5) >= 5]
    return np.mean(np.searchsorted(own, at + hi) > np.searchsorted(own, at + lo)) if len(at) > 4 else np.nan


def setup(pairs, clicks):
    pairs = [(b, a, off) for (b, a), off in pairs.items()] + [(a, b, -off) for (b, a), off in pairs.items()]
    ear = {k: (listener(t), pace(t), pauses(t), partner(t)) for k, t in clicks.items()}
    return pairs, ear


def measures(pairs, ear, clicks, lags, extra=.7):
    """name -> f(direction, clock error). `extra` is a typical delay for the slow measures."""
    def of(f):
        return lambda d, s: f(*pairs[d][:2], pairs[d][2] + s)
    return {
        "timing": of(lambda b, a, o: timing(ear[b][0], ear[a][3], o, lags)),
        "pace": of(lambda b, a, o: follow(ear[b][1], ear[a][1], o + extra)),
        "pace, same moment": of(lambda b, a, o: follow(ear[b][1], ear[a][1], o + extra, 0)),
        "pause": of(lambda b, a, o: joins(clicks[b], ear[b][2], ear[a][2], o + extra)),
        "pause, 45-60 s later": of(lambda b, a, o: joins(clicks[b], ear[b][2], ear[a][2], o + extra, 45, 60)),
    }


def pool(z, pairs, leave=None):
    """Mean over directions within a date, then over dates."""
    day = [p[0][:-1] for p in pairs]
    return np.mean([np.nanmean(z[[d == x for d in day]], 0) for x in sorted(set(day)) if x != leave], 0)


def null(f, pairs):
    v = np.array([[f(d, s) for s in WRONG] for d in range(len(pairs))])
    return v, np.nanmean(v, 1), np.nanstd(v, 1)


def plant(t, sent, shift, size, turn, rng):
    """Add size*sin(position in the partner's rhythm) to every gap, delay drifting 0.2-1.5 s."""
    a, g, ok = (x.tolist() for x in sent)
    x, out, start = t[0], [t[0]], rng.uniform(0, 6.28)
    for gap in np.diff(t):
        u = x - shift - .85 - .65 * math.sin(start + x / 380)
        k = bisect.bisect_right(a, u) - 1
        if k > 0 and ok[k] and u - a[k] < 1.5 and .25 < gap < 1.5:
            gap += size * math.sin(2 * math.pi * (u - a[k]) / g[k] + turn)
        x += gap
        out.append(x)
    return np.array(out)


def main(path, mode):
    lags = np.arange(-1, 3.1, .5)
    clicks = read(path, {x for p in CLOCK for x in p})
    pairs, ear = setup(CLOCK, clicks)
    all_measures = measures(pairs, ear, clicks, lags)
    days = sorted({p[0][:-1] for p in pairs})
    for name, f in all_measures.items():
        v, mu, sd = null(f, pairs)
        wrong = pool((v - mu[:, None]) / sd[:, None], pairs)
        raw = pool(v, pairs)
        print(f"{name}: {len(WRONG)} wrong clocks, raw mean {raw.mean():.4f} sd {raw.std():.4f}, "
              f"score sd {wrong.std():.3f}, highest {wrong.max():.2f}, 99th {np.quantile(wrong, .99):.2f}")
        if mode == "--calibrate":
            if name != "timing":
                continue
            for ms in (1, 2, 3, 5):
                got = []
                for seed in range(8):
                    rng, z = np.random.default_rng([seed, ms]), []
                    for d, (b, a, off) in enumerate(pairs):
                        s = rng.choice([-1, 1]) * rng.uniform(130, 1100)
                        t = plant(clicks[b], ear[a][3], off + s, ms / 1000, rng.uniform(0, 6.28), rng)
                        z.append((timing(listener(t), ear[a][3], off + s, lags) - mu[d]) / sd[d])
                    got.append(pool(np.array(z)[:, None], pairs)[0])
                print(f"  planted {ms} ms: score " + " ".join(f"{x:.2f}" for x in got)
                      + f", above all wrong clocks {np.mean(np.array(got) > wrong.max()):.0%}")
            continue
        true = np.array([[f(d, 0)] for d in range(len(pairs))])
        z = (true - mu[:, None]) / sd[:, None]
        score = pool(z, pairs)[0]
        print(f"  TRUE CLOCK: raw {pool(true, pairs)[0]:.4f}, score {score:.2f}, "
              f"p {(1 + (wrong >= score).sum()) / (1 + len(wrong)):.4f} (upper), "
              f"{(1 + (wrong <= score).sum()) / (1 + len(wrong)):.4f} (lower)")
        for d in days:
            w, s = pool((v - mu[:, None]) / sd[:, None], pairs, d), pool(z, pairs, d)[0]
            one = [i for i, p in enumerate(pairs) if p[0][:-1] == d]
            print(f"    {d}: alone {np.nanmean(z[one]):+.2f}; without it {s:.2f}, p {(1 + (w >= s).sum()) / (1 + len(w)):.4f}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
