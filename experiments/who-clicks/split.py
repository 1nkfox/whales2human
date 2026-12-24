"""split.py TABLE.csv CLICKS_DIR META.yaml FILES.txt PROCESSES

Is one male in the table twice in a minute, and does that help the score? His click can reach a hydrophone twice, the second time by a longer way.
Within 30 ms clicks.py keeps only the stronger arrival. If that is now one, now the other, his clicks fall into two trains with two directions.
The other hydrophones still put both at one place. Found by @mussolene, added after the score."""
import contextlib
import io
import sys
from functools import partial
from multiprocessing import Pool
from pathlib import Path

import numpy as np

import voices

SAME, trains, heard = 1.5, voices.trains, []                             # ms


def tapped(*a):
    heard[:] = trains(*a)
    return iter(heard)


def delays(name, clicks, meta):
    """time, direction and delays in ms to the seven hydrophones of every train, in the order of the table"""
    voices.trains, voices.spacing = tapped, lambda cuts: (np.nan, 0.0)
    return [(r[0], r[6], *(1e3 * t[3].get(c, np.nan) for c in range(7))) for r, t in zip(voices.rows(name, clicks, meta), heard)]


if __name__ == "__main__":
    table, clicks, meta, files, jobs = sys.argv[1:]
    with Pool(int(jobs)) as p:
        D = np.array([r for x in p.imap(partial(delays, clicks=clicks, meta=meta), Path(files).read_text().split(), chunksize=4) for r in x])
    sys.argv[1:] = [table]
    with contextlib.redirect_stdout(io.StringIO()):
        import parts
    q, R = parts.q, parts.R
    assert len(D) == len(R) and np.array_equal(D[:, 0], R["time"]) and abs(D[:, 1] - R["way"]).max() < .001

    def one_place(i, j):
        """on how many hydrophones the two trains differ by the same time, and on how many both are heard"""
        d = D[i, 2:] - D[j, 2:]
        d = np.sort(d[np.isfinite(d)])
        return int((np.searchsorted(d, d + SAME, "right") - np.arange(len(d))).max()), len(d)

    pairs = [(i, j) for _, _, i, j in q.two if i < j and q.clear[""][i] and q.clear[""][j]]
    x = np.array([(q.turn(i, j), q.gap(q.v[i], q.v[j]), *one_place(i, j)) for i, j in pairs])
    twice = x[:, 2] >= 4
    print(f"{len(R)} trains; {len(pairs)} pairs of one minute and group, no echoes, both voices clear; {np.sum(x[:, 3] >= 4)} heard together on four hydrophones or more")
    print(f"one male twice, four or more hydrophones agree within {SAME} ms: {twice.sum()} pairs; voices less than .1 ms apart in {np.sum(twice & (x[:, 1] < .1))}, at most {x[twice, 1].max():.2f} ms")
    apart = (x[:, 3] >= 4) & ~twice
    print(f"  two places, at most three agree: {apart.sum()} pairs; voices less than .1 ms apart in {np.sum(apart & (x[:, 1] < .1))}")
    late = {}
    for i, j in np.array(pairs)[twice]:
        d = D[i, 2:] - D[j, 2:]
        n = [np.sum((d >= e) & (d <= e + SAME)) for e in d]
        k = d[np.argmax(n)]
        off = abs(d - np.median(d[(d >= k) & (d <= k + SAME)]))
        c = [voices.NAMES[m] for m in np.flatnonzero(off > SAME)]
        late.setdefault(c[0] if len(c) == 1 else "more than one", []).append(np.nanmax(off))
    print("  the hydrophone that does not agree, how deep it lies, how many pairs, its delay in ms: middle, least, most")
    for h in sorted(q.DEPTH, key=q.DEPTH.get):
        if h in late:
            print(f"    {h} {q.DEPTH[h]:.0f} m: {len(late[h])}, {np.median(late[h]):.1f}, {min(late[h]):.1f}, {max(late[h]):.1f}")
    print("    more than one:", len(late.get("more than one", [])))
    for lo, hi in ((0, 3), (3, 5), (5, 181)):
        k = (x[:, 0] >= lo) & (x[:, 0] < hi)
        print(f"  {lo} to {hi} degrees apart: {np.sum(k & twice)} of {k.sum()} pairs, voices .1 ms or more apart in {np.sum(k & twice & (x[:, 1] >= .1))}")
    for title, cases in (("1. far ears", parts.far), ("2. found again", parts.again)):
        right = np.array([c[3] for c in cases])
        same, both = np.array([one_place(c[0], c[1]) for c in cases]).T
        print(title)
        doubt = (both < 4) & (same >= 2)
        rest = (same < 4) & ~doubt
        for name, k in (("all", right >= 0), ("one male twice", same >= 4), ("perhaps, only three hydrophones heard both and two agree", doubt), ("the rest", rest), ("  of them heard together on four or more", rest & (both >= 4))):
            print(f"  {name}: right in {right[k].sum()} of {k.sum()}" + (f", {right[k].mean():.1%}" if k.any() else ""))
