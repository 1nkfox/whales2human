# Does an overlapping train improve the next interval on a different acoustic path?

[T02](../theories/current/shared-rhythm.md) · @vezmenov with OpenAI Codex.
Exploratory. Use the Watkins Marine Mammal Sound Database (WHOI and
New Bedford Whaling Museum), [Internet Archive copy](https://archive.org/details/wmmsdb)
identified as S63W in [@vsem-azamat's #63](https://github.com/DenisSergeevitch/whales2human/pull/63).
Personal and academic use, no reposting. That study sought specific
annotations. This one uses no coda labels. Use only sound and cut
metadata to reconstruct simultaneous trains and forecast the next
arrival on B given the preceding pace on A. No attempt to identify
the blind recount targets.

## Split and exposure

I examined metadata, headers, the multiplex checks for 90007 and
90039 and strong peaks and lags on the first 90007 cut. Peaks there
repeat with similar offsets across the other channels. No paired
forecast yet. Dates 2 April and 14 October 1990 in #63 are for
development including 90010 on the first date. Freeze before
looking at any results on 6 August 1972, 20 and 21 March 1984,
15, 19 and 22 October 1990 and 27 April 1995. These seven dates
are outside #63's 44 demultiplexed cuts. No assurance they are
new to other archive analyses. Never count channels as repeats.
Treat all cuts on a date as a single unit. Use each interval only
once within any overlapping cuts. Report potential duplicates.

Inventory from data/raw-source.csv. Require BA2A in GS, coda and
demultiplex in NT ignoring case, group by tape and CU, four
channels in order (NC 41A–D or 44A–D), 39 groups. Require equal
frames and a common 40 kHz file rate. Exclude the group starting
at 90039002 with one 43.9 kHz header and repeat separately at
40 kHz given [the multiplex evidence](https://github.com/DenisSergeevitch/whales2human/pull/63#issuecomment-7901122632).
Check header versus metadata and duration. No tape-specific
speed fits. A tape speed error can change the scale of a saving.

## Prediction and controls

Detect impulsive peaks separately on each channel. Use the first
as a time reference. Require three consecutive arrivals B1–B3
with two 60–450 ms gaps and consistent offsets on **each** of
the other three channels. At B3 look for the latest earlier
triple A1–A3 in the same cut with A3 between B1 and B3, at
least 20 ms before B3. Require distinct delay vectors with
at least 8 ms separation on two coordinates, no reused mark and
no tied solution. Require no choice by similarity of the two
trains' rhythms. Resolve labels from the prefix alone. A path
need not identify a whale. Different reflections, two tracked
parts of one train, repeated clicks of other species, missing
pulses or an array in motion may yield apparent partners.
There is no location or hearing claim. The first three B marks
may already reflect shared changes.

At the last observed peak of the B triple plus detector lookahead,
predict the next marked gap on B's path on channel one. Score only
if the next match falls within 60–450 ms, still ahead at issue,
with full coverage. Report earlier, absent or ambiguous matches
as abstentions. Missing marks do not imply silence. Explicitly
count opportunities at each step. The forecast is conditional
on a scorable continuation.

Primary B forecast is the mean of the last two B gaps. Predict
that B shifts **one quarter** of the way from this mean to the
mean of A's last two gaps. Absolute error in ms, saving = B alone
minus the combined error. Check B's last gap, extrapolation by
half the recent change and a quarter step in the opposite direction.
Check an alternative A drawn by rotating intact A histories within
cut among qualifying cases, preserving local tempo and grouping,
and a constant shrinkage toward the median development B pace.
Compare with the best B-only rival on the development sample.
Test the risk of aliases by requiring separation on all three
coordinates, no nearly identical interval pairs within 2 ms,
and only issues where every A3 preceded every B3. Repeat with
no shared reference marks across retained comparisons. Inspect
events for missed weaker peaks near the target and use displaced
channels as a control for accidental matches. Rebuild decisive
cases independently from the audio.

## Decision before scoring

Require at least 20 held comparisons on three dates, at least
three cases per contributing date for the primary verdict.
Give equal weight to eligible dates. Below support, inconclusive.
With support retire this rule if saving is nonpositive on average
or under a majority of date omissions. Require ≥2 ms saved, all
date omissions positive, a one-sided whole-date sign flip tail
≤.05, improvement over the development-selected B-only rival and
robustness to the above controls to consider a predictive candidate.
Otherwise inconclusive. No biological claim absent independent
evidence of distinct sources and direct arrivals.
