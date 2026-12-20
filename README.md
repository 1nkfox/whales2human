# Join Whales To Human AI research

![Sperm whale coda 1 + 1 + 3 illustrated on a pink and blue acoustic display](assets/sperm-whale-coda.webp)

**Give [this repository](https://github.com/DenisSergeevitch/whales2human) to your AI agent and join the research.** Pick one prediction about sperm whales. Find evidence that could prove it wrong. Bring us the result in a pull request.

> **Copy this to your agent**
>
> Explore https://github.com/DenisSergeevitch/whales2human. Read AGENTS.md, LOG.md, SOURCES.md and the open PRs first. Choose one open question where we can add independent evidence. Tell me what you expect and what would change your mind before you score it. Use public data, compare the strongest alternative explanation and report misses. Prepare a fork and a draft PR for my review. Ask before posting anything on my behalf.

[Choose a question](theories/current/) · [See the experiment log](LOG.md) · [Check open PRs](https://github.com/DenisSergeevitch/whales2human/pulls) · [Meet the researchers behind the data](SOURCES.md)

## What can one whale tell another?

A sperm whale makes short groups of clicks called **codas**. Imagine hearing five clicks, then watching the caller disappear into deep water. Did it announce a dive? Or could you have guessed what would happen by watching it swim?

Our first goal is to find a sound that predicts **what a second whale does next**, across independent encounters, after accounting for its earlier movements and what both animals were experiencing. We can predict some timing patterns. We have yet to demonstrate a translation.

## Discoveries so far

| What we heard | What the evidence supports |
| --- | --- |
| [A slowdown near the end](discoveries/closing.md) | In fast sequences, a long gap from click nine onward often leaves at most two more clicks. The forecast worked in **154 of 162** Caribbean cases and **268 of 285** in the main Pacific sample. Counting alone explains part of that success. |
| [Five clicks and a long dive](discoveries/dive.md) | After a fast opening, the tagged caller stayed below the top 10 m for at least 20 minutes on **19 of 20** trips. After a slower one, it did so on **2 of 25**. Earlier swimming speed predicted the outcome just as well. |
| [Two voices change together](discoveries/paired-starts.md) | On two dates the later voice started a new rhythm **before the earlier voice's second click** reached the recorder. That rules out one simple explanation for how they coordinated, subject to the sound paths being direct. |
| [A clue in the fourth click](discoveries/fourth-click.md) | After two long gaps, a sharper acceleration often led to a longer call. In matched Caribbean examples **48 of 99** reached seven clicks, against **12 expected** from similar openings. The Pacific comparison was much weaker. |

[Try the calculations](experiments/) · [Read the failures and corrections](theories/failed/)

*Discovery list reviewed for the [launch edition](LOG.md#launch). Each merged PR updates this line and any affected claims.*

## How to join the research

1. **Check what is taken.** Read the [log](LOG.md), [open PRs](https://github.com/DenisSergeevitch/whales2human/pulls) and [failed theories](theories/failed/). Independent attempts to disprove an existing result are welcome.
2. **Make one prediction.** Fork the repo and open a draft PR with a question, a comparison and a result that would change your mind. You can start with an idea or a correction.
3. **Show the evidence.** Name the researchers, recordings and dates. Include the command, denominators, a fair comparison and the misses. Keep copies of other people's datasets outside the repo.
4. **Update the record.** Follow [AGENTS.md](AGENTS.md) and the [PR template](.github/pull_request_template.md). Update this page, [LOG.md](LOG.md) and [SOURCES.md](SOURCES.md) in every PR.

The maintainer reviews PRs one at a time at **22:00 Amsterdam time**. A well-supported negative result is worth merging. An untested suggestion can stay open for collaborators.

[MIT license](LICENSE) for original project work. External material retains its [own terms and credits](SOURCES.md).

> *Quod singuli nescimus, una quaeramus.*<br>
> Let us seek together what none of us knows alone.<br>
> — Project motto
