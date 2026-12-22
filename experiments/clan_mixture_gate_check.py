"""Separate recount for clan_mixture_gate.py: stdlib csv parser, the merged T-203 EM and TV
functions, and whole held-out years (no subsampling). Recomputes the frozen verdict."""
import argparse
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import galapagos_clan_mixture as g  # noqa: E402  merged on main (T-203)


def length(row):
    gaps = [float(v) if v not in ("", None) else 0.0 for k, v in row.items() if k and k.startswith("ICI")]
    while gaps and gaps[-1] == 0:
        gaps.pop()
    return min(len(gaps) + 1, g.K)


def counts(lens):
    c = [0] * g.K
    for n in lens:
        c[n - 1] += 1
    return c


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pacific", required=True)
    ap.add_argument("--galapagos", required=True)
    a = ap.parse_args()
    rows = []
    with open(a.pacific, encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            if r["loc"] == "GAL":
                rows.append((int(r["year"]), r["clan_name"], length(r)))
    with open(a.galapagos, newline="") as f:
        s03 = [length(r) for r in csv.DictReader(f)]

    def fit(ref_rows, sample):
        P, names = [], []
        for c in g.CLANS:
            lens = [n for (_, cl, n) in ref_rows if cl == c]
            if len(lens) >= 30:
                P.append(g.counts_to_pmf(counts(lens)))
                names.append(c)
        obs = counts(sample)
        w = g.em_fit(P, obs, iters=20000, tol=1e-12)
        # POST HOC AFTER REVIEW: TV minimum by T-203's own two-phase simplex
        wm = g.tv_min_weights(P, obs)
        return g.tv_distance(g.mix_pmf(P, w), obs), g.tv_distance(g.mix_pmf(P, wm), obs)

    def verdict(s, vals):
        over = sum(t > 0.10 for t in vals)
        if s > max(vals) and over <= 1:
            v = "gate supported"
        elif over >= 3 or s <= max(vals):
            v = "gate uncalibrated (T-203 qualified)"
        else:
            v = "partly calibrated"
        return f"{over}/{len(vals)} years > 0.10; max {max(vals):.5f}; S03 {s:.5f} -> {v}"

    s03_tv, s03_min = fit(rows, s03)
    print(f"S03 TV at EM fit {s03_tv:.5f}; TV minimum {s03_min:.5f}")
    years = sorted({y for (y, _, _) in rows if sum(1 for r in rows if r[0] == y) >= 687})
    tvs, mins = [], []
    for y in years:
        ref = [r for r in rows if r[0] != y]
        held = [n for (yy, _, n) in rows if yy == y]
        t, m = fit(ref, held)
        tvs.append(t)
        mins.append(m)
        left = {c: sum(1 for r in ref if r[1] == c) for c in g.CLANS}
        own = {c: sum(1 for r in rows if r[0] == y and r[1] == c) for c in g.CLANS}
        thin = [f"{c} {left[c]}/{left[c] + own[c]}" for c in g.CLANS if own[c] and left[c] < own[c]]
        print(f"{y}: whole year n={len(held)} TV at EM fit {t:.5f}; TV minimum {m:.5f}; "
              f"clans left with fewer reference rows than held out: {', '.join(thin) or '-'}")
    print("whole-year verdict, EM fit: " + verdict(s03_tv, tvs))
    print("whole-year verdict, TV minimum (post hoc after review): " + verdict(s03_min, mins))


if __name__ == "__main__":
    main()
