# T02 | Following the other opening increased error

When one voice widened or shortened its second click interval, did the
returning voice do likewise? Moving halfway toward the other voice's
change raised mean absolute error by **3.615 ms** on two Dominica dates.
This exploratory test retires that rule here. [Shared rhythm](../current/shared-rhythm.md)
remains open. Unlike [#34 on tempo](https://github.com/DenisSergeevitch/whales2human/pull/34),
the target is the second gap minus the first within a call.

@TeaOwl used Codex for the [plan](../../experiments/gap-change.md)
(ff6e234), analysis and independent arithmetic check. No fitting or rule
changes after scoring. Use [Sharma et al. S01 dialogues](../../SOURCES.md#s01-dominica-dialogues)
from Project CETI and the Dominica Sperm Whale Project.

## Forecast

Take consecutive annotated starts A, B, C within REC. A and C have
local role 1 (putative wearer), B another role. Use supplied labels
without matching rhythms. A must start within five seconds before B
and finish before B. At B's third click forecast C's gap change,
conditional on the next annotated start being role 1 within five seconds
after that click. C's role and timing select outcomes only. This cannot
predict whether a whale replies. Missing marks cannot establish silence.

Repeat uses A's change. Halfway averages A and B. Rotation substitutes
the preceding eligible B within REC and B role, wrapping at the start.
It preserves local activity approximately and can use later calls, so
it is only a control. It moves 51/56 and 13/15 cues (37/42 and 10/13
with buffer). Half of A checks whether averaging helps simply by
pulling extreme changes toward even spacing.

## Mean absolute error in milliseconds

| 2015 date | Triples | Repeat | Halfway | Rotation | Half of A |
| --- | ---: | ---: | ---: | ---: | ---: |
| March 2 | 56 | 27.616 | 28.138 | 26.757 | 24.244 |
| March 26 | 15 | 12.798 | 19.506 | 21.702 | 9.514 |
| Equal dates | 71 | 20.207 | 23.822 | 24.229 | 16.879 |
| March 2, delay over 200 ms | 42 | 31.732 | 31.052 | 29.180 | 25.905 |
| March 26, delay over 200 ms | 13 | 13.458 | 21.466 | 24.323 | 10.048 |
| Equal dates with buffer | 55 | 22.595 | 26.259 | 26.752 | 17.976 |

Halfway helped on 27/56 and 9/15 triples but missed the required 1 ms
gain. Leaving either date out gives **0.522 to 6.707 ms more error**.
Even the buffered March 2 improvement loses to rotation. As a post hoc
check, omit the largest contributing REC on each day. Without sw061b003
(18 triples), March 2 gives 35.16 vs 32.94 ms. Without sw085a002_9376
(5), March 26 gives 23.25 vs 13.00 ms.

In CSV rows 1713–1715 (header is row 1), A widened by 5.2249 ms,
B by 181.6833 and C by 5.2750. Halfway missed by 88.1791 ms against
0.0501 for repeat. In rows 128–130 B shortened by 136.1667 ms while
C widened by 24.5. C started during B, so later clicks could still matter.

## Audit and limits

[Replay](../../experiments/README.md#opening-gap-change) prints every
triple, decoy and error. Only single-tag development dates enter. Other
development dates have multiple views and the six later dates are spent.
March 2 and 26 respectively have 1,284 and 436 calls across 23 and 27 REC
labels. Of 871 and 233 other-role starts, sequential exclusions were
584/119 without preceding role 1, 130/74 old or overlapping priors,
1/0 without follow-up, 50/10 different next roles, 0/0 tied or incomplete,
48/15 already started and 2/0 late. The buffer removes another 14/2.
The 71 triples use 154 and 40 distinct rows across 12 and 6 REC labels.
Triples share calls. REC labels need not represent independent encounters.

A separate decimal calculation sorted all rows by REC and onset and
scanned adjacent triples, reproducing both counts and primary errors.
No identical onset, duration and first two gaps recurred within either
date. This checks arithmetic on the same observations. Two dates cannot
establish population uncertainty. The tag clock does not give arrival
at the animal. Rounded times, echoes, attribution errors, unmarked starts,
prior movement and shared dive state remain unresolved. The buffer tests
timing sensitivity only. On new dates, localize both whales independently,
verify direct arrivals and coverage, and compare against prior movement
and the half-of-A control.
