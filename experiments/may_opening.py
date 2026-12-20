"""Audit the May T02 opening forecasts against the mono recordings."""

import argparse
import sys
from collections import Counter, defaultdict
from itertools import combinations, pairwise
from pathlib import Path
from statistics import mean

import numpy as np
import soundfile as sf
import xlrd
from scipy import ndimage, signal

# Reuse #5's selection and scoring, including its chronological tie breaks.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import next_gap as parent

FS = 60_000
FILTER = signal.butter(4, [3000, 20000], fs=FS, btype="bandpass", output="sos")
AUDIO = Path(__file__).with_name("early-audio.sha256")
parent.FILES.update({path: sha for sha, path in map(str.split, AUDIO.read_text().splitlines())})


def pulse(audio, t, width=2):
    """#108's local search. Return zero-based sample number and pulse shape."""
    k = round(t * FS)
    if k < 1800 or k + 1800 > len(audio):
        return None, None
    wave = signal.sosfiltfilt(FILTER, audio[k-1800:k+1800])
    power = ndimage.uniform_filter1d(wave**2, 15)
    left = 1800 - 60 * width
    p = left + np.argmax(power[left:1801 + 60 * width])
    if power[p] <= 0 or power[p] < 16 * np.median(power):
        return None, None
    return int(k + p - 1800), wave[p-42:p+42]


def match(a, b):
    """Absolute normalized correlation of 1 ms with up to 0.2 ms lag."""
    ref = a[12:-12]
    windows = np.lib.stride_tricks.sliding_window_view(b, 60)
    scale = np.linalg.norm(ref) * np.linalg.norm(windows, axis=1)
    return np.max(abs(windows @ ref) / np.maximum(scale, 1e-18))


def check_pair(rec, a, b, audio, fields):
    print("overlap", rec, a.row, b.row, "IPI ms", fields[a.row][3], fields[b.row][3])
    for width in (1, 2, 5):
        def locate(call, shift):
            return [pulse(audio, t + shift/1000, width)[0] for t in call.clicks]

        first = locate(a, 0)
        second = locate(b, 0)

        def common(other):
            return sum(x is not None and x == y for x, y in zip(first[-3:], other[-3:]))

        controls = [common(locate(b, s)) for s in range(-100, 101, 10) if s]
        print("width_ms", width, first, second, "same", common(second),
              "decoys", dict(Counter(controls)))

    for t, u in zip(a.clicks[-3:], b.clicks[-3:]):
        i, j = sorted([round(t*FS), round(u*FS)])
        mid = (i+j)//2
        def strongest(start, end):
            return int(start + np.argmax(abs(audio[start:end])))
        x, y = [strongest(k-60, k+61) for k in (i, j)]
        left = strongest(i-60, min(i+61, mid+1))
        right = strongest(max(j-60, mid+1), j+61)
        amps = abs(audio[[left, right]])
        print("raw", i, j, "±1ms", x, y, "split", left, right,
              "ratio", f"{min(amps)/max(amps):.4f}")


def read(root, rec, audio, inventory):
    sheet = xlrd.open_workbook(str(parent.checked(root, f"S04/{rec}.xls"))).sheet_by_index(0)
    fields = {i+1: sheet.row_values(i) for i in range(1, sheet.nrows)}
    calls = {}
    samples = defaultdict(list)
    bad = defaultdict(set)
    for row, data in fields.items():
        ts = [t for t in data[4:] if t != ""]
        calls[row] = parent.Call(row, data[1] == 1, ts)
        if len(ts) != data[0] or not all(x < y for x, y in pairwise(ts)):
            bad[row].add("size/order")
        for t in ts:
            k = round(t * FS)
            if not 0 <= k < len(audio):
                bad[row].add("range")
            samples[k].append(row)
    for rows in samples.values():
        if len(rows) > 1:
            for row in rows:
                bad[row].add("sample")
    inventory.update(rows=len(calls), marks=sum(map(len, samples.values())), bad_rows=len(bad))
    overlap = set()
    for a, b in combinations((c for c in calls.values() if c.wearer), 2):
        if max(a.start, b.start) < min(a.clicks[-1], b.clicks[-1]):
            overlap.update([a.row, b.row])
            check_pair(rec, a, b, audio, fields)
    inventory["overlap_rows"] += len(overlap)
    return calls, fields, bad, overlap


def remeasure(case, peaks):
    old, last, other, cue, target = [
        (peaks[r, 2][0] - peaks[r, 1][0]) / 60 for r in case.rows]
    return parent.Forecast(case.day, case.record, case.rows, last, (old+last)/2,
                           (old+last+other)/3, cue, case.lag, target,
                           case.bounded, case.isolated)


def audit(root, rec, counts, inventory, diagnostics, groups, details):
    day = "20180523" if rec.startswith("sw143") else "20180520"
    audio, fs = sf.read(parent.checked(root, f"S04/{rec}.flac"))
    if fs != FS or audio.ndim != 1:
        raise ValueError(f"Expected 60 kHz mono for {rec}")
    calls, fields, bad, overlap = read(root, rec, audio, inventory)
    if not {d[1] for d in fields.values()} <= {0, 1}:
        inventory["blank_rows"] += len(calls)
        return
    if rec == "sw140b_Coda_27":
        inventory["disputed_rows"] += len(calls)
        return
    cases = list(parent.predict(day, rec, list(calls.values()), counts[day], details, set()))
    if not cases:
        return

    marks = {(r, i): t for r, c in calls.items() for i, t in enumerate(c.clicks, 1)}
    peaks = {key: pulse(audio, t) for key, t in marks.items()}
    multiplicity = Counter(k for k, _ in peaks.values() if k is not None)
    used = {r for case in cases for r in case.rows}
    for r in sorted(used):
        for i in (1, 2):
            k, _ = peaks[r, i]
            if k is None:
                bad[r].add(f"weak{i}")
            elif multiplicity[k] > 1:
                bad[r].add(f"shared{i}")
            diagnostics[day]["openings_marks"] += 1
            diagnostics[day]["located"] += int(k is not None)
            diagnostics[day]["shared"] += int(k is not None and multiplicity[k] > 1)
            for ms in (-50, 50):
                t = marks[r, i] + ms/1000
                diagnostics[day][ms] += int(pulse(audio, t)[0] is not None)
        if details:
            print("row", rec, r, "wearer", int(calls[r].wearer), "ipi", fields[r][3],
                  "peaks", peaks[r, 1][0], peaks[r, 2][0], sorted(bad[r]))
    for case in cases:
        rows = case.rows
        groups["parent"].append(case)
        clash = bool(overlap.intersection(rows))
        if not clash:
            groups["no overlap"].append(case)
        reasons = [f"{r}:{flag}" for r in rows for flag in sorted(bad[r])]
        if not reasons:
            groups["timing"].append(case)
        if clash:
            reasons.append("overlap")
        if not reasons:
            groups["screen"].append(case)
            groups["remeasured"].append(remeasure(case, peaks))
            a, b, x, y = [peaks[r, i][1] for r in rows[-2:] for i in (1, 2)]
            within = min(match(a, b), match(x, y))
            across = max(match(s, t) for s in (a, b) for t in (x, y))
            if within >= .65 and across < .55:
                groups["source"].append(case)
                if case.lag > 100 + 1e-8:
                    groups["lead"].append(case)
            if details:
                print("correlation", rec, *rows[-2:], f"{within:.4f}", f"{across:.4f}")
        if details:
            print("slot", day, rec, *rows, "lead_ms", f"{case.lag:.3f}",
                  "errors_ms", *(f"{x:.5f}" for x in case.errors()), reasons or "kept")


def challenge(cases):
    """Best possible deletion, even using the answers to choose what to discard."""
    by_day = defaultdict(list)
    for c in cases:
        by_day[c.day].append(c)

    def best_rows(group, column):
        affected = defaultdict(set)
        for i, c in enumerate(group):
            for r in c.rows:
                affected[c.record, r].add(i)
        gains = [c.errors()[column] - c.errors()[3] for c in group]
        # One representative per identical set of excluded forecasts suffices.
        reps = {frozenset(ix): row for row, ix in affected.items()}
        total = sum(gains)
        best = [(total / len(group), 0, ())]
        for n in (1, 2, 3):
            winner = best[-1]
            for choice in combinations(reps, n):
                lost = frozenset.union(*choice)
                if len(lost) == len(group):
                    continue
                gain = (total - sum(gains[i] for i in lost)) / (len(group) - len(lost))
                if gain > winner[0]:
                    winner = gain, len(lost), tuple(reps[key] for key in choice)
            best.append(winner)
        return best

    for label, column in (("Context", 2), ("Last", 0)):
        a, b = [best_rows(group, column) for group in by_day.values()]
        for budget in (1, 2, 3):
            gain, lost, rows = max(((x+y)/2, i+j, u+v)
                                   for (x, i, u), (y, j, v)
                                   in zip(a, b[budget::-1]))
            print("best deletion vs", label, budget, "rows", rows,
                  "removed", lost, "gain", f"{gain:+.4f}")

    # At fixed retained counts, keep each date's largest Last minus Update gains.
    a, b = [sorted((c.errors()[0] - c.errors()[3] for c in g), reverse=True)
            for g in by_day.values()]
    limits = {}
    for i in range(1, len(a)+1):
        for j in range(1, len(b)+1):
            if i+j >= 20:
                n = len(cases) - i - j
                value = ((mean(a[:i]) + mean(b[:j])) / 2, i, j)
                limits[n] = max(value, limits.get(n, value))
    first = next((n for n in sorted(limits) if limits[n][0] > 0), None)
    print("minimum arbitrary slots dropped to beat Last", first)
    if first is not None:
        for n in (first-1, first):
            if n in limits:
                print("dropped", n, "best gain and retained counts", limits[n])


def report(name, cases):
    print("\n==", name)
    if not cases:
        print("No outcomes")
        return
    # The first report block includes #5's cue rotations and date deletions.
    parent.report(cases)
    days = sorted({c.day for c in cases})
    gains = []
    for rec in sorted({c.record for c in cases}):
        by_day = [[c for c in cases if c.day == d and c.record != rec] for d in days]
        if all(by_day):
            gains.append((mean(mean(c.errors()[2]-c.errors()[3] for c in g) for g in by_day), rec))
    if gains:
        print("omit one recording, dates preserved", min(gains), max(gains))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    counts, diagnostics = defaultdict(Counter), defaultdict(Counter)
    inventory = Counter()
    groups = defaultdict(list)
    for path in sorted(parent.FILES):
        if path.startswith("S04/") and path.endswith(".xls"):
            audit(args.root, Path(path).stem, counts, inventory, diagnostics, groups, args.details)
    print("inventory", dict(inventory))
    for day, counter in sorted(counts.items()):
        print(day, dict(counter), dict(diagnostics[day]))
    for name in ("parent", "no overlap", "timing", "screen", "remeasured", "source", "lead"):
        report(name, groups[name])
    challenge(groups["screen"])
