"""Independent verification script for experiments/final-gap-latency/score.py.

Re-parses S19A from scratch without importing score.py, uses an independent
Cholesky solver for ridge regression, and checks every reported count and metric.

Usage:
    python3 -I experiments/final-gap-latency/check.py "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv"
"""
from __future__ import annotations

import csv
import hashlib
import math
import statistics
import sys
from collections import defaultdict
from pathlib import Path

EXPECTED_SHA = "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"
DEV = ("sw106a", "sw114b", "sw119b", "sw061b", "sw078a", "sw085a", "sw090b")
LATER = ("sw091b", "sw097a", "sw100b", "sw115b", "sw133b", "sw134a")
SEP = ("sw103a",)

EXPECTED_COUNTS = {"dev": 268, "later": 112, "sep": 11, "disputed": 93}
EXPECTED_SLOPE = -0.044842
EXPECTED_EQ_H = 0.952551
EXPECTED_EQ_A = 0.948961
EXPECTED_EQ_GAIN = 0.003590
EXPECTED_SEP_GAIN = -0.017055


def cholesky_solve(a: list[list[float]], b: list[float]) -> list[float]:
    n = len(b)
    l = [[0.0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = sum(l[i][k] * l[j][k] for k in range(j))
            if i == j:
                l[i][j] = math.sqrt(a[i][i] - s)
            else:
                l[i][j] = (a[i][j] - s) / l[j][j]
    y = [0.0] * n
    for i in range(n):
        y[i] = (b[i] - sum(l[i][k] * y[k] for k in range(i))) / l[i][i]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = (y[i] - sum(l[k][i] * x[k] for k in range(i + 1, n))) / l[i][i]
    return x


def fit_and_predict(train_x: list[list[float]], train_y: list[float], test_x: list[list[float]]) -> tuple[list[float], float]:
    n = len(train_x)
    p = len(train_x[0])
    mu = [sum(r[j] for r in train_x) / n for j in range(p)]
    sd = [math.sqrt(sum((r[j] - mu[j]) ** 2 for r in train_x) / n) or 1.0 for j in range(p)]
    z = [[1.0] + [(r[j] - mu[j]) / sd[j] for j in range(p)] for r in train_x]
    d = p + 1
    gram = [[sum(z[i][r] * z[i][c] for i in range(n)) for c in range(d)] for r in range(d)]
    for j in range(1, d):
        gram[j][j] += 1.0
    rhs = [sum(z[i][r] * train_y[i] for i in range(n)) for r in range(d)]
    w = cholesky_solve(gram, rhs)
    preds = [w[0] + sum(w[j + 1] * ((r[j] - mu[j]) / sd[j]) for j in range(p)) for r in test_x]
    return preds, w[-1]


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python3 -I experiments/final-gap-latency/check.py <S19A.csv>")
    csv_path = Path(sys.argv[1])
    if hashlib.sha256(csv_path.read_bytes()).hexdigest() != EXPECTED_SHA:
        raise SystemExit("SHA-256 mismatch")

    records = []
    with csv_path.open(newline="", encoding="utf-8-sig") as fh:
        for lineno, r in enumerate(csv.DictReader(fh), start=2):
            tag = (r.get("Tag") or "").strip()
            date = (r.get("Date") or "").strip()
            rec = (r.get("REC") or "").strip()
            try:
                role = int(float(r["Whale"])) if (r.get("Whale") or "").strip() else None
                if role is not None and float(r["Whale"]) != role:
                    role = None
            except ValueError:
                role = None
            try:
                k = int(float(r["nClicks"])) if (r.get("nClicks") or "").strip() else None
                if k is not None and float(r["nClicks"]) != k:
                    k = None
            except ValueError:
                k = None
            try:
                t0 = float(r["TsTo"]) if (r.get("TsTo") or "").strip() else None
            except ValueError:
                t0 = None
            gaps = []
            ok = bool(tag and rec and role and role > 0 and k and k >= 3 and t0 is not None and math.isfinite(t0))
            if ok:
                for idx in range(1, k):
                    try:
                        g = float(r[f"ICI{idx}"])
                    except (ValueError, KeyError):
                        ok = False
                        break
                    if not (math.isfinite(g) and g > 0):
                        ok = False
                        break
                    gaps.append(g)
            t0_r = round(t0, 9) if t0 is not None and math.isfinite(t0) else None
            end_r = round(math.fsum([t0, *gaps]), 9) if ok else None
            records.append({
                "line": lineno, "tag": tag, "date": date, "rec": rec, "role": role,
                "k": k, "t0": t0_r, "end": end_r, "dur": math.fsum(gaps) if ok else 0.0,
                "gaps": gaps, "ok": ok, "dup": False,
                "lr": math.log(gaps[-1] / statistics.median(gaps[:-1])) if ok else 0.0,
            })

    # Independent duplicate check
    buckets = defaultdict(list)
    for rec in records:
        if rec["ok"] and rec["role"] == 1 and rec["date"]:
            buckets[(rec["date"], rec["k"])].append(rec)
    for grp in buckets.values():
        for i in range(len(grp)):
            for j in range(i + 1, len(grp)):
                if grp[i]["tag"] != grp[j]["tag"]:
                    if all(abs(x - y) <= 0.002 for x, y in zip(grp[i]["gaps"], grp[j]["gaps"])):
                        grp[i]["dup"] = True
                        grp[j]["dup"] = True

    n_dup = sum(1 for r in records if r["dup"])
    assert n_dup == EXPECTED_COUNTS["disputed"], f"disputed={n_dup}"

    def collect(tags: tuple[str, ...]) -> list[dict]:
        tset = set(tags)
        by_rec = defaultdict(list)
        for r in records:
            if r["tag"] in tset:
                by_rec[(r["tag"], r["rec"])].append(r)
        out = []
        for (tag, rec_id), group in sorted(by_rec.items()):
            ok_rows = sorted([r for r in group if r["ok"]], key=lambda r: (r["t0"], r["line"]))
            bad_rows = [r for r in group if not r["ok"]]
            t_freq = defaultdict(int)
            for r in ok_rows:
                t_freq[r["t0"]] += 1
            for a in group:
                if not a["ok"] or t_freq[a["t0"]] > 1 or a["dup"]:
                    continue
                h0 = round(a["t0"] - 30.0, 9)
                if any(b["t0"] is not None and h0 <= b["t0"] <= a["t0"] for b in bad_rows):
                    continue
                hist = [r for r in ok_rows if h0 <= r["t0"] < a["t0"]]
                if any(t_freq[r["t0"]] > 1 or r["dup"] or r["end"] >= a["t0"] for r in hist):
                    continue
                b_cands = [r for r in hist if r["role"] != a["role"] and round(a["t0"] - 8.0, 9) <= r["t0"] < a["t0"]]
                if not b_cands:
                    continue
                b_prev = b_cands[-1]
                dl = round(a["end"] + 8.0, 9)
                nxt_ok = [r for r in ok_rows if a["t0"] < r["t0"] <= dl]
                nxt_bad = [b for b in bad_rows if b["t0"] is not None and a["t0"] < b["t0"] <= dl]
                if not nxt_ok and not nxt_bad:
                    continue
                t_min = min([r["t0"] for r in nxt_ok] + [b["t0"] for b in nxt_bad])
                if t_min <= a["end"]:
                    continue
                at_min_ok = [r for r in nxt_ok if r["t0"] == t_min]
                at_min_bad = [b for b in nxt_bad if b["t0"] == t_min]
                if at_min_bad or len(at_min_ok) != 1 or at_min_ok[0]["dup"]:
                    continue
                nxt = at_min_ok[0]
                if nxt["role"] != b_prev["role"]:
                    continue
                b_hist = [r for r in hist if r["role"] == b_prev["role"]]
                a_hist = [r for r in hist if r["role"] == a["role"]]
                b_iti = (b_hist[-1]["t0"] - b_hist[-2]["t0"]) if len(b_hist) >= 2 else 0.0
                b_miss = 0.0 if len(b_hist) >= 2 else 1.0
                feats = [
                    a["dur"], float(a["k"]), a["t0"] - b_prev["t0"], b_prev["dur"],
                    float(len(a_hist)), float(len(b_hist)), float(len({r["role"] for r in hist})),
                    1.0 if hist[-1]["line"] == b_prev["line"] else 0.0, b_iti, b_miss,
                ]
                dt = round(nxt["t0"] - a["end"], 9)
                out.append({"tag": tag, "y": math.log(dt + 0.1), "lr": a["lr"], "x": feats})
        return out

    dev = collect(DEV)
    later = collect(LATER)
    sep = collect(SEP)
    assert len(dev) == EXPECTED_COUNTS["dev"], f"dev={len(dev)}"
    assert len(later) == EXPECTED_COUNTS["later"], f"later={len(later)}"
    assert len(sep) == EXPECTED_COUNTS["sep"], f"sep={len(sep)}"

    pred_h, _ = fit_and_predict([r["x"] for r in dev], [r["y"] for r in dev], [r["x"] for r in later])
    pred_a, slope = fit_and_predict([r["x"] + [r["lr"]] for r in dev], [r["y"] for r in dev], [r["x"] + [r["lr"]] for r in later])

    assert abs(slope - EXPECTED_SLOPE) < 1e-6, f"slope={slope}"
    mae_h_list, mae_a_list = [], []
    for t in LATER:
        idxs = [i for i, r in enumerate(later) if r["tag"] == t]
        mae_h_list.append(sum(abs(later[i]["y"] - pred_h[i]) for i in idxs) / len(idxs))
        mae_a_list.append(sum(abs(later[i]["y"] - pred_a[i]) for i in idxs) / len(idxs))
    eq_h = sum(mae_h_list) / len(mae_h_list)
    eq_a = sum(mae_a_list) / len(mae_a_list)
    eq_g = eq_h - eq_a
    assert abs(eq_h - EXPECTED_EQ_H) < 1e-6, f"eq_h={eq_h}"
    assert abs(eq_a - EXPECTED_EQ_A) < 1e-6, f"eq_a={eq_a}"
    assert abs(eq_g - EXPECTED_EQ_GAIN) < 1e-6, f"eq_g={eq_g}"

    sp_h, _ = fit_and_predict([r["x"] for r in dev], [r["y"] for r in dev], [r["x"] for r in sep])
    sp_a, _ = fit_and_predict([r["x"] + [r["lr"]] for r in dev], [r["y"] for r in dev], [r["x"] + [r["lr"]] for r in sep])
    sep_g = (sum(abs(r["y"] - p) for r, p in zip(sep, sp_h)) - sum(abs(r["y"] - p) for r, p in zip(sep, sp_a))) / len(sep)
    assert abs(sep_g - EXPECTED_SEP_GAIN) < 1e-6, f"sep_g={sep_g}"

    print(
        f"Independent check passed: dev={len(dev)}, later={len(later)}, 103a={len(sep)}, "
        f"slope={slope:+.6f}, eq_gain={eq_g:+.6f}, 103a_gain={sep_g:+.6f}"
    )


if __name__ == "__main__":
    main()
