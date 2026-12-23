"""Could a current alone make far.py see a common course? far-current-plan.md

    python3 far_current.py fetch                                currents at HAT, JAX and VAC from the HYCOM reanalysis into far-current.csv, cm/s
    python3 far_current.py score far-first-test.csv hat         real pairs, whales that swim at random and are carried by one current per day"""
import sys

import numpy as np

import current
import far
import far_first

current.TABLE = current.HERE / "far-current.csv"
SITES = {"hat": (35.19968, -75.01983, 296), "jax": (30.494, -80.00233, 317), "vac": (37.24621, -74.51316, 212)}
DRAWS, METRES = 2000, (500, 4000)


def rows(files):
    """station-day, cosine, and for both whales of a pair the bearing (radians), the error of the drift (degrees per minute) and its measured z"""
    out = []
    for key, whales in files.items():
        for i, a in enumerate(whales):
            for b in whales[:i]:
                day, x = far.pairs({key: [b, a]})
                if not len(x):
                    continue
                lo, hi = max(a[0, 0], b[0, 0]), min(a[-1, 0], b[-1, 0])
                row = [x[0, 0]]
                for w in (a, b):
                    w = w[(w[:, 0] >= lo) & (w[:, 0] <= hi)]
                    t = (w[:, 0] - w[:, 0].mean()) / 60
                    s = (t @ w[:, 1]) / (t @ t)
                    r = w[:, 1] - w[:, 1].mean() - s * t
                    row += [np.radians(w[:, 1].mean()), np.sqrt(2 * max((r @ r) / max(len(t) - 2, 1), 0.05 ** 2) / (t @ t)), far.drift(w)[0]]
                out.append((key[1], row))
    return np.array([d for d, _ in out]), np.array([r for _, r in out])


def carried(day, r, sea, speed, depth, scale=1.0, one_year=False, seed=1):
    """Scores of whales with a course of their own each and the current of the day in common"""
    rng = np.random.default_rng(seed)
    dates, water = sea
    v = np.array([[np.interp(depth, current.LEVELS, m[:, k]) for k in (0, 1)] for m in water]) * scale
    days, i = np.unique(day, return_inverse=True)
    month = np.array([m.month for m in dates])
    ordinal = np.array([m.toordinal() for m in dates])
    pools = [np.flatnonzero((month - int(d[7:9]) + 1) % 12 <= 2) for d in days]
    calendar = [current.dt.date(2000, int(d[7:9]), min(int(d[9:]), 28)).timetuple().tm_yday for d in days]
    out = np.zeros(DRAWS)
    for n in range(DRAWS):
        if one_year:
            start = current.dt.date(int(rng.integers(1994, 2015)), 1, 1).toordinal()
            pick = np.array([abs(ordinal - start - c).argmin() for c in calendar])
        else:
            pick = np.array([rng.choice(p) for p in pools])
        a = rng.uniform(0, 2 * np.pi)
        c = v[pick] @ np.array([[np.cos(a), np.sin(a)], [-np.sin(a), np.cos(a)]])
        z = []
        for k in (1, 4):                                                     # the two whales of every pair
            course, metres = rng.uniform(0, 2 * np.pi, len(day)), rng.uniform(*METRES, len(day))
            u = speed * np.c_[np.cos(course), np.sin(course)] + c[i]
            side = -np.sin(r[:, k]) * u[:, 0] + np.cos(r[:, k]) * u[:, 1]
            z.append(np.clip(np.degrees(60 * side / metres) / r[:, k + 1] + rng.normal(size=len(day)), -far.CUT, far.CUT))
        x = r[:, 0] * z[0] * z[1]
        out[n] = x.sum() / abs(x).sum()
    return out


def score(table, site):
    files = {k: v for k, v in far.read(table)[0].items() if k[1].startswith(site)}
    if "first" in table:
        files = far_first.until(files, far_first.LAST_FIRST)
    day, r = rows(files)
    real = (r[:, 0] * r[:, 3] * r[:, 6]).sum() / abs(r[:, 0] * r[:, 3] * r[:, 6]).sum()
    sea = current.snapshots("nearest")[site]
    speed = np.hypot(sea[1][..., 0], sea[1][..., 1])
    print(f"{table}, {site}: {len(day)} pairs on {len(np.unique(day))} station-days, whales {real:+.2f}")
    print("  current in the model, m/s, median and 95%: " + ", ".join(f"{z} m {np.median(speed[:, k]):.2f} {np.percentile(speed[:, k], 95):.2f}" for k, z in enumerate(current.LEVELS) if z in (0, 50, 150, 250)))
    show = lambda name, x: print(f"  {name:44s} middle {np.median(x):+.2f}, 99% below {np.percentile(x, 99):+.2f}, reach half of the whales' score in {np.mean(x >= real / 2):.1%}, all of it in {np.mean(x >= real):.1%}")
    for z in (50, 150, 250):
        show(f"planned: own speed 1.0 m/s, {z} m", carried(day, r, sea, 1.0, z))
    show("no current", carried(day, r, sea, 1.0, 150, 0.0))
    for z in (50, 150, 250):
        show(f"own speed 0.7 m/s, {z} m", carried(day, r, sea, 0.7, z))
        show(f"own speed 1.4 m/s, {z} m", carried(day, r, sea, 1.4, z))
        show(f"days of one year, 1.0 m/s, {z} m", carried(day, r, sea, 1.0, z, one_year=True))
        show(f"currents doubled, 1.0 m/s, {z} m", carried(day, r, sea, 1.0, z, 2.0))


if __name__ == "__main__":
    if sys.argv[1] == "fetch":
        current.SITES = SITES
        sys.argv = sys.argv[:1] + ["fetch"]
        current.fetch()
    else:
        score(*sys.argv[2:4])
