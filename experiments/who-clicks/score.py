"""score.py TABLE.csv

Does the voice of a male sperm whale say who clicks, does he stay for days, does another leave with him? All rules are in plan.md."""
import sys
from collections import defaultdict
from datetime import datetime, timezone

import numpy as np

DEPTH = dict(A1=42.6, A2=65.8, A3=45.5, C=288.5, B1=83.5, B2=77.6, B3=101.3)          # m
CLEAR, SHORTEST, ECHO, DIFFER, DRAWS = 2.0, 5.75, .3, .10, 10000
rng = np.random.default_rng(20231217)
R = np.genfromtxt(sys.argv[1], delimiter=",", names=True, dtype=None, encoding=None)
NIGHT = ((R["time"] + 4 * 3600) // 86400).astype(int) - 1                             # the evening it begins
day = lambda n: datetime.fromtimestamp(int(n) * 86400, timezone.utc).strftime("%d %b")
turn = lambda i, j: abs((R["way"][i] - R["way"][j] + 180) % 360 - 180)
clear = {f: (R["quality" + f] >= CLEAR) & (R["voice" + f] > SHORTEST) for f in ["", "A", "B", *DEPTH]}
own = R["share"] < ECHO
heard = defaultdict(list)
for i in np.flatnonzero(own):
    heard[R["site"][i], round(float(R["time"][i]))].append(i)
two = [(s, t, i, j) for (s, t), k in heard.items() for i in k for j in k if i != j]


def interval(rows, f):
    """95% of f over nights drawn with replacement; the first column of rows is the night"""
    by = [rows[rows[:, 0] == n] for n in np.unique(rows[:, 0])]
    v = [f(np.concatenate([by[k] for k in rng.integers(0, len(by), len(by))])) for _ in range(DRAWS)]
    return "%.0f%% to %.0f%%" % tuple(100 * np.quantile(v, [.025, .975]))


def tell(title, rows, col):
    if not len(rows):
        return print(f"  {title}: no case")
    most = rows[:, 0] == max(set(rows[:, 0]), key=list(rows[:, 0]).count)
    rest = f"{rows[~most, col].mean():.0%}" if (~most).any() else "none"
    print(f"  {title}: right in {int(rows[:, col].sum())} of {len(rows)}, {rows[:, col].mean():.1%} ({interval(rows, lambda x: x[:, col].mean())}), "
          f"{len(set(rows[:, 0]))} nights, {rest} without the fullest one; {np.mean([rows[rows[:, 1] == p, col].mean() for p in set(rows[:, 1])]):.0%} if each of {len(set(rows[:, 1]))} pairs of males counts once")


PAIRS = []


def males(n, s, a, b):
    """number of the pair of males: same night and group, both voices within .12 ms of its first case"""
    for k, p in enumerate(PAIRS):
        if p[:2] == (n, s) and max(abs(p[2] - a), abs(p[3] - b)) <= .12:
            return k
    PAIRS.append((n, s, a, b))
    return len(PAIRS) - 1


v = R["voice"]
print(f"{len(R)} trains on {len(set(NIGHT))} nights, {day(NIGHT.min())} to {day(NIGHT.max())}; echoes {np.sum(~own)}; clear voice {np.sum(clear[''] & own)}; "
      f"two or more whales in {sum(len(k) > 1 for k in heard.values())} of {len(heard)} minutes")

print("\n1. FAR EARS. Two whales at one group. Which of them did the far hydrophones hear?")
far = []
for s, t, i, j in two:
    a, b = R["voice" + s][i], R["voice" + s][j]
    if clear[s][i] and clear[s][j] and turn(i, j) >= 3:
        for f in ("C", "AB".replace(s, "")):
            if clear[f][i]:
                far.append((NIGHT[i], males(NIGHT[i], s, a, b), abs(R["voice" + f][i] - a) < abs(R["voice" + f][i] - b), abs(a - b) >= DIFFER, f == "C"))
far = np.array(far, float).reshape(-1, 5)
apart = far[:, 3] == 1
tell("voices .1 ms or more apart", far[apart], 2)
tell("  the deep hydrophone", far[apart & (far[:, 4] == 1)], 2)
tell("  the other group", far[apart & (far[:, 4] == 0)], 2)
tell("closer voices", far[~apart], 2)
print("  by night:", ", ".join(f"{day(n)} {int(x[:, 2].sum())}/{len(x)}" for n in np.unique(far[apart, 0]) for x in [far[apart & (far[:, 0] == n)]]))

print("\n2. FOUND AGAIN. Two whales at one group. Which of them is heard one to three minutes later?")
again = []
for s, t, i, j in two:
    if clear[""][i] and clear[""][j] and turn(i, j) >= 5:
        for m in (m for k in (60, 120, 180) for m in heard.get((s, t + k), []) if clear[""][m] and turn(m, i) <= 2 and turn(m, j) >= 3):
            again.append((NIGHT[i], males(NIGHT[i], s, v[i], v[j]), *(abs(R[f][m] - R[f][i]) < abs(R[f][m] - R[f][j]) for f in ("voice", "gap", "level")), abs(v[i] - v[j]) >= DIFFER))
again = np.array(again, float).reshape(-1, 6)
apart = again[:, 5] == 1
for k, name in enumerate(("voice", "pace", "loudness"), 2):
    tell(name, again[apart], k)
if apart.any():
    print("  voice above pace by", interval(again[apart], lambda x: (x[:, 2] - x[:, 3]).mean()), "points, above loudness by", interval(again[apart], lambda x: (x[:, 2] - x[:, 4]).mean()))
tell("closer voices, voice", again[~apart], 2)

print("\n3. NOT AN ECHO. The same clicks at a shallow and a deeper hydrophone")
for a, b in (("A1", "A2"), ("A3", "A2"), ("A1", "C"), ("A3", "C"), ("A2", "C"), ("B2", "C"), ("B1", "C"), ("B3", "C")):
    m = clear[a] & clear[b] & own
    if m.any():
        x, y = R["voice" + a][m], R["voice" + b][m]
        print(f"  {a} and {b}: {DEPTH[b] / DEPTH[a]:.2f} times as deep, spacing {np.median(y / x):.3f} times as long in {m.sum()} trains; within .15 ms in {np.mean(abs(x - y) < .15):.0%}")

GAP, LEAST, SAME, OTHER, CLOSE = 45, 4, .12, .25, 10                                  # minutes, trains, ms, ms, minutes


def visits():
    """(group, night, first and last minute after midnight, voice, {minute: train})"""
    out = []
    for s in "AB":
        for n in np.unique(NIGHT):
            open_ = []
            for i in sorted(np.flatnonzero(clear[""] & own & (R["site"] == s) & (NIGHT == n)), key=lambda i: (R["time"][i], v[i])):
                c = [(d, k) for k, w in enumerate(open_) if R["time"][i] - R["time"][w[-1]] <= GAP * 60 and (d := abs(np.median(v[w[-9:]]) - v[i])) <= SAME]
                if not c:
                    open_.append([i])
                elif R["time"][open_[min(c)[1]][-1]] < R["time"][i]:
                    open_[min(c)[1]].append(i)
            minute = lambda i: round((R["time"][i] - (n + 1) * 86400) / 60, 1)
            out += [(s, n, minute(w[0]), minute(w[-1]), np.median(v[w]), {minute(i): i for i in w}) for w in open_ if len(w) >= LEAST]
    return out


A = visits()
S, N, V = np.array([a[0] for a in A]), np.array([a[1] for a in A]), np.array([a[4] for a in A])
print(f"\n{len(A)} visits (a voice heard in {LEAST} or more minutes, with no silence over {GAP}) on {len(set(N))} nights")

print("\n4. THE SAME MALES STAY. Pairs of visits on different nights with voices within .03 ms, against .1 to .25 ms")
D, up = abs(V[:, None] - V[None]), np.triu(np.ones((len(V), len(V)), bool), 1)
like, wide = up & (D < .03), up & (D >= .1) & (D < .25)
excess = lambda m: like[m].sum() / .03 / (wide[m].sum() / .15) if wide[m].any() else np.nan
nights, at = np.unique(N, return_inverse=True)


def contrast(names):
    L = abs(names[at][:, None] - names[at][None])
    return excess((L >= 1) & (L <= 7)), excess(L >= 14)


a, b = contrast(nights)
null = np.array([np.subtract(*contrast(rng.permutation(nights))) for _ in range(DRAWS)])
print(f"  1 to 7 nights apart {a:.2f} times the usual, 14 or more {b:.2f}; difference {a - b:+.2f}, p = {(1 + np.sum(null >= a - b)) / (1 + np.sum(~np.isnan(null))):.4f} with the nights in random order")
L = abs(N[:, None] - N[None])
print("  by nights apart:", ", ".join(f"{x}-{y} {excess(m):.2f} ({like[m].sum()} like)" for x, y in ((1, 1), (2, 3), (4, 7), (8, 13), (14, 24), (25, 60)) for m in [(L >= x) & (L <= y)] if wide[m].any()))

print(f"\n5. LEAVING TOGETHER. Two males heard at once. Do both fall silent for {GAP} minutes within {CLOSE} minutes of each other?")


def pairs(ends, cross):
    """Overlapping visits of males OTHER ms apart: (x, y, close in time, really one night)"""
    e, out = 3 if ends else 2, []
    for x in range(len(A)):
        for y in range(x):
            a, b = A[x], A[y]
            if (a[0] == b[0]) == cross or abs(a[4] - b[4]) < OTHER or (max(a[3], b[3]) >= 240 - GAP if ends else min(a[2], b[2]) <= GAP - 240):
                continue
            if (both := a[5].keys() & b[5].keys()) and (a[1] != b[1] or cross or max(turn(a[5][k], b[5][k]) for k in both) >= 3):
                out.append((x, y, abs(a[e] - b[e]) <= CLOSE, a[1] == b[1]))
    return np.array(out, int).reshape(-1, 4)


def shuffled():
    """every visit gets the night of another visit to its group"""
    m = np.empty(len(A), int)
    for s in "AB":
        m[S == s] = rng.permutation(N[S == s])
    return m


for title, ends, cross in (("one group, ends", True, False), ("one group, beginnings", False, False), ("the two groups, ends", True, True), ("the two groups, beginnings", False, True)):
    p = pairs(ends, cross)
    one = p[:, 3] == 1
    if len(set(N[p[one, 0]])) < 2 or one.all():
        print(f"  {title}: {one.sum()} pairs of one night, too few")
        continue

    def test(drop=None):
        q = p[(N[p[:, 0]] != drop) & (N[p[:, 1]] != drop)]
        got, null = q[q[:, 3] == 1, 2].mean(), []
        for _ in range(DRAWS):
            m = shuffled()
            w = m[q[:, 0]] == m[q[:, 1]]
            null.append(q[w, 2].mean() if w.any() else np.nan)
        null = np.array(null)
        null = null[~np.isnan(null)]
        return got, np.median(null), (1 + np.sum(abs(null - null.mean()) >= abs(got - null.mean()) - 1e-12)) / (1 + len(null))
    n = {k: (int(x.sum()), len(x)) for k in np.unique(N[p[one, 0]]) for x in [p[one & (N[p[:, 0]] == k), 2]]}
    top = max(n, key=lambda k: n[k])
    print(f"  {title}: same night {p[one, 2].sum()} of {one.sum()}, {p[one, 2].mean():.0%} ({interval(np.c_[N[p[one, 0]], p[one, 2]], lambda x: x[:, 1].mean())}), other nights {p[~one, 2].sum()} of {np.sum(~one)} ({p[~one, 2].mean():.0%}), p = {test()[2]:.4f}; without {day(top)} {test(top)[0]:.0%}, p = {test(top)[2]:.4f}")
    print("    by night:", ", ".join(f"{day(k)} {a}/{b}" for k, (a, b) in n.items()))
