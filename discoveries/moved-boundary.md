# T03 · W01 holds in Dominica when call boundaries move. The birth is unresolved

**In Dominica [W01](closing.md) keeps 95% of its advantage over matched calls
after rejoining rows less than 600 ms apart.** The birth encounter kept 80.5%
against a planned bar of 80%, so the frozen verdict is *survives*. We do not rely
on that half. **One reused comparison call decides it**, and 15 of 79 apparent
endings there were followed by more clicks from the same labeled voice.

This reuses the recordings W01 was built on. It is an exploratory sensitivity
analysis and adds no new encounter.

## The worry

W01 forecasts at most two more clicks once a fast call slows to a 100 ms gap.
If annotators sometimes cut a slowing train too early, the remaining clicks
would sit in the next row and W01 would collect a success it had not earned.
So we rejoined rows and scored the same forecasts against the same peers.
The [plan](../experiments/moved-boundary-plan.md) was public in
[PR #107](https://github.com/DenisSergeevitch/whales2human/pull/107) before scoring.

## What happened

Gain is matched hits minus the number expected from peers.

| Version | Dominica, 5 dates | Gain | Birth, 1 encounter | Gain |
| --- | ---: | ---: | ---: | ---: |
| Launch W01 | 52/54 vs 32.67 | +19.33 | 72/76 vs 42.17 | +29.83 |
| **Same voice rejoined under 600 ms** | 50/54 vs 31.67 | **+18.33** | 57/76 vs 33.00 | **+24.00** |
| Any voice rejoined under 600 ms | 44/54 vs 30.33 | +13.67 | 48/76 vs 29.33 | +18.67 |
| No boundaries, two clicks or fewer in 1.0 s | 50/54 vs 31.67 | +18.33 | 54/76 vs 28.17 | +25.83 |
| Same voice, only calls with a later mark | 49/53 vs 30.67 | +18.33 | 56/75 vs 32.00 | +24.00 |
| Same voice, only cases where a peer ran on | 35/38 vs 15.67 | +19.33 | 43/57 vs 14.67 | +28.33 |

The plan called it a survival if both sources kept at least 80% of the launch
gain and the any-voice version kept more than half. Dominica kept 95% and 71%.
The birth kept **80.5%** and 63%. All forecasts, matched or not, fell from 71/74
to 68/74 in Dominica and from **79/84 to 64/84** at the birth.

**One comparison call decides the birth verdict.** Joining cost 15 matched hits
(72 to 57), but the expected count fell too, from 42.17 to 33.00, because
comparison calls were joined as well. Row 2742 fills 20 of the 211 comparison
places and rejoins across 107 ms. Remove that call and the birth keeps **67%**,
which would be *qualified*. The same happens to the verdict in 19 of 96 single
deletions. Only 39 distinct calls fill the 211 places. No deletion takes the gain
to half or less. We found this after scoring.

**The birth result depends on the threshold.** It kept 91% at 550 ms, 80% at
600 ms, 93% at 610 ms and 77% at 800 ms. Dominica stayed at 95% through 1 s.
Half the gain was gone at 2.3 s in Dominica and 1.55 s at the birth. The
median pause after ordinary calls is 3.5 s and 1.8 s, so separate calls are
increasingly being joined by then.

**One group carries much of each result.** Without March 2, 2015 the Dominica
gain is +5.83, the same as at launch. Without recording CETI23-292 the birth
gain falls from +24.00 to +10.67. Every deletion left a positive gain.

**Planted cuts only check the code.** When we cut every slowing call at its first
100 ms gap, hits became perfect (54/54 and 76/76) and rejoining restored the
primary scores exactly. Those planted pauses were all under 600 ms, so recovery
was guaranteed. The gain itself *fell* to about +10 in both sources, because
the comparison calls were cut too. Cutting every call early would shrink W01's
advantage. Only cuts that favor forecast calls over their peers could inflate it.

**600 ms does not separate calls at the birth.** The plan showed pauses across all
voices, leaving out 1,724 overlaps. For the same labeled voice, 934 of 5,534
pauses after ordinary calls are under 600 ms, against 8 of 2,848 in Dominica.
Joining at the birth therefore merges many calls that may be separate.

## Cases to inspect

Row numbers count the header as one. These forecasts flip from hit to miss.

- **Dominica** rows 400, 401 and 1362. The same role resumes after 326, 392 and
  503 ms. Each time it opens with a gap of 33 to 40 ms, as a fresh fast call would.
  Row 401 is also what joins row 400, so these are two events.
- **Birth** rows 394, 960, 1040, 1157, 1243, 1855, 1895, 1993, 2048, 2115, 2742,
  4442, 4751, 4978 and 5004. The next row starts 107 to 588 ms later. In 13 of
  the 15 it has four or five clicks and opens with a gap of 176 ms or more.

We examined these rows after scoring. At the birth they could be one long call
cut in two, a second short call, or another whale given the same label. Four of
the pauses are shorter than the last gap inside the call before them. The
four- and five-click rows look more like separate calls than cut-off tails. The
table cannot settle it, so do not read these rows as annotation errors.

## What this leaves open

No mark is not silence. An annotator who dropped faint final clicks, or who
required a minimum pause between calls, would also pass. The result concerns how
a call is built. It says nothing about what another whale does.

**Next test.** Mark the audio after the 15 birth endings blind to these rows,
together with ordinary pairs of calls, and decide whether the same animal
continues. If most are continuations, W01 is much weaker at the birth than its
79/84 suggests. Score hits and the expected count separately, and limit how often
one comparison call can be reused.

[Replay](../experiments/README.md#moved-boundary) · [W01](closing.md) ·
[T03](../theories/current/endings.md) · [Sources](../SOURCES.md) · [Log](../LOG.md#contributions)
