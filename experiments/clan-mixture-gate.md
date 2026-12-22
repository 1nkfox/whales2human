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
