"""Replay the label-only 200 ms comparison directly from the two CSVs and May sheets."""

import argparse
import json
from pathlib import Path
import sys
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from clock import CONDITIONS, contrasts, fit, groups, predict, table


def scores(root, forward=False):
    old, may = [
        table(root, k, labels_only=True, forward=forward) for k in ("s19", "may")
    ]
    folds = groups(old["day"])
    y = old["y"]
    result = {}
    for name in ("20", "shift"):
        i = CONDITIONS.index(name)
        a, b = old["c"][:, i, :], may["c"][:, i, :]
        x, z = np.c_[old["h"], a], np.c_[may["h"], b]
        # H, H+G and H+G+E. For each column fit on the older records only.
        cv, transfer = [], []
        for stop in (-2, -1, None):
            train = x[:, :stop]
            cv.append(predict(train, y, folds))
            transfer.append(z[:, :stop] @ fit(train, y))
        result[name] = dict(
            common=contrasts(y, old["day"], cv, a),
            may=contrasts(may["y"], may["day"], transfer, b),
        )
    return result


def show(data):
    print("cue panel ticks starts    H->H+G (Brier log)    H+G->H+G+E (Brier log)")
    for cue, v in data.items():
        for label, group in (("older", v["common"]), ("May", v["may"])):
            first = group["ready_vs_history"]

            def line(day, a, b):
                print(
                    cue,
                    day,
                    b["n"],
                    b["events"],
                    *(f"{z[k]:+.9f}" for z in (a, b) for k in ("brier", "nats")),
                )

            line(label, first, group)
            if label == "May":
                for day, x in group["by_date"].items():
                    line(day, first["by_date"][day], x)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("data", type=Path)
    cli.add_argument(
        "--forward-only",
        action="store_true",
        help="Post-review alternative for the due flag",
    )
    opt = cli.parse_args()
    if not __debug__:
        raise RuntimeError("Enable assertions")
    result = scores(opt.data.resolve(), opt.forward_only)
    show(result)
    assert (result["20"]["common"]["n"], result["20"]["may"]["n"]) == (26211, 4756)
    # Only read the regression values after all estimates are computed.
    expected = json.loads(Path(__file__).with_name("expected.json").read_text())
    prefix = "forward-only" if opt.forward_only else "clock/20/may/by_date"
    for day, s in result["20"]["may"]["by_date"].items():
        for key in ("n", "events", "brier", "nats"):
            assert abs(s[key] - expected[f"{prefix}/{day}/{key}"]) < 1e-7
    print(
        "PASS — 30,967 ticks.",
        "Forward-only sensitivity." if opt.forward_only else "Original symmetric rule.",
    )
