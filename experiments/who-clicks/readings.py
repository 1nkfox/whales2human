"""readings.py TABLE.csv: added after the score, no vote. Where the words of plan.md leave a choice, the counts under the other reading. And question 2 by raw arrival times, no direction worked out"""
import contextlib
import csv
import gzip
import io
from pathlib import Path

import numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    import parts
    import score as q
R, own = q.R, dict(A=("A1", "A2", "A3"), B=("B1", "B2", "B3"))
count = lambda rows: f"{sum(r[3] for r in rows)} of {len(rows)}"


def once(rows, nearest=False):
    """Mean over pairs of males of the share right, the pairs formed from these rows alone"""
    pairs, by = [], {}
    for i, _, _, right, _, _, a, b in rows:
        at, a, b = (q.NIGHT[i], R["site"][i]), min(a, b), max(a, b)
        fit = [(max(q.gap(x, a), q.gap(y, b)), k) for k, (z, x, y) in enumerate(pairs) if z == at and max(q.gap(x, a), q.gap(y, b)) <= .12]
        k = (min(fit) if nearest else fit[0])[1] if fit else len(pairs)
        if not fit:
            pairs.append((at, a, b))
        by.setdefault(k, []).append(right)
    return f"{np.mean([np.mean(x) for x in by.values()]):.1%} of {len(by)}"


def alone(r):
    i, m = r[0], r[2]
    around = [k for x in (i, m) for k in q.heard[R["site"][x], round(float(R["time"][x]))] if k not in (i, m)]
    return not any(q.turn(k, i) <= 2 for k in around)


print("Rule 17, each pair of males once")
print("  a case that fits several pairs joins the nearest, not the first: question 1", once(parts.far, True), "pairs, question 2", once(parts.again, True))
print("  pairs formed anew in each part: both readable at the far place", once([r for r in parts.far if q.clear[r[5]][r[1]]]), "| deep hydrophone", once([r for r in parts.far if r[5] == "C"]),
      "| other group", once([r for r in parts.far if r[5] != "C"]), "| question 2, nobody else within 2 degrees", once([r for r in parts.again if alone(r)]))
print("Rule 15, chance from trains that are clear at their own group too:", parts.luck(parts.far, lambda i: (q.NIGHT != q.NIGHT[i]) & q.clear[R["site"][i]]))
tie = lambda f: sum(q.gap(R[f][m], R[f][i]) == q.gap(R[f][m], R[f][j]) for i, j, m, *_ in parts.again)
print(f"Rule 16, equally near to both whales counts as wrong: {tie('voice')} cases for the voice, {tie('gap')} for the pace")
print("Rule 18, only trains of the hydrophones' own group:")
for a, b in (("A1", "A2"), ("A3", "A2"), ("A1", "C"), ("A3", "C"), ("A2", "C"), ("B2", "C"), ("B1", "C"), ("B3", "C")):
    k = q.clear[a] & q.clear[b] & q.own & (R["site"] == a[0])
    x, y = R["voice" + a][k], R["voice" + b][k]
    print(f"  {a} and {b}: {np.median(y / x):.4f}, within .15 ms in {np.mean(q.gap(x, y) <= .15):.0%} of {k.sum()}")
even = lambda rows: [r for r in rows if abs(R["level"][r[0]] - R["level"][r[1]]) <= 3 and abs(R["gap"][r[0]] / R["gap"][r[1]] - 1) <= .1]
print("Equally loud and equally fast, with 10% of the other whale's pace, not of the smaller:", count(even(parts.far)), "and", count(even(parts.again)))

clicks = {}
for s in "AB":
    for r in csv.DictReader(gzip.open(Path(__file__).with_name(f"decisive-{s}.csv.gz"), "rt")):
        clicks.setdefault((int(r["time"]), s, float(r["way"])), {})[r["hydrophone"]] = np.array(r["clicks"].split(), float)


def delays(i):
    """Arrival at the second and third hydrophone after the first, ms, in the middle of the minute"""
    s = R["site"][i]
    a, *others = (clicks[round(float(R["time"][i])), s, float(R["way"][i])][h] for h in own[s])
    t = (a - 30000) / 1000
    middle = np.clip(0, t.min(), t.max())
    return np.array([np.polyval(np.polyfit(t, b - a, 2 if np.ptp(t) > 30 and len(t) > 12 else 1), middle) for b in others])


off = np.array([[np.linalg.norm(delays(m) - delays(k)) for k in (i, j)] for i, j, m, *_ in parts.again])
print(f"Question 2 by raw arrival times: the later clicks are nearer to the right whale's in {np.sum(off[:, 0] < off[:, 1])} of {len(off)} cases")
print("  within 15 ms of them: voice right in", count([r for r, d in zip(parts.again, off) if d[0] <= 15]), "| farther off:", count([r for r, d in zip(parts.again, off) if d[0] > 15]))
