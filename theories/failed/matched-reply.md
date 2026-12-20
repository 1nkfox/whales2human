# T-131 · Does a matched reply keep the other whale calling?

**No, not beyond what the other whale was already doing.** Whale B makes a coda and another voice A answers. B called again within 10 s in **192 of 243** cases when A's coda copied B's type and in **180 of 223** when it did not. The date-stratified difference was **−0.051**, the opposite of the prediction. Adding the match to a forecast built from recent calling made held-out dates worse by **0.006 bits** on average, improving only 2 of 5 scored dates. On the separate 2023 birth encounter, B continued more often after a match (339/515 vs 202/341). The frozen forecast still gained nothing (−0.0007 bits), because the calling rate already explained the difference. This is a failed forecast on these annotations, not a statement about what matching means to whales.

@Takexito · [PR #131](https://github.com/DenisSergeevitch/whales2human/pull/131) · [Plan, frozen before scoring](../../experiments/continuation-plan.md) · [Script](../../experiments/continuation.py) · [How to reproduce](../../experiments/README.md#matched-replies)

## The test

- **Cue.** A's coda *matches* B's last coda when both have the same click count and every gap, as a fraction of the coda's duration, is within 0.10.
- **Prediction time.** A's last click.
- **Outcome.** B starts another coda in the next 10 s.
- **Opportunities.** A's coda must be the next annotated start after B's. It must start after B has finished and within 8 s.
- **Abstentions.** Overlapping pairs are excluded. We abstain when B had already called again before A finished. We also abstain when the recording has no annotated start 10 s or more later, because missing annotation is not silence.
- **Expected direction.** Matching raises B's continuation. The plan took this direction from the description of matching in exchanges by [Schulz et al. 2008](../../SOURCES.md#s131s-coda-matching-study); it is our hypothesis, not their claim.
- **Rival.** Matching is common in dense bouts in which B would keep calling anyway.
  - The baseline is a ridge logistic model trained on other dates. It uses B's silence since its last coda and the number of codas from B, A and third roles in the past minute.
  - A placebo replaces the cue with A matching an *older* B coda that ended at least 60 s earlier.

## Results

| Sample | Scored | B continued after match | After mismatch | Stratified difference | Forecast gain from match |
| --- | ---: | ---: | ---: | ---: | ---: |
| [S01](../../SOURCES.md#s01-dominica-dialogues) development, 7 dates (one tag each) | 466 | 192/243 | 180/223 | −0.051 by date | −0.00583 bits (2/5 dates positive, sign-flip p 0.84) |
| Same, click count only | 466 | 210/265 | 162/201 | −0.043 | −0.00896 (0/5) |
| [S05](../../SOURCES.md#s05-birth-encounter) birth encounter, 17 segments, scored once | 856 | 339/515 | 202/341 | +0.066 pooled, +0.033 by segment (exploratory; see note) | −0.00073 bits |
| S01 later dates (spent by F04), scored once | 116 | 68/74 | 36/42 | +0.046 | −0.00233 bits |

- **S05 stratification note.** The script now stratifies S05 by segment (`Recording`) and prints both values. In the earlier version it grouped S05 by its single date, so the documented command printed only the pooled +0.066 under the stratified label. The numbers in the table did not change.
- **Development uncertainty.**
  - A bootstrap over 48 recordings puts the pooled difference between −0.100 and +0.077.
  - One tag date, 2 March 2015, holds 318 of the 466 opportunities. Removing it from the data and rerunning leave-one-date-out on the other six dates gives a mean gain of **−0.0044 bits**, positive on 3 of 4 scored dates. Removing any other single date gives −0.0041 to −0.0087.
  - *Earlier version:* −0.0007 without 2 March and −0.0064 to −0.0077 without any other date. Those values only dropped the omitted date's test score; the remaining dates were still scored by models trained on it, so they were not an analysis without that date.
  - Two dates were not scored (fewer than 10 opportunities). On 24 April 2014 all eight opportunities were matches.
- **Placebo.**
  - 243 opportunities had an older B coda to compare. On that subset the real cue gained +0.012 bits and the placebo +0.010.
  - Refitting without 2 March leaves two scored dates on this subset: real −0.0146, placebo −0.0472. Both subset gains depend on that one date.
  - The placebo, which cannot carry a reply, does about as well. That points to shared repertoire and bout state, not the coda just heard.
- **Exclusions in development.**
  - 1,519 cross-role adjacent pairs, of which 631 overlapped, 34 started more than 8 s later and 6 had fewer than 3 clicks.
  - In 320, B had already called again. In 62, coverage ended too soon.

## Two cases

Rows include the header and come from [S01](../../SOURCES.md#s01-dominica-dialogues) tag 106a, 16 April 2014.

| Rows | What happened | Result |
| --- | --- | --- |
| 3178 → 3179 | Role 1 gives a four-click regular coda (gaps 452, 434, 433 ms). Role 2 answers 5.9 s later with the same rhythm. Role 1 is not annotated again within 10 s while role 2 keeps calling. | Match, no continuation |
| 3181 → 3182 | Role 2 gives a four-click regular coda. Role 3 answers with a five-click coda ending in two fast gaps. Role 2 calls again 4.2 s after role 3 finishes. | Mismatch, continuation |

## Limits

- Roles are local annotator labels and may pool animals. We cannot show that B heard A.
- A continuation may be unannotated even when the recording continues.
- The S01 dates were already used by many PRs for other outcomes, so the development analysis is exploratory.
- S05 is a different year and annotation team, but it is a single encounter.
- The 0.10 rhythm tolerance is coarse and was not tuned.

## Independent check

A separate implementation loaded the CSVs into SQLite and selected opportunities with self-joins, sharing no code with the script. It reproduced all 466 development opportunities row by row, with the same match labels and outcomes. It also matched the S05 counts (339/515 and 202/341) and the later-date counts (68/74 and 36/42). It is a calculation check on the same data, not a replication.

## What would change this

An encounter with independently localised callers, where B's continuation could be scored against its own rhythm. For example, a whale that usually keeps calling should fall silent more often after a mismatch than its own rate predicts.
