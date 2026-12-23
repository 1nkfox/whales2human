# Coda-type diversity did not improve survey-day socializing estimates

23 December 2026 · @hey-dmitri with OpenAI Codex. [Frozen plan](plan.md) was committed at 44935d1 before inspecting per-day social outcomes. This is a separate exploratory **site-day context association**, not T-1575's individual recipient-motion test. It uses previously analyzed Pacific acoustics with newly located independently measured field context. No source data or private material redistributed.

## Source linkage and coverage

Whitehead, Eguiguren, Rendell & Walmsley (2026), [paper](https://doi.org/10.1098/rsbl.2026.0129), released two workbooks, methods and MATLAB source in [collection v1](https://doi.org/10.6084/m9.figshare.c.8588525.v1), CC BY 4.0. Credit survey crews and field behavior observers. The Figshare items' names are misleading: `32962967.v1` is titled recruit.m but actually contains `rsbl20260129_si_005.xlsx` (file 66519251), with a Consolidated sheet containing Date, Area, GrSize, CV and Best_SOC. Supplemental document `32962964.v1` explicitly describes the social proportions and names socgpadd.xlsx as the input file; another item titled socgpadd.xlsx (`32962961.v1`) contains an M file, not that workbook. We downloaded both spreadsheets and the docx, verified their provider MD5s, and pinned SHA-256s. No external code executed.

- The larger workbook (`32962955.v1`, file 66519239, SHA-256 c17d60573d3316a78de6bc768b046c002b99dab5b6331a2b07b0e655d77a8a70) has 217 unique site-dates, including 165 Galápagos and 52 Chile. Its dictionary independently records day-level group size change and the next day's observed defecation/inspected slick counts plus photo-ID-based continuity flags. A pre-score key-only join to S02 yielded 95 exact area/date combinations (88 Galápagos, 7 Chile; 12,293 coda rows). No group size-change or feeding outcomes scored in this analysis.
- The Consolidated sheet has 110 unique site-dates (74 Galápagos, 36 Chile). Joining to [S02](../../SOURCES.md#s02-pacific-codas) by GAL→Area=1 and CHL_N/CHL_S→Area=3 and exact date gives 55 candidates (52/3, together 6,479 codas) before eligibility. Every candidate has one repertoire ID; Hersh et al.'s [Methods](https://doi.org/10.1073/pnas.2201692119) define repertoires by recording day, so this is not an independent group identity match. The S02 CSV matches the original hash; the [dictionary](https://osf.io/download/2jhd4/) defines grpvar as repertoire code. The revised 2022 acoustic data include only annotated codas, not effort or silence.
- Never substitute area/date or single repertoire ID for a shared encounter or identified caller/recipient. We restrict the scored question to coincident site-day summaries, not a confirmed same-group linkage. We cannot confirm that the recordings occurred during the observed social activity, since intraday call timings, unrecorded periods and paired individual tracks are absent. Days/years do not establish independent individuals or encounters.

## Frozen comparison and result

The outcome is the visually measured fraction of daytime spent mainly socializing, not a recipient movement or coda response. The acoustic feature is the chance two distinct typed codas on the same day differ in type (without-replacement diversity). Context-only ridge uses log group size, size-estimation CV, log typed-coda count and clan. Compare inclusion of one positively directed diversity coefficient, trained on other survey years. Day is the unit; aggregate scores weight years equally. Retire this operational distinction unless MSE decreases by at least 5%, all but at most one year improve, and the gain exceeds the shuffled comparison at the frozen threshold.

52 matched Galápagos days; 4 excluded for unassigned/ambiguous clan, leaving 48 across 5 survey years. None excluded by the other fixed requirements after the clan screen. Chile omitted a priori because of only 3 candidate dates.

| Held-out year | Days | Context MSE | + Diversity MSE | Fitted diversity coefficient before sign guard |
| --- | ---: | ---: | ---: | ---: |
| 1985 | 7 | .09476471 | .09476471 | -.00340059 |
| 1987 | 15 | .05709676 | .06725462 | +.03881709 |
| 1995 | 7 | .00604709 | .00673899 | +.00288332 |
| 2013 | 7 | .06906497 | .06906497 | -.01960540 |
| 2014 | 12 | .06580359 | .06580359 | -.04169202 |
| Equal-year mean | 48 | .05855542 | .06072538 | — |

**No support:** MSE worsened 3.7058%; zero of five years improved (three ties due to the sign guard), and 130/199 within-year/clan shuffled-diversity comparisons had gain at least as large as observed (plus-one p=.655; 41/48 dates in movable strata). Positive held-out changes were required, not found. The two folds with positive fitted diversity coefficients both lost predictive accuracy.

A second implementation re-read the workbooks and CSV, counted unordered distinct-type pairs instead of using the primary formula, independently solved ridge normal equations with Python scalar sums and Gaussian pivoting, and repeated the same fixed shuffles. It matched 48 rows, the year metrics (largest difference 5.55e-17), and null recount 130/199. Both implementations are by Codex, not separate human reviewers. The original isolated Python invocation failed because NumPy was not installed in its isolated path; no data scored in that attempt. On the nonisolated run NumPy on the local Mac emitted matmul floating-point warnings; the scalar solver verifies the finite fold losses independently. Neither check supplies new biological samples.

## Reproduction

Python 3.9, NumPy 2.0.2, openpyxl 3.1.5; environment-local packages. Run from repository root with metadata/inputs outside the checkout:

```sh
D=$(mktemp -d)
curl -fLsS 'https://osf.io/download/9hwmj/?version=2' -o "$D/pacific-coda.csv"
curl -fLsS 'https://ndownloader.figshare.com/files/66519251' -o "$D/social.xlsx"
python3 experiments/pacific-day-social-context/score.py "$D/pacific-coda.csv" "$D/social.xlsx"
python3 experiments/pacific-day-social-context/verify.py "$D/pacific-coda.csv" "$D/social.xlsx"
```

[Primary](score.py) · [Output](output.txt) · [Numerical verification](verify.py) · [Verification output](verify-output.txt). Both programs hash pinned inputs. Report only aggregate scores; no source rows, media, coordinates or group records shared.

## Verdict and limits

Do not translate diversity as a message about socializing. This negative result is specific to the candidate date-level join and the frozen diversity statistic, with survey-year, clan, recording effort, group composition and uncertain source-to-follow linkage as major limits. A day-level negative cannot disprove a coda-level social signal. Distinct from the four Norwegian pairs, but S02 itself is a reused recording collection; the behavioral label file is the new link candidate. The original T-1575 gate still has zero eligible independently measured recipient pairs. No discovery changed.

Next: obtain a verified common encounter identifier and timing/coverage metadata for the field observations and recordings before testing any same-group or temporal semantic question. The 95 daily-size-change/feeding matches are not 95 verified groups, and the same days must not be re-used as independent confirmation. No contact with researchers or animals occurred.
