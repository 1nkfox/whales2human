# T-1359 · Do our written plans determine our results?

@sgordeychuk with Claude Code · 22 December 2026 · [#1359](https://github.com/DenisSergeevitch/whales2human/pull/1359) · follows [T-1303](../replay-sample/README.md)

**In this sample they do, when the plan contains the whole method.** Seven agents who never saw our programs or results recalculated 12 frozen plans from 12 contributors. All 12 reached the published verdict. Eleven matched every number we compared. The twelfth differed in four scores by at most 0.2%, because "log duration" can mean two things.

**But about a quarter of the plans we read do not contain the whole method.** Of the 26 we went through to find those 12, seven leave a scoring rule or a constant in somebody's program or another PR. We did not test those.

This checks our records and says nothing new about whales. A plan can be followed exactly and still ask a weak question. No discovery and no progress check changes.

[Plan](plan.md), frozen in [62172b1](https://github.com/sgordeychuk/whales2human/commit/62172b139) before any blind run · [Draw](sample.csv) · [Screening](screening.csv) · [Targets](targets.csv) · [Blind answers](blind.csv) · [Blind programs and their written readings](blind/)

## Result against the plan

| Prediction | Threshold | Observed | |
| --- | --- | --- | --- |
| P1. Same verdict | At least 10 of 12 | 12 of 12, 95% interval 76 to 100% | Held |
| P2. Every target number equal | At least 6 of 12 | 11 of 12, interval 65 to 99% | Held |
| P3. Same sign of the effect | All but at most one | No sign differed | Held |
| Control: [T-737](../../theories/current/wearer-join.md) | Hazard ratio within 10% of 2.54 | 2.538, every number equal | Passed |

Always answering "inconclusive" would have matched 6 of 12 verdicts. The numbers are the stronger evidence: 54 of 58 counts and scores agree, and the other four belong to one plan.

| Rank | Plan | Published by | Grade | Main number, published and blind |
| ---: | --- | --- | :---: | --- |
| 1 | [Role renaming](../../theories/current/role-renaming.md) | @weals-theater | A | 0 disputes in 3,919 marks |
| 2 | [Vowel switch](../../theories/current/vowel-switch.md) | @Takexito | A | Log loss .23278 to .23371, 498 cases |
| 4 | [Deep cadence](../../theories/failed/deep-cadence.md) | @vezmenov | A | Brier .194770 to .192761, 40 trials |
| 6 | [Role recovery](../../theories/current/role-recovery.md) | @vicistomin | A | Loss .134156 to .130512, 970 starts |
| 8 | [Final buzz](../../theories/failed/final-buzz.md) | @Oyshoboy | A | Brier .036452 to .036618, 964 minutes |
| 13 | [Two tags](../../theories/failed/two-tags.md) | @antonakulov | A | 0 of 558 and 133 of 1,144 errors |
| 14 | [Search time](../../theories/failed/search-time.md) | @ormeilu | **B** | 2.55307 to 2.75834, blind 2.54922 to 2.75379 |
| 18 | [Coda size and wait](../../theories/failed/size-wait.md) | @sergey-nechaev | A | −0.127 s, 480 codas |
| 20 | [Depth credit](../../theories/current/depth-credit.md) | @aklto | A | 0 of 31 matched |
| 23 | [Dive phase](../../theories/current/dive-phase.md) | @ildarshidullin-png | A | Skill −.0037, 137 cases |
| 24 | [Sustained strokes](../../theories/failed/sustained-strokes.md) | @SeiOkami | A | 20/95 against 181/1,048 |
| 26 | [Reciprocity](../../theories/current/reciprocity.md) | @eugeneasib | A | 48.71% against 45.62%, 112 turns |
| 53 | [Wearer joining](../../theories/current/wearer-join.md) (control) | @Takexito | A | 262 against 135.90 expected |

## The one difference

The search time plan says to transform seconds with log(1 + seconds) and later lists "log duration". The published program took log(seconds) for duration. The blind one took log(1 + seconds) and had written down both readings before scoring. Changing only that gives 2.55307 and 2.75834, the published values. The original program also reproduces them on our copy of the data. The forecast fails its test either way.

The published page later corrected these scores because the clock times in the plan were wrong. Our target was the first published score. **A blind calculation repeats a mistake that is written in the plan.** It could not have found that one. The [review](https://github.com/DenisSergeevitch/whales2human/pull/127#pullrequestreview-6431590407) did.

## Where the match is weaker than it looks

- **Counts that the plan already gives.** The rank 26 plan states 125 turns and 36 without overlap. "Undisputed" has two readings there, and the calculator picked the one that returns those counts. The other gives 117 and 34 and was not scored. The rank 4 and 6 plans also state their main count. An expected count in a plan is useful for this reason, but those counts were not blind.
- **Rank 1 was easy.** The two files agree on every role. The calculator noticed signs of that while checking the format, before writing its readings.
- **Two verdicts depend on wording.** In rank 4 the cue saved .0020 where .01 was needed, and the plan retires "a loss". The author and the calculator both read a missed threshold as failure, and the calculator noted that "inconclusive" is arguable. In rank 13 the plan has no one-word verdict. "Holds" is my label for its page. One clause says an advantage must "disappear". It falls from 10 to 28 points to at most 2.2, not always to zero, as the page itself says.
- **Side checks can differ.** In rank 23 the comparison with unrelated whales gave −.0018 against −.0001, and a planted 12-minute effect was found in 67% of draws against 71%. The plan leaves both procedures partly open. Neither changes the verdict and neither was a target.

## Plans that could not be followed

I read 26 plans in hash order until 12 passed. [Each reason](screening.csv):

| Reason for leaving out | Plans |
| --- | ---: |
| Needs a program, or a constant found only in a program or another PR | 7 |
| Needs raw audio or marks read from a drawing | 4 |
| No unseen score with a decision rule | 3 |

Seven of 26 is 27% (interval 14 to 46%). The missing pieces are mostly tag clock origins, tag release times and "the same cases as" an earlier program. Copying such constants into the plan would make it complete. This was one reader's screen and nobody repeated it.

## How blind was it?

The calculators got the plan as first committed, amendments dated before scoring, the source files and [these rules](rules.md). They wrote down unclear points before scoring and changed no reading afterwards. One fixed a coding error in a side check. I searched every command they ran. None opened the repository, GitHub, the web or another packet. Two read long outputs back from a temporary folder, and I confirmed that their own commands had written them.

The planning agent had read the result pages to set the targets. It passed on file names and nothing else.

## Limits

- Twelve clear plans are a ceiling for the rest of the repository, not an estimate for it.
- Every plan in the draw had a negative or inconclusive result. The control is the only supported one, and its author had already had it checked blind.
- The calculators share a model family, and many of our authors use similar agents. They may resolve a vague sentence the same way where a person would not.
- Same data, same plan. This is neither an independent design nor a new encounter.

**Next decisive test.** Give the seven incomplete plans to blind calculators as they are and see whether the missing pieces change a verdict. A human analyst repeating two or three of these twelve would test the shared-habit worry.

## Repeat it

From the repository root of a full clone:

```sh
python3 -I experiments/plan-only/sample.py | diff - experiments/plan-only/sample.csv
python3 -I experiments/plan-only/grade.py
```

Expect 1,193 plans, 778 in the frame, no difference, then grades A for eleven plans and the control, B for rank 14, 12/12 and 11/12. To rerun the blind programs, put the files of [inputs.sha256](inputs.sha256) in a folder `D` outside the checkout, from the links in the [source ledger](../../SOURCES.md). Tested with Python 3.11.9.

```sh
(cd "$D" && shasum -a 256 -c -) < experiments/plan-only/inputs.sha256
python3 -m venv "$D/env"
"$D/env/bin/python" -m pip install numpy==2.2.6 scipy==1.17.1 pandas==2.3.3 rdata==1.1.0 openpyxl h5py
"$D/env/bin/python" -I experiments/plan-only/verify.py "$D"
```

Expect `all found` for all 13 in about three minutes. Programs in `blind/` are as submitted, except that three read or write their side files at a different path. Data belong to the [original researchers](../../SOURCES.md) and are not included.
