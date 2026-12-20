# F04 · The dive-state test missed its target

On the early Dominica dates, the type of call a tagged whale made varied strongly between descent, ascent and time near the surface. We wrote down a test before looking at six later dates. **The result on those dates failed the rule we set.**

| Sample | Calls / episodes | Association in bits | Shuffled episodes | Two-sided p |
| --- | ---: | ---: | ---: | ---: |
| Seven development dates | 1,043 / 77 | 0.404 | 0.065 ± 0.023 | 0.0005 |
| Six later dates | 249 / 26 | 0.201 | 0.075 ± 0.050 | 0.0265 |

We measured how much knowing the call type reduced uncertainty about dive state, using mutual information. The planned requirement was at least 0.10 bits above the shuffle average **and** a two-sided p below 0.01. The later excess cleared the first threshold, around 0.127 bits before rounding the displayed components. The second threshold failed. We retain both decisions.

## What was held fixed

- [Sharma et al. data](../../SOURCES.md#s01-dominica-dialogues) and [Jacobs et al. tag records](../../SOURCES.md#s06-depth-and-posture). The test used the six dialogue dates from 1 April 2015 onward. Exclude both copies of a call attributed to two tag carriers under a consistent cross-tag time offset.
- Smooth depth over five seconds. A foraging dive crosses 20 m and reaches at least 300 m. Split at the deepest point. Pool other times as surface or shallow.
- One episode is a descent, an ascent or a surface bout with at most 60 seconds between the wearer's annotated calls. Pool types represented fewer than 20 times in each set. Reassign whole episode states within each tag 2,000 times, seed zero.

The later sample was smaller and whales differed in the types they used while descending. The result remains compatible with a weaker relationship. It does not justify a general dive code. Changing the cutoff after seeing the six dates would defeat the test.

This page preserves an earlier one-time holdout evaluation. Its original fitting pipeline is outside this release. The [five-click forecast](../../discoveries/dive.md) uses another outcome and development data. It cannot rescue this test.
