#!/usr/bin/env python3
"""After review: the T-978 ceiling with each exchange counted once.

Written after the frozen run. Review of T-1002 by @siriusfreak showed that
some recordings on the development dates are the same exchange heard on two
tags. The T-978 census counted the cue-listener pairs of both views. This
script finds those recordings and recounts the pairs and the pooled minimum
detectable risk ratio with one view per exchange.

Page: experiments/listener-ceiling.md
"""
from __future__ import annotations

import argparse
import itertools
import pathlib
import sys
from bisect import bisect_left
from collections import Counter

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import listener_ceiling as lc  # noqa: E402

TOLERANCE = 0.1
MIN_SHARE = 0.8
MIN_CODAS = 5      # shorter recordings cannot be matched reliably and are left alone
PRIOR, HORIZON = 2, 10.0


def offset_and_matches(ta, tb):
    votes = Counter(round(y - x, 1) for x in ta for y in tb)
    guess = votes.most_common(1)[0][0]
    close = sorted(y - x for x in ta for y in tb if abs((y - x) - guess) <= 0.25)
    offset = close[len(close) // 2]
    hit = 0
    for x in ta:
        i = bisect_left(tb, x + offset)
        if any(0 <= j < len(tb) and abs(tb[j] - x - offset) <= TOLERANCE for j in (i - 1, i)):
            hit += 1
    return offset, hit


def pairs(recs):
    opps, _ = lc.census(recs, PRIOR, HORIZON)
    return [o for o in opps if o[0] in lc.DEVELOPMENT]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--dialogues", required=True, help="path to sperm-whale-dialogues.csv (S01)")
    args = ap.parse_args()
    recs = lc.load(pathlib.Path(args.dialogues), True)
    print("AFTER REVIEW. Written after the frozen run; the frozen numbers are unchanged.\n")
    dev = {k: v for k, v in recs.items()
           if lc.DATES.get(v[0]["tag"]) in lc.DEVELOPMENT and len({c["role"] for c in v}) >= 2}
    own = {k: len(pairs({k: v})) for k, v in dev.items()}
    carrying = sorted(k for k, n in own.items() if n and len(dev[k]) >= MIN_CODAS)
    groups = []
    for a, b in itertools.combinations(carrying, 2):
        if lc.DATES[dev[a][0]["tag"]] != lc.DATES[dev[b][0]["tag"]] or dev[a][0]["tag"] == dev[b][0]["tag"]:
            continue
        ta, tb = [c["start"] for c in dev[a]], [c["start"] for c in dev[b]]
        offset, hit = offset_and_matches(ta, tb)
        if hit / min(len(ta), len(tb)) >= MIN_SHARE:
            groups.append((a, b, offset, hit, min(len(ta), len(tb))))
    print("1. Recordings carrying cue-listener pairs that are two views of one exchange")
    for a, b, offset, hit, shorter in groups:
        print(f"   {a} ({own[a]} pairs) and {b} ({own[b]} pairs): offset {offset:+.2f} s, "
              f"{hit} of {shorter} onsets within {TOLERANCE} s")
    total = len(pairs(recs))
    low = total - sum(max(own[a], own[b]) for a, b, *_ in groups)
    high = total - sum(min(own[a], own[b]) for a, b, *_ in groups)
    print(f"   {len(groups)} groups")

    base = lc.baseline(recs, HORIZON)
    hit = sum(h for d, (h, n) in base.items() if d in lc.DEVELOPMENT)
    n = sum(n for d, (h, n) in base.items() if d in lc.DEVELOPMENT)
    rate = hit / n
    print("\n2. Pooled ceiling, primary setting (2 prior codas, 10 s), frozen baseline")
    print(f"   first report: {total} pairs, baseline {rate:.1%}, "
          f"minimum detectable risk ratio {lc.minimum_detectable(total, rate):.2f}x")
    for label, count in (("keeping the richer view", high), ("keeping the poorer view", low)):
        print(f"   one view per exchange, {label}: {count} pairs, "
              f"{lc.minimum_detectable(count, rate):.2f}x; at a 5% baseline "
              f"{lc.minimum_detectable(count, 0.05):.2f}x")
    by_date = Counter(lc.DATES[dev[a][0]["tag"]] for a, *_ in groups)
    print("   groups by date: " + ", ".join(f"{d} {k}" for d, k in sorted(by_date.items())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
