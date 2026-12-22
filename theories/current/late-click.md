# T-1767 · Can you hear one click ahead that a hunting whale will stop?

**A little. By our own rule the forecast is undecided, but the link behind it is plain.** A hunting sperm whale clicks with an even beat and pauses every minute or two. When a click comes 10 to 40% late, a pause follows 2.7 times as often as usual. When it comes on time or slightly early, half as often. The step from on time to 5 to 40% late points the same way in 147 of 148 tagged whales. As a forecast for places it has not seen, lateness adds little: the area under the curve goes from .713 to .733 (+.019, −.002 to +.039). Eight of 100 alarms are right, against one by chance and five without lateness.

2026-12-23 · exploratory, used data · @boris-timofeenko · [#1767](https://github.com/DenisSergeevitch/whales2human/pull/1767) · follows [T-1762](https://github.com/DenisSergeevitch/whales2human/pull/1762) · [Plan](../../experiments/late-click/plan.md) in [94a0f50](https://github.com/boris-timofeenko/whales2human/commit/94a0f505c0d8c55f0ae5fad5734a1455f89a8189), before any forecast was scored · [Output](../../experiments/late-click/results/)

## Why ask

[T-1762](https://github.com/DenisSergeevitch/whales2human/pull/1762) looked back from pauses and found the last gap about 7% longer. A listener, whale or human, has to look forward. Pauses are usually read as moments when the whale moves its air back ([Isojunno and Miller 2018](https://doi.org/10.3389/fevo.2018.00200), after Wahlberg 2002). We found no earlier report that the beat gives the pause away.

## The planned forecast

148 tags, 3.3 million usual clicks, 31,321 pauses of 3 s or more ([S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales)). The baseline knows how long the whale has been clicking, how long it usually does, its depth, its pace and the spread of its last gaps. Whole places and years were held out.

| Added to the baseline | Rise of the area (95%) | Gain in log loss, thousandths | Tags above zero, area |
| --- | ---: | ---: | ---: |
| **Lateness of the last two gaps** | **+.019 (−.002 to +.039)** | +0.42 (−0.52 to +1.20) | 74% |
| Placebo: lateness ten clicks earlier | +.000 | +0.01 (0.00 to +0.01) | 59% |

The plan asked for a sure gain, three quarters of the tags and a rise of .03. None of the three is met. The upper end lies above .03, so it is **undecided** and not refuted.

It helps in the Gulf of Mexico, off Norway and Dominica and in the tags without a listed place. It does harm off Delaware, New Zealand and in the Mediterranean, six or seven tags each. A model learned in one sea does not fit every other.

## The link itself

Explored after the score. The chance of a pause next is compared with that of the same tag, at the same length of series and the same depth.

| Latest gap against the five before | Share of gaps | Chance of a pause next, times the usual | Share of pauses |
| --- | ---: | ---: | ---: |
| 20 to 5% early | 19% | 0.5 to 0.6 | 10% |
| 5% early to 2% late | 44% | 0.45 to 0.52 | 21% |
| 2 to 5% late | 12% | 1.0 | 12% |
| 5 to 10% late | 9% | 1.8 (1.7 to 1.9) | 17% |
| **10 to 20% late** | 7% | **2.7 (2.6 to 3.0)** | 20% |
| 20 to 40% late | 4% | 2.7 (2.4 to 3.1) | 11% |
| 70 to 130% late, where lost clicks gather | 0.5% | 2.0 | 1% |

- **It is lateness and not any break of the beat.** Early clicks go with fewer pauses. Only gaps more than 20% short are near the usual again.
- **It is not lost clicks.** A lost click doubles a gap. Such gaps come before 1% of the pauses.
- **It is not only the end of a long series or depth.** Those are held constant here.
- The second program, planned, gives the same without holding anything: a pause follows 2.4% of late gaps and 0.6% of others, ratio 3.9 (3.5 to 4.7), above 1 in 146 of 148 tags.
- By sea the 5 to 40% late gaps stand at 1.2 in the Mediterranean and off Delaware, 1.7 off the Azores and 2.2 to 2.9 elsewhere. Gaps within 2% stand below 1 in all.

So 49% of the pauses come right after a gap that is 5 to 40% late, but such gaps are a fifth of all gaps. That is why the link is strong and the forecast weak: most late clicks mean nothing.

Measured against the whale's own jitter so far, lateness gives +.023 (+.001 to +.044). We tried that after the score, so it does not change the verdict.

## What it may mean

- The stop seems to be under way one or two clicks before it is there. The clicks may slow because pressure in the head is falling, or because the whale has begun to do something else.
- **For this project:** a hunting whale's next pause is a fair test bed for forecasts. It has 31,321 outcomes, and beating .713 is a clear task.
- A pause says nothing about calls or their meaning, and nobody has shown that whales listen for a late click.

## What to test next

Frozen for tags that are not in S429C, usual clicks with 20 behind them: a pause of 3 s follows gaps that are 5 to 40% late at least twice as often as gaps within 2%, in three quarters of the tags with 10 pauses.

## Limits

- The same series gave the idea in T-1762. Only the direction in time and the held-out places are new.
- Clicks were found by people and programs of others. If faint clicks at the end of a series are missed more often, some pauses start later than listed.
- Tags of one place and year are often one group of whales. The intervals of the forecast allow for that, those of the table draw single tags.
- For 32 tags the list gives no place. They are held out by the year of the tag name.

## Credit

Click times: Marques and colleagues and the teams behind the tags, [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales). An AI coding agent wrote the programs and the page under the direction of @boris-timofeenko.
