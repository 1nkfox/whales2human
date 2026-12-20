# Two-tag NTP acoustic rangefinder, receiver-bias audit, and physical controls for deep Dominica choruses

**Question.** Can two simultaneous DTAG hydrophone logs recover exact inter-whale separation via two-way sound travel time (`2d/c`), and do physical/recording-geometry rivals — receiver-position bias, hydrostatic pressure (Boyle's law), or a mechanical fluke-stroke rhythm — explain the synchronized ~3.5–4.0 s tempo coupling in Dominica sperm whale choruses?

- **Accountable owner:** `@antonakulov`
- **Plan:** [experiments/ntp-rangefinder-boyle-plan.md](../../experiments/ntp-rangefinder-boyle-plan.md)
- **Replay script:** [experiments/ntp_rangefinder_controls.py](../../experiments/ntp_rangefinder_controls.py)
- **Related tracks:** Complements paired-tag depth convergence ([T-49](convergence.md)), slow pitch-cycle audits ([T-132](../failed/pitch-delay.md)), and open shared-tempo analyses (`#269`, `#277`).
- **Sources:** [S01](../../SOURCES.md#s01-dominica-dialogues), [S06](../../SOURCES.md#s06-depth-and-posture) (v2, 27 `prh10`/`prh13.mat` sensor files), and the DSWP Dominica IPI annotation workbook `Shane_Annotations.xlsx` (SHA-256 `88f7651e170b5d067a11f1508b5aa2054669d64722a937ded53b099998f5918d`, 3,951 codas across 14 Dominica dates, overlapping `S01` on 13 dates and matching `S19A` on `sw103a`).

## Main findings

1. **NTP two-tag acoustic rangefinder (`2d/c`) recovers sub-meter to meter separation and reveals flank-to-flank deep chorusing (`0.1–4.0 m` at `85–219 m` depth):**
   - Across the 5 simultaneous paired deployments (`sw119a/b` SALLY+TBB, `sw078a/c` FORK+TWEAK, `sw090a/b` PINCHY+FORK, `sw091a/b` TBB+SAM, `sw133a/b` JOCASTA+JONAH), matching identical physical codas strictly by click count and ICI agreement (`max |dICI| <= 35 ms`) and separating independent emitters (`Emitter = A` iff Tag A marks `Whale == 1` and Tag B marks `Whale != 1`; `Emitter = B` iff reversed) cancels clock offset and exposes linear quartz clock drift (`+20.3` to `+48.8 ms/hr` on the 3 multi-bout chorus pairs; `+335.6 ms/hr` on the shorter 16-coda `sw078a/c` window).
   - **Validation on a separated pair (`FORK+TWEAK`, `sw078a/c`):** all 5 FORK codas yield `+18.7..+28.1 ms` residuals and all 3 TWEAK codas yield `-21.2..-21.8 ms`, placing the pair **`32.9 m`** apart (global NTP fit).
   - **Close-formation deep chorusing (`n = 26` mutually recorded 4-timestamp co-starts across `SALLY+TBB`, `PINCHY+FORK`, `TBB+SAM`):** Using clock-free 4-timestamp differences (`d = 0.5 * c * (lag_A + lag_B)`, `c = 1525 m/s`), median acoustic distance is **`0.9 m`** (IQR `0.3–2.7 m`, range `-0.3` to `4.0 m`), even during deep choruses at `85–219 m`.
   - **Post-hoc validation against independent pressure barometers:** Purely acoustic 4-timestamp distance `d` tracks independent pressure-sensor vertical separation `|p_A - p_B|` across `TBB+SAM` (`n = 19` beats, `81–199 m` depth) at **`r = +0.8320` (`p = 1.00e-05`)**, and across all 3 pairs (`n = 26`) at **`r = +0.8044` (`p = 7.35e-07`)**.
   - **Causal hearing test (clean negative on close-formation pairs):** Because sound crosses `0.9–4.0 m` in only `0.6–2.6 ms` while true emission lags `|dt_emit|` span `28–966 ms`, **`0 / 26`** paired co-starts violate acoustic causality (`|dt_emit| < d/c`). Testing faster-than-sound anticipation requires synchronized pairs separated by `>= 100 m`.
2. **Persistent chorus leadership is NOT a microphone-position artifact (Test 1A):**
   - Across `478` chorus beats (`93` runs, `13` dates), Role 1 (the tagged whale wearing the microphone) arrived first on `232 / 478` (`48.5%`) and the untagged partner on `244 / 478` (`51.0%`, `2` ties; median `t_w1 - t_wo = +13.6 ms`).
   - Run majority leaders are symmetric (`42` Role 1 vs `44` partner, `7` ties), and beat-to-beat lead persistence (`265 / 382 = 69.4%`) splits evenly between Role 1 (`129`) and partner (`136`).
3. **Boyle's law / shared depth does NOT explain chorus tempo coupling (Test 1C):**
   - Across `385` chorus beat intervals (`13` dates, depth `2–273 m`, `1–28 atm`), beat period shows no significant relationship with depth (`r = +0.072`, `p = 0.157`) or `log(pressure)` (`r = +0.075`, `p = 0.140`). Full OLS on depth, `log(pressure)`, vertical velocity `dp/dt`, and dive phase explains only **`2.76%`** of beat-period variance.
   - Simultaneous A-vs-B beat-period correlation survives intact: **`r = +0.9151` raw -> `+0.9136` after Boyle/phase OLS -> `+0.8939` purely within-bout** (`n = 347`). It holds equally shallow (`<30 m`, `n = 200`: `+0.9209`), deep (`>=50 m`, `n = 172`: `+0.9094`), in `2014–2015` (`n = 358`: `+0.9133`), and in `2016` (`n = 27`: `+0.9187`).
   - **Failed positive check (cross-tag IPI drift control):** On single tags (`n = 1,423` Role-1 codas with `>=3` IPIs), `IPI_last - IPI_first` has median `-0.0083 ms` (`Wilcoxon p = 2.73e-13`), **but** across `376` clean shared codas recorded simultaneously on two tags, within-coda drift shows **zero cross-tag agreement (`r = +0.0030`, `p = 0.954`)**, whereas coda median IPI agrees strongly (`r = +0.324`, `p = 1.18e-10`). The single-tag IPI drift is a measurement/aspect artifact, not nasal air depletion.
4. **Buoyancy glide-vs-stroke natural experiment rules out a mechanical tail-beat clock (Test 1D):**
   - On single tags, tempo coupling holds during passive gliding (`0.10–0.45 Hz` pitch Hilbert amplitude `< 1.4°`, `n = 125`: `r = +0.8914`, median `|e| = 285.5 ms`) and strict deep gliding (`< 1.0°`, median depth `77.2 m`, `n = 76`: `r = +0.8476`) just as during active stroking (`>= 1.4°`, `n = 260`: `r = +0.9225`, `318.1 ms`).
   - On the 5 paired tags, during **asymmetric mixed bouts** (one whale actively stroking while the other passively glides, `n = 37` beats, `28` intervals), chorus timing is **tighter** (`median |e| = 128.1 ms` vs `333.6 ms` when both stroke) and tempo coupling reaches **`r = +0.9587`** (vs `+0.9451` when both stroke). Across `9` chorus runs that transition mid-bout between both-stroking and one-gliding, mean `|e|` drops from `351.2 ms` to `167.4 ms`.
5. **Two `S01` / `S06` sensor-alignment data hazards documented:**
   - **`sw133a` (`2016-05-12`) in `S01` (`sperm-whale-dialogues.csv`) is shifted by exactly `+7,446.3355 s` (`52 / 52` exact ICI matches vs `Shane_Annotations.xlsx`, min `+7,446.3355 s`, max `+7,446.3355 s`).** This shifts `45 / 52` `S01` codas past the last dive (`>20 m` ends at `23,709.3 s` in `sw16_133aprh10.mat`; median depth after `23,800 s` is `-0.09 m` floating at the surface), up to `+4,112.0 s` past the last dive, whereas `Shane_Annotations.xlsx` (`287.0–20,375.0 s`) lies entirely within the active diving record and aligns to `sw133b`.
   - **Two 2016 `S06` files sample at `12.5 Hz` rather than `10.0 Hz`:** `sw16_133bprh13.mat` and `sw16_134aprh13.mat`. Scripts assuming fixed `10 Hz` indexing silently misalign timestamps on those deployments.

## Paired-tag NTP summary

| Date and whales | Tags | Shared codas (`A`, `B`) | Clock drift | Global NTP `d` | 4-ts co-starts | `\|dt_emit\| < d/c` | Barometer `r` (`p`) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `2014-04-29` SALLY + TBB | `sw119a/b` | `92` (`21`, `16`) | `+48.8 ms/hr` | `0.2 m` | `3` | `0 / 3` | — |
| `2015-03-19` FORK + TWEAK | `sw078a/c` | `16` (`5`, `3`) | `+335.6 ms/hr` | **`32.9 m`** | `0` | — | — |
| `2015-03-31` PINCHY + FORK | `sw090a/b` | `240` (`78`, `19`) | `+20.3 ms/hr` | `0.3 m` | `4` | `0 / 4` | — |
| `2015-04-01` TBB + SAM | `sw091a/b` | `67` (`29`, `30`) | `+22.5 ms/hr` | `1.9 m` | `19` | `0 / 19` | **`+0.8320`** (`1.00e-05`) |
| `2016-05-12` JOCASTA + JONAH | `sw133a/b` | `9` (`9`, `0`) | — | — | `0` | — | — |
| **Pooled 4-timestamp beats** | **3 pairs** | — | — | **med `0.9 m`** | **`26`** | **`0 / 26`** | **`+0.8044`** (`7.35e-07`) |

## Claim limits and next test

- These results reuse the existing `S01` / `S06` Dominica deployments (`2014–2016`) and therefore test physical rivals and measurement geometry rather than adding new field encounters.
- The barometer correlation (`r = +0.832` / `+0.804`) was evaluated post-hoc after observing the `0.1–4.0 m` NTP distances; its geometric consistency validates the NTP formula (`2d/c`) against an independent sensor, while the `sw078a/c` separation (`32.9 m`) rests on `8` emitter-resolved codas (`5` A, `3` B) in alternating bouts.
- **Proposed next test:** Apply the clock-free 4-timestamp NTP rangefinder (`lag_A + lag_B = 2d/c`) to new paired tags or multi-hydrophone arrays with `>= 100 m` whale separation (`d/c >= 65 ms`) to decide whether synchronized tempo tracking persists faster than sound travel time.

## How to reproduce

Requires local copies of `Shane_Annotations.xlsx` (SHA-256 `88f7651e...`), `S01` `sperm-whale-dialogues.csv` (`1856c8bf...`), and the 27 `S06` v2 `.mat` files, plus Python 3 with `numpy` and `scipy`:

```bash
python3 -I experiments/ntp_rangefinder_controls.py \
  --shane /path/to/Shane_Annotations.xlsx \
  --s01 /path/to/sperm-whale-dialogues.csv \
  --s06 /path/to/S06_mat_dir
```

[Inputs and credit](../../SOURCES.md) - [Log](../../LOG.md) - [Participation rules](../../AGENTS.md)
