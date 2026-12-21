"""How much independent coverage can changing recorders buy in #474?"""
import argparse
import csv
import hashlib
import itertools
import math
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path

import numpy as np
from scipy.io import loadmat
from scipy.ndimage import median_filter


PRIMARY = "106a 114b 119b 061b 078a 085a 090b".split()
RELEASE = dict(zip("061b 078a 085a 090b 106a 106b 114b 119a 119b".split(),
                   (26830, 35600, 34260, 32485, 30655, 32175, 23390, 33470, 31620)))
CSV = "S14/dswp-2014-2016-retagged-maor-2025.csv"
MODES = ("end", "full", "close", "close-full")


def sources():
    known = {}
    for name in ("inputs.sha256", "recipient-pace.sha256"):
        for line in Path(__file__).with_name(name).read_text().splitlines():
            if not line.strip():
                continue
            digest, key = line.split()
            if key == CSV or key.startswith("S06/"):
                if known.setdefault(key, digest) != digest:
                    raise ValueError(f"Conflicting hashes for {key}")
    return known


def check(path, want):
    with path.open("rb") as f:
        if hashlib.file_digest(f, "sha256").hexdigest() != want:
            raise ValueError(f"Checksum mismatch: {path.name}")


def read_calls(path, known):
    check(path, known[CSV])
    groups, dates = defaultdict(list), {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        for i, row in enumerate(csv.DictReader(stream), 2):
            tag = row["Tag"].removeprefix("sw")
            day, month, year = row["Date"].replace("מרץ", "03").replace("מאי", "05").split("-")
            date = f"{year}-{month}-{day}"
            if dates.setdefault(tag, date) != date:
                raise ValueError("Check date assignment")
            t = float(row["TsTo"])
            groups[tag].append((t, t+float(row["Duration"]), row["guy_coda_type"].strip(),
                                row["Focal"].strip() == "0.0", i))
    if len(groups["114a"]) != 1 or sum(map(len, groups.values())) != 3933:
        raise ValueError("Check S19A version")
    print("exclude 114a one row, too few for a bout")
    del groups["114a"]
    by_day, primary = defaultdict(list), []
    for tag in sorted(groups):
        by_day[dates[tag]].append(tag)
    for _, tags in sorted(by_day.items()):
        fixed = [t for t in tags if t in PRIMARY]
        primary.append(fixed[0] if fixed else max(tags, key=lambda t: len(groups[t])))
    if len(groups) != 22 or len(by_day) != 14:
        raise ValueError("Unexpected tag/date count")
    return groups, dates, dict(sorted(by_day.items())), primary


def pressure(folder, known, tag, date):
    prefix = f"S06/sw{date[2:4]}_{tag}prh"
    key, = [name for name in known if name in (prefix+"10.mat", prefix+"13.mat")]
    path = folder / Path(key).name
    check(path, known[key])
    data = loadmat(path, variable_names=["p", "fs"], squeeze_me=True)
    p, fs = data["p"].astype(float), float(data["fs"])
    if tag in RELEASE:
        p = p[:int((RELEASE[tag]-30)*fs)]
    p[0] = p[1]
    if fs not in (10, 12.5) or p.ndim != 1 or not np.isfinite(p).all():
        raise ValueError(f"Check pressure coverage on {tag}")
    # First valid five-sample window ends at sample 4.
    z = median_filter(p, size=5, origin=2, mode="nearest")
    deep = z[4:] >= 20
    edges = np.flatnonzero(deep[1:] != deep[:-1]) + 5
    dives, unknown = [], []
    for i, j in zip(edges, [*edges[1:], len(z)]):
        if z[i] < 20:
            continue
        if z[i:j].max() >= 300:
            dives.append(int(i))
        elif j == len(z):
            unknown.append(int(i))
    return z, fs, dives, unknown


def bouts(calls):
    ordered = sorted(calls)
    split = [j for j in range(1, len(ordered)) if ordered[j][0]-ordered[j-1][0] > 60]
    for i, j in zip([0]+split, split+[len(ordered)]):
        yield ordered[i:j]


@dataclass(frozen=True)
class Case:
    tag: str
    row: int
    time: float
    unanimous: bool
    shallow: bool
    outside_only: bool
    crossing: int
    early: bool


def score(tag, calls, trace, details):
    z, fs, dives, unknown = trace
    output = {m: [] for m in MODES}
    excluded = Counter()
    for b in bouts(calls):
        if len(b) < 3:
            excluded["short"] += 1
            continue
        end = max(c[1] for c in b)
        close = max(end, b[-1][0]+60)
        label = all(c[2] == "1+1+3" for c in b)
        nonfocal = all(c[3] for c in b)
        row = b[0][-1]
        for mode, t in (("end", end), ("close", close)):
            k = math.floor(t*fs+1e-9)
            hit = next((i for i in dives if t < i/fs <= t+900), 0)
            complete = t+900 <= len(z)/fs
            if not 4 <= k < len(z):
                reason = "outside"
            elif not hit and (not complete or any(t < i/fs <= t+900 for i in unknown)):
                reason = "censored"
            else:
                reason = "keep" if complete else "early-hit"
                item = Case(tag, row, t, label, bool(z[k] < 20), nonfocal, hit,
                            bool(hit and hit/fs <= close))
                output[mode].append(item)
                if complete:
                    output["full" if mode == "end" else "close-full"].append(item)
            excluded[mode, reason] += 1
            if details:
                print("case", mode, tag, row, len(b), f"{t:.9f}", int(label), int(nonfocal),
                      int(z[k] < 20) if 4 <= k < len(z) else "-", hit, reason)
    print("flow", tag, len(calls), excluded["short"],
          *(excluded[m, r] for m in ("end", "close")
            for r in ("outside", "censored", "early-hit", "keep")))
    return output


def counts(items):
    def rate(group):
        return sum(bool(c.crossing) for c in group), len(group)

    return (*rate([c for c in items if c.unanimous]), *rate([c for c in items if not c.unanimous]))


def contrast(tally):
    a, n, b, m = tally
    return a/n-b/m if n and m else math.nan


def metrics(items, dates):
    shallow = [c for c in items if c.shallow]
    both = {dates[c.tag] for c in shallow if c.unanimous} & {dates[c.tag] for c in shallow if not c.unanimous}
    return counts(items), counts(shallow), len(both)


def describe(mode, key, items, dates):
    a, b, n = metrics(items, dates)
    print("rates", mode, key, *a, *b, n, f"{contrast(a):+.8f}", f"{contrast(b):+.8f}")
    for kind, group in (("all", items), ("shallow", [c for c in items if c.shallow])):
        crossings = defaultdict(list)
        last, packed = {}, 0
        for c in sorted(group, key=lambda v: v.time):
            if c.crossing:
                crossings[c.tag, c.crossing].append(c)
            if c.unanimous and c.time >= last.get(c.tag, -math.inf):
                packed += 1
                last[c.tag] = c.time+900
        print("units", mode, key, kind, len({dates[t] for t, _ in crossings}), len(crossings),
              sum(len(v) > 1 for v in crossings.values()),
              sum(len({c.unanimous for c in v}) > 1 for v in crossings.values()),
              sum(any(c.unanimous for c in v) for v in crossings.values()), packed,
              sum(c.early for c in group), *counts([c for c in group if c.outside_only]))
        if kind == "all" and mode == "end":
            for (tag, idx), v in sorted(crossings.items()):
                if len(v) > 1:
                    print("repeat", key, tag, idx, *(f"{c.row}:{int(c.unanimous)}" for c in v))


def run(path, folder, details):
    known = sources()
    calls, dates, days, primary = read_calls(path, known)
    data = {}
    for tag in sorted(calls):
        data[tag] = score(tag, calls[tag], pressure(folder, known, tag, dates[tag]), details)
    print("primary", *primary)
    for mode in MODES:
        def pool(tags):
            return [c for tag in tags for c in data[tag][mode]]

        base = pool(primary)
        if mode == "end" and metrics(base, dates) != ((6, 15, 19, 70), (5, 7, 16, 35), 4):
            raise ValueError("Reconcile #474 primary counts")
        for tag in data:
            a, b, _ = metrics(pool([tag]), dates)
            print("tag", mode, dates[tag], tag, *a, *b)
        describe(mode, "primary", base, dates)
        describe(mode, "pooled", pool(data), dates)
        for day in days:
            a, b, n = metrics([c for c in base if dates[c.tag] != day], dates)
            print("omit", mode, day, *a, *b, n, f"{contrast(a):+.8f}", f"{contrast(b):+.8f}")
        for omit in ("none", "2016-05-12"):
            choices = [tags for day, tags in days.items() if day != omit]
            grid = Counter()
            gaps = [[], []]
            for tags in itertools.product(*choices):
                a, b, n = metrics(pool(tags), dates)
                grid[a[1], n] += 1
                for values, tally in zip(gaps, (a, b)):
                    values.append(contrast(tally))
                if details:
                    print("choice", mode, omit, ",".join(tags), *a, *b, n)
            for (num, mixed), freq in sorted(grid.items()):
                print("grid", mode, omit, num, mixed, freq)
            print("range", mode, omit, sum(grid.values()),
                  sum(v for (u, n), v in grid.items() if u >= 20 and n >= 5),
                  *(f"{op(g):+.8f}" for g in gaps for op in (min, max)))


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("s19a", type=Path)
    cli.add_argument("s06", type=Path)
    cli.add_argument("--details", action="store_true")
    args = cli.parse_args()
    run(args.s19a, args.s06, args.details)
