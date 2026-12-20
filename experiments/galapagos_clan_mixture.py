"""T-203. Can a clan mixture explain the S03 Galapagos coda length distribution?

Builds on T-201 (#201, envelope check). Fits maximum-likelihood non-negative weights
over the seven S02 GAL clan length PMFs via EM (multinomial mixture, stdlib only),
then measures total-variation distance and a Pearson chi-square goodness-of-fit
against a parametric bootstrap. A date bootstrap gives TV uncertainty. Compares the
best single clan and pooled S02 GAL.

Caller-association only; no identity; no recipient claim. Reanalysis, not replication.

Usage (inputs outside the checkout, stdlib only):
    python3 -I experiments/galapagos_clan_mixture.py \
        --pacific "$D/S02/pacific_coda_data.csv" --galapagos "$D/S03/codasp.galapagos.20260423.csv" \
        [--csv OUT.csv] [--pboot 2000] [--dboot 2000] [--seed 202]
"""
import argparse
import csv
import hashlib
import os
import random
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import closing  # hashes only

CLANS = ["REG", "PO", "PALI", "SH", "SI", "FP", "RI"]
K = 30  # bins 1..30


def nclicks(row):
    g = [float(v or 0) for k, v in row.items() if k.startswith("ICI")]
    while g and g[-1] == 0:
        g.pop()
    return len(g) + 1


def parse(path, sha, gal_only):
    if hashlib.sha256(path.read_bytes()).hexdigest() != sha:
        raise ValueError("SHA-256 mismatch")
    out = []
    with path.open(encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            if gal_only and row.get("loc") != "GAL":
                continue
            n = nclicks(row)
            if n < 1:
                continue
            out.append((row.get("clan_name"), row["date"], min(n, K)))
    return out


def counts_to_pmf(counts):
    tot = sum(counts)
    return [c / tot for c in counts]


def em_fit(P, observed, iters=1000, tol=1e-7):
    """P: list of clan PMFs (each length K). observed: counts length K. Returns weights."""
    m = len(P)
    N = sum(observed)
    w = [1.0 / m] * m
    nz = [k for k in range(K) if observed[k] > 0]
    for _ in range(iters):
        mix = [sum(w[c] * P[c][k] for c in range(m)) for k in range(K)]
        new = [0.0] * m
        for k in nz:
            mk = mix[k]
            if mk <= 0:
                continue
            ok = observed[k]
            for c in range(m):
                new[c] += ok * (w[c] * P[c][k]) / mk
        new = [x / N for x in new]
        delta = max(abs(new[c] - w[c]) for c in range(m))
        w = new
        if delta < tol:
            break
    return w


def mix_pmf(P, w):
    return [sum(w[c] * P[c][k] for c in range(len(P))) for k in range(K)]


def tv_distance(pmf, observed):
    N = sum(observed)
    return 0.5 * sum(abs(pmf[k] - observed[k] / N) for k in range(K))


def chi_square(pmf, observed):
    """Pearson chi-square, pooling bins with expected < 1 into a tail bin."""
    N = sum(observed)
    exp = [N * pmf[k] for k in range(K)]
    # accumulate bins with expected>=1 individually; pool the rest
    num = 0.0
    pool_o = 0.0
    pool_e = 0.0
    used = 0
    for k in range(K):
        if exp[k] >= 1:
            num += (observed[k] - exp[k]) ** 2 / exp[k]
            used += 1
        else:
            pool_o += observed[k]
            pool_e += exp[k]
    if pool_e > 0:
        num += (pool_o - pool_e) ** 2 / pool_e
        used += 1
    return num, used


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--pacific", type=Path, required=True)
    ap.add_argument("--galapagos", type=Path, required=True)
    ap.add_argument("--csv", type=Path)
    ap.add_argument("--pboot", type=int, default=2000)
    ap.add_argument("--dboot", type=int, default=2000)
    ap.add_argument("--seed", type=int, default=202)
    args = ap.parse_args()
    s02 = parse(args.pacific, closing.HASHES["pacific"], True)
    s03 = parse(args.galapagos, closing.HASHES["galapagos"], False)

    # Clan PMFs.
    clan_counts = {c: [0] * K for c in CLANS}
    for clan, date, n in s02:
        if clan in clan_counts:
            clan_counts[clan][n - 1] += 1
    P = [counts_to_pmf(clan_counts[c]) for c in CLANS]

    # S03 counts and per-date counts.
    obs = [0] * K
    by_date = defaultdict(lambda: [0] * K)
    for clan, date, n in s03:
        obs[n - 1] += 1
        by_date[date][n - 1] += 1
    N = sum(obs)
    dates = list(by_date)

    # Fit mixture.
    w = em_fit(P, obs)
    pmf = mix_pmf(P, w)
    tv = tv_distance(pmf, obs)
    chi, used = chi_square(pmf, obs)
    print("Fitted clan mixture weights:")
    for c, wc in sorted(zip(CLANS, w), key=lambda x: -x[1]):
        print(f"  {c:5} {wc:.4f}")
    print(f"TV distance = {tv:.5f}; chi-square = {chi:.3f} (bins used {used}); N={N}")

    # Single best clan and pooled S02 GAL.
    single = min((tv_distance(P[i], obs), CLANS[i]) for i in range(len(CLANS)))
    pooled_counts = [sum(clan_counts[c][k] for c in CLANS) for k in range(K)]
    pooled_pmf = counts_to_pmf(pooled_counts)
    pooled_tv = tv_distance(pooled_pmf, obs)
    print(f"Best single clan: {single[1]} TV={single[0]:.5f}; pooled S02 GAL TV={pooled_tv:.5f}")

    # Parametric bootstrap chi-square null.
    rng = random.Random(args.seed)
    cum = []
    acc = 0.0
    for p in pmf:
        acc += p
        cum.append(acc)
    ge = 0
    for _ in range(args.pboot):
        sim = [0] * K
        for _ in range(N):
            u = rng.random()
            # binary search cum
            lo, hi = 0, K - 1
            while lo < hi:
                mid = (lo + hi) // 2
                if u <= cum[mid]:
                    hi = mid
                else:
                    lo = mid + 1
            sim[lo] += 1
        wsim = em_fit(P, sim)
        chis, _ = chi_square(mix_pmf(P, wsim), sim)
        ge += chis >= chi - 1e-9
    pval = (1 + ge) / (args.pboot + 1)
    print(f"Parametric bootstrap ({args.pboot}): chi-square p = {pval:.4f}")

    # Date bootstrap TV (refit).
    tvs = []
    for _ in range(args.dboot):
        rs = [0] * K
        for _ in dates:
            d = by_date[dates[rng.randrange(len(dates))]]
            for k in range(K):
                rs[k] += d[k]
        wr = em_fit(P, rs)
        tvs.append(tv_distance(mix_pmf(P, wr), rs))
    tvs.sort()
    lo = tvs[int(.025 * args.dboot)]
    hi = tvs[int(.975 * args.dboot)]
    print(f"Date bootstrap ({args.dboot}, refit): TV 95% CI [{lo:.5f}, {hi:.5f}]")

    # Frozen verdict.
    if tv <= 0.05 and pval >= 0.05:
        v = "clan mix sufficient"
    elif tv > 0.10 or pval < 0.01:
        v = "clan mix insufficient"
    else:
        v = "inconclusive"
    print(f"\nPRIMARY verdict: {v}")

    if args.csv:
        with args.csv.open("w", newline="", encoding="utf-8") as f:
            wtr = csv.writer(f)
            wtr.writerow(["clan", "weight"])
            for c, wc in zip(CLANS, w):
                wtr.writerow([c, f"{wc:.6f}"])
            wtr.writerow(["TV", f"{tv:.6f}"])
            wtr.writerow(["chi_square", f"{chi:.4f}"])
            wtr.writerow(["p_value", f"{pval:.4f}"])
        print(f"wrote {args.csv}")


if __name__ == "__main__":
    main()
