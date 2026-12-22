"""Within a Dominica unit and date, do whales with longer pulse intervals click more slowly?

python size_pace.py IPI_dataset.xlsx              counts and power; prints nothing about the real relation
python size_pace.py IPI_dataset.xlsx --rehearse   the scoring path with pace dealt out at random
python size_pace.py IPI_dataset.xlsx --score      the frozen score; run once, after the plan is public
Needs numpy and openpyxl.
"""
import argparse, collections, hashlib, itertools
import numpy as np
import openpyxl

SHA = "8e54f3e28d422e004c0f9be8ede57bc4be7744584ef63f45cf6561229749927e"
BIN, NEAR, ADULT = 0.10, 0.70, 2.7


def load(path):
    """Clicks by (unit, date, 'sys' or '1st', recording); sorted time and three pulse estimates."""
    assert hashlib.sha256(open(path, "rb").read()).hexdigest() == SHA, "another workbook"
    out = collections.defaultdict(list)
    num = lambda v: float(v) if isinstance(v, (int, float)) else np.nan
    for sheet in openpyxl.load_workbook(path, read_only=True):
        for r in list(sheet.iter_rows(values_only=True))[1:]:
            if isinstance(r[4], (int, float)):
                key = sheet.title, str(r[2])[:10], str(r[1]).strip()[:3], str(r[3]).strip()
                out[key].append((float(r[4]), *map(num, r[5:8])))
    return {k: np.array(sorted(v)) for k, v in sorted(out.items())}


def agreed(x, tol=0.10):
    """Mean of the two closest estimates where they agree within tol ms and lie in 1.8 to 5 ms."""
    pairs = [(0, 1), (0, 2), (1, 2)]
    gap = np.nan_to_num(np.stack([abs(x[:, a] - x[:, b]) for a, b in pairs], 1), nan=9.0)
    mid = np.stack([(x[:, a] + x[:, b]) / 2 for a, b in pairs], 1)
    row, best = np.arange(len(x)), gap.argmin(1)
    v = np.where(gap[row, best] <= tol, mid[row, best], np.nan)
    return np.where((v >= 1.8) & (v <= 5), v, np.nan)


def steady(t, most=1.25, least=10):
    """Stretches of 10+ clicks: gaps of 0.3 to 2 s, each within 25% of the one before."""
    g, i = np.diff(t), 0
    while i < len(g):
        j = i
        if 0.3 <= g[i] <= 2:
            while j + 1 < len(g) and 0.3 <= g[j + 1] <= 2 and abs(np.log(g[j + 1] / g[j])) < np.log(most):
                j += 1
            if j - i + 2 >= least:
                yield i, j + 2
        i = j + 1


def mode(v, h=0.08):
    grid = np.arange(1.8, 5, 0.01)
    return grid[np.exp(-0.5 * ((grid[:, None] - v[None]) / h) ** 2).sum(1).argmax()]


def trains(clicks, kind):
    """One row per train that sounds like one whale."""
    rows, seen = [], collections.Counter(k[3] for k in clicks if k[2] == kind)
    for (unit, date, k, rec), v in clicks.items():
        if k != kind or seen[rec] > 1:          # a name under two dates or units is dropped
            continue
        v = v[np.r_[True, np.diff(v[:, 0]) > 0.02]]
        ipi = agreed(v[:, 1:])
        for a, b in steady(v[:, 0]):
            x = ipi[a:b][~np.isnan(ipi[a:b])]
            if len(x) >= 8 and (abs(x - mode(x)) < 0.15).mean() >= NEAR:
                rows.append((unit, date, rec, mode(x), np.log(np.median(np.diff(v[a:b, 0])))))
    return rows


def cells(rows, floor=None, inside=False):
    """Trains of one unit, date and 0.1 ms size bin make one cell; each date weighs the same.

    Returns the trains kept, their cell, the cell's group, unit and size, and its weight."""
    keep = np.array([floor is None or r[3] >= floor for r in rows])
    names = [(r[0], r[1] + (r[2] if inside else ""), int(round(r[3] / BIN))) for r, k in zip(rows, keep) if k]
    table = sorted(set(names))
    of = np.array([table.index(n) for n in names])
    _, group = np.unique([a + b for a, b, _ in table], return_inverse=True)
    n = np.bincount(group)[group]
    return keep, of, group, np.array([a for a, *_ in table]), np.array([c * BIN for *_, c in table]), np.where(n > 1, 1 / n, 0)


def per_unit(design, pace):
    """For each unit: size x pace and size x size, both as differences within a group."""
    keep, of, group, unit, size, w = design
    inner = lambda v: v - (np.bincount(group, v) / np.bincount(group))[group]
    x, y = inner(size), inner(np.bincount(of, np.asarray(pace)[keep]) / np.bincount(of))
    units = np.unique(unit)
    return units, np.array([(w * x * y)[unit == u].sum() for u in units]), np.array([(w * x * x)[unit == u].sum() for u in units])


def flips(s):
    """Exact one-sided p: each unit's sum may as well have had the other sign."""
    s = s[s != 0]
    return (np.array(list(itertools.product((1, -1), repeat=len(s)))) @ s >= s.sum() - 1e-12).mean()


def spread(rows):
    """Scatter of log pace within unit and date."""
    y = np.array([r[4] for r in rows])
    _, k = np.unique([r[0] + r[1] for r in rows], return_inverse=True)
    n = np.bincount(k)
    return np.sqrt(((y - (np.bincount(k, y) / n)[k]) ** 2).sum() / (len(y) - len(n)))


def power(rows, floor, whales, own, blur, rng, effects=(0, 0.1, 0.2, 0.25, 0.3, 0.4), n=400):
    """Made-up pace on the real trains. `own` = share of the scatter that is each whale's own pace.

    blur 0: size is read without error. blur 0.12: a whale's reading wanders by 0.12 ms and the
    whales are drawn at random, so many trains sit far from their whale (harsh)."""
    design, sd = cells(rows, floor), spread(rows)
    x, unit = np.array([r[3] for r in rows]), np.array([r[0] for r in rows])
    out = []
    for b in effects:
        hit = 0
        for _ in range(n):
            y = rng.normal(0, sd * (1 - own) ** 0.5, len(x))
            for u in np.unique(unit):
                g = np.flatnonzero(unit == u)
                if blur:
                    mu = rng.choice(x[g], whales)
                    p = np.exp(-0.5 * ((x[g][:, None] - mu) / blur) ** 2) + 1e-9
                    j = ((p / p.sum(1, keepdims=True)).cumsum(1) > rng.random((len(g), 1))).argmax(1)
                else:
                    mu = np.quantile(x[g], (np.arange(whales) + 0.5) / whales)
                    j = abs(x[g][:, None] - mu).argmin(1)
                y[g] += rng.normal(0, sd * own ** 0.5, whales)[j] + b * (mu[j] if blur else x[g])
            hit += flips(per_unit(design, y)[1]) <= 0.05
        out.append(f"{b:g}: {hit / n:.2f}")
    print(f"  {whales} whales a unit, own pace {own:.1f}, size {'blurred' if blur else 'exact'} | found at slope", ", ".join(out))


def score(rows, pace, floor=None, inside=False):
    units, xy, xx = per_unit(cells(rows, floor, inside), pace)
    slope, k = xy.sum() / xx.sum(), xx > 0
    left = np.array([(xy.sum() - a) / (xx.sum() - b) for a, b in zip(xy[k], xx[k])])
    se = np.sqrt((len(left) - 1) / len(left) * ((left - left.mean()) ** 2).sum())
    print(f"  slope {slope:+.3f} log pace per ms, unit jackknife se {se:.3f}, one-sided p {flips(xy):.4f} "
          f"(slower), {flips(-xy):.4f} (faster)")
    print("  without", ", ".join(f"{u} {v:+.3f}" for u, v in zip(units[k], left)))


def main():
    a = argparse.ArgumentParser()
    a.add_argument("workbook")
    a.add_argument("--rehearse", action="store_true")
    a.add_argument("--score", action="store_true")
    a = a.parse_args()
    clicks, rng = load(a.workbook), np.random.default_rng(2026)
    for kind, name in (("sys", "systematic"), ("1st", "first clicks")):
        rows = trains(clicks, kind)
        pace = np.array([r[4] for r in rows])
        for label, floor, inside in (("within date", None, False), (f"within date, {ADULT} ms and up", ADULT, False),
                                     ("within recording", None, True)):
            keep, _, group, unit, _, w = cells(rows, floor, inside)
            print(f"{name}, {label}: {keep.sum()} trains, {len(set(group[w > 0]))} groups with two sizes, "
                  f"units {', '.join(sorted(set(unit[w > 0])))}")
            if a.score or a.rehearse:
                score(rows, rng.permutation(pace) if a.rehearse else pace, floor, inside)
            elif kind == "sys" and not inside:
                print(f"  scatter of log pace within a date {spread(rows):.3f}")
                for whales, own, blur in itertools.product((6, 10), (0.3, 0.7), (0, 0.12)):
                    power(rows, floor, whales, own, blur, rng)


if __name__ == "__main__":
    main()
