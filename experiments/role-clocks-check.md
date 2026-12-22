# Representation check after the main scores

The [original plan](role-clocks-plan.md) stays fixed. Its V to V+I gain
was +.0024617 on 521 starts. The actual second clock failed against its
rotation. This additional check is **post hoc**, on the same recordings.
It tests the estimator, with no new biological prediction or threshold.

The parent uses ridge on individually standardized columns. Write S=1
for B,C sharing a label and g for each gap term. The model already
contains S and g. Using (1-S)g instead of Sg leaves exactly the same
linear functions available since (1-S)g = g - Sg. Ridge need not assign
the same penalty to the same fitted function. Test both codings at the
unchanged .05. As a control, add a second copy of S alone. This adds
zero observations and zero information, but allows the coefficient to
be split across two columns, halving its effective penalty. Neither
check is eligible to replace the frozen result.

Show both comparisons on the 970 parent starts (A baseline) and the
521 two-clock starts (V baseline). Use the same date and loss rules.
If the conclusion changes under recoding, report that dependency. If
duplicating S works as well as the interaction, the score alone need
not imply different slopes. Check the original two-clock computation
by independently extracting the cohorts and fitting a raw-scale ridge
system with an unpenalized intercept.
