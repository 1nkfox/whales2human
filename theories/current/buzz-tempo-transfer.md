# T-1400 · Cross-ocean buzz-tempo transfer failed; real-time online causal forecast held on Dominica

22 December 2026 · `@Against61` · [#1400](https://github.com/DenisSergeevitch/whales2human/pull/1400) · Parent: [T-590 Tempo and the next pause](tempo-pause.md) (`#590`, `@weals-theater`) · [Frozen plan](../../experiments/buzz-tempo-transfer-plan.md) ([commit `793b34dd2`](https://github.com/Against61/whales2human/commit/793b34dd2)) · [Independent verification & checks](../../experiments/buzz-tempo-transfer-checks.md) · [Replay](../../experiments/README.md#cross-ocean-buzz-tempo-transfer-and-online-causal-detector)

**Frozen verdicts:**
1. **Primary Test 1 — Cross-ocean transfer (Dominica DSWP → Norway `S101B`, 28 male tags, 3,144 buzzes): `Fails transfer`.** Equal-tag MSE on $\ln(1 + \text{pause})$ changed from `1.710888` to `1.711176` (`gain = -0.000288`, `-0.02%`, 95% tag-bootstrap CI `[-0.48%, +0.54%]` strictly below the `1.0%` floor; `12/28` tags improved; within-dive cyclic rotation `p = 0.9795`). Fitting inside Norway alone gives an apparent `+3.97%` equal-tag gain, but all three rivals defeat it: within-dive rotation fails (`p = 0.9465`), the time-reversed placebo predicting the preceding pause beats the forward gain (`+0.0772` vs `+0.0699`), and adding Norway 3D movement plus prior pause collapses the gain to `+0.44%` (`p = 0.9735`).
2. **Primary Test 2 — Strictly real-time online causal detector ($\tau = 0.50\text{ s}$, Dominica DSWP LOO-individual CV, 20 whales, 3,140 online triggers): `Online forecast holds`.** Replacing retrospectively annotated buzz endings with a zero-lookahead finite-state detector (`g_buzz = 0.25 s`, `K_min = 10`, `tau = 0.50 s`, scoring all 45 premature internal-gap closures honestly) reduced equal-individual MSE on remaining silence to the next regular click ($P_{\text{rem,reg}}$) from `0.344203` to `0.322181` (**`+0.022022`, `+6.40%`**; 95% individual-bootstrap CI `[+0.011569, +0.032900]`, `[+3.83%, +9.41%]`; `16/20` whales improved; leave-one-individual-out `[+0.019294, +0.024156]`; within-dive cyclic rotation `p = 0.0005`; forward-minus-backward placebo `Delta = +0.022617`, 95% CI `[+0.011919, +0.035148]`, or `+0.016767`, 95% CI `[+0.009440, +0.024103]` across all 2,897 consecutive online triggers).
3. **Secondary ocean check — Azores (`S744A / S-AZORES-ECHO`, 1 whale, 27 dives):** Failed both retrospective zero-shot transfer (`-11.03%`, `105` buzzes across `24` dives, rotation `p = 0.8830`; within-Azores LOO `-4.00%`, slope `+0.019`, unchanged after prey-echo controls) and 100% blind unannotated online transfer on `CLclean` (`-192.48%` at `g_buzz = 0.25 s`, `154` triggers across `22` dives; `-11.25%` post-hoc at `g_buzz = 0.10 s`). Because all 27 dives belong to one animal, Azores is reported as a single-whale check rather than a population test.

**Scope and progress bar:** Feeding buzzes are biosonar prey pursuits and the outcome is the **same whale's** next echolocation click, not a social coda or a listener response. Consistent with [T-590](tempo-pause.md) and [T-1176](../failed/last-buzz.md), **no published discovery changes and no translation progress-bar check moves.**

---

## 1. Question, provenance, and exact reproduction guard

[T-590](tempo-pause.md) showed on Dominica tags ([S590Z](../../SOURCES.md#s590z-dominica-feeding-buzzes), Zaffina et al. 2026) that adding a buzz's log median click rate to duration, depth, pre-buzz vertical velocity and buzz order reduced out-of-sample equal-tag MSE on $\ln(1 + \text{pause})$ from `0.330244` to `0.319247` (`+3.33%`, `9/10` CETI 2024 tags, rotation `p = 0.0016`). Two open questions remained:

1. Does this fixed Dominica model transfer zero-shot to **independent populations and oceans** — high-latitude foraging males off **Norway** ([S101B](../../SOURCES.md#s101b-buzz-tables), Isojunno & Miller 2018, 28 tags; boundary-audited with [S299R](../../SOURCES.md#s299r-regular-search-trains), Isojunno et al. 2021, 15 tags) and an Eastern North Atlantic deployment off the **Azores** ([S744A](../../SOURCES.md#s744a-azores-click-trains) / [S-AZORES-ECHO](../../SOURCES.md#s-azores-echo-foraging-clicks-and-potential-prey-traces), Tønnesen et al. 2020, 1 whale, 27 dives)?
2. Does the Dominica forecast survive replacing retrospectively annotated buzz endpoints with a **strictly online causal detector** that fires after $\tau = 0.50\text{ s}$ of silence with zero lookahead?

The full protocol, cohort definitions, harmonized covariates, online state machine, and decision gates were frozen in [buzz-tempo-transfer-plan.md](../../experiments/buzz-tempo-transfer-plan.md) (`793b34dd2`) and the primary scorer plus five synthetic self-tests were committed (`e7a7d0b5c`) **before downloading any external file**. One post-freeze wiring fix (`train_target_key="pause"` in `evaluate_transfer` for Sensitivity S2 and Azores 3f) is documented in [buzz-tempo-transfer-checks.md](../../experiments/buzz-tempo-transfer-checks.md); no primary test, hypothesis, feature, or threshold changed. All 8 external files matched their pinned SHA-256 digests in [buzz-tempo-transfer.sha256](../../experiments/buzz-tempo-transfer.sha256).

**T-590 reproduction guard (`DSWP → CETI 2024`):** Using the unchanged weighted ridge regression ($\lambda = 0.01$, free intercept, equal group weights), `3,649` DSWP training events (`20` individuals) scored on `227` CETI 2024 events (`10` tags) reproduced T-590 to six decimal places: equal-tag MSE `0.330244 → 0.319247` (`+0.010996`, `+3.33%`, MAE `1.8955 → 1.8343 s`, Brier `> 6 s` `0.088785 → 0.085037`, slope `-0.344712`, `9/10` tags, L1O `[+0.009420, +0.013483]`, 1,999-draw rotation `p = 0.0030` and exact T-590 9,999-draw `p = 0.0016`). Dropping vertical velocity to the harmonized 3-feature baseline `BASE_HARM = [log_duration, depth_m, log_order]` preserved the exact same transfer (`0.328987 → 0.317911`, `+3.37%`, `9/10` tags, slope `-0.342764`, `p = 0.0030`).

---

## 2. Primary Test 1 — Cross-ocean transfer (Dominica DSWP → Norway `S101B`)

### Cohort reconciliation
- **DSWP training (`log_rate_bin05`):** Of `3,686` rows in `buzz_events.csv`, `36` lack `post_buzz_pause_s` and `4` have `median(bin_rates) = 0` across complete 0.5-s bins, leaving **`3,646` training buzzes** across `20` individuals (`243` dives). (`B03168` has 10 zero-second click gaps and missing `median_click_rate_hz`, but valid 0.5-s bin counts; excluding it gives `3,645` rows and changes Norway transfer gain by `7e-5`, keeping `-0.02%`.)
- **Norway `S101B` test (`IsojunnoMiller_2018_btab.csv` + `ltab.csv`):** Of `103,294` rows in `btab.csv`, `99,579` have blank/`NA` `ind`, leaving `3,715` buzzes across `28` tags. Sequential exclusions: `-3` missing `pausedurl`, `-3` missing `depth_mean`, `-565` with `< 2` complete 0.5-s `ltab` bins (`duration == 0.5`, `clickrate > 0`) inside `[sfromtot, sfromtot + duration]`, leaving **`3,144` eligible buzzes across `28` tags (`557` dives; `425` multi-buzz dives)**.

### Main Norway results and pre-registered sensitivities

| Test / Sensitivity | N (tags) | Equal-tag MSE (base → full) | Gain (rel %) | Pooled gain | Wins | 95% tag-boot CI (rel %) | Rot p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Primary: Zero-shot DSWP → Norway (`bin05`)** | **3,144 (28)** | **`1.710888 → 1.711176`** | **`-0.000288` (`-0.02%`)** | **`-0.003905`** | **12/28** | **`[-0.48%, +0.54%]`** | **`0.9795`** |
| Within-Norway LOO (`BASE_HARM + bin05`) | 3,144 (28) | `1.733168 → 1.664380` | `+0.068788` (`+3.97%`) | `-0.029245` | 15/28 | `[-2.89%, +10.89%]` | `0.9465` |
| Within-Norway LOO (full 3D motion + `prior_pause`) | 2,617 (28) | `1.387112 → 1.380949` | `+0.006163` (`+0.44%`) | `-0.000565` | 20/28 | `[-1.46%, +2.12%]` | `0.9735` |
| S1: Exclude `pausedurl == 0` | 1,951 (24) | `1.986455 → 2.014070` | `-0.027616` (`-1.39%`) | `-0.020870` | 1/24 | `[-1.82%, -0.96%]` | `0.7695` |
| S2: `S299R` true next valid RC delay | 880 (15) | `1.609408 → 1.607617` | `+0.001792` (`+0.11%`) | `-0.011402` | 6/15 | `[-0.66%, +1.14%]` | `0.7920` |
| S3: Quality-filtered (`filtBool1 & classified`) | 1,891 (28) | `1.616898 → 1.618691` | `-0.001793` (`-0.11%`) | `-0.003089` | 11/28 | `[-0.61%, +0.53%]` | `0.3210` |
| S4: 21 untouched solitary tags only | 2,040 (21) | `1.712248 → 1.710869` | `+0.001379` (`+0.08%`) | `-0.002379` | 10/21 | `[-0.52%, +0.81%]` | `0.9395` |
| S5: Peak rate (`DSWP max_rate → Norway rMax`) | 3,676 (28) | `1.760248 → 1.772819` | `-0.012571` (`-0.71%`) | `-0.060976` | 11/28 | `[-4.64%, +2.75%]` | `0.9940` |
| S6: Non-empty 0.5-s bin DSWP training | 3,144 (28) | `1.711418 → 1.712795` | `-0.001378` (`-0.08%`) | `-0.008349` | 12/28 | `[-0.96%, +0.98%]` | `0.9775` |

- **Primary Test 1 detail:** Zero-shot equal-tag MAE was `12.6804 → 12.6776 s`, Brier `> 6 s` `0.304707 → 0.304544`, leave-one-tag-out range `[-0.001875, +0.001061]` (dropping dominant `sw09_160a`, `n = 233`, gives `+0.000018`; worst drop `sw16_134a`, `n = 21`, `+0.04254`; worst tag `sw10_149a`, `n = 76`, `-0.03673`). On `2,617` consecutive within-dive pairs (`28` tags), the refit time-reversed placebo was `fwd = +0.002552` vs `bwd = -0.003885` (`Delta = +0.006437`, 95% CI `[-0.019692, +0.034097]`; applying the fixed forward model to $P_{k-1}$ gave `Delta = -0.004893`, CI `[-0.007124, -0.002842]`). Because equal-tag gain is `<= 0` and the 95% relative CI upper bound (`+0.54%`) lies strictly below `1.0%`, the frozen verdict is **`Fails transfer`**.
- **Why the apparent `+3.97%` within-Norway LOO gain is a classic shared-state confound:** Fitting `BASE_HARM + log_rate_bin05` inside Norway gives a large negative slope (`-0.7216`) and `+0.068788` equal-tag gain (`+3.97%`), yet pooled MSE **worsens** (`-0.029245`), the tag-bootstrap CI spans zero (`[-2.89%, +10.89%]`), within-dive cyclic rotation is completely null (`p = 0.9465`, null mean `1.6508` beating observed `1.6644`), and the within-Norway time-reversed placebo predicts the **preceding** pause better than the following pause (`bwd = +0.077183`, slope `-0.7004` vs `fwd = +0.069929`, slope `-0.6784`; `Delta = -0.007255`, 95% CI `[-0.035791, +0.018492]`). Adding Norway's 3D movement (`vspeed_mean`, `log1p(odba_rms)`, `sqrt(pitch_var)`) and `prior_log_pause` lowers baseline MSE from `1.733` to `1.387` and shrinks the rate gain to `+0.006163` (`+0.44%`, 95% CI `[-1.46%, +2.12%]`, `rot p = 0.9735`).
- **Scope note on S2 and S5:** On the 15-tag `S299R` subset (S2, `n = 880`, where 4 tags with 100% `pausedurl == 0` in S1 — `sw16_126a/131a/134a/136a` — are replaced by verified valid `RC` delays), the relative CI `[-0.66%, +1.14%]` does not exclude a ~1% gain on that smaller subset, though within-dive rotation (`p = 0.7920`) and within-Norway LOO on `rc_pause` (`+0.31%`, `rot p = 0.9490`) show no within-dive effect. Crucially, S5 (`DSWP max_click_rate_hz → Norway rMax`, `3,676` buzzes) retains DSWP's full strong negative slope (`-0.3898`, comparable to T-590's `-0.3447`), yet still fails zero-shot transfer (`-0.71%`, `11/28` tags, `rot p = 0.9940`; `bin05`-matched subset `+0.45%`, `rot p = 0.9645`) and fails within-Norway LOO (`-0.75%`, `rot p = 0.9985`).

---

## 3. Primary Test 2 — Strictly real-time online causal detector (Dominica DSWP LOO)

### Detector reconciliation (`g_buzz = 0.25 s`, `K_min = 10`, `tau = 0.50 s`)
Running the strictly causal state machine across all `3,686` DSWP buzz click trains (`buzz_clicks.csv` appended with `T_reg = t[-1] + post_buzz_pause_s`):
- `-36` buzzes missing `post_buzz_pause_s`
- `-1` buzz with non-strict zero click intervals (`B03168`, 10 zero-second gaps; including it via `inf` reciprocal changes triggers from `3,140` to `3,141` and LOO gain from `+0.022022` to `+0.022044`)
- `516` buzzes did not trigger because `post_buzz_pause_s < 0.50 s` (and `0` failed `K_min = 10`)
- **`3,133` triggered buzzes yielded `3,140` online triggers across `20` individuals (`243` dives, `242` multi-trigger dives):** **`3,095` clean closures** (`t_fire = t_end + 0.50 s`) and **`45` premature internal-gap closures** (`gap >= 0.50 s` inside a buzz, scored honestly against both `P_rem_reg` and `P_rem_any`).

### Primary online results and pre-registered sensitivities

| Test / Variant | Triggers (`clean / prem`) | Equal-ind MSE (base → full) | Gain (rel %) | Pooled gain | Wins | 95% ind-boot CI (rel %) | Rot p |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Primary: `P_rem_reg` (`tau=0.50 s`)** | **3,140 (`3,095 / 45`)** | **`0.344203 → 0.322181`** | **`+0.022022` (`+6.40%`)** | **`+0.020292`** | **16/20** | **`[+3.83%, +9.41%]`** | **`0.0005`** |
| Secondary target: `P_rem_any` (`tau=0.50 s`) | 3,140 (`3,095 / 45`) | `0.341568 → 0.323352` | `+0.018216` (`+5.33%`) | `+0.013638` | 15/20 | `[+2.31%, +7.78%]` | `0.0005` |
| O3a: Clean closures only (`tau=0.50 s`) | 3,095 (`3,095 / 0`) | `0.336779 → 0.315400` | `+0.021380` (`+6.35%`) | `+0.018588` | 15/20 | `[+3.67%, +9.07%]` | `0.0005` |
| O3b: Matched retrospective (`P >= 0.50 s`) | 3,108 | `0.258133 → 0.239855` | `+0.018277` (`+7.08%`) | `+0.013801` | 15/20 | `[+3.41%, +9.79%]` | `0.0005` |
| O1a: `tau = 0.30 s, g = 0.25 s, K = 10` | 3,523 (`3,456 / 67`) | `0.456078 → 0.461416` | `-0.005339` (`-1.17%`) | `+0.005880` | 15/20 | `[-6.95%, +3.90%]` | `0.0005` |
| O1b: `tau = 1.00 s, g = 0.25 s, K = 10` | 2,889 (`2,855 / 34`) | `0.311082 → 0.270086` | `+0.040996` (`+13.18%`) | `+0.013618` | 14/20 | `[+1.64%, +23.98%]` | `0.0005` |
| O2a: `tau = 0.50 s, g = 0.2785 s, K = 10` | 3,140 (`3,095 / 45`) | `0.344248 → 0.322492` | `+0.021756` (`+6.32%`) | `+0.019675` | 16/20 | `[+3.74%, +9.19%]` | `0.0005` |
| O2b: `tau = 0.50 s, g = 0.25 s, K = 5` | 3,141 (`3,096 / 45`) | `0.344208 → 0.323214` | `+0.020993` (`+6.10%`) | `+0.019393` | 15/20 | `[+3.37%, +9.20%]` | `0.0005` |
| O2 combined (`g = 0.2785 s, K = 5`, verifier) | 3,142 (`3,096 / 46`) | `0.344677 → 0.323625` | `+0.021052` (`+6.11%`) | `+0.018956` | 15/20 | `[+3.43%, +9.03%]` | `0.0005` |

- **Primary Test 2 detail:** Equal-individual MAE improved from `2.2070` to `2.0724 s` (`-0.135 s`), Brier `> 6 s` from `0.138833` to `0.133370`, fitted slope `-0.727111` (`z = -0.145002`). Leave-one-individual-out range stayed tightly positive across every single whale: **`[+0.019294, +0.024156]`** (dropping dominant `W002`, `n = 418`, gave `+0.022078`; dropping `W020`, `n = 19`, gave `+0.019294`; worst individual `W019`, `n = 86`, `-0.01852`).
- **Time-reversed placebo:**
  - Physically adjacent triggered buzzes (`n = 2,557` pairs, `20` whales, primary script): `fwd = +0.025414` (slope `-0.7099`) vs `bwd = +0.002797` (slope `-0.1880`), **`Delta = +0.022617`**, 95% CI **`[+0.011919, +0.035148]`**.
  - All consecutive online triggers within dive (`n = 2,897` pairs, `20` whales, blind verifier): `fwd = +0.019342` vs `bwd = +0.002576`, **`Delta = +0.016767`**, 95% CI **`[+0.009440, +0.024103]`** (`+0.017287` excluding the 7 same-buzz pairs).
- **Verdict:** All four frozen gates pass cleanly (`+6.40% >= 1.0%`, 95% CI strictly `> 0`, `rot p = 0.0005 <= 0.01`, `Delta_fwd_bwd > 0`) → **`Online forecast holds`**.
- **Important scope caveat:** `DSWP` only releases pre-segmented buzz click trains (`buzz_clicks.csv`) plus `post_buzz_pause_s`, not full unsegmented dive click streams. Thus Primary Test 2 proves the **end-of-buzz trigger and premature-gap handling** work strictly online with zero lookahead, but does **not** test false triggers during regular echolocation search stretches — a failure mode directly exposed by the blind Azores `CLclean` check below.

---

## 4. Secondary independent ocean check — Azores (`S744A / S-AZORES-ECHO`, 1 whale)

All `27` dives belong to one tagged sperm whale (`sw17_196a`). Of `27` dives, `1` has no buzzes (Dive 16); across `26` active dives (`108` annotated buzzes), `-1` lacks any following `CLreg` (Dive 17 buzz 1, empty `CLreg`) and `-2` lack a preceding `CLreg <= buzz_start` (Dive 18 buzz 1, Dive 27 buzz 1), leaving **`105` annotated buzzes across `24` dives** (`20` multi-buzz dives). On raw unannotated `CLclean`, the blind online detector (`g_buzz = 0.25 s`, `K_min = 10`, `tau = 0.50 s`) fired `164` triggers (`-8` missing causal `CLreg_depth`, `-2` missing `P_rem_reg_blind`), leaving **`154` blind triggers across `22` dives**.

| Azores Check | N (dives) | Equal-dive MSE (base → full) | Gain (rel %) | Wins | 95% dive-boot CI (rel %) | Rot p |
| --- | --- | --- | --- | --- | --- | --- |
| 3a: Zero-shot retrospective (`DSWP → Azores`) | 105 (24) | `0.924899 → 1.026870` | `-0.101971` (`-11.03%`) | 7/24 | `[-16.81%, -5.30%]` | `0.8830` |
| 3b: Within-Azores LOO-dive (`BASE_HARM`) | 105 (24) | `0.402404 → 0.418503` | `-0.016099` (`-4.00%`) | 7/24 | `[-6.85%, -1.10%]` | `0.4825` |
| 3c: Within-Azores LOO (`+ has_prey_echo`, 55 vs 50) | 105 (24) | `0.410561 → 0.423413` | `-0.012853` (`-3.13%`) | 9/24 | `[-6.05%, -0.82%]` | `0.3680` |
| 3c2: Within-Azores LOO (`+ log_min_prey_range`) | 50 (18) | `0.508316 → 0.525934` | `-0.017618` (`-3.47%`) | 11/18 | `[-13.98%, +4.37%]` | `0.5130` |
| 3d: Zero-shot blind online (`CLclean`, `P_rem_reg_blind`) | 154 (22) | `1.009526 → 2.952682` | `-1.943155` (`-192.48%`) | 1/22 | `[-254.42%, -132.73%]` | `1.0000` |
| 3e: Zero-shot blind online (`CLclean`, `P_rem_any`) | 154 (22) | `0.877262 → 2.584171` | `-1.706910` (`-194.57%`) | 2/22 | `[-249.96%, -142.74%]` | `1.0000` |
| 3f: Zero-shot blind online (audit target `CLreg`) | 154 (22) | `0.935067 → 2.971625` | `-2.036559` (`-217.80%`) | 2/22 | `[-275.46%, -161.38%]` | `1.0000` |

On `3a`, the time-reversed placebo (`82` pairs, `20` dives) gave `fwd = -0.120413` vs `bwd = +0.011500` (`Delta = -0.131913`, 95% CI `[-0.219797, -0.043519]`). Restricting `3b`/`3c` to the `22` echo-scored dives (`103` buzzes, omitting Dives 21 and 23 where `echo_per_click` is `NaN`) gave the same negative result (`-4.18%` and `-2.95%`, `rot p = 0.8210` and `0.5015`).

---

## 5. Post-hoc diagnostics (explicitly exploratory)

Four targeted diagnostics were run **after** scoring to explain the physical and statistical mechanisms behind the pre-registered outcomes:

1. **Why 0.5-s binning dropped DSWP's slope (`-0.343 → -0.016`), and why Norway still fails even without binning:**
   - On Dominica DSWP, click-weighted `median(1 / ICI)` (median `54.2 Hz`, IQR `48.8–60.0 Hz`) tracks peak rate `max_click_rate_hz` closely (`r = 0.9373`, median `60.0 Hz`) because dense fast pursuit clicks dominate click count. Time-weighted 0.5-s bin median (`log_rate_bin05`, median `36.0 Hz`, IQR `24.0–46.0 Hz`) weights slower ramp/tail intervals equally in time and correlates only `r = 0.4248` with `log_rate_med`, shrinking DSWP's LOO slope from `-0.3476` to `-0.0172` (`DSWP LOO gain -0.12%`, `rot p = 0.3905`).
   - However, Norway's failure is **not** an artifact of 0.5-s binning. Decomposing Norway's raw correlation between rate and $\ln(1 + \text{pause})$ shows **Simpson's reversal** on both metrics:
     - `log_rate_bin05` (`3,144` buzzes): pooled `r = -0.0656`, between-dive (`557` dives) **`r = -0.2116`**, **within-dive (`3,012` events) `r = +0.0383`**.
     - `log_rate_rmax` (`3,676` buzzes): pooled `r = -0.0169`, between-dive (`640` dives) `r = -0.0820`, **within-dive (`3,528` events) `r = +0.0697`**.
   - Thus within dives in Norway, faster buzzes are weakly associated with slightly *longer* pauses (opposite to Dominica), which is why peak-rate transfer (S5, where DSWP keeps full slope `-0.390`) and within-Norway LOO both fail within-dive rotation (`p = 0.9940` and `p = 0.9985`).

2. **Individual `W020` (`D030`) explains `O1a` (`tau = 0.30 s`) and `O1b` (`tau = 1.00 s`), while Primary Test 2 (`tau = 0.50 s`) holds robustly without it:**
   - Across the other `19` DSWP whales, median click rate is `54.3 Hz` (10th–90th percentile `44.8–66.9 Hz`). `W020` (`44` buzzes across `4` dives on deployment `D030`) clicks far slower (`median 34.4 Hz`, max `41.6 Hz`) with bimodal pauses (median `0.438 s`, 90th percentile `12.9 s`, baseline MSE `1.283`, 4× typical).
   - Because the uncentered negative slope predicts `5–7 s` pauses for `W020`'s slow buzzes, including its `0.30–0.50 s` short pauses at `tau = 0.30 s` causes `W020` (`n = 36`, `gain = -0.3067`, e.g., `B02993`: `32.9 Hz`, `0.314 s` pause predicted as `5.87 s`) to drag the 20-whale equal average negative (`-0.005339`), even though **`15/20` whales win**, pooled gain is `+0.005880`, and the **other 19 whales average `+0.010522`**. Conversely, at `tau = 1.00 s`, only `W020`'s long `8–22 s` pauses survive (`n = 14`, `gain = +0.6004`, e.g., `B03006`: `27.8 Hz`, `21.8 s`), inflating the 20-whale average from `+0.011556` (19 whales) to `+0.040996`.
   - At the frozen primary threshold **`tau = 0.50 s`**, the forecast holds strongly **both with (`+0.022022`, `+6.40%`) and without `W020` (`+0.019294`, 19 whales)**, and also after adding `prior_log_pause` to the baseline (`n = 2,557`, `+0.023683`, `+7.28%`, 95% CI `[+0.011786, +0.038093]`, `rot p = 0.0005`).

3. **Why Azores `S744A` failed retrospectively (`-11%`) and blew up blind online (`-192.5%`):**
   - On annotated Azores buzzes (`105` events), Tønnesen et al.'s `CLreg` resumes almost immediately after buzz end: **median pause is `0.181 s` (IQR `0.163–0.244 s`)**, vs `2.97 s` on DSWP, `3.82 s` on CETI 2024, and `3.40 s` on Norway. Combined with slightly lower Azores buzz rates (`median 46.4 Hz` vs `54.2 Hz`), Dominica's frozen model systematically over-predicts pauses (`MAE 2.26 → 2.44 s`), and within-Azores LOO shows zero negative link (slope `+0.019`, `rot p = 0.483`).
   - On unsegmented `CLclean`, the frozen Dominica threshold `g_buzz = 0.25 s` (`4 Hz` floor) triggered `154` times, of which **`81/154` did not overlap any annotated buzz** (`median rate 5.03 Hz`, IQR `4.35–46.8 Hz` — fast regular search trains, not feeding buzzes). Extrapolating DSWP's `-0.727` slope from `54 Hz` down to `5 Hz` shifted predicted pauses to `~11 s` (`-192.5%` MSE).
   - Tightening the detector post-hoc to **`g_buzz = 0.10 s`** (`> 10 Hz` floor) removed the 5-Hz false triggers (`104` retained triggers across `22` dives, `73/104` overlapping annotated buzzes) and reduced the zero-shot loss from `-192.5%` to **`-11.25%`** (`0.7429 → 0.8265`, `rot p = 0.3525`), matching the retrospective check, while within-Azores LOO at `g_buzz = 0.10 s` still failed (`-4.23%`, `rot p = 0.8740`).

---

## 6. Independent verification and next open test

A strictly blind verifier implemented [buzz_tempo_transfer_check.py](../../experiments/buzz_tempo_transfer_check.py) from scratch using augmented SVD/QR ridge regression without reading `buzz_tempo_transfer.py` or its outputs. Every primary metric, cohort count, sensitivity, bootstrap CI, leave-one-out range, and rotation p-value matched to six decimal places; two minor definition differences (online placebo pairing `2,557` vs `2,897`, and Azores blind `k_on` counting `154` vs `155` on secondary targets) are fully reconciled in [buzz-tempo-transfer-checks.md](../../experiments/buzz-tempo-transfer-checks.md).

**What remains open:**
1. Test a **rate-gated (`g_buzz <= 0.10 s`) strictly online causal detector** on **unsegmented continuous Dominica 2024+ raw click streams** (not pre-segmented buzz tables) to verify whether the `+6.4%` DSWP online gain survives real-time false triggers during regular search clicking.
2. Test whether **within-individual rate centering** (removing baseline click-rate offsets such as `W020` / `D030`) stabilizes real-time performance across shorter silence timeouts (`tau = 0.30 s`) and across populations, and check why the within-dive buzz-tempo/pause relationship is negative in Dominica social units (`S590Z`) yet absent or slightly positive in Norwegian foraging males (`S101B`) and the single Azorean whale (`S744A`).
