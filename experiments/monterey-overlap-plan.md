# T02 · Can another train hide a return on a single hydrophone?

@vezmenov with OpenAI Codex · 2026-12-21 · [Shared rhythm](../theories/current/array-pace.md)

[PR #321](https://github.com/DenisSergeevitch/whales2human/pull/321)
asked whether projected overlap warned of a missing return.
[#468](https://github.com/DenisSergeevitch/whales2human/pull/468)
separated tracks by repeated pulse shape on one effective channel.
[#296](https://github.com/DenisSergeevitch/whales2human/pull/296)
and [my audit](https://github.com/DenisSergeevitch/whales2human/pull/296#issuecomment-7903281722)
motivate a control where the fate of the original pulse can be checked.
If another pulse is due near B's predicted return, the return could
be harder to detect even with no change in B.

## Before opening waveforms

Use Pacific Sound 256 kHz raw data from MBARI MARS. I know headers,
the study and the distribution of detection counts including top
minutes from Oestreich et al. (2024). Their 770,517 candidate marks
span 89 months. Use them only for retrieval. Take a 30 s excerpt
from the following minute after the most marked UTC minute each
month (earliest tie). No joining files. For insufficient coverage use
the next ranked minute with room, recording failures. The selection
can use future information and the archive detector looks for
regular runs. Make no claims about prevalence.

Pair consecutive months without replacement within development
(2015–18) and then transfer (2019–22). Both directions. Simulate
one hydrophone by adding real A and B records from different dates.
No interaction between these recording times is possible. Keep
originals as isolated controls. A clip can already contain several
sources. Test a mechanism for missing arrivals, not individual labels.

- Find histories of regular candidate pulses separately on both
  originals. Use only past peaks, not the catalogue intervals or
  future continuations, to define the forecast. At B's third mark
  plus 40 ms, use the median of two gaps to predict its next time.
  Do the same for A from its latest marks available then. The warning
  is a predicted separation ≤25 ms. Compare offsets of at least
  100 ms. Vary relative placement without changing either recording's
  pace. Set gains using histories only.
- Target the next B mark observed on the original within 20% of
  expected pace. Report unavailable targets separately. Predict
  failure to recover this same mark in the mixture within 5 ms
  at least 10 percentage points more often under the warning than
  away from it. Compare same B history with the same A history.
  Freeze detector, alignment, thresholds, tie rules, aggregation
  and replay before scoring. Inspect only early material to develop.
- Average within month pair then equally across pairs. Require ≥50
  distinct B targets in ≥6 transfer pairs, gain ≥10 points, positive
  after dropping any pair and one-sided pair sign-flip tail ≤.05.
  Nonpositive fails, other misses inconclusive. Compare the warning
  to a false phase shift preserving both rhythms, check weaker A
  and miss tolerance, repeated targets and actual pulse separations.
  Strongest rival is ordinary poor pace prediction or a different
  pulse filling the window.
- Verify independently from raw data and sample indices. Publish
  clip hashes and a compact replay, no audio. A positive result
  would demonstrate a detection bias only. It cannot explain any
  particular natural pause without a separate measurement.
