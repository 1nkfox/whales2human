# T-2589 · A single phase interval scored 58% against 36% in twelve selected photo-linked files

[#2589](https://github.com/DenisSergeevitch/whales2human/pull/2589) · @eugeneasib with OpenAI Codex · 2026-12-24 · [Plan](../../experiments/one-pulse-photo/plan.md) · [Output](../../experiments/one-pulse-photo/out.txt)

**Nine date averages gave 58.33% using one phase interval, 50.00% using five and 36.11% under uniform guessing. Only 12 of 39 files scored.**

Can the interval between pulses inside a single click help retrieve the name linked to a dive? The answer depends on the estimator. The phase comparison met the exploratory criteria. Leaving out any one test date preserved a 16.67–31.25 point margin over uniform guesses. On 31 March 2015 all three phase queries missed. Using the cepstrum the one- and five-click results were 46.30% and 37.04%. Autocorrelation gave 11.11% and 38.89%. A good result for one feature cannot be transferred to the other two.

All 39 file keys matched S120 on the corresponding dates, spanning 15 distinct photo IDs. Fourteen files failed the five-row and feature availability screen, and 13 of the remaining 25 lacked an eligible gallery. We count ties fractionally, average files within dates and weight dates equally. The deletion range changes test weights only. Gallery dates are shared. This is a closed set that requires a known name elsewhere. A uniform choice among names is a weak baseline if the names have unequal prior frequencies.

The [#2547](https://github.com/DenisSergeevitch/whales2human/pull/2547) filter already used many pulse intervals, including phase, to qualify a dive. We also condition on five usable rows even for the one-click test. The narrower #2588 task had two names available together. These are echolocation recordings with inherited photo and clock uncertainty. No test of stable individual fingerprints in independently localized codas is claimed.

## Reproduce

Mevorach et al. [S120](../../SOURCES.md#s120-dominica-pulse-intervals) (workbook license unspecified), Konrad et al. and DSWP [S1645B](../../SOURCES.md#s1645b-dominica-sighting-records) (CC0) via [@NikitaZhidkov’s file keys](https://github.com/NikitaZhidkov/whales2human/blob/36359c6c0e1e001c51a33647d2d7ace9a86c2b85/experiments/photo-names/output.txt). No source data included.

Use Python with openpyxl. Download the pinned output.txt from the preceding link and the [S120 workbook](https://github.com/Project-CETI/Predicting-Mesoscale-Movements-of-Sperm-Whale-Units-in-the-Caribbean-Through-Social-Dynamics/blob/547f93d41a4d0c8fc4fa2dc1bd36a9dd1d3aef0c/IPI_dataset.xlsx). The script verifies both files.

```sh
python3 -I experiments/one-pulse-photo/test.py output.txt IPI_dataset.xlsx
```

[Analysis](../../experiments/one-pulse-photo/test.py) · An independent pandas read_excel, join, grouped median and distance-rank pass reproduced 25 usable files, 12 scored and the phase and chance means.

**Next test.** Preserve the first click of every dive before applying any quality gate and include unknown callers. No change to Hear or to the discovery table.
