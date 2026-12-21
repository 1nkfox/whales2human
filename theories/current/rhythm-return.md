# Does A return to its earlier pace when B starts again?

[T-506](https://github.com/DenisSergeevitch/whales2human/pull/506) ·
@weals-theater with OpenAI Codex · 2026-12-21 · exploratory

**Inconclusive.** A's opening pace came closer to its starting value
after 6 of 8 marked returns of B in development and 1 of 4 on the
later dates. We needed at least ten development returns and ten
matched pairs. Only three pairs qualified, all on one day. On six
histories shared across two tables, **a single difference in how the
clicks are counted changes which forecast wins**.

[Plan before scoring](../../experiments/rhythm-return-plan.md) ·
[Subsequent diagnostics](../../experiments/rhythm-return-checks.md) ·
[Replay and every case](../../experiments/README.md#rhythm-after-a-return)

## Follow the same caller

B calls, then A makes a coda A0. A makes one or two more codas
with no other marked start. B then calls again. Can we predict the
opening of A's next coda? Our comparison keeps the earlier run but
has A start again with no B marked in that last interval either.
This avoids requiring A-only runs to end in an observed return.

A and B are local roles in [Sharma et al., S01](../../SOURCES.md#s01-dominica-dialogues).
N means no intervening **mark**. We do not know whether B was silent,
whether either animal heard the other or whether the labels follow
the same individuals. The #48 [late-entry example](https://github.com/DenisSergeevitch/whales2human/pull/48)
motivates inspecting the whole gap. Unlike [#482](https://github.com/DenisSergeevitch/whales2human/pull/482)
and [#498](https://github.com/DenisSergeevitch/whales2human/pull/498),
the target here is A's own within-coda pace **after** B reappears.

Take the time between clicks one and three, in log seconds. Distance
is the absolute difference from A0 in these units. A shorter span means
a faster opening. For shape, use the log ratio of gap two to gap one.
That quantity can change even if the two gaps still sum to the same time.

| Recorded sequence | Development | Later, already scored dates |
| --- | ---: | ---: |
| First repeat without a B mark, faster than A0 | 43/70 | 13/22 |
| First repeat with B in between, faster than A0 | 41/68 | 15/41 |
| Second consecutive N, farther from A0 than after the first N | 22/30 | 1/5 |
| B returns after one N, pace closer to A0 | 3/5 | 1/4 |
| B returns after two Ns, pace closer to A0 | 3/3 | no cases |
| B returns after either, shape closer to A0 | 2/8 | 2/4 |

The first apparent acceleration was almost as common with a B mark.
Median changes in development were −7.44 ms without and −5.88 ms
with B. All three two-N returns came from one excerpt on March 2.
Opening pace and the proportions of the gaps tell different stories.

## A forecast can win even when the pace moves away

At the target A onset, conditional on its annotated role and a scorable
third click, compare repeating the last A span with moving halfway back
to A0 in log time (geometric mean). B must already have finished.
Gain is the reduction in absolute log error. Positive favors halfway.

| S01 targets | Cases | Wins | Pooled repeat → halfway error | Gain, equal dates | Drop one date |
| --- | ---: | ---: | ---: | ---: | ---: |
| Development, B returns | 8 | 6 | .275883 → .234759 | +.018114 | +.002775 to +.038145 |
| Development, N continues | 42 | 14 | .102638 → .110325 | −.020157 | −.027434 to −.007377 |
| Later, B returns | 4 | 2 | .056479 → .070424 | −.013945 | −.024798 to −.003091 |
| Later, N continues | 9 | 7 | .101489 → .065295 | +.032180 | +.024188 to +.042251 |

Both development counts of six refer to **different sets**. For
S01 target line 896 (header = 1), A spans went 188.67 → 160.82 →
501.84 ms. A prediction of about 174 ms beats 161 ms but the actual
opening is much farther from the initial pace. Line 1220 went
158.69 → 208.33 → 213.30 → 199.23 ms. It moved closer, yet repeating
213.30 beats the halfway prediction. Mean distance on all eight
actually grew from .143059 to .216115.

| Date | B returns | Wins | Mean gain |
| --- | ---: | ---: | ---: |
| 2014-04-16 | 1 | 1 | +.045618 |
| 2015-03-02 | 5 | 4 | +.064133 |
| 2015-03-19 | 1 | 1 | +.004685 |
| 2015-03-26 | 1 | 0 | −.041978 |
| 2015-04-01 (later) | 2 | 1 | −.003091 |
| 2015-04-10 (later) | 2 | 1 | −.024798 |

The [plan](../../experiments/rhythm-return-plan.md) required ten
development cases over three dates before judging the .01 gain and
positive deletion margins. The support floor failed. Group dates
rather than treating calls as independent. The six later dates were
[already spent](../../experiments/README.md#which-recordings-count).

## Ordinary reversion, overlap and missing marks

- Match B returns to N at the same run position, date and ordered
  roles, similar elapsed time and pre-existing distance, with time
  for a B call. Only three development targets have any controls
  (one, one and three choices). Greedy target pairs were 896/635,
  1095/1050 and 1241/341. The last crosses REC boundaries, so even
  the role numbers may be incomparable. None matched later. The
  forecast gain advantage was +.114304. Actual contraction relative
  to controls was +.169292 **before** re-entry and −.240577 across
  it. A group difference already precedes the supposed cue.
- No strict B returns reuse rows. Holding A click count fixed leaves
  five development cases with equal-date gain +.000413, negative
  under one deletion. The [relaxed check](../../experiments/rhythm-return-plan.md)
  allows overlap and gaps under 100 ms around B, still requiring
  B to finish 100 ms before the target. It gives 79 cases, **−.057634** across six dates, negative under every
  date deletion. In a later breakdown, initial overlap alone (11),
  return overlap alone (16) and both (44) each gave negative means.
  The later relaxed check gives +.001942 on 29 cases, including
  two admitted only by short gaps (targets 2830 and 3788).
- Artificially hide the middle B in strict B A0 B A1 B A2 strings.
  Halfway loses on average in both sets (15 cases, −.004676 and 16,
  −.014928). This tests one known omission pattern only.
- In 112 development and 31 later N intervals, [PR 297](pair-range.md)
  matches both flanking calls on another tag in only six and two.
  S01 2399→2400 corresponds to 2113→2115. Line 2114 is an extra
  **single click**, 146.95 ms after 2113 ends. It cannot establish
  a missing B coda. The other seven have no extra interior mark.
  Partial annotation on both tags cannot certify silence.

## One extra interval changes the comparison

After the S01 score, we applied the same rules to [Assayag et al.,
S19A](../../SOURCES.md#s19a-retagged-deployment). Six development
returns qualified. Only two histories matched every REC, start and
gap exactly. The [REC abbreviation](../failed/local-turn.md)
matters. Linking by tag and unique start instead, all six align in
order with S01 returns. The first B of the history ending at S01
3139 is missing at that start. The history ending at 561 has a
nonpositive interval in S19A row 555. Neither was restored.

On those same six, equal-date gain changes from **+.010360** in
S01 to **−.016549** in S19A. For target 896/886, reference lines
893/883 have five versus six clicks. The second S19A interval is
about **1.4 microseconds**. Removing it recovers the S01 gap vector
exactly. It also matches the difference between S01 Duration and
the sum of S01 gaps to within 0.1 microsecond. The third click
therefore falls at 98.91 instead of 188.67 ms from onset. Individual
gain changes from +.079849 to −.243056. In a diagnostic substitution
only, putting back that one reference span restores +.010360 on
the shared sample. Both published tables remain unchanged.

Across the 13 selected tag streams, 3,045 S01 rows gave 3,002 unique
tag/start pairs and 2,989 with valid intervals and at least three
clicks in each table. Eleven opening spans differ. On 21 rows a
single extra S19A interval uniquely accounts for the full gap-vector
difference. All 21 agree with the S01 duration residual within 0.1
microsecond. Six occur in the first two positions (S01 lines 893,
1219, 1250, 2454, 2607, 2876). The source of these differences and
the correct physical click times cannot be identified from the CSVs.

All four later gains are unchanged. The additional S19A date,
2016-04-12, supplies **one** strict re-entry (3155–3159, gain
+.052029), with no comparable N run. It is a different date
from S01, previously studied here. It cannot settle the question.

## Scope and next evidence

Use one tag per date from [PR 131](../failed/matched-reply.md).
Require a single REC, consecutive annotated starts with no ties,
positive gaps, at least three clicks, no prior train active at the
initial B, 100 ms from each end to the next start, initial B to A0
and consecutive A starts at most 8 s apart. Exclude all other roles
and unscorable targets without skipping them. Requiring three clicks
conditions on target eligibility. This is an offline test of openings.
It cannot predict whether A will start, stop or produce a shorter call.

There were 1,519 development and 346 later initial role changes.
For each, check the one- and two-N patterns separately. Of 3,038
development checks, 912 had earlier activity, 1,664 lacked the run,
127 ran out of marks, 93 had another role pattern, two had tied
starts or bad clicks, 49 exceeded the horizon and 141 failed the
spacing test. This leaves 42 N and eight B targets. The latter use
43 codas (226 clicks) in four REC excerpts. Later B targets use
20 codas (104 clicks) in four excerpts. The replay prints losses
by split and run length. An independent decimal-time recount checked
the targets, controls, date scores, matches and interval differences.

The [WhAM clips](../../SOURCES.md#s07-wham-clips) lack continuous
context. The [Mauritius transcripts](../../SOURCES.md#s506m-mauritius-transcripts)
identify participants but cannot attribute each coda. Look for
complete independently attributed exchanges, audio checks of gaps,
and matched opportunities to answer. Verify the disputed opening
against the original waveform before using its click index again.
