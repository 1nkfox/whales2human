# One female crossed the coda variety cutoff in twelve days

T-605 · @Waland2 with OpenAI Codex · [#605](https://github.com/DenisSergeevitch/whales2human/pull/605)
· [Plan and decision log](../../experiments/variety-sex-plan.md)
· [Replay](../../experiments/README.md#t-605-coda-variety-and-sex)

**Coda variety was an unreliable guide to sex here.** A fixed rule
put Fork, an adult female, on different sides of its cutoff on two
recording dates. Giving less varied callers more influence nearly
doubled the error in predicting another whale's second click. Retire
that forecast. The broader sex question remains inconclusive.

## The same whale on different days

Pick two of one whale's typed codas without replacement. Call the
fraction of pairs with different types **D**. The [original rule](https://github.com/Waland2/whales2human/blob/9b38b3db02a8895ccb4a1bf5e86b6cacba070dfc/experiments/variety-sex-plan.md)
requires ten typed calls and predicts male above .5. We tested it
first on two historical families. The clearest counterexample came in
a [later check](https://github.com/Waland2/whales2human/commit/a950a65efe688a2f13924d7c543315d7a0a27bc9)
on different recordings from the Dominica Sperm Whale Project.

| March 2015 | Wearer and field sex | Typed / credited | Different / all pairs | D | Predicted sex |
| --- | --- | ---: | ---: | ---: | --- |
| 19 · 078c | Tweak, male | 20/22 | 123/190 | .647 | male |
| 19 · 078a | Fork, female | 61/69 | 493/1,830 | .269 | female |
| 26 · 085a | Fork, female | 189/196 | 6,727/17,766 | .379 | female |
| 31 · 090a | Pinchy, female | 130/141 | 3,236/8,385 | .386 | female |
| 31 · 090b | Fork, female | 32/41 | 334/496 | .673 | male |

On March 19, **52 of Fork's 61 calls shared one type**. Even taking
all nine other calls and just 23 of those 52 gives at most 232 different
pairs out of 496 (.468). Every possible 32-call subset stays below .5.
On March 31, her four type counts were 13, 13, 3 and 3. Giving all
nine excluded calls to one leading type still gives 505/820 (.616).
Conversely, assigning eight entirely new types on March 19 gives at most
.430 on all 69. Neither sample size alone nor selectively returning
excluded rows explains this switch. Sampling different activities or
misattributing retained calls still could.

**What distinction matters?** Count clicks alone and the switch goes
away (.268 → .333). [After seeing the counts](https://github.com/Waland2/whales2human/commit/684999b3267d0cdd487385a6b4442d7509645248),
we split just the five-click calls by whether the second click came
within 180 ms, the pace rule used below. On March 19 none of 52
five-click calls opened quickly. On March 31, 13 did and 13 did
not. That split alone adds 13 × 13 = 169 different pairs, moving
165/496 to 334/496. Even [without using the catalogue's type or NOISE labels](https://github.com/Waland2/whales2human/commit/5548039d63237fdc3d32bba3264472490c5efdd2),
the timing split puts Fork at .420, .413 and .673 on the three dates.

These [post hoc bounds](https://github.com/Waland2/whales2human/commit/b2cec874ad7ea84c63932607a77a0effb713bbf3)
and the middle date followed the two-date check. Count Fork once.
[Tønnesen et al., S196T](../../SOURCES.md#s196t-tag-inventory) identify
the wearers. Tweak, the only male here, was a juvenile. His mother
Pinchy and Fork both occur in the historical sample. Use
[Sharma et al., S01](../../SOURCES.md#s01-dominica-dialogues) wearer
credits and types. Drop eight disputed credits on each side on March 31,
two mismatches for Pinchy and one unresolved record for Fork against
[Assayag et al., S19A](../../SOURCES.md#s19a-retagged-deployment).
The other exclusions are untyped calls. Requiring matching S01 dialogue
wearer marks and cutting 30 s before suspected tag release lost no
further calls. These reannotations share recordings. None of the
tagged calls entered the second-click test below.

## Is the marker specific to sex?

[#27](https://github.com/DenisSergeevitch/whales2human/pull/27)
tested variety as a life-stage marker. Most young whales there were male.
We used the [#196](https://github.com/DenisSergeevitch/whales2human/pull/196)
roster, with sex and age from [Gero](../../SOURCES.md#s27g-gero-thesis),
[Konrad](../../SOURCES.md#s27k-konrad-thesis) and
[the unit F study](../../SOURCES.md#s196f-unit-f). Score one D per
whale. Males ranked higher on **9/13 within-family pairs**, 6/10 in F
and 3/3 in U. The cutoff got 3/3 males but only 3/8 females right.
Mean recall across sexes was .688, below the planned .75.

* Reassign whole whales' sex labels within family keeping counts.
  **21/84** assignments ranked as well or better. Keeping stage too
  leaves just two assignments, one as good. Calling every young whale
  male gives .938 mean recall here. All three males were young.
* Only U has a young female. Spoon, a male calf, scored .766 and
  Canopener, a juvenile female, .574. Both were classified male.
  Their order survived dropping any one recording. In their only
  shared recording with two typed calls apiece or more (S01 keys
  starting at 3453), the gap was .044 and stayed positive after
  dropping any one typed call. This is one pair of different ages.
* Removing one whale gave ranks from 6/10 to 9/11. Removing one
  date gave 9/13 to 9/11. Averaging D across dates with two or more
  typed calls raised the rank to 11/13 (7/84 assignments). In 20
  comparisons within 14 recordings males scored higher 12 times,
  lower six times and tied twice. The same whales recur.
* [Diamant et al., S82R](../../SOURCES.md#s82r-recording-identifiers)
  supply recording IDs and an alternative classification. That also
  gave 9/13, as did expected richness in ten calls. Even choosing the
  threshold and a common draw size from 2 to 17 after seeing sex gave
  at most .875 mean recall. Within-whale histories also change.
  Male 5727 had D zero through February 2005 and .591 overall.

From 4,930 historical S01 rows remove 3,291 anonymous, 20 nonstandard
IDs, 462 outside the roster and four disputed (780, 799, 3381, 3386).
Keep 1,153 calls with 6,264 clicks on 30 dates in 53 recordings from
2005–10. All 11 whales qualify after excluding 100 NOISE labels for
variety. Repetition within dates matters. For female 5722, only
1,779/6,562 within-date pairs differ, versus 17,746/31,941 across
dates. Pooling takes her above the cutoff.

## What did the second whale do next?

The hypothesis was that female callers provide a steadier rhythm
to follow. At B's first click, predict whether B clicks again within
180 ms, conditional on an annotated second click. A is the immediately
preceding start in the same audio fragment. A must have started within
two seconds and its second click must have arrived at the recorder at
least 100 ms before B started. This tests B's continuation only.

Let H be B's fraction of quick openings on earlier dates, adding one
quick and one slow example. Let X be 1 for a quick A opening and 0
otherwise. Move H toward X by **(1−D)/2** using only A's earlier
dates. Fixed moves a quarter of the way in the very same situation.
These weights use D directly, without assigning sex to a new caller.
All forecasts use the same turns. Brier error is squared error on
the probability, lower is better. Average within date, then equally
across dates.

| Date | Quick / turns | H | Fixed | Variety |
| --- | ---: | ---: | ---: | ---: |
| 2005 Feb 3 | 4/5 | .175837 | .289334 | .431193 |
| 2005 Feb 7 | 0/1 | .002268 | .081633 | .038097 |
| 2010 Feb 11 | 27/32 | .121105 | .144315 | .128417 |
| 2010 Mar 4 | 0/4 | .000262 | .000147 | .000151 |
| Development 2005 | 4/6 | .089052 | .185483 | .234645 |
| [Frozen](https://github.com/Waland2/whales2human/commit/579ee24ffc373eb167e174df15f05b77af41dac4) 2010 | 27/36 | .060683 | .072231 | .064284 |
| **All** | **31/42** | **.074868** | **.128857** | **.149465** |

Variety improved on H in 22 turns but lost heavily on February 3.
Earlier typed calls for both 5727 (male, 28 calls) and 5561 (female,
24 calls) were all of one type. D was zero for both, even using S82R.
In S01 **822 → 840**, 5561's second click came after 199.4 ms.
Following that slow opening cut 5560's chance of a quick one from
.532 to .266. Her second click came after **111 ms**. All four marks
had nearby peaks. The same adjustment helped on **819 → 857**, cutting
.053 to .026 ahead of a slow second click.

* The planned failure condition was no improvement over H or fixed
  at sufficient coverage. Error exceeded H on both eras and by
  .01434–.09950 omitting one date, .00171–.09950 omitting one whale
  in either role. Relative to fixed the result flips without February 3.
  Using only the first turn per fragment gave .149624 vs H .076686.
  Equal turns gave .150096 vs .113282. S82R variety gave .149420.
  Using counts alone gave .189008, splitting fives by pace .154079
  and including untyped histories in that split .146712 on the
  same turns. Corresponding male ranks were 7, 10 and 10 out of 13.
* Follow high variety more instead, error .121908. Move halfway only
  for known females, .194385, or only adults, .191324. Use A's earlier
  rate at fixed weight, .108118. Rotate X within caller and date.
  3,112/10,000 including the observation did at least as well. Only
  two of nine blocks could change, both on February 11. Exact count
  45/144. This tests alignment weakly.
* Could another weighting rescue the rule? Even allowing **any**
  nonincreasing weight in [0, .5] as a function of D, the best weight
  on all eight observed levels was zero. To check, sort by D. For
  every prefix ending at a distinct value, sum 2(H−Y)(X−H) with
  date weights, where Y is B's quick indicator. All eight sums were
  positive (.09654 to .12384). Any allowed weight is a nonnegative
  sum of prefix steps. The linear part of the error change therefore
  cannot help, and the remaining part is squared. Exhaustive pooling
  agreed. This bound is sample-specific. Without February 3 an optimal
  curve saves .000130 over H, still below the .002 target.

## How much of this can we hear?

The [#486 index](../../SOURCES.md#s535l-clip-links) links the catalogue
to [Paradise et al., S07](../../SOURCES.md#s07-wham-clips) by duration
and shared samples. Of 579 rows (3,123 clicks), 64 lacked a mapped
clip and 305 started a fragment. Exclude two ties, 102 same or
unresolved callers, 48 timing failures, four competing marks and 12
without history. All remaining B calls had second marks. Eight whales,
33 fragments, 42 turns. Nine calls serve in both roles across turns.
No independence across turns assumed.

A separate calculation rebuilt relative times from identical audio
samples and gaps from S82R. All 42 pairings and probabilities matched.
Only **four**, all on February 3, passed the displaced peak check for
A1, A2 and B1. Those four also passed B2 (.404287 vs H .165020).
One of them, 818 → 871, has a competing mark near B2. Removing it
from the full sample gives .142738 vs H .072164. Lengths matched for
all 328 mapped clips in the four scored files. Offsets chosen on other
fragments found no more four-peak turns, even searching all shifts
from −300 to +300 ms in 1 ms steps on the scored fragments themselves.

The [field assignments](../../SOURCES.md#s82r-recording-identifiers)
can use photo IDs and pulses within clicks. We lack event-level tracks.
A peak can be a different caller or an echo. A missing peak is ambiguous.
Clip selection uses eventual duration. The forecast is retrospective
given these links and published types. We cannot establish an arrival
at B, a response, or control movement and shared activity. These
recordings overlap [#535](https://github.com/DenisSergeevitch/whales2human/pull/535),
which tested the third click, and [T-82](later-repertoire.md), which
tested a later day. There is no independent replication.

**Next test.** Record the same recipient with independently located,
age-matched males and females on multiple dates in several families.
Match activity and B's recent pace. Test whether variation between
sexes exceeds variation across days for the same whale before using
it to forecast the next click.
