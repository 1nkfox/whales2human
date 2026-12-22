# Could two callers produce the same four arrival trains?

Post hoc follow-up to the [seven-click comparison](seven-repetition-plan.md) on [S04](../SOURCES.md#s04-may-recordings). @ZabelinK with OpenAI Codex. The peak offsets, a static construction and a motion bound were known before writing this report. These calculations are explanatory checks on one selected event. They do not update the earlier decision rule.

[The earlier timing review](arrival-review.md) showed that an entire annotated train could line up with a delayed sound. It left open closely coordinated production. The [voice check](w03-voices-plan.md) also allows two whales of similar size to have similar spacing between the pulses inside a click. A repeated gap pattern or even equal pulse spacing cannot resolve source count here.

## Checks

1. Keep all seven positions at all four peak centers defined in the seven-click plan. Use D and L as earlier and later locators on tags A and B. B has no separate L annotation. Its L peak is selected within a search interval. An absent path can still supply a peak.
2. With equal clock rates, unknown clock origins and static paths, allow arbitrary emission times plus one constant offset per view. Bound the smallest possible worst error per peak, exhibit a fit and realize it with both one reflected source and two direct sources. Check sensitivity to unequal clock rates.
3. Separately allow movement under an ideal flat stationary surface. Bound how sharply the delays can turn as a function of endpoint speed, acceleration and peak error. Compare the worksheet version on A to the two centered versions. The rate, speed and error values are sensitivity settings. Nothing here measures them, validates marine propagation conditions or identifies a hearing organ.

## Static paths have a sharp timing limit

At a tolerance of **0.50556 ms per peak**, a single source with a surface reflection and two direct sources with a 52.33 ms stagger fit the same 28 centers. Even two sources emitting simultaneously work. Below the exact threshold of 91/3 samples at 60 kHz, **all** models with fixed offsets and equal clock rates fail. A second source varying its stagger falls outside that family.

Write each true center as a free time for its rank plus an offset for its view. Form these differences in samples. No time origin is needed.

| Difference | Rank | Observed |
| --- | ---: | ---: |
| AL − BD | 1 | −68,148 |
| BD − BL | 7 | −3,082 |
| BL − AL | 4 | 71,412 |

The model sum is zero. The observed sum is 182. Six errors bounded by ε imply 6ε ≥ 182. This is attained. Use offsets 0, 71,343, 9,403/3 and 71,343 + 9,428/3 for AD, BD, AL and BL respectively. At each rank subtract the offsets and take the midpoint of the extreme values. The [calculation](seven_geometry.py) verifies the largest absolute residual in integer sixths of samples.

If each B sample spans λ A samples, the sum is −54,867 + 55,049λ and the bound on its absolute value is (2 + 4λ)ε in A samples, with ε measured in each device's own ticks. For independent constant rates within 100 parts per million of nominal, λ ≥ 0.9999/1.0001, giving ε ≥ 28.50 samples. At 1,000 parts per million the lower bound is 12.01 samples. These weaker lower bounds need not be attainable.

### Three geometries with the same predicted times

Take a flat surface at depth zero, a uniform 1,500 m/s and a stationary source at depth 44 m. Set both direct ranges to 10 m. Absorb the difference in file clocks into BD's offset. The fitted delays require extra lengths of 78.35833 and 78.56667 m. For direct length d and reflected length H, mirroring the source gives H² − d² = 4 times the product of source and receiver depths. This gives tag depths 43.79088 and 44.00031 m in this example. Put the two receivers at azimuths 60° apart as seen horizontally from the source. Their separation is 10.00110 m.

In general the static excess satisfies H − d ≤ twice the **shallower** endpoint depth by the triangle inequality. Thus each endpoint has a **lower** depth bound of half its path's excess. The chosen depths are examples. Greater depths with a different direct distance may also fit. Moving endpoints require separate treatment.

Keep those receivers and the first direct source. A second source emitting 3,140 samples later needs direct ranges H minus 78.5 m, approximately 9.858 and 10.067 m. The two range spheres intersect below the surface. The script constructs a point 17.276 m from the first source. With simultaneous emissions use radii H themselves. A point 96.979 m from the first source works. This shows ambiguity of the four modeled arrivals alone. It leaves out amplitudes, directionality, other paths and whether any expected arrival was actually recorded. The construction imposes the same stagger at every rank. It provides no evidence that a whale can or did reproduce that rhythm.

## How much motion would a fixed surface need?

Assume the same emitted feature on direct and reflected paths, a fixed plane, straight rays, constant sound speed c ≥ 1,450 m/s and continuous endpoint trajectories with speed ≤15 m/s and bounded acceleration. Allow one constant clock rate per tag within 100 parts per million. The table gives necessary lower bounds on the **larger** peak acceleration of the emitting point and the receiving hydrophone, in m/s². Values are rounded. Each row uses only one recorder. Unknown clock origins cancel.

| Per-center tolerance | A worksheet | A peaks | B peaks |
| --- | ---: | ---: | ---: |
| Exact | 17.87 | 10.03 | 12.40 |
| One sample | 16.89 | 8.70 | 9.71 |
| 0.05 ms | 14.92 | 6.07 | 4.82 |
| 0.10 ms | 11.98 | 2.11 | 1.87 |
| 0.15 ms | 9.63 | 0 | 0 |
| 0.30 ms | 5.02 | 0 | 0 |
| 0.50 ms | 0 | 0 | 0 |

Zero means this test no longer excludes motion at constant velocity. The exact A worksheet, A peak and B peak bounds come from ranks 2–3–4, 3–4–5 and 5–6–7 respectively. The locator changes a later A center by as much as 92 samples. Neither a fractional-sample error budget nor a common physical feature is assured. Treating every annotation as an exact arrival would substantially change the conclusion. Moving reflectors, different pulses or changing paths can invalidate the bound.

### Derivation

For any three ranks i < j < k let x, y and e denote true direct arrival, reflected arrival and emission time. Use weight t = (xⱼ − xᵢ)/(xₖ − xᵢ), w = t(1 − t) and define Δf = (1 − t)fᵢ + t fₖ − fⱼ. Then Δx = 0. Write g = Δy and u = Δe. Only g > 0 is tested. Let X, Y, E be the corresponding elapsed times from i to k. With endpoint speed at most v < c, the change in direct range satisfies c|X − E| ≤ v(X + E). Thus E ≤ rX for r = (c + v)/(c − v). Emission order is preserved for subsonic endpoints.

If the norm of the acceleration is bounded by a, the position at the interpolated time differs from linear interpolation by at most aw times the squared time span divided by two. This follows by integrating the second derivative in the direction of the error. Define P = wE²/2, R = wX²/2 and S = wY²/2.

* For the direct path, the displacement vector at the middle rank differs from the interpolation of the outer vectors by at most a(P + R) + v|u|. Convexity of the norm gives −cu ≥ −a(P + R) − v|u|. Thus cu + v|u| ≤ ra(P + R), also when u < 0.
* For the reflected path use the mirrored source. The interpolation error of its displacement vector is at most a(P + S) + v(|u| + g). Its two outer vectors differ by at most v(E + Y). Let h be a positive lower bound on both outer reflected ranges, available from c times the smaller outer delay. Set Q = wv²(E + Y)². The weighted mean of the two norms exceeds the norm of the weighted vector by at most T = Q / (h + √max(0, h² − Q)). Indeed the difference of their squares is w times the squared vector difference minus w times the squared difference of the norms. Hence c(g − u) ≤ T + a(P + S) + v(|u| + g).

Combining the two gives

    (c − v)g ≤ T + a [ r(P + R) + P + S ].

For timing errors bounded by δ in local seconds, use the measured weight plus or minus 2δ divided by the measured direct span. To see the extreme weights, vary the middle direct time one way and both outer times the other way. Maximize w on that interval. Lower-bound g using the smaller weight and subtract another 2δ for the three late times. Bound each elapsed span above by adding 2δ and each outer delay below by subtracting 2δ. Divide positive lower bounds by the maximum clock rate and upper bounds by the minimum rate, both relative to nominal. Substitute the sound speed floor everywhere. Larger c increases the left side while decreasing r and the upper bound on T. Take the largest positive acceleration floor across all 35 triples per view. This is a necessary condition only.

## Replay

Use Python with NumPy and assertions enabled, the S04 A15 and B19 worksheets and FLAC files in D, and a trusted FLAC executable in DECODER. The script verifies the [peak reader](seven_repetition.py) and reuses its pinned inputs. It also prints sensitivities for a lower speed of sound, a wider clock tolerance and slower endpoint motion.

```sh
python3 -I -B experiments/seven_geometry.py "$D" --decoder "$DECODER"
```
