# Does the click pace heard off Monterey last for hours?

@yesetsissenov with Claude (Opus 5.6, Claude Code) · 2026-12-22 · plan, frozen before any table after 10 December 2018 was opened

We wanted to know whether a sperm whale keeps its own click pace for hours, so that pace marks the animal.
**One hydrophone cannot show that.** It hears trains of clicks, and nothing tells us that two trains an hour apart come from
one whale. What it can show is narrower: whether the pace heard now says something about the pace heard hours later in the
same visit, beyond season and time of day. That is what we test.

## What is new

[#1267](https://github.com/DenisSergeevitch/whales2human/pull/1267) left personal click pace open; it used codas and their
starts. [#470](https://github.com/DenisSergeevitch/whales2human/pull/470) used the Monterey click table only to pick
half-minutes. The open [#1568](https://github.com/DenisSergeevitch/whales2human/pull/1568) looked there for codas. We found no
page or open pull request that follows search-click pace over hours. Published work was searched only once, briefly.

## Data

[S470O](../SOURCES.md#s470o-monterey-catalogue), Oestreich and colleagues, MIT, commit `3b83f194`. We use their raw daily
detections (`data/BLED`, git tree `330074ee`). Their released click table keeps only runs of gaps that round to the same
quarter second, which makes pace look steady by itself.

- **Development:** 1,197 daily tables, 1 August 2015 to 10 December 2018. All were read and scored.
- **Held out:** every later table. Same border as in our plan for the accuracy of the table, which lists the reserved visits.
- **Already seen:** a count of rows, dates and trains per visit covered all years of the released table. Before we took over
  the border, the train finder also ran on tables of 11 to 31 December 2018. Only totals pooled with the other years were
  printed, no pace. Those results are not used.

## Trains, visits, hours

- Marks are linked into a train when each gap (0.35 to 2.5 s) differs from the one before by less than 15%. There is no rule
  for how far pace may drift over a train.
- A train counts with 20 or more clicks, a median change between gaps under 5%, less than one other mark per second, and a
  mark halfway through fewer than 40% of its gaps. The third rule mostly leaves whales that click alone.
- Marks put at random times, as many per 10 s, gave no such train in the whole development set. The real tables gave 8,798.
- Dates with trains at most two days apart are one visit. The pace of a clock hour is the median over its trains.

## Do missed clicks invent slow whales?

We dropped clicks from 206 clean trains and put them into 40 other days (1,200 trains per line).

| Clicks lost | Planted trains found | Found trains with twice the true gap |
| --- | --- | --- |
| none | 96% | 0% |
| 10% at random | 57% | 0.2% |
| 20% at random | 15% | 0% |
| 20% in runs | 71% | 0.1% |
| every second click, half the time | 12% | 93% |
| every second click, 80% of the time | 53% | 98% |

Random loss hides trains but does not slow them. Losing every second click does, and the table cannot reveal it. In the real
data trains that follow each other within two minutes differ by a factor of 1.9 to 2.1 in 92 of 5,857 cases, no more than
the ratios beside it (134 and 55). So we see no sign that this is common.

Our first version had no rule about the mark halfway. With 10% loss it doubled the gap of 23% of the trains it found, and
such neighbours stood out (327 against 192 and 116). We added the rule because of this. The main development result hardly
moved (gain 0.179 before, 0.181 after).

## The reading

For two hours of one visit, 2 to 6 clock hours apart (at least one hour between the trains, longer than most dives), take
the difference in log pace. Compare it with the mean difference between the first hour and hours of other visits, in the same
or a neighbouring month and within an hour of the same time of day. **Gain** = other visits minus same visit, averaged per
visit. The visit is the unit; p comes from 20,000 random signs, one-sided.

| Development, 2015 to 2018 | Visits | Closer in the same visit | Gain | Correlation |
| --- | --- | --- | --- | --- |
| next hour | 118 | 114 | 0.246 | 0.75 |
| **2 to 6 h** | **111** | **99** | **0.181** | **0.58** |
| 7 to 12 h | 91 | 78 | 0.113 | 0.34 |
| 18 to 30 h | 72 | 43 | 0.040 | 0.11 |
| 42 to 54 h | 53 | 36 | 0.018 | 0.11 |

These are development figures, with the rules made on the same data. They are not a confirmation.

- The loss with time holds inside the 68 visits that have both lags (larger at 2 to 6 h in 47, mean 0.114).
- Against hours with a similar number of other marks the gain is 0.150. Only among fast trains (0.45 to 0.75 s) it is 0.056,
  only among slow ones (0.75 to 1.15 s) 0.026. So most of it is the difference between fast and slow clickers.
- **No sign of a whale coming back to its pace.** When the pace of a second hour differs from the first by over 20%, a third
  hour lies near the second (28% within a quarter of the step) more often than near the first (20%), with no peak at the first.
  Two resident whales with their own paces could give such a peak. Its absence does not refute them: the first may have left.

## Power

Pace was shuffled among hours of the same season and time of day, then part of its variance was made common to 8 hours of a
visit. 100 tries each.

| Share made common | 0 | 0.2 | 0.3 | 0.4 | 0.5 | 0.6 |
| --- | --- | --- | --- | --- | --- | --- |
| Main test passes, 110 visits | 0% | 29% | 56% | 77% | 92% | 98% |
| Main test and decay pass | 0% | 11% | 30% | 55% | 72% | 90% |

About 83 of 110 visits were usable. We expect about as many in 2019 to 2022. A small effect would be missed.

## Held-out test, once

Only after this plan is public, and only if the check of the table finds that most listed clicks are sperm whale clicks.
Run `trains` and `score` with `--held-out`. Nothing is tuned.

| Outcome | Reading |
| --- | --- |
| Fewer than 40 usable visits | Too few. Counts only. |
| Main: gain 0.05 or more and p < .01; also against hours with like noise, p < .01; and decay, p < .05 | Pace heard off Monterey lasts for hours within a visit and fades by the next day. |
| Main and noise pass, decay does not | Visits differ in pace. Whether it fades is open. |
| Main passes, noise does not | The loudness of the sea may explain it. Not shown. |
| Main fails | Not confirmed. With 80 or more usable visits and a gain under 0.05, the development result is contradicted. |

The two pace bands, the 7 to 12 h lag, the factor-two check and the returning pace are reported and decide nothing. Other
plans may use the same visits, so this p value is one of a family.

## Strongest rivals

1. **A type of whale, not a whale.** Females and young click faster than large males. One group passing for hours gives the
   same result with no animal keeping its own pace. The band rows show how much is left inside one type.
2. **Shared conditions.** Prey at one depth for some hours would set the pace of every whale there.
3. **Another source.** A machine ticking at 0.5 to 2 s would be steady for hours. Without the trains steadier than 1% per gap
   the gain stays 0.182.

No outcome says that pace identifies a whale. That needs a second mark of the animal: the pulse interval inside its clicks,
which tells its size and may be readable in the public sound, or direction from more than one hydrophone, or tags.

## Replay

Fetch the daily tables named above into `DATA_DIR/raw`, then with numpy 2.3.5, scipy 1.16.3 and numba 0.68.1:

```sh
python3 -s experiments/monterey_pace.py trains DATA_DIR
python3 -s experiments/monterey_pace.py score DATA_DIR
python3 -s experiments/monterey_pace.py gaps DATA_DIR
python3 -s experiments/monterey_pace.py power DATA_DIR
```

Expected output: [monterey-pace-development.txt](monterey-pace-development.txt).

**Added on 22 December 2026, before any held-out table was opened.** The program took whatever tables it found, so an
incomplete download could have spent the one held-out score. `trains` and `gaps` now stop unless all 1,197 development or
1,443 held-out tables are there with the content of commit `3b83f194` ([names and git hashes](monterey-pace-tables.txt),
read from the listing of the archive alone). `monterey_pace.py test DATA_DIR` checks the refusal. No rule, number or
threshold of the plan changed.
