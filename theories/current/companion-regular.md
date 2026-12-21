# T-539 · Do companions call regularly while the tag wearer descends?

**Other whales' codas near a descending tag wearer were mostly regular.** Within 60 s of the wearer's calls in steep descent, 142 of 338 companion codas were regular (0.42), against 70 of 653 near its level calls (0.11). The planned within-tag difference was **+0.41 over 8 tags, p = 0.0001** (threshold ≥ 0.2 and p < 0.05). It is not yet a listener result: the companions may simply have been descending too.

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
| D2 · companion calls that are the other wearer's own calls, by that whale's own state | wearer descending, companion level: 2 of 3 regular. Wearer level, companion descending: 0 of 4 regular |

The effect is weaker on the later dates and rests on 3 tags there, but it keeps its sign and clears both planned thresholds.

## Strongest rival: the companions were descending too

S2 does not separate the two explanations. If companions dive with the wearer, they descend while it descends and ascend while it ascends, and their own movement alone would give exactly the S2 pattern. Companion depth is unknown except on days with a second tag. D2 found only **7** companion calls that match the other wearer's own calls. Their direction is against the rival (regular calls followed the wearer's descent, not the caller's own), but 7 calls cannot settle it.

## What would settle it

1. **Prediction, frozen here:** on new synchronized tag pairs, codas of whale B within 60 s of whale A's steep-descent calls will be regular more often than near A's level calls, **with B's own state held fixed** (B level in both cases). Count against it: a within-pair difference below 0.2, or a difference that vanishes once B's own state is matched.
2. Annotations that identify the companion caller independently of timing (the [voice-marker audit](voice-marker.md) found possible caller mismatches on 31 March 2015).

## Claim limit

Association only, on 8 tags from one population. No listener response, no cause and no meaning is claimed. S1 halves the tags, so misattributed wearer calls are not fully excluded. The progress bar does not move.

## Reproduce

```sh
D="$HOME/whales2human-inputs"
python3 -I experiments/w02_companions.py --dialogues "$D/S01/sperm-whale-dialogues.csv" --tags "$D/S06"
```

Inputs and SHA-256: [w02-companions.sha256](../../experiments/w02-companions.sha256). S06 files are the v2 `*prh10.mat` records used by W02 and its later tags. Needs numpy and scipy; about 15 s.
