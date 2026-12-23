# Whose listings go missing when a companion stays shallow?

T01 · @Nafarion with OpenAI Codex · [#2021](https://github.com/DenisSergeevitch/whales2human/pull/2021)
· 2026-12-23 · exploratory reconstruction
· [Initial plan including known outcomes](https://github.com/Nafarion/whales2human/blob/e0d16c799e3f33e77c61fa2a4d8ef304ca922e9c/experiments/who-is-missing/plan.md)
· [Pressure note](https://github.com/Nafarion/whales2human/blob/78381905261bc599f917cc2cc9d5cc59dd52d1d2/experiments/who-is-missing/plan.md)
· [All rules including the post hoc check](../../experiments/who-is-missing/plan.md)

**Set aside the reading that only other voices drop out of the table.**
[AnvarBakiyev in #1062](https://github.com/DenisSergeevitch/whales2human/issues/1062#issuecomment-7976901937)
reported 0 versus 157 other marks on a steeply descending tag. We
asked about the diver's own marks on that very recorder. They thin
out too. We cannot tell whether the whales stop calling.

## Same diver, different company

A is descending steeply at 2 to under 200 m. In S, another tag is
nearly level above 30 m and no aligned companion is descending steeply.
In J at least one is descending steeply, at any depth. Neither state
tells us about untagged animals or identifies the source of a call.

| S01 | A seconds | A descents | Wearer / other onsets | Descents with wearer / other / either |
| --- | ---: | ---: | ---: | ---: |
| S | 2,068 | 21 | 4 / 0 | 1 / 0 / 1 |
| J | 4,911 | 48 | 166 / 160 | 14 / 13 / 16 |

A descent can visit both states and two tags can hear one sound.
All four S onsets are wearer marks on one March 19 descent. We get
160 other J marks even at exact fractional onsets rounded to the 10 Hz
grid. Retagged S19A gives 159. The difference from 157 remains
unresolved. Our durations are 34.47 and 81.85 minutes, compared with
35 and 81 in the comment. We did not tune the reconstruction.

Take complete non-overlapping 10 s blocks. Before matching, 2/181 S
and 121/438 J blocks contain any listing. Pair without replacement
within recorder, 25 m depth band and first minute versus later.
117 pairs cover 13 S and 20 J tag-descents. Median absolute depth
difference 4.60 m, time difference 4,130 s. Speed and distance can
still differ. Every matched S block is empty. No selected descent
had a listing on A in the previous two minutes under this rule,
so that planned contrast has no support.

| Day and tags | Pairs | J with wearer | J with other | J with either |
| --- | ---: | ---: | ---: | ---: |
| 2014-04-29 119ab | 28 | 5 | 0 | 5 |
| 2015-03-19 078abc | 26 | 0 | 0 | 0 |
| 2015-03-31 090ab | 36 | 9 | 9 | 14 |
| 2015-04-01 091ab | 27 | 6 | 9 | 9 |
| Total | 117 | 20 | 18 | 28 |

Only seven J tag-descents supply all 28 occupied blocks. Other minus
wearer excess occupancy is **−2 blocks**, then **+5** after screening
109 disputed wearer rows in the source subset (13 wearer, 18 other,
23 either). The screen removes both wearer labels when click counts
and gaps agree on two tags, even if they could be chance matches.
Whale 1 remains a supplied label. No direct path or identity check.

All 24 choices of one A per date give more occupied J than S blocks
overall, with a margin of 2 to 26. The choices overlap. Whole-date
sign exchanges match or exceed the absolute excess in 4/16 for
either label, 4/16 for wearer, 8/16 for other and 16/16 for the
difference between the two. Dates can share animals, including FORK
on 078a and 090b ([#1639](../current/first-under.md)).
All 999 joint shifts of the mark streams give fewer net occupied
blocks, but they also break the association of calls with dive phase.
These checks cannot supply the missing fifth date.

## Try to break the contrast

* **Repeats.** Take the nearest pair first and use each A descent
  only once. Just **one of 12** J blocks has a listing, an other mark
  on March 31, versus zero S (absolute tail 16/16). Three pairs per
  day. Bracketing both descents on A leaves three pairs and the same
  single hit. In a post hoc check, drawing one match uniformly within
  each of the 12 selected descent pairs gives 1.33 expected occupied
  J blocks, zero S. The probability of at most one J hit under this
  sampling scheme is .5833. It describes sensitivity to the block
  choice. Only three of the twelve descent pairs can produce a hit,
  all on March 31 and April 1. An independent read of the sources
  recovered the same 117 pairs and enumerated 1,866,240 block choices,
  giving exactly 7/12 for at most one hit. Use the midpoint of the
  half-open block (start + 5 s). Using +4.5 s, the mean of the ten
  sample times, changes eight matches but keeps 1 vs 0 (expected
  71/60 vs 0, probability 199/300). Longer runs of eligible blocks have more say in the main
  comparison.
* **Geometry.** 21 of 28 hits are in blocks close in depth for at
  least half the block (8.7 m from [#877](../current/depth-credit.md)).
  Rematching within the same near/far class gives 80 pairs and seven
  hits, all on **one** J descent. Similar depth need not mean nearby.
* **Coverage.** First and last A marks spanning both blocks leave
  38 original pairs, 15 J hits. Marks on A and a worn B before and
  after each padded descent leave 22 pairs (two S descents), seven
  hits. Rematching gives 24 pairs and ten hits. Requiring bracketing
  within one A file stem admits only one S block and 85 J blocks,
  with **no** match. These are imperfect proxies that can select
  active periods. [Listing share](../../experiments/listing-share/measure.py)
  given a mark on the other recorder cannot rule out omissions on both.
* **Attachment and pressure.** Intersecting first-to-last >20 m
  with the independent reading of wear on the same traces retains
  117 pairs. A 5 s moving median for those bounds (both middle
  conventions) or masking startup and the [078b fault](https://github.com/DenisSergeevitch/whales2human/pull/1927)
  gives 113 pairs with unchanged hit counts. Removing all tags with
  >5 m steps per 0.1 s inside the intersection (119b, 078b, 090b)
  leaves 51 pairs and nine occupied J blocks from two descents.
* **Clocks.** Refitting after removing A marks on the selected
  descents plus padding preserves both labels in all 117 pairs
  (largest offset change .0479 s). Residual selection remains because
  we align on listed calls elsewhere. Shifting B by ±1 s gives
  27–28 J hits and zero S. Removing 078b, imposing the clock-break
  screen or requiring just one other eligible tag gives 28 each.

The next test needs continuous synchronized audio with independent
coverage and attachment records, ranges and annotated caller paths,
including quiet periods at the same depths. To test a decision, freeze
a forecast **before** either trajectory changes. These counts are
concurrent and use retrospective clocks.

## Replay

From the repository root. Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0.
Use authorized copies. Shane Gero and the Dominica Sperm Whale Project
collected and annotated the encounters. Sharma et al. with Project CETI
curated [S01](../../SOURCES.md#s01-dominica-dialogues), Assayag et al.
retagged [S19A](../../SOURCES.md#s19a-retagged-deployment),
Jacobs et al. supplied [S06](../../SOURCES.md#s06-depth-and-posture)
(Mendeley v2, CC BY 4.0) and @yesetsissenov derived
[S1639B](../../SOURCES.md#s1639b-wear-intervals-for-surface-crossings).
Linked tables retain source terms, separate reuse rights unclear.
Same four encounters throughout. No manual assignment or raw uploads.

```bash
set -eu
D=$(mktemp -d)
G=https://raw.githubusercontent.com
curl -fsSL "$G/Project-CETI/sw-combinatoriality/7228c8eed2cc27ddd23b74c51aeccec9d762389e/data/sperm-whale-dialogues.csv" -o "$D/dialogues.csv"
curl -fsSL "$G/MaorAssayag/coda-sequences-relations-and-prediction/aab40e2bac7bf2dae2c3b9b2b752ba262b66fc93/dataset/dswp-2014-2016-retagged-maor-2025.csv" -o "$D/roles.csv"
curl -fsSL "$G/yesetsissenov/whales2human/e33605985a5ebffab84a531f1ef7bdd573ea38a1/experiments/behaviour-labels/deployments.csv" -o "$D/deployments.csv"
mkdir -p "$D/S06"
python -I experiments/frame-qc/get_inputs.py "$D/S06"
E=experiments/who-is-missing
for name in grid score audit stress
do
  python -I "$E/$name.py" "$D" "$PWD"
done
python -I "$E/verify.py" "$D" --score
```

SHA-256 checks use the scripts, listing-share/inputs.sha256 and
w02-companions.sha256. Grid gives exposure before label counts.
Score gives wearer, other, either and their contrast (other minus
wearer). Audit and stress arrays show pair count then, for S and J,
descents, occupied descents and blocks with wearer, other, either.
The separate reconstruction shares the offset routine and independently
rebuilds pressure, motion states, descents and label counts. Expect
`TOTAL S 2068 21 0 4 0 4 1 0 1` and
`TOTAL J 4911 48 2162 166 160 326 14 13 16`.
