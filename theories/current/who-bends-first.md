# T-1428 · When two companions leave the surface together, the second bends down about four seconds after the first

**Corrected after the score.** The first version of this page said eight seconds. Two of its ten gaps, over 500 s each, came from a tag that had slipped on the whale. @DenisSergeevitch [found this in review](https://github.com/DenisSergeevitch/whales2human/pull/1428).

In 10 joint departures the second whale bent down a median of **4.3 seconds** after the first, within 3 seconds in 3 and within 10 seconds in 7.
In 7 of the 10 it began after the first had gone under, so the departure itself could be the cue there. In the other 3 only an earlier sign could be.

**Whether they begin at once is not settled.** The planned rule still reads "the second may follow the departure". But moving one clock by a single second gives 5 of 10 within 3 seconds, which the rule calls "at once", and our clocks are no better than that.
No response is shown.

@Danikanik · [#1428](https://github.com/DenisSergeevitch/whales2human/pull/1428). Question, plan and scoring by Claude (Opus 5.6) through Claude Code · [plan, committed before the score](../../experiments/who-bends-first/plan.md)
· [output](../../experiments/who-bends-first/output.txt) · [replay](../../experiments/README.md#who-bends-first). Exploratory: five dates that have been used here before.

## Why

@tutaf found that companions often leave within seconds of each other ([T-1384](https://github.com/DenisSergeevitch/whales2human/pull/1384)). No coda is listed in the minute before ([T-1405](https://github.com/DenisSergeevitch/whales2human/pull/1405)), and the first sonar click comes minutes later ([T-1362](https://github.com/DenisSergeevitch/whales2human/pull/1362)).
What is left is the dive itself. A whale at the surface gives no warning that we can see in depth, pitch or movement until about ten seconds before it leaves. Then it bends down, and about 2.8 seconds later its tag is more than 2 m deep (49 other departures).

## The test and its correction

Pressure and pitch from 11 tags. **Gone** is the last moment above 2 m. **Bend** was planned as the last moment when the body points no more than 10 degrees down.
Late on 31 March 2015 the pitch of `090b` stays near −43 and then −52 degrees while the whale lies at the surface. A fixed limit then puts the bend more than eight minutes too early.
The bend is now 10 degrees below the tag's own median pitch from 120 to 20 s before the whale is gone. This rule was chosen after the score and after the review.

| Pairs of 10 | As planned | Corrected |
| --- | ---: | ---: |
| Median gap | 7.9 s | **4.3 s** |
| Second bend within 3 s of the first | 2 | **3** |
| Within 10 s | 5 | **7** |
| Second bend before the first whale was gone | 4 | **3** |

All ten corrected gaps, in seconds: 10.2 (119), 0.1, 15.7, 4.7 (061), 4.8, 0.4, 0.5, 3.9 (090), 24.4, 3.6 (091).

- **Without any pitch** the picture is the same: from the first whale below 2 m to the second, median 4.0 s, 4 within 3 s, 7 within 10 s.
- Without the two shifted departures: 8 pairs, median 4.7 s. Other stretches for the level and limits of 5 or 20 degrees give 3.9 to 4.3 s.
- **The clock decides the verdict.** Moved by −2, −1, +1 and +2 s, there are 5, 5, 3 and 5 pairs within 3 s.
- Without 31 March 2015 the median is 7.4 s on 6 pairs. Without any other date it is 3.9 to 4.3 s.
- The second program sharing no code had the same fixed limit, and so the same error. With the correction built in separately it again agrees: 4.3 s, 3, 7 and 3.

## Do they line up first?

Not shown. The two whales point the same way in the last minute (median cosine .98), but they do so for much of the stay: rank .60 among its other minutes, p = .13. With two minutes it is .63, p = .07.
In 7 stays that ended apart the last minute did stand out (rank .79, p = .002). We have no explanation, and it was not the question.

## Does the second one hurry?

Chosen after the score, and not shown. The lag shrinks from 4.3 s at the bend to 2.3 s at 50 m, in 7 of 10 pairs (p = .28), and is 3.2 s at 100 m. The second whale does not dive faster than on its own other dives.

## Limits

- **Ten joint departures on four dates**, four of them on one.
- Joint means within 60 s by definition, so longer waits are not in here.
- **Clocks are good to about a second**, since the clicks that set them travelled between the whales. Half of the gaps are of that size or a few seconds more.
- On a slipped tag a constant shift is only a rough correction once the whale turns steeply down.
- A follower and two whales with the same habit after the same last breath would look alike. Nothing here separates sight, touch, sound or habit.
- We had seen the times below 10 m before the plan (8 of 10 within 10 s), though not the bends.

## What would settle it

Pairs whose clocks agree within a few tenths of a second, and a comparison with whales that are up together but cannot see or hear each other.
