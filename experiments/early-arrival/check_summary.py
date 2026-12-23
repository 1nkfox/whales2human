"""Recompute the main contrasts from public aggregates, without audio or third-party packages."""

from pathlib import Path
from itertools import product
from math import prod, isclose
import csv
import json

HERE = Path(__file__).resolve().parent / "results"


def rows(root, name):
    with (root / name).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def total(data, key):
    return sum(float(r[key]) for r in data)


def compare(got, want):
    if not isclose(got, want, rel_tol=0, abs_tol=1e-7):
        raise ValueError((got, want))


def bounds(clips):
    # The denominators can change when inserting a wearer start.
    low, high = [total(clips, k) for k in ("lower_sum", "upper_sum")]
    n, m = [total(clips, k) for k in ("min_n", "max_n")]
    assert 0 < n <= m and low <= high
    return low / (n if low < 0 else m), high / (m if high < 0 else n)


def check(root=HERE):
    if not __debug__:
        raise ValueError("Enable assertions")
    days = rows(root, "dates.csv")
    assert len(set(r["date"] for r in days)) == len(days) == 15
    for panel, sets, count, early in [("S19A", 860, 229, 167), ("S04", 248, 53, 39)]:
        group = [r for r in days if r["source"] == panel]
        assert (total(group, "sets"), total(group, "joins"), total(group, "early")) == (
            sets,
            count,
            early,
        )
        excess = count - total(group, "expected")
        residual = early - total(group, "cap_early")
        assert residual > excess / 2 > 0
        print(f"{panel}  {early}/{count} early   ratio {residual / excess:.4%}")
    data = rows(root, "influence.csv")
    assert len(set(r["record"] for r in data)) == len(data) == 17
    assert prod(int(r["local_checks"]) for r in data) == 7**16
    assert sum(int(r["local_checks"]) for r in data) == 2885
    fragile = []
    for date in ("2018-05-20", "2018-05-23"):
        clips = [r for r in data if r["date"] == date]
        all_n = total(clips, "n")
        all_gain = total(clips, "sum_gain")
        (day,) = [r for r in days if r["date"] == date]
        assert all_n == int(day["ticks"]) and total(clips, "starts") == int(
            day["starts"]
        )
        compare(all_gain / all_n, float(day["brier_gain"]))
        lo, hi = bounds(clips)
        assert lo > 0 if date.endswith("20") else hi < 0
        cap = total(clips, "max_exposed_error") / total(clips, "min_n")
        print(
            f"{date}  gain {all_gain / all_n:+.7f}   outer [{lo:+.7f}, {hi:+.7f}]   E cap {cap:.7f}"
        )
        if date.endswith("23"):
            assert cap < 0.005
        for r in clips:
            compare(float(r["sum_gain"]), float(r["n"]) * float(r["gain"]))
            left = [s for s in clips if s["record"] != r["record"]]
            gain = total(left, "sum_gain") / total(left, "n")
            compare(gain, float(r["without"]))
            a, b = bounds(left)
            compare(a, float(r["continuous_lower"]))
            compare(b, float(r["continuous_upper"]))
            assert gain * all_gain > 0
            if a <= 0 <= b:
                fragile.append(r["record"])
    assert fragile == ["sw143a_Coda_7"]
    (clip,) = [r for r in data if r["record"] == fragile[0]]
    readings = rows(root, "readings.csv")
    assert len(readings) == 27 and {r["roles"] for r in readings} == {
        "".join(v) for v in product("-AB", repeat=3)
    }
    # Clip 7 has no extra candidate, so its error sum is fixed in all 27 readings.
    assert int(clip["local_checks"]) == 1
    changes, adverse = [], []
    for r in readings:
        linear, quad = float(r["linear_sum"]), float(r["quadratic_sum"])
        net = linear - quad
        assert net < 0 < quad
        if linear < 0:
            adverse.append(r["roles"])
        if net > float(clip["sum_gain"]):
            changes.append(r["roles"])
            without = (net - float(clip["sum_gain"])) / (
                int(r["ticks"]) - int(clip["n"])
            )
            print(
                f"{r['roles']}  gain {net / int(r['ticks']):+.7f}   without clip 7 {without:+.7f}"
            )
    assert changes == ["AB-"] and sorted(adverse) == ["-BA", "B-A", "BAA"]
    v = json.loads((root / "certificate.json").read_text())
    w = v["construction"]
    for i, key in enumerate(("original", "refit")):
        c = v[key]
        remaining = c["margin_floor"] - c["loss_ceiling"]
        assert (
            c["scale"] == w["scale"] == 10**12
            and c["window_budget"] == 4
            and w["trains"] == 5
        )
        assert c["excess_floor"] > 0 and w["excess_floors"][i] > 0 and w["inside_file"]
        assert (
            remaining == c["margin_remaining_floor"]
            and remaining > 0 > w["margin_ceilings"][i]
        )
    print("PASS 15 dates, 17 recordings, 27 role assignments, 4/5 margin signs")


if __name__ == "__main__":
    check()
