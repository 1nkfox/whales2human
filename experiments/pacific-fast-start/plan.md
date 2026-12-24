# Plan · Does a fast call go with diving in Pacific whales too?

@Tenischev with Claude Code (Claude Opus 5.6) · 24 December 2026 · fixed before the depth of any caller outside Ladd Seamount 2009 was read

## Question

Off Dominica a caller whose first five clicks take less than half a second goes on a long dive: on 19 of 20 trips against 2 of 25 it stayed down for 20 minutes or more ([W02](../../discoveries/dive.md)). Such calls are made on the way down, 98% of 281 ([T-1947](https://github.com/DenisSergeevitch/whales2human/pull/1947)). On two more dates the caller was deeper within a minute after 5 of 5 fast starts and 1 of 6 slower ones ([T-2054](https://github.com/DenisSergeevitch/whales2human/pull/2054)). All of it is one population. [T-1895](https://github.com/DenisSergeevitch/whales2human/pull/1895), T-1947 and T-2054 wait for new whales whose depth is known.

**Does the same clue tell that a caller goes down in the open Pacific?** Nobody tagged these whales. But a microphone on the seabed hears each click twice, straight and off the sea surface. The second comes later the deeper the whale is, so the delay follows its depth.

## Closest results

W02, T-1947 and T-2054 use tags, or a tag's sound, from Dominica. [T-2084](https://github.com/DenisSergeevitch/whales2human/pull/2084) asked the same of 24 boat recordings from Dominica and read an angle, not a depth (6 of 11 against 4 of 8, failed). None shares a recording with this test. The Pacific recordings below are not in [SOURCES.md](../../SOURCES.md) or in any pull request up to #2443. Of T-1947, T-2054 and T-2084 we could read the pull request texts, not every file.

## What was seen before this plan

- **Development: Ladd Seamount, deep recorder, May to August 2009** (`laddsm_d_03`). Every rule below was set there: 1,085 h searched with an earlier detector, and these programs run on the 70 recordings (44 h) where it found calls. They give four encounters. No caller sank after a fast start (0 of 2) or after a slower one (0 of 3). In both fast cases the caller kept its level. So our own bet is that the clue does **not** carry over. An earlier idea, that calls with a pulse spacing of 6 to 9 ms come from large males, died on the same recordings: the spacing drifts by up to a fifth within half an hour, because it is the echo off the seabed.
- **Counts only**: how many groups of clicks an earlier detector found at `laddsm_s_01`, `laddsm_s_02`, `phr_b_08`, `phr_b_09` and `wake_01`. Nothing about their rhythm or echo.
- **Left out**: `wake_08` and `wake_03`, where click numbers and gaps were looked at, and 68 recordings that were opened to learn the format ([left_out.txt](left_out.txt)).

## Data

NOAA Pacific Islands Fisheries Science Center, *Pacific Islands Passive Acoustic Network (PIPAN) 10kHz Data*, [doi:10.25921/Z787-9Y54](https://doi.org/10.25921/Z787-9Y54): the 75 other deployments, 2005 to 2019, from Saipan to Hawaii and Palmyra, 4.3 TB. [deployments.txt](deployments.txt) lists them, smallest first. They are read in that order. **Reading stops** when 40 encounters with a fast start and 40 with a slower one can be scored, or at 04:30 UTC on 24 December 2026 (07:00 since the note below), or at the end of the list. A deployment that is not finished by then is dropped. While reading we look only at `score.py --count`, which prints how many encounters can be scored and not which way callers went.

## Method in full

Everything a reader needs to reach the counts without our programs.

**Clicks.** Decode the first channel at 10 kHz in pieces of 2,250 s. Pass 1.8 to 4.8 kHz (Butterworth, order 4, forward only). Average the energy over 0.6 ms. A click is the highest point within 6 ms either way, at least 10 dB above the median energy of the second before and after (taken every 0.25 s and interpolated).

**Calls.** Take clicks of 16 dB or more and cut them at gaps over 0.55 s. Skip clusters of more than 120 clicks. The level of a cluster is the median of its four loudest clicks. Keep clicks within 10 dB of it, and of two less than 30 ms apart the louder. A call has 5 to 20 clicks, no gap over 0.55 s, a median gap of 50 to 300 ms, a median level of 17 dB or more with a spread (SD) of at most 4.5 dB, and no other click of 16 dB within 10 dB of its level for 0.6 s before and after. Neighbouring gaps change by a factor below e^0.35, with one exception allowed. Whale clicks have more than one pulse: with each click scaled to its peak and averaged over the call, the energy 2 to 10 ms after the peak and 2 to 3 ms before it, less the noise, must exceed 12% of that within 1 ms of the peak.

**Fast start**: the first four gaps add up to less than 500 ms. This is W02's cutoff, unchanged. **Bout**: another call at the same recorder within 120 s. Calls without one are not scored, because a lone group may be a piece of ordinary clicking.

**Echo.** Take the energy in bins of 2 ms, in dB above the median of its 2 s, at most 12. For each click and each delay from 30 to 1,200 ms: the mean of three bins less the mean of the bins 16 to 5 before and 14 to 25 after. Bins from 3 before to 15 after another click are left out if that click is louder than 8 dB below this one. At least 2 of the three bins and 8 of the others must remain. Shorter delays are not used, since the echo off the seabed lies there.

**Line.** A caller at a steady pace gives delays d + v·t, where t is the recorder's clock from the mean time of the call's clicks. The score of (d, v) is the sum of the values along the line over the root of their number and over the root mean square of all values. v runs from −2.5 to 2.5 ms/s in steps of 0.1. Two things must agree. The call's own clicks score 3.5 or more at d, or one bin beside it, with v = 0. And the clicks of the next minute (3 to 60 s after, 14 dB or more, the loudest within 30 ms, at most 250 evenly thinned) follow a line from d. A line needs 40% of the call's clicks and 30% of the minute's. We take the line with the highest score.

**Readable**: that score is 6 or more, from at least 20 clicks whose 90th percentile in time is 20 s or later. The same reading with delays *before* the clicks, where no echo can be, must stay below 6. At Ladd this gave 24 lines, and 2 when looking backwards, both from one half minute. The recorder's clock comes from the header of each file, because many recorders pause every few minutes.

**The caller goes down**: v is 0.3 ms/s or more. That is 0.22 m/s seen from straight below. A dive at 1 m/s gives 0.35 to 1.35 ms/s, for a whale 15 to 90 degrees above the horizon, and refraction keeps distant shallow whales above about 15 degrees. A whale 200 m deep that swims level at 1.5 m/s changes the delay by at most 0.17 ms/s over a recorder at 1,100 m, and by 0.34 at 650 m, as often up as down.

**Encounter**: scored calls less than 6 h apart at one place. Saipan, Tinian and Pagan count as one place, and so do the two recorders at Ladd and all at Palmyra, Pearl and Hermes, or Hawaii.

## Test

In each encounter take the first scored call with a fast start and the first with a slower one. One-sided Fisher test, exact 95% limits (Clopper–Pearson).

| Verdict | Condition |
| --- | --- |
| **Carries over** | the caller goes down after at least 2/3 of fast starts and at most 1/3 of slower ones, p ≤ .05. These are the bars of T-2084 |
| **Does not carry over** | otherwise, if the upper limit for fast starts is below 2/3, even with every sinking caller counted 1.4 times (rounded up) |
| **Undecided** | anything else |

The factor 1.4 is there because the reader misses some dives. [planted.py](planted.py) puts calls with a made-up line into real noise from Ladd. Of 2,800 it read 654, every one within 0.2 ms/s of the truth. After a fast start it read 24% of level callers and 18% of sinking ones, after a slower start 27% and 28%.

With 15 fast and 30 slower encounters, a tie as strong as on the tags (.9 against .2) would pass in 97% of tries. If 15% go down after either start, the verdict is "does not carry over" in 94%.

**Second prediction, from Ladd.** Fast calls come from callers that keep their level, with v between −0.3 and 0.3. It holds if the lower limit of that share is above one half. Ordinary clicking gives the base rate: in two fixed minutes of every 37.5 (57 s from 600 and 1,500 s, with 25 or more clicks of 14 dB) we take the strongest line of all, score 7 or more.

**Recount.** A second program, written from this text and not from the first, reads every call that enters the test again. The page reports each difference.

*Note of 23:20 UTC, 23 December, while the recordings were being read and before any direction was counted:* the second program is [recount.py](recount.py). It reads all calls in bouts that the first program lists (any line of score 5 or more), chooses the first of each kind for itself and makes its own count.

*Note of 23:32 UTC, 23 December, after four deployments, again before any direction was counted:* **a machine must not count as a whale.** The first recording at Saipan holds knocks in groups of five that come back every 2.25 s for days. They look like fast calls, and since they return at fixed times they also make lines, backwards (101 calls) as often as forwards (55). The rule on backward lines removes most of them but not all: five of the six encounters counted by then were this machine. So one more rule: **a call is not scored if the clicks around it keep a beat.** Take the clicks of 14 dB or more within 75 s of the call. If 15% of them or more have another click a fixed time later, for any one time between 1.2 and 12 s, to 2.5 ms, it is a machine ([beat.py](beat.py)). The limit lies in a wide gap: all 55 calls saved at Ladd have 5 to 12%, the 63 at the Saipan machine 23 to 53%. Both programs apply it. We found this in the counts and did not look at which way any line went.

*Note of 23:42 UTC, 23 December, after six deployments, before any direction was counted:* **we now listen first and read later.** Calls that can be scored are much rarer than at Ladd in 2009: the first four deployments, 1,754 h, gave one encounter. So the reader takes 20 s of every 5 min of sound (from the last mark of the recording's seek table before second 100, marks 9.8 s apart). A piece of 2,250 s is read whole only if one of these samples holds 8 clicks of 14 dB or more. For the pieces it reads, the output is the same to the last digit. Of 16 pieces with a listed call in the first five deployments (the Saipan machine aside) this first look finds 15. At Ladd it would leave a quarter of the sound to read. Deployments 1 to 6 were read whole. With this the whole list may be within reach, so reading now stops at 07:00 UTC on 24 December at the latest, and not at 04:30.

*Note of 23:50 UTC, 23 December, after eight deployments, before any direction was counted:* **a blind look at every call that votes.** Both programs could share a mistake that an eye would catch. So once reading has stopped, and before the count is opened, the agent looks at one picture for each voting call ([cards.py](cards.py)): echo delay against time, from 60 s before to 62 s after, with a mark where the program found the caller's own echo. The picture hides the kind of start, the place and the line that the program followed. For each the agent writes down "down", "level", "up" or "cannot tell". The page reports how often eye and program agree, and the count with the eye's reading. The verdict stays with the program. The pictures need the sound, so they are not published.

*Note of 00:07 UTC, 24 December, after eleven deployments, before any direction was counted:* **a call must be clean, and it must not be a knock.** We drew the 15 calls that voted after nine deployments as spectrograms, without their direction. Nine were clear calls. Three were faint pulsed noise at Cross Seamount and three were blurs that could be anything. Among the calls with a line that do not vote, two were knocks of the mooring at Cross. So two more rules, both in [beat.py](beat.py) and in the second program:

1. *Clean.* Take the energy averaged over 0.6 ms, as for the clicks, less 1.5 times its median from 1 s before the call to 1 s after it, nothing below zero. Of its sum from 30 ms before the first click to 30 ms after the last, **at least 60% must lie between 4 ms before and 16 ms after the call's clicks**.
2. *Not a knock.* Sum the squared signal from 10 ms before to 20 ms after each click of the call, less the noise (its median from 1 s before the call to 1 s after it, over 0.455). Do this in the band of the clicks and in a second band, 0.3 to 1.5 kHz, with the same kind of filter. The low band must hold **less than 100 times** the energy of the band of the clicks.

The limits come from 70 such pictures of calls with a line, from the first ten deployments. They keep all 33 that look like calls, 13 of 14 that we could not judge and 5 of 23 that do not look like calls. The two knocks have 470 and 1,100 times as much low sound, every other call 70 times at most. For the blind look above, the agent also sees a spectrogram of each voting call, from 1.5 s before to 3 s after it starts, and writes down "call" or "not clear". The page gives the count with clear calls only beside the main one.

*Note of 00:11 UTC, 24 December, after thirteen deployments, before any direction was counted:* three side counts without a vote. (a) Fast calls of exactly five clicks alone, since off Dominica the fast calls that go with the way down are mostly calls of five even clicks (5R1, T-1947). (b) Encounters that have both kinds of call, side by side. (c) The count without the checks of beat.py. The second program now adds up its table faster. Its numbers are the same.

*Note of 00:41 UTC, 24 December, after 21 deployments, before any direction was counted:* one more side count without a vote. If the caller leaves while others stay at its depth, the line of the others can be the stronger one. So we also count a caller as going down if **any** line of 0.3 ms/s or more from its own echo scores within 2 of the best one. This is the count most in favour of diving. [score.py](score.py) also adds up the blind look, and [lines.py](lines.py) draws every caller that votes, with its line, for the page.

*Note of 01:15 UTC, 24 December, after 27 deployments, before any direction was counted:* **a call must be heard above 3 kHz.** With the first recorder at Tinian the number of encounters jumped from 19 to 35. We looked at its calls, without their direction. They are trains of 10 to 15 pulses, 90 to 115 ms apart, between 1.5 and 2.8 kHz. They swell and fade and come back every 2 to 4 s, all through the minutes we drew, on dates from July to October. They would have been most of our fast calls. We do not know what makes them. At Pearl and Hermes on 3 February 2018 the calls stood between the rising cries of a humpback, and they faded above 3 kHz too. Humpbacks do click, with peaks at 0.8 and 1.7 kHz ([Stimpert et al. 2007](https://doi.org/10.1098/rsbl.2007.0281)), while the coda clicks of sperm whales are centred at 7 to 9 kHz ([Madsen et al. 2002, J. Exp. Biol. 205:1899](https://scispace.com/pdf/sperm-whale-sound-production-studied-with-ultrasound-time-4wdsyyaiqs.pdf)). So a fourth check in both programs, by the name of *high*. For each click of the call sum the squared signal in the band 3.0 to 4.8 kHz from 4 ms before to 16 ms after it, and divide by what the noise alone gives in that time (its median as above, over 0.455). Subtract 1 and average over the clicks. This must be **4 dB or more, and at most 7 dB less than the same number for the band 1.3 to 2.8 kHz**.

The limits come from the practice recordings at Ladd, which are not part of the test: all 52 calls that pass the other checks there also pass this one (lowest 5.0 dB, largest fall 6.5 dB). In the test so far it keeps 24 of 25 such calls at Wake, Cross, Hawaii and Saipan, 26 of 45 at Pearl and Hermes, 3 of 14 at Kauai and 2 of 134 at Tinian. Before choosing we judged 108 spectrograms without name, place or measure. The check keeps 23 of the 31 that look like calls, 27 of 37 that we could not judge and 3 of 40 that do not look like calls. The eight clear ones that it drops come from two recordings at Pearl and Hermes, one of them the humpback's. Limits from 2 to 5 dB, or a fall of 6.5 to 8 dB, keep the same clear ones. [score.py](score.py) also gives the count without this check, without a vote.

*Note of 03:24 UTC, 24 December, after 45 deployments, before any direction was counted:* **less low sound, and the eye must agree.** At one more recorder at Pearl and Hermes the encounters jumped again, from 25 to 46. The new calls, 20 of them, are mostly pulses 60 to 100 ms apart, in bursts, that reach from 0 to 5 kHz without a gap, on 17 August and from 22 October to 14 November 2011. We take them for the mooring or the electronics. Their low sound is 50 to 98 times the energy in the band of the clicks and so slipped just under the limit of 100. That limit was set when pulses that we now know from a humpback still counted as clear calls. Among the calls that pass the other checks, the 52 at Ladd reach 0.7 times, the 23 that we had judged clear 7 times, the 27 doubtful ones 6 times, and the three that are no calls start at 30 times. So the low band must now hold **less than 16 times (12 dB)** the energy of the band of the clicks. Any limit from 10 to 16 dB leaves the same encounters.

Since rules like these can only catch the noises we have met, the verdict now has a second condition: **it stands only if the count with clear calls alone, by the blind look, gives the same verdict. If not, the result is undecided.** This can only make the test harder to pass, in either direction.

We also repeated the test with planted lines in the noise of Pearl and Hermes, Wake and Cross Seamount: 2,520 calls, 363 read, every one within 0.2 ms/s of the truth. After a fast start 12% of level callers were read and 11% of sinking ones, after a slower start 18% and 19%. So the factor 1.4 above is on the safe side there.

## What could fool it

| Rival | Guard |
| --- | --- |
| The reader cannot see a dive, or a diving whale turns its beam away from the surface | The planted lines above, and the share of sinking lines in ordinary clicking, where whales do dive |
| The whale swims towards the recorder | It would also swim away: rising lines are counted beside sinking ones |
| Echo off the seabed taken for the surface | Delays under 30 ms are not used. Repeat with 60 ms and more |
| Fast calls are made at another depth, or are pieces of hunting buzzes | Counts within bands of delay |
| The caller was already going down | The same line read 3 to 60 s before the call. Which forecasts better, the start or the movement before? |
| Another whale at the caller's depth is followed | Cannot be excluded. It blurs both groups |
| One place or one long encounter decides | One vote per encounter, results by place, intervals from resampled encounters |
| Not a sperm whale | More than one pulse, a surface echo, a bout and the four checks of beat.py are all required |
| Cutoffs | Going down from 0.2 and 0.5 ms/s, fast below 400 and 600 ms, score 8, calls outside bouts |

The result stands whatever it is. Callers in the top 20 m or so cannot be read, which leaves out the calls least likely to come from a dive. If the clue carries over, whether *transferred* is passed for CALLER is a question for the maintainer, since *held* is still open. A call that goes with a dive does not announce it, and nothing here is about a listener.
