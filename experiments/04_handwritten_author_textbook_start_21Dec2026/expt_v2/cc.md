# Write Chapter 0 from Brando Miranda’s notebook

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/04_handwritten_author_textbook_start_21Dec2026/expt_v2/cc.md>

**TLDR:** Use the original photos and the visible Notability page to write the notation chapter of the author’s edition. Preserve the questions that led to each definition, keep the earlier five exercises, work through L5 and L6, then produce and check a PDF with all solutions at the end.

As of 12-21-2026.

## Assignment

You are editing Brando Miranda’s reinforcement learning textbook. Run the [edition brief](../expt_v1/cc.md) through its first readable chapter, using the [original assignment](prompts/00_chapter_zero.md) and [two-page request](prompts/01_notation_photos.md) to set the scope. Keep the other reading edition intact. Work from the repository root. Follow [the project guide](../../../AGENTS.md), [workflow](../../../CLAUDE.md) and [protocol](../PROTOCOL.md).

### Pass 1 · Read the handwriting before using a draft

1. Open every original in the [manifest](../source_manifest.json). Compare the visible marks to the paired transcriptions. Count duplicate images once. Preserve variable order, crossed-out factors, blue corrections, arrows and the questions in the margins. Mark uncertain readings in brackets. Identify background print separately.
2. Preserve the author’s reasons for including an initial reward slot, using explicit indices and asking which law an expectation uses. Copy no prose from the printed reference pages. Do not turn an inference into a quotation. Map each subsection to a region in the [source map](../source_map.md).
3. If N1 remains cropped, leave the author’s general tilde convention open. A local definition in an exercise must say exactly what it means there. Keep full exports distinct from preview images.

### Pass 2 · Write the chapter

Open with a concrete question from the pages. Draw the environment and agent blocks, including the reset and the last response. Show a two-transition trace. Define the global path law before using a local expectation. Explain why an initial payment and the initial state affect an objective differently.

Keep the one in the handwritten sum. Ask what is held fixed, what the dot ranges over and what normalizes the expression. Use one dependent reward–successor table to connect the sum to the two ways of writing a conditional mean, random arguments, action and state values, and a temporal-difference update. Preserve the five existing semantic exercise keys. End each problem with a bracketed cue telling the reader when it will help.

Use the second photo to test three readings of `R(s,a)` against the same transition. Show how a simulator can return a reward while retaining a successor, how to reproduce the joint draw without hidden state and how drawing the two marginals independently changes the law. Keep the mean function distinct. Explain which readings give equal returns on a single path and which only agree after averaging.

Rebuild the handwritten L5 and L6 boxes from the path probability using a natural log. Identify all fixed factors, support assumptions and endpoints. Distinguish the index of a payment from the index of the action that generated it. Check the score times return on a particular path and by enumerating paths. Prove any replacement of a sampled reward inside that expectation and state the assumptions. Keep the derivation independent of a Bellman recurrence.

### Pass 3 · Deliver

Write editable LaTeX in `paper_latex_and_notes/author_edition/` with complete, linked solutions as the final part. Separate the author’s choices from the editor’s examples, repairs and proofs. Update [coverage](../../../paper_latex_and_notes/sources/coverage.md), the experiment record and the reading indexes. Keep later author-led topics on the roadmap.

Execute [the verification prompt](verify.md) on the actual files. Publish the verified PDF, source and experiment materials to the requested destinations. Use a nonforced update of the current main branch and preserve concurrent work. Report the PDF first, the exact revision and checks, and remaining gaps. Do not claim to have read inaccessible handwriting.

TL;DR: Follow Brando’s questions from one joint draw to L5 and L6. Deliver a checked Chapter 0, the original pages, transparent transcriptions and a record of what the editor added.
