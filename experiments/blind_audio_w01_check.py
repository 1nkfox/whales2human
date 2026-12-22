"""Independent zero-shared-code verification of blind-audio-w01-rows.tsv.

Does NOT import blind_audio_w01.py or blind_audio_w01_replay_table.py.
Re-implements from blind-audio-w01-plan.md alone:
  - W01 opening-screen audit on every derived row
  - 64-hex SHA-256 archive manifest completeness audit
  - Exact matched-peer comparison (pure Python)
  - Nested ridge logistic models using SciPy L-BFGS-B (independent optimizer)
    for LOCO (S08-1ch, S62R-1ch, S08-6ch) and cross-ocean transfer
  - Time-reversed W01 net score and exact one-sided sign test

Usage:
    python3 -I experiments/blind_audio_w01_check.py \
        --rows experiments/blind-audio-w01-rows.tsv \
        --sha experiments/blind-audio-w01-archives.sha256
"""
from __future__ import annotations

import argparse
import csv
import math
import re
from collections import defaultdict
from pathlib import Path
from statistics import mean, median

import numpy as np
from scipy.optimize import minimize

HEX64 = re.compile(r"^[0-9a-f]{64}$")
L2 = 1.0
CUT = 0.100
START_BINS = (10, 11, 12, 13, 16)


def parse_tsv(path: Path):
    records = []
    with path.open(encoding="utf-8", newline="") as fh:
        for line in csv.DictReader(fh, delimiter="\t"):
            gaps = [float(v) / 1000.0 for v in line["gaps_ms"].split(",") if v]
            horiz = {}
            for chunk in line["horizon_counts"].split(";"):
                if not chunk:
                    continue
                parts = chunk.split(":")
                horiz[int(parts[0])] = (int(parts[1]), int(parts[2]), int(parts[3]))
            records.append(
                {
                    "col": line["collection"],
                    "st": line["stream"],
                    "cond": line["cond"],
                    "enc": line["file_or_enc"],
                    "cl": line["cluster"],
                    "n": int(line["n_clicks"]),
                    "pace": float(line["pace_ms"]) / 1000.0,
                    "snr": float(line["median_snr_db"]),
                    "hs": float(line["median_hs"]),
                    "ipi": float(line["median_ipi_ms"]),
                    "gaps": gaps,
                    "horiz": horiz,
                }
            )
    return records


def opening_ok(gaps):
    if len(gaps) < 8:
        return None
    q = gaps[:8]
    if min(q) < 0.015 - 1e-8 or max(q[:2]) > 0.230 + 1e-7:
        return None
    idx = 1 if q[1] > q[0] else 0
    val = median(q[idx + 1 : idx + 7] if q[idx] >= 0.100 - 1e-10 else q[:6])
    return val if 0.030 <= val <= 0.060 else None


def check_sha(path: Path):
    if not path.exists():
        print(f"SHA manifest missing: {path}")
        return
    seen = set()
    by_col = defaultdict(int)
    bad = 0
    for raw in path.read_text(encoding="utf-8").splitlines():
        if not raw.strip():
            continue
        parts = raw.split("\t")
        if len(parts) < 4 or not HEX64.match(parts[0]):
            bad += 1
            continue
        if parts[1] in seen:
            continue
        seen.add(parts[1])
        by_col[parts[2]] += 1
    print(f"SHA check: {len(seen)} unique files, bad_lines={bad}, by_collection={dict(sorted(by_col.items()))}")
    assert bad == 0, f"Malformed SHA lines: {bad}"


def make_opps(rec, kind, mode):
    g = rec["gaps"]
    n = len(g) + 1
    X, y = [], []
    for j in range(9, n + 1):
        cur = g[j - 2]
        prev = g[j - 3]
        prev3 = (g[j - 5] + g[j - 4] + g[j - 3]) / 3.0
        eb = sum(g[: j - 2])
        en = eb + cur
        if mode == "end":
            yy = 1.0 if (n - j) <= 2 else 0.0
        else:
            if j not in rec["horiz"]:
                break
            yy = 1.0 if rec["horiz"][j][1] <= 2 else 0.0
        bins = [
            1.0 if (j >= b and (i == len(START_BINS) - 1 or j < START_BINS[i + 1])) else 0.0
            for i, b in enumerate(START_BINS)
        ]
        feat = bins + [
            math.log(max(rec["pace"], 1e-6)),
            math.log(max(eb, 1e-6)),
            math.log(max(prev, 1e-6)),
            math.log(max(prev3, 1e-6)),
        ]
        if kind in ("R_elapsed", "W_elapsed"):
            feat.append(math.log(max(en, 1e-6)))
        if kind in ("R_gap", "W_gap"):
            feat.append(math.log(max(cur, 1e-6)))
        if kind in ("W_elapsed", "W_gap"):
            feat.append(1.0 if cur >= CUT else 0.0)
        X.append(feat)
        y.append(yy)
        if cur >= CUT:
            break
    return X, y


def fit_lbfgs(X, y):
    mu = X.mean(axis=0)
    sd = np.where(X.std(axis=0) == 0.0, 1.0, X.std(axis=0))
    Z = np.column_stack([np.ones(len(X)), (X - mu) / sd])

    def obj(w):
        z = np.clip(Z @ w, -35.0, 35.0)
        nll = np.sum(np.logaddexp(0.0, z) - y * z)
        reg = 0.5 * L2 * float(np.dot(w[1:], w[1:]))
        p = 1.0 / (1.0 + np.exp(-z))
        grad = Z.T @ (p - y)
        grad[1:] += L2 * w[1:]
        return nll + reg, grad

    res = minimize(obj, np.zeros(Z.shape[1]), jac=True, method="L-BFGS-B", options={"ftol": 1e-13, "gtol": 1e-9})
    return mu, sd, res.x


def score_losses(train, test, kind, mode):
    Xtr, ytr = [], []
    for r in train:
        xr, yr = make_opps(r, kind, mode)
        Xtr.extend(xr)
        ytr.extend(yr)
    Xtr = np.asarray(Xtr, float)
    ytr = np.asarray(ytr, float)
    if len(Xtr) == 0:
        return [0.0] * len(test)
    if len(np.unique(ytr)) < 2:
        p0 = float(np.clip(ytr.mean(), 1e-6, 1.0 - 1e-6))
        out = []
        for r in test:
            _, yr = make_opps(r, kind, mode)
            out.append(sum(-(yy * math.log2(p0) + (1.0 - yy) * math.log2(1.0 - p0)) for yy in yr))
        return out
    mu, sd, w = fit_lbfgs(Xtr, ytr)
    out = []
    for r in test:
        xr, yr = make_opps(r, kind, mode)
        if not xr:
            out.append(0.0)
            continue
        Xt = np.asarray(xr, float)
        Z = np.column_stack([np.ones(len(Xt)), (Xt - mu) / sd])
        z = np.clip(Z @ w, -35.0, 35.0)
        p = np.clip(1.0 / (1.0 + np.exp(-z)), 1e-12, 1.0 - 1e-12)
        out.append(float(sum(-(yy * math.log2(pp) + (1.0 - yy) * math.log2(1.0 - pp)) for yy, pp in zip(yr, p))))
    return out


def eq_cluster_loss(rows, vals):
    grp = defaultdict(list)
    for r, v in zip(rows, vals):
        grp[r["cl"]].append(v)
    return mean(mean(grp[c]) for c in sorted(grp))


def loco_check(label, rows, mode):
    cls = sorted({r["cl"] for r in rows})
    if len(cls) < 2:
        print(f"  [check LOCO {label} {mode}] skipped (<2 clusters)")
        return
    kinds = ("R_count", "R_elapsed", "R_gap", "W_elapsed", "W_gap")
    losses = {k: [0.0] * len(rows) for k in kinds}
    for c in cls:
        tr = [r for r in rows if r["cl"] != c]
        idx = [i for i, r in enumerate(rows) if r["cl"] == c]
        te = [rows[i] for i in idx]
        for k in kinds:
            ll = score_losses(tr, te, k, mode)
            for pos, gi in enumerate(idx):
                losses[k][gi] = ll[pos]
    eq = {k: eq_cluster_loss(rows, losses[k]) for k in kinds}
    print(
        f"  [check LOCO {label} {mode}] n={len(rows)} cl={len(cls)} "
        + " ".join(f"{k}={eq[k]:.4f}" for k in kinds)
        + f" | R_count-R_gap={eq['R_count']-eq['R_gap']:+.5f}"
        + f" R_elapsed-W_elapsed={eq['R_elapsed']-eq['W_elapsed']:+.5f}"
        + f" R_gap-W_gap={eq['R_gap']-eq['W_gap']:+.5f}"
    )


def transfer_check(label, tr, te, mode):
    if not tr or not te:
        return
    kinds = ("R_count", "R_elapsed", "R_gap", "W_elapsed", "W_gap")
    eq = {k: eq_cluster_loss(te, score_losses(tr, te, k, mode)) for k in kinds}
    print(
        f"  [check TR {label} {mode}] n={len(te)} "
        + f"R_count-R_gap={eq['R_count']-eq['R_gap']:+.5f} "
        + f"R_elapsed-W_elapsed={eq['R_elapsed']-eq['W_elapsed']:+.5f} "
        + f"R_gap-W_gap={eq['R_gap']-eq['W_gap']:+.5f}"
    )


def peers_check(label, rows, min_len):
    grp = defaultdict(list)
    for r in rows:
        grp[r["cl"]].append(r)
    hits = iss = matched = mh = 0
    exp = 0.0
    for cl in sorted(grp):
        gset = grp[cl]
        for row in gset:
            if row["n"] < min_len:
                continue
            g = row["gaps"]
            k = next((i + 1 for i in range(7, len(g)) if g[i] >= CUT), None)
            if k is None:
                continue
            iss += 1
            hit = (len(g) - k) <= 2
            hits += int(hit)
            el = sum(g[:k])
            cand = []
            for o in gset:
                h = o["gaps"]
                if len(h) < k or max(h[7:k]) >= CUT:
                    continue
                dt = abs(sum(h[:k]) - el)
                dp = abs(o["pace"] - row["pace"])
                if dt <= 0.100 and dp <= 0.010:
                    cand.append((dt + 4.0 * dp, (len(h) - k) <= 2))
            if cand:
                top = sorted(cand, key=lambda z: z[0])[:3]
                matched += 1
                mh += int(hit)
                exp += mean(1.0 if z[1] else 0.0 for z in top)
    print(f"  [check MP {label} >= {min_len}] raw={hits}/{iss} matched={mh}/{matched} vs {exp:.2f}")


def rev_check(label, rows):
    grp = defaultdict(list)
    n_both = 0
    for r in rows:
        if r["n"] < 12:
            continue
        g = r["gaps"]
        rg = list(reversed(g))
        if opening_ok(g) is not None and opening_ok(rg) is not None:
            n_both += 1
            kf = next((i + 1 for i in range(7, len(g)) if g[i] >= CUT), None)
            kr = next((i + 1 for i in range(7, len(rg)) if rg[i] >= CUT), None)
            sf = 0 if kf is None else (1 if len(g) - kf <= 2 else -1)
            sr = 0 if kr is None else (1 if len(rg) - kr <= 2 else -1)
            grp[r["cl"]].append(sf - sr)
    cg = [mean(v) for _, v in sorted(grp.items())]
    nt = [x for x in cg if abs(x) > 1e-12]
    wins = sum(1 for x in nt if x > 0)
    p = sum(math.comb(len(nt), k) for k in range(wins, len(nt) + 1)) / (2 ** len(nt)) if nt else 1.0
    print(f"  [check REV {label}] both={n_both} eq_gain={(mean(cg) if cg else float('nan')):+.3f} wins={wins}/{len(nt)} p={p:.4g}")


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--rows", type=Path, default=Path("experiments/blind-audio-w01-rows.tsv"))
    ap.add_argument("--sha", type=Path, default=Path("experiments/blind-audio-w01-archives.sha256"))
    args = ap.parse_args()
    check_sha(args.sha)
    recs = parse_tsv(args.rows)
    bad_open = 0
    bad_hs = 0
    for r in recs:
        if len(r["gaps"]) + 1 != r["n"]:
            raise AssertionError(f"Click/gap mismatch in {r['enc']}")
        if opening_ok(r["gaps"]) is None:
            bad_open += 1
        if r["hs"] >= 0.30:
            bad_hs += 1
    print(f"Row audit: {len(recs)} rows, bad_open={bad_open}, bad_hs={bad_hs}")
    assert bad_open == 0 and bad_hs == 0

    def get(col, st, cond="primary"):
        return [r for r in recs if r["col"] == col and r["st"] == st and r["cond"] == cond]

    for label, col, st in (("S08-1ch", "S08", "1ch"), ("S08-6ch", "S08", "6ch"), ("S62R-1ch", "S62R", "1ch")):
        sub = get(col, st)
        if not sub:
            print(f"{label}: empty")
            continue
        print(f"\n=== {label} ===")
        peers_check(label, sub, 9)
        peers_check(label, sub, 12)
        loco_check(label, sub, "end")
        loco_check(label, sub, "h10")
        rev_check(label, sub)
    print("\n=== Transfer ===")
    transfer_check("S08->S62R", get("S08", "1ch"), get("S62R", "1ch"), "end")
    transfer_check("S62R->S08", get("S62R", "1ch"), get("S08", "1ch"), "end")
    transfer_check("S08->S62R", get("S08", "1ch"), get("S62R", "1ch"), "h10")
    transfer_check("S62R->S08", get("S62R", "1ch"), get("S08", "1ch"), "h10")
    print("\nIndependent check complete.")


if __name__ == "__main__":
    main()
