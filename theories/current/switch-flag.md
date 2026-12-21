# Can we detect a change of speaker without naming either whale?

[T-497](https://github.com/DenisSergeevitch/whales2human/pull/497) ·
@weals-theater with OpenAI Codex · 2026-12-21 · retrospective

**Two recorders flagged 14 of 18 annotated switches and 1 of 75
repeats.** All 18 switches came from one day. Requiring the two
recorders to agree missed more switches than using either alone on
that day. One repeat breaks perfect specificity against the labels.
The planned comparison across days is inconclusive. Independent
biological validation is still open.

[First plan](../../experiments/switch-flag-plan.md) ·
[Later checks](../../experiments/switch-flag-checks.md) ·
[Reproduce](../../experiments/README.md#speaker-change-on-two-recorders)

## Why insist on consecutive calls?

[PR 479](https://github.com/DenisSergeevitch/whales2human/pull/479)
noticed that in three selected bouts a change in pulse spacing on
both tags marked 13 of 30 changes of credited side and 0 of 31 repeats.
Elsewhere it marked 2/2 and 1/58. That comparison first selected
calls credited to exactly one wearer and could skip other calls.

We keep all credit combinations and require neighboring calls on both
complete annotated timelines. As in [PR 21](../failed/role-one.md),
test only whether each tag's local role changed. A 4→3 on one and
a 3→4 on the other both say switch (SS). Two repeats give RR.
The numbers need not name the same animal across tags. Compare
the two calls when both have finished. A listener need not have
heard either one.

On each recorder take the median interval between pulses **inside**
the clicks of each call. Flag a switch if both medians rose by more
than 0.10 ms or both fell by more than 0.10 ms. Strict inequality
matters. For example, on lines 2182→2183 one change is exactly
−0.100 ms. No fitting, role input to the flag or relabeling.

## The selection trap

An old link is one of the 152 directed matches in PR 479. The primary
sample requires at least one endpoint outside that set. These are
additional comparisons on reused recordings. They are not new encounters.

| Old endpoints | Pairs | Flags on SS | Flags on RR |
| ---: | ---: | ---: | ---: |
| 0 | 79 | 4/4 | 1/75 |
| 1 | 14 | 10/14 | none eligible |
| 2 (outside primary) | 72 | 8/22 | 0/50 |

**The middle row cannot contain RR.** Going from exactly one wearer
credit to zero or two must change at least one local label. If the
two views agree, both must say switch. Thus 14 of 18 primary switches
came from a stratum that structurally excludes repeats. The flag never
uses that information, but the sampling rule does. With both calls
outside the old set, only four switches remain. Both single recorders
also detect all four. The full comparison below drops this selection.

## How much does the second recorder buy?

A and B follow alphabetical order within each matched tag pair.
A single tag flags an absolute change over 0.10 ms in either direction.
The count rule flags a change in the number of clicks. Each cell gives flags / opportunities.

| Primary sample | Both, same sign | A | B | Count |
| --- | ---: | ---: | ---: | ---: |
| 29 Apr 2014 RR | 0/40 | 1/40 | 5/40 | 3/40 |
| 31 Mar 2015 SS | 14/18 | 17/18 | 15/18 | 5/18 |
| 31 Mar 2015 RR | 1/29 | 1/29 | 1/29 | 1/29 |
| 1 Apr 2015 RR | 0/6 | 0/6 | 0/6 | 0/6 |

On the only day with both classes, sensitivity minus false-positive
rate (J) was **0.743 vs 0.910, 0.799 and 0.243**, respectively.
Always repeating gives 0. The [plan](../../experiments/switch-flag-plan.md)
required ten cases of each kind and two mixed dates, beating every
comparison even after each date deletion. Dropping March 31 leaves
no switches. Removing double wearer credits gives 13/17 and 1/37.
Taking disjoint pairs greedily in time order gives 12/15 and 1/45.

| All eligible pairs | Flags on SS | Flags on RR |
| --- | ---: | ---: |
| 29 Apr 2014 | 1/1 | 0/50 |
| 19 Mar 2015 | — | 0/2 |
| 31 Mar 2015 | 15/19 | 1/54 |
| 1 Apr 2015 | 6/20 | 0/19 |
| Total | 22/40 | 1/125 |

Across all 165 pairs, A gives 34/40 and 5/125, B 36/40 and 7/125,
count 6/40 and 7/125. Equal-weight J across the three mixed dates
is 0.690 vs 0.845, 0.885 and 0.354. Omitting one mixed day at a time
gives 0.535–0.885 for the shared flag. Disjoint pairs give 16/25 and
1/76. Removing double credits gives 21/39 and 1/87. These are
sensitivity checks. Shared calls and dates preclude independent trials.

## A specific exception and a measurement check

[Sharma et al., S01](../../SOURCES.md#s01-dominica-dialogues)
2251/2539 → 2252/2540 (header = 1) contains two five-click calls
about 4.604 s apart. Both tags say 2→2. Median changes were −0.1500
and −0.1167 ms. Maximum cross-tag gap differences were 0.5651 and
0.4048 ms. This RR has neither old links nor double credits. Either
the pulse flag or the attribution may be wrong.

Omit the same numbered field on both tags, one call and one field
at a time. For this RR, removing field 1 or 5 of the second call
moves B to −0.09583 ms, enough to lose the flag. All 14 primary SS
flags survived. Across all 23 flags one SS also reversed (2709/2779
→ 2710/2780), and another lost coverage. The 231 individual
omissions include four reversals and three missing results.

After scoring, we checked the start-time offset B minus A. It changed
by −0.100 ms at that RR. Offsets across aligned clicks within these
two calls spanned 0.6115 and 0.4048 ms. Primary median absolute changes
between starts were 0.100 ms on RR and 0.300 ms on SS. These timing
differences do not isolate clock drift, motion, direct paths or echoes.

## Where the sign rule breaks (exploratory)

Both tags cleared the magnitude threshold in **opposite** directions
for nine SS and zero RR in the full sample. Eight of the nine enter or
leave four calls already flagged in PR 479 for unusually short intervals
on A. Removing all five of its suspect late calls without bridging gaps
leaves one opposite case (2170/2455 → 2171/2456), 22/30 SS flags and
1/125 RR. We retain the original test. Nine apparent rescues from
ignoring direction would mostly count the same four calls twice.

We also compared different fields of a single marked coda, assuming
it came from one source. First three vs last three gave **0/24**
flags, as did odd vs even among the first six. Of 301 codas, 274
were too short and three lacked usable matches. Only seven RR and
**no SS** had two such codas. The planned six-field comparison cannot
establish repeatability across a switch.

After that coverage failure, the first two vs last two fields gave
**0/281** flags within codas (two short, 18 incomplete). For neighboring
calls, compare the first two fields of each call, then the last two
of each. On 39 measurable SS, 17 of 21 opening flags recurred with
the same sign. On 123 RR, the one opening flag did not recur. In the
primary subset, 11/14 SS opening flags recurred and 0/1 RR. Restricting
instead to measurable full-call flags, the two parts supported 17/21
SS overall and 11/14 primary SS. The denominators happen to match,
but the sets differ. The sole full-call RR flag appeared at the end
only. The opening RR flag was on 3438/3533 → 3439/3534. Two-field
medians are noisier, and the fields share calls and recording paths.

## Coverage and independence

- Reuse the [PR 297](pair-range.md) timing matcher on all 13 S01
  dates. Five anchored tag pairs supplied 368 candidates. Remove 33
  outside the clock window and 34 with competing clicks across all
  credits. None reused a row. The 301 links (1,581 clicks) include
  152 single, 48 double and 101 absent wearer credits.
- Join [Assayag et al., S19A](../../SOURCES.md#s19a-retagged-deployment)
  at unique recording and decimal onset, matching count and every
  gap. Of 602 views, 586 matched, ten lacked a start, four differed
  in count and two in gaps. Use at least three positive finite IPI
  fields excluding 65535, as in [PR 176](alternating-voices.md).
- Require the same order, same REC within each tag, untied starts
  at most 8 s apart. Of 204 adjacent transitions, 25 overlap or
  touch. The labels disagree on 2162/2447 → 2163/2448 and
  2287/2575 → 2288/2576. Exclude both, then abstain on 11 RR and
  one SS without complete medians. Primary 93 transitions use 132
  codas (693 clicks) in 20 REC pairs. All 165 use 225 codas (1,177
  clicks) in 33 REC pairs. Recordings share encounters. The six
  [spent dates](../../experiments/README.md#which-recordings-count)
  remain spent. A separate integer-time implementation reproduced
  the links, scores, omissions and split checks.
- [S01 methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC11076547/)
  list IPI among the cues for focal attribution, alongside direction,
  channel delay and frequency. Even agreement across tags can recycle
  the cue. The CSVs lack a separate source track. In Mauritius,
  [Viethen, Fig. 18](../../SOURCES.md#s-lr-coverage-search) also used
  IPI for speaker order. [May tags](../failed/sensor-shape.md) supply
  two recordings but focal credits do not independently locate each
  source. [S06](../failed/vertical-order.md) supplied array audio but
  no usable pair in that check. [S08](../../SOURCES.md#s08-hawaiian-array)
  supplies encounter-level detections. This search found no qualifying
  independent reference.

**Next test.** On new dates, have a separate team assign consecutive
social codas to continuous source tracks blind to IPI. Use two
synchronized audio views and independently verified positions,
retain unresolved cases and test the frozen flag against both single
views. Distinguish a real switch from a change in the received pulse
before interpreting anything as a response.
