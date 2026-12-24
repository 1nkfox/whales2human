"""Check the TBB assignments in Figs. 3d and 5b, then the candidate S10 excerpt."""

import csv
import hashlib
import sys
from itertools import product
from pathlib import Path

import numpy as np
from scipy.io import loadmat

sys.path.insert(0, str(Path(__file__).resolve().parent))
from score import source, vector, template, reversed_gaps, unit
from phase_free import S19A

TAGS = ("sw14_119a", "sw14_119b")
SHIFTS = np.r_[0, np.arange(-170, -9), np.arange(10, 171)] / 10
# First IDs on a and b, then counts in coda order. Figure 5b is the end of S10.
RUNS = (
    (8456, 8546, [5] * 15),
    (8471, 8566, [5] * 5 + [6]),
    (8530, 8624, [5, 7, 7]),
    (8516, 8610, [8] + [5] * 14 + [7, 7]),
)


def annotations(rows, side):
    calls = {}
    for line, row in enumerate(rows, 2):
        if row["Tag"] != "sw119" + "ab"[side]:
            continue
        n = int(row["nClicks"])
        start = float(row["TsTo"])
        g = np.array([float(row[f"ICI{k}"]) for k in range(1, n)])
        t = start + np.r_[0, np.cumsum(g)]
        end = start + float(row["Duration"])
        if 3 <= n <= 41 and np.all(np.isfinite(g) & (g > 0)):
            end = max(end, t[-1])
        key = int(row["codaNUM2018"])
        assert key not in calls
        calls[key] = (start, end, g, row["Focal"], line)
    return calls


def paired(a, b):
    # #1940, preserving CSV order for exact ties.
    pairs = [
        (i, j, x - y)
        for (i, (x, _, s, _, _)), (j, (y, _, t, _, _)) in product(a.items(), b.items())
        if len(s) == len(t) >= 2 and np.all(abs(s - t) <= 0.002)
    ]
    bins, counts = np.unique(np.rint([v for _, _, v in pairs]), return_counts=True)
    pairs = [p for p in pairs if abs(p[2] - bins[counts.argmax()]) <= 5]
    median = np.median([p[2] for p in pairs])
    for k in (0, 1):
        keep = {}
        for p in pairs:
            key = p[k]
            if key not in keep or abs(p[2] - median) < abs(keep[key][2] - median):
                keep[key] = p
        pairs = list(keep.values())
    links = {(i, j): a[i][3] == b[j][3] == "1.0" for i, j, _ in pairs}
    print("matches, double", len(links), sum(links.values()))
    for first, second, counts in RUNS:
        keys = [(first + k, second + k) for k in range(len(counts))]
        assert all(b[j][3] == "1.0" and a[i][3] in ("0.0", "1.0") for i, j in keys)
        if second == 8610:
            assert all(
                (a[i][4], b[j][4]) == (3573 + k, 3667 + k)
                for k, (i, j) in enumerate(keys)
            )
        err = max(abs(a[i][2] - b[j][2]).max() for i, j in keys)
        print(
            second,
            "double, largest gap error ms",
            sum(links[k] for k in keys),
            round(err * 1000, 6),
        )


def train(side, marks, calls, wear):
    blocks = []
    faults = [(0, 1.2)]
    if side:
        faults.extend([(1021.2, 1021.3), (2819.8, 2819.8)])
    safe = []
    g = np.diff(marks)
    for run in np.split(marks, np.flatnonzero((g < 0.25) | (g > 1.5)) + 1):
        for t in run[: len(run) // 48 * 48].reshape(-1, 48):
            if t[0] < wear[0] + 48 or t[-1] > wear[1] - 48:
                continue
            if any(
                t[0] <= end + 60 and t[-1] >= start - 60
                for start, end, *_ in calls.values()
            ):
                continue
            blocks.append(t)
            safe.append(
                not any(
                    t[0] <= end + 19 and t[-1] >= start - 19 for start, end in faults
                )
            )
    print(TAGS[side], "blocks, away from pressure flags", len(blocks), sum(safe))
    assert sum(safe) >= 20
    return blocks, safe


def windows(d, t):
    pos = (SHIFTS[:, None] + t) * 10
    i = pos.astype(int)
    j = i[:, :, None] + np.arange(-3, 2)
    f = (pos - i)[:, :, None, None]
    z = ((1 - f) * d[j] + f * d[j + 1]).reshape(len(pos), len(t), 15)
    assert j.min() >= 0 and j.max() + 1 < len(d) and np.isfinite(z).all()
    return z


def scores(side, calls, marks, folder, pins, wear):
    series, clean = [], []
    for run in RUNS:
        ids = range(run[side], run[side] + len(run[2]))
        for k, n in zip(ids, run[2], strict=True):
            lo, hi, g, *_ = calls[k]
            assert len(g) == n - 1 and np.all(np.isfinite(g) & (g > 0))
            assert lo >= wear[0] + 48 and hi <= wear[1] - 48
            series.append(lo + np.r_[0, np.cumsum(g)])
            clean.append(
                not any(
                    lo - 0.4 <= y and hi + 0.4 >= x
                    for i, (x, y, *_) in calls.items()
                    if i not in ids
                )
            )
    blocks, safe = train(side, marks, calls, wear)
    path = folder / (TAGS[side] + "prh10.mat")
    assert hashlib.sha256(path.read_bytes()).hexdigest() == pins[path.name]
    raw = loadmat(path, variable_names=["A", "M", "fs"], squeeze_me=True)
    assert raw["fs"] == 10
    out = []
    for key in ("A", "M"):
        d = np.diff(raw[key].astype(float), 2, axis=0)
        v = np.stack([vector(d, t) for t in blocks])
        w = template(v)
        z = windows(d, np.concatenate(series))
        out.append(unit(z) @ w)
        if key == "A":
            alt = windows(d, np.concatenate([reversed_gaps(t) for t in series]))
            out.extend(
                [unit(alt) @ w, unit(z) @ template(v[safe]), np.linalg.norm(z, axis=2)]
            )
    return np.stack(out), np.array(clean)


def rank(y):
    return 1 + np.count_nonzero(y[1:] >= y[0])


def report(name, a, b, part, subset):
    keep = np.isin(part, subset)
    print(name, len(subset), sum(keep))
    if not len(subset):
        return
    for label, x, y in zip(
        ("A", "reversed", "fault screen", "length", "M"),
        a[:, :, keep],
        b[:, :, keep],
        strict=True,
    ):
        values = (x.mean(1), y.mean(1), (y - x).mean(1))
        print(
            label,
            "a, b, b-a (rank)",
            " ".join(f"{u[0]:.6f} ({rank(u)})" for u in values),
        )
    diff = b[0] - a[0]
    c = np.array([diff[0, part == k].mean() for k in subset])
    print("A by coda", c.round(4), "positive", sum(c > 0), "equal", round(c.mean(), 5))
    if len(subset) > 1:
        omit = np.stack([diff[:, keep & (part != k)].mean(1) for k in subset])
        ranks = list(map(rank, omit))
        halves = np.split(subset, [len(subset) // 2])
        print("A halves", *(round(diff[0, np.isin(part, h)].mean(), 5) for h in halves))
        print(
            "A omit",
            round(omit[:, 0].min(), 5),
            round(omit[:, 0].max(), 5),
            min(ranks),
            max(ranks),
        )


def main(table, folder, path):
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    with table.open("rb") as f:
        assert hashlib.file_digest(f, "sha256").hexdigest() == source.edge.SHA256
    assert hashlib.sha256(path.read_bytes()).hexdigest() == S19A
    with path.open(encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    dep = source.LABELS / "deployments.csv"
    assert (
        hashlib.sha256(dep.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
        == source.WEAR
    )
    with dep.open() as f:
        wear = {
            r["tag"]: (int(r["on_whale_s"]), int(r["off_whale_s"]))
            for r in csv.DictReader(f)
        }
    pins = {
        name: h
        for h, name in map(
            str.split, (source.LABELS / "inputs.sha256").read_text().splitlines()
        )
    }
    streams = source.next_click.read(table, TAGS)
    data = [annotations(rows, i) for i in range(2)]
    paired(*data)
    (a, ca), (b, cb) = [
        scores(i, data[i], streams[t], folder, pins, wear[t])
        for i, t in enumerate(TAGS)
    ]
    counts = np.concatenate([r[2] for r in RUNS])
    part = np.repeat(np.arange(len(counts)), counts)
    for name, which in [
        ("3d first", range(15)),
        ("3d second", range(15, 21)),
        ("5b", range(21, 24)),
        ("printed", range(24)),
        ("double", range(15, 24)),
        ("without 8571", np.delete(np.arange(24), 20)),
        ("S10", range(24, 41)),
    ]:
        idx = np.array(which)
        report(name, a, b, part, idx)
        if not (ca & cb)[idx].all():
            report(name + " screened", a, b, part, idx[(ca & cb)[idx]])


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
