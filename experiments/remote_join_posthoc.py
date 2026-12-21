"""Usage: python3 -I experiments/remote_join_posthoc.py DATA_DIR [--procs N]

T-1068, post hoc, added after an internal review before merging; the reviewer's figures came first.
Nothing here enters the frozen verdict (inconclusive). Imports the scorer remote_join.py unchanged and
its pinned modules from DATA_DIR (see remote_join.py). Prints:

(a) censoring and role sensitivities, each a refit of the primary model with other roles for the codas
    the primary leaves unknown, and whether the frozen 'failed transfer' condition would hold;
(b) listener own starts in (o, o + 1] per other-coda first click o, by that coda's role;
(c) exp(beta_end) with its profile interval from the primary fit;
(d) the approximate power at HR 2.0 and 1.5 (may_wearer_join.approx_power's formula);
(e) an approximate z-test of the primary HR against T-737's 2018 holdout HR.

Nothing is written.
"""

import argparse
import bisect
import math
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import remote_join as rj

# T-737's 2018 holdout, theories/current/may-wearer-join.md line 49 at 28335894 (Takexito/whales2human)
HOLDOUT_HR, HOLDOUT_LO, HOLDOUT_HI = 2.10, 1.51, 2.89
Z975 = 1.959963984540054


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def sheets_by(rs, recs, kind):
    """rj.listener_sheets with the role of each coda given by kind(c, centre): 'own', 'cue', 'unknown'
    (not a row; censors a case at its first click) or None (ignored: neither a row nor a censor)."""
    out = []
    for name in sorted(recs):
        for centre, _ in rs.listeners(recs[name], rs.PRIMARY):
            tag = f"{name} {centre:.3f}"
            rows, unknown = [], []
            for c in recs[name]:
                r = kind(c, centre)
                if r == "unknown":
                    unknown.append(c["times"][0])
                elif r is not None:
                    rows.append(
                        {
                            "line": c["line"],
                            "size": float(c["n"]),
                            "focal": float(r == "own"),
                            "times": list(c["times"]),
                        }
                    )
            out.append(({"stem": tag, "tag": tag, "date": rs.encounter(name), "rows": rows}, sorted(unknown)))
    return out


def fit_all(mw, sheets):
    ivs, _, ctx, _ = rj.cases(mw, sheets)
    D = mw.make_design(ivs, ctx)
    b = mw.fit(D, mw.FULL)
    ci = mw.profile_ci(D, b)
    return ivs, ctx, D, b, (math.exp(ci[0]), math.exp(ci[1]))


def variants(rs):
    near = rs.PRIMARY[2]

    def primary(c, m):
        return rs.role(c, m, near)

    return {
        "T-1056's variant: unknown codas with no IPI or >= 0.10 ms as cues": lambda c, m: rs.role(c, m, near, True),
        "close-IPI joiners as cues (reliable, > 0.05 ms)": lambda c, m: (
            "cue" if primary(c, m) == "unknown" and c["reliable"] else primary(c, m)
        ),
        "unknown codas ignored (no censoring)": lambda c, m: None if primary(c, m) == "unknown" else primary(c, m),
        "every non-own coda a cue, nothing censored": lambda c, m: "own" if primary(c, m) == "own" else "cue",
    }


def failed_transfer(mw, b, hi, ivs, ctx, procs):
    """The frozen 'failed transfer' condition (remote-join-plan.md), with rotations only when it needs them."""
    if b <= 0 and hi < mw.HR_REFUTE:
        return "holds (beta_on <= 0 and upper bound < 1.5)"
    if b > 0:
        return "does not hold (beta_on > 0)"
    bs, _ = mw.run_rotations(ivs, ctx, mw.ROTATIONS, procs)
    p_lower = (1 + sum(x <= b for x in bs)) / (mw.ROTATIONS + 1)
    return f"{'holds' if p_lower <= 0.05 else 'does not hold'} (upper bound >= 1.5; p_lower {p_lower:.6f})"


def main():
    parser = argparse.ArgumentParser(
        description=__doc__.split("\n\n")[0], formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("data_dir", type=Path)
    parser.add_argument("--procs", type=int, default=1)
    args = parser.parse_args()
    rs, _, _, mw = rj.modules(args.data_dir)
    recs = rs.load(args.data_dir)
    near = rs.PRIMARY[2]
    primary = rj.listener_sheets(rs, recs, rs.PRIMARY)
    assert sheets_by(rs, recs, lambda c, m: rs.role(c, m, near)) == primary  # the generic builder is the scorer's

    print("== Primary (reproduced from remote_join.py's functions)")
    ivs, _, D, b, ci = fit_all(mw, primary)
    print(
        f"cases {len(ivs)}, events {len(D)}, O {mw.observed(D)}, E_own {mw.e_own(D):.8f}, beta_on {b[0]:.8f} "
        f"(HR {math.exp(b[0]):.8f}, profile 95% {ci[0]:.8f} to {ci[1]:.8f})"
    )

    print("== (a) Censoring and role sensitivities (post hoc, reported only, never in the verdict)")
    for name, kind in variants(rs).items():
        v_ivs, v_ctx, v_D, v_b, v_ci = fit_all(mw, sheets_by(rs, recs, kind))
        cens = Counter(v["stop"] for v in v_ivs if not v["event"])
        print(
            f"  {name}: cases {len(v_ivs)}, events {len(v_D)}, censored at an unknown coda {cens['unknown coda']}, "
            f"O {mw.observed(v_D)}, E_own {mw.e_own(v_D):.8f}, beta_on {v_b[0]:.8f} (HR {math.exp(v_b[0]):.8f}, "
            f"profile 95% {v_ci[0]:.8f} to {v_ci[1]:.8f}); frozen 'failed transfer' condition: "
            + failed_transfer(mw, v_b[0], v_ci[1], v_ivs, v_ctx, args.procs)
        )

    print("== (b) Listener own starts in (o, o + 1] per other-coda first click o (post hoc, reported only)")
    tally = Counter()
    for name in sorted(recs):
        for centre, _ in rs.listeners(recs[name], rs.PRIMARY):
            role = {c["line"]: rs.role(c, centre, near) for c in recs[name]}
            own = sorted(c["times"][0] for c in recs[name] if role[c["line"]] == "own")
            for c in recs[name]:
                r = role[c["line"]]
                if r == "own":
                    continue
                if r == "unknown":
                    r = "unknown, 0.05-0.10 ms band" if c["reliable"] else "unknown, unreliable or no IPI"
                o = c["times"][0]
                tally[r, "onsets"] += 1
                tally[r, "starts"] += bisect.bisect_right(own, o + 1) - bisect.bisect_right(own, o)
    for r in ("cue", "unknown, unreliable or no IPI", "unknown, 0.05-0.10 ms band"):
        n, s = tally[r, "onsets"], tally[r, "starts"]
        print(f"  {r}: onsets {n}, own starts {s}, per onset {s / n:.6f}")

    print("== (c) End cue z_end in the primary fit (post hoc)")
    # z_end moved to position 0 so that may_wearer_join.profile_ci, which profiles position 0, profiles it
    D_end = [dict(d, xs=[(x[1], x[0], *x[2:]) for x in d["xs"]], xe=(d["xe"][1], d["xe"][0], *d["xe"][2:])) for d in D]
    b_end = mw.fit(D_end, mw.FULL)
    assert abs(b_end[0] - b[1]) < 1e-8 and abs(b_end[1] - b[0]) < 1e-8
    lo, hi = mw.profile_ci(D_end, b_end)
    print(
        f"beta_end {b_end[0]:.8f}, exp(beta_end) {math.exp(b_end[0]):.8f}, "
        f"profile 95% {math.exp(lo):.8f} to {math.exp(hi):.8f}"
    )

    print("== (d) Approximate power (post hoc for HR 1.5)")
    print(
        "definition: power = Phi(ln HR / SE - 1.6449), SE = sqrt of the beta_on entry of the inverse ridge-penalised "
        "Hessian at the fitted beta (may_wearer_join.approx_power): a one-sided Wald test at alpha 0.05, not the "
        "power of the frozen rule"
    )
    se, pw = mw.approx_power(D, b)
    print(
        f"SE(beta_on) {se:.8f}; power at HR {mw.POWER_HR}: {pw:.8f}; at HR 1.5: {phi(math.log(1.5) / se - mw.Z95):.8f}"
    )

    print("== (e) Primary HR against T-737's 2018 holdout HR (post hoc, approximate)")
    se_here = math.log(ci[1] / ci[0]) / (2 * Z975)
    se_tag = math.log(HOLDOUT_HI / HOLDOUT_LO) / (2 * Z975)
    z = (math.log(HOLDOUT_HR) - b[0]) / math.hypot(se_here, se_tag)
    print(
        f"SEs from the 95% intervals as ln(hi / lo) / (2 * 1.96): here {se_here:.6f} (HR {math.exp(b[0]):.6f}, "
        f"{ci[0]:.6f} to {ci[1]:.6f}), holdout {se_tag:.6f} (HR {HOLDOUT_HR}, {HOLDOUT_LO} to {HOLDOUT_HI}); "
        f"difference in ln HR {math.log(HOLDOUT_HR) - b[0]:.6f}, z {z:.4f}, two-sided p {2 * (1 - phi(z)):.4f}"
    )


if __name__ == "__main__":
    main()
