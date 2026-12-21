"""Independent check of the reviewer’s questions on #606 at 34fa10b5.
Run with Python 3.11+ and the path to the S19A CSV. No third-party packages.
"""

import csv
import sys
from collections import Counter, defaultdict
from decimal import Decimal as D
from hashlib import sha256
from itertools import groupby
from pathlib import Path


def check(path):
    if (
        sha256(path.read_bytes()).hexdigest()
        != "17b37605e56a21fb96bff301a2d43c4139693f7def23d4e3801d046026069856"
    ):
        raise ValueError("Wrong S19A file")
    day, tag, rec, gaps, time, role = {}, {}, {}, {}, {}, {}
    bytag, bins = defaultdict(list), defaultdict(list)
    with path.open(encoding="utf-8-sig", newline="") as f:
        for i, r in enumerate(csv.DictReader(f), 2):
            day[i] = r["Date"].replace("מרץ", "03").replace("מאי", "05")
            tag[i] = day[i], r["Tag"]
            rec[i] = tag[i], r["REC"]
            role[i] = {"0.0": 0, "1.0": 1, "": None}[r["Focal"]]
            time[i] = D(r["TsTo"])
            n = int(r["nClicks"])
            gaps[i] = tuple(D(r[f"ICI{j}"] or "0") for j in range(1, min(n, 41)))
            bytag[tag[i]].append(i)
            if n >= 4 and len(gaps[i]) == n - 1 and min(gaps[i]) > 0:
                bins[day[i], n].append(i)
    # The first interval is a sorted filter. Check every interval before linking.
    hits = defaultdict(set)
    disputed = set()
    for ids in bins.values():
        order = sorted(ids, key=lambda i: gaps[i][0])
        for j, a in enumerate(order):
            for b in order[j + 1 :]:
                if gaps[b][0] - gaps[a][0] > D(".002"):
                    break
                if tag[b] == tag[a] or any(
                    abs(x - y) > D(".002") for x, y in zip(gaps[a], gaps[b])
                ):
                    continue
                hits[a, tag[b]].add(b)
                hits[b, tag[a]].add(a)
                if role[a] == role[b] == 1:
                    disputed.update([a, b])
    links = {
        (a, b)
        for (a, _), h in hits.items()
        if len(h) == 1
        for b in h
        if hits[b, tag[a]] == {a}
    }
    options = defaultdict(list)
    for a, b in links:
        if a in disputed or (role[a], role[b]) != (1, 0):
            continue
        if any(
            tag[i] == tag[a]
            and tag[j] == tag[b]
            and 0 < time[a] - time[i] <= 60
            and 0 < time[b] - time[j] <= 60
            and abs(time[b] - time[j] - time[a] + time[i]) <= D(".1")
            for i, j in links
        ):
            options[a].append(b)

    def pick(i):
        # Opposite focal class, including an unknown label as a possible obstruction.
        eligible = [
            j
            for j in bytag[tag[i]]
            if role[j] != role[i] and 0 <= time[j] - time[i] <= 8
        ]
        if not eligible:
            return
        t = min(time[j] for j in eligible)
        earliest = [j for j in eligible if time[j] == t]
        if len(earliest) == 1 and t != time[i] and role[earliest[0]] is not None:
            return earliest[0]

    paired, one = [], []
    for a, bs in sorted(options.items()):
        if len(bs) != 1:
            continue
        (b,) = bs
        x, y = pick(a), pick(b)
        if x:
            (paired if y else one).append((a, b, x, y))
    if (len(links) // 2, len(options), len(paired), len(one)) != (308, 128, 34, 34):
        raise ValueError("Selection mismatch")
    print("paired A-only", len(paired), len(one))
    waits, same, close = [], 0, 0
    for a, b, x, y in paired:
        u, v = time[x] - time[a], time[y] - time[b]
        waits.append(abs(u - v))
        count = len(gaps[x]) == len(gaps[y])
        ok = count and max(abs(m - n) for m, n in zip(gaps[x], gaps[y])) <= D(".010")
        same += count
        close += ok
        if not ok:
            print(
                "check", a, b, x, y, u, v, "clicks", len(gaps[x]) + 1, len(gaps[y]) + 1
            )
    print(
        "distinct",
        *[len({e[k] for e in paired}) for k in (2, 3)],
        "count",
        same,
        "gaps",
        close,
    )
    print(
        "mean, maximum ms",
        1000 * sum(waits) / len(waits),
        1000 * max(waits),
        "eligible for 100 ms either side",
        sum(w >= D(".2") for w in waits),
    )
    non = [
        e
        for e in one
        if any(
            i == e[2]
            and tag[j] == tag[e[1]]
            and role[j] == 0
            and abs(time[j] - time[e[1]] - time[i] + time[e[0]]) <= D(".1")
            for i, j in links
        )
    ]
    for name, cases in [("paired", paired), ("A-only", one), ("linked subset", non)]:
        for label, subset in [
            ("all", cases),
            (
                "omit March 31",
                [e for e in cases if day[e[0]].split("-")[:2] != ["31", "03"]],
            ),
        ] + [
            (d, list(rows))
            for d, rows in groupby(
                sorted(cases, key=lambda e: day[e[0]]), lambda e: day[e[0]]
            )
        ]:
            has, prior = set(), set()
            for _, b, _, _ in subset:
                focal = [
                    time[j] for j in bytag[tag[b]] if rec[j] == rec[b] and role[j] == 1
                ]
                if focal:
                    has.add(b)
                    if min(focal) < time[b]:
                        prior.add(b)
            print(
                name,
                label,
                "cues, focal anywhere, earlier",
                len(subset),
                len(has),
                len(prior),
                "REC counts",
                len({rec[b] for a, b, x, y in subset}),
                len({rec[b] for b in has}),
                len({rec[b] for b in prior}),
            )
        print("marks per REC", sorted(Counter(rec[b] for a, b, x, y in cases).values()))
    print(
        "B REC shared by both categories",
        len({rec[b] for a, b, x, y in paired} & {rec[b] for a, b, x, y in one}),
    )


if __name__ == "__main__":
    check(Path(sys.argv[1]))
