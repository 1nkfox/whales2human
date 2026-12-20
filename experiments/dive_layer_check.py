"""Rebuild T-331 independently and compare with a saved --details report."""
import argparse
import hashlib
from collections import defaultdict
from math import isfinite
from pathlib import Path
from statistics import mean

import numpy as np
import rdata

PAIRS = [
    ("05_199a", "05_199b"), ("17_182a", "17_182b"), ("17_186a", "17_186b"),
    ("19_241a", "19_241b"), ("19_244a", "19_245a"),
    ("19_255b", "19_255c"), ("19_259a", "19_259b"),
]
STEP = 600  # deciseconds


def tracks(directory, late):
    name, digest, fields = (
        ("Supplementary_data.Rdata", "aba021b76f73f759ac98bc435e85faaca4320812a3526502917365b6cbdbd7b8",
         ["ind", "datetime", "depth_first", "fluken", "BUZZ_pres"]) if late else
        ("Manuscript_mtab_etab.Rd", "966fe64865e55ed970cfd2e1cc54f271b9daa00dc8ae6b5764fcb9c5e06860bb",
         ["Tag_ID", "Start_UTC", "depth_first", "fl_rate", "nBUZZ"]))
    path = directory / name
    if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
        raise ValueError(name)
    data = rdata.read_rda(path)
    m = data["mtab"]
    base = data["fitBool_baseline"] if late else (m.Session == "Baseline").to_numpy()
    wanted = {k for pair in (PAIRS[3:] if late else PAIRS[:3]) for k in pair}
    out = defaultdict(dict)
    for n, (key, utc, depth, strokes, count) in enumerate(m[fields].itertuples(index=False, name=None)):
        if key[2:] in wanted:
            t = round(utc * 10)
            assert abs(utc * 10 - t) < .001 and t not in out[key[2:]]
            if base[n] and isfinite(depth):
                out[key[2:]][t] = (n + 1, depth, strokes, count)
    return out


def reconstruct(a, b):
    # Forward scan, resetting the candidate at a crossing or data gap.
    (phase,) = {t % STEP for t in a}
    s = last = None
    for t in sorted(b):
        loc, depth, _, _ = b[t]
        if last != t - STEP:
            s = None
        last = t
        if depth <= 10:
            s = t
        if depth < 30:
            continue
        anchor, s = s, None
        if anchor is None or t - anchor > 5 * STEP:
            continue
        u = anchor - STEP - (anchor - phase) % STEP
        try:
            ah = [a[u - k * STEP] for k in range(30, -1, -1)]
            bh = [b[t - k * STEP] for k in range(30, 0, -1)]
            horizon = [b[t + k * STEP] for k in range(16)]
        except KeyError:
            continue
        if any(not isfinite(f) or not isfinite(z) or z < 0 for _, _, f, z in ah[:-1] + bh):
            continue
        pools = [[], [], []]
        for (_, p, _, z), (_, q, _, _) in zip(ah, ah[1:]):
            if p >= 30:
                group = 0 if q <= p - 20 else 2 if q >= p + 20 else 1
                pools[group].append(((p + q) / 2, int(z > 0)))
        totals = [(len(pool), sum(mark for _, mark in pool)) for pool in pools]
        if not any(0 < m < n for n, m in totals):
            continue
        # Same contrast from deviations of the flags instead of depths.
        x = sum(p * (mark - m/n) for pool, (n, m) in zip(pools, totals)
                for p, mark in pool) / sum(m for n, m in totals)
        ad = [r[1] for r in ah[:-1]]
        bd = [r[1] for r in bh]
        features = [depth, depth - bd[-1], (t - anchor) // STEP, sum(p <= 10 for p in bd),
                    max(bd), mean(bd), mean(r[2] for r in bh), bh[-1][2], sum(r[3] > 0 for r in bh),
                    mean(ad), max(ad), ah[-1][1], mean(r[2] for r in ah[:-1]),
                    *[v for pair in totals for v in pair]]
        peak, y = loc, depth
        for row, p, _, _ in horizon[1:]:
            if p <= 10:
                break
            if p > y:
                peak, y = row, p
        yield loc, features, (ah[0][0], ah[-1][0], b[anchor][0], loc, peak, (anchor - u)/10), x, y


def refit(training, n):
    x = np.array([r[1][:n] for r in training], float)
    y = [r[-1] for r in training]
    mu, sigma = x.mean(axis=0), x.std(axis=0)
    sigma[sigma == 0] = 1
    design = np.column_stack((np.ones(len(x)), (x - mu) / sigma))
    penalty = np.column_stack((np.zeros(n), np.sqrt(10) * np.eye(n)))
    beta, *_ = np.linalg.lstsq(np.vstack((design, penalty)), np.r_[y, np.zeros(n)], rcond=None)
    return lambda v: beta[0] + (v[:n] - mu) / sigma @ beta[1:]


def verify(directory, report, transfer):
    printed = {}
    for line in report.read_text(encoding="utf-8-sig").splitlines():
        p = line.split()
        if p and p[0] == "case":
            key = p[1], p[2], int(p[6])
            assert key not in printed
            printed[key] = list(map(float, p[3:]))
    tags = tracks(directory, False)
    if transfer:
        tags.update(tracks(directory, True))
    groups = {}
    for pair in PAIRS if transfer else PAIRS[:3]:
        groups[pair] = {(a, b): list(reconstruct(tags[a], tags[b])) for a, b in (pair, pair[::-1])}
    losses, seen = [], 0
    for pair in PAIRS[3:] if transfer else PAIRS[:3]:
        train = [r for p in PAIRS[:3] if p != pair for direction in groups[p].values() for r in direction]
        own, context = refit(train, 9), refit(train, 19)
        sq = []
        for (a, b), rows in groups[pair].items():
            last = 0
            for loc, f, info, x, y in rows:
                # The supplied tables order a wearer's consecutive minutes consecutively.
                separate = int(info[0] >= last)
                if separate:
                    last = info[1]
                pred = [f[4], own(f), context(f), context(f) + x / 4]
                err = np.array(pred) - y
                line = printed.pop(("sw" + a, "sw" + b, loc))
                target = [*info, separate, x, y, *pred, *err, err[2]**2 - err[3]**2]
                np.testing.assert_allclose(line, target, atol=1e-6, rtol=0)
                sq.append(err ** 2)
                seen += 1
        if sq:
            losses.append(np.mean(sq, axis=0))
            print(pair, len(sq), np.round(losses[-1], 6))
    assert seen and not printed
    print("verified", seen, "equal-experiment MSE", np.round(np.mean(losses, axis=0), 6))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("report", type=Path)
    parser.add_argument("--transfer", action="store_true")
    args = parser.parse_args()
    verify(args.directory, args.report, args.transfer)
