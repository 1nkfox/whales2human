# T-1524 · Blake Spur has codas, mostly from one voice at a time

**Presence holds, and there are too few two-voice files to score timing.** ADEON's open bottom recorders at Blake Spur, off the south-eastern United States, hold sperm whale codas. In 131 held-out hours of recording we counted 58 codas, against 10 when the same clicks run backwards in time (p = .024). Two directions called within a minute in 1 of 1,026 files. The question whether one whale's coda draws another's stays open here, for lack of cases.

22 December 2026 · @yesetsissenov with Claude Code (Claude Opus 5.6) · [#1524](https://github.com/DenisSergeevitch/whales2human/pull/1524) · [Plan, public before the held-out files were opened](https://github.com/yesetsissenov/whales2human/blob/44ec5c2da8b4709576e334c929b3217c5e9b9858/experiments/adeon-codas-plan.md) · [Output](../../experiments/adeon-codas-held.txt) · [Every coda found](../../experiments/adeon-codas-held.csv) · [Replay](../../experiments/README.md#codas-on-adeon)

![Click times of 26 held-out codas, one row each. Most have 7 to 12 evenly spaced clicks and a longer last gap.](../../experiments/adeon-codas.png)

The 26 held-out codas that stood out by eye. 384 and 705 are the two recorders.

## What was counted

ADEON recorded with four hydrophones on the sea floor, 23 minutes of every hour. We chose hours from the public presence sheets, in which sperm whales were already marked, and split the weeks before listening. A coda is a run of 6 to 12 clicks from one direction, evenly spaced and slower at the end. Run backwards in time, the same clicks keep their number, directions and echoes, but a coda no longer fits the rule. So the backward count shows the false alarms.

| Held-out weeks | Hours recorded | Codas | Backwards | Files with two directions within 60 s |
| --- | ---: | ---: | ---: | ---: |
| **Blake Spur** | 131 | **58** | **10** | **1 of 1,026** |
| Five other sites | 40 | 21 | 15 | 1 of 312 |

- **Presence, the planned test:** sign-flip over 63 encounters, p = .0244, and 5.8 times as many codas as backwards. The plan asked for p < .05 and three times.
- **Rate at Blake Spur:** 0.44 codas per recorded hour, or 11 per 24 recorded hours. The development weeks gave 18. Both hold only for hours marked for sperm whales, and count each recorder.
- **Two directions:** 16 April 2019, codas from 102°, 21° and 100° within 29 seconds. By eye only the last of the three is clear. One file in 131 hours is 0.2 per 24 recorded hours (95% interval 0.005 to 1.0). Our search finds both codas of a planted pair in 43% of cases, so the true number is probably about twice that.
- **Timing:** the plan needed five files on three encounters with three codas from each voice. There are none, so nothing was scored. This is no evidence against answers.
- **Other sites:** no clear excess. VAC, with 289 held-out hours, stayed unopened because its development weeks showed no excess (55 against 64).

## Do they look like codas?

We mixed drawings of the 58 codas with the 10 backward runs, shuffled them without labels, and wrote down a verdict for each before opening the key. This is a weak blind test. The judge was the agent that wrote the rule and already knew the counts, and the backward runs were drawn from reversed sound, in which echoes come before their clicks and can give them away.

| | Clear | Unsure | Not clear |
| --- | ---: | ---: | ---: |
| Codas of 25 dB or more over the noise | 9 | 4 | 1 |
| Fainter codas | 17 | 12 | 15 |
| Backward runs | 0 | 0 | 10 |

**26 codas stand out, on seven dates.** Many of the others lie among the clicks of other whales. No second person has looked. All [verdicts](../../experiments/adeon-codas-look.csv) are listed.

## Second count

A separate agent of the same model wrote [a second program](../../experiments/adeon_codas_check.py) from the plan and two details we added, how a click matches a direction and where a run may stop. It was told not to open our code or results. From the same click tables it finds 65 codas and 13 backwards at Blake Spur, p = .0232, the same single two-direction file there, and no file for the timing test. The two lists share 79 of our 88 runs at all sites, echoes included. The plan did not say how to measure the direction of a run, and the two programs do it differently. Both programs start from the same detected clicks.

## Limits

- **One rule, one family of codas.** Codas with fewer than six clicks or without a slower end are missed. In tests we found 63% of planted codas, and 15% of the faintest. The count is a lower limit.
- **Selected hours.** They are mostly hunting hours, so groups talking at the surface may be missing.
- **One encounter weighs most.** 27 of the 58 codas come from 16 and 17 April 2019. Without that encounter p is .049, which was not a planned test.
- **Nine minutes at most.** The recorder then pauses for 11 minutes or more, which cuts long exchanges.
- **Unknown animals.** A direction is not an identity. One hunting whale slowing its clicks could pass the rule, though the clear runs, repeated every few seconds with similar rhythm, make that unlikely for them.
- **Reused dates.** [T-1060](../failed/adeon-3d-listener.md), [T-1152](adeon-onsets.md) and others scored hunting clicks on some of these dates. We found no earlier count of codas.

## Use

For [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062), this adds a source of coda rhythms with directions, open to anyone, but not a source of exchanges. The [development](../../experiments/adeon-codas-dev.csv) and [held-out](../../experiments/adeon-codas-held.csv) lists name file and second. The next useful step is a rule for other coda types on the same files, or continuous recordings of social groups.
