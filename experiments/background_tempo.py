"""One forecast per wearer start, after an independent recount of #269."""
import argparse
import csv
from collections import Counter, defaultdict
from dataclasses import dataclass
from math import log, log1p
from pathlib import Path
from statistics import mean, pstdev
from types import SimpleNamespace

import numpy as np
import xlrd

from .early_entry import DAYS, EXTRA, HASH, MS, S, audio, checked, ns

DIALOGUE = "S01/sperm-whale-dialogues.csv"
ORIGINAL = "106a 114b 119a 061b 078a 085a 090a".split()


def fit(x, y, test):
    mu, sd = x.mean(axis=0), x.std(axis=0)
    sd[sd == 0] = 1
    z = (x - mu)/sd
    # Centring leaves the intercept unpenalized. Append an identity for ridge 1.
    beta = np.linalg.lstsq(np.vstack([z, np.eye(x.shape[1])]),
                           np.r_[y-y.mean(), np.zeros(x.shape[1])], rcond=None)[0] / sd
    return y.mean()+(test-mu) @ beta, beta


def reproduce(root):
    """Match the original exposure unit before switching to distinct targets."""
    files = defaultdict(list)
    with checked(root, DIALOGUE).open(newline="") as stream:
        for i, r in enumerate(csv.DictReader(stream), 2):
            rec = r["REC"]
            if rec[2:6] not in ORIGINAL:
                continue
            n = int(r["nClicks"])
            gaps = [float(r["ICI"+str(j)]) for j in range(1, n)]
            t, d = float(r["TsTo"]), sum(gaps)
            ok = n >= 3 and 0 < min(gaps) and max(gaps) <= 1
            files[rec].append(SimpleNamespace(t=t, end=t+d, row=i, role=r["Whale"],
                                              x=log(d/(n-1)) if ok else None))
    pairs = []
    for rec, calls in sorted(files.items()):
        calls.sort(key=lambda c: (c.t, c.row))
        for a in calls:
            others = [c for c in calls if c.role != a.role]
            if a.x is None or any(a.t <= c.t <= a.end or c.t < a.end < c.end for c in others):
                continue
            b = next((c for c in others if a.end < c.t <= a.end+10), None)
            if not b or b.x is None:
                continue
            last = [c for c in others if c.role == b.role and 0 < a.t-c.t <= 60]
            if not last or last[-1].x is None:
                continue
            recent = [c for c in calls if 0 < a.t-c.t <= 30]
            own = sum(c.role == a.role for c in recent)
            shared = [c.x for c in recent if c.x is not None]
            x = [last[-1].x, log1p(min(a.t-c.t for c in others if c.t < a.t)),
                 len(recent)-own, own, log(b.t-a.end)]
            pairs.append((rec[2:6], a.row, b.row, b.x, x, a.x, mean(shared) if shared else None))
    for use_mean in [False, True]:
        p = [r for r in pairs if not use_mean or r[6] is not None]
        tags = np.array([r[0] for r in p])
        y = np.array([r[3] for r in p])
        x = np.array([r[4]+([r[6]] if use_mean else [])+[r[5]] for r in p])
        multiplicity = Counter(Counter(r[2] for r in p).values())
        print("#269", "with mean" if use_mean else "original", len(p),
              "unique targets", sum(multiplicity.values()), "multiplicities", dict(multiplicity))
        gains = []
        for tag in ORIGINAL:
            test = tags == tag
            losses = []
            for v in [x[:, :-1], x]:
                pred, _ = fit(v[~test], y[~test], v[test])
                losses.append(np.mean((y[test]-pred)**2))
            gains.append(losses[0]-losses[1])
            print(tag, test.sum(), len({r[2] for r in p if r[0] == tag}),
                  *np.round(losses, 7), round(gains[-1], 7))
        print("equal date gain", mean(gains))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    reproduce(args.root)
