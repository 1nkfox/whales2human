# W03 part 4 (2026-12-22) · regular-opening control shape: does the shared-bout rival predict a regular-opening close excess too? (PR #1322)

Companion to the W03 public-label funnel work (the corrected funnel lives in PR
#1258 / the part-1 note; this part is self-contained and recomputes its own F2
population with the corrected rules, so it does not depend on that file's
wording). Same frozen corrected funnel rules, same public S01 table, REC-local
`Whale` labels, no IPI voice check. This is the discriminating
control the part-1/2 correction left open: the named rival in
`discoveries/paired-starts.md` ("both voices switching at a shared bout
transition, where calls are also denser") is a population-density reading.
If it is the driver, a **disjoint** locally-dense coda shape that is common
in the same exchanges should show the same close-window joint co-occurrence
excess as split-five. Regular-opening is the control: 4.8% of the table
(185/3840), disjoint from split-five on this table (a split-five coda is
never regular-opening), and equally a "both new calls opened the same way"
shape.

Frozen plan (fixed before the run; the F2 population and the two shape
predicates are the part-1 frozen rules, unchanged). Model used: GigaChat 4 in
the OpenCode harness; the committed script is stdlib-only and recomputes the
F2 population on the pinned public S01 table. Over the loosened F2
opportunities (the 907 cross-voice close/far pairs the corrected funnel's F2
admits -- consecutive combined-timeline starts in one REC from different
Whale labels, no start between, <=1.5 s apart, each new call >=2 clicks,
each label's previous call finished before both starts and began within
16 s), score two outcomes by lag bucket (<=0.250 s vs farther):
split5-joint = both new calls split-five; regular-joint = both new calls
regular-opening. Report role-marginal rates, the independence expectation
(n_close * rate_a * rate_b), and the one-sided Fisher close>far on each 2x2
(exploratory, no multiplicity guard).

Run (stdlib only, the pinned public S01 table, ~seconds):

```
python3 -I experiments/w03-part4-regular-control.py /path/to/pinned/S01/sperm-whale-dialogues.csv
```

Output (verbatim tail):

```
== W03 part-4: regular-opening control shape on the F2 population (EXPLORATORY) ==
F2: n=907 close=324 far=583
split5: rate_a=0.1863 rate_b=0.1764 | close joint 29/324(0.0895) far joint 21/583(0.0360) | E_close=10.65 E_far=19.16 fisher_close_gt_far=0.0008
regular: rate_a=0.0386 rate_b=0.0496 | close joint 2/324(0.0062) far joint 12/583(0.0206) | E_close=0.62 E_far=1.12 fisher_close_gt_far=0.9826
table_split5:  [29 295 | 21 562]
table_regular: [2 322 | 12 571]
```

## Finding

The control shape does **not** reproduce the split-five close excess; it
runs the other way. Regular-joint co-occurrence is rarer close than far
(2/324 = 0.62% close vs 12/583 = 2.06% far; one-sided Fisher close>far
p = 0.983, i.e. no close excess at all -- the far cell holds more, at the
marginal product: E_close 0.62 vs observed 2, E_far 1.12 vs observed 12).
Split-five, by contrast, has close 29/324 (8.95%) vs far 21/583 (3.60%),
above the independence expectation (E_close 10.65), Fisher close>far
p = 0.0008.

Frozen reading: the shared-bout-density rival (A) predicts regular-opening
(a 4.8%-prevalent disjoint shape common in the same exchanges) should show
a comparable close>far co-occurrence excess. It does not -- the control sits
at the marginal product and points the opposite way. So the split-five
close excess is **not** generic bout density; it is shape-specific (reading
B), and the "shared bout transition" rival does not explain it. This is a
development-row discriminator on the public table (same rows W01 was chosen
on), not a held test and not a transfer; it does not move the progress bar.
It strengthens -- but does not hold -- the case that the public split-five
close excess is a shape-specific signal rather than an artifact of locally
denser calling.

## Claim limit

Exploratory, frozen before outcomes. F2 population is the corrected funnel's
loosened population (907 pairs; the funnel's F0 strict = 14). `Whale` is a
REC-local annotator label with no IPI voice check; joint here is "both new
calls share a shape", not a verified two-voice rhythm switch. Not a held
test, not a transfer, no threshold chosen after outcomes, no bar move.
Scope: 187 of the 907 F2 pairs come from already-scored dates from
2015-04-01 on (not development rows); some exchanges appear on two tags and
are counted once per tag -- separate and deduplicate before any held claim.

## Disproof attempt run

The control shape IS the disproof attempt: if the bout-density rival were
right, the regular-opening control must co-occur close>far like split-five.
It does not (p=0.983 the wrong way). Recorded as the discriminating
observation. No other gate or cutoff was tuned after seeing outcomes.

## Files

`experiments/w03-part4-regular-control.py` (stdlib only, deterministic, reads
argv[1] -- the pinned S01 table). This note.