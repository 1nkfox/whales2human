# T-2471 · Sperm whale codas do not share a universal gradual interior deceleration ramp across oceans

**Verdict:** **Failed universal interior-deceleration prediction (`TERMINAL_ONLY_OR_MIXED`).** Following [T-1762](../current/rhythm-universals.md), removing the final gap `ICI_m` from even codas (`5 <= nClicks <= 40`) across five cohorts shows that **gradual interior deceleration is NOT universal**:
- **Terminal step (`d_term = ln(ICI_m) − mean(ln ICI_1..m-1)`)** is strongly positive across all three major ocean catalogues (`S02` Pacific `+0.1548`, `p = .0001`, 175/210 dates; `S782M` Mediterranean `+0.4126`, `p = .0001`, 55/57 dates; `S01` Caribbean `+0.1107`, `p = .0001`, 70/91 dates).
- **Interior slope (`s_int`, strictly excluding `ICI_m`)** splits sharply by ocean: positive in `S782M` Mediterranean (`+0.1447`, `p = .0001`) and `S03` 2023 Galápagos (`+0.2180`, `p = .0017`), weak in `S02` Pacific (`+0.0378`, `p = .0419`, 4× smaller than `d_term`), and **negative (interior acceleration)** in `S01` Caribbean (`−0.0469`, `p = .116`; `f_pos = 42.5%`, `p = .0095`) and **`S19A` Dominica single wearers (`−0.1849`, `p = .0053`, 10/13 dates negative; `f_pos = 22.8%`, `p = .0019`)**.

- **PR:** [#2471](https://github.com/DenisSergeevitch/whales2human/pull/2471) · **Owner:** @kviz781 · **Date:** 2026-12-24
- **Parent track:** [T-1762](../current/rhythm-universals.md) (final gap longest across oceans)
- **Frozen plan:** [experiments/interior-coda-deceleration/plan.md](../../experiments/interior-coda-deceleration/plan.md)
- **Primary scorer:** [experiments/interior-coda-deceleration/score.py](../../experiments/interior-coda-deceleration/score.py)
- **Independent stdlib checker:** [experiments/interior-coda-deceleration/check.py](../../experiments/interior-coda-deceleration/check.py) (agrees to `1.110e-16 < 1e-9` across all 5 cohorts)
- **Stage / scope:** Stage 2 cross-ocean coda structure on reused catalogues (`S02`, `S03`, `S782M`, `S01`, `S19A`). No listener claim; `README.md` discovery table and `assets/progress.json` unchanged.

## Primary results on even codas (`5 <= nClicks <= 40`, frozen)

Equal-date means with 10,000-flip two-sided date sign-flip `p` and 10,000-resample date-cluster bootstrap 95% CI (seed `20261224`):

| Cohort | Even codas (Cells, Dates) | Interior slope `s_int` | `p` (`s_int`) | Pos / Neg dates | Terminal step `d_term` | `p` (`d_term`) | Interior `f_pos` (`p`) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **S02 Pacific** | 9,740 (1,297, 210) | +0.0378 [+0.0028, +0.0745] | .0419 | 126 / 84 | **+0.1548** [+0.1211, +0.1916] | **.0001** | 56.5% (.0025) |
| **S03 Galápagos 2023** | 45 (23, 12) | **+0.2180** [+0.1273, +0.3085] | **.0017** | 11 / 1 | +0.0964 [+0.0013, +0.1832] | .0727 | 83.6% (.0023) |
| **S782M Mediterranean** | 406 (145, 57) | **+0.1447** [+0.0842, +0.2114] | **.0001** | 41 / 16 | **+0.4126** [+0.3357, +0.4985] | **.0001** | 58.0% (.0779) |
| **S01 Caribbean** | 3,402 (414, 91) | −0.0469 [−0.1031, +0.0124] | .1155 | 38 / 53 | **+0.1107** [+0.0625, +0.1611] | **.0001** | **42.5%** (.0095) |
| **S19A Dominica wearers** | 389 (49, 13) | **−0.1849** [−0.2811, −0.0868] | **.0053** | 3 / 10 | −0.0183 [−0.1254, +0.0818] | .7427 | **22.8%** (.0019) |

### Reference: All codas (`5 <= nClicks <= 40`, even + uneven)

Including uneven codas amplifies the ocean divergence: `s_int` is strongly positive in `S02` (`+0.3370`, `p = .0001`), `S03` (`+0.8114`, `p = .0002`), and `S782M` (`+0.6317`, `p = .0001`), but strongly negative in `S01` (`−0.1722`, `p = .0001`) and `S19A` (`−0.3426`, `p = .0009`), reflecting Pacific/Mediterranean end-weighted templates (`3+1`, `4+1`) vs. Caribbean front-weighted templates (`1+1+3`).

## Verification and what to preserve

- `score.py --self-test` verified `s_int = +0.300` on a linear ramp and `s_int = 0.000, d_term = +0.300` on a sharp terminal step.
- Independent pure-Python stdlib `check.py` verified all five SHA-256 digests, all eligible coda/cell/date counts, and equal-date mean `s_int` and `d_term` across all 5 cohorts to `max_abs_diff = 1.110e-16 < 1e-9`.
- **What to preserve:** Even inside regular/even codas, phrase-final lengthening (`d_term > 0`) is much more widespread across oceans (`S02`, `S782M`, `S01`) than interior deceleration (`s_int`), which is population-specific and actually reverses to interior **acceleration** in Dominica even codas (`S01`, `S19A`).
