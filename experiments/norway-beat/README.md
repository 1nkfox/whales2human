# Verifiable derived tables for the S09 Norway click-beat replication

Derived from [S09 WhaleSonic](../../SOURCES.md#s09-whalesonic): **Jörg Rychen, Arvid Berg, Jerome Cohen, Isabel Driscoll, Alexander Eckerle, Valeria Falletta, Olga Filatova, Lena Gies, Pascale Hatt, Adrian Hiss, Franziska Krimmer, Corinna Lorenz, Joseph Mine, Charlotte Mommsen, Florian Schmidt, Rik Ubaghs, Kaja Wierucka and Richard Hahnloser**, *WhaleSonic, hydrophone array recordings of cetaceans in northern Norway, 2023–2024*, ETH Zurich (2026), DOI [`10.3929/ethz-b-000722140`](https://doi.org/10.3929/ethz-b-000722140), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Shared under CC BY 4.0 with attribution to the WhaleSonic team. No raw audio, HDF5 slices, click times or coordinates are included.

## Files

- `pair-minutes.csv` — One row per scored beat pair-minute across the six held-out encounters (`2,601` rows; 62 echo-copy pairs excluded as specified in [`norway-beat-plan.md`](../norway-beat-plan.md)):
  - `encounter`: UTC date (`2023-12-01`, `2023-12-19`, `2023-12-24`, `2023-12-29`, `2024-01-01`, `2024-01-11`)
  - `minute`: 60 s window index from recording start
  - `track_a`, `track_b`: local 3D Kalman track indices within the encounter
  - `n_changes`: number of qualified adjacent log-interval changes of `B` in the window (`>= 15`)
  - `gap_samples`: mean 3D tetrahedral direction separation `||v_A - v_B||` in 100 kHz samples (`>= 5.0`)
  - `score`: `|X'e|^2 / u^2` (ms^-2)
  - `expected`: lag-0..6 autocorrelation expectation `E[|X'e|^2] / u^2` (ms^-2)
  - `information`: Fisher weight `||XX'||^2 / u^4` (ms^-4)
  - Pooled or subset beat amplitude squared is `2 * sum(score - expected) / sum(information)` (ms^2).
- `shifts.csv` — All `999` shifted-time null draws (`seed = 20261222 + 0..998`, encounter moves of ±12..60 ten-second bins = 2–10 min):
  - `shift_idx`, `seed`, `move_<date>`
  - `beat_pooled`, `follow_pooled`, `converge_pooled`, `nearest_pooled`, `together_pooled`, `gain_pooled`
  - `beat_num_<date>` (`2 * sum(score - expected)` per encounter) and `beat_info_<date>` (`sum(information)` per encounter), enabling exact 999-shift null reconstruction for any subset of encounters (including leave-one-encounter-out without `2024-01-11`)
  - `beat_<date>`, `follow_<date>`, `converge_<date>`

## Independent verification without audio

```sh
python3 -I experiments/norway_beat_check.py --from-tables
```

This recomputes every pooled and per-encounter beat estimate, information share (`2024-01-11`: 76.74%), 999-shift null mean/SD, p-value, 95% analytic upper bound (`1.75 ms` pooled; `3.58 ms` without `2024-01-11`), and concentration check directly from these two CSV files.
