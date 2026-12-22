# T-1524 · Coda-like runs at Blake Spur, exploratory

**The planned test fails: 43 runs against 9 when the same clicks run backwards in time, p = .164.** We searched ADEON's open bottom recordings at Blake Spur, off the south-eastern United States, for runs of clicks shaped like sperm whale codas. In our first score, 58 against 10 with p = .024, ten encounters also had development dates two days away. The maintainer found this in review. Without those encounters the excess rests mostly on one encounter in April 2019. 22 of the 43 runs look clear by eye, which makes them a lead and not a finding.

22 December 2026 · @yesetsissenov with Claude Code (Claude Opus 5.6) · [#1524](https://github.com/DenisSergeevitch/whales2human/pull/1524) · Corrected after review the same day · [Plan, public before the held-out files were opened](https://github.com/yesetsissenov/whales2human/blob/44ec5c2da8b4709576e334c929b3217c5e9b9858/experiments/adeon-codas-plan.md) · [Output](../../experiments/adeon-codas-held.txt) · [Every run found](../../experiments/adeon-codas-held.csv) · [Replay](../../experiments/README.md#codas-on-adeon)

![Click times of 26 runs, one row each. Most have 7 to 12 evenly spaced clicks and a longer last gap. Four rows are hollow.](../../experiments/adeon-codas.png)

The 26 runs that stood out by eye. The four hollow rows come from encounters shared with development dates and are not scored. 384 and 705 are the two recorders.

## What was counted

ADEON recorded with four hydrophones on the sea floor, 23 minutes of every hour. We chose hours from the public presence sheets, in which sperm whales were already marked, and split the weeks before listening. We count a run of 6 to 12 clicks from one direction, evenly spaced and slower at the end, as some codas are. Run backwards in time, the same clicks keep their number, directions and echoes, but such a run no longer fits the rule. So the backward count shows the false alarms.

| Blake Spur | Encounters | Runs | Backwards | p |
| --- | ---: | ---: | ---: | ---: |
| **Corrected score** | **52** | **43** | **9** | **.164** |
| First score, withdrawn | 63 | 58 | 10 | .024 |
| First score without the run that lacks its quiet time | 63 | 57 | 10 | .027 |

**What was wrong with the first score**

- **Shared encounters.** The plan joins dates up to two days apart into one encounter, but we dropped only the days next to a development day. So 7 June 2020 was development and 9 June, with six runs, was scored. The review names ten such encounters. Our rule also links 25 April 2020 to a development date through a dropped day in between. That encounter has no runs, so leaving it out changes only the number of encounters, from 53 to 52.
- **An unsearched quiet time.** A run needs 0.3 s without clicks before it and 0.45 s after it. One run began 0.02 s after the search does, so nobody had looked before it. Runs now need the full quiet time inside the searched part of the file, forwards and backwards. Only this run fell out, and its encounter is one of the ten.

The program's self-test now fails if an encounter has both development and held-out dates. It does fail on the first split. Limits of the click rule are unchanged, and the development counts stay the same.

**What the corrected score says**

- **Presence, the planned test:** sign-flip over 52 encounters, p = .164. The plan asked for p < .05 and three times as many runs as backwards. The second condition is met (4.8 times), the first is not. Only seven encounters have unequal counts, four with more runs forwards and three with more backwards. The plan reads this as "the development codas do not carry over, no corpus". It does not show that Blake Spur has no codas.
- **One encounter weighs most.** 27 of the 43 runs come from 16 and 17 April 2019. Without it 16 are left against 9, p = .33.
- **Rate:** 0.42 runs per recorded hour, or 10 per 24 recorded hours, in 102 hours marked for sperm whales.
- **Two directions:** 1 of 798 files, on 16 April 2019, with runs from 102°, 21° and 100° within 29 seconds. By eye only the last of the three is clear. This is 0.2 files per 24 recorded hours (95% interval 0.006 to 1.3). Our search finds both codas of a planted pair in 43% of cases.
- **Timing:** the plan needed five files on three encounters with three runs from each direction. There are none, so nothing was scored. This is no evidence against answers.
- **Five other sites:** 21 runs against 15 backwards in 39 hours, no clear excess. VAC stayed unopened because its development weeks showed none (55 against 64).

## Do they look like codas?

Before the review we mixed drawings of the 58 runs with the 10 backward runs, shuffled them without labels, and wrote down a verdict for each before opening the key. This is a weak blind test. The judge was the agent that wrote the rule and already knew the counts, and the backward runs were drawn from reversed sound, in which echoes come before their clicks and can give them away. The table keeps the verdicts for the runs that are still scored.

| Scored encounters | Clear | Unsure | Not clear |
| --- | ---: | ---: | ---: |
| Runs of 25 dB or more over the noise | 7 | 4 | 1 |
| Fainter runs | 15 | 11 | 5 |
| Backward runs | 0 | 0 | 9 |

**22 runs stand out, on four dates, and 16 of them come from the April 2019 encounter.** In the first set it was 26 on seven dates. No second person has looked. All [verdicts](../../experiments/adeon-codas-look.csv) are listed.

## Second count

A separate agent of the same model wrote [a second program](../../experiments/adeon_codas_check.py) from the plan and two details we added, how a click matches a direction and where a run may stop. It was told not to open our code or results. We then made the same two corrections in it. From the same click tables it finds 49 runs and 11 backwards in the 52 encounters, **p = .141** (first score: 65 and 13, p = .023), the same single two-direction file there, and no file for the timing test. The two lists share 62 of our 69 runs at all sites, echoes included. Both programs start from the same detected clicks, and both took the split from us, so the second count could not catch the first error.

## Limits

- **One rule, one family of codas.** Codas with fewer than six clicks or without a slower end are missed. In tests we found 63% of planted codas, and 15% of the faintest. So real codas of other kinds may be there uncounted.
- **Selected hours.** They are mostly hunting hours, so groups talking at the surface may be missing.
- **Nine minutes at most.** The recorder then pauses for 11 minutes or more, which cuts long exchanges.
- **Unknown animals.** A direction is not an identity. One hunting whale slowing its clicks could pass the rule, though the clear runs, repeated every few seconds with similar rhythm, make that unlikely for them.
- **Reused dates.** [T-1060](../failed/adeon-3d-listener.md), [T-1152](adeon-onsets.md) and others scored hunting clicks on some of these dates. 16 April 2019, the date with most runs, was one of them. We found no earlier count of codas.

## Where confirmation could come from

It needs encounters without development dates, and every such date we marked at Blake Spur is now used. We see three sources.

- **Unopened dates of the same recorders.** 253 recorded dates between November 2018 and December 2020, in 44 groups, lie at least three days from every date we marked. Neither an analyst nor the archive's detector reported sperm whales in the hours sheets we used, so there may be few. A test there needs its own public plan, with the rule unchanged.
- **The earlier recordings, from 2017 on.** They have separate 8 kHz channels, so they need a rule that works without directions.
- **New recordings of social groups**, best without pauses.

For [#1062](https://github.com/DenisSergeevitch/whales2human/issues/1062) this is a list of places to listen, with file and second ([held out](../../experiments/adeon-codas-held.csv), [development](../../experiments/adeon-codas-dev.csv)). It is not a checked coda corpus and not a source of exchanges.
