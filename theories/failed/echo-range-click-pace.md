# T-2580 · Acoustic echo range, click pace, and pitch mediation (`S744A`)

**Verdict: `NOT_SUPPORTED`** (primary near-bottom echo-tracking forecast failed frozen guard; secondary pitch-regime split confirms `T-1793` near-bottom vs midwater contrast on 1 whale) · Stage 3 (single-whale acoustic-kinematic mechanism, `N = 1`, `24` dives) · [Frozen plan](../../experiments/echo-range-click-pace/plan.md) (`e7e97efef`, committed and pushed before scoring) · [PR #2580](https://github.com/DenisSergeevitch/whales2human/pull/2580)

## Question

Using direct per-click seafloor echo two-way travel times (`bottom_dist`), prey-echo counts and max ranges (`echo_per_click`, `echo_max_dist`), and body pitch (`pitch_per_click`) in [S744A](../../SOURCES.md#s744a-azores-click-trains) (`sw17_196a_data.mat`, `27` dives, `24` with seafloor echoes):

1. **P1a (Seafloor echo forecast):** Does strictly pre-click seafloor echo range (`bottom_dist[i-1]`, `d_bot_prev`) improve leave-one-dive-out (LODO) ridge forecasts of the next regular click interval `ln(ICI[i])` beyond own pace history and body pitch, and does that gain survive a strictly-future `+50`-click placebo and a near-bottom foraging guard (`bottom_dist <= 0.30 s`, removing gross descent/ascent depth trends)?
2. **P1b (Prey-echo tracking):** On clicks with detected prey echoes (`echo_per_click[i-1] > 0`), do `echo_max_dist[i-1]` and `echo_per_click[i-1]` improve LODO forecasts beyond own pace, pitch, and seafloor range?
3. **P2 (Pitch-to-ICI mediation, [T-1793](../current/click-stroke.md)):** Does controlling for `bottom_dist[i]` attenuate the whale's nose-up-to-longer-ICI slope, and does the pitch-to-ICI tie vanish in midwater?

## Result

**Primary verdict: `NOT_SUPPORTED`.** Across `76,558` non-buzz regular search clicks (`ICI` in `[0.25, 2.50] s`) on `24` dives, adding `bottom_dist[i-1]` and `d_bot_prev` yields a large full-dive LODO MSE reduction (`+5.10%`, `22/24` dives, `p = 0.00010`, circular-shift `p_shift = 0.0020`), **but ~85% of that gain is reproduced by a strictly-future `+50`-click placebo (`+4.79%` vs `+5.62%` matched past) and the gain collapses by 94% to `+0.30%` (`p = 0.1721`) inside the frozen near-bottom foraging guard (`bottom_dist <= 0.30 s`)**. Detected prey echoes (**P1b**) add `+0.02%` (`p = 0.3587`).

| Test | Clicks (`dives`) | `MSE0` | `MSE1` | `dMSE` | Rel. gain (95% dive-boot CI) | Dive sign-flip `p` | Dives improved |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **P1a** full-dive seafloor echo | `76,558` (`24`) | `0.021878` | `0.020762` | `+0.001116` | `+5.10%` (`[+3.56%, +7.09%]`) | `0.00010` | `22 / 24` |
| Circular-shift null (`500` shifts) | `76,558` (`24`) | — | — | med `+0.000097` | `p95 = +0.000172` | `p_shift = 0.0020` | — |
| Matched past (`+50` subset) | `73,472` (`24`) | `0.021805` | `0.020580` | `+0.001225` | `+5.62%` (`[+3.41%, +8.65%]`) | `0.00010` | `22 / 24` |
| **Strictly-future `+50` placebo** | `73,472` (`24`) | `0.021805` | `0.020760` | `+0.001045` | `+4.79%` (`[+2.80%, +7.38%]`) | `0.00010` | `23 / 24` |
| **Near-bottom guard (`<= 0.30 s`)** | `58,209` (`22`) | `0.020495` | `0.020433` | `+0.000062` | `+0.30%` (`[−0.28%, +0.87%]`) | `0.17208` | `16 / 22` |
| **P1b** prey echo (`echo_max_dist`, count) | `19,233` (`22`) | `0.010474` | `0.010472` | `+0.000002` | `+0.02%` (`[−0.10%, +0.12%]`) | `0.35866` | `12 / 22` |

### P2 · Pitch-to-ICI mediation and near-bottom vs midwater contrast (`76,491` clicks, `24` dives)

Controlling for `bottom_dist[i]` does **not** attenuate the nose-up-to-longer-ICI slope (`T-1793`) — instead, it **unmasks** it (suppressor effect from descent geometry, where the whale pitches steeply nose-down while high above the seafloor):

| Pitch-to-`ln(ICI)` slope (per `+10 deg` nose-up) | Mean across `24` dives | Positive dives | Sign-flip `p` |
| --- | ---: | ---: | ---: |
| Raw within-dive slope `beta_pitch_raw` | `+0.00231` | `15 / 24` | `0.26377` |
| Controlled for `bottom_dist[i]` (`beta_pitch_ctrl`) | `+0.01653` | `21 / 24` | `0.00030` |
| Near-bottom half (`bottom_dist <= dive median`) | `+0.02635` | — | — |
| Midwater half (`bottom_dist > dive median`) | `−0.00686` | — | `near − mid`: `0.00010` |

- Within-dive `bottom_dist` slope in the controlled regression: `mean_beta_bot = +1.0104` per second of seafloor two-way travel time.
- Attenuation fraction: `−616.6%` (`p_atten = 1.0000`) — controlling for vertical seafloor range strengthens rather than removes the pitch-to-ICI slope, while splitting by seafloor proximity confirms `T-1793`'s regime prediction: the nose-up -> longer-gap link is strong near the seafloor (`+0.02635` per `10 deg`) and reverses in midwater (`−0.00686`, `p = 0.00010`).

## Scope, limits, and next evidence

- **Single-whale scope (`N = 1`, `24` dives):** `S744A` is one Azores sperm whale (`sw17_196a`). The null near-bottom echo-range forecast (`+0.30%`, `p = 0.1721`) and null prey-echo forecast (`+0.02%`, `p = 0.3587`) show that once click-pace persistence (`ln ICI[i-1]`, `d ln ICI`) and body pitch are included, per-click echo distance adds negligible next-click predictive power during bottom foraging; the `+5.10%` full-dive gain is a slow descent-phase trend.
- **Next evidence:** Multi-whale DTAG datasets with simultaneous raw audio (for direct slant-range floor echoes along the whale's acoustic beam, not just vertical `bottom_dist`) and 3D orientation across `>= 10` whales to test whether near-bottom pitch-to-ICI coupling is driven by slant-range seafloor reflections or swimming-stroke mechanics ([T-1793](../current/click-stroke.md)).

## Verification

- `experiments/echo-range-click-pace/score.py --self-test`: passed (`dMSE = +0.002411`, `+49.6%`, `p = 0.00010`, `24/24` dives on a planted echo-to-ICI signal).
- `experiments/echo-range-click-pace/check.py` (independent zero-shared-code pure-Python stdlib implementation, using `scipy.io.loadmat` strictly for `.mat` I/O): `INDEPENDENT_CHECK PASS (n=76558, dives=24, max_abs_diff=1.457e-16 < 1e-9 across P1a, near-bottom guard, and P2)`.
