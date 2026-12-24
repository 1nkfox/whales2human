#!/usr/bin/env python3
"""Every call that votes, one small picture each: echo delay against time with the line the program found.
Run it after the count. The pictures need the sound that scan.py saves (KEEP).

    python3 lines.py DIRECTORY_WITH_TABLES DIRECTORY_WITH_SAVED_SOUND OUT.png
"""
import csv, datetime, os, sys, warnings
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import scan as m
import score as count
from cards import echo

INK, GREY, HAIR, BLUE, ORANGE = "#191919", "#666666", "#e3e3e3", "#257de0", "#f47230"
PLACE = dict(laddsm="Ladd", crosssm="Cross", phr="Pearl & H.", palmyra="Palmyra", hawaii="Hawaii", kauai="Kauai", saipan="Saipan", tinian="Tinian", pagan="Pagan", wake="Wake")
ACROSS, HALF = 8, 90                                                     # pictures in a row, ms shown either side


def main(tables, sound, out):
    S = [r for r in csv.DictReader(open(os.path.join(tables, "calls.csv"))) if count.readable(r) and int(r["near"]) >= count.BOUT]; F = count.firsts(count.encounters(S))
    G = [(k, sorted(F[k], key=lambda r: -float(r["after_v"]))) for k in (True, False) if F[k]]; rows = [-(-len(v) // ACROSS) for _, v in G]
    plt.rcParams.update({"font.family": ["Liberation Sans", "DejaVu Sans"], "font.size": 8, "text.color": INK, "axes.edgecolor": HAIR, "xtick.color": GREY, "ytick.color": GREY})
    high = [1.28 * n + .42 for n in rows]; fig = plt.figure(figsize=(11, sum(high) + .35)); top = sum(high) + .35
    for (kind, V), n, h in zip(G, rows, high):
        name = "Fast start: first five clicks in under 0.5 s" if kind else "Slower start"; fig.text(.012, (top - .2) / fig.get_figheight(), f"{name}, {len(V)} encounters. Steepest way down first", fontsize=10, weight="bold", va="center")
        for i, r in enumerate(V):
            x, y = i % ACROSS, i // ACROSS; q = fig.add_axes([.012 + x * .1235, (top - .42 - 1.28 * (y + 1) + .2) / fig.get_figheight(), .115, .98 / fig.get_figheight()]); echo(r, sound, q)
            for a in list(q.lines): a.remove()
            d, v, a, b = float(r["after_delay_ms"]), float(r["after_v"]), float(r["after_from_s"]), float(r["after_to_s"]); c = ORANGE if kind else BLUE
            place, day = r["recorder"].split("_")[0], datetime.datetime.fromtimestamp(float(r["utc"]), datetime.timezone.utc).strftime("%d %b %y"); q.set_ylim(q.get_ylim()[0], max(18, d - HALF))
            q.axvline(0, color=GREY, lw=.7); q.grid(False); q.set_xticks([]); q.set_yticks([]); t = np.array([0, 60]); q.plot(t, d + v * t, color=c, lw=1.4, alpha=.9)
            q.text(.03, .04, f"{v:+.1f}", transform=q.transAxes, color=INK, fontsize=8, bbox=dict(fc="white", ec="none", pad=.8, alpha=.8)); q.set_title(f"{PLACE.get(place, place)} {day}  {d:.0f} ms", fontsize=6.5, color=GREY, pad=2, loc="left")
        top -= h
    fig.text(.012, .12 / fig.get_figheight(), "Each picture: 60 s before to 62 s after the call (grey line), echo delay ±90 ms around the caller's own, deeper is lower. Number: change of delay in ms per s, +0.3 or more is going down.", fontsize=8, color=GREY, va="center")
    fig.savefig(out, dpi=110, facecolor="white"); print({"fast" if k else "slower": len(v) for k, v in G})


if __name__ == "__main__":
    warnings.filterwarnings("ignore"); main(*sys.argv[1:4])
