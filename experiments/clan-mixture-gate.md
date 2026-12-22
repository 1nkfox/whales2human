# Does the T-203 misfit gate single out S03? · held-out S02 years

Owner: @aklto (agent run, recheck lane) · Branch `recheck-clan-mixture-gate` ·
Checks [T-203 / PR #203](https://github.com/DenisSergeevitch/whales2human/pull/203)
([finding](../discoveries/galapagos-clan-mixture.md)). Sources:
[S02](../SOURCES.md#s02-pacific-codas) Galápagos rows (1978–2014) and
[S03](../SOURCES.md#s03-galapagos-codas) (2023).

## Plan (committed before any held-out score was computed)

**Status: exploratory sensitivity analysis.** Every S02 Galápagos and S03 row
has already been scored by T-201, T-203, T-229 and many later studies. No new
recordings are used. This asks whether a published gate is calibrated, not
whether a new pattern holds.

**Claim under test.** T-203 fits non-negative weights over seven empirical S02
clan length distributions (coda length = clicks, bins 1..30) and calls S03
"insufficient" because the total-variation distance (TV) at the likelihood fit
is 0.141 > 0.10 (direct TV minimum 0.113). Its interval resamples only S03
dates and holds the seven clan distributions fixed.

**Strongest competing explanation.** Ordinary drift between recording years
(different groups present, field crews, annotation habits, sampling of codas)
already moves the length distribution of a Galápagos year away from a mixture
of the other years' clan distributions. If so, TV > 0.10 is what any unseen
Galápagos year gets, and the gate does not show that S03 is special.

**Test.** Treat each S02 Galápagos year as a pseudo-S03:

- Unit: recording year. Qualifying years have at least 687 Galápagos codas
  (S03's size): 1985, 1987, 1989, 1995, 1999, 2013, 2014 (counts read before
  this plan; no TV was computed). 1978, 1991 and 2000 are too small and stay
  only in the reference.
- Reference: clan length distributions rebuilt from the other S02 Galápagos
  years only (labelled rows, the seven T-203 clans). A clan with fewer than 30
  codas left is dropped from that fit and reported.
- Held-out sample: S03 holds about 30 codas per date over 23 dates. Draw 687
  codas from the held-out year, spread as evenly as possible over its dates
  (per-date cap, remainder filled at random), all rows of that year whatever
  their clan label. 200 draws per year, seed 203.
- Score: TV at the EM likelihood fit (primary) and the direct TV minimum by
  linear programming (secondary). Report the median and the fraction of draws
  above 0.10, per year.
- S03: the same code, against all S02 Galápagos years, reproduces 0.141 / 0.113
  first. If it does not reproduce within 0.002, stop and report the difference.

**Pre-declared verdict.**

- *Gate supported*: S03's TV exceeds every held-out year's median TV **and** at
  most 1 of the 7 years has median TV > 0.10.
- *Gate uncalibrated (T-203 qualified)*: at least 3 of 7 years have median
  TV > 0.10, **or** S03's TV is at or below the largest held-out median.
- Anything else: *partly calibrated*, reported as such.

The same verdict is computed for the direct TV minimum as a secondary.

**What it cannot exclude.** Era change between 2014 and 2023 and annotation
differences (S03 is automatic) remain possible causes of S03's misfit even if
the gate is uncalibrated; this check only says whether 0.10 separates S03 from
ordinary year-to-year variation. Years are not independent encounters: the
same social units recur across years. Holding out a year can remove most of a
clan's reference rows, which is harsher than S03's situation if that clan was
recorded mostly in one year; the script prints per-year clan coverage, and a
sensitivity keeps only clans with ≥30 rows in both reference and held-out year.

**Closest open PRs (searched for mixture, total variation, Galápagos, S03,
held-out year).** #201 (T-201, ready): S02 GAL 5,008/10,959 and S03 480/687
codas with ≤5 clicks; marginal summaries only, no mixture fit or gate
calibration. #1192 (T-1192): TV between short and long repertoires across 21
Pacific areas; different question (forecasting long types), no Galápagos gate.
No open PR recalibrates the T-203 gate. No merged LOG row rechecks T-203.

**Code.** Independent of the T-203 scripts (numpy/scipy, own parser, own EM and
LP). `python3 -I experiments/clan_mixture_gate.py --pacific <S02 csv>
--galapagos <S03 csv>`.

## Result

**Verdict under the frozen rule: gate uncalibrated, T-203 qualified.** One
held-out S02 Galápagos year (1999) fits the other years' clans worse than S03
does, and a second (2013) crosses 0.10 in most draws. TV > 0.10 does not by
itself separate S03 from an ordinary unseen Galápagos year. S03 is still the
second-worst fit of eight samples.

*Read with the [post hoc review section](#post-hoc-after-review) below.* The
two years that cross 0.10 are the two whose held-out year holds most of one
clan's rows. S03 and 1999 cannot be told apart within S03's date uncertainty,
and in a gentler post hoc split S03 is above every S02 year. The supported
statement is narrower than the frozen verdict's wording.

Inputs: S02 SHA-256 `96bbf264…a84acf` (10,959 Galápagos rows, 10,653 in the
seven clans; 306 unlabelled rows enter held-out samples only), S03 SHA-256
`7836c5e6…c638d` (687 codas, 23 dates). Both match
[inputs.sha256](inputs.sha256).

**Reproduction.** My code gives S03 TV 0.14071 at the converged EM fit and a
direct TV minimum of 0.11334, with the same weights as T-203 (SH 0.283, PO
0.249, SI 0.212, RI 0.149, PALI 0.091, FP 0.016, REG 0). T-203's main script
prints 0.14076, probably because its EM stops at 1,000 iterations or a 1e-7
step (not verified); its own check gives 0.14071.

**Held-out years, primary (200 date-spread draws of 687 codas, seed 203).**

| Held-out year | rows | dates | median TV at EM fit | draws > 0.10 | median TV minimum | draws > 0.10 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1985 | 1,871 | 22 | 0.06988 | 0.000 | 0.06794 | 0.000 |
| 1987 | 2,711 | 32 | 0.05176 | 0.000 | 0.04760 | 0.000 |
| 1989 | 1,232 | 13 | 0.09539 | 0.325 | 0.08755 | 0.130 |
| 1995 | 762 | 8 | 0.06629 | 0.000 | 0.05650 | 0.000 |
| **1999** | 879 | 11 | **0.14423** | 1.000 | **0.11805** | 1.000 |
| **2013** | 2,112 | 14 | **0.10663** | 0.715 | 0.09895 | 0.475 |
| 2014 | 928 | 17 | 0.08191 | 0.000 | 0.06483 | 0.000 |
| *S03 (2023)* | 687 | 23 | *0.14071* | | *0.11334* | |

- TV at EM fit: 2/7 years have median > 0.10; the largest median (1999, 0.14423)
  is above S03's 0.14071 → *gate uncalibrated*.
- Direct TV minimum: 1/7 years > 0.10, but 1999 (0.11805) is above S03's
  0.11334 → *gate uncalibrated*.
- No clan fell below 30 reference rows in any primary fit.

**Separate recount** (stdlib csv parser, the merged T-203 EM and TV functions,
whole held-out years, no subsampling): 1985 0.04817, 1987 0.04518, 1989
0.07513, 1995 0.07481, **1999 0.14241**, **2013 0.13295**, 2014 0.07408; S03
0.14071. Same verdict: 2/7 above 0.10, 1999 above S03.

**Pre-declared sensitivity (shared clans).** Keeping only clans with ≥30 rows
in both the reference and the held-out year gives 5/7 years above 0.10 (EM) and
4/7 (TV minimum); same verdict. This sensitivity turned out harsher than the
primary, not milder: it drops most clans (1999 keeps SI alone, with 38
reference rows), so it adds little.

**Post hoc check (added after the frozen verdict).** The primary split is
harsh where one year holds most of a clan: 865 of 903 SI rows are from 1999,
1,639 of 1,860 PALI rows from 2013. To see what ordinary date sampling alone
does, I held out a random half of a year's dates (200 splits), leaving the
other half of the same year in the reference, and compared S03 subsampled to
the same size against the full reference:

| Year | sample | median TV (half-year held out) | draws > 0.10 | S03 at same size, median TV |
| --- | ---: | ---: | ---: | ---: |
| 1985 | 687 | 0.07729 | 0.150 | 0.14071 |
| 1987 | 687 | 0.06046 | 0.020 | 0.14071 |
| 1989 | 562 | 0.09949 | 0.485 | 0.14285 |
| 1995 | 382 | 0.08793 | 0.375 | 0.14877 |
| 1999 | 388 | 0.11775 | 0.620 | 0.14528 |
| 2013 | 687 | 0.09889 | 0.485 | 0.14071 |
| 2014 | 430 | 0.08242 | 0.260 | 0.14830 |

Even with the year's own clans in the reference, half-years exceed 0.10 in
2–62% of splits, so 0.10 is not a safe cut on these data. S03's TV (0.140–0.149)
is above every year's median in this post hoc view. That supports a narrower
statement than T-203's: S03 fits the S02 clan mixture worse than a held-out
half of any S02 year does, but not worse than a whole held-out year whose clan
is rarely recorded in other years (1999).

## Post hoc after review

A blind reviewer read the branch after the results commit. Everything in this
section was added afterwards. The output above is unchanged.

**Reference loss in the two crossing years.** The whole-year recount now prints
how many reference rows each clan keeps. In 1999, SI keeps 38 of 903 rows. In
2013, PALI keeps 221 of 1,860. Reference loss is not enough by itself, though:
1987 (PO 465/1,865) and 1989 (FP 260/659) also lose most of a clan and stay at
0.045 and 0.075. S03 is fit against all 10,653 labelled rows. Whether S03's
groups belong to well-sampled clans is unknown because S03 has no clan labels.

**S03 uncertainty.** A date bootstrap of S03 (23 dates resampled with
replacement, 200 draws, seed 205) gives TV at EM fit median 0.14400, 95%
0.08059–0.21746. 50.5% of draws fall below held-out 1999's median and 17.5%
below 2013's. For the TV minimum, the median is 0.11911 (0.05964–0.18359), and
48.5% of draws fall below 1999. The frozen verdict therefore turns on a margin
(0.14423 vs 0.14071) that is a coin flip under S03's date uncertainty, in
either direction.

**Recount extended to the TV minimum.** The whole-year recount now also
computes the direct TV minimum, using T-203's own two-phase simplex instead of
the scipy solver in my scorer. Results: 1985 0.04777, 1987 0.03845, 1989 0.07171,
1995 0.06431, 1999 0.11067, **2013 0.12355**, 2014 0.05914; S03 0.11334. Same
verdict (2/7 above 0.10, and 2013 above S03). On whole years, the year above
S03 for the minimum is 2013, not 1999. The recount imports T-203's EM, TV and
simplex functions, so it is independent of my scorer but not of T-203's code.
It does not recount the date-spread draws, the shared-clan sensitivity or the
post hoc tables.

**Shared-clan sensitivity is degenerate.** It leaves one to five clans per fit
(1999: SI alone, TV 0.282). Its 5/7 and 4/7 are not evidence of drift and
should not be read as support.

**The half-year split is lenient.** It keeps the other half of the same year,
often the same groups, in the reference. S03 never has that advantage. Sample
sizes also differ by year (382–687). This split bounds what pure date sampling
does, so it is not a fair stand-in for S03.

**Draws are not trials.** The 200 draws per year are overlapping subsamples of
the same rows. Their "> 0.10" fractions describe subsampling spread, not
independent outcomes. The 1/7 and 2/7 counts treat years as exchangeable,
although social units recur across years.

## What this means (revised after review)

- **T-203 qualified, not withdrawn.** Under the frozen rule, "TV > 0.10, so the
  clan mix is insufficient" also fires on two held-out S02 years from the same
  population, so a fixed 0.10 cut is not calibrated. Those are the two years
  that hold most of one clan's rows. S03 cannot be distinguished from held-out
  1999 within its own date uncertainty. It is worse than the other five
  held-out years, and worse than every half-year in the post hoc split.
- **Fair statement:** S03 fits the seven S02 clans about as badly as the worst
  held-out S02 year, and worse than typical held-out years. That is weaker
  than T-203's "insufficient" and stronger than "ordinary year-to-year
  variation".
- **Rival not removed.** Year-to-year drift (which groups were recorded, and
  how), annotation method (S03 is automatic) and era change all remain
  possible. This check separates none of them.
- **Units.** Years are not independent encounters; the same social units recur
  across years, and codas within a date are correlated. Seven held-out years
  are a small calibration set; the ranking of S03 (2nd of 8) is descriptive.
- No caller, recipient, hearing or meaning claim. No progress check changes.
