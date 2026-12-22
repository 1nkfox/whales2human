"""Separately written recount of the next-buzz verdict (does not import next_buzz.py).

Usage: python3 -I experiments/next_buzz_recount.py DIR

Rebuilds every feature, the outcome, the eligibility, both ridge fits, the
per-tag errors, the tag bootstrap, the share of positive tags and a
within-tag permutation, then prints its own verdict.
"""
import csv
import hashlib
import math
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

DIGEST = {"buzz_events.csv": "69c6d1d6d615d947f16f199446d461ea818a8e12ec5cb0d04243f8f450e9bf2a",
          "buzz_features.csv": "1092f1b5675224e77d856a7d792e79bb1123b18736805dc034972a4c23945d27"}


def rows(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == DIGEST[path.name], path.name
    with open(path, newline="") as f:
        return list(csv.DictReader(f))


def num(s):
    try:
        v = float(s)
    except (TypeError, ValueError):
        return None
    return None if math.isnan(v) else v


def build(dives, unit_of):
    """dives: key -> list of dicts with order, start, dur, rate, depth, pre_vz, vz. Returns records."""
    out = []
    for key, bz in dives.items():
        bz.sort(key=lambda b: b["order"])
        for i, b in enumerate(bz):
            if b["order"] != i + 1:  # gap before or at this buzz: history incomplete
                break
            if i + 1 >= len(bz) or bz[i + 1]["order"] != b["order"] + 1:
                continue  # no listed successor
            if any(b[k] is None for k in ("depth", "pre_vz", "vz", "rate", "dur", "start")):
                continue
            if bz[i + 1]["start"] is None:
                continue
            wait = bz[i + 1]["start"] - (b["start"] + b["dur"])
            if wait <= 0:
                continue
            elapsed = b["start"] - bz[0]["start"] + b["dur"]
            if i == 0:
                prev = None
            else:
                p = bz[i - 1]
                prev = b["start"] - (p["start"] + p["dur"])
                if prev is None or prev <= 0:
                    continue
            out.append({"unit": unit_of[key], "order": b["order"], "depth": b["depth"], "pre_vz": b["pre_vz"],
                        "vz": b["vz"], "elapsed": elapsed, "prev": prev, "rate": b["rate"], "y": math.log(wait)})
    return out


def dswp(path):
    dives, unit_of = defaultdict(list), {}
    for r in rows(path):
        k = r["deployment_id"] + "/" + r["dive_id"]
        unit_of[k] = r["individual_id"]
        dives[k].append({"order": int(r["buzz_order_in_dive"]), "start": num(r["buzz_start_s"]),
                         "dur": num(r["buzz_duration_s"]), "rate": num(r["median_click_rate_hz"]),
                         "depth": num(r["avg_depth_m"]), "pre_vz": num(r["pre_buzz_vertical_velocity_m_s"]),
                         "vz": num(r["avg_vertical_speed_m_s"])})
    return build(dives, unit_of)


def ceti(path):
    dives, unit_of = defaultdict(list), {}
    for r in rows(path):
        k = r["unit_id"] + "/" + r["dive_id"]
        unit_of[k] = r["unit_id"]
        dives[k].append({"order": int(r["buzz_order_in_dive"]), "s2s": num(r["time_to_next_buzz_s"]),
                         "dur": num(r["buzz_duration_s"]), "rate": num(r["median_click_rate_hz"]),
                         "depth": num(r["depth_mean_m"]), "pre_vz": num(r["pre_buzz_vertical_speed_mps"]),
                         "vz": num(r["vertical_speed_mps"])})
    for bz in dives.values():  # start times from accumulated start-to-start intervals
        bz.sort(key=lambda b: b["order"])
        t = 0.0
        for b in bz:
            b["start"] = t
            t = None if (t is None or b["s2s"] is None) else t + b["s2s"]
    return build(dives, unit_of)


def design(recs, med, with_cue):
    X = []
    for r in recs:
        first = r["prev"] is None
        row = [math.log(r["order"]), r["depth"], r["pre_vz"], r["vz"], math.log(1 + r["elapsed"]),
               med if first else math.log(r["prev"]), 1.0 if first else 0.0]
        if with_cue:
            row.append(r["rate"])
        X.append(row)
    return np.array(X)


def train(recs, med, with_cue, lam=0.01):
    X = design(recs, med, with_cue)
    y = np.array([r["y"] for r in recs])
    cnt = defaultdict(int)
    for r in recs:
        cnt[r["unit"]] += 1
    w = np.array([1.0 / (len(cnt) * cnt[r["unit"]]) for r in recs])
    mu, sd = X.mean(0), X.std(0)
    sd[sd == 0] = 1
    Z = np.hstack([np.ones((len(X), 1)), (X - mu) / sd])
    A = (Z * w[:, None]).T @ Z + lam * np.diag([0] + [1] * (Z.shape[1] - 1))
    return mu, sd, np.linalg.solve(A, (Z * w[:, None]).T @ y)


def apply(m, X):
    mu, sd, b = m
    return b[0] + ((X - mu) / sd) @ b[1:]


def tag_gain(recs, pr, pc):
    acc = defaultdict(lambda: [0.0, 0.0, 0])
    for r, a, c in zip(recs, pr, pc):
        acc[r["unit"]][0] += (r["y"] - a) ** 2
        acc[r["unit"]][1] += (r["y"] - c) ** 2
        acc[r["unit"]][2] += 1
    return {u: (v[0] - v[1]) / v[2] for u, v in acc.items()}


def main():
    d = Path(sys.argv[1])
    dev, test = dswp(d / "buzz_events.csv"), ceti(d / "buzz_features.csv")
    med = float(np.median([math.log(r["prev"]) for r in dev if r["prev"] is not None]))
    print(f"recount: DSWP {len(dev)} buzz ends, {len({r['unit'] for r in dev})} whales; "
          f"CETI {len(test)} buzz ends, {len({r['unit'] for r in test})} tags")
    mR, mC = train(dev, med, False), train(dev, med, True)
    XR, XC = design(test, med, False), design(test, med, True)
    pr, pc = apply(mR, XR), apply(mC, XC)
    g = tag_gain(test, pr, pc)
    gains = np.array(list(g.values()))
    print("per tag gain:", {u: round(v, 4) for u, v in sorted(g.items())})
    obs = gains.mean()
    rng = np.random.default_rng(7)
    boot = [gains[rng.integers(0, len(gains), len(gains))].mean() for _ in range(10000)]
    lo = float(np.percentile(boot, 2.5))
    units = np.array([r["unit"] for r in test])
    hits = 0
    for _ in range(1000):
        Xp = XC.copy()
        for u in g:
            ii = np.flatnonzero(units == u)
            Xp[ii, -1] = XC[rng.permutation(ii), -1]
        hits += np.mean(list(tag_gain(test, pr, apply(mC, Xp)).values())) >= obs
    p = (1 + hits) / 1001
    share = (gains > 0).mean()
    print(f"gain {obs:+.6f}, bootstrap 2.5% {lo:+.6f}, positive {(gains > 0).sum()}/{len(gains)}, perm p {p:.4f}")
    print("recount verdict:", "held" if (obs > 0 and lo > 0 and share >= 0.6 and p < 0.05)
          else ("weakened" if obs > 0 else "failed"))


if __name__ == "__main__":
    main()
