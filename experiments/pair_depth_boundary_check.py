"""Independent arithmetic check of pair_depth_boundary.py output."""
import csv
import hashlib
import math
from decimal import Decimal
from pathlib import Path

import numpy as np
from scipy.io import loadmat


def read_csv(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main(root):
    root = Path(root)
    expected = {
        "S01/sperm-whale-dialogues.csv": "1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2",
        "S06/sw14_119aprh10.mat": "1b7cfcc18195c63bcd6e800f76269859ed84606be88e7f3a7a2a66c3b5648f48",
        "S06/sw14_119bprh10.mat": "782295a97a144402a26f8b107704b21247c3b68ade1e96912a7e33f5c5942c4e",
        "S06/sw15_078aprh10.mat": "d5ddb1935a153bfd8e9d95d2ba59e22f3a9465989e3c7f15a3b68f5ace7a011c",
        "S06/sw15_078cprh10.mat": "88f7fb43f9a8c70a68f669f66cdd297755e5afd86631bfeb2da7005da54e9704",
        "S06/sw15_090aprh10.mat": "3ea8e4faaeaba078b3497b354ee3f0212bd42bd3a08940d435ce816a0d1ec371",
        "S06/sw15_090bprh10.mat": "277e832d6a0729ed0b7a0fae3a1127c0dbfc4d0a2aebe724612671b1613c7ff8",
    }
    for rel, digest in expected.items():
        assert hashlib.sha256((root / rel).read_bytes()).hexdigest() == digest, rel
    source = {}
    with (root / "S01/sperm-whale-dialogues.csv").open(encoding="utf-8-sig", newline="") as f:
        for lineno, row in enumerate(csv.DictReader(f), 2):
            source[lineno] = row
    tags = {p.name[5:9]: loadmat(p, squeeze_me=True, variable_names=["p"])["p"]
            for p in (root / "S06").glob("*.mat")}
    out = root / "pair-depth-boundary"
    pairs = read_csv(out / "pairs.csv")
    bracket = read_csv(out / "bracketing.csv")
    assert len(pairs) == 127 and len(bracket) == 3175
    floor_flips, grid_flips = [], []
    for pair in pairs:
        a, b = source[int(pair["a_row"])], source[int(pair["b_row"])]
        expected_tags = (a["REC"][2:6], b["REC"][2:6])
        assert expected_tags == (pair["a_tag"], pair["b_tag"])
        idxs = []
        for row in (a, b):
            ticks = round(Decimal(row["TsTo"]) * 10_000_000)
            idxs.append(ticks // 1_000_000 + 20)
        raw = []
        for tag, idx in zip(expected_tags, idxs):
            p = tags[tag]
            raw.append((float(np.median(p[idx-9:idx+1])),
                        float(np.median(p[idx+41:idx+51]))))
        a0, a1 = raw[0]
        b0, b1 = raw[1]
        gu = abs(a0-b0) - abs(a1-b1)
        z = tuple(max(0, v) for v in (a0,b0,a1,b1))
        gc = abs(z[0]-z[1]) - abs(z[2]-z[3])
        ca = 0.5*((abs(z[0]-z[1])-abs(z[2]-z[1]))+
                  (abs(z[0]-z[3])-abs(z[2]-z[3])))
        cb = 0.5*((abs(z[0]-z[1])-abs(z[0]-z[3]))+
                  (abs(z[2]-z[1])-abs(z[2]-z[3])))
        assert abs(gu-float(pair["unclipped_gap_change"])) < 1e-12
        assert abs(gc-float(pair["clipped_gap_change"])) < 1e-12
        assert abs(ca-float(pair["clipped_a_contribution"])) < 1e-12
        assert abs(cb-float(pair["clipped_b_contribution"])) < 1e-12
        assert abs(float(pair["unclipped_a_contribution"]) +
                   float(pair["unclipped_b_contribution"]) - gu) < 1e-10
        assert abs(float(pair["clipped_a_contribution"]) +
                   float(pair["clipped_b_contribution"]) - gc) < 1e-10
        if (gu > 1e-12) - (gu < -1e-12) != (gc > 1e-12) - (gc < -1e-12):
            floor_flips.append((pair["date"], pair["a_row"], pair["b_row"], gu, gc, raw))
        keys = (pair["a_row"], pair["b_row"])
        values = [r for r in bracket if (r["a_row"], r["b_row"]) == keys]
        assert len(values) == 25
        for r in values:
            da, db = int(r["a_offset_samples"]), int(r["b_offset_samples"])
            a0 = max(0, float(np.median(tags[expected_tags[0]][idxs[0]+da-9:idxs[0]+da+1])))
            a1 = max(0, float(np.median(tags[expected_tags[0]][idxs[0]+da+41:idxs[0]+da+51])))
            b0 = max(0, float(np.median(tags[expected_tags[1]][idxs[1]+db-9:idxs[1]+db+1])))
            b1 = max(0, float(np.median(tags[expected_tags[1]][idxs[1]+db+41:idxs[1]+db+51])))
            replay_gap = abs(a0-b0)-abs(a1-b1)
            assert abs(replay_gap-float(r["gap_change"])) < 1e-12
        signs = {((float(r["gap_change"]) > 1e-12) - (float(r["gap_change"]) < -1e-12)) for r in values}
        for r in values:
            assert abs(float(r["a_contribution"]) + float(r["b_contribution"]) -
                       float(r["gap_change"])) < 1e-10
        if len(signs) > 1:
            grid_flips.append((pair["date"], *keys, min(float(r["gap_change"]) for r in values),
                               max(float(r["gap_change"]) for r in values)))
    print("independent primary check: 127/127 gap changes matched to <1e-12 m")
    print("floor sign flips:", floor_flips)
    print("bracket sign changes:", len(grid_flips), "first five:", grid_flips[:5])
    pivotal = next(r for r in pairs if (r["a_row"], r["b_row"]) == ("2151", "2436"))
    print("surface-floor counterexample:", pivotal["date"], pivotal["a_tag"], pivotal["b_tag"],
          "raw depths", pivotal["unclipped_a0"], pivotal["unclipped_b0"],
          "to", pivotal["unclipped_a1"], pivotal["unclipped_b1"],
          "gap change raw/floored", pivotal["unclipped_gap_change"], pivotal["clipped_gap_change"])


if __name__ == "__main__":
    import sys
    main(sys.argv[1])
