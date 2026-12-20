# T-26 plan · Does knowing which whale is listening improve the forecast of its reply?

Frozen on 2026-12-20, before any reply delay was computed. Owner [@vsem-azamat](https://github.com/vsem-azamat). Draft PR [#26](https://github.com/DenisSergeevitch/whales2human/pull/26).

## Why this question

The project wants evidence about recipients. Most open listener tests pool every tag wearer into one "listener" (#1, #2, #13, #14 for movement, and the T02 group #3, #5, #6, #8, #9, #10, #16, #19 and #23 for the next opening). If listeners differ, pooling could hide a real relationship between the sound and the reply. If they do not differ, that is useful too. In that case a listener's identity, age class or social position cannot be read from how it answers in these recordings, and role inference from replies has no support here.

We first planned to compare listeners by life stage or by kinship to the caller. Scouting showed that S01 cannot support either comparison (see [Data already examined](#data-already-examined)). It has one juvenile wearer with 7 candidate replies and no tagged mother–offspring pair on the same day. The usable identity contrast is a **repeat listener**. Fork (IDN 5151) wore a tag on three of the seven development dates. So we ask the narrower question that these data can answer.

**Question.** When another voice finishes a coda, does the tag wearer's reply delay on *other* dates forecast its reply delay today better than other whales' delays do? The forecast already includes the wearer's own replies earlier the same day.

## Design

| Item | Decision |
| --- | --- |
| Acoustic event | The end of a coda attributed to a non-wearer role (`Whale` ≥ 2) on a tag. There is **no contrast between sound types**. The cue stays fixed and the listener changes. |
| Prediction time | End of the incoming coda, `TsTo + Duration`. The forecast uses only codas that started before this time on the same tag, plus data from other dates. |
| Caller | Any non-wearer role on the tag. Roles are local to a deployment and are not identified individuals. |
| Recipient | The tag wearer (`Whale` = 1), named by IDN via the join below. |
| Behaviour | Start of the wearer's next coda, `TsTo` of the reply. |
| Outcome | Reply delay in seconds, reply start minus incoming end. It is negative for overlapping replies. |
| Horizon | The reply must start within 10 s after the incoming end. Later replies count as abstentions. |
| Unit of comparison | One **tag-date**, meaning one listener on one date. Replies within a tag-date are correlated and are not independent trials. |
| Expected direction (H1) | The listener has a stable reply tempo. Its own other-date prior lowers forecast error relative to a prior pooled from other whales. |
| Rival (H0) | The shared situation (activity, group, callers present and annotation segment) sets the delay. A prior from the same whale on another date does no better than one from another whale. |

### Naming the listener

Join each S01 row to DominicaCodas rows with the same date, the same `nClicks` and every ICI within 0.5 ms. Take the IDN carried by `Whale` = 1 on each tag. Scouting confirmed one IDN per tag for role 1 and IDN 0 for every other role. The development tag-dates and their wearers are sw106a 5720, sw106b 5719, sw114b 5987, sw119a 6052, sw119b 5759, sw061b 5586, sw078a 5151, sw078b 5133, sw078c 6070, sw085a 5151, sw090a 5560 and sw090b 5151. sw114a has one wearer coda and is ineligible. The attributes come from Gero (2012, Chapter 3 and the unit descriptions). Fork 5151 is an adult female of unit U. Tweak 6070 is a male born in late 2007, son of Pinchy 5560.

### Eligible opportunities (a "turn")

1. The incoming coda has `Whale` ≥ 2. The next annotated coda by `TsTo` in the **same `REC` segment** is the wearer's and starts within 10 s of the incoming end. It must also start after the incoming coda's start.
2. **Echo guard.** Drop an incoming coda when a wearer coda started within the previous 1 s with the same `nClicks` and every ICI within 2 ms.
3. **Disputed credit.** Find tags on the same day. Estimate a constant clock offset as the mode of matched-coda time differences, using the same `nClicks`, every ICI within 2 ms and at least 3 clicks. Drop a reply if it matches, within ±3 s of that offset, a coda credited to role 1 on the other tag. Drop an incoming coda if it is credited to role 1 on both tags. This follows the [duplicate rule](README.md#which-recordings-count).
4. A tag-date enters the scoring, as either a target or a prior, only with **≥ 5 eligible turns**.

Report the counts per tag-date at every step. Include incoming codas, turns, echo drops, disputed drops, horizon abstentions, segments, whales and dates.

### Forecast

For the *n*-th eligible turn on target tag-date *i*, in time order:

`forecast = (m · median_today + k · P) / (m + k)`, with `k = 5`

Here `m` counts the earlier eligible turns on *i* and `median_today` is their median delay. With m = 0 the forecast is P. P is the prior, which is a delay from **other dates only**.

- **Self prior.** The mean of the per-tag-date medians of the same whale's eligible tag-dates on other development dates.
- **Pooled prior.** The median of the per-tag-date medians of every other whale's eligible tag-dates on dates other than *i*'s date. The same whale's other dates are excluded.

**Score.** The mean absolute error (MAE, s) over the eligible turns of the target tag-date. **Gain_i** = MAE(pooled prior) − MAE(self prior). Positive values favour identity.

## Primary test · Fork on the development dates

Targets are sw078a, sw085a and sw090b, Fork on 2015-03-19, -26 and -31. **T** = the mean of Gain_i over Fork's three tag-dates, each tag-date weighted equally.

**Null (identity permutation).** Treat every set of three eligible development tag-dates on three different dates as a "pseudo-whale". Compute T for it in the same way, with its pooled prior excluding its own members. Fork's real triple is one of these sets. There are about 96–129 sets, depending on how many tag-dates pass the ≥ 5 rule. Exact one-sided p = (number of sets with T ≥ T_Fork) / (number of sets).

**Decision, fixed now.**

- **Identity helps (candidate):** Gain_i > 0 on all three Fork tag-dates, p ≤ 0.05, and T ≥ 5% of the mean pooled-prior MAE across Fork's tag-dates.
- **Identity adds nothing (fail):** T ≤ 0, or p > 0.20.
- **Inconclusive:** any other result. Also inconclusive if a Fork tag-date has < 5 eligible turns, or if fewer than 40 pseudo-whale sets are available (p resolution worse than 0.025).

A pass would still not separate Fork from **her usual company**. Her three dates fall within 12 days in March 2015 with unit U. A pass would mean "this listener or its usual group". A fail is the more decisive outcome. Then even the same whale in similar company 5–12 days apart gives no better forecast than other whales.

## Secondary and descriptive analyses (cannot change the primary decision)

1. **Reused dates, labelled as such.** Repeat the same calculation for every whale with ≥ 2 eligible tag-dates across all 13 S01 dates. These are Fork, TBB 5759 (sw119b, sw091a, sw097a), Jocasta 5987 (sw114b, sw133a), Laius 5981 (sw100a, sw134a) and Sophocles 5979 (sw100b only, so not eligible as a repeat). The six dates from 2015-04-01 on were spent by F04 on another question. They are **not an unseen test**, and nothing is tuned on them. Report the sign of Gain per whale-date. Run a label permutation with 10,000 draws and seed 26. It shuffles IDNs among eligible tag-dates, keeps the count of tag-dates per whale and allows no whale twice on one date.
2. **The juvenile listener.** Report Tweak's (sw078c) eligible turns and median delay, and its percentile among the development tag-date medians. This is one whale on one date. **It permits no inference about life stage.**
3. **Same cue, two listeners.** On 2015-03-31, for third-party codas linked across sw090a (Pinchy) and sw090b (Fork) as role ≥ 2 on both, report which wearer's coda comes next on each tag and its delay. This is descriptive and uses one encounter.
4. **ROLE track labels.** The ROLE track may post role probabilities for non-wearer voices on the shared board before our scoring starts. If so, split the incoming codas into P(non-adult) ≥ 0.8 and ≤ 0.2. Report Fork's and the pooled median delays in each class. We skip this if their features include reply timing, because that would be circular, and we will say so. If no labels arrive, we record "not available".

## Limits stated in advance

- Partial annotation. A missed intervening coda lengthens a delay, and an empty stretch is not silence. Delays are measured only within an annotated `REC` segment.
- Role 1 is the wearer by convention. Close tag pairs share credits, as the disputed-credit rule shows. Hearing, direct paths and attention are not established.
- Callers are unidentified. Caller identity, kinship and unit cannot enter the primary test.
- One repeat whale on development dates. Whatever the result, it concerns this listener and these recordings, not sperm whales in general.

## Data already examined

The work so far is **not exploratory with respect to reply delays**. No delay, reply-time distribution or forecast error has been computed. We have seen these:

- S01 counts per `REC` and role, segment time ranges, and the IDN, unit and clan carried by each role from the DominicaCodas join, posted to the shared track board.
- Cross-tag links per same-day tag pair: offsets, link counts and role pairs, including 37 codas credited to role 1 on both sw119a and sw119b.
- **Counts of other-voice → wearer turns per tag**, without delays or horizons. Because we have seen these counts, the turn-taking *probability* is **not** used as an outcome here.
- DominicaCodas IDN counts per date and the run structure of named callers in row order for 2005–2010 dates with calves. We dropped a mother–calf design because the table has no within-recording times.
- The Project CETI coda-vowel-phonology focal metadata (whale names and tag-on times, licence unstated) was viewed only to cross-check names. The analysis does not use it.
- Thesis text for whale attributes (Gero 2012) and the literature summaries on the shared board.

## Reproduction (to be added with the scorer)

```sh
python3 -I experiments/listener_identity.py "$D/S01/sperm-whale-dialogues.csv" "$D/S01/DominicaCodas.csv" --details
```

Standard library only, with SHA-256 checks against [SOURCES.md](../SOURCES.md#s01-dominica-dialogues). A separate agent will reimplement the eligibility and the scores from this plan alone and compare every count.
