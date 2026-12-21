# Can a waveform check recover the May 200 ms deadline?

@weals-theater with OpenAI Codex · 2026-12-21 · before searching

[W03](../discoveries/paired-starts.md) places b6's first click 194.58333 ms
after A6's first and 77.01667 ms before A6's second. This leaves only
5.41667 ms to the 200 ms bound for a regular opening in
[#491](https://github.com/DenisSergeevitch/whales2human/pull/491).
Can one locate the published event in the recording and does this smaller
margin survive alternative pulse choices? Distinct from [#139](https://github.com/DenisSergeevitch/whales2human/pull/139)
and [#77](https://github.com/DenisSergeevitch/whales2human/pull/77), which
left out May. The relative lags and original outcomes are known. Other
parts of the clip have been used including two triples in #545. Exploratory
timing audit on one excerpt, no new behavioral forecast or training data.

## Search

Use Gubnitsky et al. [S04](../SOURCES.md#s04-may-recordings)
sw140b_Coda_27 first worksheet and mono FLAC, original sample clock.
Use the six May rows of [paired-starts.csv](paired-starts.csv). For
each compute the onset triplet (earlier 1, later 1, earlier 2) relative
to earlier 1 in samples, rounding to nearest. For every worksheet click,
regardless of row or Focal, try it as each of these three anchors.
Require *both* other positions within ±2 ms of worksheet clicks for
a worksheet match. Count origins separated by >4 ms as different
locations (cluster adjacent candidate origins). List exact sample
matches separately. Only a unique location can support a reconstruction.

Search the audio even if a worksheet mark is missing. In ±2 ms about
each predicted position take the largest absolute deviation from
the window mean. Require all three peak/background ratios ≥5, using
SD in [−20,−5) ms as in T-202, and each peak ≥.01 of full scale.
Count clipping (absolute amplitude ≥.999). Report the number of
locations and the best minimum ratio. Repeat with ±5 ms, and with
the later onset displaced by ±20 and ±40 ms holding earlier 2 fixed,
to challenge uniqueness. This search conditions on the reported
lags, so a hit alone cannot verify them.

## Decision

For A6/b6 require exactly one worksheet location with three audio
peaks passing the ±2 ms screen and no clipping for a clean replay.
If this fails, leave that rule unresolved or rejected as appropriate
and report all compatible locations. For these locations take the
candidate minimizing maximum worksheet error, breaking ties by sum
of errors then earliest origin. Compare measured arrival order and
the 200 ms bound after recentering on the ±2 and ±5 ms peaks.
Report the worst independent ±e sample perturbation that still
preserves each inequality. Any counterexample at a selected peak
defeats robustness to that measurement. Any displaced hit weakens
an audio-only identification. Check the counts independently.

An absolute pulse time on one sensor cannot assign an animal, distinguish
direct arrival from echo or prove reception. The original track split
is a premise. No reassignment from fitting its own published lags.
