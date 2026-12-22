# Does adding depth help distinguish calls on the same day?

**Lower error can come from less variable predictions.** On manual labels,
adding depth to the simple model reduced the within-day error by .005345.
Prediction variance fell by .006491, enough to explain that gain even
though the covariance contribution was negative. The automated covariance
contribution was positive. Neither sign survived every date omission.

This is an exploratory diagnostic of [#1065](README.md) on recordings
shared with [#345](../../theories/current/ship-noise-vowel-audit.md).
The [local question](residual-plan.md) preceded the residual calculation
but was committed after scoring. The covariance split followed inspection
of that calculation. No new forecast, independent encounter or causal test.

## Calculation

Use the six held-out dates of the history panels in the context audit.
The simple model includes rhythm, duration, count and previous label
information. The full model also uses local activity, movement and
orientation. The earlier centered diagnostic subtracted means per block.
Here each date contributes one mean, with one scored tag per date.
For each day and model, Brier loss equals squared mean residual plus
population variance of residuals. Subtract the loss with depth from
that without depth. Positive values favor depth.

For predictions p before and q after adding depth, and binary label y,
the centered gain equals Var(p) − Var(q) plus 2 Cov(q − p, y).
The first term measures reduced spread. The second measures whether
the update co-varies with actual labels. It is scale dependent and
does not measure ranking accuracy. A constant-label day such as 114b
necessarily gives zero covariance. Test labels enter scoring only.

| Panel and baseline | Total gain | Squared mean term | Centered gain | Spread term | Covariance term |
|---|---:|---:|---:|---:|---:|
| Manual 800 simple | .007410 | .002066 | .005345 | .006491 | −.001147 |
| Manual 800 full | −.004489 | −.001063 | −.003426 | −.000195 | −.003231 |
| Automated 693 simple | .006061 | −.000419 | .006481 | .003904 | .002577 |
| Automated 693 full | −.002178 | −.001426 | −.000752 | −.000061 | −.000690 |

Equal weights across dates. Centered gains were positive on 4/6 and
5/6 simple dates, versus 2/6 for both full comparisons. All four
centered means retained their signs on deleting any date score without
refitting. Both simple covariance terms were positive on just two dates.
Their omission ranges were −.007817 to .004093 and −.001031 to .004796.
Only the manual full covariance term stayed negative throughout.
The panels overlap. Do not treat calls or label sets as independent.

## Replay

Run the [context replay](README.md#replay) first, keeping the same shell
and output directory. Then run from the checkout root

```sh
python3 -IB experiments/depth-context/residuals.py "$out"
```

The [script](residuals.py) checks both identities on each date and prints
components, averages and deletion ranges. @alitsvin with Codex regenerated
the predictions. A separate agent recomputed the components from the
archived predictions. Next compare against a depth-free shrinkage rule
estimated entirely on training dates and test on new deployments.
