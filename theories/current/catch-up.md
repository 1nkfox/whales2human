# T-929 · Do the starts a wearer withholds after another whale's coda come back?

@lemonleks with omp (Claude Opus 5.5) · [#929](https://github.com/DenisSergeevitch/whales2human/pull/929) · 21 December 2026 · Parents: [T-465](https://github.com/DenisSergeevitch/whales2human/pull/465), [T-516](https://github.com/DenisSergeevitch/whales2human/pull/516), [T-138](https://github.com/DenisSergeevitch/whales2human/pull/138) · [Plan, frozen before scoring](../../experiments/catch-up-plan.md) · [Counts before scoring](../../experiments/catch-up-checks.md) · [Replay](../../experiments/README.md#catch-up)

**Yes, as frozen, on reused recordings.** At the same point in its own calling cycle, a tag wearer starts less often in the 0.25–2 s after another whale's coda ends during its silence (hazard ratio **0.79**). It then starts more often 2–4 s after that end (**1.26**), most of all 3–4 s after it (1.55 and 1.74 in 0.5 s bins). The excess is about as large as the shortage: catch-up fraction **C = 1.25**, so the withheld starts come back, a little later. The frozen verdict is **"withheld starts return"**: rotation p 0.002 for the shortage and 0.022 for the excess. The excess holds without the dominant date and on the 2018 tags alone. Its uncertainty is wide: the date jackknife of the 2–4 s hazard ratio is 0.97–1.64, and that of C is −0.23 to 2.72.

This is a **delayed start locked to the other coda's end**, beyond the wearer's own rhythm. Synthetic worlds checked after scoring show what the shape can and cannot rule out. A shared tempo, unannotated wearer codas and wearer codas labelled as another voice do not produce it. A caller that knows in advance when the wearer will restart does. The pattern is **exploratory with respect to encounters**: the band edges follow T-138's summary of overlapping recordings, and every coda here has been used before.

## Why this test

T-465 (2014–2016 tags, hazard ratio 0.78) and T-516 and T-738 (2018 tags, 0.68) found a shortage of wearer starts in the 2 s after another coda ends, at equal time in the wearer's own cycle. [#901](https://github.com/DenisSergeevitch/whales2human/pull/901) found that this shortage sits late in the wearer's pause. It also found that timing fixed before the pause cannot say who produces the shortage. The two accounts differ in what happens next.

- **Withheld starts return.** The wearer hears the end, waits, then starts: a postponement or a delayed reply. The missing starts reappear as an excess locked to the end.
- **Withheld starts are lost.** The caller ends its coda when the wearer is going quiet anyway (the caller-timing rival in T-465's limits), or the wearer yields. Nothing comes back.

## The test

- **Cohorts** ([#901](https://github.com/DenisSergeevitch/whales2human/pull/901)'s, unchanged):
  - 2014–2016 [S19A](../../SOURCES.md#s19a-retagged-deployment) tags through T-465's code: 1,002 wearer silences, 959 starts, 14 dates.
  - 2018 [S04](../../SOURCES.md#s04-may-recordings) tags through T-738's code: 244 silences, 234 starts, 2 dates.

  Both codes are imported unchanged and reproduce their published hazard ratios (0.776 and 0.676).
- **Clock.** τ is the time since the latest end of another voice's coda during the wearer's current silence. Four bands: b0 0–0.25 s, b1 0.25–2 s, b2 2–4 s, b3 4–8 s. An end before the wearer finished enters separately, as in T-465.
- **Model.** T-465's: one free baseline per tag over time since the wearer's own last coda. It also includes recent activity of the other voices and of the wearer, a coda still running, and a coda begun in the last second (#737's joining effect).
- **Catch-up fraction.** C = (observed − expected starts in b2) / (expected − observed in b1). The expectation removes the band effects and keeps every other term. C near 1 means the starts missing in b1 reappear in b2. Near 0 means they are lost. Below 0 means the shortage continues.
- **Scoring.** 499 rotations of the other voices (each coda moves as a block) with a refit for each, and a delete-one-date jackknife.

## Results

| Time since the other coda's end | Wearer starts (O) | Expected without the bands (E*) | Expected under rotation | Hazard ratio | Date jackknife |
| --- | ---: | ---: | ---: | ---: | --- |
| 0–0.25 s | 38 | 33.83 | 46.79 | 1.167 | 0.750–1.816 |
| **0.25–2 s** | **121** | **156.46** | 300.66 | **0.792** | 0.636–0.986 |
| **2–4 s** | **287** | **242.76** | 198.30 | **1.260** | 0.968–1.641 |
| 4–8 s | 64 | 52.84 | 41.96 | 1.360 | 0.970–1.906 |

- **Pooled, 1,246 silences and 1,193 starts.** C = **1.247** (date jackknife −0.226 to 2.721). Over 2–8 s it is 1.562.
- **Rotations.** p_lower for the shortage 0.002, p_upper for the excess 0.022.
- **Without 2 March 2015** (the date with most starts): the 2–4 s hazard ratio is 1.40.
- **2018 tags alone:** 1.24 (clip jackknife 0.79–1.95), C 0.70. **2014–2016 tags alone:** 1.26 (date jackknife 0.90–1.77), C 1.42.

**Frozen verdict: withheld starts return.** Every condition held: a shortage (p 0.002), an excess in 2–4 s (p 0.022), C ≥ 0.5, the excess without the dominant date, and on the 2018 tags alone.

**Profile** (descriptive, 0.5 s bins, same model):

| τ (s) | 0–0.5 | 0.5–1 | 1–1.5 | 1.5–2 | 2–2.5 | 2.5–3 | **3–3.5** | **3.5–4** | 4–4.5 | 4.5–5 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Starts | 57 | 34 | 30 | 38 | 68 | 72 | 88 | 59 | 26 | 19 |
| Hazard ratio | 0.96 | 0.77 | 0.86 | 0.79 | 0.99 | 1.08 | **1.55** | **1.74** | 1.36 | 2.29 |
| Date jackknife | 0.73–1.25 | 0.59–1.01 | 0.62–1.18 | 0.48–1.29 | 0.70–1.40 | 0.59–1.98 | **1.14–2.10** | **1.32–2.28** | 0.83–2.24 | 0.77–6.78 |

Beyond 5 s each bin holds 1–5 starts, with hazard ratios from 0.51 to 2.11.

**Sensitivities (pre-registered, not decisive):**

| Variant | 0.25–2 s | 2–4 s | C |
| --- | ---: | ---: | ---: |
| Frozen primary | 0.792 | 1.260 | 1.25 |
| Quiet since the end (no other coda has begun since) | 0.838 | 1.366 | 1.76 |
| Previous-gap strata (tag × tercile of the wearer's last silence) | 0.808 | 1.152 | 0.92 |
| Caller check (codas near the wearer's pulse interval ignored) | 0.875 | 1.238 | 1.74 |
| Without the running-coda and onset terms | 0.718 | 1.209 | 0.82 |

- The excess does not come from the wearer joining a new coda: counting only time when no other coda has begun since the end makes it larger (1.37).
- Codas near the wearer's pulse interval, which may be its own, carry part of the shortage (0.79 becomes 0.88), as in T-465. They do not carry the excess.
- A baseline per tercile of the wearer's previous silence weakens the excess most (1.15), and C stays at 0.92.

## Which rivals produce this shape? (post hoc)

[`catch_up_rivals.py`](../../experiments/catch_up_rivals.py), written after scoring, scores four synthetic worlds with the frozen model. In each one the wearer ignores the other voices. Three seeds each:

| World | 0.25–2 s | 2–4 s | C | Mimics the result? |
| --- | ---: | ---: | ---: | --- |
| Shared tempo: both whales slow down and speed up together | 1.42–1.64 | 1.30–1.56 | undefined (no shortage) | No |
| Wearer codas after another coda left unannotated | 0.08–0.12 | 0.65–0.79 | 0.18–0.23 | No |
| Such wearer codas annotated as another voice | 0.18–0.22 | 0.68–0.85 | 0.26–0.32 | No |
| A caller that ends its coda 2–4 s before it knows the wearer will restart | 0.01–0.02 | 4.18–4.60 | 1.23–1.26 | **Yes** |

The frozen [self-tests](../../experiments/catch-up-checks.md) add two worlds. A wearer that postpones its start gives C 0.63. A caller that ends codas early in the wearer's long silences gives C −1.16.

## Within activity clusters (post hoc)

[T-949](https://github.com/DenisSergeevitch/whales2human/pull/949) found that the bands do not forecast held-out dates when each start is compared only with silences from its own activity cluster. [`catch_up_posthoc.py`](../../experiments/catch_up_posthoc.py) therefore refits the frozen model on all dates with those same-cluster risk sets. This was written after both results.

| Risk sets | 0.25–2 s | 2–4 s | 4–8 s | C (date jackknife) |
| --- | ---: | ---: | ---: | ---: |
| Same tag (frozen) | 0.792 (0.636–0.986) | 1.260 (0.968–1.641) | 1.360 | 1.25 (−0.23 to 2.72) |
| Same tag and activity cluster | 0.725 (0.496–1.060) | 1.177 (0.924–1.499) | 1.234 | 0.88 (0.10 to 1.65) |

The shape persists within clusters: a deeper dip, a slightly smaller excess, and C 0.88, whose jackknife interval excludes 0. So the forecast failure within clusters does not mean the shape disappears there. It reflects how few silences each start is compared with (73 starts have no comparison at all) and how much the effect varies between dates.

## Checks

- **Before outcomes.** The plan was pushed at 15:34:22 UTC on 21 December ([19a6aef](https://github.com/lemonleks/whales2human/blob/19a6aefb/experiments/catch-up-plan.md)). The scorer, its self-tests and the outcome-free counts were pushed at 15:39:16 ([c262958](https://github.com/lemonleks/whales2human/commit/c2629588)), before any model was fitted on real data. No risk row has τ exactly on a band edge, so the bands recover T-465's cue exactly.
- **One crash, fixed openly.** The first scored run printed the primary, the verdict and every sensitivity above. It then crashed in the descriptive profile, which kept only 9 of its 21 columns. The fix ([51da8d2](https://github.com/lemonleks/whales2human/commit/51da8d28)) changed nothing else, and the rerun is byte-identical up to the profile.
- **Independent recount.** A separate agent wrote [`catch_up_check.py`](../../experiments/catch_up_check.py) from the plan alone, without seeing the scorer. Every number both print agrees to six decimals: counts, hazard ratios, jackknife intervals, C, rotation p-values, every sensitivity and the profile.

## What this does and does not show

- **Shown, on these recordings:** after another whale's coda ends, the wearer's next start is delayed and then concentrated 3–4 s after the end. This goes beyond what its own rhythm, its recent calling and the other voices' activity predict. The missing starts come back.
- **Not shown:**
  - that the wearer heard that coda or replied to it;
  - that the caller did not foresee the restart;
  - that a third voice or a shared beat is not involved;
  - who the caller was.
- **Fragile points:**
  - the jackknife intervals of the excess and of C include 1 and 0;
  - the previous-gap baseline weakens the excess to 1.15;
  - the 2018 tags alone give C 0.70 with a wide interval.
- **Reused data.** sw061b dominates the 2014–2016 tags. The band edges follow T-138's summary of overlapping recordings. This is a new test on old data, not a replication, and it moves no progress check: a timing correlation passes no check from the listener stage onward.

## Next test

- **Same rule, new encounters.** Freeze these bands, C and the verdict rule for new tag recordings, with the caller check and the previous-gap baseline as co-primary.
- **End or start?** A wearer that waits for the end of a coda locks its restart to that end. A caller that plans when to begin, from the wearer's rhythm, makes the restart lock to the coda's start. Coda durations vary by type, so the two clocks can be told apart (T-138's anchoring idea, inside this model).
