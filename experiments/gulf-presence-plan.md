# Do slower clicks predict a break in the faster group's detections?

2026-12-20 UTC · @vezmenov · new recording archive for this project.
Related [shared rhythm](../theories/current/shared-rhythm.md) and
[#382](https://github.com/DenisSergeevitch/whales2human/pull/382).
This is a test of the potential of a public annotation, exploratory
and retrospective. It cannot establish an individual reaction.

## Source and prior knowledge

John A. Hildebrand, Scripps, 2019, [GRIIDC](https://doi.org/10.7266/n7-qbmn-tq98)
R4.x267.180:0012, 218 monthly Tethys XMLs at MC, GC and DT in
the Gulf of Mexico, 2010–2017, CC0. I read metadata, readme,
filenames, tag names and the [Solsona-Berga et al. paper](https://doi.org/10.1002/rse2.278)
on these recordings. No row values, frequencies or transitions
examined yet. Published analysts could consider nearby bins over a
day and label stretches together. These classes are proxies inferred
from rhythm. They could be mutually exclusive by construction,
depend on later data or follow one animal changing speed. No
per-click attribution, distance, hearing, movement or real-time
availability assumed. Keep input files and locations out of git.

## Primary challenge

At the end of a full five-minute bin with fast-group B
(AdultFemale_Offspring) present now and in the preceding bin,
does the onset of a slow-group mark A (Adult_Male) predict
a break in B in the next five minutes? Require A absent in
the preceding bin. If A is present now, add .10 to the risk
of B missing next, cap at 1. Alternative is persistence of
the B label and tracking conditions, including recent click
counts. Requiring B now avoids calling an ongoing gap a response.
An unmarked B means a missing flag in an observed bin, never
silence. Require explicit consecutive rows of full 300 s effort
in the same station and UTC date, no duplicate timestamps and
positive click counts. No substitutions for missing rows. This
conditions even negatives on future detection and is not a
real-time test. Count excluded opportunities and check if joint
labels exist at all. Count at most one warning per continuous
B run for the main analysis, taking the first eligible warning.
Challenge with circular shifts of the A flag within continuous
valid daily stretches, preserving runs except for the wrap.
Check how many joint bins would even be expected under shifting.

Use 2010–13 to check structure and specify a simple baseline
before scoring. Keep 2014–17 separate by date, across stations.
MC changed location in 2014. Report sites separately and together.
Compare squared probability error averaged by UTC day for all
eligible decisions and separately when warned. Report counts and
direction by year and station, paired month resampling and the
effect of removing each station if estimable. Require at least
30 separate warnings across ten dates and two stations on each
side, ≥.005 saved when warned on later dates, positive gain at
each station with ten warnings, and improvement above 95% of
shifted warnings. Retire a nonpositive gain on adequate data.
Otherwise inconclusive. No biological promotion from these labels.

## If joint evidence fails

A change from B to A can look like displacement even if a single
label is allowed per bin. As a secondary check, after **two B-only
bins** and one isolated A-only label, count returns of B in the
next bin. Compare replacing A with middle only. Use the same
time, coverage and split rules and show counts by station. Report
return within the next three bins with all three observed as a
sensitivity check. For this descriptive comparison, B-only means
no middle or A, isolated means no other class in the same bin.
Show an assignment counterexample if the same table can be
generated without two simultaneous classes. Independently recount
the decisive results from the XMLs. Treat a missing opportunity
as a limit of the release, never a negative behavioral result.
