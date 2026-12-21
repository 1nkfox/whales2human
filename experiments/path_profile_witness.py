"""T-834. Check long development gaps on C and B1-B3. Keep target times out of alignment."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from path_profile import DEV, MS, bp, buoy, tags


def offsets(peaks, history, later, span):
    """Find B's four reference pulses and original return, omitting the disputed peak."""
    result = []
    for center in buoy.window(peaks, history[-1], span*MS):
        shift = center-history[-1]
        if all(len(buoy.window(peaks, t+shift, 4*MS)) == 1 for t in [*history, later]):
            result.append(shift)
    return result


def audit(root, log):
    hashes = tags.manifest("bottom-pressure.sha256")
    trials = [json.loads(s[6:]) for s in log.read_text(encoding="utf-8-sig").splitlines()
              if s.startswith("trial ")]
    if {r["file"] for r in trials} != set(DEV):
        raise ValueError("Need --details from dev")
    for name, start in DEV.items():
        rows = [r for r in trials if r["file"] == name and r["status"] == "ok"
                and 5*r["gap"] >= 8*r["m"]]
        for first, labels in ((1, ["A2", "A3", "C"]), (4, ["B1", "B2", "B3"])):
            channels = bp.peaks(root/name, hashes[name], start, first=first)
            aligned = []
            for j, (label, channel) in enumerate(zip(labels, channels, strict=True)):
                span = {"A2": 221, "A3": 200, "C": 1500}.get(label, 3500)
                peaks = [p.t for p in channel]
                for r in rows:
                    times = r["ticks"][0][4:]
                    later = r["follow"][0]
                    assert times[0]-span*MS-4*MS >= start*bp.RATE+1100*MS
                    assert later+span*MS+4*MS < 600*bp.RATE-100*MS
                    shifts = offsets(peaks, times, later, span)
                    print(name, r["t"], label, "offsets", shifts)
                    if len(shifts) == 1:
                        aligned.append((j, r, shifts[0]))
            if not aligned:
                continue
            weak = bp.peaks(root/name, hashes[name], start, audit=True, first=first)
            for j, r, shift in aligned:
                if r["alternative"] == r["gap"]:
                    continue
                target = r["t"] + r["alternative"] + shift
                peaks = [p.t for p in weak[j]]
                hits = [buoy.window(peaks, target+d*MS, 4*MS) for d in (0, -40, -20, 20, 40)]
                print("probe", name, r["t"], labels[j], target, hits,
                      "passes", len(hits[0]) == 1 and not any(hits[1:]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("log", type=Path)
    args = parser.parse_args()
    audit(args.root, args.log)
