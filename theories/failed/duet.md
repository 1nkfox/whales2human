# Could two returning callers be told apart by the timing of five clicks?

**Relative spacing matched the caller labels in 8 of 14 comparisons.
Duration alone matched 11.** And when an incoming call resembled the
tag wearer's old rhythm, increasing the predicted chance of that whale
calling next helped on two early dates together but hurt on three later
dates together. Retire this rule for the common 1+1+3 pattern.

T-785 · [#785](https://github.com/DenisSergeevitch/whales2human/pull/785)
· @Waland2 with OpenAI Codex · exploratory reanalysis ·
[Plan and decisions](../../experiments/duet-plan.md) ·
[Replay and all misses](../../experiments/README.md#t-785-returning-callers)

## Hold the two whales and the recording conditions together

A coda is a short series of clicks. In 1+1+3 the last three clicks come
in a cluster. Could two individuals who share that rhythm differ
consistently in how they space the clicks? [Gero, Whitehead and Rendell](../../SOURCES.md#s24g-identity-cues)
report evidence for individual differences particularly in a more regular
pattern, 5R1. We separated the two types in advance.

Imagine two whales recorded together on Monday and again on Friday.
On Friday someone groups the calls correctly by speaker but hides
the names. Link Monday's two groups to Friday's. Both possible answers
use the same recordings, dates, social unit and coda type. A shift
common to both speakers that day cancels in the comparison.

For each call subtract the mean log gap from each of its four log gaps.
Average these vectors by caller within the recording. Compare both
assignments by total squared distance to the most recent earlier
recording shared by the pair. The simpler comparison just keeps the
ordering by geometric mean duration. This asks less than recognizing
a stranger ([#166](remote-voice.md), [#592](https://github.com/DenisSergeevitch/whales2human/pull/592)).
Unlike [#486](https://github.com/DenisSergeevitch/whales2human/pull/486),
it requires the two labels to share a recording on **both** days.

| Later date | Pairs | Correct by spacing | Correct by duration |
| --- | ---: | ---: | ---: |
| 2005-02-03 | 3 | 3 | 3 |
| 2005-02-07 | 1 | 0 | 1 |
| 2005-02-17 | 1 | 1 | 1 |
| 2008-05-03 | 1 | 0 | 0 |
| 2008-05-04 | 3 | 2 | 3 |
| 2009-01-31 | 2 | 0 | 0 |
| 2010-03-04 | 2 | 2 | 2 |
| 2010-03-30 | 1 | 0 | 1 |
| **1+1+3, equal weight per date** | **14** | **45.83%** | **75.00%** |

**Every spacing success was also a duration success.** On 7 February
the two groups (catalogue keys 891–892 and 885–887) reversed under
spacing compared with 3 February (843–855 and 818–819). The swapped
assignment cost .00865 less. Duration favored the recorded assignment
by .02213 in its own units. Even larger samples failed. The groups
starting at keys 2004 and 1990 on 4 May 2008 had 11 and 15 calls.
Both methods reversed them against 27 and 16 calls on 31 January 2009.

The planned requirements were 65%, a ten-point lead over duration and
above half after every target-date deletion. Dropping one target date
gave 38.10–52.38% for spacing. Removing trials touching one date on
either side gave 33.33–61.11%, and removing one individual gave
37.50–80.00%. With at least three calls in each of the four groups
(post hoc), spacing matched 3/7 and duration 4/7 on five dates.

Randomly reassign whole profiles among the individuals recorded together,
sharing the permutation for each date, unit and identical roster, including
when a target becomes a reference. Of 9,999 draws, 6,273 did as well for
spacing (plus-one tail .6274, required ≤.05). An exact recount gave
5,027,904/7,962,624 for spacing and 442,512/7,962,624 for duration
(.0556, post hoc). These are label controls. Repeated animals, unequal
sample sizes and selective attribution limit exchangeability.

**5R1 is unresolved.** Spacing won all three comparisons and duration
none. All three link the same two IDs on four dates, using 82 calls.
Six of 48 relabellings did as well. The floor was three distinct pairs
and six target dates. The two rhythms also have different rosters.

## Can one call be attributed to the wearer?

For each tagged whale B, use its latest historical 1+1+3 comparison with
each of three companions. Each comparison votes +1 if the call is closer
to B and −1 otherwise (ties zero). Average the votes. A positive sign
predicts the wearer. A negative sign predicts another whale, whose
identity may be completely unknown. Check against the **focal credit**
on B's tag, never the name attached to the deployment.

| Date and tag | Wearer calls correct | Other calls correct | Balanced accuracy | Duration |
| --- | ---: | ---: | ---: | ---: |
| 2014-04-24 · 114b | 15/19 | 11/22 | 64.47% | 9.09% |
| 2015-03-31 · 090a | 86/91 | **1/104** | 47.73% | 47.60% |
| 2015-04-10 · 100b | **0/27** | 52/61 | 42.62% | 84.21% |
| 2016-05-12 · 133a | 2/10 | 15/15 | 60.00% | 0% |
| 2016-05-13 · 134a | 11/11 | 1/6 | 58.33% | 50.00% |

Average the two hit rates within date, then average dates. **54.63%**
beat duration (38.18%) and always guessing one class (50%) but missed
60%. Dropping one date gave 52.17–57.64%. The same wearer on 114b and
133a went from 15/19 to 2/10. Four wearers, five dates, 366 decisions,
no ties. None of these credits independently localizes the source.

## Did another whale's call predict B taking the next turn?

Wait 400 ms after click five of an incoming 1+1+3. Given an immediate
next marked start in the same excerpt within six more seconds, forecast
whether it belongs to B. The baseline knows both roles' recent calling,
the four gaps in order, pressure at the decision and change over the
past two seconds. Multiply B's odds by 1.5 raised to the spacing vote.
Use the same update with duration and with the spacing vote reversed.

| Tag | B next after positive vote | B next after negative vote | Baseline | Spacing | Duration |
| --- | ---: | ---: | ---: | ---: | ---: |
| 114b | 3/5 | 1/5 | .14390 | .14049 | .13130 |
| 090a | 9/37 | — | .16891 | .16283 | .15614 |
| 100b | 0/2 | 2/25 | .01608 | .01677 | .01356 |
| 133a | — | 1/3 | .32253 | .32242 | .32291 |
| 134a | 0/2 | — | .00116 | .00251 | .00053 |
| **All, equal-date Brier error** | **12/46** | **4/33** | **.13051** | **.12900** | **.12489** |

The raw difference mixes dates. **All 37 cues on 090a favored B**,
and only two dates had both signs. Lower Brier error means better
probabilities. The .001510 saving fell short of .005 and lost to
duration. The reversed vote scored .13341. Pooling turns gave
.11510 → .11208. At probability .5, spacing corrected two decisions
(rows 3404 and 1971), raising correct calls from 66 to 68 of 79.

- **Later dates reversed the gain.** Development saved .004747 over
  47 turns. The three already studied later dates lost .000647 over
  32. Dropping one date from the combined result with forecasts fixed
  left .000369–.002227. Searching the update strength in hindsight
  saved only .001698 at about 1.48 times the log odds adjustment.
  **No common nonnegative strength can reach .005 on these forecasts.**
  As a post hoc bound, split strengths from 0 to 20 into steps of .01,
  plus one interval from 20 to infinity. Each probability changes in
  only one direction, so each binary squared error does too. Let each
  turn independently take its better endpoint in each interval. Even
  the best interval under that advantage saves at most .00176.
- **One early start mattered.** At S19A row 3404, a unanimous vote
  lifted B's probability from .440 to .541. B started .751125 s after
  click five. Requiring over one second removed just this turn and
  reversed the saving to −.000702. At row 3412 a unanimous negative
  vote lowered .382 to .292. B still came next at row 3413.
- **The particular call mattered little.** Rotate the votes in order
  within each excerpt. Only 7/19 excerpts had varying votes. Of 9,999
  rotations, 6,679 matched the saving (plus-one tail .668). Enumerating
  all shifts of the varying excerpts gave 72,180/107,640. Using the
  whole excerpt's mean vote saved .003700, a retrospective diagnostic
  that uses future information. Duration saved .005625 but varied in
  only three excerpts. Its mean vote saved .005292 and 163/414 shifts
  did as well as its actual placement.

## Coverage and limits

- [Diamant et al., S82R](../../SOURCES.md#s82r-recording-identifiers)
  include 4,930 historical codas (26,369 clicks). Exclude 3,291 anonymous,
  20 unclear and 575 other lengths. From 1,044 named fives remove six
  conflicting credits (same day, all four gaps within 2 ms) and one exact
  repeat. Of 635 remaining 1+1+3s, 339 contributed across 13 recordings,
  11 dates, seven IDs and seven pairs. The 29 shared pair-days include
  15 first observations. Using exact conflicts only left all decisions
  unchanged. Historical keys do not supply turn times.
- [Assayag et al., S19A](../../SOURCES.md#s19a-retagged-deployment)
  supply tag times and labels. Screen all 23 views for conflicting
  wearer credits (109 rows). Use one view per date. [S01](../../SOURCES.md#s01-dominica-dialogues)
  separates three truncated training sections as in [#366](local-turn.md).
  [Jacobs et al., S06 v2](../../SOURCES.md#s06-depth-and-posture) supply
  pressure. Fit the baseline on other development dates only, excluding
  repeat wearers. Use no spent date for fitting or selection.
- The five test views have 650 codas, 3,600 marks and 49 excerpts.
  Exclude 227 other types or lengths, five disputed and 52 collisions.
  Of 366 calls, 158 are wearer calls. From 208 incoming calls exclude
  56 with a call in progress, 46 with another onset through decision,
  five with unusable history, five without another start, 14 too late,
  one disputed next credit and two competing marks. No further losses
  to pressure coverage. The 79 turns span 19 excerpts.
- No scored cue matched a focal five on another same-day tag within
  2 ms on all gaps. Ten candidate links in the five test views all
  involved 5R2. The field labels can depend on acoustic attribution.
  Errors, echoes, distance, tag position or incomplete annotation
  could change the results. No assumption of silence, direct arrival,
  hearing or a response follows from the order on one tag.

Codex designed and ran the study. A [second implementation](../../experiments/duet_check.py)
read workbook XML, used six log ratios and a dot product to recover
every assignment, then decimal times and a separate Newton fit to
check every tag decision. All four probabilities on each of 79 turns
agreed within .00000012. This checks arithmetic on reused observations.

**Next test.** Record multiple returning pairs across days with independent
locations and continuous coverage. Identify each source blind to its rhythm.
Require both vote signs within the same bout and compare the same
recipient's next starts at similar calling pace and movement.
