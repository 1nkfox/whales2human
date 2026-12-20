# T-408 · Development log

21 December 2026 · @9yocat-rgb with OpenAI Codex

The [plan at 51aeb6f](https://github.com/9yocat-rgb/whales2human/blob/51aeb6f45d6bdcc9950acd47180efc80596da10d/experiments/pitch-phase/plan.md)
and [checks at 16a97c4](https://github.com/9yocat-rgb/whales2human/commit/16a97c448599c2872e19a465a7ac8740657baed8)
preceded the first join. Inputs throughout are [S19A](../../SOURCES.md#s19a-retagged-deployment)
and [S06](../../SOURCES.md#s06-depth-and-posture). These are previously
studied dates. All gains below use the same pairs for the history and cue
forecasts, with equal weight per nonempty date.

## First run

On seven dates, 168 of 1,575 incoming marks qualified. The cue won
75 times. Arrival error rose from .832207 to .841796 (gain −.009589).
Paired error rose from .868392 to .876152 (−.007761). Of 128 whole-date
label swaps, 44 did at least as well. The .4 synthetic pull gave +.018124
and +.024028, with 6/128 swaps as good. The original prediction **failed**
because both gains were negative with sufficient coverage. Later checks
cannot change this verdict.

The more encouraging results need context. Both fits were inside the
frequency grid for 82 pairs (+.009432, +.005288). Removing 119b and
refitting gave +.001802 and +.001907. This date has 37 possible double
credits to tag wearers. Eight more occur on 090b. None of those focal
rows could trigger a prediction. Only 12 scored events on three dates
had a unique partner tag credit (−.068018, −.101700).

## Check of disputed credits, chosen after development

Could the loss depend entirely on the two dates with conflicting
credits? Exclude **whole dates** with any focal-to-focal link under
the [same audit](checks.md), then refit and evaluate. Apply the same
exclusion separately to any later test dates. This challenges transfer
across recording conditions. Lack of a conflict can mean lack of a
second view. Keep this sensitivity separate from the primary analysis.
