# A fixed budget cannot restore 80% power when best log growth is nonpositive

[Added after the growth calculations](uniform-plan.md). This statement
does not require the simulated counts. It applies to independent groups,
including nonidentical laws and repeated visits nested in a group. Fix
the group count and the analysis in advance. Do not monitor crossing
or choose among several analyses.

Let Yᵢ be the log of the **largest** possible factor for group i,
using all absolute differences with their original weights. For an
inactive group take Yᵢ = 0. At the .10 s margin each lies between
log(.955) and log(1.855) since the two waits are capped at 2 s.
Suppose the Yᵢ are independent and the **sum** of their expectations
is nonpositive. Then

**P(any assignment of signs can pass the fixed test) < 5/8.**

This is an upper bound, with no claim of sharpness. It drops the
minimum counts. If the mean condition fails this argument says
nothing about power. It is a statement about a design law, not the
log computed from one observed panel.

## Proof

The sum S of Yᵢ must reach log(20) > 2.9. Let V be its variance.
For V ≤ 14, the one-sided variance inequality gives

    P(S ≥ log(20)) ≤ V / (V + 2.9²) ≤ 14 / 22.41 < 5/8.

Indeed, apply the squared-moment bound to S − E[S] + V/2.9 at
2.9 + V/2.9. This also handles V = 0.

Now V > 14. Write Xᵢ = (Yᵢ − E[Yᵢ])/√V, W = ΣXᵢ and Wᵢ = W − Xᵢ.
The sum of E[Xᵢ²] is one. Each Xᵢ lies in an interval containing
zero of width at most b = .7/√V since log(1.855/.955) < .7.
It suffices to bound P(W > b), as S ≥ log(20) implies W > b.

Here is a direct smoothed normal comparison using the normal Stein
equation. Define

    f(w) = −½ ∫₀^∞ exp(−|w|t − t²/2) dt,      g(w) = w f(w).

For w ≠ 0 integration by parts gives
f′(w) = g(w) + 1{w > 0} − ½. The function f is continuous and
absolutely continuous on every finite interval. The value of f′ at
zero can be ignored in the integral below. Also g is Lipschitz with
constant 2/3. In fact integration by parts gives

    g′(w) = −½ ∫₀^∞ t² exp(−|w|t − t²/2) dt,

including its continuous extension at zero. Its magnitude is at
most √(π/8) < 2/3.

Independence and centering give E[Xᵢ f(Wᵢ)] = 0, so

    E[g(W)] = Σ E[Xᵢ² ∫₀¹ f′(Wᵢ + tXᵢ) dt].

For each i take an independent copy Xᵢ* and write W* = Wᵢ + Xᵢ*.
This has the law of W and is independent of Xᵢ. The integration
point is within b of W* since tXᵢ and Xᵢ* belong to the same
interval for 0 ≤ t ≤ 1. Thus the integrand is at least

    g(W*) − (2/3)b + 1{W* > b} − ½

almost everywhere whenever Xᵢ ≠ 0. Zero increments contribute zero.
Multiplying by Xᵢ², averaging and summing gives

    E[g(W)] ≥ E[g(W)] − (2/3)b + P(W > b) − ½.

Consequently P(W > b) ≤ ½ + (2/3)b < ½ + 7/(15√14) < 5/8.
This completes both cases. No normal approximation or simulation
error enters the bound.

## Why the conditions matter

A negative *observed* log cannot substitute for the hypothesis on
its expectation. With a positive expected log in the identical,
independent design, the all-favorable product eventually clears 20
in probability when support grows. With dependent groups the variance
sum and independent-copy argument need not hold. With repeated looks,
the probability of ever passing need not obey the terminal bound.
Other factors or tests require their own analysis.
