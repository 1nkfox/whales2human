"""Usage: python3 -I experiments/catch_up_posthoc.py DATA_DIR

Post hoc, after T-929 was scored and after T-949 found no forecast gain within activity clusters: T-929's frozen
band model fitted on all dates with same-cluster risk sets (each start compared only with silences of the same
tag and 30 s activity cluster, T-465's local comparison), beside the frozen tag risk sets. Same inputs as
catch_up.py. Nothing is written.
"""

import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import catch_up as cu                                    # noqa: E402


def main():
    data = Path(sys.argv[1])
    m, oc = cu.load(data)
    groups, own, clip_of = cu.cohorts(m, oc, data)
    ivs = groups["S19A"][2] + groups["S04"][2]
    tags = cu.tags_from(oc, {**groups["S19A"][4], **groups["S04"][4]}, own)
    for label, rs in (("tag risk sets (frozen)", oc.risk_sets(ivs)),
                      ("same-cluster risk sets (post hoc)", oc.risk_sets(ivs, local=True))):
        C = cu.comp(oc, cu.design(ivs, rs, tags))
        beta, hr, ci = cu.date_jackknife(oc, C)
        c, c8, O, E = cu.catch_up(C, beta)
        print(f"== {label}")
        for k in cu.BANDS:
            print(f"   {cu.NAMES[k]}: O {O[k]}, E* {E[k]:.6f}, HR {math.exp(beta[k]):.6f} "
                  f"(date jackknife {hr[k][0]:.6f} to {hr[k][1]:.6f})")
        print(f"   C {c:.6f}" + ("" if ci is None else f" (date jackknife {ci[0]:.6f} to {ci[1]:.6f})")
              + f"; C_8 {c8:.6f}")


if __name__ == "__main__":
    main()
