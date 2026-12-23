# Plan: does an air-gun shot move a hunting sperm whale's next click?

Fixed on 23 December 2026, before any of these recordings was opened ([first version](https://github.com/lemonleks/whales2human/blob/8c72a98f316c0036a9e2d3bfcfd206fba2b515e0/experiments/air-gun-beat/plan.md)). Changed once after the [development stations](#development) and before any recording of the test stations was opened ([5c35e33](https://github.com/lemonleks/whales2human/blob/5c35e33a788fad27e0a13f1e8017caf8cf69269a/experiments/air-gun-beat/plan.md), 15:05 UTC). While the scan ran and before any score existed, the words on "deaf" and on the meaning of a yes were made clearer after a [review](https://github.com/DenisSergeevitch/whales2human/pull/2184#issuecomment-7996920512) by @siriusfreak. Nothing in the program or the rule changed. @lemonleks with omp (Claude Opus 5.6). Program: [air_gun_beat.py](air_gun_beat.py). What the rule does on made-up data: [made-up.txt](made-up.txt). Another model (GPT-6.2) attacked an earlier draft with made-up sound. [What it found](#what-the-second-model-broke) is fixed here.

## Question

A hunting sperm whale clicks about once a second. Ships that look for oil fire air guns about every ten seconds, for weeks. **Does the whale's next click come later or sooner after a shot, or does the whale pause?**

**Why ask.** Many tests here ask whether one whale's sound changes another's next move, and none has shown it. For hunting clicks, [T-1171](../../theories/current/side-by-side.md) puts the push of one whale on another's next click below about 4 ms. But nobody has shown that a sound from outside can move that click at all. An air gun is a loud sound whose time is known and which the whale does not choose.

- **Yes:** a sound can move a hunting whale's next click. Then the same measure is worth using for whale and whale.
- **No:** hunting clicks keep their beat to within a stated limit, even beside weeks of shots. Then this beat is a poor place to look for answers between whales.

**Known before.** Reports differ. In the Indian Ocean male sperm whales [fell silent](https://doi.org/10.1121/1.410120) at times when faint shots were heard (Bowles and colleagues 1994). Off Norway they [clicked on](https://marinebioacoustics.wordpress.com/wp-content/uploads/2018/04/madsen_et_al_2002c1.pdf) through 13 days of shots, and one whale clicked as fast in the 10 s after the first shot as in the 10 s before (Madsen and colleagues 2002). Five whales [kept their click rate](https://doi.org/10.1121/1.428568) while eight detonators went off (Madsen and Møhl 2000). In the Gulf of Mexico [tagged whales](https://doi.org/10.1016/j.dsr.2009.02.008) were exposed to air guns (Miller and colleagues 2009). We found no test of many single shots against single clicks.

## Recordings

**ESRF, 2015 to 2017.** Twenty recorders on the sea floor off eastern Canada, by JASCO Applied Sciences for the Environmental Studies Research Fund, open in [NOAA's archive](https://doi.org/10.25921/sbnr-8505). Every 20 minutes they recorded 64 s at 250 kHz with one hydrophone. The authors list the [days with sperm whales](https://catalog.data.gov/dataset/esrf-atlantic-canada-passive-acoustic-monitoring-2015-2017-detections) at each station. Their [report](https://www.esrfunds.org/sites/esrf/files/2023-03/esrf215_delarue_j_et_al.pdf) describes seismic surveys near stations 13, 15 and 19 and calls for "an investigation into the potential effects of seismic airgun sounds on sperm whales in this area". The whales there are thought to be males. No page or pull request here has used these recordings.

- **Test:** stations 13, 15, 17 and 19.
- **Development:** stations 14 and 16. They serve only to check that the program finds shots and clicks. Clicks are not compared with true shot times there.
- **Which recordings:** every 250 kHz recording on days on which the authors found sperm whales at that station, from 14 August to 7 November 2015, 19 May to 14 November 2016 and 17 May to 20 July 2017. These seasons cover the surveys in Table 3 of the report. That makes 79,755 recordings for the test. Recordings shorter than 60 s are left out.

**Seen before the first version:** the report, the days with sperm whales, names and sizes of files, and the headers of two files of station 16. We also fetched 36 files of station 16 to measure the speed of the line and did not decode them. No sound had been heard, drawn or measured. After it, only stations 14 and 16 were opened.

## What is counted

We do not know how far away the whale is. So we do not know how long after a shot is heard on the recorder it reaches the whale, or how long the whale's answer takes to the recorder. But within one minute this delay hardly changes. So we ask only whether the beat changes **at the same moment of every shot cycle, whichever moment that is**.

- **Delay score.** Each interval between clicks is compared with its neighbours. The shot cycle is cut into eight equal parts. The score says how much the intervals differ between the parts, against how much they differ within them.
- **Pause score.** Do pauses begin at the same moment of the cycle?
- **Wrong intervals.** From both scores we subtract what eight wrong shot intervals give.

## Compared with what

1. **Deaf whales.** Click trains from recordings without shots are laid into real shot recordings in which no whale was found. Those whales cannot have reacted. If the sound of the shots disturbs our click finder, they show it. ("Deaf" is our short word. It means that our program found no regular shots in the whale's own recording. Faint or irregular ones may have been there, but not these shots at these moments.)
2. **Other whales with the same shots.** The shots of each recording are laid over 20 whales of other days that heard shots with another interval. If whales near seismic ships had a rhythm of their own near ten seconds, it would show here just as well.
3. **Deaf whales with a planted reaction.** The next click comes 20 ms later after every shot, or the whale pauses for 1.5 to 5 s after one shot in ten. These are the smallest reactions we care about. 20 ms is about 2% of an interval. In T-1171 an interval changed by 22 to 36 ms by itself.

## Rule

Recordings of one station and day count as one draw for every error, on both sides of a comparison together. We ask two questions, so each has a one-sided limit of 1.25% (2.24 errors), together 2.5%. For each score:

- **Yes:** whales that heard the shots exceed the deaf whales by more than 2.24 errors, and the other whales with the same shots by more than 2.24 errors, and the excess over the deaf whales is positive at more than half of the stations with at least 100 recordings.
- **No:** deaf whales with the planted reaction exceed the whales that heard the shots by more than 2.24 errors.
- **Both:** a reaction, but smaller than the smallest we care about. It counts as a yes and is reported as such.
- **Undecided** otherwise, or with fewer than 300 deaf whales or 300 recordings that have other whales to compare.

**Verdict:** yes if either score says yes, no if both say no, otherwise undecided. With fewer than 500 recordings or 40 station days there is no verdict. The test is run once. We expect a no, because sperm whales have mostly been reported to click on.

## Development

The numbers in the first version came from made-up sound. On stations 14 and 16 we then looked at 1,164 recordings and at 58 pictures. Shots and clicks were never drawn on one time axis, and no click was compared with a true shot time.

**What we saw.** All accepted shots in the pictures were air guns, 6 to 16 s apart, and all accepted trains in the last two sets of pictures looked like sperm whales. The typical interval was 0.58 s and its natural wobble 3%, as in our made-up whales. 332 recordings had shots, 273 a whale, and 41 (3.5%) both, without shots in the click band.

**What was changed**, before any recording of the test stations was opened:

| Seen | Change |
| --- | --- |
| Every recording begins and ends with a false peak (middle height 44 dB) | the first 1.0 s and the last 0.5 s are left out |
| The first shot was placed a cycle late, because the smoothing took the sound beyond the edge as zero. Clear shots over 13 s apart were lost | edges are repeated in the smoothing, and the last shot counts if half of its cycle is there |
| Some faint jumbles passed as whales. They were worth 1.0 to 1.3 times the best scrambled chain, clear whales 1.5 to 5 times | a chain must be worth 1.5 times the best scrambled one |
| Near, loud sperm whales were refused, and beaked whales came through | clicks must be at least 8 dB stronger between 4 and 16 kHz than between 25 and 45 kHz, in absolute terms |
| Recordings with over 400 peaks are slow and mostly dolphins | the 400 highest peaks instead of 700 |
| Only 3.5% of recordings have both shots and a whale | every recording instead of the first of every hour |

The question, the scores, the comparisons and the rule are as they were.

## What it can find

Made-up studies, 400 with 1,000 recordings on each side and 100 with 3,000. Share in which the excess over deaf whales passes its limit:

| What happens | 1,000 recordings | 3,000 recordings |
| --- | ---: | ---: |
| Nothing | delay 2%, pause 2% | delay 0%, pause 1% |
| Nothing, but the pace of all whales swings by itself | delay 1%, pause 2% | delay 0%, pause 1% |
| Next click 20 ms later | delay 88%, pause 1% | delay 100%, pause 1% |
| Next click 50 ms later | delay 100%, pause 1% | delay 100%, pause 2% |
| A pause after one shot in ten | delay 1%, pause 48% | delay 0%, pause 93% |

The whole comparison, with trains laid into made-up noise and searched again, is in [attacks.txt](attacks.txt) ([program](attacks.py)).

## Limits

- **Only whales that click.** A whale that falls silent for more than 10 s, or leaves, is not seen.
- **We cannot prove that a whale hears a shot.** Far shots are mostly below 200 Hz, and nobody has measured how well a grown sperm whale hears there. The delay score is also given for the faintest, middle and loudest third of the recordings.
- **An average.** If only a few whales react, or the moment of the reaction wanders within the minute, the test can say no.
- **Shots go on for weeks.** Whales may have grown used to them. This is not a test of the first shot.
- **The nearest shots drop out** if they are heard in the click band.
- **Which whale?** Nobody saw the whales. One whale can be in many recordings of a day, and a train can stray onto an echo or a second whale.
- **What a yes would mean.** Clicks that change with the shot cycle. We know neither when a shot reaches the whale nor how loud it is there, and any other noise in step with the shots would count the same. It would be a reaction to a sound, not to another whale, and would say nothing about meaning.

## Second count

Another model writes its own program from this page, without ours. It runs it on the first recording of every hour, a third of the test, and also scores the shots and trains that our program kept from all of them. If a verdict differs, both are published.

## Every step

**Bands.** From the spectrum of the whole recording (mean removed) we cut 40 to 160 Hz, 4 to 16 kHz and 25 to 45 kHz, each with a cosine taper over a tenth of its width, and take the size of the analytic signal. It is averaged as root mean square over 20 ms in the first band and 0.25 ms in the others, rounded to whole samples. The first 1.0 s and the last 0.5 s are left out.

**Shots.**

1. y is the logarithm of the shot band, averaged over 5 steps (at the edges the first and last value are repeated), minus its middle value, cut at −1 and +3, minus its mean.
2. The interval is the highest point of the autocorrelation of y between 6 and 16 s, each lag divided by the number of steps that overlap. If half of it is at least 6 s and the highest value within 15 steps of that half exceeds 80% of the first, the half is taken. The interval must lie inside the range and fit at least 4 times.
3. The interval is refined within ±6 steps, in quarters of a step, to the one whose mean cycle has the largest sum of squares.
4. The mean cycle starts at its steepest step. Each cycle is matched to it within ±20 steps by correlation. The best match gives the time of that shot. A last cycle that the recording cuts off counts if at least half of it is there and its correlation is at least 0.40. The correlations below are those of whole cycles.

A recording **has shots** if the middle one of these correlations is at least 0.65, the least at least 0.40, the mean cycle rises by at least 3 dB within 0.3 s, and there are at least 4 shots. It has **no shots** if the middle correlation is below 0.60.

**Shots in the click band.** The middle level of the click band in blocks of 50 ms, in dB, is cut at the shots. For each moment of the cycle we take the middle value over the whole cycles, average over 5 blocks, and subtract the middle from the highest value. Above 0.5 dB the recording is left out. With fewer than 3 whole cycles the value is 0.

**Clicks.** The click band is averaged over 1 ms (power). The background is the middle level of blocks of 2 s, joined by lines. Clicks are peaks at least 7 dB above it and at least 30 ms apart, at most the 400 highest.

**One whale.** The best chain of peaks. A peak earns its height in dB, at most 30, divided by 15. Neighbours are 0.35 to 2.2 s apart. Costs: half the square of (change of the logarithm of the interval over 0.10), at most 4. Half the square of (change of height over 5 dB), at most 3. 1.5 if one click is missed, so that the interval counts as half. 1 to begin a stretch. 4 more to go on after a pause of 2.2 to 10 s. The search keeps only the best way into each pair of clicks. The chain counts if

- it has at least 25 clicks over more than 20 s,
- the middle size of the change of the logarithm of its interval lies between 0.004 (steadier is a machine) and 0.15 (rougher is a jumble),
- it is worth at least 1.5 times the best chain found when all peaks are moved at random by up to 0.5 s, five times,
- its clicks are at least 8 dB stronger in the click band than between 25 and 45 kHz. For each click and band we take the highest value within 4 ms and its power above the background, and then the middle of the differences. Dolphins and beaked whales are stronger in the upper band.

**Delay score.** For each interval, the difference between its logarithm and the middle of the logarithms of the three intervals before and the three after it, as far as they exist. Differences of 0.45 or more either way are left out. At least 21 must remain. The place in the shot cycle of the click that begins the interval runs evenly from shot to shot, and at the mean interval before the first and after the last. The score is the variance between the eight parts over the variance within them, each divided by its degrees of freedom.

**Pause score.** A pause is an interval more than 2.5 times the middle of its neighbours. For every pair of pauses in a recording we take the cosine of their distance in the shot cycle. The sum over all recordings is divided by the number of pairs.

**Wrong intervals.** The place in the cycle is divided by 0.71, 0.77, 0.83, 0.87, 1.15, 1.21, 1.29 and 1.37. The mean of the eight scores is subtracted.

**Deaf whales.** Trains come from recordings of the test stations without shots. Stages are recordings with shots, not heard in the click band, in which no chain counted as a whale. Both are drawn at random. Each train is used once, each stage at most three times, up to 2,000. A click is laid in for 1 ms with a power of (10^(height/10) − 1) times the squared middle background of the stage, so that a noise that comes with the shots can hide it. Then the search starts again from the click band, except for the 25 to 45 kHz check.

**Planted reaction.** Shots reach the whale at the mean interval, from a random moment on, which is the same all through the recording. The first click after each and all later ones come 20 ms later, or with a chance of one in ten 1.5 to 5 s later.

**Other whales with the same shots.** Twenty whales drawn at random among those that heard shots, from other dates, whose interval differs by more than 0.12 in its logarithm.

**Loudness.** The level of the shot band exceeded 2% of the time, minus the level exceeded 90% of the time.

## What the second model broke

It wrote its own made-up recordings and got a false yes from the first draft in these ways. No recording of the archive was opened.

| Attack | What the draft did | Now |
| --- | --- | --- |
| Whales near ships swing their pace every 10 s by themselves | yes | they are compared with other whales under the same shots |
| Noise in the click band rises by 0.46 dB with the shots and hides faint clicks | yes, by pauses | deaf whales are laid in at a fixed strength, so their clicks are hidden too |
| Peaks at random | passed as a whale in 11 of 12 cases | the chain must beat five scrambled copies |
| Shots that stop within the minute | still counted | every cycle must resemble the mean cycle |

It also asked that the error of the planted reaction be part of the no, and that every step be written down.
