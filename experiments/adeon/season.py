"""First ADEON season, 2017-2018, recorded at 8 kHz. Do neighbours tell more than the course and depth the group already had?

    python3 season.py tracks.pkl [tracks.pkl ...]            score
    python3 season.py tracks.pkl [...] --decoy               the same with neighbours taken from other days

At 8 kHz a bearing is about half as precise again as at 16 kHz, so sideways speeds are fitted over 60 s instead of 30 s.
"Older" is everything heard at the site more than 4 minutes and up to 1.5 hours before the forecast, the whale itself included."""
import argparse

import numpy as np

import heading

heading.STEP = 60.0
import vertical                                                            # noqa: E402
from earlier import BEFORE, partial, velocity                              # noqa: E402
from formation import course, pair_minutes, random_courses, score          # noqa: E402
from heading import axis, boot, evidence, line, pair_windows               # noqa: E402

PAST, NEXT = 4, 2                                                          # minutes


def rows(files, decoy=None):
    """day, own last minute, own mean, neighbours, older course, next two minutes, bearings of neighbours to B, neighbours' distance"""
    known = [[evidence(v) for v in f["v"]] for f in files]
    out = []
    for f in files:
        old = [e for g, w in zip(files, known) if g["station"] == f["station"] and 0 < f["hour"] - g["hour"] <= BEFORE for e in w]
        near = f
        if decoy is not None:
            other = [g for g in files if g["station"] == f["station"] and abs(g["hour"] - f["hour"]) > 72 and len(g["v"]) > 1]
            near = other[decoy.integers(len(other))]
        for j, vj in enumerate(f["v"]):
            for k in range(2, len(vj) - NEXT + 1, 2):
                past, after = vj[max(0, k - PAST):k], vj[k:k + NEXT, 0]
                past = past[np.isfinite(past[:, 0])]
                if len(past) < 2 or not np.isfinite(after).any():
                    continue
                now = [evidence(vi[max(0, k - PAST):k]) for i, vi in enumerate(near["v"]) if decoy is not None or f["apart"][i, j]]
                before = old + [evidence(vi[:max(0, k - PAST)]) for vi in f["v"]]
                if any(e[2] >= 2 for e in now) and any(e[2] >= 2 for e in before):
                    q = axis(past[-1, 2])
                    out.append((f["day"], past[-1, 0], past[:, 0].mean(), velocity(now) @ q, velocity(before) @ q, np.nanmean(after),
                                sum(e[2] >= 2 for e in now)))
    return np.array([r[0] for r in out]), np.clip(np.array([r[1:] for r in out], float).reshape(-1, 6), -2.5, 2.5)


def dives(files):
    """vertical.forecasts() with an older depth that also uses this recording up to 2 min before the forecast"""
    whole = [[np.nanmean(d) for w in f["minutes"] if np.isfinite(d := [m[1] for m in w]).any()] for f in files]
    out = []
    for f in files:
        old = [d for g, w in zip(files, whole) if g["station"] == f["station"] and 0 < f["hour"] - g["hour"] <= BEFORE for d in w]
        for t in np.arange(120, 60 * len(f["v"][0]) - 119, 60):
            last = [vertical.move(x, t - 60, t) for x in f["whales"]]
            here = [np.nanmean(d) for w in f["minutes"] if np.isfinite(d := [m[1] for m in w[:int(t // 60) - 2]]).any()]
            for b, x in enumerate(f["whales"]):
                near = [last[a] for a in range(len(last)) if f["apart"][a, b] and np.isfinite(last[a][0])]
                before, after = vertical.move(x, t - 120, t - 60), vertical.move(x, t, t + 120)
                if near and old + here and np.isfinite([last[b][0], before[0], after[0]]).all():
                    d = last[b][1]
                    out.append((f["day"], 1, last[b][0], before[0], d / 500, min(d, 300) / 300, (d / 500) ** 2,
                                (np.mean(old + here) - d) / 500, after[0], (np.mean([q[1] for q in near]) - d) / 500))
    return np.array([r[0] for r in out]), np.array([r[1:] for r in out], float).reshape(-1, 9)


def without_top(label, day, x, y, q):
    top = max(set(day), key=lambda d: (day == d).sum())
    m = day != top
    partial(f"  without {top}", day[m], x[m], y[m], q[m])
    for s in sorted({d[:3] for d in day}):
        m = np.char.startswith(day, s)
        if m.sum() > 20:
            partial(f"  {s}", day[m], x[m], y[m], q[m])


def main():
    p = argparse.ArgumentParser()
    p.add_argument("tracks", nargs="+")
    p.add_argument("--decoy", action="store_true")
    a = p.parse_args()
    files = vertical.load(a.tracks)
    v = np.concatenate([x for f in files for x in f["v"]])
    print(f"{len(files)} recordings, {sum(len(f['v']) for f in files)} trains, {np.isfinite(v[:, 0]).sum()} minutes with a speed, "
          f"{sum(np.triu(f['apart']).sum() for f in files)} pairs")

    print("A neighbours' course in the last 4 min against the next 2 min, given own movement and the older course: partial r")
    day, z = rows(files, np.random.default_rng(1) if a.decoy else None)
    x, y = z[:, [0, 1, 3]], z[:, 4]
    partial("neighbours, given older", day, x, y, z[:, 2])
    without_top("", day, x, y, z[:, 2])
    partial("neighbours, own only", day, x[:, :2], y, z[:, 2])
    partial("older, given neighbours", day, z[:, :3], y, z[:, 3])
    e = [(y - q @ np.linalg.lstsq(q, y, rcond=None)[0]) ** 2 for q in (x[:, :2], x, z[:, :4])]
    print(f"  share of variance left: own {e[0].sum() / (y ** 2).sum():.3f}, and older {e[1].sum() / (y ** 2).sum():.3f}, "
          f"and neighbours {e[2].sum() / (y ** 2).sum():.3f}")
    if a.decoy:
        return

    print("B neighbours' relative depth in the last minute against the next 2 min of vertical movement, given own dive and older depth")
    day, z = dives(files)
    partial("neighbours, given older", day, z[:, :7], z[:, 7], z[:, 8])
    without_top("", day, z[:, :7], z[:, 7], z[:, 8])
    partial("neighbours, own only", day, z[:, :6], z[:, 7], z[:, 8])
    partial("older, given neighbours", day, np.c_[z[:, :6], z[:, 8]], z[:, 7], z[:, 6])

    print("C earlier findings again")
    day, q = pair_windows(files)
    line("common velocity", day, q[:, 2] * q[:, 0] * q[:, 1], q[:, 2] * q[:, 0] ** 2)
    m = q[:, 0] < -0.5
    line("  opposite sides, product", day[m], (q[:, 2] * q[:, 1])[m], q[m, 2])
    scale = vertical.standard(files)
    day, q = vertical.together(files, scale)
    line("depth, same minute", day, q[:, 0], np.ones(len(q)))
    more = [f for f in files if len(f["v"]) > 1]
    r = pair_minutes(more)
    day, u = np.array([more[int(i)]["day"] for i in r[:, 0]]), np.array([course(f["v"]) for f in more])
    n, w = score(r, u)
    line("side by side", day, n, w)
    rng = np.random.default_rng(0)
    null = [(lambda s: s[0].sum() / s[1].sum())(score(r, random_courses(more, rng))) for _ in range(500)]
    print(f"  random courses {np.mean(null):+.3f} sd {np.std(null):.3f}, one-sided p {(1 + (np.array(null) <= n.sum() / w.sum()).sum()) / 501:.4f}")


if __name__ == "__main__":
    main()
