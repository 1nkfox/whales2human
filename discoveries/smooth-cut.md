# Why rotating the gaps can change the W01 score

A long gap near the end of an annotated call often has at most two clicks
after it. In [#306](closing-gap-order.md), shifting the observed gaps in
circular order made this much less common. A rotation also changes where
two very different gap lengths meet. Can we recover the score by keeping
successive gaps as similar as possible?

**On the 70 selected Dominica calls, the smoothest cut put every suffix
back in its recorded position.** It recovered all 68 successes and both
misses. That makes the uniform comparison sensitive to continuity.
[W01](closing.md) makes a forecast while the call is unfolding. This
control sees the completed call, including the last gap. It cannot be
used to forecast when a whale will stop.

## What changes when the endpoint moves?

Keep the first eight intervals and wrap the rest into a circle. Cutting
an edge from gap a to gap b removes the jump |a − b| and creates the
jump |gap eight − b|. Choose the smallest difference between the added
and removed jumps. That minimizes the sum of absolute successive changes
over the entire list. All other terms cancel. The rule uses no 100 ms
threshold in **choosing** the cut. Selection of calls still uses that
threshold. Average outcomes of tied choices.

[Plan](../experiments/smooth-cut-plan.md) · [Replay](../experiments/README.md#a-smooth-cut-in-the-w01-comparison)
· [Sharma et al., S01](../SOURCES.md#s01-dominica-dialogues). We knew
the published scores and misses. The local plan preceded our calculations
and was mirrored as the first PR commit afterward. This is exploratory.

## Which calls qualify?

Use the same rapid opening and cross-tag exclusion as W01. Of 115 eligible
calls on the development dates, two triggered at click nine, 41 never
triggered and two had fixed outcomes even with unrestricted shuffling.
That leaves 70 on five of seven dates. The six already scored later dates
give 28 eligible, one at nine, 11 without a trigger, zero forced and 16
scored on four dates. Only dates with scored calls enter the means.

| Choice of cut | Development hits / 70 | Later hits / 16 |
| --- | ---: | ---: |
| Recorded | 68 | 15 |
| Every rotation equally likely | 11.95666 expected | 3.22224 expected |
| Smoothest | 68 | 15 |
| Smallest jump from gap eight alone | 43 | 7 |
| Roughest | 0 | 1 |

The planned target was half the difference between observed and uniform,
including after each date omission. Equal-date rates were 97.28% against
16.72% and 91.67% against 18.73%. Smooth recovered 100% of the difference
in each group and every omission. Removing 2 March 2015 alone drops
40 calls and leaves 29/30 versus 4.64266 expected. S01 lines 477, 1844
and 3056 (header line one) still miss. The method preserves their cuts
even though they have more than two clicks left at the first crossing.

We replayed [the original revision](https://github.com/YuryFilipovich/whales2human/commit/2d6f5c6da2a9fc0c1ba381a12c107a89b27d7fbf)
byte for byte on Dominica. A separate implementation parsed integer
intervals directly and explicitly summed every rotated list. It agrees
with the edge calculation and the original denominators. The independent
checker initially mislabeled 2016 tags as 2015. Correcting the calendar
changed two printed dates and no estimates.

## Where does it break?

The filter alone cannot force recovery. After eight 52 ms gaps, try a
suffix of 110, 50, 52, 54 ms. The observed cut misses. The smoothest cut
moves 110 ms to the end and succeeds. This constructed check runs in the
script.

After seeing the results we tried simpler rules. Cutting at the largest
downward step in the circle recovered every recorded cut too. Putting
the longest gap last recovered only 67/70 and 15/16 cuts. Among suffixes
of at least four gaps **without** a trigger, smooth recovered 2/6 and 5/6.
These post hoc checks limit the claim to the selected cases.

The circle contains a jump from the end back to the beginning that need
never have occurred in the water. This analysis cannot distinguish
annotation boundaries from natural slowing, verify callers, identify a
listener or generalize to the Pacific. Dates can share animals. The next
test needs boundaries marked independently on continuous audio, with
the analyst blind to the rule and with no-trigger examples retained.
