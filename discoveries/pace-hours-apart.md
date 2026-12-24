# T-2666 · Different sperm whales heard hours apart at one place of the Gulf of Mexico click at a similar pace

A hunting sperm whale clicks about twice a second. **In the Gulf of Mexico a whale clicks a little like another whale that was heard there half an hour to three hours earlier:** +0.15 (0.08 to 0.21), where 1 is the same pace and 0 is that of strangers. After a day or more this is gone. It held in a planned test on fourteen recordings that nobody here had used, at five places from November 2018 to June 2020. **It is weak, about half of it is the size of the whales, and the last seven months do not show it.**

**Why it matters here.** The two whales were heard in different hours, so this shows no whale answering another. It does not rule it out either: the earlier whale may still have been near and clicking, unheard by us. A claim that one whale's clicks change another's pace has to beat this likeness.

Owner @abarsegov, with a Claude Code agent. Continues [the pace of the hour](pace-of-the-hour.md), where whales heard at once were alike by +0.52, but not on independent encounters. @ponikarovskii [pointed the project to these recorders](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-7961862509) and [measured the first of them](../theories/current/gulf-codas.md). @antonakulov worked out how far they lie from our arrays.

![Left: whales heard half an hour to an hour and a half apart are alike by 0.17, twelve to twenty-four hours apart by 0.06, three to ten days apart not at all, nor are whales of the same hour at another place. Right: with the size of the whales taken out 0.08 is left, with all conditions out 0.06. From November 2019 on it is 0.01.](../experiments/deep-gulf/hours-apart.png)

## The planned test

[Plan](../experiments/deep-gulf/plan.md) public in c507ffd666, counts and power in ea401d848f, then one score. The question came from one recorder in summer 2018. **Two whales are different** if the time between the pulses inside their clicks, which grows with the head, differs by 0.15 ms or more.

| | Summer 2018 | **Fourteen new deployments** | |
| --- | --- | --- | --- |
| A. Different whales 0.5 to 3.1 hours apart at one place have a similar pace | +0.16 (0.00 to 0.38) | **+0.15 (0.08 to 0.21)**, 3,251 pairs in 194 weeks | **held** |
| B. They are more alike than different whales 1 to 3 days apart, by | +0.12 (-0.05 to 0.33) | **+0.11 (0.04 to 0.19)** | **held** |
| C. A remains without size, number of clicks around, noise, loudness and purity | +0.13 (0.06 to 0.28) | **+0.06 (0.02 to 0.11)** | **held** |
| D. Whales of the same hour 30 to 130 km apart are not alike, upper end below 0.10 | not possible | **+0.01 (-0.02 to 0.05)**, 6,140 pairs | **held** |

The program reads about 30 seconds of every hour and two minutes if a whale clicks. It found 12,294 clean trains of clicks in 60,539 files. In 4,192 of them the size can be read.

## What it means

Asked after the score ([output](../experiments/deep-gulf/after.txt)):

- **Partly it is who hunts there.** Larger whales click more slowly, every 0.64 s against 0.50 s, and whales of one size tend to come in the same hours. With size taken out +0.08 (0.03 to 0.13) is left. The arrays of our earlier test could not measure size.
- **Partly it is not.** Whales that differ by a whole millisecond or more, mostly about 3 against 4.6 ms, are as alike as the others: +0.16 (0.01 to 0.32), 614 pairs.
- **With everything taken out, hours and days no longer differ for sure:** B is +0.02 (-0.03 to 0.07). So what is left may belong to a day or two and not to the hour.
- **It is no clock.** Time of day explains 0.2% of the spread, and A stays at +0.15 without it.
- **It is local.** Weather, season or the moon would reach the other places too. By D they explain little of it.
- **As a forecast it is nearly useless.** The mean pace of different whales heard before takes 2.9% (-0.6 to 6.2) off the squared error.

**Where it fails.** From November 2019 to June 2020 A is **+0.01 (-0.07 to 0.12)**, 682 pairs in 48 weeks, against +0.17 (0.10 to 0.25) before. The difference is 0.16 (0.03 to 0.28). In size, pace and number of clicks these whales are like the others. We do not know why. Our array recordings of the same months had too few whales for a verdict.

**Summer 2018 at S1, S3 and S7.** Read last. By the plan it has no vote, because its weeks are those of the development recorder ([output](../experiments/deep-gulf/summer.txt)). It agrees on A, +0.35 (0.12 to 0.53), and B, +0.24 (0.05 to 0.43), 437 pairs in 28 weeks. **It does not confirm the other two:** C is +0.09 (-0.01 to 0.18), and whales of the same hour at other places are a little alike, +0.14 (0.01 to 0.28). That comes from S1 and S3, +0.16 in 14 weeks. With S6 of the same summer added it is 0.00 (-0.05 to 0.07) ([output](../experiments/deep-gulf/elsewhere.txt)).

## Tried to break it

- **One whale taken for two.** Then likeness should fall as the sizes move apart. It does not: +0.13 to +0.22 in the four steps below 0.15 ms, +0.18, +0.18, +0.10 and +0.16 above it.
- **Blends of several whales.** One hydrophone cannot part whales in a crowd, and a blend has a wrong pace. This hides the likeness and does not make it: among trains with little else around it is +0.29 (0.18 to 0.40), with size taken out +0.21 (0.13 to 0.30).
- **Dolphins.** Chance rhythms in their clicks [spoiled some tracks](pace-of-the-hour.md#tried-to-break-it) of the arrays. Here a train must be even to 4.5% from the start. Within 3% A is +0.21 (0.11 to 0.30).
- **Machines.** Sounders and pingers tick as evenly as a clock and would be alike for hours. One of 12,294 trains is that even. Without the 29 most even ones A is +0.14 and B +0.11.
- **One week or place.** Any week left out changes nothing: A +0.13 to +0.17, B +0.10 to +0.13, lower ends above 0. Any place left out: A +0.11 to +0.19, B +0.10 to +0.16, lower ends above 0.
- **Odd paces.** Ranks in place of paces give +0.19 (0.12 to 0.26).
- **A second program** that shares no code gives A, B and D again. It is by the same agent. It starts from the table of trains, not from the sound.

## Weak points

- "Different" rests on size alone. Whales of one size are left out, though they may be different too.
- A group that stays for hours with a habit of its own would look the same. So would food or depth, which nobody measured.
- One hydrophone gives no direction. We do not know where the whales were.
- S7 has almost no part in it, 3 pairs. The others have 349 to 1,150.
- The sizes of females overlap, and one channel mixes neighbours, as @rskvazh warned in #1062 for this very recorder. Both make the test blunter.

**What would refute it:** two more years at these places with a likeness as low as in the last seven months, or whales told apart by voice or tag that are no more alike within three hours than after three days.

[Commands](../experiments/README.md#hours-apart) · Outputs: [counts](../experiments/deep-gulf/count.txt), [power](../experiments/deep-gulf/power.txt), [test](../experiments/deep-gulf/test.txt), [checks](../experiments/deep-gulf/after.txt), [summer 2018](../experiments/deep-gulf/summer.txt), [second program](../experiments/deep-gulf/recount.txt) · [Source](../SOURCES.md#srhgom-gulf-rockhopper-recordings)
