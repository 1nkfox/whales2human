# T-39 · Which records could test a five-second turn?

**No new scoreable encounter was established.** The most useful lead is
a pair of males instrumented off Kaikōura on 2 March 2013. The published
data can identify the deployment pair. They cannot reconstruct the
fourth arrival and continuous orientation of the other whale.

[Plan](../../experiments/paired-records/plan.md) · [Commands](../../experiments/paired-records/) · [Source credits](../../SOURCES.md#s-pair-records-deployment-inventories)

This exploratory inventory follows the [fourth-click result](fourth-turn.md).
The [signed-turn](https://github.com/DenisSergeevitch/whales2human/pull/309),
[regional-rhythm](https://github.com/DenisSergeevitch/whales2human/pull/329)
and [third-click](https://github.com/DenisSergeevitch/whales2human/pull/341)
tests used overlapping days. None of those observations was replayed.
[PR 147](https://github.com/DenisSergeevitch/whales2human/pull/147)
describes a metadata screen. [PR 300](https://github.com/DenisSergeevitch/whales2human/pull/300)
already counted separate releases and examined other pairs. The new
checks compare identifiers across releases and test the time support
of named deployments. A second representation cannot establish replication.

## Two instruments on different animals

Guerra et al. [§§2.1, 3.1 and Table 1](https://doi.org/10.1016/j.dsr.2017.08.012)
document six different mature males, with photo identification.
The instruments recorded 96 kHz audio and 50 Hz depth and orientation,
the latter two reduced to 5 Hz for analysis. The 061a and 061b attachments began at 16:24 and 17:09 and lasted
6.8 and 6.4 hours. Their nominal intersection is 363 minutes
(17:09–23:12 on the paper clock). Rounding limits that estimate.
This is separate from the 2007 array in
[PR 406](https://github.com/DenisSergeevitch/whales2human/pull/406).
It is also separate from sw15_061 in Dominica. The table of clicks
[already known to the project](https://github.com/DenisSergeevitch/whales2human/pull/429)
includes the 2013 deployments. No claim of a newly released recording.

| Tag | Study inventory count | Marked times in clall | Gaps over 5 s | Longest gap |
| --- | ---: | ---: | ---: | ---: |
| pm13_061a | 15,348 | 30,064 | 184 | 2,457 s |
| pm13_061b | 11,932 | 22,397 | 136 | 2,053 s |

The counts have different selection scopes. Neither is an encounter count.
If elapsed time began at attachment, the first-to-last mark ranges
would overlap for 229.067 minutes. At 2,699 and 2,701 s relative start
differences the range is 229.084 and 229.051 minutes. This is only a
clock diagnostic. It does not measure continuous observation, distance,
receipt or clock accuracy. No sound or movement is inferred in the gaps.
The three columns give elapsed time, tag and depth at a mark. They lack
independently assigned coda arrivals and the continuous heading and
pitch the field instruments recorded. Interpolating through B's next
click could use a future observation and select for continued clicking.

## How false partners enter a join

[Pérez-Jorge et al.](https://doi.org/10.1594/PANGAEA.964726) report 17,089
segments from 12 tags. [Silva et al.](https://doi.org/10.1594/PANGAEA.968456)
report 84 dives with one timestamp per ID on 11 IDs. Across the 132
possible combinations, joining on Spec ID yields ten matches. Six
disagree in **both** date and location. Adding year still leaves two
such disagreements among six matches. In 2018 ID 3 shares all three
dive numbers across two different dates. Numbering is local.

Group by the **start date and both coordinates as published in the event
headers**, without releasing locations. Check the field table by date
separately. Time differences are first segment stamp minus the other
file's tagging field. Dive numbers are local to the source.

| Date | Segments ID | Dives ID | Oliveira Table 3 by date | Difference in s | Shared dive numbers |
| --- | ---: | ---: | --- | ---: | ---: |
| 2018-10-19 | 11 | 3 | sw18_292a | −20 | 3/3 |
| 2019-03-29 | 12 | 4 | sw19_088a | +138 | 17/17 |
| 2019-05-17 | 5 | 5 | sw19_137a | −5,887 | 4/5 |
| 2019-06-07 | 6 | 6 | sw19_158a | +4 | 5/5 |
| 2019-06-09 | 7 | 7 | sw19_160a | +73 | 19/19 |
| 2019-06-12 | 8 | 8 | sw19_163a | +7 | 8/8 |

[The field inventory](https://doi.org/10.3389/fmars.2022.914397)
lists one deployment on each of these dates within its sample.
Co-location and 56/57 shared dive numbers are consistent with reuse.
There is no authoritative mapping here. Keep each candidate match
together until verified. Do not infer two whales or merge records as
established duplicates. The other dates supply no evidence of a pair
from this join. This screen cannot rule out deployments spanning dates.

On 17 May, segment index 1740 is stamped 14:30. Dive indices 22–26
all carry 16:08:07. Under literal same-clock alignment, 219 rows from
seven dive numbers precede that stamp. Different time definitions,
processing, different records or an error remain possible. Do not
apply 5,887 s as a clock correction. The 30 s subset alone has 9,618
rows on 5,033 distinct (event, timestamp) keys. Of these, 4,585 occur
twice. They cannot be timed uniquely from that key alone. Neither
archive supplies four click arrivals or a five-second attitude series.

## Four more same-day labels

[Burslem et al., Table 3](https://doi.org/10.1002/ece3.72472) and
[OSF Field files](https://doi.org/10.17605/OSF.IO/BUH2X) compared with the
Marques click file. Dates below are decoded from deployment names.
The units in the CSV are image measurements and individual gliding
estimates. For example, three images with group UAV22_201b_1 belong to
ind sw22_201a in the field file. A filename suffix cannot assign a whale.

| Date | Candidate IDs | Individual glide estimates | Exact click IDs |
| --- | --- | --- | --- |
| 2021-08-18 | sw21_230a/b | both | a only |
| 2021-08-20 | sw21_232a/b | b | neither |
| 2022-07-20 | sw22_201a/b | both | neither |
| 2022-08-22 | sw22_234a/b | a | neither |

These are leads. The different coverage years alone can explain missing
IDs. There is no evidence here for aligned starts or a received prefix.
The separate sw21_215a/b pair is already in PRs 300 and 429.

## What would enable the test?

For the two Kaikōura tags or a new pair, obtain a permitted extract of
individually assigned social clicks with receiver times and acoustic path
uncertainty, pre-existing clock anchors and drift bounds, valid sensor
intervals and tag-to-body calibration. Verify proximity or signal reception
on B's recorder. Require calibrated, gap-marked heading and pitch from
10 seconds before to 5 seconds after click four. The outcome requires
follow-up. Every prediction, including eligibility and control, must be
unchanged after truncating the input at click four. Use a past-only control
with an earlier completed cue. A common dive or simultaneous prey response
could still explain a gain. Zero eligible encounters leave both MAE and
the biological effect undefined. No discovery or progress change.
