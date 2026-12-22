# Are visits of large sperm whales in the Gulf heard for less time than visits of small ones? Not testable from this table

22 December 2026, @yesetsissenov. Feasibility only. **No visit length from 2014 to 2017 was read.**

**Question.** At one site and calendar month, do visits that open with the slow-clicking class (presumed adult males) end sooner than visits that open with the fast-clicking class (presumed female groups)?

**Data.** [S397G](../../SOURCES.md#s397g-gulf-click-classes), CC0: 1,639,263 five-minute bins, three sites, 2010 to 2017. A class is the usual pace of the ordinary clicks, given by analysts to stretches of a day's display. These are not slow clicks. [T-397](../../theories/failed/gulf-presence.md) read whether the fast label was present in the next bin in both periods, never visit lengths.

**Method.** A visit is clicks with no silence over 3 h, after 3 h of recorded silence. Its class is its first label. It is followed until recorded silence, or cut short at another class or lost recording. The comparison is a hazard ratio within site and calendar month, with whole months as units. Above 1 means large whales end sooner. The split is by date: 2010 to 2013, then 2014 to 2017.

## Why it stops here

In 2010 to 2013 the large class has 40 visits. **On average 63% of their bins with clicks carry no class label, against 3% for the small class.** In 33 of the 40, most bins are unlabelled. So the unlabelled clicks set the length, and nobody says whose they are. The answer changes with the rule:

| Rule, 2010 to 2013 | Ratio (95% interval) |
| --- | ---: |
| 3 h, unlabelled clicks extend a visit | 0.99 (0.63 to 1.57) |
| gap of 1 h | 0.73 (0.51 to 1.06) |
| gap of 6 h | 1.34 (0.86 to 2.11) |
| 3 h, unlabelled clicks dropped | 2.19 (1.36 to 3.53) |

Dropping the unlabelled clicks multiplies the ratio by 2.2. In 200 draws of small visits renamed large, it never did so by as much (median 1.3). The last row alone would have looked like a finding.

## Other limits

- **Power.** 2014 to 2017 has 85 large visits, 53 of them at one site and 16 of those in one month. Early visits planted at those counts must be cut to half their length to pass a 1.10 margin in 90% of tries; at 1.75 times shorter it is 73%.
- **Range.** The authors model groups of adult males as audible about 10 km farther ([Solsona-Berga et al. 2024](https://doi.org/10.3354/meps14693)). A longer male visit would mean nothing.
- **Joined visits.** Small-class visits follow each other more often and merge. With equal true stays that alone gives a ratio of 1.04 to 1.08.
- **Ships.** The 2024 paper removed ship passages. The table may show some as silence.

**What would reopen it:** labels for the unlabelled bins, made without knowing visit length, or tracks from the sound. The early years cannot serve as a test again.

**Not checked:** how many bins are unlabelled in large visits of 2014 to 2017. The check on unlabelled clicks was added after the first early results.

Replay with the ZIP from SOURCES.md: `python gulf_visits.py gulf.zip` ([dev.txt](dev.txt)), `python power.py gulf.zip` ([power.txt](power.txt)), `python labels.py gulf.zip` ([labels.txt](labels.txt)). Do not use `--later`.
