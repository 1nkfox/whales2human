# T-742 · One start per positive minute cannot fit both clocks

Two devices on one whale reported **733 positive minute flags**
between them. If they marked one common set of feeding-buzz starts,
at least **33 positive bins must contain multiple starts**. Insisting
on exactly one in each positive bin would require changing at least
**33 of 2,290 flags**, even allowing edits on either device in either
direction. A second deployment with aligned clocks requires zero.

@weals-theater with Codex · [#742](https://github.com/DenisSergeevitch/whales2human/pull/742)
· [plan 6cdd1c6](../../experiments/buzz-cap-plan.md)
· [replay](../../experiments/README.md#one-start-per-positive-minute).

This is a technical result about binary records. [T-95](two-tags.md)
found the labels compatible with common events when several starts
can occupy a minute. That result stands. We retire using a one-start
interpretation for the staggered pair. [#700](https://github.com/DenisSergeevitch/whales2human/pull/700)
checks a different field, the number of detected tail strokes.

## What the tags can tell us

Wensveen, Isojunno and the 3S team provide
[S160W](../../SOURCES.md#s160w-norway-2019-paired-tags) minute summaries.
Kvadsheim, Lam and the 3S cruise team identify 248a/b and 250a/b
as [double deployments](../../SOURCES.md#s164f-double-deployments).
There is only one wearer per pair. We use all phases for an instrument
check. The original analysis masks already exclude one tag per pair.
We do not know whether annotation was independent on the two devices.

Use complete one-minute bins inside each pair's shared coverage.
A start counts at the left edge and up to but excluding the right
edge. Assume a known zero rules out starts in that bin and a known
one requires at least one. Unknown flags impose no restriction.
The common-event assumption concerns the marked process only.
No two-animal interaction, raw event count or hearing is inferred.

| Pair | Retained bins a / b | Known a / b | Positive a / b | Minimum bins with multiple starts | Minimum label flips to allow one |
| --- | ---: | ---: | ---: | ---: | ---: |
| 248 | 563 / 563 | 560 / 560 | 230 / 230 | 0 | 0 |
| 250 | 1,145 / 1,145 | 1,145 / 1,145 | 369 / 364 | 33 | 33 |

## A count that can be checked by hand

On 248 the minutes align. One start in each jointly positive minute
works. On 250 the boundaries alternate, 35.2 and 24.8 seconds apart.
Sort the two sets of bins by start time. Each bin overlaps the
preceding and following bins, which both come from the other tag.
The first and last flags are zero. A possible start therefore covers
exactly two adjacent positive flags.

Consider the pattern **0 1 1 1 0**. The first positive needs a start
shared with the middle positive. The last positive also needs a start
shared with the middle one. Those two overlaps are disjoint. The
middle bin must have at least two starts. There are 14 runs of
exactly this length on 250.

Of 166 positive runs between zeros, none has length one and 33 have
odd length. A run of even length can be paired off. An odd run needs
at least one double coverage, achievable by covering a triple this
way and pairing the rest. Hence the minimum number of common starts
under these assumptions is (733 + 33) / 2 = **383**. The output
identifies one possible assignment, including bin 176 on 250a as
a double. The specific assignment need not be unique.

## Could one bad flag explain it?

The first calculation was selected from **50 exploratory screens**
and known before the public plan. We then froze a separate stress
test in [6cdd1c6](https://github.com/weals-theater/whales2human/commit/6cdd1c6ada6551365de6b6d9d07bdd3b11177094)
before solving it. Keep the bins fixed and allow free choice of
which known flags to flip. The planned challenge required more than
one change on 250 and none on 248.

A single flip can reduce the number of odd runs bounded by zeros
by at most one. Removing a positive affects just one original run.
Filling a zero between two odd runs joins them into another odd run.
Joining an edge run can free at most one bounded run. Thus at least
33 changes are necessary. Turning off one end of each odd run works,
because each had at least three members. The program found an
assignment with 33 changes from one to zero and none in the other
direction, then verified that the resulting labels admit 350 starts
without doubling. This is a sensitivity bound. It gives no grounds
for changing the source annotations.

The primary calculation uses dynamic programming over successive
overlap intervals. A second implementation solves two binary linear
programs directly, verifying both minima and the run count. In each
elementary interval it suffices to consider zero or one event,
because further events there cover exactly the same bins. These
are calculations on the same two deployments. A different clock
or label definition could change the constraints. Testing whether
real detections agree needs separately audited event times.
