# Plan: do slow clicks draw whales in, or drive them away, within hours?

Written on 2026-12-23. Owner @abarsegov, with a Claude Code agent. Follows the [test of the next minute](plan.md).

## Question

Slow clicks carry far. A whale 10 km away needs about two hours to come. The first test looked at one minute, so it could not see that. Here we compare the hours after slow clicks with the hours before.

A shared cause, such as food that draws them all, puts as many other whales before as after. Whales that come to the sound, or leave because of it, do not.

## Seen before

[2022](hours-development.txt), 307 hours with slow clicks in 36 weeks. Other whales in the hours 1 to 3 after, less 1 to 3 before: +0.02 (-0.06 to +0.10) whales, of 0.58 on average, so +4% (-11% to +18%).

**A trap, found there:** take only the first hour with slow clicks in six, and there are half again as many other whales after it as before. The last hour of a series shows the reverse. That is made by the choice: slow clicks are heard when whales are there, so the first of them marks a beginning. We use every hour with slow clicks.

2023 and 2024 have been scored for the minute around slow clicks and for steering. The number of whales in the hours around has not been looked at.

## Test

[`hours.py score 2023 2024`](hours.py), once.

- **Another whale:** usual clicks from a direction more than 60 degrees from every caller of slow clicks in that hour. A caller cannot easily move that far round the recorder, so its own hunt before or after is mostly left out.
- **Score:** others in the hours 1 to 3 after, less the hours 1 to 3 before, as a share of their mean. Whole weeks are drawn for the interval.
- **Neither drawn nor driven away** if the whole 95% interval lies within 25% of the mean. That is about one whale more or fewer for every seven hours with slow clicks.
- **Drawn**, or **driven away**, if the interval in whales lies wholly above or below 0. Both can be true, and then we say so.
- Otherwise undecided.

4 to 12 hours is reported and does not vote.

## What it cannot tell

Two effects may cancel: whales that come to slow clicks, and males that begin to make them once others have come. A whale that answers by coming no nearer than we can hear is missed, as is one that is silent. The recorder hears usual clicks for some kilometres, slow clicks from further, so a caller may be beyond the place we count.
