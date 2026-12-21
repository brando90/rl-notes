# 04 · Chapter 0 from Brando Miranda’s handwriting

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/04_handwritten_author_textbook_start_21Dec2026/README.md>

**TLDR:** [Read Chapter 0 · Notation (PDF)](../../book/rl-notes-author-edition.pdf). The author’s edition starts with four handwritten Notability pages and two notebook photos. The 14-page chapter contains ten exercises and all ten worked solutions.

As of 12-21-2026.

**[Open the chapter](../../book/rl-notes-author-edition.pdf)** · [LaTeX](../../paper_latex_and_notes/author_edition/00_main.tex) · [Writing prompt](expt_v3/cc.md) · [Verification prompt](expt_v2/verify.md) · [Results](results.md)

## Start with the handwritten question

Which state did I actually see, and which action am I summing over? Page 3 gives Brando’s tilde convention. Page 8 asks you to close the book, draw the loop, then fill in the dots from memory. Solutions begin on page 9.

| ID | Original | Transcription | Use |
| --- | --- | --- | --- |
| N1F | [Notability export · four written pages](assets/2026-12-21_notability_rl_notation.pdf) | [Pages 1–4](assets/2026-12-21_notability_rl_notation.md) | Reset, indices, tilde, greedy comparison and four-part recall exercise |
| N2 | [Lined page](assets/handwritten_chapter_zero.jpeg) | [Sum and TODOs](assets/handwritten_chapter_zero.md) | Exercises 0.1–0.5 on expectations, values and a sampled update |
| N3 | [Cream page](assets/handwritten_trajectory_score.jpeg) | [Score, loop and marginal notes](assets/handwritten_trajectory_score.md) | Exercises 0.6–0.8 on the reward routine and policy gradient |
| N1 | [Historical preview](assets/2026-12-21_notability_rl_notation_preview.webp) | [Cropped preview](assets/2026-12-21_notability_rl_notation_preview.md) | Acquisition history for N1F. Count this note once. |

The [source map and correction ledger](source_map.md) distinguish Brando’s words and diagrams from the edited exposition. The [inventory](author_source_inventory.md) identifies earlier inputs and the [manifest](source_manifest.json) gives byte counts and SHA-256 hashes.

## Run history

1. [Initial request](expt_v1/prompts/00_author_textbook_request.md) → [edition brief](expt_v1/cc.md). Preserve the author’s questions and keep the existing reading edition available.
2. [Chapter 0 assignment](expt_v2/prompts/00_chapter_zero.md) and [two-photo request](expt_v2/prompts/01_notation_photos.md) → [photo-based writing pass](expt_v2/cc.md). Extend the earlier five exercises through the simulator and L5 and L6.
3. [Complete export](expt_v3/prompts/00_notability_export.md) → **[current writing pass](expt_v3/cc.md)** → [verification](expt_v2/verify.md). Restore the cross-page explanation of the tilde, notation table and recall exercise.

## Reproduce

From the repository root, install the [book dependencies](../../README.md#reproduce-the-pdf-and-checks). Run `make check-author` to build and check the chapter, then `make check-author-readers` to check the published files. See the [protocol](PROTOCOL.md), [results](results.md), [experiment index](../README.md) and [archive procedure](../archive/README.md).
