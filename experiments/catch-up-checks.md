# Catch-up: counts before scoring

Printed by `catch_up.py --gate` at the commit that adds this file, before any model was fitted on real data. Inputs as in [the plan](catch-up-plan.md). Self-tests (`--test`) at the same commit:

```text
synthetic null world: 1600 intervals, beta_b1 0.032, beta_b2 0.035, C undefined (O_b1 458, E*_b1 451.3, O_b2 241, E*_b2 236.8)
synthetic postpone world: 1600 intervals, beta_b1 -4.949, beta_b2 0.463, C 0.628 (O_b1 0, E*_b1 541.0, O_b2 712, E*_b2 372.5)
synthetic caller world: 1596 intervals, beta_b1 -3.714, beta_b2 -4.051, C -1.163 (O_b1 0, E*_b1 118.2, O_b2 0, E*_b2 137.4)
self-tests passed
```

Gate:

```text
S19A: rows 3933, duplicate-flagged 457; candidate wearer rows: focal unknown 157, unknown end 2, duplicate flag 363, own overlap 0, origin blocked 6, no follow-up 50, retained 1002; intervals 1002, events 959, dates 14, tags with cases 20
S04: rows 847, duplicate-flagged 41; candidate wearer rows: focal unknown 0, unknown end 0, duplicate flag 17, own overlap 1, origin blocked 0, no follow-up 12, retained 244; intervals 244, events 234, dates 2, tags with cases 3
S19A risk-set rows by band: b0 2375, b1 16384, b2 21223, b3 1039, none 59544
S04 risk-set rows by band: b0 249, b1 1865, b2 1241, b3 92, none 8959
risk-set rows with tau exactly on a band edge: 0
S19A: events 959; rotations 499: E_rot_b0 39.034068, E_rot_b1 252.330661, E_rot_b2 166.150301, E_rot_b3 34.737475
S04: events 234; rotations 499: E_rot_b0 7.753507, E_rot_b1 48.326653, E_rot_b2 32.150301, E_rot_b3 7.226453
pooled: events 1193; rotations 499: E_rot_b0 46.787575, E_rot_b1 300.657315, E_rot_b2 198.300601, E_rot_b3 41.963928
evidence floor (pooled events >= 100, E_rot_b1 >= 40, E_rot_b2 >= 40): met
```

No risk row has τ exactly on a band edge, so the plan's identity z = max(b0, b1, zb) with T-465's cue holds on these data.
