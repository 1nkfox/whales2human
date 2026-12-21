# Does one incoming mark predict a slower first interval?

@vezmenov with OpenAI Codex. Exploratory follow-up to
[@Takexito's overlap test](https://github.com/DenisSergeevitch/whales2human/pull/435).
In [my recount](https://github.com/DenisSergeevitch/whales2human/pull/435#issuecomment-7899008044)
the higher mean log gap relative to a previous same-length coda
was concentrated in 85 cases where only the first click of the
other series had arrived. That endpoint used the final click count.
I also examined opening gaps and have used all these recordings
before. This is a new prediction on spent dates. The two May 2018
dates are outside that recount. Nothing here confirms a discovery.

## Freeze before scoring

At a marked wearer B start on the same tag clock, predict the log
seconds to the next click of this coda, whatever its eventual length.
A is any nonwearer. If exactly one A click lies in the preceding
half second and it starts its series, add .03 to the prediction.
Use [−500, 0) ms relative to B, vetoing near ties within 2 ms.
Expect extra time for B’s second click. An alternative is that
B's existing pace and the density of the exchange already predict
it. Also, a lone mark can be an echo or a misassigned click.
A current series label uses future information. Test a version
dropping the start condition, and report how often the first
click is the only cue. Nothing assumes silence in unmarked time.

Use [S19A](../SOURCES.md#s19a-retagged-deployment) within Tag
and REC and [S04](../SOURCES.md#s04-may-recordings) within
the 27 launch sheets. Use only sheets with complete binary
roles, excluding sw140b 27 and sw143a 8. On each S19A date take
the first alphabetical tag with B marks. Mark both wearers as
disputed if on two tags on a date with equal length and all
gaps within 2 ms or first three gaps within 1 ms. Exclude these
as targets and barriers in history. Read n−1 positive gaps of
40, check duration per #388. Require a previous wearer opening
within 30 s on the same record, with its second click already
marked. Reject ties, unresolved or disputed roles and overlapping
wearer histories. Freeze without targeting a particular length,
waiting for A2 or testing whether A continues after issue.
Report ambiguity from A marks within 2 ms of B2 separately.

## Comparisons

Predict with Last (previous B log gap), median of last up to three
and two ridge predictions. Own uses Last, median, previous B age,
number of B starts in 30 s and 5 s. Shared adds A start and click
counts in those windows, recent A click count in 0.5 s, age of
the last A click (30 s if absent) and most recent available A
opening log gap plus a missing flag. Use log1p for counts and
ages in seconds. Center and scale on training rows, intercept
unpenalized and penalty 0.1 times training size. Compare Shared
plus .03 when flagged with Shared, Own, Last, median and the
opposite update. No threshold fitting. Compare also a 3 s older
cue and removing cues closer than 100 ms to issue.

Use the [seven development dates](README.md#which-recordings-count)
leaving one date out. Freeze and predict remaining S19A dates and
then May with all seven as training. Use mean squared log error
across openings, show by date, remove each evaluation date and
rotate all flags within each record 999 times with seed 435.
Keep as a candidate only if it saves ≥.0001 over Shared in each
panel, beats all own baselines and decoys, wins on both May dates,
survives date omissions and has rotation upper tail ≤.05 in May.
Fewer than ten May flags or fewer than two dates with flags
leaves transfer inconclusive. A miss in development retires this
rule even if it helps later. No identity or hearing claim. Verify
from independent row parsing and predictions on the same cases.
Put the two source sets in D as in the repository inventory.
Run python -m experiments.lone_arrival "$D" and repeat with
--later for the remaining dates.
