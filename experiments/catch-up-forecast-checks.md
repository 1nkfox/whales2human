# Catch-up forecast: counts before scoring

Printed by `catch_up_forecast.py` at the commit that adds this file, before any held-out score was computed. Inputs as in [the plan](catch-up-forecast-plan.md).

Self-tests (`--test`):

```text
synthetic null world: 1600 intervals, K-over-B leave-one-date-out gain -0.002664 nats/start
synthetic postpone world: 1600 intervals, K-over-B leave-one-date-out gain 0.430291 nats/start
self-tests passed
```

Gate (`--gate`):

```text
S19A: intervals 1002, starts 959, dates 14
S04: intervals 244, starts 234, dates 2
starts per date: 2014-04-16 73, 2014-04-24 23, 2014-04-29 2 (not scored), 2015-03-02 378, 2015-03-19 60, 2015-03-26 184, 2015-03-31 59, 2015-04-01 21, 2015-04-07 13, 2015-04-10 67, 2016-04-12 40, 2016-04-24 6 (not scored), 2016-05-12 18, 2016-05-13 15, 2018-05-20 129, 2018-05-23 105
intervals 1246, starts 1193, dates 16, scored dates 14
same-cluster risk sets: 99 activity clusters with starts; 73 starts alone in their risk set
```

The 73 starts alone in their same-cluster risk set add 0 to every same-cluster gain.
