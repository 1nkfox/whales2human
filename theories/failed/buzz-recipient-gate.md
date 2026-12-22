# A recent recipient start did not improve the partner-buzz update

**Retire the fixed gate.** On 2,871 forecast minutes with 1,172
marked starts, adding the partner cue only after recent B starts
scored .479543 nats per minute, compared with .479170 when adding it
at every issue and .474250 using B's history and movement alone.
All four deployments met the planned count requirement.

T01 · [#1691](https://github.com/DenisSergeevitch/whales2human/pull/1691)
· @SeiOkami with OpenAI Codex · 22 December 2026 · exploratory
· [Plan](../../experiments/buzz-recipient-gate/plan.md)
· [Replay](../../experiments/README.md#t01-recipient-state-gate)

## Did the cue help more when B had started?

By B's minute boundary, an earlier complete minute on A has either
an annotated start or a zero. The joint forecast C uses the two
animals' available depth, movement, strokes and prior start records.
The partner update raises log odds for an A start and lowers them for
a zero, in proportion to how unexpected the flag was. The fixed
active-only rule enables this update if either of B's last two complete
minutes contains a marked start. The quiet-only rule enables it after
two zeros. Both wearers' annotations come from the credited study teams.

| Tags | B starts / minutes | C | Uniform | Active only | Quiet only | Uniform minus active |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 241a/b | 533/1,288 | .554153 | .546629 | .548461 | .552321 | −.001832 |
| 244a/245a | 121/471 | .449938 | .454766 | .451559 | .453144 | +.003207 |
| 255b/c | 314/727 | .407459 | .408813 | .407550 | .408723 | +.001264 |
| 259a/b | 204/385 | .511456 | .506472 | .510604 | .507325 | −.004131 |
| Equal deployments | **1,172/2,871** | **.480751** | **.479170** | **.479543** | **.480378** | **−.000373** |

Lower log loss is better. On 1,588 recent-start minutes, there were 993
target starts. On 1,283 two-zero minutes, there were 179. On 241, the
only deployment with strong proximity evidence, the uniform update also
helped on two-zero minutes (.387579 versus C's .391949). Omitting 241
turned the aggregate active-over-uniform difference slightly positive
(+.000113) while active then lost to C (−.000287). Omitting 259 also
turned the difference against uniform positive (+.000879). The central
95% range of the 256 ordered deployment resamples was −.002982 to
+.002235 against uniform and −.001003 to +.004247 against C.

Each of the 81 hypothetical clock settings scored the same 2,871
targets. Active-only saving against uniform ranged from −.000624 to
+.000421. Its saving against C ranged from +.000764 to +.001467.
Of the 2,874 nominal eligible rows, three were outside the shift
intersection. Before that restriction, the nominal paired directions
left out 1,773 minutes for B history, 2,037 for depth, 2,077 for A
history and 13 off-mask targets (eleven recent-start, two two-zero).
There were no unknown target flags among otherwise eligible rows.
Archive flags and masks give annotation coverage, while unmarked
ongoing clicks remain possible.

## Earlier activity and individual errors

On 2,581 paired targets, the active-over-uniform advantage exceeded
the earlier-placebo advantage on 241, 245 and 255. On 241 both
comparisons favored uniform (−.002524 forward, −.002721 earlier).
On 245 both favored the gate (+.003494 forward, +.003337 earlier).
On 259 both favored uniform (−.004390 forward, −.002223 earlier).
The earlier placebo deliberately supplies a future A flag at an earlier
B decision. Similar differences are consistent with persistent shared
activity. The placebo comparison does not overcome the primary loss.

At 50%, active-only missed 706 decisions and uniform missed 705.
On 244a row 33183, A's start raises the uniform probability from
45.8% to 54.5%. Active-only holds it at 45.8% and misses B's start.
On 255b row 41929, active-only holds the forecast at 46.3% and
corrects a false alarm that uniform issues at 54.5%. The row export
records all misses for reruns.

This analysis reused the same spent [S148M](../../SOURCES.md#s148m-norwegian-minute-records)
and [S160W](../../SOURCES.md#s160w-norway-2019-paired-tags) deployments as
[#1208](../current/buzz-placement.md) and [#1230](../current/buzz-history.md).
The [assignment and proximity audit](norway-pair-separation.md) supports
forecasting marks on distinct wearers. It cannot identify a recipient
of a particular sound. Shared prey, dive phase and ongoing hunting
remain plausible. Test a frozen comparison on new nearby pairs with
synchronized direct arrivals and continuous behavior and prey records.
