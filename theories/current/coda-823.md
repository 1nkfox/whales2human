# T-823 · Locating a hidden third mark

@weals-theater with OpenAI Codex · 2026-12-22 · [#823](https://github.com/DenisSergeevitch/whales2human/pull/823) · [Original plan](https://github.com/weals-theater/whales2human/blob/9b4c4a405a2616453fca90fc722627b155848036/experiments/pulsegap-plan.md) · [Replay](../../experiments/README.md#t-823-locating-a-hidden-third-mark)

**Given clicks two and four, can waveform similarity recover the deleted third annotation?** On 485 and 128 gaps, a candidate list covered 98.15% and 95.24% vs 48.18% and 41.96% for a sparser grid. Bilateral selection hit 83.85% and 86.92% vs 82.45% and 88.00% with the left flank alone. Only the coverage gate passed. List density can explain it.

## Scope and decisions

[S04](../../SOURCES.md#s04-may-recordings) by Gubnitsky, Mevorach, Gero, Gruber & Diamant (2025), with fieldwork by DSWP and CETI, 2018 May launch inventory. 27 paired launch FLAC and XLS files on 20 and 23 May 2018, first worksheets and mono samples. Both dates reused. No separate data license established. Use the original links and keep inputs outside the repository.

Hide only mark three in a row of at least five. The test knows a deletion occurred and sees later marks. Earlier work covered level matching (#716), extrapolation (#283), libraries (#780) and timing interpolation (#1022). Here the search uses the actual waveform between visible neighbors.

Take the 27 launch pairs only. Exclude the other overlapping views sw140b_Coda_19, _21 and _26. Verify both SHA-256 manifests, decode mono at 60 kHz and round worksheet times to samples. The two dates each contain several clips of potentially recurring animals and paths. The file count is a measure of coverage. It does not establish independent encounters. Use all annotation roles, including blank or uncertain roles. Existing research on these files and a support audit preceded scoring. No thresholds changed after outcomes.

Search from mark 2 + 15 ms to mark 4 − 15 ms inclusive. Of 499/586 and 131/172 rows with ≥5 marks, 11 and 3 had less than 40 ms to search. No remaining rows failed hidden-mark containment, ±3 ms flank coverage, nonzero flank norms or the two-candidate minimum. The remaining 488 and 128 gaps include 174 and 21 with another row’s mark in the interval. For the main comparison keep files with ≥4 eligible rows, leaving 485 gaps in 16 files on May 20 and 128 in 9 on May 23. Retain at least four files and 30 cases per date. Give rows equal weight inside files and files equal weight per date.

H1 takes the earliest maximum absolute deviation from each 4 ms bin mean, including the final short bin. Process peaks by decreasing strength with chronological ties. Reject within 2 ms of any accepted peak. Require a candidate within ±2 ms of the supplied hidden time. Grid control starts at 4 ms then steps by 8 ms.

H2 centers flanks by maximal absolute deviation within ±2 ms. Demean and normalize 121-sample pulses. Use the maximum absolute correlation over ±15 samples of lag with full energy retained in the denominator and zero score for zero norm. Maximize the weaker flank similarity. H3 penalizes this score by absolute distance in fractional position across marks 2–4 from gap 1 divided by gaps 1 plus 4. Controls use no penalty, a penalty around the midpoint and nearest predicted fraction alone. Candidate ties favor the earliest. H4 selects the top half per file rounded down by first-minus-second bilateral score or by best score alone, earliest row first. Compare both to H2 on all rows.

## Evidence

| Test | May 20 hit % vs rivals | May 23 hit % vs rivals | Required |
| --- | --- | --- | --- |
| H1 list coverage | 98.15 vs 48.18 grid | 95.24 vs 41.96 | 90% and +40 points |
| H2 bilateral | 83.85 vs 82.45 left, 78.09 largest | 86.92 vs 88.00, 90.56 | 65% and +5 over both |
| H3 adjusted | 87.07 vs 83.85 bilateral, 83.31 midpoint, 15.95 nearest | 88.05 vs 86.92, 85.88, 16.41 | +5 over all three |
| H4 margin | 95.61 vs 83.85 all, 97.55 best | 97.30 vs 86.92, 100 | 80% and +10, +5 respectively |

H4 selected 239 and 62 rows. Omit one file at a time. H1 gains range 48.54–51.08 and 49.94–56.37 percentage points. H2 gains over left range .66–1.83 and −1.81 to .57. H3 gains over H2 range 1.44–3.44 and −.30 to 2.16. H4 trails selection by best score by 1.12–2.90 and 1.25–3.04 points. Including the small file with three eligible rows gives May 20 rates 98.26, 84.80, 87.83 and 95.87% and changes no decision.

Freeze selections before checking other annotations. Without and with another row’s mark, May 20 rates for H1/H2/H3 are 97.88/86.79/89.51% on 311 gaps vs 97.68/78.81/81.92% on 174. May 23 yields 96.21/89.34/89.93% on 107 vs 85/52.5/55% on 21. H4 yields 95.84 vs 94.61% and 98.41 vs 87.50%. H4 strata require both selections to contribute within file, leaving only six margin-selected cases in two files for crowded May 23. These strata are descriptive.

The list misses sw140a_Coda_2 worksheet row 3 even though H4 selects it. H2 and H3 miss sw140a_Coda_15 row 2 and sw143a_Coda_2 row 6. On May 23 the list misses sw143a_Coda_4 row 4 and a high-margin choice misses sw143a_Coda_5 row 8. Rows include the header.

## Check and limits

An independent script uses integer-scaled bin scores, a suppression mask and zero-padded sliding dot products. Both implementations agree on all primary and control means to seven decimals.

This concerns sampled waveforms and worksheet marks only. Clipping, propagation, processing and how annotators place marks remain alternatives. Neither recording day is fresh. There is no inference of caller, listener, direct arrival, hearing, reply or meaning. Other annotations enter only the descriptive split. A 4 ms center grid with ±2 ms tolerance could cover a whole interval geometrically. The planned 8 ms grid leaves gaps. H1 cannot show acoustic discrimination. Missing marks do not establish silence.

**Next test.** On fresh clips compare lists matched for spacing, count and tolerance, then test a single choice against the stronger flank.
