# S03 misfit diagnosis · The clan-mixture misfit lives in the classified vowel repertoire

**Track T-229** · owner @Serouce · [PR #229](https://github.com/DenisSergeevitch/whales2human/pull/229)
Builds on [T-203 / PR #203](https://github.com/DenisSergeevitch/whales2human/pull/203)
(a clan mixture does not explain the full S03 length distribution). Sources:
[S02](../SOURCES.md#s02-pacific-codas) GAL clans and
[S03](../SOURCES.md#s03-galapagos-codas) (automated vowel category `autovbycoda`).

## One sentence

The S03 clan-mixture misfit is concentrated in the **classified vowel repertoire**
(especially the 'a' category), **not** the unclassified '?' codas — refuting the
simple hypothesis that unclassifiable (annotation-artifact) codas drive the misfit.

## Why this matters

#203 left the cause of the misfit open: annotation convention, a distinct repertoire,
or era. A natural hypothesis is that the unclassified '?' codas — which Beguš's
automated vowel labeller could not categorize, and which are longer and faster-opening
— drive the misfit (an annotation artifact). This page tests that directly by fitting
the clan mixture to the classified and unclassified subsets separately.

## What was done

Fit the same EM clan mixture as #203 (seven S02 GAL clan length PMFs) to S03 subsets:
all, classified a/i, unclassified ?, a only, i only. Report TV distance, fitted weights,
vowel summaries, and date-bootstrap TV 95% intervals (resample S03 dates within subset,
refit; 300 draws, seed 229). Caller-association only; no identity; **no recipient claim**.
Reused collections → exploratory reanalysis, not replication.

## Results

### Vowel summaries (S03)

| Vowel | n | Median clicks | Mean | First gap (ms) |
| --- | ---: | ---: | ---: | ---: |
| a | 136 | 4.0 | 4.51 | 134.4 |
| i | 238 | 4.5 | 4.79 | 120.2 |
| ? | 313 | 5 | 5.89 | 96.2 |

The unclassified '?' codas are indeed longer and faster-opening — but that does not
make them the source of the misfit.

### Per-subset clan-mixture fit

| Subset | n | TV | Date-bootstrap 95% CI | Dominant clans |
| --- | ---: | ---: | ---: | --- |
| all | 687 | 0.1408 | [0.078, 0.214] | SH .28, PO .25, SI .21 |
| **a/i (classified)** | 374 | **0.1790** | [0.111, 0.256] | SH .55, SI .26 |
| **? (unclassified)** | 313 | **0.1103** | [0.059, 0.203] | PO .53, RI .27 |
| a | 136 | 0.2436 | [0.128, 0.356] | RI .33, SH .33, FP .22 |
| i | 238 | 0.1479 | [0.098, 0.241] | SH .81 |

### Frozen verdict: repertoire-driven (classified worse)

TV(a/i) = 0.179 > TV(?) = 0.110. The classified subset fits **worse** than the
unclassified — the **opposite** of the annotation hypothesis. The misfit is worst in
the 'a' vowel category (TV 0.244); 'i' fits better (0.148, dominated by SH). The
simple "unclassifiable codas drive the misfit" hypothesis is refuted in direction.

## Honest limits

- **The bootstrap CIs overlap** (a/i [0.111, 0.256] vs ? [0.059, 0.203]): the
  difference is suggestive, not decisive. The 'a' subset (n=136) is small and its TV
  estimate noisy.
- **The cause is not resolved.** Localizing the misfit to the classified repertoire
  does not distinguish a distinct Galápagos repertoire/clan from era change or from
  vowel-labelling convention. S03 has no clan label.
- **No meaning claim.** Caller-association structure only; no recipient, word or
  translation.

## What this changes, and what it does not

- **Refines #203.** The misfit is not primarily an unclassified-coda annotation
  artifact; it lives in the classified vowel repertoire (especially 'a'). This narrows
  the explanation space but does not close it.
- **Does not overturn #203.** The full-distribution misfit (TV 0.141) stands; this
  localizes it.
- **Next decisive evidence:** clan-labelled S03, or independent annotation of the same
  recordings, to separate repertoire from annotation/era.

## Reproduce

Inputs outside the checkout; standard library only; SHA-256 checked. See
[experiments/README.md](../experiments/README.md#s03-misfit-diagnosis).

```sh
python3 -I experiments/s03_misfit_diagnosis.py --pacific "$D/S02/pacific_coda_data.csv" \
    --galapagos "$D/S03/codasp.galapagos.20260423.csv" \
    --csv experiments/s03-misfit-diagnosis.csv --boot 300 --seed 229
python3 -I experiments/s03_misfit_diagnosis_check.py --pacific "$D/S02/pacific_coda_data.csv" \
    --galapagos "$D/S03/codasp.galapagos.20260423.csv"
```

The first prints the vowel summaries, per-subset TV with bootstrap CIs, and
`DESCRIPTIVE verdict: repertoire-driven (classified worse...)`. The second (separate
EM, non-degenerate start) prints `OK: independent recount agrees on every decisive
count.`
