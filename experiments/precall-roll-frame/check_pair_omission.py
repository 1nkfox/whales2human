"""Post hoc refit omitting the 10 April 2015 pair, with nominal folds fixed."""

import argparse
from datetime import date
from pathlib import Path
from runpy import run_path

import numpy as np


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sensors", required=True, type=Path)
    parser.add_argument("--retag", required=True, type=Path)
    args = parser.parse_args()
    checker = run_path(str(Path(__file__).with_name("check.py")))
    samples = checker["read_inputs"](args.sensors, args.retag)
    folds = checker["components"](samples)
    omitted = (date(2015, 4, 10), 2916, 2917)
    retained = [sample for sample in samples if sample[:3] != omitted]
    if len(samples) - len(retained) != 1:
        raise SystemExit("The pinned 10 April pair must occur exactly once")
    for label, panel in (("nominal", samples), ("post hoc omit one pair", retained)):
        losses = np.stack([checker["losses"](panel, geometry, folds) for geometry in range(2)])
        gains = 1 - losses[:, 2] / losses[:, 1]
        date_count = len({sample[0] for sample in panel})
        print(f"{label}: {len(panel)} pairs, {date_count} dates, {len(folds)} nominal folds")
        print(f"Euler {gains[0]:+.9f}; axial {gains[1]:+.9f}; difference {gains[0]-gains[1]:+.9f}")


if __name__ == "__main__":
    main()
