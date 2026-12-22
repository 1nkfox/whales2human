# Earlier delays often select the right track but admit outsiders

Unlike #1612, the query is a single later AMAR384 mark. It has no
grouped late neighbours and there is no requirement that its source
was linked earlier. A correct answer means agreement with the local
AMAR384 directional track. The AMAR705 marks lose their labels after
the early link. See the [plan](id-lagtag-plan.md) and
[full counts](id-lagtag-counts.txt) including all date omissions.

| AMAR705 input | Correct / calls | Correct / 286 represented | Calls / 122 outsiders | Popular correct on same calls | Cycled correct | Shifted correct / calls |
|---|---:|---:|---:|---:|---:|---:|
| Pooled marks | 216/244 | 75.5% | 24 | 131 | 4 | 50/124 |
| Mono peaks | 90/149 | 31.5% | 57 | 57 | 2 | 55/173 |
| Top eight per second | 184/234 | 64.3% | 34 | 117 | 15 | 52/129 |

The pooled rule got 216/220 accepted in-list marks right. Including
outsiders reduced precision to 88.5%. The other inputs gave 60.4%
and 78.6%. All failed both the precision and outsider criteria.
Pooled correct / calls were 35/42, 82/92 and 99/110 on October 30,
October 31 and November 5, 2019. The corresponding most frequent
early seed got 20, 46 and 65 right. All three methods beat that
baseline after each day omission. Ties use the smaller local ID.
Cycling preserves the exact accepted set. Shifting does not.
An independent implementation reproduced the pooled daily counts.

Only 19 windows across five files in the 14 transfer pairs qualified.
No screen window qualified. Tracks repeat within files and November
5 is a single file. Reused data, a site-specific clock correction,
offline tracking and early timing-based selection limit inference.
Raw substitution applies only to the later second receiver. Even
the sparse peaks need the whole file second. This cannot identify
individual whales or demonstrate real-time performance.

## Replay

Credit UNH and JASCO via [NOAA ADEON](https://doi.org/10.25921/0ysj-0c90),
#1060, #1152 and the following pinned sibling experiments.
Use [#1600](https://github.com/alitsvin/whales2human/tree/c14b613eaa10c27ad0e2dc7a7128647687c0b849/experiments)
for the original 40 recordings and twoarrays caches and
[#1612](https://github.com/alitsvin/whales2human/tree/f47c032d6d658a842ef06d93dc57db6e2899c8fd/experiments)
for the block loader. Follow [#1622](https://github.com/alitsvin/whales2human/blob/51e677420092967cde539b75a1e7d17add67032f/experiments/id-peakquality.md#replay)
through id_peakquality_data.py for group second only. No SAV fit
is needed. From the repository root with Python 3.11 and NumPy 2.3.5 run

```sh
python3 -IB experiments/id_lagtag.py ../research-id-twoarrays/experiments ../research-id-relink/experiments ../inputs > ../inputs/lagtag.txt
cmp ../inputs/lagtag.txt experiments/id-lagtag-counts.txt
```
