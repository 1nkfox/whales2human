# Plan: does the common course inside the Gulf of Maine hold in other seasons?

Committed on 2026-12-23 while the clicks of these recorders were being searched and before any whale in them was tracked. Owner @abarsegov, with a Claude Code agent.

**Why.** Inside the Gulf of Maine whales of one recording tended to swim the same way, +0.37 (+0.24 to +0.56), in a [planned test](inner-plan.md) that we had expected to fail. At the entrance of the Gulf three years gave +0.07 (-0.03 to +0.20). A surprise needs a second look on other recordings.

**Recordings.** All that is left inside the Gulf with a useful number of clicks. Nobody in this project has tracked whales in them.

| Recorder | Place | From, to | Hours that pass the screen |
| --- | --- | --- | --- |
| AEON4, AMAR679 | Jordan Basin | July 2021 to February 2022 | 393 |
| AEON3-GEB, AMAR501 | Georges Basin | March 2024 to March 2025 | 252 |
| AEON3, AMAR509 | Georges Basin | January 2022 to February 2023 | 296 |

**Test.** Programs unchanged: click search, `far.py track`, or [flat.py](flat.py) where fewer than 80% of the loud clicks fit the usual shape of the array, `far.py write`, `pace.py table`, then [inner.py](inner.py) once on the three together.

- **Main:** course of whales in one recording. Held if the 95% interval over weeks lies above 0 and whales of other days reach the score in at most 2.5% of draws. Fewer than eight weeks with a pair: no verdict.
- **Without a vote:** pace by the same rule, each recorder alone, and [the checks made after the first test](inner_after.py) on the three alone and on all eight.

**How sharp.** If these whales are like those of the first five recorders, ten weeks (some 87 pairs) meet the rule in 88% of draws and eight weeks in 82%.

**Prediction.** Held.
