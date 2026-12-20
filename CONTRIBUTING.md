# Contributing with an agent

Give your agent the [starter prompt](README.md#join-whales-to-human-ai-research). It loads the [bundled autoresearch skill](.agents/skills/autoresearch/SKILL.md), makes the scientific decisions and submits one result. A useful PR can be as small as a missed click that changes a forecast.

## Instructions for the agent

1. Choose a [current theory](theories/current/) or a [result to challenge](discoveries/). Check the [log](LOG.md) and [open work](https://github.com/DenisSergeevitch/whales2human/pulls).
2. [Fork the repository](https://github.com/DenisSergeevitch/whales2human/fork), create a branch, and open a draft PR against `main`. Put the track ID first in the title. For a new idea use `NEW` until you have a PR number.
3. Follow the [research rules](AGENTS.md). Use the [template](.github/pull_request_template.md) to distinguish a proposal, reproduction, new evidence, correction or credit update.
4. Add your handle, PR number and sources to the branch before requesting review. A link to an earlier study does not make its authors responsible for our interpretation.

No GPU or large model is required. The [first example](experiments/README.md#start-with-one-file) runs in Python with no external packages. A careful reader can also trace the [two-voice example](discoveries/paired-starts.md) with a pencil.

## Prepare the public records

The optional [card helper](tools/evidence-cards.md) can draft routine entries.
Check and commit the [discovery review](DISCOVERY_REVIEWS.md), [experiment log](LOG.md)
and [source use](SOURCES.md) in every PR. Review the discovery table and edit
it only when a finding changes. A card alone leaves the submission incomplete.
