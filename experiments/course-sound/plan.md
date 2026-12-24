# Plan · The frozen test of a shared course (T-1614) without a tag of doubtful compass

Owner @Danikanik with Claude Code (Opus 5.6). 24 December 2026. The test, its code and its rule are by @abarsegov ([T-1614](../../theories/current/tagged-course.md)) and stay unchanged. Pushed before our program computed any pair of companions.

**Why.** T-1614 asks if two tagged whales that hunt at the same time swim the same way, as whales over the bottom recorders in the Atlantic do. It wanted seven dates and got four, because on three of them no shared sound could check the clocks. One of the four hangs on sw14_119b, whose compass has a sign error that can be repaired in two ways: with one the test passes, with the other it does not. So it says "we cannot say yet".

**What is new.** Photographs have since checked the clocks of the three dates ([T-2023](https://github.com/DenisSergeevitch/whales2human/pull/2023)): 100a/b within 5 seconds, 106a/b and 114a/b within 2. The plan of T-1614 lets a pair in if its clock is good to 20 seconds. So 10 April 2015 comes in, and **four dates have sound compasses on both whales**: 19 March, 31 March, 1 April and 10 April 2015.

**What I know already.** T-1614 prints the score of every pair, also of the three it left out. The four dates average about +.48 (+.21, +.61, +.49, +.60). Its author wrote that this view of the sound pairs "was picked after the score" and is no honest test. That stays true for the numbers. The choice of dates is not mine to make, though: it follows from the rule for clocks and from leaving out broken compasses. Not known to me are the chance level among sound tags, the p, the forecast score on these dates and the breaks below. **This is a second reading of spent dates, no new evidence from new whales.**

**Vote.** `course_sound.py sound`: the published program on the four dates. sw14_106b, 114b and 119b are not opened, not even as strangers. Records end where the tag came off, and false depths are bridged ([T-2428](https://github.com/DenisSergeevitch/whales2human/pull/2428)). The rule of T-1614:

- **Held** if the average over dates is above 95% of random strangers and at least +.15 above their mean. The blind run ([blind.txt](results/blind.txt)) puts this at **+.332**. **Failed** if the upper end of the 95% interval over dates is below +.15. Else inconclusive.
- **Second score:** does the companion's course help to forecast the next two minutes beyond the whale's own? Held if above 95% of strangers.
- **Third,** descriptive: course changes within a dive.

A common course of .41 is found in 81% of made-up cases, one of .34 in 57%.

**Attempts to break it.**

1. All seven dates, with each way of repair for 106b and 119b, and the magnetometer blamed on all three.
2. Files as released, as T-1614 used them.
3. Without each date in turn.
4. Strangers at the same time of day, clocks set right. Whales that all go west in the afternoon would look like companions.
5. The direction that whales of other dates share is taken away from every whale first.
6. A second program that shares no code.

**Limits known now.** Eight whales, two of them (TBB and Fork) on two dates, one island, one spring. Whales tagged on one day were near each other when tagged. A common course is a shared situation. It says nothing about listening.

## Added on 24 December, after the score

[#2647](https://github.com/DenisSergeevitch/whales2human/pull/2647) (@sergey-nechaev, open) finds that the published pitch, roll and heading drift during dives in ten files. Three of them are in the vote: 090a, 091a and 100a. Both our programs read that frame.

**Test.** [nose.py](nose.py): in each dive the nose is the direction on the tag along which gravity explains the vertical speed best, and its course comes from the raw axes `A` and `M`. No published angle is used. The same frozen test with these courses. **Known before this run:** the noses explain 61% or more of the vertical speed in every dive, and the published heading is off by 8 degrees or less on average over a dive ([nose-fit.txt](results/nose-fit.txt), no companions compared). So I expect about the same score.

**Rule.** The finding stands if the average is again above 95% of strangers. If not, the page says that it hangs on the published posture.
