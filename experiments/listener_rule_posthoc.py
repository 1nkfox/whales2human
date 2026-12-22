"""Usage: python3 -I experiments/listener_rule_posthoc.py DATA_DIR

Post hoc, written after listener_rule.py was scored; nothing here enters the plan's readings. Imports that scorer
unchanged (see it for DATA_DIR). Prints, for both cues:

(a) row B with each activity cluster as its own stratum, to separate the comparison within a bout, which rows D and the
    remote recordings use, from the listener rule's caller errors;
(b) the D listeners whose own codas are mostly not the wearer's, the closest match to untagged whales, and how they
    differ from the wearer in the same recordings;
(c) approximate z-tests of the remote hazard ratios (#1056, #1068) against the tag rows, with standard errors read off
    the 95% intervals.
"""

import argparse
import math
import statistics
import sys
from fractions import Fraction as F
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import listener_rule as lr

# HR and 95% interval on the remote recordings: #1056 at 7001fcca (encounter jackknife), #1068 at c80259ce (profile)
REMOTE = {"shortage": (0.437, 0.230, 0.832), "joining": (1.114, 0.686, 1.764)}


def within_bouts(oc, rs, codas, tdate):
    """Row B, one stratum per activity cluster that holds a wearer coda, with the tag's own centre."""
    out = []
    for tag, group in sorted(codas.items()):
        known = [c["ipi"] for c in group if c["wearer"] and c["reliable"]]
        if len(known) < lr.RULE[1]:
            continue
        role = lr.by_label(rs, statistics.median(known))
        coda = {c["row"]["line"]: c for c in group}
        for k, (_, _, members) in enumerate(oc.clusters([c["row"] for c in group])):
            unit = [coda[r["line"]] for r in members]
            if any(c["wearer"] for c in unit):
                out.append(lr.stratum(f"{tag}/{k}", tdate[tag], unit, role))
    return out


def log_se(hr, lo, hi):
    return math.log(hr), (math.log(hi) - math.log(lo)) / (2 * 1.96)


def z_test(a, b):
    (x, sx), (y, sy) = log_se(*a), log_se(*b)
    z = (x - y) / math.hypot(sx, sy)
    return z, math.erfc(abs(z) / math.sqrt(2))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("data", type=Path)
    data = ap.parse_args().data
    oc, wj, rs = lr.modules(data)
    rows, codas = lr.load(data, oc, rs)
    ok, flagged, flagged_j = lr.anchors(oc, wj, data, rows)
    if not ok:
        raise SystemExit("anchors differ")
    tdate = oc.tag_dates(rows)
    listeners = lr.strata(oc, rs, codas, tdate)
    listeners["B within bouts"] = within_bouts(oc, rs, codas, tdate)
    listeners["D-other"] = [s for s in listeners["D-all"] if lr.share(s) < F(1, 2)]
    shown = ("B", "B within bouts", "B on D's clusters", "D-wearer", "D-other", "D-all")
    prep = {k: lr.prepared(oc, wj, listeners[k], flagged, flagged_j) for k in shown}
    sizes = [len(m) for group in codas.values() for _, _, m in oc.clusters([c["row"] for c in group])]
    print(f"activity clusters: {len(sizes)}, median {statistics.median(sizes)} codas, maximum {max(sizes)}")
    dates = {k: len({date for date, _, _ in p["D"]}) for k, p in prep.items()}
    print("recording dates with events: " + ", ".join(f"{k} {n}" for k, n in dates.items()))
    print("== Post hoc rows (counts)")
    for name in ("B within bouts", "D-other"):
        lr.describe(oc, name, listeners[name], prep[name])
    fits = {"shortage": {}, "joining": {}}
    for name, p in prep.items():
        beta, lo, hi = oc.jack_w(oc.compress(p["D"]))
        fits["shortage"][name] = (math.exp(beta), lo, hi), oc.observed(p["D"]), oc.e_own(p["D"])
        beta = wj.fit(p["J"], wj.FULL)[0]
        hr = lr.limits(beta, wj.jackknife(p["J"])[0])
        fits["joining"][name] = hr, wj.observed(p["J"]), wj.e_own(p["J"])
    for cue, out in fits.items():
        remote = REMOTE[cue]
        print(f"== {cue}: remote recordings HR {remote[0]} ({remote[1]} to {remote[2]})")
        for name, (hr, O, E) in out.items():
            z, p = z_test(remote, hr)
            print(
                f"  {name}: O {O}, E_own {E:.6f}, HR {hr[0]:.6f} (date jackknife {hr[1]:.6f} to {hr[2]:.6f}); "
                f"remote against it z {z:.3f}, two-sided p {p:.3f}"
            )
    print("== Within the tags: listeners that are mostly not the wearer (D-other) against the wearer")
    print("   (approximate: both come from the same recordings)")
    for cue, out in fits.items():
        for name in ("B", "B on D's clusters", "D-wearer"):
            z, p = z_test(out["D-other"][0], out[name][0])
            ratio = out["D-other"][0][0] / out[name][0][0]
            print(f"  {cue}, against {name}: HR ratio {ratio:.3f}, z {z:.3f}, two-sided p {p:.3f}")


if __name__ == "__main__":
    main()
