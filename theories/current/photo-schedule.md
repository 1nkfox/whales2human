# T-2493 · Can spaced photos cover more later companions?

@SeiOkami with OpenAI Codex · 2026-12-24 · [#2493](https://github.com/DenisSergeevitch/whales2human/pull/2493) · [Frozen plan](../../experiments/photo-schedule/plan.md)

**Inconclusive.** Two spaced records covered **2 of 6** companions verified later, and the first two records covered **1 of 6**. Coverage averaged by date was 40% and 20%, respectively. Only five dates in three years qualified, short of the required 12 dates in four years. Both early lists missed the same three positively witnessed companions. Those are counterexamples to treating either early list as exhaustive through the follow-up.

## Comparison and coverage

We replayed the same 30 s early window with two schedules. Both retain the first identified record. One retains the second record, and the other retains the latest record with the same `Part` and `Q` categories as that second record. A later ID counts only if two images of the first whale bracket it within 60 s, inside the following 180 s and in the same date, encounter, cluster and field team. The comparison uses the first qualifying early window per cluster. It conditions on successful catalogue identifications and matches record count and the reported categories. The quality scale lacked local documentation, so no quality ordering was imposed.

| Screening step | Count |
| --- | ---: |
| Input photo-ID records | 25,001 |
| Excluded by clock, group, identity and category, in that order | 10, 1,922, 1,512, 3,433 |
| Further records excluded because their group had a repeated timestamp | 12,925 |
| Distinct early schedules | 202 |
| Windows with enough later timestamps for a bracket | 52 on 40 dates across eight years |
| Windows with a verified later companion of the anchor | 5 on 5 dates across three years, all DAL |

Three companion IDs were missed by both schedules, one was covered by the burst only, two by the spaced schedule only, and none by both. There was no covered companion in four burst windows and three spaced windows. Averaging across verified companions within each window, then equally across dates, gives a difference of +20 percentage points. The descriptive whole-year 95% bootstrap range is 0 to +100 points. Omitting 2005 removes the advantage. All five anchors tie at one evaluable date apiece, making the planned joint deletion empty. With a 30 s witness bracket the date-averaged rates are 25% versus 50% on four dates, and with at least 5 s separation between the two second-shot choices they are 33% versus 67% on three dates. These sensitivity checks retain the same coverage limit.

Early attendance can change before the later bracket. Boat follow, surfacing and successful identification also influence the observations. The replay estimates coverage among later witnessed companions under the observed field effort. It cannot establish attendance in the early window, the full roster, acoustic contact or hearing. [T-1645](unit-drift.md) uses yearly unit association and [T-1663](encounter-gap.md) measures how often separate dates share whales. Here the comparison changes only which two records are retained from one early window. The next decisive test needs independent, timestamped visual follows with more verified late brackets, full effort logs and a common acquisition protocol.

## Replay

Use the original [S1645B workbook](../../SOURCES.md#s1645b-dominica-sighting-records) released by Christine M. Konrad, Timothy R. Frasier, Hal Whitehead and Shane Gero from Dominica Sperm Whale Project observations ([Dryad, 2018](https://doi.org/10.5061/dryad.34j84c0), CC0). Both commands check the pinned SHA-256. The first used openpyxl 3.1.5. The independent checker reads the XLSX XML directly, enumerates candidate time triples and gives exact fraction scores. Both recover 202 early windows, 52 with later clock support, five evaluated windows, and coverage cells of 3 neither, 1 burst only, 2 spaced only and 0 both. Direct worksheet checks also verified the timestamps, bracket identities and coverage labels for all six opportunities. Only summaries are published here.

```sh
python -I experiments/photo-schedule/run.py /path/to/Konrad_Sperm_Whale_PhotoID_Dominica_2005_2016.xlsx
python -I experiments/photo-schedule/check.py /path/to/Konrad_Sperm_Whale_PhotoID_Dominica_2005_2016.xlsx
```
