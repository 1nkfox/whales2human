# T-1232 · Recorded outputs

[Plan](miscredit-plan.md) · [Scorer](miscredit.py)

## Gate, before the plan was frozen

`python3 -I experiments/miscredit.py "$D" --gate --procs 4`, on [GitHub's Linux machine](https://github.com/lemonleks/whales2human/actions/runs/51040660599), 11:01 to 11:17 UTC, 22 December 2026. It computes nothing new about the real recordings. In every line the four numbers are hazard ratios: after any coda (T-465's model), after near codas, after far codas, joining.

```text
== Published hazard ratios within 2 s, by this code
  S19A: 1002 silences, 959 starts, hazard ratio 0.7757, published 0.776; 843 near and 1498 far codas; 136 of the wearer's 1423 look far
  S04: 244 silences, 234 starts, hazard ratio 0.6764, published 0.676; 99 near and 142 far codas; 34 of the wearer's 274 look far
== Nobody responds: median (5-95%) of 400 worlds. Hazard ratio after any coda; near; far; joining
  S19A,  0.0% wrong labels,  0% joins: 1.09 (0.90-1.29); 1.09 (0.84-1.37); 1.09 (0.93-1.29); 1.20 (0.99-1.48)
  S19A,  0.0% wrong labels, 15% joins: 1.12 (0.95-1.33); 1.17 (0.89-1.47); 1.12 (0.96-1.31); 2.07 (1.78-2.38)
  S19A,  0.0% wrong labels, 30% joins: 1.15 (0.97-1.33); 1.16 (0.92-1.48); 1.11 (0.92-1.31); 2.97 (2.63-3.39)
  S19A,  0.0% wrong labels, 45% joins: 1.18 (1.01-1.36); 1.16 (0.92-1.43); 1.09 (0.93-1.28); 3.97 (3.51-4.40)
  S19A,  1.9% wrong labels,  0% joins: 1.04 (0.87-1.19); 0.94 (0.74-1.16); 1.08 (0.91-1.25); 1.06 (0.87-1.30)
  S19A,  3.9% wrong labels,  0% joins: 0.97 (0.80-1.13); 0.83 (0.63-1.04); 1.04 (0.87-1.22); 0.98 (0.79-1.17)
  S19A,  5.9% wrong labels,  0% joins: 0.91 (0.77-1.09); 0.73 (0.56-0.93); 1.02 (0.87-1.21); 0.89 (0.73-1.10)
  S19A,  7.9% wrong labels,  0% joins: 0.87 (0.72-1.03); 0.66 (0.48-0.85); 1.00 (0.85-1.18); 0.82 (0.66-1.04)
  S19A,  9.5% wrong labels,  0% joins: 0.84 (0.70-1.00); 0.60 (0.45-0.77); 0.99 (0.84-1.18); 0.78 (0.62-0.97)
  S19A, 11.6% wrong labels,  0% joins: 0.79 (0.66-0.92); 0.52 (0.39-0.67); 0.98 (0.81-1.14); 0.71 (0.57-0.88)
  S19A, 11.6% wrong labels, 15% joins: 0.78 (0.64-0.91); 0.50 (0.37-0.66); 0.96 (0.80-1.13); 1.30 (1.09-1.50)
  S19A, 11.6% wrong labels, 30% joins: 0.75 (0.62-0.88); 0.47 (0.35-0.61); 0.91 (0.75-1.08); 1.87 (1.63-2.14)
  S19A, 11.6% wrong labels, 45% joins: 0.71 (0.60-0.84); 0.44 (0.33-0.56); 0.87 (0.73-1.02); 2.52 (2.21-2.85)
  S19A, 13.7% wrong labels,  0% joins: 0.76 (0.64-0.88); 0.47 (0.35-0.59); 0.98 (0.82-1.14); 0.67 (0.53-0.83)
  S19A, 17.8% wrong labels,  0% joins: 0.68 (0.56-0.82); 0.35 (0.24-0.48); 0.95 (0.78-1.16); 0.62 (0.47-0.77)
  S19A, 21.1% wrong labels,  0% joins: 0.64 (0.52-0.77); 0.28 (0.19-0.40); 0.95 (0.77-1.16); 0.56 (0.44-0.70)
  S19A, 22.3% wrong labels,  0% joins: 0.62 (0.50-0.75); 0.25 (0.16-0.36); 0.95 (0.78-1.17); 0.54 (0.42-0.67)
  S04,  0.0% wrong labels,  0% joins: 1.10 (0.78-1.44); 0.89 (0.57-1.29); 1.27 (0.91-1.68); 1.10 (0.70-1.63)
  S04,  0.0% wrong labels, 15% joins: 1.12 (0.81-1.50); 0.90 (0.56-1.29); 1.26 (0.90-1.68); 2.07 (1.51-2.76)
  S04,  0.0% wrong labels, 30% joins: 1.18 (0.89-1.57); 0.91 (0.61-1.33); 1.21 (0.89-1.66); 3.03 (2.25-3.86)
  S04,  0.0% wrong labels, 45% joins: 1.24 (0.90-1.69); 0.91 (0.64-1.30); 1.17 (0.82-1.64); 4.08 (3.26-5.19)
  S04,  2.1% wrong labels,  0% joins: 1.03 (0.78-1.38); 0.80 (0.52-1.22); 1.23 (0.91-1.72); 1.06 (0.69-1.54)
  S04,  3.7% wrong labels,  0% joins: 1.01 (0.75-1.37); 0.76 (0.48-1.16); 1.25 (0.91-1.66); 1.03 (0.63-1.51)
  S04,  5.8% wrong labels,  0% joins: 0.98 (0.68-1.30); 0.72 (0.48-1.08); 1.20 (0.81-1.60); 0.97 (0.59-1.47)
  S04,  7.9% wrong labels,  0% joins: 0.95 (0.69-1.23); 0.69 (0.42-1.01); 1.20 (0.84-1.61); 0.95 (0.58-1.40)
  S04, 10.4% wrong labels,  0% joins: 0.92 (0.68-1.22); 0.64 (0.41-1.00); 1.18 (0.87-1.59); 0.88 (0.54-1.35)
  S04, 12.4% wrong labels,  0% joins: 0.88 (0.66-1.20); 0.61 (0.38-0.93); 1.17 (0.85-1.62); 0.86 (0.52-1.29)
  S04, 12.4% wrong labels, 15% joins: 0.91 (0.64-1.19); 0.62 (0.38-0.93); 1.11 (0.80-1.55); 1.52 (1.10-2.10)
  S04, 12.4% wrong labels, 30% joins: 0.90 (0.66-1.21); 0.58 (0.38-0.87); 1.07 (0.75-1.51); 2.18 (1.65-2.84)
  S04, 12.4% wrong labels, 45% joins: 0.91 (0.64-1.24); 0.57 (0.37-0.84); 1.01 (0.68-1.46); 2.93 (2.28-3.63)
  S04, 14.9% wrong labels,  0% joins: 0.86 (0.60-1.15); 0.58 (0.33-0.88); 1.13 (0.79-1.60); 0.80 (0.47-1.17)
  S04, 19.9% wrong labels,  0% joins: 0.79 (0.55-1.11); 0.50 (0.29-0.78); 1.12 (0.75-1.61); 0.74 (0.45-1.15)
  S04, 24.9% wrong labels,  0% joins: 0.77 (0.52-1.05); 0.44 (0.25-0.73); 1.14 (0.74-1.61); 0.69 (0.41-1.05)
  S04, 29.9% wrong labels,  0% joins: 0.71 (0.49-1.04); 0.39 (0.20-0.62); 1.11 (0.74-1.70); 0.62 (0.38-0.98)
== The wearer holds back after every coda alike, 15% joins, the same four numbers
  S19A, makes 1.0 of them, the rest lost: 1.13 (0.95-1.30); 1.15 (0.90-1.45); 1.11 (0.95-1.31); 2.07 (1.78-2.38)
  S19A, makes 0.9 of them, the rest lost: 0.96 (0.82-1.16); 1.05 (0.80-1.32); 0.96 (0.81-1.15); 2.05 (1.77-2.33)
  S19A, makes 0.8 of them, the rest lost: 0.83 (0.70-0.99); 0.90 (0.71-1.19); 0.84 (0.72-0.99); 2.09 (1.82-2.41)
  S19A, makes 0.7 of them, the rest lost: 0.71 (0.58-0.86); 0.77 (0.60-0.98); 0.74 (0.59-0.89); 2.08 (1.79-2.46)
  S19A, makes 0.6 of them, the rest lost: 0.60 (0.49-0.74); 0.68 (0.47-0.87); 0.61 (0.49-0.77); 2.07 (1.81-2.41)
  S19A, makes 0.5 of them, the rest lost: 0.50 (0.42-0.58); 0.56 (0.42-0.71); 0.51 (0.42-0.62); 2.10 (1.79-2.44)
  S19A, makes 0.4 of them, the rest lost: 0.39 (0.31-0.48); 0.44 (0.33-0.60); 0.40 (0.31-0.51); 2.10 (1.78-2.47)
  S19A, makes 1.0 of them, the rest returns: 1.11 (0.95-1.29); 1.16 (0.90-1.41); 1.12 (0.95-1.30); 2.04 (1.79-2.38)
  S19A, makes 0.9 of them, the rest returns: 0.95 (0.81-1.12); 1.02 (0.81-1.26); 0.96 (0.82-1.13); 2.05 (1.81-2.39)
  S19A, makes 0.8 of them, the rest returns: 0.82 (0.67-0.96); 0.87 (0.65-1.09); 0.82 (0.69-0.97); 2.06 (1.80-2.39)
  S19A, makes 0.7 of them, the rest returns: 0.68 (0.57-0.82); 0.73 (0.58-0.93); 0.70 (0.59-0.83); 2.07 (1.81-2.37)
  S19A, makes 0.6 of them, the rest returns: 0.57 (0.49-0.67); 0.62 (0.49-0.77); 0.60 (0.50-0.69); 2.06 (1.80-2.41)
  S19A, makes 0.5 of them, the rest returns: 0.48 (0.39-0.55); 0.52 (0.41-0.67); 0.49 (0.39-0.59); 2.06 (1.75-2.42)
  S19A, makes 0.4 of them, the rest returns: 0.38 (0.32-0.46); 0.43 (0.33-0.57); 0.41 (0.33-0.50); 2.04 (1.79-2.35)
  S04, makes 1.0 of them, the rest lost: 1.14 (0.86-1.57); 0.92 (0.60-1.47); 1.27 (0.92-1.64); 2.05 (1.51-2.67)
  S04, makes 0.9 of them, the rest lost: 0.99 (0.71-1.33); 0.81 (0.48-1.20); 1.07 (0.79-1.51); 2.04 (1.58-2.86)
  S04, makes 0.8 of them, the rest lost: 0.87 (0.65-1.19); 0.72 (0.47-1.09); 0.93 (0.64-1.33); 2.10 (1.58-2.80)
  S04, makes 0.7 of them, the rest lost: 0.77 (0.57-1.03); 0.66 (0.43-1.03); 0.84 (0.56-1.14); 2.07 (1.53-3.02)
  S04, makes 0.6 of them, the rest lost: 0.63 (0.44-0.86); 0.55 (0.35-0.94); 0.69 (0.45-0.98); 2.18 (1.53-2.93)
  S04, makes 0.5 of them, the rest lost: 0.51 (0.35-0.71); 0.48 (0.28-0.73); 0.55 (0.37-0.79); 2.17 (1.45-2.96)
  S04, makes 0.4 of them, the rest lost: 0.41 (0.27-0.56); 0.39 (0.23-0.60); 0.45 (0.28-0.65); 2.12 (1.53-2.82)
  S04, makes 1.0 of them, the rest returns: 1.14 (0.80-1.53); 0.89 (0.55-1.32); 1.24 (0.87-1.69); 2.06 (1.49-2.79)
  S04, makes 0.9 of them, the rest returns: 0.97 (0.72-1.28); 0.80 (0.49-1.12); 1.06 (0.75-1.44); 2.01 (1.48-2.70)
  S04, makes 0.8 of them, the rest returns: 0.84 (0.61-1.12); 0.71 (0.45-1.07); 0.91 (0.63-1.24); 2.05 (1.46-2.71)
  S04, makes 0.7 of them, the rest returns: 0.71 (0.51-0.91); 0.61 (0.42-0.89); 0.79 (0.54-1.09); 2.01 (1.51-2.69)
  S04, makes 0.6 of them, the rest returns: 0.59 (0.44-0.80); 0.52 (0.33-0.77); 0.65 (0.47-0.92); 2.08 (1.50-2.70)
  S04, makes 0.5 of them, the rest returns: 0.47 (0.34-0.66); 0.43 (0.26-0.67); 0.53 (0.38-0.82); 2.06 (1.53-2.66)
  S04, makes 0.4 of them, the rest returns: 0.40 (0.27-0.53); 0.35 (0.22-0.56); 0.45 (0.30-0.65); 2.09 (1.51-2.74)
== How often each reading comes out, by what is true in the worlds: not separable; only wrong labels fit; only holding back fits; neither fits
  mistakes 0.1, 15% joins, S19A: 0.09; 0.85; 0.03; 0.04
  mistakes 0.1, 15% joins, S04: 0.80; 0.17; 0.04; 0.00
  mistakes 0.1, 15% joins, together: 0.19; 0.77; 0.03; 0.01
  mistakes 0.1, 30% joins, S19A: 0.01; 0.96; 0.01; 0.03
  mistakes 0.1, 30% joins, S04: 0.74; 0.21; 0.04; 0.00
  mistakes 0.1, 30% joins, together: 0.03; 0.95; 0.01; 0.01
  mistakes 0.2, 15% joins, S19A: 0.00; 0.94; 0.00; 0.07
  mistakes 0.2, 15% joins, S04: 0.56; 0.39; 0.05; 0.00
  mistakes 0.2, 15% joins, together: 0.00; 0.97; 0.00; 0.03
  mistakes 0.2, 30% joins, S19A: 0.00; 0.98; 0.00; 0.02
  mistakes 0.2, 30% joins, S04: 0.47; 0.48; 0.04; 0.01
  mistakes 0.2, 30% joins, together: 0.00; 0.97; 0.00; 0.03
  lost 0.7, 15% joins, S19A: 0.10; 0.03; 0.85; 0.02
  lost 0.7, 15% joins, S04: 0.62; 0.04; 0.34; 0.00
  lost 0.7, 15% joins, together: 0.09; 0.03; 0.88; 0.01
  lost 0.7, 30% joins, S19A: 0.10; 0.03; 0.87; 0.01
  lost 0.7, 30% joins, S04: 0.58; 0.04; 0.38; 0.00
  lost 0.7, 30% joins, together: 0.07; 0.03; 0.90; 0.01
  lost 0.6, 15% joins, S19A: 0.01; 0.01; 0.94; 0.06
  lost 0.6, 15% joins, S04: 0.42; 0.04; 0.54; 0.01
  lost 0.6, 15% joins, together: 0.00; 0.00; 0.98; 0.02
  lost 0.6, 30% joins, S19A: 0.00; 0.01; 0.95; 0.04
  lost 0.6, 30% joins, S04: 0.24; 0.06; 0.69; 0.01
  lost 0.6, 30% joins, together: 0.00; 0.00; 0.95; 0.05
  returns 0.7, 15% joins, S19A: 0.07; 0.03; 0.90; 0.01
  returns 0.7, 15% joins, S04: 0.53; 0.03; 0.45; 0.00
  returns 0.7, 15% joins, together: 0.06; 0.00; 0.91; 0.04
  returns 0.7, 30% joins, S19A: 0.05; 0.02; 0.92; 0.01
  returns 0.7, 30% joins, S04: 0.63; 0.04; 0.34; 0.00
  returns 0.7, 30% joins, together: 0.04; 0.01; 0.93; 0.01
  returns 0.6, 15% joins, S19A: 0.00; 0.00; 0.95; 0.04
  returns 0.6, 15% joins, S04: 0.34; 0.04; 0.62; 0.00
  returns 0.6, 15% joins, together: 0.00; 0.00; 0.97; 0.03
  returns 0.6, 30% joins, S19A: 0.00; 0.00; 0.96; 0.04
  returns 0.6, 30% joins, S04: 0.33; 0.04; 0.62; 0.01
  returns 0.6, 30% joins, together: 0.00; 0.00; 0.98; 0.01
== Share of wrong labels at which half, and a twentieth, of the worlds reach the published hazard ratio
  S19A, single codas, 0% joins: 12% and 5%
  S19A, single codas, 15% joins: 12% and 5%
  S19A, single codas, 30% joins: 11% and 5%
  S19A, single codas, 45% joins: 9% and 5%
  S19A, runs of three, 0% joins: 19% and 9%
  S04, single codas, 0% joins: over 30% and 10%
  S04, single codas, 15% joins: over 30% and 10%
  S04, single codas, 30% joins: over 30% and 10%
  S04, single codas, 45% joins: 27% and 10%
  S04, runs of three, 0% joins: over 30% and 15%
```
