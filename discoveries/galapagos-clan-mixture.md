# Galápagos clan-mixture test · Clan composition does not fully explain S03

**Track T-203** · owner @Serouce · [PR #203](https://github.com/DenisSergeevitch/whales2human/pull/203)
Builds on and **qualifies** [T-201 / PR #201](https://github.com/DenisSergeevitch/whales2human/pull/201)
(Galápagos cross-era envelope check). Sources: [S02](../SOURCES.md#s02-pacific-codas)
GAL clans (1978–2014) and [S03](../SOURCES.md#s03-galapagos-codas) (2023).

## One sentence

Although S03's summary statistics lie within the S02 clan *envelope* (#201), its
**full coda-length distribution is not well explained by any non-negative mixture of
the seven S02 clan distributions** (best-fit total-variation distance 0.141,
chi-square 67.7): clan composition alone is insufficient, pointing to annotation
convention, a distinct repertoire, or era change beyond clan mix.

## Why this matters

#201 checked that S03's median length, ≥9 fraction and opening pace each fall within
the seven-clan range. That is necessary but weak — a point can lie in a range without
the whole distribution being a plausible mixture. This page fits the full
distribution and tests goodness-of-fit.

## What was done

Build empirical PMFs over nClicks bins 1..30 for each S02 clan and for S03 (length =
positive-ICI count + 1, trailing zeros stripped). Fit maximum-likelihood non-negative
clan weights via **EM** for a multinomial mixture (stdlib only). Measure total
variation TV = ½Σ\|P_mix − P_S03\| and Pearson chi-square (bins with expected ≥1, tail
pooled). Parametric bootstrap (simulate from the fitted mixture, refit) gives a
goodness-of-fit p; a date bootstrap gives TV uncertainty. **30 random restarts**
confirm the global optimum. Caller-association only; no identity; **no recipient,
hearing or meaning claimed**. Reanalysis, not replication.

## Results

### Best-fit clan mixture

| Clan | Weight |
| --- | ---: |
| SH | 0.284 |
| PO | 0.249 |
| SI | 0.209 |
| RI | 0.149 |
| PALI | 0.090 |
| FP | 0.018 |
| REG | 0.000 |

**TV = 0.14076**, chi-square = 67.73 (15 bins). Best single clan (SH) TV = 0.210;
pooled S02 GAL TV = 0.246. The mixture improves on any single clan but remains a poor
fit. 30 random restarts confirm the global optimum; the independent implementation
(separate EM, non-degenerate start) agrees to ~1e-4 (TV 0.14071, chi-square 67.68).

### Frozen verdict: clan mix insufficient

The frozen gate calls TV > 0.10 (or parametric p < 0.01) **insufficient**. TV 0.141
exceeds 0.10; the parametric-bootstrap chi-square p = **0.0033** (300 draws); the
date-bootstrap TV 95% interval is **[0.083, 0.217]** (300 refits), well above the 0.05
sufficiency threshold. **Clan composition alone does not explain S03's length
distribution.**

### Where the misfit lives

S03 has a flat 4–5-click peak (0.259 each) with 3 = 0.178; the S02 clans have sharper
single peaks (SH/SI at 3, PALI/RI at 4, REG/PO at 5, FP at 6). No mixture of these
reproduces S03's flat 4–5 peak and thin 3-click shoulder simultaneously.

## What this changes, and what it does not

- **Qualifies #201.** The envelope check passed, but the full-distribution mixture
  test fails. "Within the clan envelope" is not the same as "explained by clan mix".
  #201's structural observation (stable short-coda signature, similar W01 ceiling
  pool) stands; its "consistent with clan mix" interpretation is weakened.
- **Does not identify the cause.** The misfit is consistent with (a) Beguš automated
  annotation splitting/merging codas differently from Hersh ([T03](../theories/current/endings.md)),
  (b) a Galápagos repertoire/clan not represented among the seven S02 clans, or
  (c) genuine era change. A descriptive mixture test cannot separate these.
- **No meaning claim.** Caller-association structure only; no recipient, word or
  translation. S03 is one collection of 687 codas.

## Strongest remaining rivals

Annotation convention is the leading rival: S03 is automatically annotated and its
length distribution could reflect boundary rules rather than repertoire. Clan
labelling of S03 would resolve the clan-mix question directly. The chi-square is
sensitive to bin pooling and the large S02 sample sizes; TV is the primary, scale-free
measure.

## Reproduce

Inputs outside the checkout; standard library only; SHA-256 checked. See
[experiments/README.md](../experiments/README.md#galapagos-clan-mixture).

```sh
python3 -I experiments/galapagos_clan_mixture.py --pacific "$D/S02/pacific_coda_data.csv" \
    --galapagos "$D/S03/codasp.galapagos.20260423.csv" \
    --csv experiments/galapagos-clan-mixture.csv --pboot 300 --dboot 300 --seed 202
python3 -I experiments/galapagos_clan_mixture_check.py --pacific "$D/S02/pacific_coda_data.csv" \
    --galapagos "$D/S03/codasp.galapagos.20260423.csv"
```

The first prints the weights, `TV distance = 0.14076`, chi-square ≈ 67.73,
parametric-bootstrap p = 0.0033, date-bootstrap TV 95% CI [0.083, 0.217] and
`PRIMARY verdict: clan mix insufficient`. The second (separate EM, non-degenerate
start) prints TV 0.14071 (agrees to ~1e-4) and asserts the clan sizes.
