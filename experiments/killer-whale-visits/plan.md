# Do sperm whales fall silent when killer whales are heard, without any experiment?

Plan of 24 December 2026, @NikitaZhidkov with Claude Code. Committed before the score.

## Question

Killer whales sometimes attack sperm whales. Off Norway, researchers played killer whale sounds to five tagged male sperm whales. All four that were hunting clicked less or fell silent ([Curé and others 2013](https://doi.org/10.1038/srep01579)). Is the same seen when real killer whales pass a recorder on the sea floor? If so, we would have a natural case of a sound with a known meaning, and a yardstick for how a strong reaction looks on one microphone.

**Test.** In the hours after killer whale calls begin, are sperm whale clicks rarer than at the same recorder at the same time of day on nearby days that began the same way?

## Closest results

- The playbacks above, and [Isojunno and others 2016](https://doi.org/10.1890/15-0040): less hunting during killer whale sounds, five tags. Outcomes known, not used here except for the size of effect to look for.
- [T-89](../../theories/failed/positive-control.md) used those playbacks as a control for tag data. [T-2592](https://github.com/DenisSergeevitch/whales2human/pull/2592) asked what killer whales do on hearing pilot whales.
- [Rice and others 2021](https://doi.org/10.1007/s00227-021-03884-1) describe seasons of both species at these recorders, not hours around a visit. A search found no published test of this question.

No recording is shared with the tag or coda data of this project. What would separate the explanations is a drop that starts with the calls, lasts into hours without calls, and has no mirror image before the visit.

## Data

| What | Source | Who marked it |
| --- | --- | --- |
| Sperm whale clicks: for each hour, how many of twelve 5-minute bins hold clicks | Posdaljian and others 2024, [Dryad](https://doi.org/10.5061/dryad.4tmpg4fg2), CC0 | a program, checked by analysts |
| Killer whale whistles and pulsed calls: start and end of each bout | drawings of day against hour in four public reports of the Scripps Institution for the US Navy ([538](https://cetus.ucsd.edu/docs/reports/MPLTM538-2012.pdf), [546](https://cetus.ucsd.edu/docs/reports/MPLTM546-2013.pdf), [551](https://cetus.ucsd.edu/docs/reports/MPLTM551-2014.pdf), [646](https://cetus.ucsd.edu/docs/reports/MPLTM646-2020.pdf)) | an analyst, by eye, other people than above |
| Exact times of 46 killer whale bouts | printed on the pictures of Rice and others 2023, [Dryad](https://doi.org/10.6076/D1VS3R), CC0 | the same team |
| Second place, Quinault Canyon off Washington | reports [535](https://cetus.ucsd.edu/docs/reports/MPLTM535-2012.pdf), [542](https://cetus.ucsd.edu/docs/reports/MPLTM542-2013.pdf), [550](https://cetus.ucsd.edu/docs/reports/MPLTM550-2014.pdf), and file names of DCLDE 2027 | analysts |

Checksums: [inputs.sha256](inputs.sha256). The two species were marked by different people in different years, so attention to one cannot have cost marks of the other. The drawings and the times read off them are not copied here.

**Reading the drawings.** [read_plots.py](read_plots.py) finds the blue bars and turns pixels into days and hours. One pixel is 2.5 to 5.4 minutes wide. The rows run 0.1 to 0.4% longer than their date labels say. The day offsets of the Gulf drawings were set with the drawings of sperm whale clicks in the same reports, which must match the hourly table, and with the exact times. This used no comparison between the species.

- On the right day the drawn and the tabled sperm whale clicks correlate at .67 to .89 in all eight panels, one day off at most .40.
- 44 exact times fall on a bar of the same day and hour. 11 fall in a drawn period where no bar is. These are added as visits, with 22 from periods without a drawing.
- Bars that run into midnight go on at 0 h of the next day where a next bar exists (14 of 14).

Output: [results/reading.txt](results/reading.txt).

## What was already seen

- Structure, coverage and overall share of hours with clicks at each place.
- The drawings of killer whale calls. The drawings of sperm whale clicks for 2017 to 2019 and for Quinault 2012 to 2013 were looked at by eye, separately, for the axes.
- **By mistake, one count from after the visits.** The count program first also printed in how many visits at the main recorder sperm whales clicked in the three hours after the last call: 81 of 162, against 85 before the first call. This hints that whales do not all vanish. The question, the measure and the comparison existed before it. Two limits were set after it: "no" asks for less than a quarter missing instead of a third, and the mirror condition of "yes" was tightened from the 10% to the 5% point. Both make their answer harder to reach.

## Counts before the score

[results/count.txt](results/count.txt)

| Place | Visits | with sperm whales in the 3 h before |
| --- | --- | --- |
| Kenai slope (CB), 900 m deep | 162 | 85 |
| Kodiak slope (KOA) | 17 | 3 |
| Pratt Seamount (PT) | 30 | 1 |
| Quinn Seamount (QN) | 40 | 2 |
| Abyssal site (AB) | 3 | 0 |
| Quinault Canyon (QC) | 40 | 0 |

So **the test rests on one recorder**, in seven calendar years between 2011 and 2019. Quinault cannot serve as a second place: sperm whales click there in only about 4% of hours. The result without the main place cannot be asked for. Instead each recording year is left out in turn.

Most visitors at CB were of the type "possible resident", which eats fish. One known bout there is of mammal eaters.

## Rules

- **Visit.** All calls at one place with less than 12 h between them. The clock hour of the first call is hour 0.
- **Sperm whales around.** At least one 5-minute bin with clicks in hours −3 to −1. Only such visits count.
- **Measure.** Share of 5-minute bins with clicks in the first three hours among +1 to +6 in which no killer whale call or click is drawn. A call cannot hide a sperm whale in an hour without calls. Visits without such an hour are left out and counted.
- **Comparison.** Hours at the same place, 2 to 30 days away, within 2 h of the same time of day, with no killer whale from 12 h before to 6 h after, and the same state before: clicks in hour −1 none, up to half or more than half of bins, and the same for hours −3 and −2 together. The same later hours are averaged. If fewer than 5 are found, up to 60 days away. If still fewer, the visit is left out.
- **Score.** Missing share = 1 − (sum over visits of the measure) / (sum of the comparison). 0 means no change, 1 means silence.
- **Mirror.** The same with time reversed: visits with sperm whales in the three hours after the last call, looking back at the call-free hours before it. If killer whales only come when sperm whales are few, both directions show it. If calls silence whales, only the forward one does.
- **Range.** Whole weeks drawn again 1,000 times.

| Answer | Condition |
| --- | --- |
| Yes, they fall silent or leave | the 95% range of the missing share is above 0, the share is at least .15, it is larger than the mirror (5% point of the difference above 0), and it stays at .10 or more without any one recording year (May to April) |
| No, not by a quarter | the 95% range ends below .25 |
| Undecided | otherwise |

Reported only: hours 1 to 3 with or without calls (hiding possible), number of clicks instead of bins, and visits with no sperm whale before (do fewer arrive?).

## Can the test see it? Can it be fooled?

[results/trials.txt](results/trials.txt). 280 made-up sets per row. Real visits are moved together by whole days, week by week, to times without killer whales. The clicks stay as recorded, with all their own rhythm, gaps and shared busy days.

| Planted | yes | no | undecided |
| --- | --- | --- | --- |
| Nothing | .00 | .86 | .14 |
| Calls hide all clicks while they last, nothing else | .01 | .86 | .13 |
| Killer whales come where sperm whales are few | .05 | .29 | .66 |
| 25% of visits silence all whales until 6 h after the last call | .59 | .01 | .39 |
| 35% of visits | .85 | .01 | .15 |
| 50% of visits | .98 | .00 | .02 |
| 50% of visits, clicks back 1 h after the last call | .75 | .01 | .24 |
| 75% of visits, back after 1 h | .99 | .00 | .01 |

**Size to expect.** In the playbacks 4 of 4 hunting whales reacted, 3 of 4 gave up the dive. A recorder also hears sperm whales too far away to hear the killer whales. If half of those heard are in earshot, about three visits in eight would go quiet, close to the row of 35%.

## What it cannot show

- That a certain whale heard a certain call. Distances are unknown.
- Whether whales fell silent or swam away. Both empty the hour.
- Anything about killer whales that hunt in silence, as mammal eaters mostly do.
- Much about mammal eaters at all. An answer of no is about ordinary, mostly fish-eating killer whales on one Alaskan slope.
- A short silence that ends with the calls. The first call-free hour is on average the second or third after the first call.

## Commands

Python with numpy, scipy and pillow, and `pdfimages` of poppler. One processor, under three minutes.

```sh
python3 -I read_plots.py GULF_REPORTS QUINAULT_REPORTS WORK
python3 -I visits.py AllSites_HourlyBinaryData.csv WORK count
python3 -I visits.py AllSites_HourlyBinaryData.csv WORK trials 280 2
python3 -I visits.py AllSites_HourlyBinaryData.csv WORK score
```
