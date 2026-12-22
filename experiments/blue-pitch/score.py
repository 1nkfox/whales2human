"""Has blue whale song in Monterey Bay got lower? python3 score.py calls.parquet (OpenWhale). Uses numpy, pandas and pyarrow."""
import sys
import numpy as np
import pandas as pd

calls = pd.read_parquet(sys.argv[1])
calls["when"] = pd.to_datetime(calls.time_utc, utc=True)
blue = calls[(calls.species == "blue") & calls.when.dt.month.isin([9, 10]) & (calls.when.dt.year != 2024)]
rng = np.random.default_rng(0)
for cutoff in (2.0, 3.0):
    kept = blue[blue.match_score >= cutoff]
    days = kept.groupby([kept.when.dt.year.rename("year"), kept.when.dt.date.rename("day")]).start_pitch_hz.mean()
    by_year = {y: g.to_numpy(float) for y, g in days.groupby(level="year")}
    years = np.array(list(by_year))
    mean = np.array([v.mean() for v in by_year.values()])
    slope = np.polyfit(years, mean, 1)[0]
    weeks = {y: np.array_split(v, max(1, len(v) // 7)) for y, v in by_year.items()}   # neighbouring days are alike, so draw whole weeks
    draws = [np.polyfit(years, [np.concatenate([w[i] for i in rng.integers(0, len(w), len(w))]).mean() for w in weeks.values()], 1)[0]
             for _ in range(1000)]
    without = [np.polyfit(np.delete(years, i), np.delete(mean, i), 1)[0] for i in range(len(years))]
    print(f"score >= {cutoff}: {len(kept):,} calls on {len(days)} days, {slope:.3f} Hz a year "
          f"[{np.percentile(draws, 2.5):.3f}, {np.percentile(draws, 97.5):.3f}], one year left out {min(without):.3f} to {max(without):.3f}")
    print("  " + ", ".join(f"{y} {m:.1f}" for y, m in zip(years, mean)))
