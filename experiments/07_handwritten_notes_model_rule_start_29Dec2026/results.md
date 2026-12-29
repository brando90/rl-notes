# 07 · Handwritten-notes rule recorded

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/07_handwritten_notes_model_rule_start_29Dec2026/results.md)**

**TLDR** The standing rule now requires a strong model to process Brando’s
handwritten notes and requires each original Notability PDF to be committed
with its transcription. Book editions are unchanged.

Date: 12-29-2026.
[Request](expt_v1/prompts/00_model_rule.md) ·
[PDF request](expt_v1/prompts/01_commit_pdfs.md) ·
[Executed prompt](expt_v1/cc.md) ·
[Protocol](PROTOCOL.md)

## Rule text

[AGENTS.md](../../AGENTS.md#handwritten-notes) owns the rule:

> When Brando sends handwritten reinforcement learning notes, including Notability
> shares, photos and scans, have a strong model read, transcribe and interpret them.
> Use Grok 4.7 or higher at high reasoning effort, or an equally capable agent.
> A lightweight chat assistant may capture the pages and hand them off. It must not
> transcribe or interpret the notes itself. Keep PPO and GRPO author-led.
>
> Commit each Notability note Brando sends as its original PDF, plus page images
> when they were captured. Store the files in the relevant experiment’s `assets/`
> with a same-name Markdown transcription written by that strong model. Link the
> PDF, any page images and the transcription from the request. Follow
> Notability intake and the asset rules in Git and experiments. These notes are
> Brando’s own work and may be committed. Keep third-party PDFs outside Git.

[CLAUDE.md](../../CLAUDE.md#project-workflow) and
[the Cursor rule](../../.cursor/rules/handwritten-notes.mdc) point to that
section. [Notability intake](../../AGENTS.md#notability-intake) now names the
strong model at the transcription step.

## Checks

`make check` passed on this revision: 28 tests, local Markdown links, 76
reading-edition exercise links, 20 author’s-edition exercise links, and
mega-report freshness. The reading edition remains 46 pages. The author’s
edition remains 14 pages. Rebuilt PDF text matched the committed copies, so
those reading files were left unchanged. Baseline
[e512263](https://github.com/brando90/rl-notes/commit/e512263b0037a1c2f274ff374b93becb3edaf054).
