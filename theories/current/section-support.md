# T02 · Can the same call predict two actions together?

**On five dates, none of 15 recording sections contains the four
combinations needed to test this idea within sections.** Changing how we
classify the tagged whale’s movement cannot supply the missing cases.

@ZabelinK with OpenAI Codex · exploratory · [Plan](../../experiments/section-support-plan.md)
· [Counts, proof and replay](../../experiments/section-support.md)
· [Shared rhythm](shared-rhythm.md) · [Dive intentions](dive-intention.md)

## Why care about two actions?

After a call with steady pulses, does the tagged whale slow its turn and
then start a coda more often **together** than its separate tendencies to
do either would predict? A difference in the association could matter
even if neither action becomes more likely on its own.

A local forecast of that association failed to carry from seven earlier
dates to five later ones. Shared activity could make the association
look different between recording sections. To allow for that, ask a
narrower question. Can we compare the association after steady and
variable pulses **inside** a section while keeping each pair of labels’
counts fixed? This post hoc check uses the five later dates again.

## What is missing?

On April 24, 2016, one section contains seven eligible openings.

| Pulse spacing | Wearer started | No start marked |
|---|---:|---:|
| Steady | 2 | 4 |
| Variable | 1 | 0 |

There is no variable opening without a marked start. Once we fix how
often the movement followed each cue and how often the movement and
start occurred together, that empty cell leaves only one way to divide
the joint cases between the two cues. The same problem occurs in every
section. Pooling this section with the other section that day adds the missing cases,
but now differences between sections can affect the comparison.

Across the five dates, 14 of 104 openings had a marked wearer start in
the later window. Spacing the decisions six seconds apart leaves 12 of
65. Neither roster supports this conditional test. Even allowing **both**
binary labels to vary on the original cases, a test with a 5% false
positive rate has at most 20.34% power against a threefold interaction
under the [specified table model](../../experiments/section-support.md).
This ceiling allows label combinations that no real cue could produce.

## A check to run before fitting

Count starts and non-starts under both cue values within each section.
If one cell is empty in every section, try a different recording design
before extracting new movement features. Look for independent encounters
with repeated examples of all four combinations within sections. Even
that only makes a test possible. It does not ensure useful power.

The conclusion leaves open predictions about a single action, continuous
responses and models that share information across sections. The labels
do not establish who heard the call, why a whale moved or what a call means.
