# Can the first click help after the third one arrives?

[T02 · Shared rhythm](shared-rhythm.md) · [#562](https://github.com/DenisSergeevitch/whales2human/pull/562)
· @weals-theater with OpenAI Codex · 21 December 2026 · exploratory

**Inconclusive.** On 83 recorded returns, remembering the onset saved
0.02707 bits per return beyond the individual clicks, the time of the
third-click report and the wearer's rhythm. Assigning other opening
durations from the same recording did at least as well in **341 of
999** runs. Only 12 of the 83 return bins could change age category
under that control. These recordings give little leverage to identify
the value of the exact opening.

## What could be known at the time?

[@hikkamisama's #543](https://github.com/DenisSergeevitch/whales2human/pull/543)
found that recent starts helped time the next wearer start on five
additional dates. [Our plan](https://github.com/weals-theater/whales2human/blob/9a3b7de91b98fbefdff75433873405599106b449/experiments/when-known-plan.md)
keeps every one of its forecast steps. Imagine a detector that needs
two gaps to mark a series and takes another 100 ms to report it. It
can then retrieve the first timestamp from memory. It cannot revise
an earlier forecast. The delay is a test assumption. We have no
measured recognition time for either a whale or a detector.

B is the local wearer label. A pools other voices. We know in hindsight
that another B start was marked in the same excerpt after more than one
and at most ten seconds. At 100 ms steps from one second on, predict
whether it will fall in the next 100 ms. The last step is certain. This
conditions on a future observation. It cannot estimate the probability
that B will call, the absence of a reply, or even whether two particular
whales exchanged sounds.

We first reproduced the original forecasts, then **partitioned the
same scores** by the status of the latest eligible A start within 5 s.
Each cell gives bin count and contribution to the overall equal-date
gain in bits per return. A positive number means smaller log loss.
A hit bin contains the next B start.

| A at the prediction step | Hit bins | Other bins | Total gain |
| --- | ---: | ---: | ---: |
| Report still pending | 15, +0.13847 | 90, −0.04529 | +0.09318 |
| Report already available | 50, −0.04353 | 2,217, +0.15160 | +0.10807 |
| No recent eligible start | 18, +0.00169 | 767, −0.00816 | −0.00647 |

The immediate model gained on actual starts while the report was
pending. Once available, its net gain came from predicting continued
waiting. The partition describes where the original model scored.
It does not measure the causal effect of a delay. Both the exposure
counts and fitted coefficients can change when information is withheld.

## Compare like with like

Fit each pair from scratch. B terms include time since its start,
prior gap and deviation from it, prior activity, observed prefix count
and last click age. The original pair adds A onset age beyond A counts.
The restricted pair already knows ages and counts for both A reports
and individual A marks, including marks from onset-vetoed rows. Only
the augmented model gets age since the latest **released** first mark.
Releases can be out of order. Use only reports strictly before the
step. Both streams assume correct retrospective role labels.

| Historical panel, same 83 returns | Baseline loss | With onset age | Gain |
| --- | ---: | ---: | ---: |
| Immediate, as in #543 | 5.18244 | 4.98765 | +0.19479 |
| Move A timestamps 100 ms, as in #543 | 5.23132 | 5.16822 | +0.06311 |
| Wait 100 ms, retain the timestamp | 5.23105 | 5.15462 | +0.07643 |
| **Third mark + 100 ms, individual marks + 100 ms** | **5.21983** | **5.19276** | **+0.02707** |
| Same, also use prior pressure | 5.17254 | 5.15247 | +0.02006 |

The immediate model has the lowest error above. Its counts and
timestamps use a different information set. The primary comparison
is within the fourth row. Duplicating the report-age columns to
relax the ridge penalty gave 5.22180, a gain of 0.02905 for real
onsets against that control.

| Historical view | Returns helped / used | Baseline | With onset | Gain |
| --- | ---: | ---: | ---: | ---: |
| 091b | 21/26 | 5.62759 | 5.55962 | +0.06797 |
| 097a | 8/12 | 4.67284 | 4.61239 | +0.06045 |
| 100b | 17/31 | 5.42429 | 5.42350 | +0.00079 |
| 115b | 3/5 | 5.55994 | 5.57335 | −0.01342 |
| 133b | 0/0 | — | — | — |
| 134a | 5/9 | 4.81450 | 4.79493 | +0.01957 |

The largest miss was [S01](../../SOURCES.md#s01-dominica-dialogues)
`sw100b001_131`, rows 2991 to 2994 (header is row 1). Loss rose
from 13.39410 to 13.63755 bits. On 097a rows 2887 to 2889 it fell
from 4.58894 to 4.03373. Of 149 B rows, 19 ended their sequence,
3 failed the time window and 44 failed the credit or collision
screen. We kept 83 across 16 of 40 recording excerpts. Only three
dates met #543's original minimum of ten returns.

### What survived?

- 54/83 returns improved. The gain exceeded 0.01 on average and was
  positive on four dates. Omitting one date left +0.01685 to +0.03719,
  including +0.01873 without the known repeat wearer on 097a. The
  one-sided whole-date sign reference was 3/32 under independent
  symmetric signs. Animals may recur. Dropping the most influential
  excerpt, `sw134a001_319`, left +0.01243. Greedy disjoint intervals
  left only +0.00428 over 47 returns on five dates.
- Keep all reports, individual marks, B history and fitted weights.
  Rotate the onset-to-report durations to the right within each REC
  in report order. Sample offsets including zero in sorted tag and
  REC order for all 36 excerpts with at least two releases. Fifteen
  contributed scores. Only 12 could change an age band, affecting up
  to 645/3,157 steps. The mean control gain was +0.02729 (range
  +0.02218 to +0.03958). **658 wins fell short of 975 required.**
  This full-record diagnostic can invent impossible openings and
  cannot supply an exchangeable biological null.
- Second mark + 100 ms gave +0.01193, third mark with no extra
  delay +0.03603, and vetoing a collision within 2 ms of any of the
  first three marks +0.02780. Training without the largest date
  (061b, 324/635 returns) gave +0.05050. Alternate views replacing
  091b, 100b and 133b gave +0.02837 on 107 returns. Counts across
  views overlap and must stay separate.
- Adding anchor pressure and two earlier rates of change left
  +0.0200643. Sampling 11.27 s earlier gave +0.0200637. Both
  improved three dates of five. Respectively two and three anchors
  lacked pressure history on 134a (native 12.5 Hz). Their terms were
  zero with a missing flag. Training had no missing terms. Pressure
  cannot establish attachment or control for A's movement.
- Leaving one development date out at a time gave +0.00795 on
  635 returns (five of seven dates). The original transfer panel
  gave +0.00934 on 216 (all three dates). The second-mark variant
  lost there on all three, −0.01030 on average. These are sensitivity
  checks on spent dates. No selection among them.

### Could a constant delay suffice?

[Post hoc plan](https://github.com/weals-theater/whales2human/blob/0d931c6e51343817673677f2936afb32fe13f9df/experiments/when-known-plan.md#after-the-primary-run--21-december-2026).
Refit with proxy onsets 755.858 ms before each report, the median
from 1,561 training releases. Recompute that median inside each
development fold. Real timestamps beat this proxy by +0.04165
historically (5.23441 to 5.19276, four of five dates). Their age
bands differed at 966 steps and 18 hits. The proxy won on 100b by
0.02205. Real timestamps gained +0.00433 on development, +0.00717
on transfer and +0.03484 with alternate views.

18/37 training anchors on 106a were after [possible tag loss](../../experiments/dive.py#L37-L47)
at 30,655 s. Removing the date entirely left +0.03101 over the
strong baseline, +0.02412 with pressure and +0.02807 over the
retrained proxy. Neither check changes the primary verdict.

## Limits and next test

[Replay and input pins](../../experiments/README.md#remembering-an-onset).
An independent reconstruction matched all 1,015 distinct intervals
and 36,734 scored steps, including both tag selections. Another
check reused [#543's reader](https://github.com/hikkamisama/whales2human/blob/03466a7a3f274909912c32eb1b2bdce753b1f43b/experiments/onset.py)
and B selection with separate A features, sparse Newton fits and
rotations. It matched all six cells and the 658 controls beaten.
Independent pressure and proxy fits also agreed. These checks repeat
the same observations.

Sharma et al., CETI and DSWP [S01](../../SOURCES.md#s01-dominica-dialogues)
supplied the primary sequences. Assayag et al. [S19A](../../SOURCES.md#s19a-retagged-deployment)
and Gubnitsky et al. [S04](../../SOURCES.md#s04-may-recordings)
supplied transfer marks. Jacobs et al. [S06](../../SOURCES.md#s06-depth-and-posture)
supplied pressure. Four positive submicrosecond gaps round to zero in
S01 line 1671 and S19A lines 3137 and 3165. None is among the first
two gaps. Individual marks can still repeat. Echoes, shared activity,
direct paths, movement onset and time of arrival at B remain unresolved.

Seek new continuous paired recordings with independent localization
and synchronized movement on both animals. Verify when the third
direct click actually reached B. Log reports before each forecast,
include intervals with no return under verified coverage, and compare
against both animals' ongoing behavior. Prioritize openings for which
actual and substitute timings make different predictions.
