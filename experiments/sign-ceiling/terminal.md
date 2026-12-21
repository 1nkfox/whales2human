# When no fixed budget can give even 50% success

[Added after the growth calculations](uniform-plan.md). This statement
does not require the simulated counts. It applies to independent groups,
including nonidentical laws and repeated visits nested in a group.
Fix the group count and the analysis in advance. Do not monitor crossing
or choose among several analyses.

Let Yᵢ be the log of the **largest** possible factor for group i,
using all absolute differences with their original weights. For an
inactive group take Yᵢ = 0. At the .10 s margin each lies between
log(.955) and log(1.855) since the two waits are capped at 2 s.
Suppose the Yᵢ are independent and the **sum** of their expectations
is nonpositive. Then

**P(any assignment of signs can pass the fixed test) < 1/2.**

This strengthens an earlier 5/8 bound by moving the comparison point
in the proof. It drops the count requirement. It is a statement about
a design law. A negative log from one observed panel cannot supply the
hypothesis on expectations.

## Proof

The sum S of Yᵢ must reach log(20) > 2.9. Let V be its variance.
For V ≤ 8, the one-sided variance inequality gives

    P(S ≥ log(20)) ≤ V / (V + 2.9²) ≤ 8 / 16.41 < 1/2.

Indeed, apply the squared-moment bound to S − E[S] + V/2.9 at
2.9 + V/2.9. This also handles V = 0.

Now V > 8. Write Xᵢ = (Yᵢ − E[Yᵢ])/√V, W = ΣXᵢ and Wᵢ = W − Xᵢ.
The sum of E[Xᵢ²] is one. Each Xᵢ lies in an interval containing
zero of width at most b = .7/√V < 1/4 since log(1.855/.955) < .7.
Set x = 3b. It suffices to bound P(W > x + b) since S ≥ log(20)
implies W > 4b.

### A comparison function

Let Φ be the standard normal CDF and Q = 1 − Φ(x). Use the
normal Stein equation for the upper tail. Here are the details
so no approximation constant is needed.

    I(w) = ∫₀^∞ exp(wt − t²/2) dt = √(2π) exp(w²/2) Φ(w)
    f(w) = −Q I(w)          if w ≤ x
           −Φ(x) I(−w)     if w > x
    g(w) = w f(w)

The pieces agree at x. The function f is absolutely continuous on
every finite interval. Integration by parts gives I′(w) = 1 + w I(w)
and hence, away from x,

    f′(w) = g(w) + 1{w > x} − Q.

Also g is decreasing and 2-Lipschitz. In fact on the left
g′(w) = −Q I″(w) and on the right g′(w) = −Φ(x) I″(−w).
The second derivative of I is positive and increasing by its integral.
On the right the magnitude is at most I″(0) = √(π/2). On the left
use Q I(x) = Φ(x) I(−x) ≤ Φ(x) √(π/2) to get

    Q I″(x) = (1 + x²) Q I(x) + x Q
            ≤ (1 + x²) √(π/2) Φ(x) + x Q < 2,

a weighted average of two numbers below 2 since 0 < x < 3/4.

### An independent replacement

Independence and centering give E[Xᵢ f(Wᵢ)] = 0, so

    E[g(W)] = Σ E[Xᵢ² ∫₀¹ f′(Wᵢ + tXᵢ) dt].

For each i take an independent copy Xᵢ* and write W* = Wᵢ + Xᵢ*.
This has the law of W and is independent of Xᵢ. The integration
point is within b of W* since tXᵢ and Xᵢ* belong to the same
interval [−a,c] with a,c ≥ 0 and a + c ≤ b. Thus the integrand
is at least

    g(W*) − 2 max(0,tXᵢ − Xᵢ*) + 1{W* > x + b} − Q

almost everywhere whenever Xᵢ ≠ 0. Zero increments contribute zero.
The one-sided error uses monotonicity of g. Crucially,

    max(0,tXᵢ − Xᵢ*) ≤ t(c − Xᵢ*) + (1 − t)a.

The right side is nonnegative and dominates the difference.
Its integral averaged over the copy, conditional on Xᵢ, is
(c + a)/2 ≤ b/2. After multiplying by Xᵢ² and summing we have

    E[g(W)] ≥ E[g(W)] − b + P(W > x + b) − Q.

Finally Φ(x) − 1/2 ≥ x(1 − x²/6)/√(2π) > x/3 = b, by integrating
exp(−t²/2) ≥ 1 − t²/2 up to x < 3/4. Therefore
P(W > x + b) ≤ Q + b < 1/2. This completes the proof.

## Limits and sharpness

For iid groups with zero best log expectation and positive variance,
the central limit theorem gives a limiting probability of 1/2 for
the best product alone. For instance use one pair per group with
magnitude 0 or 1 and choose the probability of 1 as
−log(.955) / (log(1.405) − log(.955)). The minimum counts are
automatic from ten groups onward. Thus no smaller uniform constant
works. With positive expected log in the iid design the all-favorable
product eventually clears 20 in probability when support grows.
With dependent groups the replacement argument need not hold. With
repeated looks, the probability of ever passing need not obey the
terminal bound. Other factors or tests require their own analysis.
