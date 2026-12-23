# T-2121 · Decisions before scoring

**23 December 2026, after the plan and before localization.** The
[90 archive objects](audio.csv) cover all 72 expected recordings.
No file crosses midnight. Six early recordings use four mono files
each, including channel one of the CHB recording in the nested
`audio/audio/` folder. Use the complete recording from sample zero.
Record clipping on the decoded or upsampled 16 kHz signal supplied
to the detector. Test ranges are left closed and right open unless
the plan says otherwise. For noise take the 10 log10 of each second's
reference power plus 1e-20 inside the log as in T-2069. Retain the
parent's float32 peak time and SNR before promoting for subtraction.
Use the full relaxed list for possible echoes even outside the search
minute. The angle to a potential earlier reflection source is measured
from each candidate arrival. Apply the same veto in the outer band.

Every object passed the archive generation, byte count and MD5 checks.
We matched 12 SHA-256 values from T-1523, four MD5 values from T-1524
and two SHA-256 values from T-2038. These counts include one file on
both of the first two lists. We did not download the rest of the
59,833-recording parent screening set or verify its initial selection.

**23 December, before comparing the sectors.** Two full extractions
used NumPy 2.2.6 (Accelerate, warnings on matrix products) and 1.26.4
(OpenBLAS, no such warnings). All 235,370 strong and 382,197 relaxed
times and SNRs matched. The maximum absolute azimuth difference was
0.000211° and the maximum elevation difference was below 0.000007°.
Use 1.26.4 for the main replay and check decisions under 2.2.6.
The six mono-channel sets have a non-finite reference in a final
fragment shorter than 100 resampled samples, by construction in
`lander.detect`. Reject a run if such a value enters a noise comparison.
The timing guard requires a further check in the report. For any
early train subtract 5 s from its last-click lead over p for a lower
bound on its lead over A's final bin, allowing for binning alone.
The windows on their own do not guarantee a positive clock-error budget.

**23 December, first score.** The plan was pushed in 327956d6d and the
scorer in 9ba61f197. The second implementation checked every pairing,
sector, comparison, first quartet and exclusion using the localized
peaks. Both extractions gave identical [decisions](cases.csv) and
[estimates](results.txt). No non-finite reference entered a comparison.
There was one prior train among the 57 forward pairs, at line 1092
of the source table. With controls available, 1/52 against 1/7 of a
case expected. Net 3/182, date interval −0.00779 to +0.06079,
below the target 14/57. The reverse check gave 26/29. Retire the
planned size of detectable excess. Keep the question of actual silence
open. No thresholds or cases were changed.

**23 December, checks chosen after seeing the score.** The one
quartet fell on the opposite edge of B's sector to its first loud
arrivals. We saw a later cluster near the quartet's angle. Check
each of the six delays directly on this record. Compare all four
quiet peaks to the strong arrivals inside B's sector in the first
5 s, then to the first later active 5 s bin on the quartet's side.
Retain weak, disputed and multi-peak cases. A difference between
bearings can also be one moving source. This check cannot undo or
promote the original vote.

The 29 reverse cases test audible trains. To assess sensitivity to
faint ones, plant a known train in each of the 57 forward backgrounds,
**in memory only**, after resampling. Take the first four strong B
arrivals from [q,q+120) at least 0.25 s apart, with no searches for
cleaner templates. Copy all four channels from 3 ms before to 5 ms
after each peak. Taper the outer 1 ms at each end with a half cosine
(16 samples, endpoints included). Use the measured ratio of the
template's original peak power to its second's noise and scale the
whole snippet for nominal 10 dB above the destination second's noise
(near the one observed quartet). Use 16 dB as a loud check.
For a template at u and destination v multiply by
10^((noise(v) + target − noise(u) − SNR(u))/20), in dB.
The destination already contains sound. This sets **added** power,
not realized SNR.

Use p−55, p−35 and p−15 s plus 0.4 s to start, four arrivals 0.75 s
apart. Give each of the six combinations its own unmodified copy of
[p−70,p) before implanting. Repeat detection and search on this cut
with a local p of 70. Check no-implant cuts first. For each level
report both the fractions with a recovered train (all four peaks
within 4 ms of their planted times, passing the original train and
echo tests) and with any flag. Report separately the implants that
would have broken the empty-sector rule, a strong mark in B on
[p−65,p−5). Report clipping. Three placements in a pair are repeats.
A case with fewer than four distinct templates abstains. These are
selected waveforms placed in real backgrounds. They do not estimate
the distribution of natural source levels. Keep this diagnostic
separate from the decision above.
