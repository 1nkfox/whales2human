# T-1255 · A neighbour's clicks do not change a hunting whale's next click

Two sperm whales click at the same time in the dark. Each could hear the other. **We looked for any change in one whale's rhythm, pace, pauses or path after the other's clicks or silences, and found none.**
An average reaction would have to be smaller than the limits below.

Owner @abarsegov, with a Claude Code agent. [#1255](https://github.com/DenisSergeevitch/whales2human/pull/1255). **Scored as planned.** Four of the seven test deployments met the entry rule. Nearly all data come from one of them.

## Test

Four-hydrophone landers on the Atlantic seafloor place each clicking whale, so we know when a click of whale A reached whale B. The [plan](../../experiments/adeon/neighbours-plan.md) and the code were frozen before
any 2019-2020 recording was opened. The comparison slides one whale's record against the other's within the same file. It keeps both rhythms, the hour, the group and the noise. In all, 1,668 ordered pairs in 183 files on 37 station-days.

| What B could change | Result | 95% limit | Limit set in advance | Effect planted in the data |
| --- | --- | --- | --- | --- |
| Next interval, by time since A's click reached B, 108,423 forecasts | largest of ten bins -0.24%, chi² 5.2 on 10 | within ±0.6% | ±1% | 3% planted, 2.4% found |
| Lock to A's clicks at any fixed delay | power 1.206 against 1.143, sd 0.027 | 2.3 sd | 3 sd | reached 3.9 sd |
| Slow changes of pace, 435 pairs | r = +0.002 | -0.015 to +0.018 | ±0.05 | 0.10 planted, 0.11 found |
| Pauses starting within 10 s after A's pause | 418 seen, 418.6 expected | ratio 0.92 to 1.07 | 0.80 to 1.25 | ratio 1.32 |
| Swimming towards the spot where A paused, 400 to 1,000 m away | 3 m less than by chance in 60 s, 582 pauses | -10 to +5 m | ±25 m | 20 m planted, 17 m found (9 to 25) |

## Verdict

**All five results lie inside their limits. By the letter of our plan the run is still void.** The plan said that a planted effect must push each test (except the second) beyond its limit. For the last row we planted 20 m against a limit of 25 m.
That could never work. The mistake is ours and it was in the frozen plan. The test does find the planted 20 m, and 30 m passes the limit (19 to 35 m), but we checked that afterwards. Read the last row as a bound from a sensitive test with a badly chosen check. The first four rows met their conditions.

## What it does not say

- Nothing about codas, surface behaviour, or whales closer than about 5 degrees apart as seen from the lander.
- Nothing about a rare or individual reaction. These are averages.
- Nothing about minutes to hours. The same whales [keep a common course](https://github.com/abarsegov/whales2human/blob/claude/adeon-shared-heading/discoveries/shared-course.md). They are not independent as travellers, only as clickers.
- The same errors sorted by time at the recorder, not at the whale, give chi² 24 on 10 (p = 0.007). One whale's click can hide another's from our detector. A study that uses the recorder's clock can mistake this for a reaction.

## False leads we met on the way

On the 2018-2019 recordings three effects looked real and were not. Six whales fell silent together because the noise of the instrument rose. Whales locked to a neighbour's rhythm because two echo paths of one whale had been taken for two whales.
An interval grew with depth because we had measured a surface echo. Each is described in the [plan](../../experiments/adeon/neighbours-plan.md#already-seen-exploratory).

## Checks

- VAC, HAT and JAX failed the entry rule. CHB entered with 12 pairs, and its vertical is doubtful. Without CHB nothing changes: 1,656 pairs, chi² 5.3 on 10, r = +0.002, pauses 417 against 417.8.
- Without the 15 files already scored in [#1060](https://github.com/DenisSergeevitch/whales2human/pull/1060) by @rskvazh, and without CHB: largest bin -0.24%, 2.6 sd for a fixed delay, r = +0.004, pauses 399 against 397.4, approach 4.5 m less than by chance.
- [T-1152](../current/adeon-onsets.md) by @weals-theater asked a related question on clips from the same recorders: does a speed-up on one track precede one on another? It had 2 usable cases of the 40 it needed.
  That study was the first recipient test on these landers. It found no bend in a whale's direction after a neighbour sped up or paused, and agrees with this one.
- We removed the days on which old and new landers recorded side by side, after scoring the first test site with them. That earlier score, 220,434 forecasts, was: chi² 7.9 on 10, r = -0.001, pauses 885 against 882.2, approach 2 m less than by chance.
- Three whales with tags in Norway gave the same answer for feeding buzzes ([T-95](shared-foraging.md)).

[Commands](../../experiments/README.md#neighbour-clicks) · [Sources](../../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)
