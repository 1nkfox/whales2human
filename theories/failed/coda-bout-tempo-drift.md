# T-2680 · Within-Bout Coda Tempo Drift and Inter-Coda Gap Coupling on Single Wearers (`S19A`)

- **Verdict:** **`NOT_SUPPORTED`** (`P1_pass = False`, `P2_pass = False`; neither systematic bout-position tempo drift nor `dt <= 30 s` inter-coda gap-to-tempo coupling passed the frozen gates across `48` bouts / `509` codas / `4` dates on cross-tag-deduplicated `S19A` focal wearers)
- **Stage:** Stage 2 (single-wearer within-bout coda tempo dynamics; zero listener claim)
- **Frozen plan:** [experiments/coda-bout-tempo-drift/plan.md](../../experiments/coda-bout-tempo-drift/plan.md) (committed at `7355731d9` before scoring)
- **Code & independent verification:** [score.py](../../experiments/coda-bout-tempo-drift/score.py) (`--self-test` PASS: null `P1 p_perm = 0.1891` / `P2 −0.412%`, planted `P1 p_perm = 0.0050` / `P2 +74.237%` vs future `−0.285%`) · [check.py](../../experiments/coda-bout-tempo-drift/check.py) (pure-Python stdlib Gaussian elimination, 7/7 evaluations verified, max abs diff `9.415e-14 < 1e-9`)

## 1. Motivation & Method

On verified single-wearer focal codas in `S19A` (`S19A.csv`, `Focal in ('1', '1.0')`, SHA-256 `17b37605...`; modal tag dates matched to `S01` `DominicaCodas.csv`, SHA-256 `53dd44fb...`; cross-tag deduplicated within `(date, m)` at `<= 0.002 s`), we segmented continuous same-type bouts (`0 < dt <= 30.0 s`, `L >= 5` codas) and tested:
1. **`P1` (Bout-position tempo drift):** Within-bout OLS `slope(T ~ pos)` from bout start (`pos = 0`) to end (`pos = 1`), where `T = mean(ln ICI)`, aggregated to equal-date mean `b_date` with exact date sign-flip `p_date` and `1,000`-permutation within-bout order-shuffle `p_perm`.
2. **`P2` (Inter-coda gap coupling):** Across interior transitions `t = 1..L-2`, whether preceding inter-coda onset interval `ln(dt_t)` forecasts tempo step `dT_t = T_t - T_{t-1}` beyond mean-reversion `M0 = [T_{t-1}, pos_t]` via Leave-One-Date-Out (LODO) ridge regression (`lambda = 1.0`, fold-internal z-scoring `ddof = 1`), paired with a `500`-shift within-bout circular-shift null (`p_shift`) and a strictly-future inter-coda gap placebo `ln(dt_{t+1})`.

## 2. Results

### `P1`: Within-Bout Tempo Drift (`ln ICI` from Start to End)

| Cohort | Bouts | Codas | Dates | Equal-Date `b_date` | Positive Dates | Exact `p_date` | Order-Shuffle `p_perm` | 95% Date CI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **Primary (`dt <= 30 s`, `L >= 5`)** | 48 | 509 | 4 | **+0.0217** | 2/4 | 0.5000 | 0.2498 | `[−0.0122, +0.0586]` |
| Guard `G1` (excl. `1+1+3`) | 10 | 77 | 3 | −0.0263 | 1/3 | 0.7500 | 0.0460 | `[−0.0870, +0.0454]` |
| Guard `G2` (`dt <= 10 s`, `L >= 5`) | 49 | 414 | 4 | +0.0115 | 2/4 | 0.6250 | 0.5475 | `[−0.0227, +0.0457]` |

### `P2`: Inter-Coda Gap `ln(dt)` Forecasting Next Tempo Step `dT_t` (LODO Ridge `lambda = 1.0`)

| Cohort / Cue | Transitions | Dates | `M0` MSE | `M1` MSE | Equal-Date `rel_gain` | Pooled `rel_gain` | Positive Dates | Mean `beta` | Exact `p_date` | Circular `p_shift` | 95% Date CI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| **Primary: `ln(dt_t)` (`dt <= 30 s`)** | 413 | 4 | 0.002991 | 0.003031 | **+2.398%** | −3.406% | 2/4 | +0.0145 | 0.8750 | 0.3333 | `[−17.683%, +23.643%]` |
| Placebo: future `ln(dt_{t+1})` | 413 | 4 | 0.002991 | 0.003009 | −0.334% | −0.853% | 1/4 | +0.0066 | 0.3750 | 0.2914 | `[−1.750%, +1.240%]` |
| Guard `G1` (excl. `1+1+3`) | 57 | 3 | 0.002693 | 0.003112 | −20.505% | −11.880% | 0/3 | +0.0028 | 0.2500 | 0.6168 | `[−39.124%, −9.312%]` |
| Guard `G2` (`dt <= 10 s`) | 316 | 4 | 0.001631 | 0.001498 | **+10.315%** | +2.926% | **4/4** | +0.0307 | 0.1250 | 0.1038 | `[+1.050%, +27.367%]` |

## 3. Interpretation & What Survives

Neither `P1` nor `P2` is supported on `S19A` focal bouts at `dt <= 30 s`: single whales show no consistent acceleration or deceleration across a coda bout (`+0.0217`, `p_perm = 0.2498`), and `ln(dt_t)` loses on pooled MSE (`−3.406%`, `2/4` dates, `p_shift = 0.3333`) with `0/3` dates improving outside `1+1+3`. One exploratory lead worth preserving is tight-bout (`dt <= 10 s`) `P2`, which improved `4/4` dates (`+10.315%` equal-date / `+2.926%` pooled, `beta = +0.0307`: longer inter-coda gap predicts slightly slower next coda), hitting the `4`-date sign-flip floor (`p_date = 0.1250`, `p_shift = 0.1038`). Testing that tight-bout lead conclusively requires `>= 8` independent single-caller dates.
