"""T-11. Predict within-call rhythm breaks after another marked train begins."""
import argparse
import csv
import hashlib
from bisect import bisect_left, bisect_right
from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import accumulate, product
from pathlib import Path
from statistics import mean

import xlrd

MS = 1_000_000  # integer nanoseconds
DAYS = dict(zip("106a 114b 119b 061b 078a 085a 090b".split(),
                "20140416 20140424 20140429 20150302 20150319 20150326 20150331".split()))


def ns(x):
    return round(float(x) * 1e9)


def load(root):
    data = defaultdict(dict)
    hashes = Path(__file__).with_name("inputs.sha256").read_text().splitlines()
    for line in hashes:
        sha, name = line.split()
        if not (name.startswith("S04/") or name.endswith(("dialogues.csv", "Haifa_annotations.csv"))):
            continue
        file = root / name
        if hashlib.sha256(file.read_bytes()).hexdigest() != sha:
            raise ValueError(f"Check release of {name}")
        if name.startswith("S04/"):
            sheet = xlrd.open_workbook(str(file)).sheet_by_index(0)
            if (file.stem in ("sw140b_Coda_27", "sw143a_Coda_8")
                    or not set(sheet.col_values(1)[1:]) <= {0, 1}):
                print("excluded", file.stem, sheet.nrows-1)
                continue
            day = "20180523" if file.stem.startswith("sw143") else "20180520"
            for j in range(1, sheet.nrows):
                r = sheet.row_values(j)
                data[day, file.stem][j+1] = int(r[1]), [ns(t) for t in r[4:] if t != ""]
            continue
        with file.open(newline="") as stream:
            for i, r in enumerate(csv.DictReader(stream), 2):
                if "REC" in r:
                    tag = r["REC"][2:6]
                    if tag not in DAYS:
                        continue
                    key = DAYS[tag], r["REC"]
                    who, start, n = int(r["Whale"]), ns(r["TsTo"]), int(r["nClicks"])
                else:
                    key = "20230708", r["Recording"]
                    who, start, n = int(r["SegmentWhale"]), ns(r["TfS"]), 40
                gaps = [ns(r[f"ICI{k}"]) for k in range(1, n)]
                while gaps and gaps[-1] == 0:
                    gaps.pop()
                data[key][i] = who, list(accumulate(gaps, initial=start))
    return data


@dataclass
class Window:
    row: int
    i: int
    now: int
    x: int
    y: int
    entrant: int | None


def broken(x, y, z):
    return 5*abs(2*z-x-y) > x+y


def compare(day, rec, calls, counts, details):
    counts.update(recordings=1, calls=len(calls), clicks=sum(len(ts) for _, ts in calls.values()))
    marks = sorted((t, j) for j, (_, ts) in calls.items() for t in ts)
    starts = sorted((ts[0], j) for j, (_, ts) in calls.items())

    def conflict(j, t, until):
        left = bisect_left(marks, (t-2*MS,))
        right = bisect_right(marks, (min(until, t+2*MS), float("inf")))
        return any(h != j for _, h in marks[left:right])

    controls = defaultdict(list)
    exposed = []
    for row, (role, ts) in calls.items():
        if day != "20230708" and role != 1:
            continue
        counts["recipient_calls"] += 1
        found = False
        for i in range(2, len(ts)):
            a, b, now = ts[i-2:i+1]
            x, y = b-a, now-b
            if min(x, y) < 30*MS or max(x, y) > 300*MS or 5*max(x, y) > 6*min(x, y):
                counts["irregular"] += 1
                continue
            if any(conflict(row, t, now) for t in (a, b, now)):
                counts["marks"] += 1
                continue
            lo, hi = bisect_right(starts, (b, float("inf"))), bisect_left(starts, (now,))
            incoming = [j for _, j in starts[lo:hi] if calls[j][0] != role]
            if not incoming:
                controls[role, i].append(Window(row, i, now, x, y, None))
                counts["controls"] += 1
            elif len(incoming) > 1:
                counts["multiple"] += 1
            elif found:
                counts["later"] += 1
            else:
                found = True
                exposed.append(Window(row, i, now, x, y, incoming[0]))
                counts["exposures"] += 1

    def outcome(w):
        ts = calls[w.row][1]
        if w.i+1 == len(ts):
            return "end"
        t = ts[w.i+1]
        if t <= w.now or conflict(w.row, t, float("inf")):
            return "conflict"
        return int(broken(w.x, w.y, t-w.now))

    def earlier(w):
        ts = calls[w.row][1]
        return int(broken(ts[w.i-2]-ts[w.i-3], w.x, w.y))

    used = set()
    for e in sorted(exposed, key=lambda w: (w.now, w.row)):
        if e.row in used:
            counts["reserved"] += 1
            continue
        options = []
        for c in controls[calls[e.row][0], e.i]:
            if c.row == e.row or c.row in used:
                continue
            dx, dy = abs(c.x-e.x), abs(c.y-e.y)
            if 20*dx <= 3*e.x and 20*dy <= 3*e.y:
                options.append((dx*e.y+dy*e.x, abs(c.now-e.now), c.row, c))
        if not options:
            counts["unmatched"] += 1
            if details:
                print("unmatched", day, rec, e.row, e.i+1, e.entrant)
            continue
        c = min(options)[-1]
        used.update((e.row, c.row))
        left, right = outcome(e), outcome(c)
        lead = (e.now-calls[e.entrant][1][0])/MS
        for side, v in (("exposed", left), ("reference", right)):
            if isinstance(v, str):
                counts[side+"_"+v] += 1
        pre = (earlier(e), earlier(c)) if e.i >= 3 else None
        if details:
            print("pair", day, rec, e.row, e.i+1, e.entrant, c.row, f"{lead:.4f}",
                  left, right, "pre", pre)
        yield day, left, right, lead, pre


def summary(pairs):
    groups = defaultdict(list)
    for day, a, b in pairs:
        if isinstance(a, int) and isinstance(b, int):
            groups[day].append((a, b))
    diffs = {d: mean(a-b for a, b in v) for d, v in groups.items()}
    print("complete", sum(map(len, groups.values())), "by date",
          {d: (sum(a for a, b in v), sum(b for a, b in v), len(v)) for d, v in groups.items()})
    if not diffs:
        return
    gain = mean(diffs.values())
    tail = sum(mean(s*x for s, x in zip(signs, diffs.values())) >= gain-1e-12
               for signs in product([-1, 1], repeat=len(diffs)))
    print(f"excess {gain:+.4f} sign tail {tail}/{2**len(diffs)}")
    if len(diffs) > 1:
        print("omit", {d: round(mean(x for k, x in diffs.items() if k != d), 4) for d in diffs})


def report(rows):
    print("matched", len(rows))
    summary([(d, a, b) for d, a, b, _, _ in rows])
    print("lead >=50 ms")
    summary([(d, a, b) for d, a, b, t, _ in rows if t >= 50])
    print("one earlier, on complete pairs")
    summary([(d, *pre) for d, a, b, _, pre in rows
             if pre and isinstance(a, int) and isinstance(b, int)])
    for val in (0, 1):
        print("worst" if val == 0 else "best")
        summary([(d, a if isinstance(a, int) else val, b if isinstance(b, int) else 1-val)
                 for d, a, b, _, _ in rows])


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    pairs = []
    by_day = defaultdict(Counter)
    for (day, rec), calls in sorted(load(args.root).items()):
        pairs.extend(compare(day, rec, calls, by_day[day], args.details))
    for day, count in by_day.items():
        print(day, dict(count))
    for name, years in [("tagged", ("2014", "2015", "2018")), ("S01", ("2014", "2015")),
                        ("S04", ("2018",)), ("S05", ("2023",))]:
        print("==", name, dict(sum((c for d, c in by_day.items() if d.startswith(years)), Counter())))
        report([p for p in pairs if p[0].startswith(years)])
