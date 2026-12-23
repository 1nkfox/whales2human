#!/usr/bin/env python3
"""Pictures for a blind look at the calls that vote, before the count. A card shows the echo delay against
time around the call, near the caller's own echo. It does not show the kind of start, the place or the line
the program found. The key stays in a separate file.

    python3 cards.py calls.csv DIRECTORY_WITH_SAVED_SOUND OUT_DIRECTORY
"""
import csv, os, sys
import numpy as np, soundfile as sf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import scan as m
import score as count

PER_SHEET, HALF, BEFORE, AFTER, STEP = 9, 90, 60, 62, 2.0       # cards, ms, s, s, s


def picture(row, sound):
    """Mean level by delay (2 ms) for every 2 s around the call."""
    at = float(row["at_s"]); x, _ = sf.read(os.path.join(sound, f"{row['file']}_{at:.2f}.flac"), dtype="float32"); c0 = min(75.0, at - at // 2250 * 2250)
    y = m.sosfilt(m.BAND, x).astype("f4"); t, s = m.clicks(y); L = m.levels(y)
    near = np.array([s[i] >= m.FOLLOW_DB and s[i] >= s[np.searchsorted(t, t[i] - .03):np.searchsorted(t, t[i] + .03)].max() for i in range(len(t))])
    T, S = t[near], s[near]; edge = np.arange(-BEFORE, AFTER + STEP, STEP); G = np.full((len(edge) - 1, m.LAGS), np.nan)
    for k in range(len(edge) - 1):
        q = np.flatnonzero((T - c0 >= edge[k]) & (T - c0 < edge[k + 1]))
        if len(q): w = (t > T[q[0]] - 1.5) & (t < T[q[-1]] + 1.5); R = m.rows(L, T[q], S[q], t[w], s[w], 1); n = np.isfinite(R).sum(0); G[k] = np.where(n, np.nansum(R, 0) / np.maximum(n, 1), np.nan)
    return G


def main(table, sound, out):
    S = [r for r in csv.DictReader(open(table)) if count.readable(r) and int(r["near"]) >= count.BOUT]; F = count.firsts(count.encounters(S))
    votes = sorted((r for k in F for r in F[k]), key=lambda r: (r["file"], float(r["at_s"]))); g = np.random.default_rng(len(votes)); g.shuffle(votes); os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "key.csv"), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(["card", "file", "at_s"]); w.writerows([i + 1, r["file"], r["at_s"]] for i, r in enumerate(votes))
    for a in range(0, len(votes), PER_SHEET):
        fig, ax = plt.subplots(3, 3, figsize=(15, 12)); ax = ax.ravel()
        for q in ax: q.set_visible(False)
        for q, i in zip(ax, range(a, min(a + PER_SHEET, len(votes)))):
            r = votes[i]; G = picture(r, sound); d = float(r["after_delay_ms"]); q.set_visible(True)
            q.imshow(G.T, origin="lower", aspect="auto", extent=[-BEFORE, AFTER, 0, m.LAGS * 2], cmap="Greys", vmin=0, vmax=7, interpolation="nearest")
            q.set_ylim(max(30, d - HALF) + 2 * HALF, max(30, d - HALF)); q.axvline(0, color="#257de0", lw=1); q.plot([-1.5], [d], ">", color="#257de0", ms=7); q.set_title(f"card {i + 1}", loc="left"); q.grid(axis="y", color="#dddddd", lw=.5)
        fig.supxlabel("seconds from the call"); fig.supylabel("echo delay (ms), deeper is lower"); fig.tight_layout(); fig.savefig(os.path.join(out, f"sheet{a // PER_SHEET + 1:02d}.png"), dpi=75); plt.close(fig)
    print(len(votes), "cards")


if __name__ == "__main__":
    main(*sys.argv[1:4])
