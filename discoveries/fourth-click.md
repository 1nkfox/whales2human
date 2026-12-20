# W04 · By click four, the chance of a longer call changes

Suppose a whale leaves **440 ms** and **400 ms** between its first three clicks. Its average beat is 420 ms. If the next gap takes 105 ms, it has accelerated more sharply than if it takes 150 ms. In Caribbean recordings, the sharper change went with a much higher chance of reaching seven clicks.

## The prediction

Require each of the first two gaps to last at least 220 ms. Require the third to last at least 15 ms and less than 160 ms. Divide gap three by the average of gaps one and two. Call a ratio below one third *sharp* and the rest *mild*. Score whether the annotation reaches seven clicks.

| Sample | Reached seven after sharp | After mild | Matched sharp cases vs expected |
| --- | ---: | ---: | ---: |
| [Dominica development](../SOURCES.md#s01-dominica-dialogues) | 30 / 63 | 18 / 368 | 30 / 63 vs 7.67 |
| [May 2018](../SOURCES.md#s04-may-recordings) | 7 / 11 | 3 / 47 | 4 / 8 vs 1.67 |
| [July birth encounter](../SOURCES.md#s05-birth-encounter) | 10 / 22 | 7 / 607 | 10 / 21 vs 1.67 |
| [Older Dominica, 2005–2012](../SOURCES.md#s01-dominica-dialogues) | 4 / 11 | 6 / 271 | 4 / 7 vs 1 |
| **Caribbean total** | **51 / 107** | **34 / 1,293** | **48 / 99 vs 12** |
| [Main Pacific](../SOURCES.md#s02-pacific-codas) | 9 / 24 | 9 / 87 | 5 / 19 vs 4 |
| [Separate Galápagos sample](../SOURCES.md#s03-galapagos-codas) | 0 / 2 | 0 / 5 | No matches |
| [Retagged S01 development encounters](../SOURCES.md#s22-retagged-dominica-codas) | 29 / 62 | 20 / 364 | 29 / 62 vs 7.67; repertoire null |

For each sharp case, find up to three mild calls from the same date and collection. For each of the first two gaps, the larger value divided by the smaller must be at most 1.15. Rank by summed squared log differences of those two gaps. Sum the peers' fractions reaching seven to get the expected count. Round only after summing.

The [retagged Dominica reanalysis](fourth-click-dominica.md) passed its numeric cross-annotation criteria on the **same S01 development encounters**, not new biological encounters. Its planned same-repertoire comparison gave 13 observed versus exactly 13 expected on 45 testable cases. Annotation reproduction does not add biological replication, and the testable advantage does not exceed coda-type composition.

An [exploratory S14 broad-group check](fourth-click-caribbean-repertoire.md) left the Caribbean transfer unchanged at **7/19 versus 1/3** under both `FVgrp` and `FVgvOLD`, with no changed peer list. S14 lacks per-coda type labels, so the exact Dominica repertoire explanation remains untested there.

The [Pacific exact-type check](fourth-click-pacific-repertoire.md) changed the weak remainder from **5/19 versus 4** to **2/14 versus 2**; the broader clan control remained **4/18 versus 3**. Thus the small Pacific advantage also disappears on cases testable within exact coda type.

The [birth-encounter context check](fourth-click-birth-context.md) did not attenuate its result: same-`SegmentWhale` controls gave **10/21 versus 1/3**, and same-recording controls **8/18 versus 1/2**. Exact coda type is unlabelled in that source.

A [May 20 subset reanalysis](fourth-click-may20.md) gives **3/9 versus 1/3** under both ordinary and same-tag matching. May 20 is already one of the original two May encounters, so this is not new biological encounter evidence.

## How the conclusion could change

The Caribbean result uses many calls from one birth encounter. It is an exploratory comparison after inspecting the collections. The small Pacific advantage after matching is a reason to test local recording and repertoire differences. Most sharp Caribbean examples still stop before seven.

The development sample excludes disputed duplicate assignments. Row 110 uses a nine-click reconstruction from [WhAM clip 1301](../SOURCES.md#s07-wham-clips). We left out the May file that inspired this comparison, `sw143a_Coda_8`. Later checks suggested at least one apparent seven could combine two shorter calls. We retain the original score and flag the ambiguity.

[Counts by date and how to add them](../experiments/README.md#fourth-click) · [Test the ending against independent annotations](../theories/current/endings.md)
