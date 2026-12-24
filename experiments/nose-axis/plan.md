# Does the published posture of a tagged whale point where the whale swims?

@sergey-nechaev with Claude Code (Opus 5.6) · 24 December 2026 · exploratory check of data · public before the first run on the 23 tags not yet looked at

## Why

Many programs here read pitch, roll or heading from the 27 movement records of [S06](../../SOURCES.md#s06-depth-and-posture). These come from a tag stuck to the skin. The authors turned the readings of the tag into the frame of the whale. If the tag sat askew, or slid, and the turn does not follow, then every angle is wrong and nothing in the file says so.

Known so far:

- [#1632](../behaviour-labels/README.md#where-the-tag-moved-on-the-whale) looked at the posture at the surface, where a whale should lie level. It marks 31.6 hours on nine tags as `moved`. A tag that is turned to the left or right still reads level at the surface, so this check cannot see that.
- [#904](../../theories/current/frame-qc.md) followed the turn that the authors applied. It says itself that a slip they did not correct stays invisible.
- [#1613](../../discoveries/compass-repair.md) found one sensor axis with a wrong sign on 106b, 114b and 119b.

## The idea

A whale swims roughly along its own length. So the speed at which it rises is its swimming speed times the slope of its nose. Pressure gives the first, without the accelerometer. The accelerometer gives the direction of gravity in the published frame. **The direction in that frame along which gravity best explains the speed of ascent is the true nose.** If the published frame is right, it is the first axis.

A second look does not use pressure. Tail beats rock the body about its side axis. So the direction in which the beats move the compass least is the side axis, and it should be square to the nose.

## What I have seen

- The four tags 061b, 061c, 115b and 134a, by this method. The rules below were set on them. Of 17 readable dives six are off by 15 degrees or more. On 115b the nose is off by 69 degrees in its only dive. On two dives of 061b it is 24 degrees to the left, and the beats say 30 and 32.
- The list of moved tags of #1632.
- The depth of all 25 shared tags against [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales). It uses pressure only.
- Nothing from the accelerometer, the compass or the angles of the other 23 tags by this method.

## Rules

[Program](axis.py), written before this plan was made public.

1. **Depth** is mended with [T-1927](../pressure-faults/README.md). Depth and the three parts of `Aw` are averaged in blocks of round(5·fs) samples, from the first sample. Blocks with a missing value are left out. Gravity is the mean of `Aw` divided by its length. The speed of ascent is minus half the difference between the next block and the one before, per block length.
2. **Dive:** a run deeper than 10 m that lasts over 300 s and passes 200 m. Only the part between `on_whale_s` and `off_whale_s` of [deployments.csv](../behaviour-labels/deployments.csv), and at least 100 blocks.
3. **Nose:** least squares of the speed of ascent on the three parts of gravity and a constant. Blocks that miss by more than three times 1.4826 × the median miss (at least 0.05 m/s) are left out, and this is repeated until nothing changes, at most 20 times. The three slopes as a direction are the nose, their length is the swimming speed. r² is taken over all blocks of the dive.
4. **Halves:** pieces of 120 s from the first block, odd against even, each fitted alone. **Readable** means r² of at least .8 and halves within 10 degrees.
5. **Off** means readable and at least 15 degrees between our nose and the published one. Left or right is atan2(second part, first part), up or down atan2(third, first).
6. **Side axis from tail beats:** `Mw` divided by its median length, missing values set to 0, filtered to 0.12 to 0.35 Hz (Butterworth, order 4, both ways). Samples of the dive below 20 m, without the 5% with the largest swing. The side axis is the direction of least variance. It is **clear** if the next variance is at least 1.3 times as large. The same from `Aw` is shown beside it.
7. **Planted:** in every readable dive within 10 degrees of the published nose, gravity is turned by 20 degrees about ten random axes across the nose, and rules 3 to 5 are run again.

106b, 114b and 119b keep their place in predictions 1 and 2. They are left out of prediction 3, because there the side of a turn depends on which sensor is wrong.

## Predictions for the 23 other tags

1. **The method works there.** At least 80% of the dives are readable, and at least 80% of the planted turns are found.
2. **There are errors that nobody has listed.** At least five dives on at least three tags are off and lie mostly outside the hours marked by #1632.
3. **It is the tag and not the whale.** Over clear readable dives that are less than 30 degrees off up or down, the left-right angle from pressure and the one from the beats go together: r of at least .4, and p of at most .01 when the beats are dealt out to the dives at random 10,000 times. In dives turned 15 degrees or more to a side, the beats lie on the same side in at least three of four.

**What would make it fail.** If 1 fails, the method is not good enough and no list is published as errors. If 3 fails, the whale may swim askew of its own axis, and the published angles may be right. Then I report only that they do not agree with the pressure. If 2 fails, #1632 already has them all.

My guess: 10 to 25% of the readable dives are off.

## Afterwards

If 1 and 3 hold, the page gives the turn for every dive and a small function that applies it. Then I run the published programs of the [compass audit](../compass-audit/commands.csv) again with the posture of the dives that are off put right, and list the verdicts that change. The rules for that are written down before it starts.

## Limits known now

- **No new whales.** All 27 files have been used many times here. One tag gives several dives, so dives are not independent. I show every tag, and the result without any one of them.
- A whale can sink, drift or glide a little across its length. A few degrees mean nothing. That is why the line is at 15.
- An error of the roll alone, with the nose right, is not seen by pressure.
- The heading rests on the compass as well. Its own errors are not tested here.
