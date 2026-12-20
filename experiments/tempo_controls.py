"""Reproduce the development score in #269 and limit where a tempo can move."""
import argparse
import csv
import hashlib
import math
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

import numpy as np

SHA = "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2"
TAGS = "sw106a sw114b sw119a sw061b sw078a sw085a sw090a".split()
SEED = 20261220
RUNS = 1000


@dataclass(frozen=True)
class Call:
    line: int
    rec: str
    role: str
    start: float
    end: float
    size: int
    tempo: float | None


@dataclass(frozen=True)
class Pair:
    cue: Call
    reply: Call
    history: Call
    baseline: tuple
    tied: bool


def read(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != SHA:
        raise ValueError("Check S01 dialogue file against SOURCES.md")
    recordings = defaultdict(list)
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for line, row in enumerate(csv.DictReader(stream), 2):
            rec = row["REC"]
            if rec[:6] not in TAGS:
                continue
            start, n = float(row["TsTo"]), int(row["nClicks"])
            gaps = [float(row[f"ICI{k}"]) for k in range(1, n)]
            total = sum(gaps)
            valid = n >= 3 and all(0 < x <= 1 for x in gaps)
            tempo = math.log(total / (n - 1)) if valid else None
            recordings[rec].append(Call(line, rec, row["Whale"], start, start + total, n, tempo))
    for rec in sorted(recordings):
        yield sorted(recordings[rec], key=lambda c: (c.start, c.line))


def select(calls, cue):
    if cue.tempo is None:
        return "invalid"
    others = [o for o in calls if o.role != cue.role]
    if any(cue.start <= o.start <= cue.end or o.start < cue.end < o.end for o in others):
        return "busy"
    following = [o for o in others if cue.end < o.start <= cue.end + 10]
    if not following:
        return "missing"
    reply = following[0]
    history = next((o for o in reversed(others) if o.role == reply.role
                    and cue.start - 60 <= o.start < cue.start), None)
    if not history or history.tempo is None or reply.tempo is None:
        return "invalid_history_or_reply"
    age = cue.start - max(o.start for o in others if o.start < cue.start)
    recent = Counter(o.role == cue.role for o in calls if cue.start - 30 <= o.start < cue.start)
    base = (history.tempo, math.log1p(min(age, 60)), recent[False], recent[True],
            math.log(reply.start - cue.end))
    return Pair(cue, reply, history, base, len(following) > 1 and following[1].start == reply.start)


def ridge(x, y, train):
    """Unscaled units: a unit ridge penalty on standardized slopes is Var(x) here."""
    fit = x[train]
    center, offset = fit.mean(axis=0), y[train].mean()
    u = fit - center
    penalty = np.diag((u * u).mean(axis=0))
    if not penalty.diagonal().all():
        raise ValueError("Unexpected constant training feature")
    slopes = np.linalg.solve(u.T @ u + penalty, u.T @ (y[train] - offset))
    return slopes, offset - center @ slopes


def predict(x, y, folds):
    pred = np.empty_like(y)
    for test in folds:
        slopes, intercept = ridge(x, y, ~test)
        pred[test] = x[test] @ slopes + intercept
    return pred


def means(values, folds):
    return np.array([values[test].mean() for test in folds])


def show(*items):
    print(*(f"{v:.10f}" if isinstance(v, (float, np.floating)) else v for v in items))


def controls(pairs, folds, base, y, loss, actual, scheme, details):
    groups = defaultdict(list)
    for i, p in enumerate(pairs):
        c = p.cue
        key = (c.rec[:6] if scheme == "date" else c.rec,
               c.role if scheme in ("role", "rotate") else "*",
               sum(c.size > t for t in (3, 4, 5, 9)))
        groups[key].append(i)
    feature = np.array([p.cue.tempo for p in pairs])
    movable = np.zeros(len(pairs), dtype=bool)
    for ids in groups.values():
        movable[ids] = np.ptp(feature[ids]) > 0
    rng = np.random.default_rng(SEED)
    ref = np.empty((RUNS, len(folds)))
    x = np.column_stack((base, feature))
    for run in range(RUNS):
        for ids in groups.values():
            if scheme == "rotate":
                shift = int(rng.integers(len(ids)))
                source = ids[-shift:] + ids[:-shift]
            else:
                source = rng.permutation(ids)
            x[ids, -1] = feature[source]
        ref[run] = means(loss - (predict(x, y, folds) - y)**2, folds)
        if details:
            show("draw", scheme, run + 1, *ref[run])
    gains = ref.mean(axis=1)
    exceed = int((gains >= actual.mean()).sum())
    omitted = (ref.sum(axis=1, keepdims=True) - ref) / (len(folds) - 1)
    excess = (actual.sum() - actual) / (len(folds) - 1) - np.median(omitted, axis=0)
    show("control", scheme, "groups/movable/median/p95/p997619/tail/fraction/min/max",
         len(groups), movable.sum(), *np.quantile(gains, [.5, .95, 1 - .05 / 21]),
         exceed, (1 + exceed) / (1 + RUNS), min(excess), max(excess))
    for j, mask in enumerate(folds):
        show("stratum", scheme, TAGS[j], movable[mask].sum(), np.median(ref[:, j]), excess[j])
    if scheme == "date":
        check = [f"{v:.5f}" for v in np.quantile(gains, [.5, .95, 1 - .05 / 21])]
        if check != ["0.00102", "0.00323", "0.00613"] or exceed:
            raise ValueError(f"Check #269 date shuffles: {check}, {exceed}")


def bounds(pairs, folds, saved):
    """The loss contrast is additive across targets with fits fixed."""
    rows = []
    spreads = []
    for tag, mask in zip(TAGS, folds):
        by_reply = defaultdict(list)
        for i in np.flatnonzero(mask):
            by_reply[pairs[i].reply.line].append(i)
        contributions = []
        for reply, ids in by_reply.items():
            # Rows of a recording are already in (start, line) order.
            v = saved[ids]
            contributions.append([v.min(), v.mean(), v[-1], v.max()])
            spreads.append((np.ptp(v), reply, pairs[ids[v.argmin()]].cue.line,
                            pairs[ids[v.argmax()]].cue.line, v.min(), v.max()))
        counts = list(map(len, by_reply.values()))
        rows.append(np.mean(contributions, axis=0))
        show("reply", tag, len(counts), sum(n > 1 for n in counts), max(counts), *rows[-1])
    show("bounds", "min/mean/latest/max", *np.mean(rows, axis=0))
    show("positive", *np.sum(np.array(rows) > 0, axis=0))
    show("spread", *max(spreads))
    for i in (saved.argmin(), saved.argmax()):
        p = pairs[i]
        show("example", p.cue.line, p.reply.line, saved[i])
    files = Counter(p.cue.rec for p in pairs)
    largest = min(files, key=lambda k: (-files[k], k))
    keep = np.array([p.cue.rec != largest for p in pairs])
    smaller = [m & keep for m in folds if (m & keep).any()]
    show("omit_rec", largest, files[largest], len(smaller), means(saved, smaller).mean())


def main(path, details):
    pairs, skipped = [], Counter()
    for calls in read(path):
        for cue in calls:
            result = select(calls, cue)
            if isinstance(result, Pair):
                pairs.append(result)
            else:
                skipped[result] += 1
                if details:
                    show("skip", cue.line, result)
    print("exclusions", sorted(skipped.items()))
    show("pairs/REC/replies/roles_in_REC/ties/unfinished", len(pairs),
         len({p.cue.rec for p in pairs}), len({p.reply.line for p in pairs}),
         len({(p.reply.rec, p.reply.role) for p in pairs}), sum(p.tied for p in pairs),
         sum(p.history.end > p.reply.start for p in pairs))
    folds = [np.array([p.cue.rec.startswith(tag) for p in pairs]) for tag in TAGS]
    y = np.array([p.reply.tempo for p in pairs])
    base = np.array([p.baseline for p in pairs])
    full = np.column_stack((base, [p.cue.tempo for p in pairs]))
    before, after = predict(base, y, folds), predict(full, y, folds)
    loss, updated = (before - y)**2, (after - y)**2
    saved = loss - updated
    actual = means(saved, folds)
    slope = ridge(full, y, np.ones(len(y), dtype=bool))[0][-1]
    original = [(38, .37715, .36485), (18, .01193, .00714), (11, .21540, .18879),
                (581, .11432, .11157), (78, .04973, .04853), (190, .12044, .12004),
                (102, .05420, .04983)]
    for tag, mask, expected in zip(TAGS, folds, original):
        b, a = loss[mask].mean(), updated[mask].mean()
        show("date", tag, mask.sum(), b, a, b - a)
        if (mask.sum(), round(b, 5), round(a, 5)) != expected:
            raise ValueError(f"Check #269 selection and errors: {tag}")
    show("equal", means(loss, folds).mean(), means(updated, folds).mean(), actual.mean(), slope)
    if round(slope, 4) != .1171 or round(actual.mean(), 5) != .00749:
        raise ValueError("Check #269 pooled slope or gain")
    if details:
        for i, p in enumerate(pairs):
            show("case", p.cue.line, p.reply.line, p.history.line, int(p.tied),
                 int(p.history.end > p.reply.start), *full[i], y[i], before[i], after[i], saved[i])
    for scheme in ("date", "recording", "role", "rotate"):
        controls(pairs, folds, base, y, loss, actual, scheme, details)
    bounds(pairs, folds, saved)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("s01", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    main(args.s01, args.details)
