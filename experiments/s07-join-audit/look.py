"""S07J visual check (exploratory): envelope of each channel with the joined row's
predicted clicks at the 0.5 s crop rule and the detector's picks.
usage: python -I look.py S07_DIR DominicaCodas.csv S19A IDS2_map IDS2_chain OUT.png clip [clip ...]"""
import os, sys
import numpy as np, soundfile as sf
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s07j_common import PAD, envelopes, detect, load_dc, load_map, pattern
S07, DCF, S19A, MAPF, CHAINF, OUT = sys.argv[1:7]
clips = [int(c) for c in sys.argv[7:]]
dc = load_dc(DCF); jm = load_map(MAPF, CHAINF, S19A, dc)
fig, axs = plt.subplots(len(clips), 1, figsize=(12, 2.1 * len(clips)))
for ax, c in zip(np.atleast_1d(axs), clips):
    x, fs = sf.read(f"{S07}/{c}.wav", always_2d=True)
    e = envelopes(x, fs, 0.5)
    t = np.arange(len(e)) / fs
    for ch in range(e.shape[1]):
        ax.plot(t, 10 * np.log10(e[:, ch]) + 25 * ch, lw=0.5)
        d, _ = detect(e[:, ch], fs, 15, 5, 0.05)
        ax.plot(d, np.full(len(d), -3 + 25 * ch), "k|", ms=8)
    r = dc[jm[c]]
    for p in PAD + pattern(r["ici"]):
        ax.axvline(p, color="r", lw=0.8, alpha=0.7)
    ax.set_title(f"clip {c} ({fs} Hz) -> DC line {jm[c]} {r['date']} n={r['n']}", fontsize=8)
    ax.set_xlim(0, t[-1])
fig.tight_layout(); fig.savefig(OUT, dpi=80)
