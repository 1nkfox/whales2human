# T-2671 · Is the "other" whale only the same whale, read wrongly? Undecided, but where both were heard the link is not weaker

At the entrance of the Gulf of Maine an earlier whale foretells the pace of clicks of a later, different one a little: +0.30 (0.15 to 0.43), where 1 is a perfect forecast. We tried to explain this away: perhaps the two are one whale, read as two.

- **By our plan the answer is "undecided".** Misread whales may make about a third to two fifths of the +0.30, by the upper end of the interval a little more than half.
- **Where the other whale was heard as well, so that they are most likely two, the link is not weaker:** +0.37 (0.14 to 0.57), against +0.25 where it was not. This rests mostly on one season, 2022.
- **Found on the way, after the score: the hour of the day and loudness carry part of the link.** With both taken out +0.18 (0.03 to 0.33) is left, and for the whales above +0.19 (-0.08 to +0.42), no longer sure.

Owner @solucas1, with Claude Code agents. [#2671](https://github.com/DenisSergeevitch/whales2human/pull/2671). This is an audit of [#2310](https://github.com/DenisSergeevitch/whales2human/pull/2310) and [#2311](https://github.com/DenisSergeevitch/whales2human/pull/2311) by @abarsegov, on their tables. Same recordings, no new whales. A separate agent (Fable 5.2) recounted the main numbers with its own program from the plan and corrected this page before it was published. [Plan](../../experiments/surely-other/plan.md), its second version in 7e2f7014b before any score. [Program](../../experiments/surely-other/other.py), [output](../../experiments/surely-other/score.txt).

## The doubt

A click of a sperm whale is a series of pulses. Their spacing grows with the body, so #2310 takes two spacings for two whales. By that rule another whale's pace 12 to 90 minutes earlier foretells a whale's pace by itself, +0.30 where 1 is a perfect forecast. Its own earlier pace gives +0.68, and beside it no gain from the other whale is seen (a share up to about 0.15 stays possible, says #2310). We do not question that.

But a whale might show one spacing from the front and another from the side. Then one whale that turned would count as two, and its own steady pace would look like a link between whales. Both pages name this doubt and leave it open. The closest checks: reading a track from every other click gives the same spacing in 99.8% (#2310, which says that this does not test a turned whale), and inside the Gulf surely different whales of one recording share a course (#2311). That is about course and not pace.

## The test

Take an earlier whale A and a later whale B. If A's spacing is heard again beside B, or B's spacing beside A, then most likely both were there and B is not A read wrongly. We call such a pair **anchored**. A misread whale can hide only among the others. It would betray itself there by its direction, since a whale heard again is mostly still on nearly the same bearing.

| | Anchored, both spacings heard | Not anchored |
| --- | ---: | ---: |
| Pairs | 510 | 1,005 |
| Less than 12 degrees apart | 17.5% (12.0 to 22.2) | 24.3% (20.6 to 28.1) |
| **Earlier whale foretells the pace** | **+0.37 (0.14 to 0.57)** | **+0.25 (0.11 to 0.37)** |

For comparison, 15.8% of whales one to three days apart are that close, and about 84% of true returns of one whale.

- **Some whales may be misread.** The pairs without an anchor are closer in direction, by 7 points. That makes 10 to 12% of them one whale, 18% by the upper ends. Whales that keep company closely would look the same, so this is no proof of misreading.
- **They are too few to make all of the link.** Such a share makes a link of +0.10 to +0.12, up to +0.17, of the +0.30.
- **If misreading made the link, it would sit in the pairs without an anchor.** They have 0.12 less, not more, but the interval is wide (-0.33 to +0.09).

**By the plan:** *refuted* needed at least half of the +0.30 from misreading, by the lower end (it is +0.03). *Survives* needed at most a quarter, by the upper end (it is +0.17). Neither holds, so *undecided*, also without the date with most anchored pairs.

## Tried to break it

After the score, no vote ([output](../../experiments/surely-other/after.txt)):

- **One whale heard as two at the same time**, on two bearings, would make a false anchor. With the anchor 12 degrees or more from its partner the link is +0.30 (0.05 to 0.53). With A and B themselves 12 degrees or more apart it is +0.34 (0.10 to 0.56).
- **No single date** carries it: +0.33 to +0.44 with one left out.
- **One season nearly does.** Anchored pairs give +0.42 (0.21 to 0.60) in 2022, +0.02 (-0.38 to +0.92) in 2023 and +0.49 (-0.31 to +0.83) in 2024 to 2025. In 2022 @abarsegov developed the rule. The two later seasons have 164 anchored pairs, too few to repeat it.
- **The worst case for the finding.** If one whale returns to its bearing only as often as all pairs of one spacing (59%), misreading makes +0.15 to +0.18, up to +0.26. With all of +0.18 taken off, +0.12 (-0.05 to +0.27) is left, no longer sure.

**The hour of the day, a second rival that we had not planned.** Whales one to three days apart are a little alike in pace at the same time of day, +0.09 (-0.02 to +0.19), and unlike at opposite times, -0.23 (-0.34 to -0.12). So the pace has a daily rhythm here, and two whales within 90 minutes share the hour.

| Slope on another whale's earlier pace | Anchored | All |
| --- | ---: | ---: |
| As planned | +0.37 (0.14 to 0.57) | +0.30 (0.15 to 0.43) |
| Without the mean of each 3 hours of the day | +0.32 (0.06 to 0.55) | +0.26 (0.10 to 0.41) |
| Without loudness and noise | +0.24 (0.00 to 0.45) | +0.22 (0.07 to 0.36) |
| Without both | +0.19 (-0.08 to +0.42) | +0.18 (0.03 to 0.33) |
| Whales of other days, same time of day, in A's place | +0.14, real +0.40 on these pairs | +0.08, real +0.33 on these pairs |

In 4,000 draws whales of other days never came up to the real ones. So the hour is a part and not all. #2310 had shown the part of loudness for all pairs. A whale that clicks slowly may also click louder, so taking loudness out may take too much.

Named in the plan, no vote:

- 6 degrees, other lags, stricter spacing or anchors, one pair for each whale, only pairs that could have an anchor, later seasons: 7 to 20% of the pairs without an anchor may be one whale, 29% by the highest upper end.
- **Inside the Gulf** another whale foretells nothing, as #2310 found: anchored +0.02 and +0.02 in the two sets of recorders, not anchored -0.13 and +0.06.
- With 25 degrees, inside the Gulf and in the later seasons alone the share of true returns comes out above 100% (103 to 135%). The formula is too rough there. The shares with 25 degrees and inside the Gulf should not be used, those of the later seasons only with care.

**A whale lost and found.** In 72 cases a track ended and another began a minute or more later on nearly the same bearing. 55 have one spacing, 7 have two, 10 cannot be told. Of 24 such cases at 6 to 25 degrees, mostly other whales, none has one spacing. The 7 are about as many as second whales on the same bearing would give. So over minutes the reading looks steady. With a silence of 30 s or less 4 of 7 are read as two, but such tracks may be two whales on one bearing. All this says nothing about a whale that has turned.

## What it does not show

- **How the test can fail.** On made-up worlds it finds misreading in 99% if that makes three quarters of the finding, but in 35% if it makes half. If a third of the anchored companions also keep close, it finds none. A true finding is cleared in only 45% ([output](../../experiments/surely-other/gates.txt)).
- **An anchor is not a name.** At one to three days 7% of pairs have one by chance, against 34% here. So about a fifth of the anchors may be a third whale with a like spacing.
- **No contact.** Two whales that hunt in one place at one hour may click alike without hearing each other.
- **The course of #2311** was not scored.

**What would decide it:** one male followed while it turns, by a tag or on a recorder that runs without gaps, with the spacing read from each side. For the link itself: a new season at the entrance, with the hour of the day and loudness taken out by a rule written first.

[Commands](../../experiments/README.md#surely-another-whale) · [Sources](../../SOURCES.md#s-aeon-aeon-recordings)
