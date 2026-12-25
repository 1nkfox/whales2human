"""Made after the score of plan.md, on all three seasons. Nothing here was planned.

    python3 after.py        about a minute

1. Which others matter, those near a whale in direction or those far from it? Every hunting whale is a unit, whales of one day are compared.
2. The same inside one recording: which of its hunting whales makes the slow clicks? Season, hour, noise and size of the company are then equal.
3. Whales that hunt close together in direction, a cluster: how many slow clicks does a cluster of 1, 2, 3 or more make?
4. Calls seen for each number of whales, against an equal share for every whale of the day. These are the points of the figure.
5. The slope and the line of the published figure for all seasons together."""
from multiprocessing import Pool

import numpy as np

from company import LONG, MATCH, TURNS, company, draw, interval, line, meets, read, slopes, turn, week

NEAR = 30                                   # degrees
SEASONS = ("2022", "2023", "2024")
day = lambda r: (r.season, r.minute // 1440, r.seconds > LONG)
number = lambda v: np.unique(np.array([str(q) for q in v]), return_inverse=True)[1]
limits = lambda v: np.percentile(v, [2.5, 97.5], 0)


def shares(r):
    """Calls of each hunting whale of a recording: a caller goes to the nearest whale less than MATCH degrees away, less what falls to it by chance"""
    y = np.zeros(len(r.heard))
    for c in r.callers:
        d = abs(turn(r.heard - c))
        t = abs(turn(turn(r.heard - c) - TURNS[:, None]))
        there, by_chance = (d < MATCH) & (d == d.min()), (t < MATCH) & (t == t.min(1)[:, None])
        y += (there - by_chance.mean(0)) / (1 - by_chance.any(1).mean())
    return y


def angles(r):
    d = abs(turn(r.heard[:, None] - r.heard))
    np.fill_diagonal(d, 999)
    return d


def fit(y, X, k, v):
    """Poisson likelihood with a free rate for each block k and weights v, by Newton steps"""
    n, b = k.max() + 1, np.zeros(X.shape[1])
    total = np.bincount(k, v * y, n)
    for _ in range(40):
        e = v * np.exp(np.clip(X @ b, -20, 20))
        z = np.maximum(np.bincount(k, e, n), 1e-300)
        m = np.stack([np.bincount(k, e * x, n) / z for x in X.T], 1)
        mu = e * (total / z)[k]
        H = (X * mu[:, None]).T @ X - (m * total[:, None]).T @ m
        step = np.clip(np.linalg.solve(H + 1e-9 * np.eye(len(b)), X.T @ (v * y - mu)), -1, 1)
        b = b + step
        if abs(step).max() < 1e-7:
            break
    return b


def neighbours(a):
    name, seasons, inside, edges = a
    y, X, k, w = [], [], [], []
    for r in read(seasons):
        if len(r.heard) and (r.callers and len(r.heard) > 1 or not inside):
            y += list(shares(r))
            X += [np.histogram(d, edges)[0] for d in angles(r)]
            k += [(r.season, r.minute) if inside else day(r)] * len(r.heard)
            w += [week(r)] * len(r.heard)
    y, X, k, w = np.array(y), np.array(X, float), number(k), number(w)
    b = np.exp(fit(y, X, k, np.ones(len(y))))
    q = np.exp(limits([fit(y, X, k, d[w]) for d in draw(w.max() + 1, 400)]))
    return f"   {name:5s}{y.sum():4.0f} calls   " + "   ".join(f"{lo}-{min(hi, 181) - 1}: x{b[i]:.2f} ({q[0, i]:.2f} to {q[1, i]:.2f})" for i, (lo, hi) in enumerate(zip(edges[:-1], edges[1:])))


def clusters(r):
    """[(whales, calls)]: directions with less than NEAR degrees to the next one belong together"""
    o = np.argsort(r.heard)
    h, y = r.heard[o], shares(r)[o]
    cut = np.flatnonzero(np.diff(np.r_[h, h[0] + 360]) >= NEAR)
    if len(cut) < 2:
        return [(len(h), y.sum())]
    return [(len(i), y[i].sum()) for a, b in zip(np.r_[cut[-1] - len(h), cut[:-1]], cut) for i in [np.arange(a + 1, b + 1) % len(h)]]


def by_cluster(a):
    name, seasons = a
    C = [(n, y, day(r), week(r)) for r in read(seasons) if len(r.heard) for n, y in clusters(r)]
    n, y = np.array([c[0] for c in C]), np.array([c[1] for c in C])
    h, lo, hi = interval(slopes(np.log(n), [c[2] for c in C], [c[3] for c in C])(y))
    return (f"   {name:5s}calls for 100 clusters of 1, 2, 3, 4 or more whales: " + ", ".join(f"{100 * y[g].mean():.1f} of {g.sum()}" for g in (n == 1, n == 2, n == 3, n > 3))
            + f".   Calls of a cluster = rate of its day x size ** h, h {h:.2f} ({lo:.2f} to {hi:.2f})")


def seen(R):
    """{name: [(label, whales, calls, calls / expected, low, high, the same if a company called like one whale)]}. Expected: an equal share for every hunting whale of the day"""
    Q = [r for r in R if len(r.heard)]
    n = np.array([len(r.heard) for r in Q for _ in r.heard])
    near = np.concatenate([(angles(r) < NEAR).sum(1) for r in Q])
    y, k, w = np.concatenate([shares(r) for r in Q]), number([day(r) for r in Q for _ in r.heard]), number([week(r) for r in Q for _ in r.heard])
    total = np.bincount(k, y)
    equal = (total / np.bincount(k))[k]                               # every whale of the day
    voice = (total / np.bincount(k, 1 / n))[k] / n                    # every recording of the day with a whale or more
    times, out = draw(w.max() + 1, 4000), {}
    for name, v, last in (("hunting whales in the recording", n, 6), ("others closer than 30 degrees", near, 2)):
        out[name] = []
        for c in range(v.min(), last + 1):
            g = (v == c) | (c == last) & (v > last)
            s, e = (np.bincount(w[g], q[g], w.max() + 1) for q in (y, equal))
            lo, hi = limits((times @ s) / (times @ e))
            out[name].append((f"{c}{' or more' if c == last else ''}", g.sum(), s.sum(), s.sum() / e.sum(), lo, hi, voice[g].sum() / e.sum()))
    return out


def main():
    S = [(s, (s,)) for s in SEASONS] + [("all", SEASONS)]
    wide, fine = (0, NEAR, 90, 200), (0, 16, 20, 30, 45, 90, 200)
    with Pool(4) as p:
        one = p.map_async(neighbours, [(*s, False, wide) for s in S] + [(*S[-1], False, fine)], chunksize=1)
        same = p.map_async(neighbours, [(*s, True, wide[:3]) for s in S], chunksize=1)
        group = p.map_async(by_cluster, S)
        print("1. slow clicks of a hunting whale for each other one, by the angle between them in degrees, whales of one day compared. Two whales of a list are 13 degrees apart or more", *one.get(), sep="\n")
        print("2. the same, whales of one recording compared", *same.get(), sep="\n")
        print("3. clusters", *group.get(), sep="\n")
    R = read(SEASONS)
    print("4. calls seen / expected if every hunting whale of the day made as many")
    for name, v in seen(R).items():
        print(f"   {name}\n" + "\n".join(f"      {a:10s} {n:6d} whales {c:4.0f} calls   {o:.2f} ({lo:.2f} to {hi:.2f})" + (f"   {u:.2f} if a company called like one whale" if name[0] == "h" else "") for a, n, c, o, lo, hi, u in v))
    Q = [r for r in R if len(r.heard)]
    print("5. all seasons: g {:.2f} ({:.2f} to {:.2f})".format(*interval(company(Q)([meets(r.heard, r.callers, MATCH) for r in Q]))))
    line(R)


if __name__ == "__main__":
    main()
