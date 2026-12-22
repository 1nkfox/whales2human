"""T-240 and T-250 to T-274: the later-date line without 1 April 2015, one day after the last development date.

Usage: python3 -s experiments/s01_later_dates.py PATH/sperm-whale-dialogues.csv
Needs NumPy. Imports the 21 scorers unchanged. Fits on the seven development dates, as they do, and scores the later
dates three ways: six dates as published, five without sw091b, and those five as three encounters. Dates at most three
days apart are one encounter: 7 and 10 April 2015, 12 and 13 May 2016. An encounter counts once, by the mean of its cases.
"""
import sys
from collections import Counter, defaultdict
from datetime import date
from importlib import import_module
from pathlib import Path

import numpy as np

import final_slowdown

SERIES = """change_following count_direction cross_transition ending_following fast_invites floor_holding interrupted_yields
matched_repeats opener_invites opening_pause_invites quick_answer_quick_return rare_answers_rare rare_invites regular_invites
regularity_following speedup_invites stereotyped_run switch_contagion tempo_following long_coda_long_pause""".split()
LATER = dict(sw091b=date(2015, 4, 1), sw097a=date(2015, 4, 7), sw100b=date(2015, 4, 10),
             sw115b=date(2016, 4, 24), sw133b=date(2016, 5, 12), sw134a=date(2016, 5, 13))


def series_gains(name, path):
    """Per-case gain on each later date, by the module's own functions."""
    m = import_module(name)
    recs = m.read(path)
    freq = m.frequencies(recs)
    dev, later = (m.collect(recs, tags, freq, Counter()) for tags in (m.DEV, m.LATER))
    out = {}
    for t in m.LATER:
        both = dev + [c for c in later if c["tag"] == t]
        old, new = np.arange(len(dev)), np.arange(len(dev), len(both))
        if len(new):
            out[t] = m.losses(both, old, new) - m.losses(both, old, new, m.cue_values(both))
    return out


def slowdown_gains(path):
    m = final_slowdown
    recs = m.read(path)
    dev, later = (m.cases(recs, tags, 2.0, defaultdict(int)) for tags in (m.DEV, set(m.LATER)))
    (B, A, y), (Bl, Al, yl) = m.design(dev), m.design(later)
    gain = (m.fit(B, y)[0](Bl) - yl) ** 2 - (m.fit(A, y)[0](Al) - yl) ** 2
    tag = np.array([c["tag"] for c in later])
    return {t: gain[tag == t] for t in m.LATER if (tag == t).any()}


def line(groups):
    g = [float(np.mean(x)) for x in groups]
    return f"{np.mean(g):+.5f} {sum(x > 0 for x in g)}/{len(g)}"


def main():
    path = Path(sys.argv[1])
    days = sorted([(date.fromisoformat(d), t) for t, d in final_slowdown.DEV.items()] + [(d, t) for t, d in LATER.items()])
    print("neighbouring dates:", ", ".join(f"{a[1]} to {b[1]} {(b[0] - a[0]).days} d"
                                           for a, b in zip(days, days[1:]) if (b[0] - a[0]).days <= 5))
    print(f"{'scorer':28}{'six dates':>15}{'without 1 April':>18}{'as encounters':>16}   cases, gain on each date")
    for name in ["final_slowdown", *SERIES]:
        g = slowdown_gains(path) if name == "final_slowdown" else series_gains(name, path)
        five = {t: x for t, x in g.items() if t != "sw091b"}
        joined, last = [], None
        for t, x in five.items():
            if last and (LATER[t] - last).days <= 3:
                joined[-1] = np.concatenate([joined[-1], x])
            else:
                joined.append(x)
            last = LATER[t]
        print(f"{name:28}{line(g.values()):>15}{line(five.values()):>18}{line(joined):>16}   "
              + " ".join(f"{t} {len(x)} {x.mean():+.5f}" for t, x in g.items()))


if __name__ == "__main__":
    main()
