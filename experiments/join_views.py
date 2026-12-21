"""T-1000. Can a call recorded twice restore a check on who returned?"""
import argparse
import sys
from collections import Counter, defaultdict
from dataclasses import replace
from pathlib import Path
from statistics import fmean

sys.path.insert(0, str(Path(__file__).resolve().parent))
from join_pulse import DEV, LATER, MS, S, blocks, extreme, inventory, read, score


def counterparts(matches):
    """Anchor on shapes without wearer labels. Keep all conflicting credits unsafe."""
    flags, pairs = Counter(), defaultdict(list)
    for a, b in matches:
        if "1.0" in (a.focal, b.focal):
            flags.update([a.line, b.line])
        if a.complete and b.complete and a.count >= 3:
            pairs[a.tag, b.tag].append((a, b, b.start - a.start))
    candidates = []
    for tags, rows in sorted(pairs.items()):
        modes = Counter(round(d/S) for a, b, d in rows).most_common(2)
        sec, support = modes[0]
        if support < 5 or (len(modes) == 2 and modes[1][1] == support):
            print(*tags, "no anchor", modes)
            continue
        near = [(a, b) for a, b, d in rows if abs(d-sec*S) <= 1500*MS]
        decoys = sum(abs(d-(sec+j)*S) <= 1500*MS for _, _, d in rows for j in (-30, 30))
        print(*tags, "offset s, matches, decoys", sec, len(near), decoys)
        candidates.extend(near)
    degree = Counter(c.line for pair in candidates for c in pair)
    linked = {}
    for a, b in candidates:
        if ({a.focal, b.focal} == {"1.0", "0.0"} and a.role and b.role and
                degree[a.line] == degree[b.line] == flags[a.line] == flags[b.line] == 1):
            linked[a.line], linked[b.line] = b, a
    print("Single-credit links", len(linked)//2, "by day",
          Counter(c.tag[:3] for c in linked.values() if c.focal == "1.0"))
    return linked


def wearer_pauses(tags, blocked):
    # Reuse precisely the same pause rules for the wearer of each potential B tag.
    out = {}
    for rows in tags.values():
        flipped = [replace(c, focal={"0.0": "1.0", "1.0": "0.0"}.get(c.focal, ""))
                   for c in rows]
        for left, _, starts, voices in blocks(flipped, blocked, Counter()):
            for group in voices:
                for p in group:
                    out[p.previous, p.line] = left, set(starts), p
    return out


def paired(tag, group, starts, linked, own, totals):
    """Keep the same marked pauses for both clocks. Do not select for A's presence."""
    by_block = defaultdict(list)
    for p in group:
        if p.previous in linked and p.line in linked:
            pair = linked[p.previous].line, linked[p.line].line
            if pair in own:
                left, other_starts, q = own[pair]
                b = linked[p.line]
                by_block[b.tag, b.rec, left].append((p, q, other_starts))
    for (other, rec, _), rows in by_block.items():
        x, y, masks = zip(*rows)
        cues = [(a, linked[a.line]) for a in linked.values()
                if a.tag == tag and a.focal == "1.0" and a.start in starts
                and linked[a.line].tag == other and linked[a.line].rec == rec
                and linked[a.line].start in masks[0]]
        print("paired", tag, other, "B lines on both clocks",
              [(p.previous, p.line, q.previous, q.line) for p, q in zip(x, y)])
        for mode in ("past", "lead"):
            for clock, pauses in enumerate((x, y)):
                times = sorted(c[clock].start for c in cues)
                cases = []
                score(pauses, times, mode=mode, cases=cases)
                totals[tag, clock, mode].extend(cases)
                print(mode, "AB"[clock], "(B, [(A, lead ms)], cued, risk, gain)", [
                    (p.line, [(c[clock].line, round((p.origin+p.first-c[clock].start)/MS, 3))
                              for c in cues
                              if c[clock].start > p.origin and
                              (200*MS if mode == "lead" else 1)
                              <= p.origin+p.first-c[clock].start <= S],
                     h, k, round(g, 6)) for p, _, h, k, g in cases])


def counts(cases):
    wins = sum(y and h < k for _, y, h, k, _ in cases)
    losses = sum(not y and h > 0 for _, y, h, k, _ in cases)
    return (len(cases), sum(y for _, y, *_ in cases),
            round(sum(h/k for _, _, h, k, _ in cases), 5), wins, losses)


def report(panel, tags, unsafe, linked, own, show):
    relaxed = unsafe - linked.keys()
    totals, by_date = defaultdict(list), {}
    kept, added = [], []
    for tag in panel:
        old = {}
        for _, _, starts, voices in blocks(tags[tag], unsafe, Counter()):
            for group in voices:
                cases = []
                score(group, starts, cases=cases)
                old.update({p.line: (y, h, k) for p, y, h, k, _ in cases})
        cases, low, high, activity = [], 0., 0., 0.
        for _, _, starts, voices in blocks(tags[tag], relaxed, Counter()):
            for group in voices:
                score(group, starts, cases=cases)
                lo, hi = extreme(group, starts, 15)
                low += lo[0]
                high += hi[0]
                strata = defaultdict(list)
                for b in group:
                    strata[b.activity].append(b)
                activity += sum(score(g, starts) for g in strata.values())
                paired(tag, group, starts, linked, own, totals)
        n = len(cases)
        original = [r for r in cases if r[0].line in old]
        new = [r for r in cases if r[0].line not in old]
        if len(original) != len(old):
            raise ValueError("Lost an original pause")
        changes = sum((y, h, k) != old[p.line] for p, y, h, k, _ in original)
        kept.extend(original)
        added.extend(new)
        # Old and added contributions use the same, enlarged per-date denominator.
        a = sum(r[-1] for r in original)/n
        b = sum(r[-1] for r in new)/n
        by_date[tag] = a+b, low/n, high/n, activity/n, a, b
        print(tag, "n O E win loss", *counts(cases), "added", len(new),
              "old terms recomputed differently", changes, "gain min max activity kept added",
              *(round(x, 7) for x in by_date[tag]))
        if show:
            for p, y, h, k, g in cases:
                print("case", tag, p.previous, p.line, p.first/MS, p.second/MS, p.distance/MS,
                      y, h, k, f"{g:.10f}")
    print("Equal dates gain min max activity kept added",
          *(round(fmean(v), 7) for v in zip(*by_date.values())))
    for name, cases in [("kept", kept), ("added", added), ("all", kept + added)]:
        print(name, "n O E win loss", *counts(cases))
    print("Omit date: nominal, minimum 15 ms")
    for t in panel:
        print(t, *(round(fmean(by_date[u][i] for u in panel if u != t), 7) for i in (0, 1)))
    for clock in (0, 1):
        for mode in ("past", "lead"):
            dates = [totals[tag, clock, mode] for tag in panel if totals[tag, clock, mode]]
            cases = [r for date in dates for r in date]
            print("Paired", "AB"[clock], mode, "n O E win loss", *counts(cases),
                  "dates varying", sum(any(0 < r[2] < r[3] for r in d) for d in dates),
                  "gain", round(fmean(fmean(r[-1] for r in d) for d in dates), 7)
                  if dates else "NA")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    parser.add_argument("--cases", action="store_true", help="show every rescored pause and link")
    args = parser.parse_args()
    matches = []
    calls, unsafe = inventory(read(args.root), matches)
    tags = defaultdict(list)
    for c in calls:
        tags[c.tag].append(c)
    linked = counterparts(matches)
    if args.cases:
        for i, c in sorted(linked.items()):
            if i < c.line:
                print("link", i, c.line)
    own = wearer_pauses(tags, unsafe - linked.keys())
    for panel in (DEV, LATER):
        print("Panel", panel)
        report(panel, tags, unsafe, linked, own, args.cases)


if __name__ == "__main__":
    main()
