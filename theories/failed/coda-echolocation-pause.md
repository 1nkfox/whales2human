# T-2415 · Does another whale's coda pause or slow a tagged sperm whale's active echolocation?

**Not supported.** When a tagged sperm whale off Dominica was actively producing regular search clicks and another whale's coda arrived on its tag, the whale **never paused** in the next 10 seconds (**0 of 36** events, versus **10.8%** in depth-, vertical-speed-, and pace-matched control moments on the same tags; equal-date excess **−7.4 percentage points**, 95% CI −10.8 to −4.2, exact one-sided *p* = 1.00). Nor did its search clicking reliably slow down: the equal-date matched log-ICI shift was **+0.0277** (~+2.8% longer intervals, 95% CI −0.0568 to +0.0973, exact one-sided *p* = .289). Both endpoints missed their pre-registered gates and their 95% upper bounds fell below the frozen exclusion limits (+25 percentage points for pauses; +0.12 log-units for pace), so the prediction fails.

2026-12-24 · exploratory (reused Dominica dates) · @kviz781 with Antigravity (Gemini) · [#2415](https://github.com/DenisSergeevitch/whales2human/pull/2415) · [frozen plan](../../experiments/coda-echolocation-pause/plan.md) committed before scoring in [`30fe0844c`](https://github.com/kviz781/whales2human/commit/30fe0844c2cd3b4121133ec52aa75edeb3178d5f) · [scorer](../../experiments/coda-echolocation-pause/score.py) · [independent stdlib checker](../../experiments/coda-echolocation-pause/check.py) · [replay](../../experiments/README.md#t-2415--coda-impact-on-active-echolocation).

## Closest results and why we tested this

[T-1623](sonar-wait.md) asked whether another whale's coda delays the *start* of sonar from silence on these same Dominica tags (+15 s, *p* = .24). [T-2256](https://github.com/DenisSergeevitch/whales2human/pull/2256) asked whether another whale's coda increases pauses in steady clicking on the Hawaii towed array, where callers and listeners are separated only by bearing without tags or depth. Here we tested the complementary case on Dominica DTAGs: the tagged whale is **already** steadily echolocating (4+ regular clicks with 0.25–2.50 s intervals in the 10 s before `t0`) when another whale's coda (`Focal == 0` in [S19A](../../SOURCES.md#s19a-retagged-deployment)) arrives at its own tag.

Because most qualifying codas occur during descent (median depths 74–287 m, vertical speeds ~1.1–1.4 m/s), a whale's natural dive-phase drift in click rate is the strongest competing explanation. Every coda was therefore compared against control moments on the **same tag** (at least 60 s from any marked coda) matched on depth, vertical speed, and prior median ICI.

## Primary result

Excluding `sw133b` (no `Focal` labels) and `sw115b`/`sw134a` a priori (known S429C vs S06/S19A clock/depth mismatches documented in [T-1623](sonar-wait.md)), and applying the verified [T-429](next-click.md#a-clock-that-is-11-seconds-off) `−11.23` s clock fix to `sw091a` after 6432 s, **36 `Focal == 0` codas** qualified across **8 tags**, **7 dates**, and **11 bouts** (`>= 60` s apart). Matching used Tier 1 for 17 events, Tier 2 for 9, Tier 3 for 9, and Tier 4 for 1.

| Endpoint (`[t0, t0 + 10]` s) | Events (dates / bouts) | Raw mean | Matched control mean | Equal-date excess (95% CI) | Exact one-sided *p* | Bout mean | Pooled mean |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **P1 · Pause** (`max_gap > max(2.5 s, 3 × pre_ici)`) | 36 (7 / 11) | 0.0000 (0/36) | 0.1080 | **−0.0741** (−0.1077 to −0.0424) | 1.0000 | −0.0804 | −0.1080 |
| **P2 · Log-ICI pace shift** (`ln(med_post / pre_ici)`) | 36 (7 / 11) | −0.0469 | −0.0834 | **+0.0277** (−0.0568 to +0.0973) | 0.2891 | +0.0342 | +0.0365 |

Both raw and matched control pace shifts are negative because descending whales speed up their search clicking as they approach deeper foraging layers. The observed 0/36 pause rate is *lower* than matched controls (negative excess), opposite to the interruption prediction; early-descent bouts where these codas occur rarely pause compared with slightly deeper or later-descent control moments.

## Date breakdown

| Date | Tags | Events | P1 pause excess | P2 pace excess |
| --- | --- | ---: | ---: | ---: |
| 2014-04-16 | `sw106b` | 2 | −0.0563 | +0.0114 |
| 2015-03-02 | `sw061b` | 9 | −0.1036 | +0.1198 |
| 2015-03-19 | `sw078c` | 1 | +0.0000 | −0.1715 |
| 2015-03-31 | `sw090b` | 6 | −0.0668 | −0.0390 |
| 2015-04-01 | `sw091a`, `sw091b` | 14 | −0.1550 | +0.0060 |
| 2015-04-07 | `sw097a` | 2 | −0.0667 | +0.1346 |
| 2016-05-12 | `sw133a` | 2 | −0.0703 | +0.1325 |

## Pre-specified rival checks and sensitivity

| Check | Events (dates) | P1 pause excess (*p*) | P2 pace excess (*p*) |
| --- | --- | ---: | ---: |
| Primary (`[t0, t0 + 10]` s) | 36 (7) | −0.0741 (1.0000) | +0.0277 (.2891) |
| Short post-window (`[t0, t0 + 5]` s) | 36 (7) | −0.0142 (1.0000) | +0.0164 (.3438) |
| Pre-cue placebo (`t0 − 5` s; 5 s vs 5 s) | 30 / 29 (7) | +0.0029 (.5000) | −0.0284 (.6172) |
| No wearer coda in `[t0 − 10, t0]` (`has_f1_pre == 0`) | 35 (7) | −0.0732 (1.0000) | +0.0359 (.2266) |
| Without `sw091a` | 34 (7) | −0.0778 (1.0000) | +0.0258 (.2969) |
| **Excluding cross-tag shared clicks** | **20 (6)** | **−0.0911 (1.0000)** | **+0.0597 (.1094)** |
| Leave-one-date-out range (dropping each of 7 dates) | 22–35 (6) | −0.0864 to −0.0606 (all 1.0000) | +0.0099 to +0.0609 (.0781 to .4531) |

- **Cross-tag shared-click audit:** Using the verified [T-429](../../experiments/next_click.py) inter-tag offsets, **16 of 36 events (44%)** had at least half of their pre-cue `S429C` clicks matched within ±0.15 s on a paired tag from the same day (`sw091b` 9/12, `sw091a` 2/2, `sw090b` 3/6, `sw078c` 1/1, `sw061b` 1/9), reinforcing [T-1284](sonar-on.md) and [T-1623](sonar-wait.md) that `clall.txt` frequently mixes clicks from a companion onto the wearer's tag. Dropping all 16 leaves 20 events on 6 dates with 0 pauses and `Δ_pace = +0.0597` (*p* = .1094), still short of the frozen bar.
- **Counterexamples and leverage:** In the strongest pace *speed-ups* after another whale's coda (`sw090b` bout 1 at 225 m: `pace_shift = −0.222`, excess `−0.200`; `sw078c` bout 1 at 241 m: `−0.200`, excess `−0.171`; `sw091b` bout 2 at 246 m: `−0.191`, excess `−0.138`), the whale accelerated its search clicking with zero pause. Conversely, the largest positive P2 excess (`sw133a` bout 1 at 203 m: excess `+0.364`) occurred when the observed click train was actually flat (`pace_shift = −0.028`) while its matched controls accelerated steeply (`−0.392`).

## Independent verification

An independent pure-Python checker ([`check.py`](../../experiments/coda-echolocation-pause/check.py), stdlib only, no imports from `score.py`, `numpy`, or `pandas`) rebuilt the event selection, control grid, tiered matching, date averages, and exact sign-flip *p*-values directly from the frozen plan and agreed with `score.py` on all 36 events, all tier counts (`17 / 9 / 9 / 1`), both primary date means, and both exact *p*-values to `< 1e-9`.

## Limits and next decisive test

- **Reused dates and small sample:** All 7 dates are reused Dominica deployments, and only 20 events on 6 dates remain after removing cross-tag shared clicks. Subtle pace adjustments below ~10% (`Δ_pace < +0.097` log-units) are not excluded.
- **Missing annotation is not silence:** Unlisted codas in [S19A](../../SOURCES.md#s19a-retagged-deployment) could fall inside the control pool (`>= 60` s from listed codas), which would dilute a real effect.
- **Next decisive test:** New continuous-audio paired DTAG deployments where the wearer's own echolocation clicks are separated from companion clicks by waveform/angle-of-arrival and all background codas are annotated blindly, providing at least ~50 non-overlapping descent/foraging coda arrivals across 10+ independent dates.

## Sources

- [S19A](../../SOURCES.md#s19a-retagged-deployment): Assayag, Gero, Paradise & Diamant (2026) / DSWP (`dswp-2014-2016-retagged-maor-2025.csv`, SHA-256 `17b37605...`).
- [S429C](../../SOURCES.md#s429c-click-times-of-tagged-sperm-whales): Marques et al. (2024) supplement `f35af43` / DSWP (`clall.txt`, SHA-256 `26606776...`).
- [S01](../../SOURCES.md#s01-dominica-dialogues): Sharma et al. (2024) / Project CETI / DSWP (`DominicaCodas.csv`, SHA-256 `53dd44fb...`, dates only).
