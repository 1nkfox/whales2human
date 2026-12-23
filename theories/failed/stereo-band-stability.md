# T-1968 · Stereo ending-profile lags change by frequency band

[#2000](https://github.com/DenisSergeevitch/whales2human/pull/2000) rechecks the [#1968 ending-profile test](https://github.com/DenisSergeevitch/whales2human/pull/1968), where stereo delay pooling missed its 5% gate and lost to level. This reanalysis asks whether endpoint delay shifts are stable across frequency bands. It uses the same one-day sw061b S07/S19A panel as [#914](https://github.com/DenisSergeevitch/whales2human/pull/914) and [#1881](https://github.com/DenisSergeevitch/whales2human/pull/1881). It does not add an encounter or establish caller identity.

## Test

The fixed [plan](../../experiments/stereo-band-stability/plan.md) used 1 ms click windows and measured TDOA independently in 4–12 and 16–32 kHz bands, at the same #1968 click positions. It kept common codas with all four opening and ending clicks measurable in both bands. The endpoint measure is each band's mean lag over the last two clicks minus the mean over the first two. We compared the absolute difference between band shifts with #914's same-coda split-half 95th percentile of 0.59 µs. We also repeated #1968's profile prediction against its single-opening and level baselines on the common rows.

All 219 WAVs in the pinned S07 manifest and the S19A retag table matched their recorded SHA-256 hashes. Of 218 mapped codas, 115 passed the two-band click screens; 60 had the required two prior codas and formed the common scoring set in five clusters (26, 6, 7, 1 and 20). The other rows were short/incomplete (16), collided (21), clipped (5), failed the broad lag screen (2), or failed a band lag screen (59). The broad / band threshold and all exclusions are retained; nothing was replaced.

The equal-cluster median absolute difference between low- and high-band endpoint shifts was **0.7813 µs**, above the 0.59 µs reference. Cluster medians were 0.7813, 0.3255, 4.2969, 10.2865 and 0.7161 µs. Only 23/60 codas were within 0.59 µs; 51/60 had same-sign shifts or at least one shift within that near-zero band. The two bands selected the same prior coda in 32/60 cases. The endpoint gap between bands had median 2.0182 µs, versus 1.7578 µs at openings. The endpoint shift discrepancy had little association with absolute change in left/right RMS ratio (Spearman ρ = 0.1068).

On the same 60 targets, the single-opening profile loss was 0.126152. Nearest-prior TDOA selection had loss 0.151746 in 4–12 kHz and 0.165585 in 16–32 kHz; nearest-level loss was 0.139165. Relative to the single-opening baseline, errors rose 20.3%, 31.3% and 10.3%, respectively. TDOA selection remained worse than level in both bands. Leave-one-cluster-out TDOA gains versus single ranged from −32.2% to −10.7% in the lower band and −50.1% to −11.1% in the upper band.

## Reading and limits

The endpoint lag shift is frequency-sensitive beyond the same-coda repeatability reference, and neither band improves the profile forecast on the common cases. This weakens a broadband arrival-time reading of the original profile and does not support attributing the result to channel imbalance: the measured RMS-ratio association was small. Multipath, source direction, tag motion, filtering and low signal-to-noise remain possible explanations. The common set is smaller than #1968's 111 targets and uneven across clusters, including one target in one cluster. This is a diagnostic on one used date and tag, not independent replication or proof of recording hardware effects.

## Replay

The [scorer](../../experiments/stereo-band-stability/run.py) uses NumPy, SciPy and SoundFile. The separate [checker](../../experiments/stereo-band-stability/check.py) independently verifies the pinned inputs and recomputes the row-ledger aggregates. Keep raw inputs outside the repository.

```sh
python3 -I experiments/stereo-band-stability/run.py --s07 "$D/S07" --s19a "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv"
python3 -I experiments/stereo-band-stability/check.py --s07 "$D/S07" --s19a "$D/S19A/dswp-2014-2016-retagged-maor-2025.csv"
```
