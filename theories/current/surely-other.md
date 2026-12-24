# T-NNNN · Is the "other" whale only the same whale, read wrongly? Not all of it, the size stays open

**At the entrance of the Gulf of Maine an earlier whale foretells the pace of clicks of a later one a little. We tried to explain this away: perhaps the two are one whale, read as two. That fails for the whales we can check best. Where both whales were heard side by side, so that they are surely two, the link is as strong: +0.37 (0.14 to 0.57), against +0.30 for all.**

**The verdict of our plan is still "undecided".** Misread whales may make about a third to two fifths of the +0.30, and by the upper end of the interval a little more than half.

Owner @solucas1, with Claude Code agents. This is an audit of [#2310](https://github.com/DenisSergeevitch/whales2human/pull/2310) and [#2311](https://github.com/DenisSergeevitch/whales2human/pull/2311) by @abarsegov, on their tables. Same recordings, no new whales. [Plan](../../experiments/surely-other/plan.md), its second version in 7e2f7014b before any score. [Program](../../experiments/surely-other/other.py), [output](../../experiments/surely-other/score.txt).

## The doubt

A click of a sperm whale is a series of pulses. Their spacing grows with the body, so #2310 takes two spacings for two whales. By that rule another whale's pace 12 to 90 minutes earlier foretells a whale's pace by itself, +0.30 where 1 is a perfect forecast. Its own earlier pace gives +0.68, and beside it the other whale adds nothing. #2310 says so, and we do not question it.

But a whale might show one spacing from the front and another from the side. Then one whale that turned would count as two, and its own steady pace would look like a link between whales. Both pages name this doubt and leave it open.

## The test

Take an earlier whale A and a later whale B. If A's spacing is heard again beside B, or B's spacing beside A, then both were there and B is not A read wrongly. We call such a pair **anchored**. A misread whale can hide only among the others. It would betray itself there by its direction, since a whale heard again is mostly still on nearly the same bearing.

| | Anchored, both heard | Not anchored |
| --- | ---: | ---: |
| Pairs | 510 | 1,005 |
| Less than 12 degrees apart | 17.5% (12.0 to 22.2) | 24.3% (20.6 to 28.1) |
| **Earlier whale foretells the pace** | **+0.37 (0.14 to 0.57)** | **+0.25 (0.11 to 0.37)** |

For comparison, 15.8% of whales one to three days apart are that close, and about 84% of true returns of one whale.

- **Some whales may be misread.** The pairs without an anchor are closer in direction, by 7 points. That makes 10 to 12% of them one whale, 18% by the upper ends. Whales that keep company closely would look the same, so this is no proof of misreading.
- **They do not make the finding.** Such a share makes a link of +0.10 to +0.12, up to +0.17, of the +0.30.
- **If misreading made the link, it would sit in the pairs without an anchor.** It does not: they have 0.12 less, not more (-0.33 to +0.09).

**By the plan:** *refuted* needed at least half of the +0.30 from misreading, by the lower end (it is +0.03). *Survives* needed at most a quarter, by the upper end (it is +0.17). Neither holds, so *undecided*, also without the date with most anchored pairs.

## Tried to break it

After the score, no vote ([output](../../experiments/surely-other/after.txt)):

- **Whales of other days in A's place** give the anchored whales -0.05, and never as much as the real ones in 4,000 draws.
- **One whale heard as two at the same time**, on two bearings, would make a false anchor. With the anchor 12 degrees or more from its partner the link is +0.30 (0.05 to 0.53). With A and B themselves 12 degrees or more apart it is +0.34 (0.10 to 0.56).
- **No single date** carries it: +0.33 to +0.44 with one left out.
- **The worst case for the finding.** If one whale returns to its bearing only as often as all pairs of one spacing (59%), misreading makes +0.15 to +0.18, up to +0.26. With all of +0.18 taken off, +0.18 (0.03 to 0.32) is left.

Named in the plan, no vote:

- 6 degrees, 25 degrees, other lags, one pair for each whale, only pairs that could have an anchor: 7 to 22% of the pairs without an anchor may be one whale, 29% by the highest upper end.
- **The two test seasons alone are too few:** anchored +0.29 (-0.18 to +0.71), 164 pairs. The firm number needs 2022, the season in which @abarsegov developed the rule.
- **Inside the Gulf** another whale foretells nothing, anchored or not (+0.02 and +0.02), as #2310 found.
- With 25 degrees, and inside the Gulf, the share of true returns comes out above 100%. The formula is too rough there, and these shares should not be used.

**A whale lost and found.** In 72 cases a track ended and another began a minute or more later on nearly the same bearing. 55 have one spacing, 7 have two, 10 cannot be told. Of 24 such cases at 6 to 25 degrees, mostly other whales, none has one spacing. So over minutes the reading is steady. This says nothing about a whale that has turned.

## What it does not show

- **How the test can fail.** On made-up worlds it finds misreading in 99% if that makes three quarters of the finding, but in 35% if it makes half. If a third of the anchored companions also keep close, it finds none. A true finding is cleared in only 45% ([output](../../experiments/surely-other/gates.txt)).
- **An anchor is not a name.** At one to three days 7% of pairs have one by chance, against 34% here. So about a fifth of the anchors may be a third whale with a like spacing.
- **No contact.** Two whales that hunt in one place at one hour may click alike without hearing each other. Nothing here is about listening.
- **The course of #2311** was not scored.

**What would decide it:** one male followed while it turns, by a tag or on a recorder that runs without gaps, with the spacing read from each side. We found no track that turns by 20 degrees around these recorders.

[Commands](../../experiments/README.md#surely-another-whale) · [Sources](../../SOURCES.md#s-aeon-aeon-recordings)
