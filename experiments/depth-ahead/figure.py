"""python3 figure.py depth-ahead.png"""
import sys

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import ahead as A

INK, SOFT, GRID, BLUE = "#0b0b0b", "#52514e", "#e4e2dc", "#2a78d6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": INK, "axes.labelcolor": SOFT, "xtick.color": SOFT, "ytick.color": SOFT})
f, axes = plt.subplots(1, 2, figsize=(9.6, 4.6), dpi=200, facecolor="#fcfcfb", sharex=True, sharey=True)
for x, (season, name) in zip(axes, (("development", "First seasons, where the question arose"), ("test", "All other seasons, planned test"))):
    P = A.Later(season)
    d = P.W.plain()
    q = P.likeness(d, P.draws(A.REPS))
    a, b, day = A.slope(P, d)
    x.set_facecolor("#fcfcfb")
    x.axhline(0, color=GRID, lw=1), x.axvline(0, color=GRID, lw=1)
    x.scatter(a, b, s=8, color=BLUE, alpha=0.25, lw=0)
    e = np.quantile(a, np.linspace(0, 1, 7))
    k = np.clip(np.searchsorted(e, a, side="right") - 1, 0, 5)
    for c in range(6):                                  # six equal groups: mean and 95% by drawing days
        m = k == c
        n = day.max() + 1
        s, w = np.bincount(day[m], b[m], n), np.bincount(day[m], minlength=n)
        r = np.random.default_rng(0).integers(n, size=(2000, n))
        lo, hi = np.nanpercentile(s[r].sum(1) / np.maximum(w[r].sum(1), 1), [2.5, 97.5])
        x.plot([a[m].mean()] * 2, [lo, hi], color=INK, lw=2, solid_capstyle="round")
        x.plot(a[m].mean(), b[m].mean(), "o", ms=8, color=INK, mec="#fcfcfb", mew=1.5)
    x.set_title(name, loc="left", fontsize=11, fontweight="bold")
    x.text(0.03, 0.03, f"{q[0]:+.2f} ({q[1]:+.2f} to {q[2]:+.2f})\n{q[4]} later whales, {q[5]} days", transform=x.transAxes, va="bottom", color=SOFT, fontsize=10, bbox=dict(facecolor="#fcfcfb", edgecolor="none", pad=2))
    x.set(xlim=(-2.2, 2.2), ylim=(-2.9, 2.6))
    x.set_xticks((-2, -1, 0, 1, 2)), x.set_yticks((-2, 0, 2))
    x.tick_params(length=0)
    for s in x.spines.values():
        s.set_visible(False)
axes[0].set_ylabel("depth of a later whale, deeper \u2192")
f.supxlabel("mean depth of the whales heard 1 to 45 minutes before, deeper \u2192", y=0.05, color=SOFT, fontsize=11)
f.suptitle("Where whales hunt now foretells how deep another whale hunts later", x=0.02, ha="left", fontsize=13, fontweight="bold")
f.text(0.02, 0.008, "Depth less what is usual for recorder, range and bearing, in units of its spread. Blue: later whales, too far away to be an earlier one. Black: six equal groups, mean and 95%.", color=SOFT, fontsize=7.5)
f.tight_layout(rect=(0, 0.045, 1, 0.99))
f.savefig(sys.argv[1], facecolor=f.get_facecolor())
