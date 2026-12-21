# Brando's author-led RL textbook — 12-21-2026

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/04_handwritten_author_textbook_start_21Dec2026/README.md>

**TLDR:** This intake preserves a handwritten Notability preview and a reusable prompt for a textbook edition built primarily from Brando Miranda's own writing. The full note export is pending; the current source is explicitly partial.

As of 12-21-2026. Status: **ACTIVE — source intake and writing prompt; complete note export pending.**

## Open the material

| Artifact | Purpose |
| --- | --- |
| [Handwritten source preview](assets/2026-12-21_notability_rl_notation_preview.webp) | Original downloaded image bytes |
| [Faithful transcription](assets/2026-12-21_notability_rl_notation_preview.md) | Visible handwriting, diagram description and uncertainty markers |
| [Writing prompt](expt_v1/cc.md) | Start the author-led textbook edition |
| [Original request](expt_v1/prompts/00_author_textbook_request.md) | Author's commission, with the private URL omitted from this public copy |
| [Author-source inventory](author_source_inventory.md) | Distinguishes handwriting, exact requests, supplied text and editorial output |
| [Source manifest](source_manifest.json) | Formats, sizes, checksums and current source coverage |
| [Protocol](PROTOCOL.md) · [Results](results.md) | Scope, checks and actual progress |

## What the visible page contributes

The handwriting begins with a preference for definitions and mostly Sutton–Barto notation, then develops a unified trajectory convention. It discusses the initial reward, alternates environment reward/state blocks with agent actions, crosses out a terminal action, marks a subtrajectory, and writes a joint reward–successor kernel. It also favors explicit time indices. The lower edge cuts off a request to explain a tilde convention.

This is useful source material for the first chapter because it records the author's reasons for a notation choice, not just a finished notation table. The transcription preserves the distinction between his words and the editor's interpretation. No unseen continuation is reconstructed.

## How the writing prompt uses it

The proposed edition follows the author's questions and diagrams. It preserves the original, a diplomatic transcription and the edited exposition separately; maintains a section-level source map; and records mathematical corrections. Existing generated chapters are supporting editorial material. The first writing milestone is a small, readable chapter on notation and trajectory timing, with complete exercise solutions at the end.

The existing book remains available through [its reading index](../../book/README.md). Creating this prompt has not produced a new textbook edition or rebuilt those PDFs.

## Suggested writing configuration

Mathematical editing and ambiguous handwriting benefit from the configured reasoning-critical master. The shared settings recommend Codex `gpt-6-astra` with `ultra` effort, or Claude Code `claude-fable-5-1` with `max` effort, subject to actual availability. This is a future writing recommendation; neither configuration is claimed as an executed writing run here. Keep the choice outside the reusable prompt.

## Live dependency

Keep this experiment active while the author-led manuscript uses its source intake and writing assignment. Follow the [archive procedure](../archive/README.md) only when the work has a final outcome and its live dependencies are resolved.
