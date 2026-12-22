"""Usage: python3 -I experiments/coda_end_posthoc.py DATA_DIR [--sims N] [--procs N]

Post hoc, after coda_end.py was scored; nothing here enters the reading. In how many simulated data sets of each world is
the end edge's z as small as the one observed? Imports that scorer unchanged (see it for DATA_DIR).
"""

import argparse
import multiprocessing
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import coda_end as ce

NAMES = (
    "locked to the start, HR 1.9 then 0.73",
    "locked to the end, HR 1.9 then 0.73",
    "the same, the end noticed 0.3 s late",
    "joining locked to the end, no holding back",
    "joining locked to the start, holding back 0.73 to the end",
)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data", type=Path)
    ap.add_argument("--sims", type=int, default=400)
    ap.add_argument("--procs", type=int, default=1)
    args = ap.parse_args()
    d = ce.Data(ce.load(args.data)[0])
    seen = ce.shuffle_test(d, ce.risk_rows(d))[0]["z"]
    g = ce.Grid(d)
    print(f"observed end edge z {seen:+.4f}; share of {args.sims} simulated data sets with a z that small or smaller")
    for k, name in enumerate(NAMES):
        spec = ce.WORLDS[name]
        ce._JOB.update(d=d, grid=g, spec=spec, go=g.rate * ce.multiplier(spec, g.lag, g.since, g.long_block))
        seeds = [10**6 * (k + 1) + s for s in range(args.sims)]
        with multiprocessing.get_context("fork").Pool(args.procs) as pool:
            z = np.array(pool.map(ce.one_world, seeds, chunksize=2))[:, 0, 0]
        low, middle = np.percentile(z, [5, 50])
        print(f"  {name}: {(z <= seen).mean():.4f}; 5th percentile of z {low:+.2f}, median {middle:+.2f}", flush=True)


if __name__ == "__main__":
    main()
