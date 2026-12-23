## Year-only date sensitivity for T-1709

The [S02 date-resolution replay](date-resolution.py) compares the original exact-day era analysis with retaining the year-only 1992 block as one indivisible day. The correlation stays at 0.7187 versus 0.7174; three similar-sized exact SH day omissions shift it by at most 0.00337. See the [failed date-key sensitivity](../../theories/failed/s02-date-resolution.md) and its frozen [plan](date-resolution-plan.md).

```sh
python3 -I experiments/accent/date-resolution.py "$D/S02.csv"
```

Input SHA-256: `96bbf264286eadc94c3d2d68229b133fa135733f759c0bad915c66ccd7a84acf`.
