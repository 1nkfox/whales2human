"""S07J Phase 2: can the audio of a clip be matched to a DC row without the join?

usage: python -I phase2.py S07_DIR DominicaCodas.csv S19A IDS2_map IDS2_chain OUT.csv
Frozen (PLAN.md): anchored match (first click at 0.5 s +- 5 ms, scales 0.99/1/1.01)
against every candidate DC row of the block's years; confident unique match = best
row f >= 0.9 with n >= 5 and every other candidate at least two matched clicks lower.
Exploratory (added after the Phase 1 outcome): the same rule with the pattern placed
anywhere in the clip ('free'), and a size-matched null whose candidates are DC rows
from years with no S07 clip (2011, 2012, 2014, 2016), where no true match exists.
Score uses click times only (no type, unit, IDN, length or study outcome).
Implementation: detections dilated by tol into 0.25 ms occupancy bins.
"""
import csv
import os
import random
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s07j_common import PAD, block, clip_detections, inventory, load_dc, load_map, pattern

PARAMS = dict(smooth_ms=0.5, k_mad=15, sep_ms=5, rel=0.05)
BIN, TOLB, WINB = 0.00025, 8, 20
SCALES = (0.99, 1.0, 1.01)
YEARS = {"44.1k mono": {"2005"}, "44.1k stereo": {"2005"}, "120k": {"2015"},
         "96k": {"2007", "2010"}, "48k": {"2008", "2009", "2010"}}
NULL_YEARS = {"2011", "2012", "2014", "2016"}


def occupancy(t, nb):
    occ = np.zeros(nb + 1, np.int8)
    if len(t):
        b = np.round(t / BIN).astype(int)
        for d in range(-TOLB, TOLB + 1):
            occ[np.clip(b + d, 0, nb)] = 1
    return occ


def scores(occs, pats, nb):
    """pats: list of (n, [bin arrays per scale]); returns anchored, free counts."""
    anc = np.zeros(len(pats), int)
    fre = np.zeros(len(pats), int)
    a0 = int(round(PAD / BIN))
    for i, (n, bl) in enumerate(pats):
        for pb in bl:
            span = pb[-1]
            if span >= nb:
                continue
            for occ in occs:
                L = nb - span
                cnt = np.zeros(L, np.int16)
                for p in pb:
                    cnt += occ[p:p + L]
                fre[i] = max(fre[i], int(cnt.max()))
                lo, hi = max(0, a0 - WINB), min(L, a0 + WINB + 1)
                if hi > lo:
                    anc[i] = max(anc[i], int(cnt[lo:hi].max()))
    return anc, fre


def unique(cnt, ns, idx):
    """Frozen rule on candidate subset idx -> (best index or -1, best count, runner-up)."""
    c = cnt[idx]
    o = np.argsort(-c, kind="stable")
    b = idx[o[0]]
    second = c[o[1]] if len(o) > 1 else 0
    ok = ns[b] >= 5 and cnt[b] >= 0.9 * ns[b] and cnt[b] - second >= 2
    return (int(b) if ok else -1), int(cnt[b]), int(second)


def one(job):
    c, path, cand_lines, pats, ns, null_idx, year_idx, ys_idx, joined = job
    fs, dur, ts, hs, live = clip_detections(path, PARAMS)
    nb = int(round(dur / BIN))
    occs = [occupancy(np.sort(t), nb) for t in ts]
    anc, fre = scores(occs, pats, nb)
    out = dict(clip=c, joined=joined)
    for name, cnt in (("anc", anc), ("free", fre)):
        for sub, idx in (("year", year_idx), ("ysm", ys_idx), ("null", null_idx)):
            b, bc, sc = unique(cnt, ns, idx)
            out[f"{name}_{sub}_line"] = cand_lines[b] if b >= 0 else ""
            out[f"{name}_{sub}_best"] = bc
            out[f"{name}_{sub}_second"] = sc
        j = cand_lines.index(joined) if joined in cand_lines else -1
        out[f"{name}_joined"] = int(cnt[j]) if j >= 0 else ""
    return out


def main():
    S07, DCF, S19A, MAPF, CHAINF, OUT = sys.argv[1:7]
    dc = load_dc(DCF)
    inv = inventory(S07)
    jm = load_map(MAPF, CHAINF, S19A, dc)
    good = [ln for ln in sorted(dc) if dc[ln]["ok"] and dc[ln]["n"] >= 3]
    jobs = []
    cache = {}
    for c in sorted(jm):
        blk = block(c, inv)
        if blk not in YEARS:
            continue
        key = blk
        if key not in cache:
            yl = [ln for ln in good if dc[ln]["date"][:4] in YEARS[blk]]
            nl = [ln for ln in good if dc[ln]["date"][:4] in NULL_YEARS]
            rng = random.Random(5)
            m = min(len(yl), len(nl))
            ys, ns_ = sorted(rng.sample(yl, m)), sorted(rng.sample(nl, m))
            cand = sorted(set(ys) | set(ns_) | set(yl))
            pats = [(dc[ln]["n"], [np.round(pattern(dc[ln]["ici"]) * s / BIN).astype(int) for s in SCALES]) for ln in cand]
            nsa = np.array([dc[ln]["n"] for ln in cand])
            pos = {ln: i for i, ln in enumerate(cand)}
            cache[key] = (cand, pats, nsa, np.array([pos[ln] for ln in ns_]), np.array([pos[ln] for ln in yl]),
                          np.array([pos[ln] for ln in ys]))
        cand, pats, nsa, null_idx, year_idx, ys_idx = cache[key]
        jobs.append((c, f"{S07}/{c}.wav", cand, pats, nsa, null_idx, year_idx, ys_idx, jm[c]))
    with ProcessPoolExecutor(max_workers=3) as ex:
        res = list(ex.map(one, jobs, chunksize=4))
    for r in res:
        r["block"] = block(r["clip"], inv)
    keys = ["clip", "block", "joined"] + [k for k in res[0] if k not in ("clip", "block", "joined")]
    with open(OUT, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=keys)
        w.writeheader()
        w.writerows(res)
    print("clips", len(res))


if __name__ == "__main__":
    main()
