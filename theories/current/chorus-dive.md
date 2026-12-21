# Does a chorus of 1+1+3 codas come before a dive?

T-474 · [#474](https://github.com/DenisSergeevitch/whales2human/pull/474) · @gulldan · 2026-12-21 · exploratory replication, reused recordings

**Inconclusive. The published difference did not appear at its published
size, and the public tags hold too few all-`1+1+3` bouts to settle it.**
[Sharma et al. 2024, a preprint](https://doi.org/10.1101/2024.10.31.621071),
report a dive after 67.35% of exchanges made only of `1+1+3` codas against
19.61% of other exchanges. On 14 dates, one tag per date, the tagged whale
started a deep dive within 15 minutes after 6 of 15 all-`1+1+3` bouts (40.0%)
and after 19 of 70 other bouts (27.1%). Shuffling the labels within each tag
gave a difference that large in 18% of draws. The plan needed at least 20
all-`1+1+3` bouts and found 15, so its reading is inconclusive.

[Plan, committed before any depth file was read](../../experiments/chorus-dive-plan.md) ·
[script](../../experiments/chorus_dive.py) ·
[replay](../../experiments/README.md#chorus-before-a-dive) ·
sources [S19A](../../SOURCES.md#s19a-retagged-deployment),
[S06](../../SOURCES.md#s06-depth-and-posture) and the
[preprint](../../SOURCES.md#s-wlm-whalelm-preprint)

## Why this test

It is one of the few published statements that ties a kind of coda exchange
to what a whale does next. The preprint's main text does not define an
exchange and names no baseline from the whale's own earlier movement. A
whale that has been at the surface for a while is about to dive whatever it
hears. [F04](../failed/dive-state.md) and [W02](../../discoveries/dive.md)
here already found that coda type follows dive state and that earlier
motion predicts the dive as well. So the question has two parts: does the difference replicate, and
does the label add anything to the wearer's own state.

## What was counted

- **Tables.** The retagged Dominica table of Assayag et al. (3,933 codas,
  type in `guy_coda_type`) and the pressure records of Jacobs et al. for 14
  tags.
- **One tag per date.** The seven development tags and, on later dates, the
  tag with the most rows.
- **Bout.** Codas of one tag with starts at most 60 s apart, at least 3
  codas, from any whale the tag recorded. All-`1+1+3` if every coda has
  that type.
- **Outcome.** A dive onset of the tag wearer within 900 s after the last
  coda ends. Onset: the wearer crosses 20 m downward and reaches 300 m
  before it next rises above 20 m.
- **Shallow bouts.** Those whose last coda ended above 20 m. Only these
  leave the wearer free to start a dive.

Of 89 bouts, 3 fell outside the depth record and 1 had no follow-up. 85
were scored.

| Sample | All-`1+1+3` dives | Other dives | Difference | Shuffle tail |
| --- | ---: | ---: | ---: | ---: |
| All bouts | 6/15 (40.0%) | 19/70 (27.1%) | +0.129 | 0.183 |
| Shallow bouts | 5/7 (71.4%) | 16/35 (45.7%) | +0.257 | 0.244 |

Leaving one date out moved the all-bouts difference between +0.041 and
+0.312. Only 6 of 14 dates had any all-`1+1+3` bout, and 5 of the 15 came
from one tag (sw133b), all while its wearer was about 100 to 250 m deep.
None of those five was followed by a new dive.

## Beyond the whale's own state

On the 42 shallow bouts a logistic model with one date held out used depth
at the end of the bout, vertical speed over the last minute, minutes since
the wearer last surfaced and the number of codas. Adding the all-`1+1+3`
label changed its log loss by −0.030, so the forecast got slightly worse.
The 95th percentile of label shuffles was +0.070 and the tail 0.61. The
baseline itself scored 0.797, worse than a coin (0.693), so with 42 bouts
this part says little either way. Four dates had both kinds of shallow
bout. The plan needed five.

## Checks

- **Independent recount.** Separate pandas code with a centred median
  filter gave 6/15 and 18/69, difference +0.139, shuffle tail 0.165. The
  one-bout gap is a rule in the script: a bout whose dive was seen is kept
  even if the record ends before the full 900 s (sw090b, last bout). The
  recount dropped it.
- **Sensitivity, not used for the reading.** A 600 m dive: +0.122. Horizon
  300 s: 0/15 vs 3/70. Horizon 1,800 s: +0.110. Bout gap 30 s: +0.069.
  Gap 120 s: +0.091. The "all tags" line repeats the main one because only
  the 14 chosen depth files were downloaded, so that check was not run.
- **Share of `1+1+3` codas.** Bouts followed by a dive held 0.75 of that
  type on average and others 0.41. Most of the gap comes from bouts heard
  while the wearer was already descending, which hold few `1+1+3` codas
  and cannot be followed by a new dive onset. This is the
  [F04](../failed/dive-state.md) pattern.
- **Against the published rate (post hoc).** If the true rate after an
  all-`1+1+3` bout were 67.35%, 6 or fewer of 15 would occur with
  probability 0.027. The exact 95% interval for 6/15 is 0.16 to 0.68. For
  the other bouts 19/70 gives 0.17 to 0.39, which contains the published
  19.61%. Among shallow bouts 5/7 is close to the published figure, but
  other shallow bouts were followed by a dive almost half the time. Our
  bouts are not the preprint's exchanges, so this is a comparison of sizes
  and not a test of their table.
- **First launch.** It stopped while reading the coda table, before any
  depth file was opened: some rows spell the month in Hebrew. Only the date
  parsing changed, in its own commit.

## What it means

The direction agrees with the preprint and nothing more can be said. The
large published gap shrinks to 13 points when the unit is a bout on one tag
and the comparison keeps bouts made at depth, and the remaining gap is what
a whale resting at the surface would show without hearing anything. No
check passes and the bar does not move.

## What would settle it

- The preprint's own exchange table or definition, to score the same
  units.
- More tags with coda types and depth. About 60 all-`1+1+3` shallow bouts
  across at least 10 dates would let the own-state baseline be fitted
  properly.
- Bouts in which the wearer is silent and only other whales call, so that
  the label is a cue from outside the wearer.
