"""Checks made after the review of #1979.

    python3 review.py scores held-out.csv files.csv          from the tables, two minutes
    python3 review.py lines held-out.csv clicks.npz          from the kept clicks, ten minutes: are the lines whales, is a pair one whale and its echo?
    python3 review.py clicks held-out.csv OUT clicks.npz     makes clicks.npz. OUT: the click tables of buoys.py detect"""
import csv
import sys
from pathlib import Path

import numpy as np

import score as Q


def ratio(d, z, p):
    s, c, N, M = Q.score(d["day"][p[:, 0]], d["encounter"][p[:, 0]], z[p[:, 0]], z[p[:, 1]])
    return s, c, N, M


def scores(table, files):
    d = Q.read([table])
    y, p = np.log(d["pace"]), Q.pairs(d)
    k = np.unique(p)
    z = Q.centred(d, k, y)
    big = np.array(["24", "29"])
    say = lambda name, q, v=z: Q.line(name, d, v, q)
    e = d["encounter"][p[:, 0]]
    print("Pairs by encounter:", dict(zip(*(x.tolist() for x in np.unique(e, return_counts=True)))))
    print("The two crowded encounters, 24 and 29")
    q = p[~np.isin(e, big)]
    say("rule 1 without them", q, Q.centred(d, np.unique(q), y))
    Q.size(d, p, z, "rule 2 with them", np.ones(len(y), bool))
    Q.size(d, p, z, "rule 2 without them", ~np.isin(d["encounter"], big))
    print("Two small whales, under 5 ms, zero set in two ways")
    small = (d["clear"] == 1) & (d["spacing"] < 5)
    q = p[small[p].all(1)]
    say("against other small whales", q, Q.centred(d, np.unique(q), y))
    say("against all whales with company", q)
    raw = list(csv.DictReader(open(table)))
    drift = np.array([r["drift"] for r in raw])
    print("Same recording against another recording of the same day of an encounter. The same least difference in delay for both")
    rows = []
    for u in np.unique(d["day"][k]):
        m = k[d["day"][k] == u]
        a, b = (x.ravel() for x in np.meshgrid(m, m))
        rows.append(np.c_[a, b][a < b])
    allp = np.concatenate(rows)
    same = d["file"][allp[:, 0]] == d["file"][allp[:, 1]]
    lag = abs(d["delay"][allp[:, 0]] - d["delay"][allp[:, 1]])
    hours = abs(d["hour"][allp[:, 0]] - d["hour"][allp[:, 1]])
    together = np.minimum(d["end"][allp[:, 0]], d["end"][allp[:, 1]]) - np.maximum(d["start"][allp[:, 0]], d["start"][allp[:, 1]]) >= Q.OVERLAP
    for near in (99, 1.5):
        for apart in (0.3, 1, 2):
            i, j = allp[same & together & (lag >= apart)], allp[~same & (lag >= apart) & (hours <= near)]
            days = np.intersect1d(d["day"][i[:, 0]], d["day"][j[:, 0]])
            i, j = (x[np.isin(d["day"][x[:, 0]], days)] for x in (i, j))
            get = lambda x: ratio(d, z, x)
            (s, _, N, M), (t, _, A, B) = get(i), get(j)
            enc = np.array([u.rsplit("-", 1)[0] for u in np.unique(d["day"][i[:, 0]])])
            c = [(g @ N) / (g @ M) - (g @ A) / (g @ B) for g in Q.draws(enc, 4000) if g @ M > 0 and g @ B > 0]
            lo, hi = np.percentile(c, [2.5, 97.5])
            print(f"  {apart:g} ms, {'same day' if near > 9 else 'up to 1.5 h'}: {s:+.2f} ({len(i)} pairs) against {t:+.2f} ({len(j)}), difference {s - t:+.2f} ({lo:+.2f} to {hi:+.2f}), {len(days)} days, {len(np.unique(enc))} encounters")
    w = np.minimum(np.unique(d["day"][p[:, 0]], return_counts=True)[1], Q.FULL)
    _, _, N, M = ratio(d, z, p)
    print(f"Weight of the heaviest day {M.max() / M.sum():.0%}. Files with a whale {len(np.unique(d['file']))}, with a pair {len(np.unique(d['file'][p[:, 0]]))}, encounters with a whale {len(np.unique(d['encounter']))}")


def clicks(table, out, to):
    """The clicks from which whales were built, of every recording with a whale: time in s, delay between the hydrophones in ms"""
    files, t, y, n = np.unique(Q.read([table])["file"]), [], [], []
    for f in files:
        d = np.load(Path(out) / (f + ".npz"))["d"]
        g = (d[:, 4] < 0.35) & (d[:, 3] > 0.6) & (d[:, 2] > 9)
        t.append(d[g, 0])
        y.append(d[g, 1])
        n.append(g.sum())
    np.savez_compressed(to, name=files, clicks=np.array(n), time=np.concatenate(t), delay=np.concatenate(y))
    print(len(files), "recordings,", sum(n), "clicks,", Path(to).stat().st_size // 1000, "kB")


def lines(table, extract):
    """Two checks of after.py from the kept clicks: whales with the delays shuffled, and pairs that are a whale and its drifting echo"""
    import after as A
    import buoys as B
    z = np.load(extract)
    cut = np.cumsum(z["clicks"])[:-1]
    click = dict(zip(z["name"].tolist(), zip(np.split(z["time"].astype(float), cut), np.split(z["delay"].astype(float), cut))))
    d, rows = Q.read([table]), list(csv.DictReader(open(table)))
    found, share = [], []
    for t, y in click.values():
        for m, delay in enumerate((y, np.random.default_rng(1).permutation(y))):
            for k in B.follow(t, delay):
                k = k[np.r_[True, np.diff(t[k]) > 0.12]]
                i = B.steady(t[k])
                if len(i) >= B.LEAST:
                    found.append((m, len(k), len(i)))
    found = np.array(found)
    for m, name in enumerate(("as recorded", "delays shuffled among the clicks")):
        x = found[found[:, 0] == m]
        print(f"  {name}: {len(x)} lines with a steady rhythm, {(x[:, 2] >= 0.4 * x[:, 1]).sum()} with four tenths steady intervals or more")
    p = Q.pairs(d)
    for i, j in p:
        t, y = click[d["file"][i]]
        all_lines = [k[np.r_[True, np.diff(t[k]) > 0.12]] for k in B.follow(t, y)]
        a, b = (t[next(k for k in all_lines if abs(t[k[0]] - d["start"][q]) < 0.06 and abs(t[k[-1]] - d["end"][q]) < 0.06 and len(k) == int(rows[q]["clicks"]))] for q in (i, j))
        share.append([max(A.moving(a, b + m), A.moving(b + m, a)) for m in (0, 13.7)])
    share = np.array(share)
    print(f"  {(share[:, 0] >= 0.5).sum()} of {len(p)} pairs share half of their clicks at a drifting delay, {(share[:, 1] >= 0.5).sum()} after moving one whale by 13.7 s")


if __name__ == "__main__":
    dict(scores=scores, clicks=clicks, lines=lines)[sys.argv[1]](*sys.argv[2:])
