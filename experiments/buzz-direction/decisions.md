# T-368 decisions

## Before whale scores

[Original plan](https://github.com/9yocat-rgb/whales2human/commit/228ddd5f2a7741f0bc0ca5b1940e0ed3b9e57d7a)
and [draft #368](https://github.com/DenisSergeevitch/whales2human/pull/368).
All dates exploratory. Reconstruct the minute comparison at
[#339 revision 51e08e8e](https://github.com/ildarshidullin-png/whales2human/blob/51e08e8e8be8237243dc6226d267ce27fbf9efc9/experiments/buzz_copy.py)
from the inputs, without running that branch. Keep its extra donors
only in this audit. Its risk difference conditions on B's previous
two flags, a 20 m depth split and change exceeding 10 m up or down
within each ordered pair. For each cell with n1 marked and n0 unmarked
A minutes, weight the difference in B start fractions by n1 n0 / (n1+n0).
Also check the physical keys in all cells, including those with no contrast.

Use numeric times in tenths of a second. Issue at B's depth measurement.
For each five-minute history, include end depth, log(1 + nonnegative
depth), signed and absolute last depth change, signed net and summed
absolute changes, and last and mean stroke counts. For B include its
two flags before the three zeros. Add A's four flags before the cue,
both movement histories as above, absolute difference between endpoint
depths, and cue lead in seconds for context. A's end depth is the next
boundary after the cue, already past. Require that depth, even at the
end of a deployment. No tag names, inferred states or later measurements
enter the models. The binary endpoint is a **new marked start**, not
the onset of all clicking.

Standardize on the training rows, penalize the sum of squared slopes
by 5 in summed logistic loss and leave intercepts free. Use the same
penalty for all three fits to limit unstable slopes in small groups.
No tuning. The prespecified odds ratio 1.5 compares an extra start
against zero at fixed predicted probability q. Larger score savings
favor the cue. A nonpositive derivative of **saving** at zero rules out
a benefit for the entire positive-weight family by concavity.

Use exactly the same B rows, histories and q when substituting a later
A flag on common coverage. Shift residuals by an independently drawn
nonzero number of eligible slots per ordered pair, leaving singletons
fixed. Start each phase with NumPy seed 20261220. Use add-one upper tails.
For descriptive uncertainty enumerate all ordered resamples of the
deployment means with replacement and report 2.5% and 97.5% quantiles.
Also delete each group and each 600 s clock block of decisions in turn.
Keep fitted forecasts fixed. These checks do not turn individual minutes
into independent trials.

Only synthetic data scored before this commit. With seed 368, two 12,000
minute grids offset by 30 s, marginal probability .25 and one-way
copy probability .20, forward and backward pooled differences were
+.099958 and +.100046. Hiding subsequent measurements and flipping
cue and outcome flags left a synthetic decision's features unchanged.
Restricted the future calculation to measured flags after a warning on
missing synthetic controls. No data-based adjustments.
