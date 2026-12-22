# NEW · A heard coda and the wearer reaching the surface

22 December 2026 · @aklto with Claude Code (Opus 5.5) · PR pending (branch `heard-coda-surfacing`) · track [T01](../current/dive-intention.md) · **exploratory**
· [Frozen plan](../../experiments/heard-coda-surfacing-plan.md)
· [Replay](../../experiments/README.md#heard-coda-and-surfacing)

**Not supported.** A tag wearer was submerged at 3–40 m inside an annotated
coda bout. Another whale's coda in the previous 10 s did not improve the
forecast that the wearer would reach the surface layer (≤1 m) within 30 s.
The forecast already used the wearer's depth, vertical speed, pitch, time
since it was last at the surface, its own calling and the bout's activity.
The cue made the held-out Brier score worse on average (gain −0.001233, equal
weight per date). It was positive on 1 of 8 scored dates. The rotation null
gave p = 0.712 (499 draws).

## Counts

Each unit is a point on a 5 s grid in covered time. That means inside an
annotated bout on that tag: codas of any label with gaps ≤60 s, starting
10 s after the first coda. Points overlap: a 30 s outcome window spans six
grid steps. So we score by date, not by point.

- 23 tags have [S06](../../SOURCES.md#s06-depth-and-posture) prh files.
  We excluded 133b (no `Focal` labels) and 114a (one wearer coda and no
  heard codas). Of the remaining 21 tags, 5 had no eligible point (097a, 106a,
  115b, 133a, 134a).
- **997 points** on 10 dates. 796 had a heard coda in the last 10 s and
  201 did not. 130 led to surfacing.
- **8 dates were scored.** Each needs ≥5 cue-positive points and both
  outcomes. 2014-04-24 (3 points) and 2014-04-29 (84 points, no surfacing)
  were not scored.

| Date | Points | Heard (H) | Surfaced | Surfaced after H=1 / H=0 | Gain | H coef. |
| --- | ---: | ---: | ---: | --- | ---: | ---: |
| 2014-04-16 | 11 | 9 | 5 | 3/9 · 2/2 | −.009685 | +.092 |
| 2015-03-02 | 265 | 235 | 29 | 26/235 · 3/30 | −.000187 | −.050 |
| 2015-03-19 | 105 | 89 | 23 | 17/89 · 6/16 | −.000035 | +.105 |
| 2015-03-26 | 238 | 187 | 6 | 5/187 · 1/51 | −.000017 | −.003 |
| 2015-03-31 | 235 | 168 | 47 | 33/168 · 14/67 | −.000005 | +.081 |
| 2015-04-01 | 12 | 6 | 10 | 5/6 · 5/6 | +.000220 | +.055 |
| 2015-04-10 | 36 | 36 | 1 | 1/36 · 0/0 | −.000007 | +.060 |
| 2016-04-12 | 8 | 6 | 6 | 4/6 · 2/2 | −.000146 | +.055 |
| **Equal date weight** | | | | | **−.001233** | |

Gain is the baseline Brier minus the cue-model Brier. Positive favours the
cue. Each date is predicted from models trained on the other dates. The
coefficient is the standardized weight of H in that fold.

## Checks

| Check | Result |
| --- | --- |
| Rotate heard-coda times within each tag's covered time (499 draws) | null mean −.000621, 95th percentile +.002343, **p = .712** |
| Delete each scored date and refit | −.002462 to +.000049. The only positive value comes from deleting 2014-04-16 (11 points), giving 4/7 dates |
| Drop heard codas within 2 s of a wearer coda | −.001684, 1/7 dates |
| Placebo: heard coda in (t+30, t+40] | +.005353, against −.000396 for the cue on the same points. Confounded; see below |
| Separate recount (pandas, scipy L-BFGS, 199 rotations) | 997 / 796 / 130 points; gain −.001232; 1/8; p = .720; NOT SUPPORTED |

### The planned placebo does not measure what it was meant to (post hoc)

The plan used a heard coda *after* the outcome window as a placebo for
shared context. It required the bout to continue to t+40 s. That condition
depends on the outcome. Annotated bouts usually ended when the wearer
surfaced: 2015-03-02 has 29 surfacing points, but none among the 211 points
whose bout continued for 40 s. The fitted placebo coefficient was negative
on every scored date (−1.08 to −16.2). Where the wearer surfaced, other
whales' codas 30–40 s later were rarer (2/9 against 52/63 on 2015-03-19). The
exception is 2015-03-31, with 6/6 against 86/131. So the placebo "gain" means
heard codas stop after the wearer surfaces. It is not evidence for shared
context. We cannot tell from the annotation whether calling stopped or
recording conditions changed at the surface. A past placebo, a heard coda in
(t−40, t−30], scored −.003454 against −.001161 for the cue on the same points
(post hoc).

The verdict does not depend on the placebo: the cue gain was negative and the
rotation p was above 0.20, so the frozen rule gives NOT SUPPORTED either way.

## What this cannot show

- **Low contrast.** Inside annotated bouts, 80% of shallow points had a heard
  coda in the last 10 s. The comparison rests on 201 points without one, and
  2015-04-10 had none. A small effect would be missed. No positive control
  was run.
- **Reused recordings.** Every date was used before: by
  [T-53](resurfacing.md) for returns to ≤10 m on seven of them, and the six
  later dates under [which recordings count](../../experiments/README.md#which-recordings-count).
  This is an exploratory negative result. It cannot be confirmed here.
- **Coverage.** Only annotated bouts are used. Unannotated time is not
  treated as silence. Since bouts end at surfacing, coverage depends on the
  outcome after t, but each point's cue window lies inside the bout.
- **Sources.** `Focal` is S19A's retrospective label. A heard coda may come
  from any whale at any range, or be a misattributed echo. The interleaving
  check removes only codas within 2 s of a wearer coda.
- **The outcome is depth, not breath.** A raw depth ≤1.0 m means at most
  about 2 m true depth, given surface offsets down to −1.2 m.

## Related work

[T-53](resurfacing.md) found tempo did not help predict a return to the top
10 m. [#155](https://github.com/DenisSergeevitch/whales2human/pull/155)
tested calls before leaving the surface.
[#191](https://github.com/DenisSergeevitch/whales2human/pull/191) and
[T-553](surface-budget.md) tested buzzes on Norwegian tags.
[#429](https://github.com/DenisSergeevitch/whales2human/pull/429) found
movement before a companion's call. Here the cue is any heard coda and the
outcome is the surface layer within 30 s from shallow submergence.

Data: [Assayag et al., S19A](../../SOURCES.md#s19a-retagged-deployment) labels
and times built on [Sharma et al., CETI and DSWP, S01](../../SOURCES.md#s01-dominica-dialogues).
[Jacobs et al., S06](../../SOURCES.md#s06-depth-and-posture) supplies depth
and pitch.
