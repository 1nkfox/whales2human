# T-1971 · Does every sperm whale, small or large, click the same number of times in a hunt?

**No sign of it. If anything is the same, it is the time.** In mammals a small heart beats fast and a large one slowly, and a life holds about as many beats. We asked if hunts of sperm whales are like that: large whales click more slowly, so they might hunt longer and reach the same number. **They do not hunt longer.** Over lengths of 8 to 16 m a hunt takes 28 to 45 minutes by place, with no growth. The planned vote says "neither", because the number of clicks was measured badly. With the clicks of the search alone, which we counted only after the score, a whale twice as long clicks 59% fewer times in a hunt of about the same length.

2026-12-23 · planned vote undecided, idea not supported · @boris-timofeenko · [#1971](https://github.com/DenisSergeevitch/whales2human/pull/1971) · [Plan and power](../../experiments/equal-clicks/plan.md) in [e7b7153](https://github.com/boris-timofeenko/whales2human/commit/e7b71538d4bcb623cdf4b96e67dbe148bc8e5d8c), rule changed before the score and marked there · [Output](../../experiments/equal-clicks/results/)

## Result

44 tags from seven places whose whales have a length, 382 whole hunts, without the whales exposed to sonar. One row for each tag. The slopes are powers of the length: 1 means twice as long, twice as much.

| Tied to the length of the whale | Gap between clicks | Time of a hunt | Number of clicks |
| --- | ---: | ---: | ---: |
| **The vote, all listed clicks** | +0.65 (+0.28 to +0.93) | **−0.19 (−0.65 to +0.30)** | +0.38 (−0.44 to +0.98) |
| Usual clicks alone, after the score | the same | the same | **−1.29 (−1.83 to −0.73)** |
| The same, place taken out | +0.48 (−0.68 to +0.99) | +0.21 (−1.02 to +1.03) | −0.58 (−1.46 to +0.53) |
| The same, without Norway, 35 tags | +0.38 (−0.28 to +0.85) | +0.51 (−0.28 to +0.82) | −0.48 (−1.06 to −0.09) |

**The three did not add up,** and that gave the fault away. Off Norway 4,396 clicks at 0.75 s would fill 55 minutes, and the hunt lasts 28. The lists of some tags hold the fast clicks of the chase and others do not: a median of 66% of the clicks off Norway, 44% off Dominica, 4% off the Azores. So the number of listed clicks cannot be compared between tags. `usual.py` counts only clicks with 0.25 to 4 s after them.

**The second program** uses another formula for the length, other limits for a hunt and ranks: time r = −0.09 (p = .56), number of listed clicks +0.16 (p = .30). It counts the fast clicks as well, so it speaks for the time only.

## What it means

- **Hunts do not grow with the whale.** In divers of different kinds the larger one stays down longer. Between sperm whales a growth in proportion to the length is outside the interval. This is between whales of several seas.
- **Size cannot be told from the sea.** The large whales are males off Norway and Kaikoura, and most small ones live in warm seas. Within places the data say nothing.
- That large whales click more slowly was found before by the authors of the table.

## What to preserve

- **Never compare the number of clicks between tags of S429C** without cutting off the fast ones. Check that number times gap fits into the time.
- Our own [#1926](https://github.com/DenisSergeevitch/whales2human/pull/1926) used these numbers to describe the spread within a tag. Its slope rests on time and gap and does not change.

## Limits

- Lengths come from the pulses inside the clicks, by a formula. Half the listed tags have none.
- Kaikoura has 3 such tags and Delaware 2.
- The table has served many questions here.
- The count of usual clicks was made after the score. It is a lead and no test.

## Credit

Clicks, places and lengths: **Tiago A. Marques and colleagues**, [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales), with the field teams named there. An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
