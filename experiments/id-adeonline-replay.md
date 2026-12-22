# T-1570 replay and provenance

Use the [ADEON four-channel archive](../SOURCES.md#sadeon-adeon-4-channel-bottom-lander-acoustic-archive)
from UNH and JASCO at NOAA NCEI, [DOI](https://doi.org/10.25921/0ysj-0c90).
Use the 26 evaluation files, one per date from the existing
[manifest](adeon-listener.sha256). The seven development files and hourly
tables are unnecessary. No audio or conditionally inferred labels are
distributed here. The recordings were studied in #1060 and #1435.

Place each original FLAC directly under ../inputs/ADEON. File URLs follow
the [#1060 plan](adeon-listener-plan.md) with station and recorder in
lowercase, basename unchanged. For example, the first recording is
[29 November 2018 at BLE](https://storage.googleapis.com/noaa-passive-bioacoustic/adeon/audio/ble/adeon_ble_amar384.1-2-3-4.16/audio/AMAR384.20181129T070618Z.flac).
BLE uses amar384 and amar705. SAV uses amar509 and amar679.

Run from repository root with Python 3.11, NumPy 2.3.5, SciPy 1.17.1
and SoundFile. The extractor reads each file twice so the 26 files need
not fit in RAM. The first pass collects calibration clicks per recorder.
Only the second pass constructs the reference tracks and feature arrays.

```sh
export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
python3 -IB experiments/id_adeonline_extract.py ../inputs/ADEON ../inputs/adeonline-data
python3 -IB experiments/id_adeonline_check.py ../inputs/adeonline-data
python3 -IB experiments/id_adeonline.py ../inputs/adeonline-data
```

Append recorder names such as amar384 to the first command to rerun whole
deployments. Regenerate all four before analysis. The extractor checks
the two parent script hashes and FLAC hashes. The independent history
scan checks all candidates including those with no valid answer, not
just the retained dates. Arrays use seconds, zero-based indices and
track numbers local to each file.

## How inputs enter the decision

1. [#1060](adeon_listener.py) supplies coherent detections, geometry,
   3D inversion, grouping and the species screen. Follow the initial
   all_sw construction in [#1435](adeon_attribution.py). The track
   direction is unavailable to the mono scorer. Calibration is pooled
   within recorder. The stations share no calibration recordings.
2. Keep the two most recently heard distinct track labels. Use each
   track's two latest marks. Test their ages before reading the query
   label. Store candidates in most recent first order. Never skip a
   newer short history to substitute a longer one. No pair selection
   by angle, target membership or multipath relationship.
3. Pair features are 13 timing terms, two log level differences and five
   spectral distances. These reuse the parent’s timing tracker and
   channel-one windows around the supplied instants. Level and spectral
   measurements extend 4 ms past a mark. The parent uses offline
   filtering. The reference stream itself depends on future samples,
   multi-channel coherence and acoustic screening. It is not a live system.
4. Each qualifying date contributes equal training weight. The four
   comparisons per closed query include two positive and two negative
   pairs. Neither cases are excluded from fitting. The fitted probabilities
   serve as scores with no calibration claim. Disjoint decisions reserve
   all five marks greedily before checking target membership. The swap
   control exchanges spectral distances only and can disturb their
   association with level.
