"""Reproducible checks for discoveries/other-whales.md (T-1574).

Usage:
  1) Full replay from OpenWhale calls.parquet (SHA-256 8b7571ddb8307716c62b029416ec18ce5d9c7b6274f1c219b9c8b1c04f939c31):
       python3 experiments/blue-pitch/score.py /path/to/calls.parquet
  2) Zero-download check of the Sep-Oct 11-year trend from committed daily.csv:
       python3 experiments/blue-pitch/score.py --from-daily experiments/blue-pitch/daily.csv

Dependencies: numpy, pandas (plus pyarrow when reading calls.parquet).
"""
import sys
import numpy as np
import pandas as pd

T_CRIT_95 = {9: 2.262157, 10: 2.228139}


def ols_with_ci(years: np.ndarray, means: np.ndarray):
    slope, intercept = np.polyfit(years, means, 1)
    n = len(years)
    resid = means - (slope * years + intercept)
    se = float(np.sqrt(np.sum(resid ** 2) / (n - 2) / np.sum((years - years.mean()) ** 2)))
    t_crit = T_CRIT_95[n - 2]
    without = [float(np.polyfit(np.delete(years, i), np.delete(means, i), 1)[0]) for i in range(n)]
    return float(slope), float(slope - t_crit * se), float(slope + t_crit * se), min(without), max(without)


def doy_adjusted_slope(days_df: pd.DataFrame, col: str) -> float:
    sub = days_df.dropna(subset=[col]).copy()
    X = np.column_stack([np.ones(len(sub)), sub["year"].to_numpy(float), sub["doy"].to_numpy(float)])
    beta = np.linalg.lstsq(X, sub[col].to_numpy(float), rcond=None)[0]
    sub["adj"] = sub[col] - beta[2] * (sub["doy"] - sub["doy"].mean())
    ym = sub.groupby("year")["adj"].mean()
    return float(np.polyfit(ym.index.to_numpy(float), ym.to_numpy(float), 1)[0])


def run_from_daily(path: str):
    daily = pd.read_csv(path)
    for label, c_col, m_col in (("score >= 2.0", "calls_s2", "mean_hz_s2"), ("score >= 3.0", "calls_s3", "mean_hz_s3")):
        sub = daily[daily[c_col] > 0]
        ym = sub.groupby("year")[m_col].mean()
        years = ym.index.to_numpy(float)
        means = ym.to_numpy(float)
        sl, lo, hi, l_min, l_max = ols_with_ci(years, means)
        sl_doy = doy_adjusted_slope(sub, m_col)
        print(
            f"Sep-Oct {label}: {int(sub[c_col].sum()):,} calls on {len(sub)} days across {len(years)} years "
            f"(2024 has 0 Sep-Oct recordings), slope {sl:.3f} Hz/yr "
            f"(OLS 95% t-CI across {len(years)} yrs [{lo:.3f}, {hi:.3f}], "
            f"leave-one-year-out [{l_min:.3f}, {l_max:.3f}], DOY-adj {sl_doy:.3f} Hz/yr)"
        )
        print("  " + ", ".join(f"{int(y)} {m:.2f}" for y, m in zip(years, means)))


def run_from_calls(path: str):
    calls = pd.read_parquet(path)
    calls["when"] = pd.to_datetime(calls["time_utc"], utc=True)
    calls["year"] = calls["when"].dt.year
    calls["month"] = calls["when"].dt.month
    calls["doy"] = calls["when"].dt.dayofyear
    calls["date"] = calls["when"].dt.strftime("%Y-%m-%d")

    blue = calls[calls["species"] == "blue"]
    for cutoff in (2.0, 3.0):
        so = blue[(blue["match_score"] >= cutoff) & blue["month"].isin([9, 10])]
        days = so.groupby(["date", "year", "doy"]).agg(
            calls=("start_pitch_hz", "count"),
            mean_hz=("start_pitch_hz", "mean"),
        ).reset_index()
        ym = days.groupby("year")["mean_hz"].mean()
        years = ym.index.to_numpy(float)
        means = ym.to_numpy(float)
        sl, lo, hi, l_min, l_max = ols_with_ci(years, means)
        sl_doy = doy_adjusted_slope(days, "mean_hz")
        at_edge = float(((so["start_pitch_hz"] <= 39.5) | (so["start_pitch_hz"] >= 47.5)).mean())
        print(
            f"Sep-Oct score >= {cutoff}: {len(so):,} calls on {len(days)} days across {len(years)} years "
            f"(2024 has 0 Sep-Oct recordings), slope {sl:.3f} Hz/yr "
            f"(OLS 95% t-CI across {len(years)} yrs [{lo:.3f}, {hi:.3f}], "
            f"leave-one-year-out [{l_min:.3f}, {l_max:.3f}], DOY-adj {sl_doy:.3f} Hz/yr, "
            f"at 39.5/47.5 Hz grid edges {at_edge:.2%})"
        )
        print("  " + ", ".join(f"{int(y)} {m:.2f}" for y, m in zip(years, means)))

        all_m = blue[blue["match_score"] >= cutoff]
        ym_all = all_m.groupby(["year", "date"])["start_pitch_hz"].mean().groupby(level="year").mean()
        for lbl, idx in (("incl 2024 (12 yrs)", ym_all.index), ("excl 2024 (11 yrs)", ym_all.index.drop(2024))):
            s_a, lo_a, hi_a, _, _ = ols_with_ci(idx.to_numpy(float), ym_all.loc[idx].to_numpy(float))
            print(f"  All-months score >= {cutoff} {lbl}: {s_a:.3f} Hz/yr (OLS 95% t-CI [{lo_a:.3f}, {hi_a:.3f}])")

    for sp in ("blue", "fin"):
        x = calls[calls["species"] == sp].sort_values("when")
        dt = x["when"].diff().dt.total_seconds().to_numpy()
        dt = dt[(dt > 0) & (dt < 200)]
        h, _ = np.histogram(dt, np.arange(0, 201))
        base = float(h[100:200].mean())
        top5 = [(int(b), int(h[b]), round(float(h[b]) / base, 2)) for b in (np.argsort(h[5:])[::-1][:5] + 5)]
        print(f"Spacing {sp} (n_gaps<200s={len(dt):,}, 100-199s mean/bin={base:.1f}): top 1s bins {top5}")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--from-daily":
        run_from_daily(sys.argv[2])
    elif len(sys.argv) == 2:
        run_from_calls(sys.argv[1])
    else:
        raise SystemExit("Usage: score.py <calls.parquet> | score.py --from-daily <daily.csv>")
