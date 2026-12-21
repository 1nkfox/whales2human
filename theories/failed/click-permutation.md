# T-603 · Can two receivers recognize the same four clicks?

**The pattern of delays inside each click recovered 2 of 19 complete
orders.** Relative level recovered three. Of 76 individual positions,
the delay method matched 20, close to the 19 expected from random
ordering. Neither exact hit had just one tag crediting its wearer.

To isolate differences between neighboring clicks, every decoy
in the primary task comes from the **same recorded opening**. We
give the matcher two groups of four snippets and ask which snippet
on tag B corresponds to each on tag A. The recording pair is known.
The matcher gets no clock times, gaps, role labels or ordering cues
other than what the waveforms themselves contain.

[Plan](https://github.com/weals-theater/whales2human/blob/11379d215e0a6ed88a5343083f8adf163c60dc2f/experiments/click-permutation-plan.md)
· [Replay](../../experiments/README.md#click-permutation)
· [Gubnitsky et al., S04](../../SOURCES.md#s04-may-recordings)

## What changed from earlier work?

[#202](sensor-shape.md) compared different calls, #293 compared
spectral order and [#517](https://github.com/DenisSergeevitch/whales2human/pull/517)
ranked fifth clicks across calls. [#587](https://github.com/DenisSergeevitch/whales2human/pull/587)
and #589 used one receiver at a time. A delay between pulses
inside a click might recur across two receivers even if the main
waveform changes. It might also remain much the same throughout a
call, making the four clicks hard to distinguish. This is an offline
measurement test, with no inference about behavior or individual identity.

We reused one date, 20 May 2018, and the timing joins known from
[#534](https://github.com/DenisSergeevitch/whales2human/pull/534).
The two windows share a date and devices. There is no fitting or
independent biological replication. Of 675 rows on 21 sheets, 671
have at least four clicks. We found 25 possible links across tags
with equal counts and gaps within 2 ms. Six had competing matches.
All 19 mutually unique links passed a clock check requiring at
least four in the window and a start offset within 15 ms of the
median of the others. No audio abstentions. Counts refer to
candidate links, not confirmed emissions.

## Hide the order after the timing join

For the first four clicks, take the largest deviation from the local
mean within ±2 ms of each mark on the 60 kHz recording. Use a 12 ms
segment starting 2 ms before that peak. Remove its mean and scale
to unit length. Compare a snippet to delayed versions of itself at
lags from 2 to just below 8 ms. Take the largest absolute correlation
in each 0.1 ms bin. Normalize these 60 numbers to unit length. Of
24 assignments, choose the one maximizing total similarity (sum
of four dot products). A tie within 1e−9 is a miss.

Compare to aligning the short pulse shapes directly, comparing the
six pairwise shape similarities within each tag, or matching log
peak levels after centering on each group of four. The shape scores
use ±1 ms snippets, absolute normalized correlation and shifts up
to ±0.25 ms. All four methods use the same marks.

| File window A/B | Orders | Delay pattern | Direct shape | Within-tag shape comparisons | Level |
| --- | ---: | ---: | ---: | ---: | ---: |
| 15/19 | 9 | 1 | 1 | 1 | 1 |
| 16/21 | 10 | 1 | 0 | 2 | 2 |
| Both | 19 | 2 | 1 | 3 | 3 |
| Unclipped only | 11 | 2 | 1 | 2 | 3 |
| Individual positions | 76 | 20 | 25 | 26 | 30 |

The rule needed ≥25% exact in each window and more exact than
each rival. Both windows failed. Deleting one link leaves one or
two exact hits versus two or three for level. Across all nonzero
rotations of whole B series in A onset order, preserving position
but breaking the call match, the delay rule averaged 0.375 and
1.222 exact orders respectively, against one and one. Real calls
can share position effects. The uniform reference is 1/24 per order.

The two hits were 15/19 rows 2/2 and 16/21 rows 13/10, header
counted as row 1. In 15/19 the delay match reversed all four
positions for rows 3/3. In 16/21 it did the same for rows 17/13.
In the first case level ranked the correct assignment second, in
the second it ranked it fourth. The script prints every assignment
and rank. Using only the seven #202 sheets restores three contested
links, including one clipped hit, for 3/22 against 1, 4 and 3.

Eight links had a sample at ≥.999 of full scale in the screening
windows. No other mark was within 15 ms of the scored marks, and
none of the 152 peaks fell below three times the preceding noise
SD. The strict and unclipped screens therefore agree. This is
consistent with the absence of a natural close-versus-far contrast
on the paired May calls in [#602](https://github.com/DenisSergeevitch/whales2human/pull/602).
That study also added a competing arrival. We use the field audio
unchanged and cannot exclude unmarked interference.

## Would a fixed difference between recording paths explain the misses?

[Post hoc plan](https://github.com/weals-theater/whales2human/blob/3aac21ca56d34ee1990a9b73cd82ef4ea4ed057c/experiments/click-permutation-path.md).
If each device records the source through a different fixed linear
filter, cross-convolving A's first click with B's second should
give the same result as convolving A's second with B's first. Each
product then contains both source pulses and both filters. We
compare all six such products per assignment, allowing ±0.25 ms
alignment. The score is the sum of six absolute normalized correlations.

| Input | 15/19 exact | 16/21 exact | Positions correct |
| --- | ---: | ---: | ---: |
| Short snippet | 0/9 | 0/10 | 23/76 |
| 12 ms snippet | 4/9 | 0/10 | 34/76 |
| 12 ms, unclipped | 3/4 | 0/7 | 23/44 |

In a control replacing B by a filtered copy of A, all 19 orders
were recovered in each length. The true sums were within 2 × 10⁻¹⁵
of six. Cropping the synthetic tail still gave all 19. That checks
a known noiseless transform of one view. It does not model waveforms
truncated before filtering, noise or different source directions.

On the recordings the four long-window wins led the next assignment
by just .0049–.0295 on a six-point scale. The false rotations averaged
0.5 and 0.89 wins in the two windows. Removing 15/19 links 7/7 and
13/10, which touch the disputed intervals of
[#485](https://github.com/DenisSergeevitch/whales2human/pull/485),
leaves 3/7 vs 0/10 for the long-window test and 2/17 overall for
the original lag test. The disputed fifth mark itself is outside
the scored four.

## Who got the credit?

[Further check after the window difference](https://github.com/weals-theater/whales2human/blob/456eadc7e1b4f94475e7ab48b4fe6ee906233696/experiments/click-permutation-path.md#why-the-two-windows-might-differ).
The two exact lag matches have **neither** tag crediting its wearer
in the first window and **both** in the second. Requiring exactly
one credit leaves 0/8 for the delay pattern and 2/8 for the long
convolution, both successes in the first window.

| Window | Ordered focal flags | Links | Delay hits | Long convolution hits | Long hits on false pairs with same flags |
| --- | --- | ---: | ---: | ---: | ---: |
| 15/19 | 00 | 2 | 1 | 1 | 0/2 |
| 15/19 | 01 | 2 | 0 | 1 | 0/2 |
| 15/19 | 10 | 2 | 0 | 1 | 0/2 |
| 15/19 | 11 | 3 | 0 | 1 | 0/6 |
| 16/21 | 01 | 3 | 0 | 0 | 1/6 |
| 16/21 | 10 | 1 | 0 | 0 | No rival |
| 16/21 | 11 | 6 | 1 | 0 | 2/30 |

Each false pair recombines A and B from different links in that
row of the table. Their number overstates independent information.
Flags cannot establish geometry. Changes of orientation, multipath,
weak differences between successive clicks and annotation errors
could all impair recovery. This failure does not exclude a stable
caller cue shared by many clicks. For that question, compare calls
from known animals on independently located receivers across days.

@weals-theater with OpenAI Codex · [#603](https://github.com/DenisSergeevitch/whales2human/pull/603).
Codex implemented the tests. An independent computational check
used libsndfile, scalar gap comparisons, FFT correlations and
explicit enumeration. The first check accidentally included
same-tag pairs by matching the text `a_` in `Coda_`. After fixing
the tag prefix in that check, all primary and seven-sheet ranks
and position totals agreed, as did the two path scores' ranks
and position totals on all 19 links. The main code was unchanged.
