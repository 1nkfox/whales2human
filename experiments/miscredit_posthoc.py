"""Usage: python3 -I experiments/miscredit_posthoc.py DATA_DIR [--procs N]

Additions to T-1232 after the plan was frozen. (1) Where the frozen readings mislead, as @DenisSergeevitch asked in
review: wrong labels with strange pulse intervals, and wrong labels together with holding back. (2) What the hazard
ratios of the real recordings mean if nobody responds and all labels are right: the reference that earlier pages took to
be 1. DATA_DIR is the one of miscredit.py. Nothing is written.
"""

import argparse
import multiprocessing
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import miscredit as mc

BOTH = ((0.1, 0.7), (0.1, 0.8), (0.05, 0.7))  # share of wrong labels; part of the starts within 2 s still made
_JOB = {}


def one(job):
    name, share, kept, joins, number = job
    rng = np.random.default_rng((mc.SEED, 7, number, *(round(1000 * x) for x in (share, kept, joins)), *name.encode()))
    return mc.measure(mc.world(_JOB[name], rng, share=share, kept=kept, joins=joins)[0])


def rates(made, name, some):
    got = [mc.reading(mc.verdict(made, name, x)) for x in some]
    return "; ".join(f"{got.count(words) / len(got):.2f}" for words in mc.READINGS.values())


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data", type=Path)
    ap.add_argument("--procs", type=int, default=1)
    args = ap.parse_args()
    cohorts = mc.load(args.data)
    made = mc.worlds(cohorts, args.procs)
    _JOB.update(cohorts)
    print(f"== How often each frozen reading comes out: {'; '.join(mc.READINGS.values())}")
    for name in cohorts:
        for kind in ("mistakes", *mc.NOISY):
            for share in (0.1, 0.2):
                for j in mc.JOINS[1:3]:
                    words = "as many look far as of the wearer's own" if kind == "mistakes" else kind
                    some = made[name, kind, share, j][: mc.WORLDS // 2]
                    print(
                        f"  {name}, {100 * share:.0f}% wrong labels, {words}, {100 * j:.0f}% joins: {rates(made, name, some)}"
                    )
        for share, kept in BOTH:
            for j in mc.JOINS[1:3]:
                with multiprocessing.get_context("fork").Pool(args.procs) as pool:
                    some = np.array(
                        pool.map(one, [(name, share, kept, j, i) for i in range(mc.WORLDS // 2)], chunksize=10)
                    )
                print(
                    f"  {name}, {100 * share:.0f}% wrong labels and {100 * kept:.0f}% of the starts made, {100 * j:.0f}% joins: {rates(made, name, some)}"
                )
    print(
        "== If nobody responds and all labels are right: median (5-95%), and how often the ratio is as low as the real one"
    )
    for name, tags in cohorts.items():
        seen = mc.measure(tags)
        pool = np.concatenate([made[name, "mistakes", 0, j] for j in mc.JOINS])
        off = np.abs(pool[:, mc.JOINING] - seen[mc.JOINING])
        some = pool[np.argsort(off)[: mc.WORLDS]]
        for column, words in ((mc.ALL, "after any coda"), (mc.CLOSE, "after near codas"), (mc.FAR, "after far codas")):
            low, mid, high = np.exp(np.percentile(some[:, column], (5, 50, 95)))
            print(
                f"  {name} {words}: {mid:.2f} ({low:.2f}-{high:.2f}); real {np.exp(seen[column]):.2f}, reached in {(1 + (some[:, column] <= seen[column]).sum()) / (1 + len(some)):.4f}"
            )


if __name__ == "__main__":
    main()
