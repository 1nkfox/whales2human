#!/usr/bin/env python3
"""The picture on the page: how the echo off the sea surface shows a caller's depth, and where callers went.

    python3 figure.py OUT.png [calls.csv]          fetches one 20 MB recording of the development set
"""
import csv, io, os, sys
import numpy as np, soundfile as sf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
import scan as m
import score as count

NAME = "pifsc/audio/pipan_10/laddsm_d/pipan_laddsm_d_03/audio/Ladd_D_03_090529_100000.d20.x.flac"
INK, GREY, HAIR, BLUE, ORANGE = "#191919", "#666666", "#e3e3e3", "#257de0", "#f47230"
STEP = 10                                                    # s per column


def echogram(b):
    """Mean level after the clicks of every 10 s of the clock, by delay, less the level around it. Calls: minute, first five clicks (ms)."""
    x = sf.read(io.BytesIO(b), dtype="float32", always_2d=True)[0][:m.BLOCK, 0]; tab, _ = m.timetable(b); y = m.sosfilt(m.BAND, x).astype("f4"); t, s = m.clicks(y); L = m.levels(y)
    def clock(u): k = np.searchsorted(tab[:, 0], u, side="right") - 1; return tab[k, 1] - tab[0, 1] + u - tab[k, 0]
    near = np.array([s[i] >= m.FOLLOW_DB and s[i] >= s[np.searchsorted(t, t[i] - .03):np.searchsorted(t, t[i] + .03)].max() for i in range(len(t))])
    T, S = t[near], s[near]; U = clock(T); end = len(x) / m.FS; n = int(clock(end - 1) // STEP) + 1; G = np.full((n, m.LAGS), np.nan)
    on = np.isin(np.arange(n), np.unique(clock(np.arange(0, end, 1.)) // STEP).astype(int))
    for k in range(n):
        q = np.flatnonzero(U // STEP == k)
        if len(q) < 3: continue
        w = (t > T[q[0]] - 1.5) & (t < T[q[-1]] + 1.5); R = m.rows(L, T[q], S[q], t[w], s[w], 1); c = np.isfinite(R).sum(0); G[k] = np.where(c >= 3, np.nansum(R, 0) / np.maximum(c, 1), np.nan)
    C = []
    for c, _ in m.codas(t, s):
        i = int((c[0] - .3) * m.FS)
        if m.tail(y[i:int((c[-1] + .4) * m.FS)], c - i / m.FS) > m.TAIL: C.append((clock(c[0]) / 60, 1e3 * (c[4] - c[0])))
    return G, C, on


def main(out, table=None):
    plt.rcParams.update({"font.size": 10, "text.color": INK, "axes.labelcolor": GREY, "xtick.color": GREY, "ytick.color": GREY, "axes.edgecolor": HAIR})
    local = os.environ.get("RECORDING"); G, C, on = echogram(open(local, "rb").read() if local else m.get(m.BUCKET + NAME))
    fig, ax = plt.subplots(1 + bool(table), 1, figsize=(9, 4.3 + 2.6 * bool(table)), gridspec_kw=dict(height_ratios=[1.9, 1] if table else [1]), squeeze=False); a = ax[0, 0]
    ramp = LinearSegmentedColormap.from_list("b", ["#ffffff", "#cfe2fa", "#7fb2ee", "#257de0", "#0e3f7a"]); ramp.set_bad("#ffffff")
    a.imshow(G.T, origin="lower", aspect="auto", extent=[0, len(G) * STEP / 60, 0, m.LAGS * 2], cmap=ramp, vmin=1, vmax=5.5, interpolation="nearest")
    for k in np.flatnonzero(np.diff(np.r_[1, on, 1]) < 0): e = k + np.argmax(np.r_[on[k:], 1]); a.axvspan(k * STEP / 60, e * STEP / 60, color="#f3f3f3", lw=0)
    a.set_ylim(700, 30); a.set_xlim(0, len(G) * STEP / 60); a.set_ylabel("echo delay (ms), longer = deeper"); a.set_xlabel("minutes from 10:00 UTC, 29 May 2009, Ladd Seamount. The recorder pauses in the grey bands")
    for at, five in C: a.plot([at, at], [34, 64], color=ORANGE if five < count.FAST else BLUE, lw=2, solid_capstyle="butt")
    a.set_title("A microphone on the seabed sees depth in the delay of the echo off the sea surface", loc="left", fontsize=11, fontweight="bold", color=INK, pad=22)
    for x, y, w in ((6, 590, "slow change: a hunting whale moves away"), (36, 360, "calls: the caller stays level"), (56.3, 215, "steeper: a whale goes down")): a.text(x, y, w, color=INK)
    for x, colour, w in ((0, ORANGE, "call with a fast start (first five clicks in under 0.5 s)"), (.47, BLUE, "call with a slower start")):
        a.plot([x + .004] * 2, [1.02, 1.06], color=colour, lw=2.5, transform=a.transAxes, clip_on=False, solid_capstyle="butt"); a.text(x + .014, 1.04, w, transform=a.transAxes, va="center", color=GREY, fontsize=9)
    for s in a.spines.values(): s.set_visible(False)
    if table:
        S = [r for r in csv.DictReader(open(table)) if count.readable(r) and int(r["near"]) >= count.BOUT]; F = count.firsts(count.encounters(S)); a = ax[1, 0]; g = np.random.default_rng(2)
        for row, (fast, colour, name) in enumerate(((False, BLUE, "slower start"), (True, ORANGE, "fast start"))):
            v = np.array([float(r["after_v"]) for r in F[fast]]); order = {}
            for x in np.sort(v): order.setdefault(round(x, 1), []).append(x)
            for x, q in order.items():
                a.scatter([x] * len(q), row + (np.arange(len(q)) - (len(q) - 1) / 2) * .085, s=42, color=colour, edgecolor="white", linewidth=1, zorder=3)
            a.text(-2.62, row, f"{name}\n{len(v)} encounters", ha="right", va="center", color=INK)
        for x in (-count.DEEPER + .05, count.DEEPER - .05): a.axvline(x, color=GREY, lw=1.2, ls=(0, (6, 4)), zorder=1)
        for x, w in ((-1.4, "going up"), (0, "level"), (1.4, "going down")): a.text(x, 1.62, w, ha="center", color=GREY)
        a.set_xlim(-2.6, 2.6); a.set_ylim(-.6, 1.85); a.set_yticks([]); a.set_xlabel("change of the echo delay in the minute after the call (ms per s)")
        a.set_title("First call of each kind in every encounter", loc="left", fontsize=11, fontweight="bold", color=INK)
        for k in ("left", "right", "top"): a.spines[k].set_visible(False)
    fig.tight_layout(); fig.savefig(out, dpi=130, facecolor="white")


if __name__ == "__main__":
    main(*sys.argv[1:3])
