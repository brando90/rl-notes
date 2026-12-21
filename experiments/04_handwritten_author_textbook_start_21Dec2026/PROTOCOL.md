# 04 · How to turn handwriting into a chapter

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/04_handwritten_author_textbook_start_21Dec2026/PROTOCOL.md>

**TLDR:** Can a reader reconstruct the trajectory and correctly identify the variable averaged in each expression using Brando’s own questions? Test that with a traceable chapter, an active-recall exercise and independently checked solutions.

As of 12-21-2026.

## Source and scope

The [original request](expt_v1/prompts/00_author_textbook_request.md) established an author-led edition. The [chapter assignment](expt_v2/prompts/00_chapter_zero.md) and [two-photo request](expt_v2/prompts/01_notation_photos.md) added the notebook and requested execution. The [complete export](expt_v3/prompts/00_notability_export.md) extended the evidence from a cropped preview to four written pages. This run covers Chapter 0. Keep the existing reading edition available.

## Method

1. Store the original bytes and a same-name Markdown transcription under `assets/`. Record the export scope, filenames, checksums and duplicates in the [manifest](source_manifest.json). Keep private sharing and sign-in details outside the public record.
2. Transcribe before editing. Mark deletions, doubtful readings, diagrams, arrows, background print and missing text. Keep the initial preview as historical evidence. Use the PDF for page boundaries.
3. Follow the [edition brief](expt_v1/cc.md), [two-photo prompt](expt_v2/cc.md) and [full-note prompt](expt_v3/cc.md) in order. Preserve earlier prompt versions and identify additions and corrections in the [source map](source_map.md). A previous draft can contribute an example without being assigned to the author.
4. Reuse one two-step experiment across the chapter. Let the reader compute each quantity by hand, recover the notation from memory and compare the resulting estimates on a realization and in expectation. Keep every answer at the end with a matching key and return link.
5. Apply the [verification prompt](expt_v2/verify.md). Check finite sums, normalization and edge cases, observations, policy dependence, the score derivative and reward substitution. Compare exact path sums to differentiating the objective and to numerical differences. Inspect each rendered page and test the question and answer links.
6. Build the [author’s edition](../../paper_latex_and_notes/author_edition/00_main.tex) with `make check-author`. Run `make check-author-readers` and the repository checks. Review the staged changes and preserve concurrent work on main. Publish the original sources, transcriptions, prompts, PDF and editable chapter. Verify the resulting Git tree and read back Drive checksums.

## Acceptance

A reader can open the PDF from the book index, locate an exercise’s handwritten source, reproduce its worked result and trace every change to the exercise or its assumptions. Keep unresolved handwriting visible in the record. Distinguish a proof from a numerical test. Record the actual run in [results](results.md). Preserve the numbered folder while this edition remains active under the [archive procedure](../archive/README.md).
