# Archived experiments

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/archive/README.md)**

**TLDR** No experiments have closed yet. [Current work](../README.md) includes the living book and the Anarres comparison under review.

## When to archive

Use `COMPLETE`, `DONE` or `STOPPED` only after a final outcome has been recorded and pending review is finished. Keep active, paused, blocked and review-pending work in the [active index](../README.md). Publishing a chapter is a milestone in a living book.

## How to archive

1. Add the outcome, evidence, exact prompt version, limitations and any reason for stopping to `results.md`. Make sure `README.md` links the protocol and final results. Keep prompts, figures, original attachments and sidecars together.
2. Use `git mv` on the entire numbered folder into `experiments/archive/`. Preserve its number and start date and append `_end_<DDMonYYYY>` with the actual close date. Never reuse a number.
3. Move the index entry here. Give the number, dates, final status, link and one-sentence finding. Update inbound and outbound relative paths, including cross-links from chapters and prompts. Keep immutable commit links to prior inputs.
4. Check the new paths, run `make check` and publish the move on `main`. Keep the shared book and current PDFs in place. A follow-up with a different question gets a new number and a link back to the archived work.

[Shared experiment rules](https://github.com/brando90/agents-config/blob/main/skills/expt-results/references/expts-and-results.md)
