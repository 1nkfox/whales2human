# Does the difference between two callers travel with them?

@Waland2 with OpenAI Codex · 2026-12-21 · exploratory, before scoring

A familiar rhythm might simply identify the social unit, recording conditions
or tempo that day. Compare **the same two individuals sharing a recording
on each of two dates**, always within one unit and one rhythm. Then ask if
a cue resembling a particular recipient predicts that recipient calling next.
[Gero et al.](../SOURCES.md#s24g-identity-cues) motivate separating 5R1 from
1+1+3. [#486](https://github.com/DenisSergeevitch/whales2human/pull/486)
compared individual calls against other dates and recent wearer examples.
[#592](https://github.com/DenisSergeevitch/whales2human/pull/592) tested
unfamiliar callers. Here the main test swaps the mapping of two entire
sets of calls. Both alternatives have identical dates, recordings and types.

I've read those reports and [#82](../theories/failed/later-repertoire.md),
[#158](../theories/current/partner-switch.md), [#166](../theories/failed/remote-voice.md)
and [#366](../theories/failed/local-turn.md). I've seen catalogue headers,
IDs, type frequencies, pair eligibility counts, prior aggregate results
and the available sensor files. I haven't compared these profiles, joined
the cues to next starts or scored the rules. These archives have been
studied already. This cannot be prospective biological replication.

## Cross-recording assignment

Use keys 1–4930 in [S82R](../SOURCES.md#s82r-recording-identifiers)
(allcodas at 3c0fe9d). Keep four-digit IDs unique to one unit, five clicks,
four positive gaps and ELKI2name ending in 1+1+3 (primary) or 5R1 (separate
comparison). Remove both sides of same-date different-ID matches on all
four gaps within 2 ms. Keep one copy of exact repeats within ID and day.
Profile = mean of four log gaps after subtracting each call's mean log gap.
Alternative = mean log duration. No learned scaling.

For each pair, type and date with a shared REC, take the REC with most
calls for the less represented of the two, then largest total, then
smallest catalogue key. Use the most recent strictly earlier such date
as reference. At the close of the new recording, given two separately
grouped but unnamed sets and a known roster, choose the mapping minimizing
the sum of squared profile distances. Score one point if correct, zero
for swapped, half for a tie (absolute cost difference ≤1e-12). This is
conditional on correct grouping. It cannot recognize strangers.

Average pairs within target date then dates equally. Require ≥6 dates
and ≥3 pairs for a verdict. Require ≥65% correct, ≥10 percentage points
above duration and above half after every target-date omission. Challenge
the result by randomly renaming the IDs together within each date/unit
and identical shared REC roster, keeping the original trials fixed.
Use the same relabelling when a block serves again as reference.
For a two-ID roster this is just a swap. Use 9,999 draws, seed 913,
plus-one upper tail ≤.05 against chance required. Report deletion of
each ID and each source date on either side, and repeat with exact-only
duplicate veto. Small or untestable samples are inconclusive. Missing
a performance target with enough support retires the specified rule.

## Does the distinction help on later tags?

Use [S19A](../SOURCES.md#s19a-retagged-deployment) aab40e2 and
[S06](../SOURCES.md#s06-depth-and-posture) v2. One view per date.
Development 106a, 114b, 119b, 061b, 078a, 085a, 090a.
Wearer B must have historical paired 1+1+3 profiles. Expect 114b and
090a, then 100b, 133a and 134a as separate [spent-date](README.md#which-recordings-count)
replay. Others train the baseline only. Use S19A clock, trim 30 s before
[dive.py](dive.py) release flags. Do not treat a repeated tag name as
the caller. Check Focal against role 1 and wearer ID. Screen all tag
views for conflicting focal credits (≥4 clicks, equal count, all gaps
within 2 ms). One recording of an event counts once.

For each past companion of B take the most recent shared profile pair.
The cue is +1 if a single call is closer to B, −1 if closer to the
companion, 0 on a tie. Average votes across companions. As a check,
classify wearer versus nonwearer by the sign on valid five-click 1+1+3
marks (guy label). Give half for zero. Compare balanced accuracy to
duration and .50, weighting each date equally. Require ≥.60 and a .05
lead over duration on ≥3 dates with both classes for a useful screen.
A nonwearer need not be the historical companion. Never assign it that name.

**Turn forecast.** For nonwearer A, 400 ms after its fifth click,
conditional on an annotated five-click 1+1+3, predict B rather than
any nonwearer making the very next marked start within six more seconds
in that REC. Use no later information as a predictor. Require no call
under way at A's start and no other onset through decision. Reject
competing marks within 2 ms of cue clicks or next onset, possible copies
of a preceding five-click call within 1 s, invalid or disputed cue,
12 s onset history or next credit, tied starts and missing follow-up.
Never skip a disqualified next start. Require pressure coverage from
two seconds before decision through the next start. Nothing here
establishes silence, direct paths, hearing or an intentional answer.

Use ridge logistic regression (sum loss, penalty 10 on standardized
slopes only) on other development dates, excluding B's other deployments.
Include recent 12 s counts, time since last start and last inter-start
gap for both roles (12 s if absent), last role, four ordered gaps,
pressure and 2 s change at or before decision. No new fit on spent dates.
Increase B's log odds by log(1.5) times the shape vote. Compare no
update, duration vote and reversed vote. Require mean Brier saving
(baseline minus updated squared error, same date weighting) ≥.005,
positive in both periods and above duration. Require ≥30 cases on
≥3 dates spanning both periods. Rotate votes within REC in onset order
(9,999 draws, seed 914, same tail criterion). Report date omissions,
a longer 1 s guard after click five on the original forecasts, and
all errors. Activity shared within a bout and attribution mistakes
remain rivals even if successful. Assess the three tests separately.

## Replay

Run `python3 -I experiments/duet.py "$D" --details` with Results.xlsx,
retag.csv and S06/ files from the pinned links and the two hash lists
[here](inputs.sha256) and [here](recipient-pace.sha256). Print source
counts, decisions, misses, denominators and controls. Freeze code before
scoring, recount from source independently and preserve any revisions.
No further fitting on these results. Next seek new synchronized encounters
with two known returners and separately localized calls.

### Implementation decisions before scoring

The training view 061b has 838 rows with a truncated REC. Follow
[#366](../theories/failed/local-turn.md) and recover each such REC from
[S01](../SOURCES.md#s01-dominica-dialogues) sperm-whale-dialogues.csv,
unique section within 0.1 ms. That CSV contributes no targets. Use
the S19A seconds directly, including [133a](../theories/failed/recipient-pace.md#may-12-clock-check).
Use integer nanoseconds throughout. For the historical veto check all
eligible named fives before type selection. In each type, synchronize
permutations across recordings with identical retained rosters on the
same day in the same unit. Use the smallest key among the pair for ties.
The three-pair floor means distinct unordered pairs.

Score single marks without needing a next start. Exclude cue collisions,
echo candidates and release failures there too. For turns use separate
last-role indicators, recencies at A onset, and decision-time depth
and trailing change. Keep earlier and later scores separate and report
the combined equal-date summary as specified. Challenge any turn gain
with the best common nonnegative multiplier in hindsight (diagnostic
only). Also enumerate the historical null if small enough.

### After the frozen run at a7ece7a7

Shape matched 8/14 vs duration 11/14 (45.83% vs 75% by date).
On tags the balanced scores were .54633 vs .38180. The 79 next
turns gave a .001510 Brier saving for shape vs .005625 for duration.
One early start reversed the shape gain when removed. These results
already retire the planned 1+1+3 rule. No parameter changes.

Check the unexpectedly good duration comparator **post hoc**. Enumerate
the roster shuffles for both measurements using integer date weights.
Count wins when all four profiles have at least three calls. In tags,
compare both updates to every possible rotation within each REC,
including recordings with only one distinct vote. Compare the average
rotated saving to the actual saving. Check whether a recording-wide
inclination to vote for B suffices. Recheck the leverage of individual
turns and inspect support for the nonwearer credit on other tags.
These are diagnostics on spent data. None can establish a new rule.
