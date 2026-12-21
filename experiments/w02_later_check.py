"""Independent recount for experiments/w02-later-plan.md (written separately from
w02_later.py: pandas rolling windows, searchsorted shared-click screen, its own
clock offsets). Prints the later-date events and the decisive counts.

    python3 -I experiments/w02_later_check.py DIALOGUES.csv RETAG.csv S06_DIR
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.io import loadmat

TAGS = {"sw091a": "2015-04-01", "sw091b": "2015-04-01", "sw097a": "2015-04-07", "sw100a": "2015-04-10",
        "sw100b": "2015-04-10", "sw115b": "2016-04-24", "sw133a": "2016-05-12", "sw133b": "2016-05-12",
        "sw134a": "2016-05-13"}


def main():
    dlg, _retag, s06 = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    df = pd.read_csv(dlg, encoding="utf-8-sig")
    df["row"] = df.index + 2
    df["tag"] = df.REC.str[:6]
    df = df[df.tag.isin(TAGS)].copy()
    ici = [f"ICI{k}" for k in range(1, 29)]
    clicks = {r.row: r.TsTo + np.concatenate([[0], np.cumsum([getattr(r, c) for c in ici[:r.nClicks - 1]])])
              for r in df.itertuples()}
    wearer = df[(df.Whale == 1) & (df.nClicks >= 5)].copy()
    wearer["span"] = wearer[["ICI1", "ICI2", "ICI3", "ICI4"]].sum(axis=1)

    # shared click within 1 ms with any other row on the same tag
    bad = set()
    for tag, g in df.groupby("tag"):
        allc = np.sort(np.concatenate([clicks[r] for r in g.row]))
        for r in g[g.Whale == 1].row:
            own = clicks[r]
            for t in own:
                i = np.searchsorted(allc, t)
                nb = allc[max(0, i - 2):i + 3]
                if np.sum(np.abs(nb - t) <= 0.001) > 1 + np.sum(np.abs(own - t) <= 0.001) - 1:
                    bad.add(r)
                    break
    # same-date duplicate wearer rows (same n, first four gaps within 3 ms, near the modal offset)
    for x in TAGS:
        for y in TAGS:
            if x >= y or TAGS[x] != TAGS[y]:
                continue
            a, b = df[(df.tag == x) & (df.nClicks >= 5)], df[(df.tag == y) & (df.nClicks >= 5)]
            m = a.merge(b, on="nClicks", suffixes=("_x", "_y"))
            ok = np.ones(len(m), bool)
            for c in ("ICI1", "ICI2", "ICI3", "ICI4"):
                ok &= (m[c + "_x"] - m[c + "_y"]).abs().to_numpy() <= 0.003
            m = m[ok]
            if len(m) < 5:
                continue
            dt = (m.TsTo_y - m.TsTo_x).to_numpy()
            mode = pd.Series(np.floor(dt / 2)).mode().iloc[0] * 2 + 1
            near = dt[np.abs(dt - mode) <= 1]
            if len(near) < 5:
                continue
            off = np.median(near)
            mm = m[(m.Whale_x == 1) & (m.Whale_y == 1) & ((m.TsTo_y - m.TsTo_x - off).abs() <= 2)]
            bad |= set(mm.row_x) | set(mm.row_y)

    out = []
    for tag in TAGS:
        f = next(s06.glob(f"sw1?_{tag[2:]}prh*.mat"))
        d = loadmat(f, squeeze_me=True, variable_names=["p", "fs"])
        fs = float(d["fs"])
        p = pd.Series(np.asarray(d["p"], float))
        p.iloc[0] = p.iloc[1]
        w = 2 * round(0.25 * fs) + 1
        z = p.rolling(w).median().to_numpy()
        deep = np.flatnonzero(z > 10)
        end = deep[-1] + round(60 * fs) + 1
        z = z[:end]
        L5 = round(5 * fs)
        shallow = pd.Series((z <= 10).astype(float))
        vis_start = np.flatnonzero(shallow[::-1].rolling(L5).sum()[::-1].to_numpy() == L5)
        seen = set()
        for r in wearer[wearer.tag == tag].sort_values(["TsTo", "row"]).itertuples():
            k5 = int(np.floor(fs * (r.TsTo + r.span)))
            if k5 >= len(z) or not z[k5] > 10:
                continue
            exc = np.searchsorted(vis_start, k5)
            if exc in seen or r.row in bad:
                continue
            seen.add(exc)
            if k5 + round(1205 * fs) > len(z):
                continue
            away = not np.any((vis_start >= k5) & (vis_start < k5 + round(1200 * fs)))
            spd = (z[round((r.TsTo - 1) * fs)] - z[round((r.TsTo - 6) * fs)]) / 5
            out.append((TAGS[tag], tag, r.row, r.span < 0.5, spd >= 0.9, away))
    ev = pd.DataFrame(out, columns=["date", "tag", "row", "fast", "desc", "away"])
    print(ev.to_string(index=False))
    f, s = ev[ev.fast], ev[~ev.fast]
    print(f"RECOUNT events {len(ev)} on {ev.date.nunique()} dates; fast {f.away.sum()}/{len(f)} away; "
          f"slower {s.away.sum()}/{len(s)} away; sound correct {(ev.fast == ev.away).sum()}; "
          f"movement correct {(ev.desc == ev.away).sum()}")


if __name__ == "__main__":
    main()
