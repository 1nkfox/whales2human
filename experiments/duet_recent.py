"""T-785. Same or different whale within one year, Dickson (2020)."""
import argparse
import hashlib
from collections import Counter, defaultdict
from itertools import permutations, product
from math import ceil, floor
from pathlib import Path
from statistics import fmean
from typing import NamedTuple

import pdfplumber

SHA = "750fbc665793f6f5e9f8ebff0be584c84836a90bc19fed525e4eda22b191ca1c"
IDS = "HL140 LNL160 HL160 MTB170 HL250 NN20".split()
LIMIT = 200  # microseconds


class Visit(NamedTuple):
    name: str
    number: int  # one-based period in the panel
    t: int       # hundredths of a year from the first period
    ipi: int

    def label(self):
        return f"{self.name}.{self.number}"


def read_panels(page, tables):
    # Each panel has its own axes. Ticks 0-20 years and 13.5-16 m.
    letters = [w["text"] for w in page.extract_words() if w["text"] in IDS]
    assert letters == IDS
    xaxes = [s for s in page.lines if s["width"] > 140]
    yaxes = [s for s in page.lines if s["height"] > 100]
    circles = [s for s in page.curves if len(s["pts"]) == 5 and 2.6 < s["width"] < 2.7]
    rows = {s[0]: s for table in tables for line in table.extract_text().splitlines()
            if len(s := line.split()) >= 7 and s[0] in IDS}
    histories, marks = {}, {}
    n = 0
    for w, xaxis, yaxis in zip(IDS, xaxes, yaxes, strict=True):
        by_time = defaultdict(list)
        for point in circles:
            x = (point["x0"]+point["x1"])/2
            y = (point["top"]+point["bottom"])/2
            if abs(x-xaxis["x0"]-xaxis["width"]/2) > 91 or not 0 < xaxis["top"]-y < 131:
                continue
            time = 2000*(x-xaxis["x0"])/xaxis["width"]
            length = 13.5+2.5*(yaxis["bottom"]-y)/yaxis["height"]
            by_time[round(time)].append(1000*(length-7.387)/1.056)
            n += 1
        seq = [Visit(w, i, t, round(fmean(values)))
               for i, (t, values) in enumerate(sorted(by_time.items()), 1)]
        assert seq[0].t == 0
        histories[w] = seq
        marks.update({v: [round(y) for y in by_time[v.t]] for v in seq})
        # Table 4.1 lists endpoints, not necessarily the seasonal means.
        _, count, years, first, last = rows[w][:5]
        errors = [min(abs(y-round(float(value)*1000)) for y in marks[v])
                  for v, value in [(seq[0], first), (seq[-1], last)]]
        assert max(errors) <= 6
        print("table", w, "n", count, "years table/plot", years, seq[-1].t/100,
              "nearest endpoint differences us", *errors)
        print(w, "marks", sum(map(len, by_time.values())), "periods", len(seq),
              "largest within-period range us", round(max(max(g)-min(g) for g in by_time.values())))
    assert n == len(circles) == 162
    return histories, marks


def calendar(page, histories, allowance):
    # Fig. 4.4. Intersect the ranges of shifts supported by all
    # photo-ID bars. No lengths or pulses enter the alignment.
    ticks = [l["x0"] for l in page.lines if l["top"] > 600 and l["width"] == 0]
    assert len(ticks) == 31

    def year(x):
        return 1990+30*(x-min(ticks))/(max(ticks)-min(ticks))

    origins = {}
    words = page.extract_words()
    for w, seq in histories.items():
        row, = [v["top"]+4.2 for v in words if v["text"] == w]

        def same_row(v):
            return abs((v["top"]+v["bottom"])/2-row) < 2

        photos = [(year(l["x0"]), year(l["x1"])) for l in page.lines
                  if same_row(l) and l["linewidth"] > 8]
        bar, = [s for s in page.curves if same_row(s) and s["width"] > 2]
        left, right = sorted(year(s["x0"]) for s in page.curves if same_row(s) and s["width"] < 1)
        span = seq[-1].t/100
        starts = [left, year(bar["x0"]), right-span, year(bar["x1"])-span]
        feasible = [(min(starts)-.10, max(starts)+.10)]
        for v in seq:
            intersections = [(max(lo, a-v.t/100-allowance), min(hi, b-v.t/100+allowance))
                             for lo, hi in feasible for a, b in photos]
            feasible = [(a, b) for a, b in intersections if a <= b]
        if feasible:
            origins[w] = min(a for a, b in feasible), max(b for a, b in feasible)
    return origins


def windows(v, origins):
    lo, hi = origins[v.name]
    return lo+v.t/100, hi+v.t/100


def season(v, origins):
    return floor(sum(windows(v, origins))+.5)/2  # nearest Jan or July


def cases(histories, origins, library):
    # A shared shift cancels for a genuine pair. Across whales, keep
    # a candidate only when the date checks hold for all shifts.
    recent = {w: [v for v in histories[w] if windows(v, origins)[0] >= 2014] for w in origins}
    trials, empty, long = [], [], []
    for w, seq in recent.items():
        for own, query in zip(seq, seq[1:]):
            if query.t-own.t > 100:
                long.append(query.label())
                continue
            x, y = windows(own, origins)
            u, v = windows(query, origins)
            refs = [own]
            for other, visits in recent.items():
                if w == other:
                    continue
                choices = []
                for candidate in visits:
                    a, b = windows(candidate, origins)
                    if b >= u:
                        continue
                    if library:
                        if v-a <= 1:
                            choices.append((-candidate.t, candidate))
                    elif max(y-a, b-x) <= .5:
                        choices.append((abs(a+b-x-y), candidate))
                if choices:
                    refs.append(min(choices)[1])
            if len(refs) > 1:
                trials.append((query, refs))
            else:
                empty.append(query.label())
    print("post-2013 periods", sum(map(len, recent.values())), "over one year", long, "no rival", empty)
    return trials


def scores(query, refs, cut=LIMIT, e=0):
    # Put the genuine reference first only to count outcomes.
    distances = [abs(query.ipi-r.ipi) for r in refs]
    same = distances[0]-2*e <= cut
    diff = [d+2*e > cut for d in distances[1:]]
    proximity = [abs(refs[0].ipi-r.ipi) for r in refs[1:]]
    hard = [ok for ok, gap in zip(diff, proximity) if gap <= min(proximity)+4*e]
    if e:
        return same, fmean(diff), any(hard)
    nearest = (distances[0] == min(distances))/distances.count(min(distances))
    return same, fmean(diff), fmean(hard), same and all(diff), not all(diff), nearest, 1/len(refs)


def average(rows):
    return tuple(fmean(col) for col in zip(*rows))


def rates(trials, old=None):
    return average(scores(q, refs if old is None else [old[r.name] for r in refs])
                   for q, refs in trials)


def fmt(row):
    return " ".join(f"{x:.4f}" for x in row)


def check_limits(trials):
    k = ceil(.75*len(trials))
    gaps = sorted(abs(q.ipi-r[0].ipi) for q, r in trials)
    for e in (0, 10):
        minimum = max(0, gaps[k-1]-2*e)
        for cut in (LIMIT, minimum):
            best = average(scores(q, r, cut, e)[:3] for q, r in trials)
            print("read allowance", e, "cutoff", cut, "at least", k, "needed, rates", fmt(best))


def report(trials, origins, old, details=False):
    if not trials:
        print("no eligible comparisons")
        return
    people = defaultdict(list)
    dates = defaultdict(list)
    for q, refs in trials:
        people[q.name].append((q, refs))
        dates[season(q, origins)].append((q, refs))
        if details:
            print("query", q.label(), "year", season(q, origins), "elapsed years", (q.t-refs[0].t)/100,
                  "own then alternatives, signed gaps us",
                  *(f"{r.label()}={q.ipi-r.ipi}" for r in refs))
    print("queries", len(trials), "returners", len(people), "alternatives", sum(len(r)-1 for _, r in trials))
    print("rates: same different hard unique wrong-if-removed nearest uniform")
    actual = rates(trials)
    print("recent", fmt(actual))
    print("older ", fmt(rates(trials, old)))
    print("by ID ", fmt(average(rates(rows) for rows in people.values())))
    print("by time", fmt(average(rates(rows) for rows in dates.values())))
    if len(people) < 4:
        print("below four IDs, coverage only")
        return
    for groups in (people, dates):
        for key, rows in groups.items():
            print("group", key, len(rows), fmt(rates(rows)))
    for group, keys, unit in (("ID", IDS, lambda v: v.name),
                              ("season", sorted({season(x, origins) for q, rr in trials for x in [q, *rr]}),
                               lambda v: season(v, origins))):
        omitted = []
        for key in keys:
            subset = [(q, [r for r in refs if unit(r) != key]) for q, refs in trials
                      if unit(q) != key and unit(refs[0]) != key]
            subset = [(q, refs) for q, refs in subset if len(refs) > 1]
            if subset:
                omitted.append((fmean(rates(subset)[:2]), key, len(subset)))
        print("omit", group, "balanced, omitted, remaining", min(omitted), max(omitted))
    # A single fixed preference among names, restricted to the actual roster each time.
    priority = [fmean(min(refs, key=lambda r: order.index(r.name)).name == q.name for q, refs in trials)
                for order in permutations(IDS)]
    print("fixed preference mean, best, at least as good as nearest",
          fmean(priority), max(priority), sum(p >= actual[5]-1e-12 for p in priority), "/", len(priority))
    check_limits(trials)


def distance(v, q):
    return abs(v.ipi-q.ipi)


def challenges(trials):
    close = defaultdict(list)
    margins = []
    for q, refs in trials:
        near = min(distance(r, refs[0]) for r in refs[1:]) <= LIMIT
        close[near].append((q, refs))
        margins.append(min(distance(q, r) for r in refs[1:])-distance(q, refs[0]))
    for near, rows in close.items():
        print("close competitor", near, len(rows), fmt(rates(rows)))
    # Two distances can each change by up to 20 us.
    print("nearest guaranteed, possible", sum(x > 40 for x in margins),
          sum(x >= -40 for x in margins))
    # A unique hit needs the own gap <= cutoff < every other gap.
    for e in (0, 20):
        spans = [(max(0, distance(q, refs[0])-e), min(distance(q, r) for r in refs[1:])+e)
                 for q, refs in trials]
        print("max unique, gap allowance", e,
              max(sum(lo <= cut < hi for lo, hi in spans) for cut, _ in spans))


def multiple_measurements(trials, marks):
    for variant in ("one query recording", "collapse equal marks"):
        decisions = []
        for q, refs in trials:
            if variant.startswith("one"):
                decisions.append(average(scores(q._replace(ipi=y), refs) for y in marks[q]))
            else:
                new, *others = [v._replace(ipi=fmean(set(marks[v]))) for v in [q, *refs]]
                decisions.append(scores(new, others))
        print(variant, fmt(average(decisions)))


def choose(query, refs):
    accepted = sorted((distance(r, query), r) for r in refs if distance(r, query) <= LIMIT)
    winner = None
    if accepted and (len(accepted) == 1 or accepted[0][0] < accepted[1][0]):
        winner = accepted[0][1].name
    return winner, winner if len(accepted) == 1 else None


def open_test(histories, origins, trials, details, blind=False):
    # Independent of the query pulse. Use dates only. Observations from
    # the same ID share the time origin, so compare elapsed times directly.
    visits = [v for w in origins for v in histories[w] if windows(v, origins)[0] >= 2014]
    counts = Counter()
    audited = {}
    most_recent = []
    blind_scores, missing = [], []
    for q in visits:
        u, v = windows(q, origins)
        previous = {}
        for r in visits:
            a, b = windows(r, origins)
            eligible = b < u and v-a <= 1
            if not blind and q.name == r.name:
                eligible = 0 < q.t-r.t <= 100
            if eligible:
                previous[r.name] = r  # ascending time per name
        names = list(previous)
        present = q.name in names
        if blind and not present and any(r.name == q.name and 0 < q.t-r.t <= 100 for r in visits):
            missing.append(q.label())
        refs = list(previous.values())
        winners = choose(q, refs)
        counts[present, min(2, len(refs)), *("skip" if s is None else "ok" if s == q.name else "error"
                                             for s in winners)] += 1
        if details:
            print("open", q.label(), "present", present, "nearest and unique", *winners,
                  *(f"{r.label()}={q.ipi-r.ipi}" for r in refs))
        if present and len(refs) > 1:
            blind_scores.append((q, [previous[q.name]]+[r for r in refs if r.name != q.name]))
            audited[q] = set(refs)
            dates = [sum(windows(r, origins)) for r in refs]
            most_recent.append((dates[names.index(q.name)] == max(dates))/dates.count(max(dates)))
    if blind:
        print("independent date errors, lost", missing, "retained multi", len(blind_scores), fmt(rates(blind_scores)))
    else:
        assert audited == {q: set(refs) for q, refs in trials}
    print("most recent name credit", sum(most_recent), "/", len(most_recent))
    for keys, n in sorted(counts.items()):
        print("present, candidates (2=2+), nearest, unique, count", *keys, n)


def main(folder, details):
    path = folder/"dickson2020.pdf"
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != SHA:
            raise ValueError("Unexpected edition of Dickson (2020)")
    with pdfplumber.open(path, pages=[58, 59, 61, 63]) as pdf:
        *tables, graph, timeline = pdf.pages
        histories, marks = read_panels(graph, tables)
        for allowance in (.10, .05, .20):
            origins = calendar(timeline, histories, allowance)
            old = {w: max((v for v in histories[w] if windows(v, origins)[1] < 2014),
                          key=lambda v: v.t) for w in origins}
            print("photo allowance", allowance, "origins", {w: fmt(o) for w, o in origins.items()})
            for library in (False, True):
                print("recent library" if library else "time matched")
                trials = cases(histories, origins, library)
                report(trials, origins, old, details)
                if allowance == .10:
                    challenges(trials)
                    multiple_measurements(trials, marks)
                    reduced = {w: o for w, o in origins.items() if w not in ("HL160", "HL250")}
                    subset = cases(histories, reduced, library)
                    print("omit discrepant IDs, coverage only", len(subset), fmt(rates(subset)))
                    if library:
                        for blind in (False, True):
                            open_test(histories, origins, trials, details, blind)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--details", action="store_true")
    args = parser.parse_args()
    main(args.root, args.details)
