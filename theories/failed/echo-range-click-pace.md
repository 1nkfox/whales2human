# T-2580 · Smoothed seafloor-distance trace, click pace, and exploratory pitch mediation (`S744A`)

**Verdict: `CONFOUNDED_DIVE_PHASE`** (full-dive seafloor-trace forecast `+5.10%` is largely matched by a `+50`-click future placebo `+4.79%` and collapses by 94% to `+0.30%`, `p = 0.1721` in the near-bottom guard `<= 0.30 s`; post hoc causal last-observed-return check gives `+4.78%` overall and `+0.19%`, `p = 0.2279` near bottom; secondary P2 pitch analysis is exploratory on 1 whale) · Stage 3 (single-whale acoustic-kinematic mechanism, `N = 1`, `24` dives) · [Frozen plan](../../experiments/echo-range-click-pace/plan.md) (`e7e97efef`, committed and pushed before scoring) · [PR #2580](https://github.com/DenisSergeevitch/whales2human/pull/2580)

## Question and interpolation disclosure

Using `bottom_dist` (a seafloor two-way travel-time trace in seconds), prey-echo counts and max ranges (`echo_per_click`, `echo_max_dist`), and body pitch (`pitch_per_click`) in [S744A](../../SOURCES.md#s744a-azores-click-trains) (`sw17_196a_data.mat`, `27` dives, `24` with seafloor traces):

- **Interpolation disclosure (deviation from plan premise):** The frozen plan described `bottom_dist` as a direct per-click, strictly pre-click floor echo. Inspection showed that only `4,160 / 76,558` eligible clicks (`5.43%`) sit at a marked floor-return knot at click `i-1`; the remaining ~95% are piecewise-linearly interpolated in time between sparse marks (so most unmarked `bottom_dist[i-1]` values depend on a future mark after click `i`). Conclusions for P1a therefore apply strictly to this smoothed seafloor-distance trace, supplemented by a post hoc causal last-observed-return check (`<= 30 s`) that uses only floor returns already received before click `i`.
- **Verdict alignment:** In the initial run, `score.py` coded `CONFOUNDED_DIVE_PHASE` as requiring `near_guard["dmse"] <= 0` and printed `NOT_SUPPORTED`. Because `plan.md` Section 4 specifies `CONFOUNDED_DIVE_PHASE` when P1a passes (`+5.10%`, `p = 0.00010`) but collapses in the near-bottom guard (`+0.30%`, `p = 0.1721`), `score.py` has been aligned with the plan's rule (`CONFOUNDED_DIVE_PHASE`).

## Result

**Primary verdict: `CONFOUNDED_DIVE_PHASE`.** Across `76,558` non-buzz regular search clicks (`ICI` in `[0.25, 2.50] s`) on `24` dives, adding `bottom_dist[i-1]` and `d_bot_prev` from the smoothed trace yields a `+5.10%` full-dive LODO MSE reduction (`22/24` dives, `p = 0.00010`, circular-shift `p_shift = 0.0020`), **but ~85% of that gain is reproduced by a strictly-future `+50`-click placebo (`+4.79%` vs `+5.62%` matched past) and the gain collapses by 94% to `+0.30%` (`p = 0.1721`) inside the frozen near-bottom guard (`bottom_dist <= 0.30 s`)**. A post hoc causal version using only the last marked floor return already heard before click `i` (within `30 s`) gives the same result (`+4.78%` overall; `+0.19%`, `p = 0.2279` near bottom). Detected prey echoes (**P1b**) add `+0.02%` (`p = 0.3587`).

| Test | Clicks (`dives`) | `MSE0` | `MSE1` | `dMSE` | Rel. gain (95% dive-boot CI) | Dive sign-flip `p` | Dives improved |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| **P1a** full-dive smoothed seafloor trace | `76,558` (`24`) | `0.021878` | `0.020762` | `+0.001116` | `+5.10%` (`[+3.56%, +7.09%]`) | `0.00010` | `22 / 24` |
| Circular-shift null (`500` shifts) | `76,558` (`24`) | — | — | med `+0.000097` | `p95 = +0.000172` | `p_shift = 0.0020` | — |
| Matched past (`+50` subset) | `73,472` (`24`) | `0.021805` | `0.020580` | `+0.001225` | `+5.62%` (`[+3.41%, +8.65%]`) | `0.00010` | `22 / 24` |
| **Strictly-future `+50` placebo** | `73,472` (`24`) | `0.021805` | `0.020760` | `+0.001045` | `+4.79%` (`[+2.80%, +7.38%]`) | `0.00010` | `23 / 24` |
| **Near-bottom guard (`<= 0.30 s`)** | `58,209` (`22`) | `0.020495` | `0.020433` | `+0.000062` | `+0.30%` (`[−0.28%, +0.87%]`) | `0.17208` | `16 / 22` |
| Planned half-dive LODO: lower half (`<= med`) | `38,250` (`24`) | `0.023596` | `0.022619` | `+0.000977` | `+4.14%` | `0.10879` | — |
| Planned half-dive LODO: upper half (`> med`) | `38,241` (`24`) | `0.020390` | `0.019138` | `+0.001252` | `+6.14%` | `0.00010` | — |
| **Post hoc causal last-return (`<= 30 s`), all** | `75,980` (`24`) | — | — | `+0.001048` | `+4.78%` | `0.00010` | — |
| **Post hoc causal last-return (`<= 30 s`), near (`<= 0.30 s`)** | `58,013` (`22`) | — | — | `+0.000039` | `+0.19%` | `0.22788` | — |
| **P1b** prey echo (`echo_max_dist`, count) | `19,233` (`22`) | `0.010474` | `0.010472` | `+0.000002` | `+0.02%` (`[−0.10%, +0.12%]`) | `0.35866` | `12 / 22` |

### P2 · Exploratory pitch-to-ICI mediation (`76,491` clicks, `24` dives)

This secondary check reuses `sw17_196a` (already analyzed in [T-1793](../current/click-stroke.md)) and tests overall click pitch rather than swimming strokes; it is strictly **exploratory**. Splitting each dive at its median `bottom_dist` (which ranges from `0.12 s` to `0.60 s` across dives) divides each dive into a lower half (`<= median`) and an upper half (`> median`), not strictly midwater.

| Pitch-to-`ln(ICI)` slope (per `+10 deg` nose-up) | Mean across `24` dives | Positive dives | Sign-flip `p` |
| --- | ---: | ---: | ---: |
| Raw within-dive slope `beta_pitch_raw` | `+0.00231` | `15 / 24` | `0.26377` |
| Controlled for `bottom_dist[i]` (`beta_pitch_ctrl`, full dive) | `+0.01653` | `21 / 24` | `0.00030` |
| Lower half (`bottom_dist <= dive median`), raw | `+0.02635` | — | — |
| Upper half (`bottom_dist > dive median`), raw | `−0.00686` | — | `lower − upper` raw: `0.00010` |
| **Lower half, controlled for `bottom_dist[i]`** | **`+0.02512`** | **`22 / 24`** | — |
| **Upper half, controlled for `bottom_dist[i]`** | **`+0.01416`** | **`20 / 24`** | — |

- Controlling for `bottom_dist[i]` does **not** attenuate the nose-up-to-longer-ICI slope (`attenuation = −616.6%`, `p = 1.0000`; `mean_beta_bot = +1.0104 / s`). Moreover, once `bottom_dist[i]` is controlled *inside each half*, the pitch slope is **positive in both halves** (`+0.02512` in `22/24` dives in the lower half; `+0.01416` in `20/24` dives in the upper half) — the raw negative upper-half slope (`−0.00686`) is a descent-geometry artifact of pooling unadjusted depths.

## Scope, limits, and next evidence

- **Single-whale scope (`N = 1`, `24` dives) and smoothed trace:** `S744A` is one Azores sperm whale (`sw17_196a`) and `bottom_dist` is piecewise-linearly interpolated between sparse floor marks (`5.43%` marked at `i-1`). Both the smoothed trace (`+0.30%`, `p = 0.1721`) and the post hoc causal last-return check (`+0.19%`, `p = 0.2279`) fail to improve next-click pace forecasts near the seafloor, and prey echoes add `+0.02%` (`p = 0.3587`).
- **Next evidence:** Multi-whale DTAG datasets (`>= 10` whales) with simultaneous raw audio (measuring uninterpolated beam slant-range floor echoes per click) and 3D orientation to separate slant-range reflections from stroke mechanics ([T-1793](../current/click-stroke.md)).

## Verification

- `experiments/echo-range-click-pace/score.py --self-test`: passed (`dMSE = +0.002411`, `+49.6%`, `p = 0.00010`, `24/24` dives on a planted echo-to-ICI signal).
- `experiments/echo-range-click-pace/check.py` (independent zero-shared-code pure-Python stdlib implementation, using `scipy.io.loadmat` strictly for `.mat` I/O): `INDEPENDENT_CHECK PASS (n=76558, dives=24, max_abs_diff=1.457e-16 < 1e-9 across P1a, near-bottom guard, and P2)`.
