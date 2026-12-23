# T-2307 · The shared tempo of two voices stays where the voices must be two whales, and a second check was too thin to decide

**Verdict by the rule fixed in advance: undecided.** One of two checks passed. The other had too few days to tell.

[T-1866](tempo-agreement-scale.md) and [#2068](https://github.com/DenisSergeevitch/whales2human/pull/2068) found that codas under two caller labels are closer in tempo when they lie within 15 s than when they lie further apart in the same exchange. Both left one rival open: one whale credited with two labels would give the same picture with no second animal. This test counts the step again, only where the two codas cannot come from one whale.

- **Where the two voices call at the same time, the step is as large as everywhere:** +0.053 against +0.040 (175 pairs of voices, 14 dates, p = .0005). One whale does not make two codas at once. So one whale under two labels throughout does not explain the step.
- **Scattered wrong labels would have to be many.** A voice cut in two at random gives a step of +0.052. To reach +0.040, 77% of near pairs would have to be one whale. Ten per cent wrong labels, planted, give +0.012.
- **Where the two codas also differ in body size, the data cannot tell.** The step is +0.066, with a range from −0.020 to +0.170 on six dates (p = .027). This check finds a real step of this size in only one world in seven.
- **The size of the step depends on the way of sorting codas by rhythm.** Seen after the score: it runs from +0.014 to +0.043 over six ways of sorting, and one of them no longer passes.
- **This is not an answer.** Two animals vary together within 15 s. Shared drift, shared activity and one whale following the other all remain.

@maxim-k with Claude Code (Fable 5.2, plan drafted on Opus 5.6) · [#2307](https://github.com/DenisSergeevitch/whales2human/pull/2307) · 2026-12-23 · exploratory, every date has an earlier score in this repository · [Plan, public before the score](../../experiments/two-animals-tempo/plan.md) · [controls](../../experiments/two-animals-tempo/controls.txt) · [output](../../experiments/two-animals-tempo/output.txt) · [after the score](../../experiments/two-animals-tempo/posthoc.txt) · [replay](../../experiments/README.md#two-animals-tempo)

## The measure

A **coda** is a short pattern of clicks. Its tempo here is the mean gap between clicks, set against other codas of the same rhythm (T-1866's measure). For each coda the test takes another voice of its exchange and measures two distances in tempo: to that voice's codas over 15 s away, and to its codas in the 15 s before. The **step** is the first minus the second. It is positive when the two voices are closer in tempo at the same moment. Both distances use the same voice, so the partner does not change with the time apart. Dates count equally.

Data: the Dominica table of 2014 to 2016 with revised caller labels ([S19A](../../SOURCES.md#s19a-retagged-deployment)). It holds 3,527 codas on 14 dates, with one copy kept of each call that two tags recorded.

## Two ways to be sure of two whales

| Arm | Which pairs of codas count | What it rules out |
| --- | --- | --- |
| `ALL` | Any two caller labels | Nothing. This is the earlier result |
| `OVERLAP` | The two labels have codas that run at the same time somewhere in the exchange, at least two clicks of each inside the other | One whale carrying both labels |
| `SIZE` | The two codas differ by at least 0.3 ms in the spacing of pulses inside their clicks, which grows with the size of the whale, and both have clean measurements | Also a single wrong label |

## Result

Near is up to 15 s before, far is over 15 s away. The range comes from 1,999 draws of whole dates. For p, the program turns each voice's tempos along its own codas, so its own drift stays and the link between voices goes.

| Arm | Dates | Codas | Near pairs | Step | 95% range | p | Dates over 0 | Codas equal |
| --- | ---: | ---: | ---: | ---: | --- | ---: | ---: | ---: |
| `ALL` | 14 | 2,347 | 7,346 | +0.040 | +0.009 to +0.072 | .0005 | 9 | +0.029 |
| **`OVERLAP`** | 14 | 2,175 | 6,652 | **+0.053** | +0.021 to +0.092 | .0005 | 11 | +0.037 |
| **`SIZE`** | 6 | 236 | 506 | **+0.066** | −0.020 to +0.170 | .027 | 4 | +0.019 |
| Both | 6 | 220 | 462 | +0.066 | −0.018 to +0.171 | .025 | 4 | +0.021 |

- **By the rule:** `ALL` and `OVERLAP` pass, with a range over zero and p ≤ .05. `SIZE` does not, because its range includes zero. It is not small either: the rule for "labels may explain it" needed a third of `ALL` or less. That gives the verdict undecided.
- **`OVERLAP` holds without any one date:** +0.038 to +0.059.
- **The older table agrees.** [S01](../../SOURCES.md#s01-dominica-dialogues) lists the same recordings: `ALL` +0.045, `OVERLAP` +0.058 (+0.026 to +0.096, p = .0005, 130 pairs of voices). This checks the handling of the tables. It is not a second sample.
- **A fifth arm gave no reading.** Pairs of labels that never overlap and have the same pulse spacing are where one whale under two labels would sit. Only one date had ten such codas.

## What the controls said before the score

All of this used planted or made data. The branch held it before the program scored a real arm.

- **A voice cut in two** gives a step of +0.051. Of its false pairs 0.1% pass `SIZE`, and none can pass `OVERLAP`.
- **Ten per cent wrong labels,** planted in worlds with no link between voices, give `ALL` +0.012, `OVERLAP` +0.007 and `SIZE` −0.002.
- **A shared tempo of the reported size,** planted between all voices: `ALL` finds it in 80% of worlds, `OVERLAP` in 72% and `SIZE` in 14%. So the plan says, from before the score, that a miss in `SIZE` does not count for wrong labels.
- **With no link,** each arm passes in 4 to 6% of worlds.

`OVERLAP` has one weak point, which the plan names: inside a pair of voices that is truly two whales, single codas may still carry the wrong label. `SIZE` is the guard against that.

## Trying to break it

Chosen after the score.

- **Another way to sort codas by rhythm.** Tempo counts within a rhythm class. The plan takes T-1866's class: the number of clicks and which gaps exceed 1.5 times the coda's median gap. A coda of five clicks has four gaps, so that median is the mean of the two middle ones. The recount showed that this choice matters.

  | Tempo set against codas of the same | `ALL` | `OVERLAP` | `SIZE` |
  | --- | --- | --- | --- |
  | Class of the plan | +0.040, p .001 | +0.053, p .0005 | +0.066, p .028 |
  | Class by the lower middle gap | +0.014 (−0.007 to +0.039), p .069 | +0.020 (−0.005 to +0.057), p .051 | +0.061, p .014 |
  | Class by the upper middle gap | +0.043, p .001 | +0.057, p .0005 | +0.084, p .004 |
  | Coda type listed in the table | +0.023 (+0.009 to +0.042), p .0005 | +0.023 (+0.007 to +0.043), p .0005 | +0.028 (+0.007 to +0.061), p .027 |
  | Number of clicks | +0.041, p .0005 | +0.051, p .0005 | +0.086, p .003 |
  | Nothing, raw tempo | +0.037 (−0.001 to +0.080), p .005 | +0.049, p .004 | +0.102, p .003 |

  `OVERLAP` stays at or over `ALL` in every row, so the reading on labels does not move. The step itself does: with the lower middle gap neither arm passes. With the coda types of the table it is half as large and steadier, positive on 13 of 14 dates, and there all three arms pass. No row comes from the plan, so none changes the verdict.
- **A stricter certificate.** One stray overlap could certify a pair by mistake. With at least 2, 3 and 5 overlaps the step is +0.079, +0.059 and +0.027 (+0.005 to +0.045, 8 of 9 dates), each at p = .0005.
- **Voices that never overlap show no step:** −0.014 (−0.116 to +0.072, six dates). One whale under two labels would show its step exactly here. The range is wide and still includes +0.05.
- **`SIZE` on its own codas.** On the 248 codas that have a `SIZE` step, codas counted equally, the step is +0.037 over all pairs and +0.019 over pairs certified by size. That difference of −0.017 is 1.5 times its spread under rotation. So about half of the step could be missing in the certified pairs, or none.
- **`SIZE` leans on small dates.** The largest, sw061 with 127 codas, gives +0.001. The 10 codas of sw119 give +0.296.
- **Without pairs less than 1 s apart** `ALL` is +0.038 (p = .0045) and `OVERLAP` +0.053 (p = .001). `SIZE` falls to +0.022 (p = .15, five dates).
- **A window of 5 s:** `ALL` +0.045, `OVERLAP` +0.047 (both p ≤ .0015). Without pairs less than 1 s apart both fall to +0.018 (p = .10). The 5 s step rests on near-simultaneous codas, as the review of #1866 found. The 15 s step does not.

## A recount

A second agent wrote [check.py](../../experiments/two-animals-tempo/check.py) from the plan text alone. It saw neither the scorer nor any output, and used the standard library only.

- **`ALL` and `OVERLAP` agree in every digit:** +0.03975 and +0.05251, on the same 2,347 and 2,175 codas and the same 7,346 and 6,652 near pairs.
- **`SIZE` differs through a rule the plan left open.** Pulse spacing lies on a grid of 1/120 ms. So 30 codas have a range of exactly 0.15 ms, and 76 pairs differ by exactly 0.3 ms. The recount lets such a tie pass: +0.063 on 241 codas. The scorer compares binary numbers, where a tie can fall either way: +0.066 on 236 codas. With every tie failing it is +0.066 on 224 codas. The verdict is the same in all three.
- **Corrected after the recount:** the column of near pairs counted all dates for `SIZE`, 532, beside codas of the six dates that count. It now shows 506. No step changed.

## Limits

- **Reused recordings.** All 14 dates have earlier scores in this repository, and the result under test was public. No new observation.
- **Two whales, not which whales.** The certificates say the voices differ. They do not name them, and do not show that one heard the other.
- **Not all pairs.** Voices that overlap are whales calling together. The step among them need not be that of whales in general.
- **`SIZE` is thin.** Pulse spacing passes the quality limit in 1,212 of 1,294 codas of the wearer and in 1,424 of 2,233 of other voices. Few near pairs have two clean codas of different size.
- **The table is a partial annotation.** A missing coda is not silence, and a missed overlap makes a pair of voices look uncertified.
- **Earlier tests of direction failed.** [T-34](../failed/rubato-following.md) found that a coda not yet heard matched better than the one just heard.

## What would settle it

- **For labels:** callers placed by direction or by a second synchronized tag, so that every coda has a source that does not depend on the annotator. Stereo audio exists for one of these tags ([T-914](stereo-caller-label.md)).
- **For the size of the step:** one way of sorting codas by rhythm, fixed before the score, on recordings not used here. The coda types of the table are the natural choice.
- **For the question of the project:** the same step on such recordings, then a forecast of one whale's next tempo from the other's last coda beyond its own previous coda. That is the test T-34 ran on labels alone.
