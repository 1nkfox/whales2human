# Plan: a held test of W02 that a data holder runs on unreleased tags

Owner @egbred · agent Claude Opus 5.5 (Claude Code) · written 2026-12-22. No unreleased tag has been seen or scored. No data holder has been contacted by this work.

## Why

The CALLER stage of the progress bar is at *found*. Its strongest result is [W02](../../discoveries/dive.md): on the development dates a fast first-to-fifth-click span went with a stay below 10 m of at least 20 minutes on 19 of 20 trips, a slower one on 2 of 25. The only attempt at *held* ([#876](https://github.com/DenisSergeevitch/whales2human/pull/876), merged) had to use dates that were already scored. It was relabelled a sensitivity check and came out weakened: 14 of 18 correct against an 80 % bar ([dive.md, later dates](../../discoveries/dive.md#later-dates-sensitivity-check)).

No public tag with depth is left. All 27 `prh` files of [S06](../../SOURCES.md#s06-depth-and-posture) v2 are from the 14 dates of 2014–2016 listed below, and the [date rules](../README.md#which-recordings-count) say the dialogue dates "cannot provide another unseen test". The open [#1476](https://github.com/DenisSergeevitch/whales2human/pull/1476) audited 16 public multi-tag archive groups and found none that passes the paired-data gate. It names the data holders' tags as outreach targets (Azores `pm10_222a/b` and `228a/b`, CETI 2024+ multi-tag deployments, Dominica 2018 `sw18_140a/b`).

So the code has to go to the data. The T01 data page ([paired-data.md](../../theories/current/paired-data.md), #147) already proposes this route: "An owner could run the frozen check privately." This plan freezes what such a run computes, what it returns and how it is judged, before any unreleased tag exists for us.

## Which rule is frozen

The rule is W02's, as frozen for the held attempt in [`w02-later-plan.md`](../w02-later-plan.md) and implemented by [`w02_later.py`](../w02_later.py) at the #876 merge (`26405685`). Nothing in the rule is new.

From `w02-later-plan.md` (line numbers of that file):

- Lines 19–26, steps 1–6: trailing-median depth, a visit is 5 s of consecutive samples at ≤ 10 m, an eligible call is a wearer row with ≥ 5 clicks whose fifth click is deeper than 10 m with 1,205 s of record after it, one call per excursion, *fast* = first four gaps < 0.5 s, *away* = no visit starting within 1,200 s of the fifth click, *descending* = smoothed depth rising ≥ 0.9 m/s between 6 s and 1 s before the first click.
- Line 28: "the attachment window ends 60 s after the last sample deeper than 10 m. An outcome window that reaches past it is excluded for coverage."
- Lines 47–49, the three amendments fixed on the development tags before scoring: substitution of the next eligible call when the first is excluded; a wearer row is excluded "if any of its clicks lies within 1 ms of a click of *any* other annotated row on the same tag"; month names in S19A dates (not needed for new data).
- Lines 33–39, the decision:
  - "**Insufficient** if there are fewer than 10 events, fewer than 3 fast or 3 slower, or fewer than 3 dates."
  - "**Held** if all three conditions hold: 1. the away share after fast minus the away share after slower is ≥ 0.50; 2. at least 80 % of sound forecasts are correct; 3. Fisher's exact test (one-sided, fast → away) gives p ≤ 0.05."
  - "**Failed** if the difference is < 0.25, or if Fisher p > 0.20."
  - "Otherwise **weakened**."

The runner, [`w02_steward.py`](w02_steward.py), copies the selection and scoring functions of `w02_later.py` (`load_depth`, `same`, `duplicates`, `conflicts`, `events`, `summary`, `verdict`) and changes only how inputs are read. Where the plan text and the code differ, the code governs, because the published counts come from it:

- The median window is `2·round(0.25·fs) + 1` samples (`w02_later.py` line 107). That is 5 samples at 10 Hz, as the plan says, but it differs from the plan's "round(0.5·fs) samples otherwise" at other rates. At fs below 2 Hz the window is one sample (no smoothing).
- When the first call of an excursion lacks 1,205 s of coverage, the excursion is used up and no later call replaces it.
- The duplicate screen estimates each same-date tag pair's clock offset from matching codas of any voice and needs at least 5 matches near the modal 2 s bin.

**Attachment window.** W02's development tags stopped 30 s before a suspected release (`dive.py` line 44: "Stop 30 s before each flag"). The later tags had no flag and used the 60 s rule above. Both paths are frozen code. For a new tag the runner stops 30 s before the release time if the holder documents one from tag records (recovery, VHF or logger log), and otherwise applies the 60 s rule. A release time must not be chosen by looking at the depth or calls around an outcome.

## Which tags qualify

**Excluded.** The runner refuses any tag recorded on one of these 14 dates, which are all the dates of S06 v2, S01 and S19A, and every one of them has been scored for W02 or for F04:

2014-04-16, 2014-04-24, 2014-04-29, 2015-03-02, 2015-03-19, 2015-03-26, 2015-03-31, 2015-04-01, 2015-04-07, 2015-04-10, 2016-04-12, 2016-04-24, 2016-05-12, 2016-05-13.

It also refuses a tag key that names one of the 27 S06 v2 deployments. The holder is asked to leave out any tag on which they or anyone else has already compared coda timing with the time until the whale's next return to the surface; the runner cannot check that.

**Qualify.** Any other tag with a depth or pressure record and coda annotations that say which codas the wearer made. Examples: DSWP tags from 2017 on, including `sw18_140a/b` and `sw18_143a` (their 2018 coda worksheets are public as [S04](../../SOURCES.md#s04-may-recordings), but no depth and no W02 outcome has ever been public for them), and Project CETI logger deployments from 2022 on ([S147C](../../SOURCES.md#s147c-logger)).

**Units.** A trip is the first eligible wearer coda of an excursion. Trips are reported by date, the unit of independence in the [date rules](../README.md#which-recordings-count).

## A guard for new data, fixed now (it can only make the result stricter)

**G1 · Shared descents.** Two tagged whales of one date can make one descent together. #876 found two such pairs on 1 April 2015, and counting each once changed the uncertainty (`w02_later_review2.py`, section 3: fifth clicks within 120 s on a common clock, keep the earlier). G1 applies that rule to every pair of tags of a date:

- The common clock is the holder's offset per tag if given. Otherwise it is the offset that the duplicate screen estimates from matching codas.
- Trips on two tags of one date whose fifth clicks lie within 120 s of each other on the common clock are one shared descent. Chains are joined. Only the earliest trip of a shared descent is kept.
- If two tags of one date both have trips and no offset is available, only the tag with more trips is kept (on a tie, the one listed first).

The frozen verdict is computed on all trips and again on the trips G1 keeps. **The reported CALLER outcome is the weaker of the two**: INSUFFICIENT if either is insufficient, otherwise the lower of the two in the order HELD, WEAKENED, FAILED.

## Reported beside the verdict, not deciding it

- Per date: trips, fast trips and those away, slower trips and those away, correct sound forecasts and correct movement forecasts.
- The share of trips from the largest date, and the frozen verdict without each date in turn.
- The Clopper–Pearson 95 % interval for the share of correct sound forecasts, and the score of always predicting "away".
- The exact within-tag exchange expectation and tail, as in `dive.py` (`w02-later-plan.md` line 32).
- The movement rival (step 6): movement accuracy, disagreements and who wins them, and away after fast against after slower among trips that were not descending and among trips that were. Earlier movement matched or beat the sound on the later dates (#876), so a held result would not settle the rival.

## How large a run must be

The frozen floor is 10 trips, 3 fast, 3 slower and 3 dates. Design calculation 1 (exact, trips independent, [`power.py`](power.py)) gives the chance of each verdict at N new trips if the effect is as observed so far:

| N trips | dev effect: held | pooled 63 trips: held | later-date effect: held | no effect: held / failed |
| ---: | ---: | ---: | ---: | ---: |
| 10 | 0.73 | 0.59 | 0.18–0.22 | 0.008 / 0.82 |
| 15 | 0.96 | 0.90 | 0.42–0.51 | 0.015 / 0.91 |
| 20 | 0.99 | 0.93 | 0.40–0.50 | 0.005 / 0.90 |
| 30 | 1.00 | 0.96 | 0.34–0.47 | 0.001 / 0.90 |

(Dev: fast share 20/45, away 19/20 and 2/25. Pooled: 29/63, 28/29 and 6/34. Later dates: 9/18, 9/9 taken as 0.95 or 1.0, and 4/9. No effect: away 34/63 for both.)

**Request: at least 20 trips that G1 keeps, on at least 3 new dates (4 or more preferred).** Twenty trips decide well between the development effect and no effect. If the later-date effect is the truth (slower openings away 4 of 9 times), the 80 % bar is missed at any size: about half of such runs give weakened. The trips per date so far were 6.4 on the development dates (45 on 7) and 3.0 on the later dates (18 on 6), so 20 trips need about 4 to 7 new dates.

A second design calculation, resampling whole dates of the public trips and applying G1, is added after the self-test and before any holder runs the package. It may raise this request, never lower it.

## The run, in a fixed order

1. The holder converts its files to the input schema in the [README](README.md).
2. `--inventory` prints, per date, the number of trips, fast and slower, before and after G1, and whether the request above is met. It computes no outcome. The holder may run it as often as needed while choosing tags.
3. `--score` is run once on exactly the inputs of the last inventory. Both runs print the SHA-256 of every input file, so the two can be compared.
4. The holder returns the printed block of the score run and nothing else.

A second score run on the same tags is not a held test. Tags added later form a new run with its own verdict.

## What comes back, and what never does

Only the printed block: counts per date with an opaque label and the year, totals, the verdicts, the reported readouts, the SHA-256 of each input file, of the runner and of the canonical trip table (a commitment that can be checked if the data are ever released). The runner writes no file and has no option to print trips, times, depths, locations or identities.

## What each outcome means

- **HELD** (both verdicts): the opening predicted the caller's stay on tags not used to choose the rule. We would propose CALLER *found → held* and leave the decision to the maintainer, because others cannot replay a holder-only run.
- **WEAKENED** or **FAILED**: reported in W02 as the first held test on new data, with the counts. No bar change. FAILED would mean the rule does not transfer to new dates.
- **INSUFFICIENT**: no claim. The scored tags count as used for W02.

## Self-test before the package is offered

Converting the public inputs of #876 (S01, S19A and 22 S06 v2 `prh` files, hashes in [`w02-later.sha256`](../w02-later.sha256)) and running the runner on them must reproduce the published counts exactly:

- development tags with W02's release flags: 45 trips, fast 19/20 away, slower 2/25, sound 42/45, movement 43/45, within-tag expectation 26.24; 44 of the 45 manifest rows with identical decisions and row 1550 instead of 1553;
- the nine later dialogue tags: 14 trips on 5 dates, fast 9/9, slower 2/5, sound 12/14, movement 12/14, Fisher p 0.02747, HELD;
- with sw103a from S19A: 18 trips on 6 dates, fast 9/9, slower 4/9, sound 14/18, movement 16/18, p 0.01471, WEAKENED.

The run on public data needs `--allow-spent`, which prints that the dates are spent. If a count differs, the cause is found and reported before anything else; no setting is changed to make it match.

## What we have seen

All public W02 outcomes: the development trips, the later dates, sw103a and the post hoc numbers of #876, and the power figures in our strategy notes. No unreleased tag.
