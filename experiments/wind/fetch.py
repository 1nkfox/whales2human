"""Daily mean wind for every expedition and for the same calendar days of twelve other years.

Usage: python3 -I experiments/wind/fetch.py S02.csv S782M.csv S01.csv OUT.csv
ERA5 through the archive API of Open-Meteo. Uses dates and places of expeditions and prints no call measure.
"""
import importlib.util
import json
import pathlib
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

import pandas as pd

spec = importlib.util.spec_from_file_location("days", pathlib.Path(__file__).with_name("days.py"))
days = importlib.util.module_from_spec(spec)
spec.loader.exec_module(days)
r = days.read(sys.argv[1:4])
jobs = []
for (sea, block), g in r.groupby(["sea", "block"]):
    first, last = g.date.min() - pd.Timedelta(days=8), g.date.max() + pd.Timedelta(days=8)
    for back in range(-6, 7):
        shift = pd.DateOffset(years=back)
        jobs.append((sea, block, back, (first + shift).date(), (last + shift).date(), g.lat.iloc[0], g.lon.iloc[0]))


def get(job):
    sea, block, back, first, last, lat, lon = job
    url = f"https://archive-api.open-meteo.com/v1/archive?latitude={lat:.3f}&longitude={lon:.3f}&start_date={first}&end_date={last}&daily=wind_speed_10m_mean&wind_speed_unit=ms&timezone=auto&models=era5&cell_selection=sea"
    for wait in (5, 20, 65, 65, 65):
        try:
            v = json.load(urllib.request.urlopen(url, timeout=60))["daily"]
            return [(sea, block, back, t, w) for t, w in zip(v["time"], v["wind_speed_10m_mean"])]
        except OSError as error:
            time.sleep(wait)
    sys.exit(f"no answer for {job}: {error}")


with ThreadPoolExecutor(4) as pool:
    rows = [q for part in pool.map(get, jobs) for q in part]
t = pd.DataFrame(rows, columns=["sea", "block", "year_shift", "date", "wind_ms"])
t.to_csv(sys.argv[4], index=False)
print(f"expeditions {r.groupby(['sea', 'block']).ngroups}, requests {len(jobs)}, days {len(t)}, missing {t.wind_ms.isna().sum()}")
