"""Independent recount for T-178 on the S01 development dates. Own parser, linear scans, no shared code.

Usage: python3 -I experiments/phase_response_check.py "$D"
Prints observed and null mean log cycle change for late (phase >= 0.5) and early cues.
"""
import csv
import math
import sys
from pathlib import Path

TAGS = {"sw106a", "sw114b", "sw119b", "sw061b", "sw078a", "sw085a", "sw090b"}


def main():
    recs = {}
    with open(Path(sys.argv[1]) / "S01" / "sperm-whale-dialogues.csv", newline="") as f:
        rd = csv.reader(f)
        h = next(rd)
        iw, it = h.index("Whale"), h.index("TsTo")
        for r in rd:
            if r[0][:6] not in TAGS:
                continue
            n = int(r[1])
            dur = sum(float(r[3 + k]) for k in range(n - 1))
            if dur > 0:
                recs.setdefault(r[0], []).append((r[iw], float(r[it]), float(r[it]) + dur))
    tot = {"obs_late": [0.0, 0], "obs_early": [0.0, 0], "null_late": [0.0, 0.0], "null_early": [0.0, 0.0]}
    for rows in recs.values():
        t0 = min(x[1] for x in rows) - 1
        span = max(x[2] for x in rows) + 1 - t0
        if len({x[0] for x in rows}) < 2 or span < 30:
            continue
        for w in {x[0] for x in rows}:
            mine = sorted((x[1], x[2]) for x in rows if x[0] == w)
            oth = [x[1] for x in rows if x[0] != w]
            shifted = [[t0 + (t - t0 + 5 + j * (span - 10) / 200) % span for t in oth] for j in range(200)]
            for k in range(1, len(mine) - 1):
                b, e = mine[k]
                P, T = b - mine[k - 1][0], mine[k + 1][0] - b
                if not (1 <= P <= 15 and 0 < T <= 30):
                    continue
                r = math.log(T / P)
                hi = b + min(P, T)
                first = min((t for t in oth if e < t < hi), default=None)
                if first is not None:
                    key = "obs_late" if (first - b) / P >= 0.5 else "obs_early"
                    tot[key][0] += r
                    tot[key][1] += 1
                for sh in shifted:
                    q = min((t for t in sh if e < t < hi), default=None)
                    if q is not None:
                        key = "null_late" if (q - b) / P >= 0.5 else "null_early"
                        tot[key][0] += r / 200
                        tot[key][1] += 1 / 200
    m = {k: v[0] / v[1] for k, v in tot.items()}
    print(f"late: {tot['obs_late'][1]} cues, r {m['obs_late']:+.4f} vs null {m['null_late']:+.4f}, "
          f"delta {m['obs_late'] - m['null_late']:+.4f}")
    print(f"early: {tot['obs_early'][1]} cues, r {m['obs_early']:+.4f} vs null {m['null_early']:+.4f}, "
          f"delta {m['obs_early'] - m['null_early']:+.4f}")


if __name__ == "__main__":
    main()
