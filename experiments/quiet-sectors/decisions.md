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
