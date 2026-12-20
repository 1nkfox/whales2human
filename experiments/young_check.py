"""Second T-238 calculation from the two CSVs and pressure files, no scorer imports."""
import csv
import sys
from collections import Counter
from decimal import Decimal as D
from math import degrees, dist, isclose
from pathlib import Path
from statistics import fmean, median

from scipy.io import loadmat

ENDS = {"114b": 23360, "119b": 31590, "061b": 26800, "078c": 36150,
        "078a": 35570, "085a": 34230, "090a": 36510, "133b": 16400}


def read(root, name):
    with (root / name).open(encoding="utf8", newline="") as f:
        return dict(enumerate(csv.DictReader(f), 2))


def gaps(row, n):
    return tuple(D(row[f"ICI{k}"]) for k in range(1, n+1))


def pairs(rows, labels, tag, strict):
    # Rebuild the marks and reconstruct prior eligibility by direct comparisons.
    clicks = {}
    for i, r in rows.items():
        clicks[i] = [D(r["TsTo"])]
        for gap in gaps(r, int(r["nClicks"])-1):
            clicks[i].append(clicks[i][-1] + gap)
    refs = [v for v in labels.values() if v["Tag"][2:] == tag]
    valid = {}
    for i, ts in clicks.items():
        if len(ts) < 3 or rows[i]["Whale"] == "1":
            continue
        t, mid, end = ts[:3]
        if min(mid-t, end-mid) < D(".015") or end-t > D("1.2"):
            continue
        matches = [v for v in refs if abs(D(v["TsTo"])-t) <= D(".0001")
                   and abs(D(v["ICI1"])-(mid-t)) <= D(".0001")
                   and abs(D(v["ICI2"])-(end-mid)) <= D(".0001")]
        if len(matches) != 1:
            continue
        v = matches[0]
        if v["Whale"] == "1" or int(v["IDN"]) or v["Focal"] == "1.0":
            continue
        if strict and not all(2 < float(v[f"IPI{k}"]) <= 5 for k in (1, 2, 3)):
            continue
        neighbors = [a for j, a in clicks.items() if j != i and a[0] <= end and a[-1] >= t-1]
        if any(abs(z-u) <= D(".002") for a in neighbors for z in a if z <= end for u in ts[:3]):
            continue
        if any(len(a) >= 3 and a[2] <= end and abs(a[0]-t) <= 1
               and max(abs((a[1]-a[0])-(mid-t)), abs((a[2]-a[1])-(end-mid))) <= D(".002")
               for a in neighbors):
            continue
        valid[i] = end
    available = D(2430 if tag == "133b" else 10) + D("193.5")
    for end, i in sorted((t, i) for i, t in valid.items()):
        if not available <= end <= ENDS[tag]-D("6.5"):
            continue
        past = [(u, j) for j, u in valid.items() if 0 < clicks[i][0]-u <= 30]
        if past:
            yield i, max(past)[1], end
            available = end + 6


def recalc(sensor, times, t, span, prior):
    rate = D(str(sensor["fs"]))
    def reading(u):
        indices = range(int((u-1)*rate) + 1, int(u*rate) + 1)
        depth = median(float(sensor["p"][j]) for j in indices)
        tilt = fmean(degrees(sensor["pitch"][j]) for j in indices)
        return max(depth, 0), tilt

    def state(u):
        d, angle = reading(u)
        before, old = reading(u-6)
        earlier = reading(u-12)[0]
        counts = [sum(u-12 < v <= u for v in group) for group in times]
        return (d/10, (d-before)/3, (before-earlier)/3, angle/15, (angle-old)/15,
                counts[0]/3, counts[1]/3)

    now = state(t)
    rank = sorted(range(12, 181, 6), key=lambda lag: dist(now, state(t-lag)))
    changes = [reading(t-lag+6)[0] - reading(t-lag)[0] for lag in rank[:5]]
    hold, actual = reading(t)[0], reading(t+6)[0]
    baseline = max(0, hold + median(changes))
    trend = max(0, 2*hold - reading(t-6)[0])
    offset = lambda s: median([-.5, 2.5*(prior-s), .5])
    cue = max(0, baseline + offset(span))
    return (1000*span, 1000*prior, hold, baseline, cue, trend,
            max(0, baseline + offset(.4)), actual, abs(actual-baseline) - abs(actual-cue))


def links(calls, tag, used):
    # Retrospective assignment audit only. A suffix can never pick a forecast.
    others = {r["REC"][2:6] for r in calls.values()
              if r["REC"][2:5] == tag[:3]} - {tag}
    for other in sorted(others):
        def get(key):
            return [(i, D(r["TsTo"]), gaps(r, 4)) for i, r in calls.items()
                    if r["REC"][2:6] == key and int(r["nClicks"]) >= 5]

        matches = [(round(u-t), i, j) for i, t, a in get(tag) for j, u, b in get(other)
                   if max(abs(x-y) for x, y in zip(a, b)) <= D(".001")]
        modes = Counter(x for x, i, j in matches).most_common(2)
        if not modes or modes[0][1] < 5 or len(modes) == 2 and modes[0][1] == modes[1][1]:
            print(tag, other, "no anchor", modes)
            continue
        same = [(i, j) for x, i, j in matches if x == modes[0][0] and i in used]
        print(tag, other, "mode and count", modes[0], "links", len(same),
              "opposite wearer", [(i, j) for i, j in same if calls[j]["Whale"] == "1"])


def main(root, result):
    calls = read(root, "dialogues.csv")
    labels = read(root, "labels.csv")
    printed = [line.split() for line in result.read_text(encoding="utf-8-sig").splitlines()
               if line.startswith("case ") and not line.startswith("case tag ")]
    tags = ["133b", "133b-strict"] if any(r[1] == "133b" for r in printed) else list(ENDS)[:-1]
    expected = {}
    for name in tags:
        tag = name[:4]
        rows = {i: v for i, v in calls.items() if v["REC"][2:6] == tag}
        times = [[D(v["TsTo"]) for v in rows.values() if (v["Whale"] == "1") == own]
                 for own in (True, False)]
        path, = (root / "S06").glob(f"sw??_{tag}prh*.mat")
        sensor = loadmat(path, variable_names=["p", "pitch", "fs"], squeeze_me=True)
        used, gains = set(), []
        for i, j, t in pairs(rows, labels, tag, name != tag):
            used.update((i, j))
            values = recalc(sensor, times, t, float(sum(gaps(rows[i], 2))), float(sum(gaps(rows[j], 2))))
            expected[name, i] = (j, t // 300, *values)
            gains.append(values[-1])
        print(name, len(gains), f"verified saving {fmean(gains):+.6f}", len(used), "distinct marks")
        if tag in ("078c", "133b") and name == tag:
            links(calls, tag, used)
    for r in printed:
        values = expected.pop((r[1], int(r[2])))
        if not all(isclose(float(x), float(y), rel_tol=0, abs_tol=1e-8)
                   for x, y in zip(values, r[3:14], strict=True)):
            raise ValueError(f"Mismatch for {r[1:3]}")
    if expected:
        raise ValueError(f"Missing {len(expected)} cases")
    print("Checked cases:", len(printed))


if __name__ == "__main__":
    main(*map(Path, sys.argv[1:]))
