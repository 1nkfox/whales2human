# T-1315 · Recorded outputs

[Plan](hidden-beat-plan.md) · [Scorer](hidden_beat.py)

## Gate, before the plan was frozen

`python3 -I experiments/hidden_beat.py "$D" --gate --procs 4`, on [GitHub's Linux machine](https://github.com/lemonleks/whales2human/actions/runs/51054699096), 12:14 to 12:31 UTC, 22 December 2026. It shows nothing about the near codas but their number.

```text
== On the wearer's beat
  S19A: hidden codas of the wearer 672 of 1128 (60%); far codas 15 of 525 (2.9%); near codas to be looked at: 207
  S04: hidden codas of the wearer 92 of 214 (43%); far codas 3 of 41 (7.3%); near codas to be looked at: 38
== Simulated recordings with 30% joins, median (5-95%): near codas on the beat; starts after near codas
  S19A,  0.0% wrong labels: 1% (0-2); 1.20 (0.92-1.47)
  S19A,  1.9% wrong labels: 9% (6-11); 0.96 (0.75-1.17)
  S19A,  3.9% wrong labels: 13% (10-16); 0.80 (0.60-1.01)
  S19A,  5.9% wrong labels: 15% (12-19); 0.69 (0.51-0.87)
  S19A,  7.9% wrong labels: 17% (14-20); 0.59 (0.45-0.78)
  S19A,  9.5% wrong labels: 17% (14-21); 0.53 (0.42-0.70)
  S19A, 11.6% wrong labels: 17% (14-20); 0.47 (0.36-0.61)
  S19A, 13.7% wrong labels: 16% (13-19); 0.40 (0.30-0.54)
  S19A, 17.8% wrong labels: 14% (11-17); 0.31 (0.22-0.42)
  S19A, 21.1% wrong labels: 12% (10-15); 0.25 (0.17-0.34)
  S19A, 22.3% wrong labels: 11% (9-14); 0.22 (0.15-0.31)
  S04,  0.0% wrong labels: 5% (0-11); 0.90 (0.62-1.42)
  S04,  2.1% wrong labels: 9% (2-16); 0.82 (0.55-1.23)
  S04,  3.7% wrong labels: 10% (3-18); 0.80 (0.52-1.14)
  S04,  5.8% wrong labels: 13% (5-22); 0.72 (0.47-1.07)
  S04,  7.9% wrong labels: 15% (7-23); 0.66 (0.43-0.98)
  S04, 10.4% wrong labels: 17% (9-25); 0.61 (0.37-0.94)
  S04, 12.4% wrong labels: 16% (9-24); 0.59 (0.38-0.87)
  S04, 14.9% wrong labels: 17% (9-27); 0.53 (0.33-0.81)
  S04, 19.9% wrong labels: 17% (9-26); 0.48 (0.30-0.73)
  S04, 24.9% wrong labels: 16% (9-25); 0.42 (0.25-0.65)
  S04, 29.9% wrong labels: 15% (7-23); 0.37 (0.21-0.59)
  S19A, makes 1.00 of its starts after near codas, the rest lost: 1% (0-2); 1.17 (0.94-1.45)
  S19A, makes 0.80 of its starts after near codas, the rest lost: 3% (1-4); 0.87 (0.64-1.13)
  S19A, makes 0.65 of its starts after near codas, the rest lost: 3% (2-5); 0.67 (0.53-0.87)
  S19A, makes 0.50 of its starts after near codas, the rest lost: 4% (2-6); 0.52 (0.36-0.68)
  S19A, makes 0.35 of its starts after near codas, the rest lost: 4% (3-6); 0.36 (0.25-0.46)
  S19A, makes 0.20 of its starts after near codas, the rest lost: 5% (3-7); 0.20 (0.13-0.29)
  S19A, makes 1.00 of its starts after near codas, the rest returns: 1% (0-2); 1.15 (0.92-1.45)
  S19A, makes 0.80 of its starts after near codas, the rest returns: 2% (1-4); 0.85 (0.67-1.10)
  S19A, makes 0.65 of its starts after near codas, the rest returns: 3% (2-5); 0.68 (0.53-0.87)
  S19A, makes 0.50 of its starts after near codas, the rest returns: 4% (2-6); 0.51 (0.39-0.67)
  S19A, makes 0.35 of its starts after near codas, the rest returns: 5% (3-7); 0.36 (0.26-0.48)
  S19A, makes 0.20 of its starts after near codas, the rest returns: 5% (3-7); 0.24 (0.17-0.32)
  S04, makes 1.00 of its starts after near codas, the rest lost: 5% (2-11); 0.90 (0.60-1.25)
  S04, makes 0.80 of its starts after near codas, the rest lost: 7% (2-14); 0.70 (0.43-1.05)
  S04, makes 0.65 of its starts after near codas, the rest lost: 8% (2-15); 0.58 (0.36-0.88)
  S04, makes 0.50 of its starts after near codas, the rest lost: 9% (3-16); 0.44 (0.24-0.66)
  S04, makes 0.35 of its starts after near codas, the rest lost: 10% (3-18); 0.34 (0.20-0.54)
  S04, makes 0.20 of its starts after near codas, the rest lost: 11% (4-19); 0.21 (0.12-0.37)
  S04, makes 1.00 of its starts after near codas, the rest returns: 5% (0-11); 0.89 (0.56-1.25)
  S04, makes 0.80 of its starts after near codas, the rest returns: 7% (2-14); 0.68 (0.44-1.05)
  S04, makes 0.65 of its starts after near codas, the rest returns: 8% (2-16); 0.54 (0.34-0.89)
  S04, makes 0.50 of its starts after near codas, the rest returns: 9% (3-16); 0.43 (0.25-0.67)
  S04, makes 0.35 of its starts after near codas, the rest returns: 11% (5-18); 0.32 (0.19-0.50)
  S04, makes 0.20 of its starts after near codas, the rest returns: 11% (5-18); 0.22 (0.12-0.35)
== How often each reading comes out, by what is true in the recordings: not separable; only wrong labels fit; only holding back fits; neither fits
  S19A, 5% wrong labels, 31% joins: 0.00; 1.00; 0.00; 0.00
  S19A, 5% wrong labels, 39% joins: 0.00; 1.00; 0.00; 0.00
  S19A, 10% wrong labels, 31% joins: 0.00; 0.99; 0.00; 0.01
  S19A, 10% wrong labels, 39% joins: 0.00; 1.00; 0.00; 0.00
  S19A, 20% wrong labels, 31% joins: 0.00; 0.93; 0.00; 0.07
  S19A, 20% wrong labels, 39% joins: 0.00; 0.94; 0.00; 0.06
  S19A, makes 0.65 after near codas, the rest lost, 31% joins: 0.04; 0.04; 0.89; 0.04
  S19A, makes 0.65 after near codas, the rest lost, 39% joins: 0.03; 0.03; 0.92; 0.04
  S19A, makes 0.5 after near codas, the rest lost, 31% joins: 0.00; 0.00; 0.96; 0.04
  S19A, makes 0.5 after near codas, the rest lost, 39% joins: 0.00; 0.00; 0.96; 0.04
  S19A, makes 0.35 after near codas, the rest lost, 31% joins: 0.00; 0.00; 0.96; 0.04
  S19A, makes 0.35 after near codas, the rest lost, 39% joins: 0.00; 0.00; 0.99; 0.01
  S19A, makes 0.65 after near codas, the rest returns, 31% joins: 0.04; 0.01; 0.92; 0.03
  S19A, makes 0.65 after near codas, the rest returns, 39% joins: 0.03; 0.02; 0.93; 0.02
  S19A, makes 0.5 after near codas, the rest returns, 31% joins: 0.00; 0.00; 0.92; 0.09
  S19A, makes 0.5 after near codas, the rest returns, 39% joins: 0.00; 0.00; 0.95; 0.05
  S19A, makes 0.35 after near codas, the rest returns, 31% joins: 0.00; 0.00; 0.91; 0.09
  S19A, makes 0.35 after near codas, the rest returns, 39% joins: 0.00; 0.00; 0.94; 0.07
  S19A, makes 0.65 after near codas, the rest lost, and 5% wrong labels, 31% joins: 0.00; 0.97; 0.00; 0.03
  S19A, makes 0.65 after near codas, the rest lost, and 5% wrong labels, 39% joins: 0.00; 0.71; 0.00; 0.28
  S04, 5% wrong labels, 31% joins: 0.61; 0.38; 0.01; 0.00
  S04, 5% wrong labels, 39% joins: 0.56; 0.40; 0.04; 0.00
  S04, 10% wrong labels, 31% joins: 0.34; 0.65; 0.01; 0.00
  S04, 10% wrong labels, 39% joins: 0.35; 0.62; 0.03; 0.01
  S04, 20% wrong labels, 31% joins: 0.32; 0.60; 0.05; 0.03
  S04, 20% wrong labels, 39% joins: 0.29; 0.61; 0.05; 0.05
  S04, makes 0.65 after near codas, the rest lost, 31% joins: 0.68; 0.04; 0.28; 0.01
  S04, makes 0.65 after near codas, the rest lost, 39% joins: 0.64; 0.04; 0.33; 0.00
  S04, makes 0.5 after near codas, the rest lost, 31% joins: 0.46; 0.04; 0.49; 0.01
  S04, makes 0.5 after near codas, the rest lost, 39% joins: 0.36; 0.04; 0.58; 0.03
  S04, makes 0.35 after near codas, the rest lost, 31% joins: 0.14; 0.03; 0.78; 0.05
  S04, makes 0.35 after near codas, the rest lost, 39% joins: 0.09; 0.03; 0.89; 0.01
  S04, makes 0.65 after near codas, the rest returns, 31% joins: 0.64; 0.05; 0.31; 0.00
  S04, makes 0.65 after near codas, the rest returns, 39% joins: 0.65; 0.04; 0.32; 0.00
  S04, makes 0.5 after near codas, the rest returns, 31% joins: 0.39; 0.04; 0.57; 0.00
  S04, makes 0.5 after near codas, the rest returns, 39% joins: 0.29; 0.06; 0.65; 0.01
  S04, makes 0.35 after near codas, the rest returns, 31% joins: 0.17; 0.03; 0.78; 0.03
  S04, makes 0.35 after near codas, the rest returns, 39% joins: 0.12; 0.04; 0.81; 0.03
  S04, makes 0.65 after near codas, the rest lost, and 5% wrong labels, 31% joins: 0.48; 0.32; 0.18; 0.01
  S04, makes 0.65 after near codas, the rest lost, and 5% wrong labels, 39% joins: 0.39; 0.33; 0.27; 0.01
```
