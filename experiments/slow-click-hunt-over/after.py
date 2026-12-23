"""Looked at after the score. None of it was planned and none of it decides.

python3 -I after.py HERE p106.svg Manuscript_mtab_etab.Rd FOLDER_WITH_SVG"""
import sys

sys.path.insert(0, sys.argv[1])
import numpy as np
import test
import thesis
from development import OLD, tag
from plots import read
from rule import expected, line, marked, moments, score
from tables import s148m


def scored(T, move=0):
    """The rule with every slow click moved by some seconds."""
    return score({w: (M, expected(M), marked(dict(t, slow=t["slow"] + move), M)) for w, t in T.items() for M in [moments(t)]})


def scaled(svg, how):
    """The drawing with its time scale from one gap between ticks and not from the whole axis."""
    out = {}
    for w, o in thesis.read(svg).items():
        gap = np.diff(o["ticks"][0])
        k = gap.mean() / dict(first=gap[0], smallest=gap.min(), last=gap[-1])[how]
        out[w] = dict(o, line=[q * [k, 1] for q in o["line"]], slow=o["slow"] * [k, 1], column=o["column"] * k)
    return out


def split(name, T):
    """Moments with and without regular clicking in their minute: how many hunt again, by slow click."""
    rows = []
    for t in T.values():
        M = moments(t)
        on, k = marked(t, M), t["clicking"][M[:, 1].astype(int)] > 6
        first = np.zeros(len(M), bool)
        j = np.flatnonzero(on)
        first[j[np.unique(M[j, 0], return_index=True)[1]]] = True
        rows.append([f(x) for c in (k, ~k) for m in (~on & c, first & c) for f, x in ((len, M[m]), (sum, M[m, 4]))])
    n = np.sum(rows, 0).astype(int)
    print(f"{name:<16}{n[3]:>5} of {n[2]:<4}{n[1]:>6} of {n[0]:<6}{n[7]:>5} of {n[6]:<4}{n[5]:>6} of {n[4]}")


if __name__ == "__main__":
    svg, depths, pages = sys.argv[2:5]
    T, A = test.tables(svg, depths)[0], s148m(depths)
    D = {w: t for w, (off, t) in ((w, tag(read(f"{pages}/{n}.svg"), A[w])) for w, n in OLD.items()) if off <= 10}
    print(f"{'':<60}{'cases':>5}{'whales':>7}{'seen':>6}{'expected':>9}{'chance':>9}{'whales':>10}{'signs':>9}")
    for how in "first", "smallest", "last":
        X, info = test.tables(svg, depths, drawing=scaled(svg, how))
        line(f"time scale from the {how} gap, largest misfit {max(i['difference'] for i in info.values()):.1f} m", scored(X))
    for name, S in ("test", T), ("2016 and 2017", D):
        for move in -120, -60, 0, 60:
            line(f"{name}, slow clicks moved by {move} s", scored(S, move))
    print("\nhunt again       regular clicking in the minute    no regular clicking (6 s or less)\n                slow click   none             slow click   none")
    split("test", T)
    split("2016 and 2017", D)
