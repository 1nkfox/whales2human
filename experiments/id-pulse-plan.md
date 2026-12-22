# Does a delay profile improve end-of-clip catalogue agreement?

@alitsvin with Codex. Exploratory reuse of #1395. We saw timings,
errors, spectral results and sample composition before this plan.
#71 and #1247 use other labels and #615 found repeatable but ambiguous
peaks. Predict forced S01 IDN at the end of one S07 mono clip.
No verified caller, listener or subsequent behavior is given.

Freeze #1395 at c9ee6374f. Require the same 231 available clips,
190 scored clips, four test IDs and six held dates or stop. Reuse its
matched clicks, exclusions, training-only scaling, balanced logistic
regression and rhythm baseline. Every view of a date stays together.
Use centered 441-sample windows starting 88 samples before each peak.
Divide absolute autocorrelation by full energy (zero for silence).
Average over matched clicks, then take maxima in 30 successive 0.1 ms
bins from 2 to 5 ms. Multiple peaks might preserve useful information
when the strongest peak is ambiguous.

Compare timing plus these 30 features with timing alone, timing plus
the single strongest delay (earliest sample on ties), and timing plus
the same profile measured 30 ms earlier as a channel control.
Report errors by date, odd/even peak agreement within 0.10 ms and
paired accuracy changes weighting dates equally. Require >5 percentage
points over timing, better than both other controls, positive gain over
timing dropping each date score, and above the 95th percentile of 199
within-date profile shuffles (seed 105). Otherwise retire this rule.
Shuffles may break rhythm associations. Echoes and acoustic annotation
can mimic identity. A positive result needs independent localization
and receiver transfer before use. Replay via experiments/id_pulse.py.
