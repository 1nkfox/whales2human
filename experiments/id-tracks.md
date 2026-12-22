# T-1205 · Finding the same click sequence on a second recorder

@alitsvin with Codex · [#1205](https://github.com/DenisSergeevitch/whales2human/pull/1205) · [Frozen plan](id-tracks-plan.md) at `ced33b685` · [Replay](id_tracks.py)

**Exploratory result.** Searching raw audio for three peaks and requiring other
sequences to support a similar time offset recovered 12 worksheet matches
in 16 proposals. At equal coverage, choosing by peak strength alone recovered
10. The gain was one match in each window of one previously inspected day.
With unrestricted coverage the simpler rule recovered **more** matches, 14
in 25. This is a way to prioritize manual review of possible duplicate events.
No individual was identified.

## What was hidden

Use [S04](../SOURCES.md#s04-may-recordings), Gubnitsky, Mevorach, Gero,
Gruber and Diamant (2025), CETI and DSWP. The two simultaneous views on
20 May 2018 belong to one deployment pair. The overlapping b19 and b21
excerpts were deliberately omitted from the launch selection. We use them
as second views only. The other local May 20 clips lack established paired
windows and May 23 lacks a second local receiver. No date was reserved.

[Sensor shape](../theories/failed/sensor-shape.md) and a prior timing audit
already exposed the windows, offsets, focal conflicts, peak counts and 9
and 13 full links under a different gap rule. Here no training takes place.
The code locks all proposals before loading B worksheets. The search
receives only three A timestamps per eligible row and the complete B waveform.
The remaining A marks and all B marks are withheld from selection.
The B recording can contain the suffix and other calls, so this is offline
retrieval. It gives no online prediction of the next click. Worksheet support
depends partly on the prefix used for search. It is not independent truth.

[Two-tag timing](https://github.com/DenisSergeevitch/whales2human/pull/749)
and [array geometry](https://github.com/DenisSergeevitch/whales2human/pull/750)
leave the source unresolved. [T-729](../theories/current/interclick-floor.md)
examined background between known marks and [T-1140](../theories/failed/coda-1140.md)
tested planted paths in stereo clips. Here the task is to find an unknown
offset in another real mono recording without using that recorder's marks.

## Rule and checks

Round worksheet seconds to nearest samples at 60 kHz. Keep increasing series
with at least four clicks. Exclude a16 row 8 (three clicks). All 32 B series
qualify. At each local absolute peak in B with complete windows, take its
height and the maximum absolute heights within ±60 samples at the two
subsequent A-relative times. Reject triples with any height ≥.999 or below
four times whole-clip RMS. Rank by minimum height divided by RMS, earliest
peak first on ties. The solo rule takes the best triple for each A row.

For each triple, subtract A onset from B peak time. Keep it if two other
distinct A rows each have any viable triple within 900 samples of that
offset. Take the strongest survivor if at least 1.25 times the strongest
remaining survivor more than 120 samples away. Otherwise abstain. A missing
rival counts as zero. Votes need not represent distinct B events. The margin
screens competing offsets without providing a probability. The matched
baseline takes the highest solo scores up to the number of joint decisions
in each window, earlier row first on ties.

Require exactly one equal-length B row with every mark within 120 samples
(2 ms) of the shifted A marks. No adjustment of offset after selection.
Counts below are supported / proposed. Each A row contributes at most once
per method. No supported joint links reused a B row within a window.

| Window | Eligible A | B rows | Solo | Matched solo | Joint | Joint abstentions |
|---|---:|---:|---:|---:|---:|---:|
| a15/b19 | 17 | 13 | 5/9 | 4/7 | 5/7 | 10 |
| a16/b21 | 22 | 19 | 9/16 | 6/9 | 7/9 | 13 |
| Both | 39 | 32 | 14/25 | 10/16 | 12/16 | 23 |

Joint coverage was 41.0%. Omitting either window leaves a gain of 11.1
or 14.3 percentage points over matched solo. One lost hit would erase
the advantage in that window. Shared votes and a single date preclude a
day-level uncertainty estimate. Reversing the two query gaps produced
zero proposals from either rule. Swapping the B clips produced zero joint
and two unsupported solo proposals (a16 rows 6 and 12). Both controls
passed the frozen count threshold. Neither tests dense, near-identical
rhythms at a plausible offset within the correct clip.

| Window | Unsupported solo A rows | Unsupported matched A rows | Unsupported joint A rows and smallest worst residual in samples |
|---|---|---|---|
| a15/b19 | 4, 8, 13, 17 | 4, 8, 17 | 4 (206), 17 (296) |
| a16/b21 | 2, 4, 6, 11, 17, 23, 24 | 6, 17, 24 | 11 (426), 23 (192) |

For a16 rows 17 and 24, consensus replaced unsupported solo offsets with
supported ones. It also discarded supported solo rows 12, 14, 20 and 22.
The four unsupported joint proposals exceed tolerance even against the
closest equal-length annotation. Missing marks, overlapping calls, multipath
and a wrong peak remain possible. No common absolute clock, drift bound,
direct path or independent wearer labels are available. The 15 ms agreement
band is an empirical search constraint. It cannot measure distance or
establish who called, heard a signal or responded.

## Replay

Keep originals outside Git. From the S04 ledger links obtain worksheets
for sw140a_Coda_15, sw140a_Coda_16, sw140b_Coda_19 and sw140b_Coda_21
and FLACs for the latter two. The script checks six SHA-256 digests before
analysis. From the repository root with NumPy, SciPy, xlrd and soundfile run

```sh
python3 -IB experiments/id_tracks.py ../inputs/S04
```

Rows give method, one-based A worksheet row, B minus A offset in samples,
strength and compatible B rows. Summaries give supported, proposed, eligible
and abstained rows. A separate local recount enumerating strict peak
neighbors and directly checking all other offsets recovered every joint
decision in all six runs. Scalar worksheet comparisons reproduced all
support flags. These checks reuse the same data.

The frozen screen passed on this date. Next test the unchanged search on
independent synchronized days with competing callers, blind event labels
from a separate array and verified tracks. Count duplicate B assignments,
misses and false links by date before using any proposed link for identity.
