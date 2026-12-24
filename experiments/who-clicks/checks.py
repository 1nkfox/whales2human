"""checks.py TABLE.csv CLICKS_DIR

Looks that decide nothing: they show how far the answers of score.py reach. Uses its tables and rules."""
import contextlib
import io
import sys
from datetime import datetime, timezone
from pathlib import Path

import numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    import score as q
R, v, rng = q.R, q.v, np.random.default_rng(1)

clear = q.clear[""] & q.own
print(f"a clear voice in {clear.sum()} of {q.own.sum()} trains ({clear.sum() / q.own.sum():.0%})")
pairs = [(i, j) for s, t, i, j in q.two if i < j and q.turn(i, j) >= 3]
apart = np.array([q.gap(v[i], v[j]) for i, j in pairs if clear[i] and clear[j]])
print(f"two whales 3 degrees or more apart in one minute: {len(pairs)} times. Both voices clear in {len(apart) / len(pairs):.0%}. Of these {np.mean(apart < q.DIFFER):.0%} are closer than .1 ms")

print("\none direction followed while no other whale is heard: is the voice still within .12 ms?")
rows, usual = [], []
for s in "AB":
    for n in np.unique(q.NIGHT):
        k = sorted(np.flatnonzero(q.own & (R["site"] == s) & (q.NIGHT == n)), key=lambda i: R["time"][i])
        c = [i for i in k if clear[i]]
        usual += [q.gap(v[i], v[j]) <= .12 for i, j in rng.choice(c, (20 * len(c), 2)) if i != j] if len(c) > 1 else []
        for x, i in enumerate(k):
            last = i
            for m in k[x + 1:] if clear[i] else []:
                if not 0 < R["time"][m] - R["time"][last] <= 600 or q.turn(m, last) > 4:
                    break
                last = m
                rows += [(round((R["time"][m] - R["time"][i]) / 60), q.gap(v[m], v[i]) <= .12)] if clear[m] else []
rows = np.array(rows)
for a, b in ((1, 3), (4, 6), (7, 15), (16, 60)):
    x = rows[(rows[:, 0] >= a) & (rows[:, 0] <= b), 1]
    print(f"  {a} to {b} minutes later {x.mean():.0%} of {len(x)}" if len(x) else f"  {a} to {b} minutes later: none")
print(f"  any two minutes of one night and group {np.mean(usual):.0%}")

print("\nfound again, by minutes later")
for d in (60, 120, 180):
    r = np.array([[q.gap(R[f][m], R[f][i]) < q.gap(R[f][m], R[f][j]) for f in ("voice", "gap", "level")] for s, t, i, j in q.two
                  if q.clear[""][i] and q.clear[""][j] and q.turn(i, j) >= 5 and q.gap(v[i], v[j]) >= q.DIFFER
                  for m in q.heard.get((s, t + d), []) if q.clear[""][m] and q.turn(m, i) <= 2 and q.turn(m, j) >= 3]).reshape(-1, 3)
    print(f"  {d // 60}: voice {r[:, 0].mean():.0%}, pace {r[:, 1].mean():.0%}, loudness {r[:, 2].mean():.0%} of {len(r)}")

print("\nhow long a voice stays: pairs of single minutes with voices within .03 ms, times the usual (.1 to .25 ms)")
k = np.flatnonzero(q.clear[""] & q.own)
D, T, N = (abs(np.subtract.outer(x, x)) for x in (v[k], R["time"][k] / 60, q.NIGHT[k]))
up = np.triu(np.ones_like(D, bool), 1)
for name, m in [(f"{a} to {b} min", (N == 0) & (T > a - .5) & (T <= b + .5)) for a, b in ((1, 1), (2, 5), (6, 20), (21, 80), (81, 480))] + \
               [(f"{a} to {b} nights", (N >= a) & (N <= b)) for a, b in ((1, 2), (3, 7), (8, 13), (14, 24), (25, 60))]:
    d = D[up & m]
    if len(d):
        print(f"  {name}: {np.mean(d < .03) / .03 / (np.mean((d >= .1) & (d < .25)) / .15):.2f} ({len(d)} pairs)")

print("\nnoise at the group's hydrophones, dB, in the 30 minutes after the later end minus the 30 before")
noise = {}
for n in sorted({datetime.fromtimestamp(t // 600 * 600, timezone.utc) for t in R["time"]}):
    p = Path(sys.argv[2]) / f"{n:%Y-%m-%d--%H-%M-%S}.npz"
    if p.exists():
        with np.load(p) as z:
            for c in range(7):
                for m in range(10):
                    x = z[f"a{c}"][z[f"t{c}"] // 60 == m, 1]
                    noise[c, int(n.timestamp()) + 60 * m] = np.median(x) if len(x) else np.nan
p = q.couples(True, False)
change = {0: [], 1: []}
for x, y, close, one in p:
    if one:
        end = (q.A[x][1] + 1) * 86400 + 60 * max(q.A[x][3], q.A[y][3])
        side = lambda a, b: np.nanmedian([noise.get((c, int((end + 60 * m) // 60 * 60)), np.nan) for c in ((0, 1, 2) if q.A[x][0] == "A" else (4, 5, 6)) for m in range(a, b)])
        change[close].append(side(1, 31) - side(-30, 0))
for c, name in ((1, "fell silent together"), (0, "did not")):
    print(f"  {name}: {len(change[c])} pairs, middle {np.nanmedian(change[c]) if change[c] else np.nan:+.1f}", *(f"{x:+.1f}" for x in sorted(change[c])[-12:]))
