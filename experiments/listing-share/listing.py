"""How much of what a tag could list does its table list, given the depth of its wearer?

    from listing import share, expected
    share(depth)                      one value per sample
    expected(depth)                   (middle, low, high) for calls spread evenly over the series
    expected(depth, unit="codas")     the same for single codas instead of whole exchanges

depth: metres, any even sampling. Pass only time when the tag was on a whale: a tag on a boat also reads 0 m.
"exchanges": mean share listed per exchange, 95% limits from exchanges as trials. Use it to ask if a window shows any call.
"codas": pooled share, lowest and highest date with ten codas. Use it for counts of codas.
Rates are in shares.csv, made by measure.py. They are shares of what a second table lists, so more likely too high than too low.
"""
import csv
from pathlib import Path

import numpy as np

with open(Path(__file__).with_name("shares.csv"), newline="") as f:
    TABLE = list(csv.DictReader(f))
EDGES = (2, 200, 400)
COLUMNS = {"exchanges": ("mean_exchange_share", "low", "high"), "codas": ("share", "date_low", "date_high")}


def share(depth, unit="exchanges", column=0):
    """Share listed at each depth. column: 0 middle, 1 low, 2 high. Missing depth gives NaN."""
    depth = np.asarray(depth, float)
    rate = np.array([float(r[COLUMNS[unit][column]]) for r in TABLE])
    return np.where(np.isnan(depth), np.nan, rate[np.searchsorted(EDGES, depth, "right")])


def expected(depth, unit="exchanges"):
    """Mean share over the series: middle, low, high. The limits move all bands together."""
    return tuple(float(np.nanmean(share(depth, unit, c))) for c in range(3))
