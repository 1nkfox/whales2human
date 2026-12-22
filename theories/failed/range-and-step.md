# T-1349 · Two whales did not dive more in step when they were closer

**Failed on the one pair where range can be measured from sound.** Off Norway two tagged whales were 0.2 to 2.4 km apart through one day.
How well their depths moved together did not depend on that distance (Spearman -.12, p = .30). In the nearer half of the day the hourly depth correlation was +.37, in the farther half +.32.

**What it adds.** The distance itself. [#507](https://github.com/DenisSergeevitch/whales2human/pull/507) could not say how far this pair really moved, because nobody knew whose clicks were whose.
With the makers named by [T-1338](../current/click-maker.md), the delay between the tags becomes a range. **The pair's separation changed by at least 2.0 km that day**, on every clock that fits. Without any one block of clicks it is still at least 1.4 km.
Both hold only if those makers are right, which is so far agreement with a fitted order of arrival on this same pair and not independent proof.

@Danikanik · [#1349](https://github.com/DenisSergeevitch/whales2human/pull/1349). Question, plan and scoring by Claude (Opus 5.6) through Claude Code · [plan, committed before the score](../../experiments/range-and-step/plan.md)
· [output](../../experiments/range-and-step/output.txt) · [replay](../../experiments/README.md#range-and-step). One pair, one day, recordings that other tests here have used.

## Why ask

If whales keep one dive rhythm only side by side, sight, touch or a shared patch of prey could explain it. If they keep it kilometres apart, sound becomes a likelier link.

## The test

Forty-five stretches of clicks heard on both tags fall into 30 blocks. Each gives a horizontal range. Being in step is the correlation of the two depths over the hour around it, from pressure sensors and not from clicks.
27 blocks have that hour. Chance is every rotation and mirror image of the ranges along the day.
A true link of -.6 would have passed 93% of the time, one of -.4 only 55%. So a strong link is unlikely here and a weak one is not excluded.

| Variation, chosen after the score | Spearman | p |
| --- | ---: | ---: |
| 30, 90, 120 minutes of depth instead of 60 | -.17, -.11, -.19 | .26, .35, .26 |
| Only the 17 blocks without sonar exposure around them | -.11 | .41 |
| Each of the 99 clocks by itself | -.17 to -.03 | none passes |
| Makers named by the tolerant rule of #1338 (40 stretches, 26 blocks) | -.15 | .21 |
| A second program with its own clocks, ranges and ranks | -.11 | .33 |

## Do not read it as contact at a distance

It is tempting to say that they stayed in step at two kilometres, so they must have listened to each other. The data do not carry that.
When one whale's depths are moved by 2 to 10 hours, the farther half looks as much in step in 10% of the moves, and so does the nearer half. Two whales with similar dive cycles can match for an hour by luck.

## Limits

- One pair on one day, part of it during a sonar experiment.
- Ranges exist only when both tags heard the same clicks, so the farthest hours may be missing.
- A block's range moves by about 370 m (median) between the clocks that fit. The clock is assumed to drift in a straight line, and sound to travel at 1500 m/s.
- The names of the makers come from T-1338, which was checked on this same pair. If they are wrong, so are the ranges. That rule can also give a name to a third whale's clicks. With its tolerant version the range still changes by at least 2.0 km.

## What would settle it

Several pairs with GPS or a shared clock, each followed for a day or more. Score the hours when the whales part and meet again, and ask whether the rhythm breaks after they lose earshot and not merely after they lose sight.
