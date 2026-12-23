"""Generate summary figure for T-1954 (experiments/rank-spacing/spacing.png).

Usage:
    python3 -I experiments/rank-spacing/plot.py --root . --out experiments/rank-spacing/spacing.png
    python3 -I experiments/rank-spacing/plot.py --eval-json /path/to/eval.json --out experiments/rank-spacing/spacing.png
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def load_eval(root: Path, eval_json: Path | None) -> dict:
    if eval_json is not None:
        return json.loads(eval_json.read_text(encoding="utf-8"))
    score_py = Path(__file__).resolve().parent / "score.py"
    with tempfile.TemporaryDirectory() as td:
        tmp_json = Path(td) / "eval.json"
        subprocess.run(
            [sys.executable, "-I", str(score_py), "--root", str(root), "--inject", "--json", str(tmp_json)],
            check=True,
            stdout=subprocess.DEVNULL,
        )
        return json.loads(tmp_json.read_text(encoding="utf-8"))


def make_figure(ev: dict, out_path: Path) -> None:
    plt.rcParams.update(
        {
            "font.size": 9.5,
            "axes.titlesize": 10.5,
            "axes.titleweight": "bold",
            "axes.spines.top": False,
            "axes.spines.right": False,
            "figure.facecolor": "white",
            "axes.facecolor": "white",
        }
    )

    fig, axes = plt.subplots(1, 3, figsize=(13.6, 4.4), constrained_layout=True)

    c_pool = "#1b3b6f"
    c_a4 = "#008080"
    c_a2 = "#d97706"
    c_null = "#6b7280"
    c_inj_r = "#b91c1c"
    c_inj_p = "#7c3aed"

    # ---------------- Panel A: Distance bins ----------------
    ax = axes[0]
    bins = ["<600m", "600-900m", "900-1500m", "1500-2200m"]
    bin_labels = ["<600", "600–900", "900–1500", "1500–2200"]
    xs = np.arange(len(bins), dtype=float)

    ax.axhspan(-0.15, 0.15, color="#e5e7eb", alpha=0.55, zorder=0, label="Frozen ±0.15 m/s bound")
    ax.axhline(0.0, color="#374151", lw=1.0, ls="--", zorder=1)
    ax.axvline(1.5, color="#9ca3af", lw=1.0, ls=":", zorder=1)

    for key, label, col, marker, dx, ms in [
        ("adeon4", "ADEON4 (2019–20)", c_a4, "s", -0.18, 5.2),
        ("adeon2", "ADEON2 (2017–18)", c_a2, "^", +0.18, 5.8),
        ("pooled", "Pooled (34 days)", c_pool, "o", 0.0, 6.8),
    ]:
        ests, lo_err, hi_err = [], [], []
        for b in bins:
            st = ev[key]["distance_bins"][b]
            e = st["est"]
            lo, hi = st["ci95"]
            ests.append(e)
            lo_err.append(e - lo)
            hi_err.append(hi - e)
        lw = 1.9 if key == "pooled" else 1.1
        alpha = 1.0 if key == "pooled" else 0.85
        ax.errorbar(
            xs + dx,
            ests,
            yerr=[lo_err, hi_err],
            fmt=marker,
            color=col,
            ecolor=col,
            elinewidth=lw,
            capsize=3.0 if key == "pooled" else 2.0,
            markersize=ms,
            alpha=alpha,
            label=label,
            zorder=4 if key == "pooled" else 3,
        )

    ax.set_xticks(xs)
    ax.set_xticklabels(bin_labels)
    ax.set_xlabel("Nearest separated neighbour distance $d_0$ (m)")
    ax.set_ylabel("Lateral steering slope $s$ (m/s)\n(− away from neighbour, + toward)")
    ax.set_ylim(-0.48, 0.48)
    ax.text(0.5, 0.44, "Near (<900 m)", ha="center", va="top", fontsize=8.5, color="#374151")
    ax.text(2.5, 0.44, "Wide (900–2200 m)", ha="center", va="top", fontsize=8.5, color="#374151")
    sn = ev["pooled"]["s_near"]
    ax.text(
        0.02,
        0.03,
        f"Primary $s_{{near}}$ = {sn['est']:+.3f} m/s\n95% CI [{sn['ci95'][0]:+.3f}, {sn['ci95'][1]:+.3f}]\n$p_{{flip}}$ = {sn['p_flip']:.2f}",
        transform=ax.transAxes,
        ha="left",
        va="bottom",
        fontsize=7.6,
        bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#d1d5db", alpha=0.94),
    )
    ax.set_title("A. Steering slope by neighbour distance")
    ax.legend(loc="lower right", frameon=True, fontsize=7.2, framealpha=0.94)

    # ---------------- Panel B: Per-station-day funnel plot ----------------
    ax = axes[1]
    per_day = ev["pooled"]["s_near"]["per_day"]
    ci_lo, ci_hi = sn["ci95"]
    ax.axvspan(ci_lo, ci_hi, color="#dbeafe", alpha=0.7, zorder=0, label="Pooled 95% CI")
    ax.axvline(sn["est"], color=c_pool, lw=1.6, zorder=1, label=f"Pooled ({sn['est']:+.3f} m/s)")
    ax.axvline(0.0, color="#374151", lw=1.0, ls="--", zorder=1)

    for season_tag, col, marker, lbl in [
        ("2020", c_a4, "s", "ADEON4 days (14)"),
        ("2018", c_a2, "^", "ADEON2 days (9)"),
    ]:
        pts = [d for d in per_day if season_tag in d["day"]]
        ax.scatter(
            [p["slope"] for p in pts],
            [p["sum_w_x2"] for p in pts],
            c=col,
            marker=marker,
            s=42,
            edgecolors="white",
            linewidths=0.5,
            zorder=3,
            label=lbl,
        )

    # Annotate the 5 highest-weight station-days cleanly without overlapping legend or spine
    top_days = sorted(per_day, key=lambda d: -d["sum_w_x2"])[:5]
    offsets = {
        "ble20200615": (-4, 12, "right"),
        "ble20200626": (-9, -1, "right"),
        "ble20200706": (-9, 2, "right"),
        "ble20180910": (9, -2, "left"),
        "ble20200503": (-8, 5, "right"),
    }
    for p in top_days:
        dx_t, dy_t, ha = offsets.get(p["day"], (6, 2, "left"))
        ax.annotate(
            f"{p['day']} (n={p['n']})",
            xy=(p["slope"], p["sum_w_x2"]),
            xytext=(dx_t, dy_t),
            textcoords="offset points",
            fontsize=7.3,
            color="#1f2937",
            ha=ha,
            va="center",
        )

    ax.set_xlim(-1.12, 1.42)
    ax.set_ylim(-3.0, 92.0)
    ax.set_xlabel("Station-day $s_{near}$ slope (m/s)")
    ax.set_ylabel("Day information weight $\\sum w_B \\alpha^2$")
    ax.set_title("B. Station-day consistency (11 pos / 12 neg)")
    ax.legend(loc="upper right", frameon=True, fontsize=7.4, framealpha=0.94)

    # ---------------- Panel C: Planted-force sensitivity ----------------
    ax = axes[2]
    inj = ev["injection"]
    str_s = ev["pooled"]["stranger_near"]

    rows_c = [
        ("Observed $s_{near}$", sn["est"], sn["ci95"][0], sn["ci95"][1], c_pool, "p = 0.36"),
        (
            "Different-day stranger",
            str_s["mean"],
            str_s["mean"] - 1.96 * str_s["sd"],
            str_s["mean"] + 1.96 * str_s["sd"],
            c_null,
            f"Δ={str_s['delta']:+.3f}",
        ),
    ]
    for item in inj:
        mode = item["mode"]
        srep = item["s_rep_mps"]
        val = item["mean_delta_mps"]
        det = item["detect_p025_pct"]
        rec = item["recovery_pct"]
        lbl = f"{'Reactive' if mode == 'reactive' else 'Persistent'} {srep:+.2f} m/s"
        col = c_inj_r if mode == "reactive" else c_inj_p
        rows_c.append((lbl, val, None, None, col, f"{rec:.0f}% rec, {det:.0f}% det"))

    ys = np.arange(len(rows_c))[::-1]
    ax.axvspan(-0.15, 0.15, color="#e5e7eb", alpha=0.55, zorder=0)
    ax.axvline(0.0, color="#374151", lw=1.0, ls="--", zorder=1)
    ax.axhline(len(rows_c) - 2.5, color="#d1d5db", lw=0.9, ls="-", zorder=1)

    for y, (lbl, val, lo, hi, col, note) in zip(ys, rows_c):
        if lo is not None and hi is not None:
            ax.errorbar(
                val,
                y,
                xerr=[[val - lo], [hi - val]],
                fmt="o",
                color=col,
                ecolor=col,
                elinewidth=1.8,
                capsize=3.5,
                markersize=6.2,
                zorder=4,
            )
        else:
            ax.barh(y, val, height=0.48, color=col, alpha=0.78, zorder=3)
            ax.plot(val, y, "o", color=col, markersize=4.5, zorder=4)
        # Place annotation cleanly
        x_txt = 0.235 if val < 0 else -0.245
        ha_txt = "left" if val < 0 else "right"
        if lo is not None:
            ax.text(0.165, y, note, va="center", ha="left", fontsize=7.6, color="#1f2937")
        else:
            if val < 0:
                ax.text(0.012, y, note, va="center", ha="left", fontsize=7.5, color="#1f2937")
            else:
                ax.text(-0.012, y, note, va="center", ha="right", fontsize=7.5, color="#1f2937")

    ax.set_yticks(ys)
    ax.set_yticklabels([r[0] for r in rows_c], fontsize=8.4)
    ax.set_xlim(-0.27, 0.36)
    ax.set_xlabel("Recovered $s_{near}$ shift (m/s, 15% range noise)")
    ax.set_title("C. Observed vs planted-force recovery")

    fig.suptitle(
        "T-1954 · Hunting sperm whales did not steer laterally away from close neighbours (ADEON 2017–2020, 795 forecasts, 34 station-days)",
        fontsize=11.0,
        fontweight="bold",
    )

    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=135)
    plt.close(fig)
    print(f"Wrote {out_path} ({out_path.stat().st_size:,} bytes)")


def main() -> None:
    ap = argparse.ArgumentParser(description="Plot T-1954 rank-spacing summary figure")
    ap.add_argument("--root", type=Path, default=Path("."))
    ap.add_argument("--eval-json", type=Path, default=None)
    ap.add_argument("--out", type=Path, default=Path("experiments/rank-spacing/spacing.png"))
    args = ap.parse_args()
    ev = load_eval(args.root, args.eval_json)
    make_figure(ev, args.out)


if __name__ == "__main__":
    main()
