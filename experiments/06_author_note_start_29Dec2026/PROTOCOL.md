# 06 · Which variables does the policy gradient average?

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/06_author_note_start_29Dec2026/PROTOCOL.md)**

**TLDR** For a fixed initial state, test whether averaging only over its actions
accounts for every decision that can affect the return. The 12-29-2026 capture
run archives and transcribes the supplied note and leaves both editions unchanged.

## Evidence and scope

Run the [first prompt](expt_v1/cc.md) against the 12-28-2026 note described by
the [manifest](source_manifest.json). Keep the [12-21-2026 source](../04_handwritten_author_textbook_start_21Dec2026/source_manifest.json)
separate. The preview can identify the question. A complete export is required
to close intake and edit the books.

## Amendment · 12-29-2026

The [capture request](expt_v2/prompts/00_capture_request.md) supplies a cropped
print PDF, an uncropped screenshot PDF and six page images. Archive those files
with same-name transcriptions. Use the screenshots as the reading source.
Keep the official all-pages PDF pending if it cannot be obtained. Do not edit
either edition in this run. The earlier [textbook prompt](expt_v1/cc.md) stays
in force for any later edition work.

1. **Obtain the raw export.** Follow [Notability intake](../../AGENTS.md#notability-intake).
   Check every page of the original PDF against the note, including the visible question.
   Commit the untouched file under `assets/` with its dated filename, digest, page count
   and same-name transcription. Preserve the original notation and uncertain readings.
2. **Check the mathematics.** Start from $P_{E,\theta}(\tau)$. Identify the start law,
   the conditional action law, the discounted visits and the multiplier that turns
   normalized visits into a gradient. Compare direct differentiation, a sum over
   paths and the weighted state and action average using exact fractions in
   [Exercise 7.1](../../paper_latex_and_notes/rl_notes/chapters/07-recurrence.tex).
   Agreement tests the example. A general claim also needs its assumptions and proof.
3. **Map the text.** Compare the source with Chapter 0 and the reading edition’s
   [trajectory proof](../../paper_latex_and_notes/rl_notes/chapters/05-trajectories.tex)
   and [recurrence proof](../../paper_latex_and_notes/rl_notes/chapters/07-recurrence.tex).
   Preserve the author’s sequence and distinguish each editorial explanation.
   Match each new exercise to an end solution and test both links.
4. **Check the copies.** Open both PDFs from the [reading index](../../book/README.md)
   and compare them with their manuscript copies. Follow the [build workflow](../../CLAUDE.md#project-workflow).
   Record the evidence and any blocked steps in [results](results.md).

## Revision check · 01-02-2027

Use the [revision prompt](expt_v3/cc.md) to compare every accessible portion against the earlier captures and keep a [page map](expt_v3/diff.md). Keep the recalled comparison distinct from transcribed handwriting.
