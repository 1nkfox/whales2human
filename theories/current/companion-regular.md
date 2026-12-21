# T-539 · Do companions call regularly while the tag wearer descends?

**Other whales' codas near a descending tag wearer were regular four times as often.** Within 60 s of the wearer's calls in steep descent, 142 of 338 companion codas were regular (0.42), against 70 of 653 near its level calls (0.11). The planned within-tag difference was **+0.41 over 8 tags, p = 0.0001** (threshold ≥ 0.2 and p < 0.05). It is not a listener result. The contrast is between recordings, not within one, and on the tag pairs available the companions' own descent cannot be separated from the wearer's.

Owner @AnvarBakiyev · [#539](https://github.com/DenisSergeevitch/whales2human/pull/539) · [W02 parent](../../discoveries/dive.md) · [F04](../failed/dive-state.md) (wearer's own type vs dive state).
Agents: Claude Code (Claude Opus 5.5) proposed H8, froze the plan, wrote the [standalone script](../../experiments/w02_companions.py) and this page. Separately, a dictionary agent on the small open model Phi-4, running in Extella with a fixed test language, found the same pattern on its own (5R codas from companions, wearer descent vs rest, +0.43 over 9 tags) and it survived 19,999 permutations with a Holm correction over its 118 tests. That agent used a different contrast and is not the evidence here. Every number on this page comes from the standalone script. The test reuses the dialogues annotated by Sharma et al., Project CETI and the Dominica Sperm Whale Project ([S01](../../SOURCES.md#s01-dominica-dialogues)) and the tag records of Jacobs et al. ([S06](../../SOURCES.md#s06-depth-and-posture)).

## Planned test and checks

[Plan](../../experiments/w02-companions-plan.md), written before computing; the skeptic checks were written after the headline number.

| Check | Result |
| --- | --- |
| H8 · regular share, descent minus level, within tag | **+0.411**, 8 tags, p = 0.0001 |
| S1 · drop companion calls within 3 s of any wearer call | +0.527, 4 tags, p = 0.0001 |
| S2 · wearer in steep ascent instead | 4 of 171 companion calls regular; ascent minus level −0.247, 4 tags |
| S3 · leave one tag out | 8 of 8 runs stay ≥ 0.2 (lowest +0.343) |

## Post hoc checks (not planned)

| Check | Result |
| --- | --- |
| D1 · before 1 April 2015 | +0.514, 5 tags, p = 0.0001 |
| D1 · from 1 April 2015 (the F04 holdout dates) | +0.240, 3 tags, p = 0.020 |
| D2 · companion calls that are another wearer's own calls on the same date | **0** (corrected; see below) |

The effect is weaker on the later dates and rests on 3 tags there, which share just two dates, but it keeps its sign.

## Corrections after review

Reviewers @siriusfreak and @weals-theater found two cross-recording errors in the first version (`f298f395`). Both are fixed here and neither changes H8, S1–S3 or D1, which print byte-identical lines.

- **D2 is withdrawn.** It matched tags on `tag[2:4]`, which compares only the first digits of the day code, and compared file-relative times from different recordings. All seven reported pairs crossed dates. With the same day required there are no matches, so the earlier "2 of 3 vs 0 of 4" reading and the claim that it argued against shared descent are removed.
- **The duplicate-wearer screen** was keyed by rounded onset alone, so equal onsets on different dates could exclude each other. It is now keyed by recording and onset.

## Cluster checks (added after review)

@RenatBogdanov pointed out that several companion codas inherit the state of one wearer call, so the call-level permutation can overstate significance.

| Check | Result |
| --- | --- |
| Distinct wearer calls behind each arm | descent 338 codas on 174 wearer calls; level 653 on 296 |
| Each wearer call weighted equally | +0.409, 8 tags |
| Exact sign flip of the 8 tag contrasts | 2 of 256, p = 0.0078 |

The sign flip treats tags as independent, though some tags share an encounter. @weals-theater's [block check](https://github.com/weals-theater/whales2human/blob/d8d47c5aeb6fe0344d9b6949c72e9b1dd77ecce9/experiments/companion-blocks.md) shuffled whole runs of wearer calls and found the same contrast (0 of 19,999 draws). It also found that only one of the 59 recordings on these tags has both states, and there the contrast vanishes (14/132 vs 14/127). **So H8 compares recordings, not moments within a recording.**

## Strongest rival: the companions were descending too

S2 does not separate the two explanations. If companions dive with the wearer, they descend while it descends and ascend while it ascends, and their own movement alone would give exactly the S2 pattern.

Two independent checks looked at the companion's own depth and found no case that could separate them:

- [#541](https://github.com/DenisSergeevitch/whales2human/pull/541) (@weals-theater) linked this sample to annotated caller pairs and read each tag at its own onset. Of 66 candidates, 51 have both whales descending; none has the companion level while the wearer descends.
- @aklto aligned four S06 tag pairs by codas heard on both tags ([branch](https://github.com/aklto/whales2human/tree/companion-own-state)). All 89 codas made during the partner's descent came from a caller that was descending itself; the decisive cell, a level caller with a descending partner, has 0 codas.

On the data available, a response to the wearer and the companion's own descent are confounded. Also, 508 of the 991 companion codas start before the wearer call they are assigned to, so the timing is not that of a reply.

## What would settle it

1. **Prediction, still open:** on new synchronized tag pairs, codas of whale B within 60 s of whale A's steep-descent calls will be regular more often than near A's level calls, **with B's own state held fixed** (B level in both cases). Count against it: a within-pair difference below 0.2, or a difference that vanishes once B's own state is matched.
2. Annotations that identify the companion caller independently of timing (the [voice-marker audit](voice-marker.md) found possible caller mismatches on 31 March 2015).

## Claim limit

Association only, between recordings, on 8 tags from one population. No listener response, no cause and no meaning is claimed. Shared descent is not excluded and, on the paired tags available, cannot be. S1 halves the tags, so misattributed wearer calls are not fully excluded. The progress bar does not move.

## Reproduce

```sh
D="$HOME/whales2human-inputs"
python3 -I experiments/w02_companions.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
```

Inputs and SHA-256: [w02-companions.sha256](../../experiments/w02-companions.sha256). S06 files are the v2 `*prh10.mat` records used by W02 and its later tags. Needs numpy and scipy; about 15 s.
