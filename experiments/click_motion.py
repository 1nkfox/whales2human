"""Can motion identify the tag listing a search train? See click-motion-plan.md."""

import csv
import hashlib
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.io import loadmat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / "click-maker"))
import click_maker as edge

LABELS = HERE / "behaviour-labels"
WEAR = "a0b497060102af95b64392ffe0b38e2e4267d6804df58b6800853fcb45f6a4ee"
PAIRS = [edge.CLOSE[i] for i in (0, 1, 3, 4)]


def sensors(folder):
    path = LABELS / "deployments.csv"
    assert hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest() == WEAR
    with path.open(encoding="utf8") as f:
        wear = {
            r["tag"]: (int(r["on_whale_s"]), int(r["off_whale_s"]))
            for r in csv.DictReader(f)
        }
    pins = {
        file: h
        for h, file in map(
            str.split, (LABELS / "inputs.sha256").read_text().splitlines()
        )
    }
    out = {}
    for pair in PAIRS:
        for tag in pair[:2]:
            p = Path(folder) / f"{tag}prh10.mat"
            with p.open("rb") as f:
                assert hashlib.file_digest(f, "sha256").hexdigest() == pins[p.name]
            data = loadmat(p, squeeze_me=True, variable_names=["A", "fs"])
            assert data["fs"] == 10 and data["A"].shape[1] == 3
            out[tag] = (*wear[tag], np.diff(data["A"].astype(float), 2, axis=0))
    return out


def strength(x):
    norm = np.linalg.norm(x, axis=2, keepdims=True)
    v = x / np.where(norm > 0, norm, 1)
    h = x.shape[1] // 2
    return (v[:, :h].mean(1) * v[:, h:].mean(1)).sum(1)


def score(tag, record, t, plant):
    on, off, d = record
    if tag == "sw15_091a":
        if t[0] - 18 > 6443.23:
            t = t - 11.23
        elif t[-1] + 18 >= 6432:
            return "skip"
    if t[0] < on + 48 or t[-1] > off - 48:
        return "wear"
    # Row i-1 of d is the difference centered at sample i.
    center = np.floor(10 * (t + np.array([0, -17, 17])[:, None]) + 0.5).astype(int)
    ix = center[:, :, None] + np.arange(-3, 2)
    if ix.min() < 0 or ix.max() >= len(d) or not np.isfinite(d[ix]).all():
        return "sensor"
    x = d[ix].reshape(3, len(t), 15)
    s = strength(x)
    if plant:
        x[0, :, 6] += 0.5 * np.linalg.norm(x[0], axis=1)
    return np.r_[s, strength(x[:1])]


def compare(tags, records, times, owner=None):
    a, b = (
        score(tag, records[tag], t, j == owner)
        for j, (tag, t) in enumerate(zip(tags, times))
    )
    for s in (a, b):
        if isinstance(s, str):
            return s
    return 0.5 + 0.5 * np.sign(a - b)


def blocks(tags, records, t, offset, spans, owner):
    loss, rows = Counter(), []
    gaps = np.diff(t)
    for run in np.split(t, np.where((gaps < 0.25) | (gaps > 1.5))[0] + 1):
        n, r = divmod(len(run), 48)
        loss["remainder_marks"] += r
        for block in run[: 48 * n].reshape(n, 48):
            if any(block[0] <= hi and block[-1] >= lo for lo, hi in spans):
                loss["near"] += 1
                continue
            v = compare(tags, records, (block, block - offset), owner)
            if isinstance(v, str):
                loss[v] += 1
            else:
                rows.append(v if owner == 0 else 1 - v)
    rejected = sum(loss[k] for k in ("near", "wear", "skip", "sensor"))
    assert loss["remainder_marks"] + 48 * (rejected + len(rows)) == len(t)
    hits = np.array(rows).reshape(-1, 4).sum(0)
    print(tags[owner], len(t), dict(loss), len(rows), "blocks, hits", *hits)
    return hits / len(rows) if rows else np.full(4, np.nan)


def main(table, folder):
    clicks, records = edge.read(table), sensors(folder)
    dates, named = [], []
    print(
        "Columns: true clock, -17, +17, plant. Shared votes use first and second list order."
    )
    for (a, b, offset), expected in zip(
        PAIRS, [(1, 0), (2, 2), (3, 3), (3, 2)], strict=True
    ):
        ta, tb = clicks[a][0], clicks[b][0] + offset
        shared = edge.bouts(ta, tb)
        names = [edge.maker(ta, tb, x) for x in shared]
        assert (len(names), sum(v is not None for v in names)) == expected
        spans = [(x[0, 0] - 60, x[-1, 0] + 60) for x in shared]
        rates = [
            blocks((a, b), records, t, offset, spans, j) for j, t in enumerate((ta, tb))
        ]
        dates.append(np.mean(rates, axis=0))
        print("date", a, dates[-1])
        for i, (x, name) in enumerate(zip(shared, names), 1):
            v = compare((a, b), records, (x[:, 0], x.sum(1) - offset))
            call = None if name is None else (a if name == "a" else b)
            if isinstance(v, str):
                print("shared", a, i, len(x), call, "lost", v)
                continue
            print(
                "shared",
                a,
                i,
                len(x),
                call,
                "votes",
                *[a if s == 1 else b if s == 0 else "tie" for s in v[:3]],
            )
            if call:
                named.append(v[:3] if call == a else 1 - v[:3])
    print("named", len(named), np.array(named).reshape(-1, 3).sum(0))
    print("equal dates", np.mean(dates, axis=0))
    for i, pair in enumerate(PAIRS):
        print("without", pair[0], np.mean(dates[:i] + dates[i + 1 :], axis=0))


if __name__ == "__main__":
    main(*sys.argv[1:])
