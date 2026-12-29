# Update the textbook from Brando’s 12-28-2026 note · 12-29-2026

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/06_author_note_start_29Dec2026/expt_v1/cc.md>

**TLDR:** Identify what Brando Miranda’s 12-28-2026 note adds to the reinforcement
learning textbook. Archive the complete original PDF, update the author’s edition
and assess the reading edition separately. If the full note is inaccessible,
preserve the evidence and leave both editions unchanged.

1. **Check the baseline.** Read the [request](prompts/00_author_request.md),
   [project rules](../../../AGENTS.md), [writing prompt](../../01_rl_notes_book_start_18Dec2026/expt_v1/cc.md)
   and [Chapter 0 source map](../../04_handwritten_author_textbook_start_21Dec2026/source_map.md).
   Start on current `main`, preserve concurrent edits and run
   `make check-author-readers check-readers` from the repository root.
2. **Identify the source.** Use the private share corresponding to the
   [manifest](../source_manifest.json). Try Notability’s supported PDF export
   or a matching authorized copy. If only a preview is available, label visible
   fragments as partial, record the access barrier and missing evidence, then
   proceed to step 5. Never infer unseen text or turn a preview into a source PDF.
3. **Archive and transcribe.** Verify the title, ownership and completeness.
   Review every page for private or unrelated material. Compare rendered pages
   with prior sources and distinguish repeats, revisions and new writing. Preserve
   earlier versions. Save the verified original PDF byte for byte under `assets/`
   with a dated name. Record its original filename, export date when known,
   page count and SHA-256 digest. Transcribe each page in a same-name Markdown
   file, mark uncertain symbols and link both files from the request.
4. **Keep the editions distinct.** Follow Brando’s questions and sequence in the
   [author’s edition](../../../paper_latex_and_notes/author_edition/00_main.tex).
   Map each addition to its source page and region. Distinguish editorial
   assumptions, corrections and proofs. The [reading edition](../../../paper_latex_and_notes/rl_notes/00_main.tex)
   allows freer exposition. Change it only where the request and evidence warrant.
   In [BMG–SB–H notation](../../../paper_latex_and_notes/rl_notes/notation.tex),
   start from $P_{E,\theta}(\tau)$. For the sampling question, distinguish a fixed
   start from the states visited later. Show which variables each expectation
   averages, derive the normalization for the stated objective and check it
   by enumerating a finite example. Pair each exercise with a complete end solution
   under the same key. Rebuild changed PDFs beside their sources and refresh the
   reader manifests. Run `make check` and `make examples`. Inspect changed pages
   and exercise links in both directions.
5. **Verify and publish.** Open both PDFs from the [reading index](../../../book/README.md).
   Record checks, changes and outstanding source needs in [results](../results.md).
   Inspect the staged diff for private links, unreviewed material and unrelated edits.
   Reconcile current `main`, push the scoped changes without force and verify the remote files.

TL;DR: Use the requested Codex run, Notability and the book’s Makefile to deliver
the original export, checked transcription and revised PDFs or a precise record of pending intake.
