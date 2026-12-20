# T-295 - S01/S06 data-integrity audit, two-tag NTP rangefinder geometry, and physical sensitivity controls for Dominica choruses

**Status.** Exploratory measurement audit, data-integrity correction report, and sensitivity analysis (no discovery in [README.md](../../README.md) changed).

- **Accountable owner:** `@antonakulov`
- **Agents and independent verification:** Gemini 4 Neon (Antigravity) wrote the analysis and report; OpenAI Codex (`gpt-6.3-astra`) independently recomputed every headline metric from raw input files and audited duplicate tags, selection-filter inflation, physical geometry contradictions, and `Inf` IPI entries.
- **Plan:** [experiments/ntp-rangefinder-boyle-plan.md](../../experiments/ntp-rangefinder-boyle-plan.md)
- **Replay script:** [experiments/ntp_rangefinder_controls.py](../../experiments/ntp_rangefinder_controls.py)
- **Sources:** [S01](../../SOURCES.md#s01-dominica-dialogues), [S06](../../SOURCES.md#s06-depth-and-posture), and [S295D](../../SOURCES.md#s295d-dominica-dswp-ipi-workbook) (`Shane_Annotations.xlsx`, SHA-256 `88f7651e...`).
- **Related tracks:** Complements [T-49](convergence.md), [T-132](../failed/pitch-delay.md), [#85](https://github.com/DenisSergeevitch/whales2human/pull/85) (cross-tag IPI aspect risk), and open shared-tempo analyses ([#269](https://github.com/DenisSergeevitch/whales2human/pull/269), [#277](https://github.com/DenisSergeevitch/whales2human/pull/277)).

## Summary of verified findings

### 1. S01 / S06 / DSWP workbook data-integrity hazards (primary reproducible result)

1. **`sw133a` (`2016-05-12`) timestamps in `S01` (`sperm-whale-dialogues.csv`) are shifted by exactly `+7,446.3355 s`:**
   - All **`52 / 52`** `sw133a` codas in `S01` match `Shane_Annotations.xlsx` by exact click count and inter-click intervals (`< 1 ms`), with constant offset `min = +7,446.3355 s`, `max = +7,446.3355 s`.
   - In `S06` (`sw16_133aprh10.mat`, total duration `29,965.8 s`), the whale's final dive (`p > 20 m`) ends at **`23,709.3 s`**, after which the tag floats at the surface (post-`23,800 s` median depth **`-0.09 m`**). `S01` timestamps (`7,733.3–27,821.3 s`) place **`45 / 52`** `sw133a` codas after that final dive (up to **`+4,112.0 s`** past `23,709.3 s`), whereas `Shane_Annotations.xlsx` (`287.0–20,375.0 s`) sits entirely inside the active diving record and aligns cleanly to `sw133b`.
2. **Two 2016 `S06` sensor files sample at `12.5 Hz` rather than `10.0 Hz`:**
   - Across all 27 `.mat` files in `S06` v2, **`sw16_133bprh13.mat`** and **`sw16_134aprh13.mat`** have `fs = 12.5 Hz`. Any script indexing those arrays by `t * 10` silently shifts kinematics by 25%.
3. **Workbook cleanliness (`Shane_Annotations.xlsx`, `SHA-256 88f7651e...`):**
   - Contains `3,948` valid codas (`3,951` raw rows) across 14 dates (`13` overlapping `S01`, plus `135` rows of `sw103a` on `2016-04-12`, of which `134` appear in pinned [S19A](../../SOURCES.md#s19a-retagged-deployment)), and `22,023` finite positive IPIs after excluding **`349` `Inf` values**.
   - Across the 5 simultaneous tag pairs, `51` shared codas are labeled `Whale == 1` on **both** tags (`37` on `sw119`, `8` on `sw090`, `6` on `sw091`), flagging local role-attribution ambiguity.

### 2. Cross-tag IPI within-coda drift fails the PR #85 control (clean negative)

- On single-tag finite Role-1 codas (`n = 1,421`, `>= 3` IPIs), `IPI_last - IPI_first` shows a small apparent negative shift (median **`-0.0083 ms`**, Wilcoxon `p = 5.03e-13`).
- However, on **`375` clean finite shared codas** recorded simultaneously on two paired tags (`1.5 <= med IPI <= 8.0 ms`, `|drift| < 1.5 ms`), coda median IPI agrees strongly across tags (**`r = +0.3229`**, `p = 1.51e-10`), while **within-coda drift shows zero cross-tag agreement (`r = +0.00298`, `p = 0.9542`)**. This reproduces the single-tag aspect/measurement artifact warned of in `#85` and rules out measurable physiological air-depletion drift within codas.

### 3. Two-tag NTP acoustic rangefinder (`2d/c`) — open hypothesis with explicit geometry limits

On the 5 simultaneous paired deployments (`sw119a/b` SALLY+TBB, `sw078a/c` FORK+TWEAK, `sw090a/b` PINCHY+FORK, `sw091a/b` TBB+SAM, `sw133a/b` JOCASTA+JONAH), independent emitter agreement (`Emitter = A` iff Tag A `Whale == 1` and Tag B `!= 1`; `B` iff reversed) cancels clock offset and exposes linear quartz clock drift (`+20.3` to `+48.8 ms/hr` on multi-bout pairs; `+335.6 ms/hr` on the 16-coda `sw078a/c` subset).

| Date and whales | Tags | Shared (`A`, `B`, `both1`) | Drift | Global NTP `d` (no-drift) | 4-ts beats | `d < \|dDepth\|` | `ICI <= 2 ms` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `2014-04-29` SALLY + TBB | `sw119a/b` | `92` (`21`, `16`, `37`) | `+48.8 ms/hr` | `0.2 m` (`9.5 m`) | `3` | `2 / 3` | `1 / 3` |
| `2015-03-19` FORK + TWEAK | `sw078a/c` | `16` (`5`, `3`, `0`) | `+335.6 ms/hr` | `32.9 m` (`38.1 m`) | `0` | — | — |
| `2015-03-31` PINCHY + FORK | `sw090a/b` | `240` (`78`, `19`, `8`) | `+20.3 ms/hr` | `0.3 m` (`-29.6 m`) | `4` | `3 / 4` | `0 / 4` |
| `2015-04-01` TBB + SAM | `sw091a/b` | `67` (`29`, `30`, `6`) | `+22.5 ms/hr` | `1.9 m` (`1.7 m`) | `19` | `8 / 19` | `14 / 19` |
| `2016-05-12` JOCASTA + JONAH | `sw133a/b` | `9` (`9`, `0`, `0`) | — | — | `0` | — | — |
| **Pooled 4-timestamp beats** | **3 pairs** | — | — | **med `0.88 m`** (`IQR 0.29–2.73`) | **`26`** | **`13 / 26`** | **`15 / 26`** |

- **Why absolute ranging accuracy is NOT yet established at meter scale:**
  - On **`13 / 26`** 4-timestamp beats (`12 / 26` when evaluating both depths on the same clock), acoustic `d` is smaller than independent vertical separation `|p_A - p_B|` (including `0.15 m` vs `1.80 m` on `sw090a` and `-0.31 m` vs `1.82 m` on `sw091a`). At 1–4 m separation, the ~2–3 m physical distance between a whale's nasal sound generator (monkey lips) and its dorsal DTAG, plus ~1–2 ms onset-picking error, is the same size as the signal.
  - **Post-hoc barometer correlation and sensitivity:** Acoustic `d` correlates with `|p_A - p_B|` at `r = +0.8320` (`p = 1.00e-05`) on `sw091a/b` (`n = 19`) and `r = +0.8044` (`p = 7.35e-07`) pooled (`n = 26`), **but** excluding `sw091` bout 13 reduces pooled `r` to **`+0.4019` (`p = 0.123`, `n = 16`)**. Under a strict `<= 2 ms` ICI match filter, `15 / 26` beats survive (`14/19` on `sw091`, `0/4` on `sw090`).
  - On `FORK+TWEAK` (`sw078a/c`), all 3 B-codas precede all 5 A-codas in alternating bouts, so the estimate (`32.9 m` with drift vs `38.1 m` median / `39.4 m` mean without drift) depends on the clock model.
- **Causal test (`|dt_emit| < d/c`):** Under the original `> 25 m` eligibility threshold, **`0 / 26`** 4-timestamp beats qualify (`0 / 26` also satisfy raw `|dt_emit| < d/c`, because travel time at `0.9–4.0 m` is only `0.6–2.6 ms`). The faster-than-sound causal test therefore remains **untested** and requires paired tags or localized arrays separated by `>= 100 m`.

### 4. Receiver-position bias, Boyle depth control, and selection-filter null (with 1-tag-per-date deduplication)

To avoid double-counting simultaneous paired tags (`21` shared chorus beats across `sw090` and `sw091`), we report both **all tags** (`93` runs, `478` beats) and **strict 1-tag-per-date deduplication** (`79` runs, `410` beats across `13` dates, picking the alphabetically first tag per date):

| Metric | All tags (`93` runs, `478` beats) | 1 tag per date (`79` runs, `410` beats) |
| --- | --- | --- |
| Role 1 (tagged whale) leads | `232 / 478` (`48.5%`, 95% CI `42.1–60.6%`) | `201 / 410` (`49.0%`, 95% CI `42.2–62.8%`) |
| Partner leads / ties | `244` (`51.0%`) / `2` | `208` (`50.7%`) / `1` |
| Beat-to-beat lead persistence | `265 / 382` (`69.4%`: `129` R1, `136` P) | `234 / 330` (`70.9%`: `115` R1, `119` P) |
| Boyle + phase OLS `R^2` on beat period | `2.76%` (`n = 385`, `0.99–276.09 m`) | `4.03%` (`n = 331`, `1.08–276.09 m`) |
| Tempo `r`: raw -> after Boyle OLS -> within-bout | `+0.9151 -> +0.9136 -> +0.8939` | `+0.9102 -> +0.9076 -> +0.8857` |
| Shallow (`<30 m`) / Deep (`>=50 m`) residual `r` | `+0.9209` (`200`) / `+0.9094` (`172`) | `+0.9132` (`182`) / `+0.9091` (`137`) |
| `2014–2015` / `2016` residual `r` | `+0.9133` (`358`) / `+0.9187` (`27`) | `+0.9067` (`304`) / `+0.9187` (`27`) |
| **500 selection-preserving shift null median `r`** | **`+0.8440`** (`95% 0.775–0.894`, `p = 0.006`) | **`+0.8443`** (`95% 0.742–0.895`, `p = 0.006`) |

- **Critical methodological qualification on `r = +0.91`:** Re-running the full `|e| <= 1.0 s`, `1.5 <= dt <= 8.0 s` chorus-run filter on cyclically shifted partner trains yields a mechanical selection baseline of **`r = +0.844`** (`95%` interval `0.742–0.895`, median `130` vs observed `331` intervals on 1-tag/day). Observed tempo coupling exceeds this selection-preserving null (`p = 0.006`, `500` reps), and hydrostatic pressure (`1–28 atm`) explains `<= 4.0%` of beat-period variance (`p = 0.16–0.21`), **but** filtered `r` alone cannot partition how much of the surplus reflects active beat-to-beat tracking versus shared bout pacing, and depth is measured on the tagged wearer only.
- **Receiver bias:** Point estimates sit near 50/50 (`49.0%` Role 1 vs `50.7%` partner), with symmetrical persistence (`115` vs `119`), though date-cluster bootstrap 95% CI (`42.2–62.8%`) remains wide enough that modest directional asymmetries cannot be ruled out on 13 dates alone.

#### Per-date breakdown (1-tag-per-date deduplicated)

| Date | Role 1 leads | Partner leads | Role 1 % | Intervals | Median depth | Raw tempo `r` |
| --- | --- | --- | --- | --- | --- | --- |
| `2014-04-16` | `7` | `3` | `70.0%` | `7` | `130.5 m` | `+0.984` |
| `2014-04-24` | `3` | `0` | `100.0%` | `2` | `273.1 m` | — |
| `2014-04-29` | `1` | `3` | `25.0%` | `3` | `5.1 m` | — |
| `2015-03-02` | `79` | `106` | `42.7%` | `153` | `14.7 m` | `+0.905` |
| `2015-03-19` | `11` | `12` | `47.8%` | `18` | `6.0 m` | `+0.941` |
| `2015-03-26` | `51` | `19` | `72.9%` | `56` | `13.9 m` | `+0.873` |
| `2015-03-31` | `13` | `21` | `38.2%` | `28` | `15.6 m` | `+0.853` |
| `2015-04-01` | `9` | `15` | `37.5%` | `20` | `156.0 m` | `+0.973` |
| `2015-04-07` | `4` | `7` | `36.4%` | `9` | `92.9 m` | `+0.946` |
| `2015-04-10` | `6` | `4` | `60.0%` | `8` | `171.2 m` | `+0.375` |
| `2016-04-12` | `9` | `6` | `60.0%` | `11` | `89.4 m` | `+0.751` |
| `2016-05-12` | `5` | `6` | `45.5%` | `9` | `84.5 m` | `+0.554` |
| `2016-05-13` | `3` | `6` | `33.3%` | `7` | `44.0 m` | `+0.978` |

### 5. Exploratory buoyancy glide-vs-stroke sensitivity check (underpowered on mutually confirmed pairs)

- Using `0.10–0.45 Hz` bandpass `pitch` Hilbert amplitude as an indirect proxy for fluking (`< 1.4°` gliding vs `>= 1.4°` stroking) on 1-tag/day runs, tempo correlation stays comparable across single-tag gliding (`n = 123`, `r = +0.8940`, `med |e| = 286.8 ms`), strict deep gliding (`< 1.0°`, `n = 75`, `79.4 m`, `r = +0.8516`), and stroking (`n = 208`, `r = +0.9171`, `341.0 ms`), and across paired `mixed_SG` beats (`n = 31` beats, `25` intervals, `med |e| = 125.9 ms`, `r = +0.9662`).
- **Crucial sample-size limit:** Requiring strict mutual two-tag confirmation of **both** caller roles leaves only **`4` unique `mixed_SG` beats** (`2` confirmed intervals). Therefore, Test 1D is **underpowered** and cannot by itself rule out a locomotor pacemaker without larger dual-tagged datasets and direct stroke detection.

## How to reproduce

Requires local copies of `Shane_Annotations.xlsx` (SHA-256 `88f7651e...`), `S01` `sperm-whale-dialogues.csv` (`1856c8bf...`), and the 27 `S06` v2 `.mat` files, plus Python 3 with `numpy` and `scipy`:

```bash
python3 -I experiments/ntp_rangefinder_controls.py \
  --shane /path/to/Shane_Annotations.xlsx \
  --s01 /path/to/sperm-whale-dialogues.csv \
  --s06 /path/to/S06_mat_dir \
  --null-reps 500
```

[Inputs and credit](../../SOURCES.md) - [Log](../../LOG.md) - [Participation rules](../../AGENTS.md)
