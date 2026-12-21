"""W02, March 31. Run the original replay first, then test measurement sensitivity."""
import argparse
import csv
from collections import Counter, defaultdict
from decimal import Decimal as D
from fractions import Fraction
from hashlib import sha256
from math import floor
from pathlib import Path
from statistics import mean, median
import sys

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from openpyxl import load_workbook
from scipy.io import loadmat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dive
import paired_descent as paired

TARGETS = (2472, 2552)
S81 = "88f7651e170b5d067a11f1508b5aa2054669d64722a937ded53b099998f5918d"
MANIFEST = "12b3e74147c3ee497712ee967bd9b88346ae4936aa61e3519be10cac7efb1429"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return dict(enumerate(csv.DictReader(f), 2))


def gaps(r):
    return tuple(D(str(r[f"ICI{k}"])) for k in range(1, 5))


def onset(r):
    return D(str(r["TsTo"]))


def compare_copies(root, calls):
    path = root / "S81A/Shane_Annotations.xlsx"
    check(sha256(path.read_bytes()).hexdigest() == S81, "Check S81A")
    book = load_workbook(path, read_only=True, data_only=True)
    values = iter(book["AllCodas"].values)
    fields = next(values)
    sheets = {i: dict(zip(fields, row)) for i, row in enumerate(values, 2)}
    book.close()
    other = root / "retagged/codas.csv"
    check(sha256(other.read_bytes()).hexdigest() == paired.HASHES["retag.csv"], "Check S19A")
    for label, source in (("S81A", sheets), ("S19A", read(other))):
        for i in TARGETS:
            c = calls[i]
            hits = [j for j, r in source.items() if r["REC"] == c["REC"]
                    and abs(onset(r)-onset(c)) <= D(".001")]
            if len(hits) != 1:
                print(i, label, "no unique copy", hits)
                continue
            r = source[hits[0]]
            print(i, label, hits[0], "same onset, count and gaps",
                  onset(c) == onset(r), int(c["nClicks"]) == int(r["nClicks"]), gaps(c) == gaps(r))


def other_view(i, calls, openings):
    """Find the second start before inspecting the target's inter-click intervals."""
    by_offset = defaultdict(list)
    for b in openings["090b"]:
        if b.row == i:
            continue
        for a in openings["090a"]:
            if max(abs(x-y) for x, y in zip(a.gaps, b.gaps)) < .002:
                by_offset[round(b.times[0]-a.times[0])].append((a.row, b.row))
    bins = sorted(by_offset.values(), key=len, reverse=True)
    if not bins or len(bins[0]) < 5 or (len(bins) > 1 and len(bins[0]) == len(bins[1])):
        return None
    multiplicity = Counter(j for pair in bins[0] for j in pair)
    t = onset(calls[i])
    neighbors = sorted((abs(onset(calls[b])-t), a, b) for a, b in bins[0]
                       if multiplicity[a] == multiplicity[b] == 1 and abs(onset(calls[b])-t) <= 120)
    if len(neighbors) < 3:
        return None
    offset = median(onset(calls[b])-onset(calls[a]) for _, a, b in neighbors[:3])
    # Include even starts too short to score when checking uniqueness.
    candidates = [j for j, r in calls.items() if r["REC"].startswith("sw090a")
                  and abs(onset(r)-(t-offset)) <= D(".100")]
    print(i, "local anchors", len(neighbors), [(a,b) for _,a,b in neighbors[:3]],
          "offset", offset, "candidates", candidates)
    if len(candidates) != 1 or int(calls[candidates[0]]["nClicks"]) < 5:
        return None
    j = candidates[0]
    diffs = [(a-b)*1000 for a,b in zip(gaps(calls[j]), gaps(calls[i]))]
    print(i, "a row", j, "start residual ms", (onset(calls[j])-t+offset)*1000,
          "span ms", sum(gaps(calls[j]))*1000, "gap deltas ms", *diffs)
    return sum(gaps(calls[j]))


def score(events, changes):
    # changes maps the S01 row to (speed, sound, away). Never change membership.
    dates = defaultdict(list)
    speed = sound = 0
    for i, r in events.items():
        v, f, y = changes.get(i, (r["descending"], r["fast"], r["away"]))
        speed += int(v == y)
        sound += int(f == y)
        dates[r["date"]].append(int(v == y) - int(f == y))
    equal = mean(Fraction(sum(xs), len(xs)) for xs in dates.values())
    return (f"{speed}:{sound}/{len(events)}, pp pooled {100*(speed-sound)/len(events):+.3f}, "
            f"dates {float(100*equal):+.3f}")


def pressure_grid(raw, calls, rows, events):
    raw[0] = raw[1]
    z = np.full_like(raw, np.nan)
    z[4:] = np.median(sliding_window_view(raw, 5), axis=1)
    grid = {k: {} for k in range(-10, 11)}
    for i in rows:
        c = calls[i]
        t, span = float(onset(c)), sum(map(float, gaps(c)))
        a, b = round(10*(t-6)), round(10*(t-1))
        fifth = floor(10*(t+span))
        speeds = {}
        for k, updates in grid.items():
            j = fifth+k
            check(a+k >= 4 and z[j] > 10 and j+12050 <= len(z), f"Lost coverage {i} at {k}")
            runs = sliding_window_view(z[j:j+12050], 50)[:12000]
            margin = np.min(np.max(runs, axis=1)) - 10
            speeds[k] = (z[b+k]-z[a+k])/5
            updates[i] = (int(speeds[k] >= .9), int(span < .5), int(margin > 0))
            if k == 0:
                check(updates[i] == tuple(events[i][f] for f in ("descending", "fast", "away")),
                      f"Baseline mismatch at {i}")
                print(i, "depth at click five, minimum peak minus 10 m", z[j], margin)
        print(i, "speed at -1,0,+1 sample", *(speeds[k] for k in (-1,0,1)),
              "range", min(speeds.values()), max(speeds.values()),
              "closest index shift", min(speeds, key=lambda k: abs(speeds[k]-.9)))
        need = 4.5-(z[b]-z[a])
        print(i, "depth endpoints m", z[a], z[b], "change to equality", need, "per endpoint", abs(need)/2)
        # Uniform errors within each five-sample window attain the median bound.
        for side in (-1, 1):
            e = (abs(need)/2 + side*1e-6)*np.sign(need)
            diff = np.median(raw[b-4:b+1]+e) - np.median(raw[a-4:a+1]-e)
            check(((diff/5 >= .9) != (speeds[0] >= .9)) == (side == 1), "Boundary replay")
        rounding(i, c)
    for k, updates in grid.items():
        changed = [i for i in rows if updates[i] != grid[0][i]]
        print(f"shift {k:+} samples", score(events, updates), "changed", changed)
    return z


def replace_span(c, span, depth, speed):
    """Hold the caller's first arrival fixed and re-index its fifth click."""
    fifth = floor(10*(float(onset(c))+float(span)))
    check(depth[fifth] > 10 and fifth+12050 <= len(depth), "Lost fifth-click eligibility")
    runs = sliding_window_view(depth[fifth:fifth+12050], 50)[:12000]
    return speed, int(span < D(".5")), int(np.min(np.max(runs, axis=1)) > 10)


def rounding(i, call):
    # Conditional on rounding to the last displayed place of each field.
    def half(x):
        return D(5).scaleb(x.as_tuple().exponent-1)
    t, g = onset(call), gaps(call)
    dt, ds = half(t), sum(map(half, g))
    phase = (t+sum(g))*1000 % 100
    print(i, "span ms", sum(g)*1000, "change to equality", 500-sum(g)*1000,
          "onset and span rounding ms", dt*1000, ds*1000,
          "speed and fifth grid margins ms", abs(t*1000 % 100-50), min(phase,100-phase))


def main(root):
    manifest = HERE / "dive-events.csv"
    check(sha256(manifest.read_bytes()).hexdigest() == MANIFEST, "Check W02 manifest")
    rows = list(read(manifest).values())
    for r in rows:
        for field in ("descending", "fast", "away"):
            r[field] = int(r[field])
    for tag, group in dive.grouped(rows, "tag").items():
        paired.checked(root, f"S06/sw{group[0]['date'][2:4]}_{tag[2:]}prh10.mat")
    path = paired.checked(root, "S01/sperm-whale-dialogues.csv")
    dive.reconstruct(rows, path, root / "S06")
    events = {int(r["dialogue_row"]): r for r in rows}
    calls = read(path)
    print("Original speed:sound", score(events, {}))
    selected = [i for i, r in events.items() if r["tag"] == "sw090b"]
    check(selected == [2398, 2472, 2552], "Unexpected deployment selection")
    mat = loadmat(root / "S06/sw15_090bprh10.mat", squeeze_me=True, variable_names=["p"])
    raw = np.asarray(mat["p"], dtype=float)[:10*(paired.STOP["090b"]-30)]
    depth = pressure_grid(raw, calls, selected, events)
    compare_copies(root, calls)
    openings, _ = paired.read_calls(root)
    changes = {}
    for i in TARGETS:
        span = other_view(i, calls, openings)
        if span is None:
            print(i, "no unique second view")
        else:
            changes[i] = replace_span(calls[i], span, depth, events[i]["descending"])
            print("Second view only", i, changes[i], score(events, {i: changes[i]}))
    if len(changes) == 2:
        print("Second views, same caller depth", score(events, changes))
    fixes = {}
    for i in TARGETS:
        v, f, y = (events[i][key] for key in ("descending", "fast", "away"))
        # Equality makes a fast call slow. For a slow call use 1 microsecond below equality.
        switched_span = D(".500000") if f else D(".499999")
        sound = replace_span(calls[i], switched_span, depth, v)
        check(sound == (v, 1-f, y), "Timing switch changed outcome or failed")
        speed = (1-v, f, y)
        print("Conditional flip", i, "speed", score(events, {i: speed}))
        print("Conditional flip", i, "sound", score(events, {i: sound}))
        fixes[i] = speed if v != y else sound
    print("Conditional both errors corrected", score(events, fixes))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="External directory with S01, S06, retagged and S81A")
    main(parser.parse_args().root)
