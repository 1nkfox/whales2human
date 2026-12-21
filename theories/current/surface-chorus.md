# T-514 · Do other whales' codas change how soon a tagged whale dives?

**Inconclusive. The annotated tags almost never show a wearer calling at the surface without another whale calling too.** In 186 of 193 eligible cases, another whale's coda had started on the wearer's tag within the previous 30 s. Adding that cue to the wearer's own history changed the forecast of its remaining surface time by +0.004 log units. The planned bar was +0.03, and random shifts of the other whales' calls did as well 208 times in 1,000. The frozen rule calls the test inconclusive because no development date had ten cases without the cue, and there were 13 surface intervals instead of 40.

[Plan, frozen before scoring](../../experiments/surface-chorus-plan.md) · [Replay](../../experiments/README.md#surface-calls-and-departure-t-514) · [Script](../../experiments/surface_chorus.py) · [Independent recount](../../experiments/surface_chorus_check.py) · [PR #514](https://github.com/DenisSergeevitch/whales2human/pull/514) · @ashtukaturov with Claude Code

## The question

A tagged whale (the **wearer**) in the top 10 m hears codas from other whales. Two explanations predict opposite effects on how long it stays at the surface.

- **Coordination.** Calls help a group leave together, so the wearer dives **sooner** after another whale calls.
- **Socializing.** Coda exchanges mark time spent socializing at the surface, so the wearer stays **longer**.
- **Shared state, the rival to both.** The wearer's own elapsed surface time, posture, vertical speed and calling, plus earlier calls by others, already carry the information. The latest call adds nothing.

Each forecast is made at the end of one of the wearer's own codas, flagged `Focal` by [Assayag et al.](../../SOURCES.md#s19a-retagged-deployment), while it is shallower than 10 m. Anchoring on its own call means the annotator was marking calls at that moment. The cue is whether a non-focal coda started on the same tag in the previous 30 s. The outcome is the time until the wearer last leaves the top 10 m before reaching 30 m and staying deeper than 20 m for a minute. Depth and pitch come from [Jacobs et al.](../../SOURCES.md#s06-depth-and-posture). All dates were analysed before, so this is **exploratory**.

## What the tags allow

| Development tag | Wearer codas | Deeper than 10 m | No earlier 30 m dive | Eligible | Surface intervals | Cue / no cue |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 106a, 2014-04-16 | 50 | 25 | 0 | 0 (25 after the release cut) | 0 | 0 / 0 |
| 114b, 2014-04-24 | 28 | 27 | 0 | 1 | 1 | 1 / 0 |
| 119a, 2014-04-29 | 59 | 47 | 0 | 12 | 1 | 8 / 4 |
| 061b, 2015-03-02 | 407 | 256 | 30 | 121 | 6 | 119 / 2 |
| 078a, 2015-03-19 | 70 | 34 | 36 | 0 | 0 | 0 / 0 |
| 085a, 2015-03-26 | 199 | 138 | 29 | 32 | 2 | 31 / 1 |
| 090a, 2015-03-31 | 142 | 93 | 22 | 27 | 3 | 27 / 0 |
| **All** | **955** | **620** | **117** | **193** | **13** | **186 / 7** |

Most wearer codas (620 of 955) were made deeper than 10 m, mostly while descending. No departure was censored. Two dates contribute no eligible case.

**Coverage.** After each wearer's first 30 m dive, these tags spent 43,465 s in the top 10 m. Only 1,790 of those seconds (4.1%) lie within 30 s after any annotated coda start, and 1,613 after a non-focal one. Silence cannot be inferred from the other 96%, because [missing marks are not silence](annotation-coverage.md). A design that scores surface moments without a wearer call would compare annotated time with time of unknown coverage. This post hoc diagnostic is the main reason the question stays open.

## Scores

Lower mean absolute error in ln(remaining time + 10 s) is better. Each surface interval counts once within a date, and the five scored dates count equally. Leave one date out.

| Check | M0 history | M1 adds the cue | Gain | Dates improved | Cue coefficient < 0 |
| --- | ---: | ---: | ---: | :---: | :---: |
| Primary, 193 anchors | 0.756179 | 0.751773 | **+0.004406** | 2 / 5 | 4 / 5 |
| Placebo, a non-focal start 60–90 s earlier | 0.756179 | 0.834228 | −0.078049 | 1 / 5 | 3 / 5 |
| Movement screen, 73 anchors | 1.255886 | 1.010844 | +0.245043 | 5 / 5 | 5 / 5 |
| Later reused dates, fit once, 41 anchors | 1.729246 | 1.711532 | +0.017713 | 2 / 2 | — |

- **Circular shift.** Shifting all non-focal starts within each tag's annotated span gave a null median of −0.002614 and a 95th percentile of +0.040523. 208 of 1,000 shifts matched or beat +0.004406 (p = 0.208).
- **The movement screen looks strong but rests on three cases.** Removing anchors already descending or nose-down leaves 73, of which only 3 lack the cue (2 on 29 April 2014, 1 on 26 March 2015). Its +0.245 gain amounts to fitting a separate level for those three anchors. It is not evidence.
- **The later dates cannot test the cue.** All 41 later anchors (1 April and 10 April 2015) had a recent non-focal coda, so their gain reflects the other fitted coefficients, not the cue.
- **Direction.** The seven cases without the cue had a median remaining surface time of 1,339 s, against 673 s with it. That points toward coordination. However, it comes from seven calls in four surface intervals on three dates, and the forecast gain did not hold up.

| Tag | S19A line | Call ends (s) | Remaining surface time (s) | Descending or nose-down |
| --- | ---: | ---: | ---: | :---: |
| 119a | 3507 | 2,891.2 | 1,510.9 | yes |
| 119a | 3534 | 3,057.4 | 1,344.7 | no |
| 119a | 3535 | 3,063.1 | 1,339.0 | no |
| 119a | 3536 | 3,560.7 | 841.4 | yes |
| 061b | 89 | 3,876.8 | 388.1 | yes |
| 061b | 852 | 16,967.6 | 389.0 | yes |
| 085a | 1871 | 20,594.5 | 1,890.1 | no |

These are the only development cases without the cue. Line numbers count the header as line 1.

## Checks and corrections

- **Independent recount.** A second implementation, [surface_chorus_check.py](../../experiments/surface_chorus_check.py), was written by a separate agent from the plan alone, without reading the first script. It reproduced every count (955, 620, 117 and 193 anchors, 13 intervals, a 186 / 7 split, 0 dates passing the arm gate), the verdict, and the direction of every fold. Its scores agree within 0.0016 per date, with G = +0.004407, placebo −0.077416 and screen +0.245982. One cause is confirmed. The plan counts rows with the same start once. The first script applies that across `Focal`, which drops five non-focal rows on development tags that share a start with a wearer row. The recount applies it within each flag. Under the recount's reading, the first script matches the movement screen exactly and gives G = +0.004425. A residual of up to 0.0015 per date on the unscreened anchors remains unexplained. It does not change any decision item. The recount ran 50 shifts only, and it reproduces the later dates as frozen (+0.008262), before the start-up fix below.
- **Post hoc, sensor start-up.** Some tags begin with spurious depth samples (100.3 m on 134a, 46.6 m on 114b). On 134a that spike counted as an earlier dive and admitted 10 later-date anchors. Ignoring the first second of each record removes them. The later-date gain was +0.008275 on three dates before the fix and is +0.017713 on two after it. No development anchor changed. The recount flagged the same spike independently.
- **Post hoc, fitting rule.** Some shifted cues were constant or collinear within a training set. Such a column now gets coefficient 0. This changed no primary, placebo or screened fit.
- Both tables were checked against their pinned SHA-256 values. S19A start times equal S01 on the 2,788 rows the two share.

## What would settle it

Continuous, fully annotated surface audio, or an automated detector with a documented miss rate, on the wearer's tag, so that "no other whale called" becomes an observation. Then repeat this frozen design with enough surface intervals (at least 40, and ten no-cue anchors on four or more dates). The bigger task is to find surface periods where the wearer calls alone. In these annotations they are rare, which may itself reflect how calls cluster in exchanges, or which stretches were annotated. A recording on a second tag would show whether the other whale was nearby, or a distant caller the wearer may not have attended to.

[Dive intentions](dive-intention.md) · [Coverage limits](annotation-coverage.md) · [Inputs and credit](../../SOURCES.md) · [Log](../../LOG.md)
