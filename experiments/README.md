# Experiments and writing records

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/README.md)**

**TLDR** Each question has a numbered folder on `main`. Keep every prompt, revision, image, protocol and result with the work that produced it.

| Started | Work | Prompts and inputs | Protocol and findings | Status |
| --- | --- | --- | --- | --- |
| 18 Dec 2026 | [01 · RL notes](01_rl_notes_book_start_18Dec2026/README.md) | [Writing prompt](01_rl_notes_book_start_18Dec2026/expt_v1/cc.md) · [Reader requests](01_rl_notes_book_start_18Dec2026/expt_v1/prompts/README.md) · [Four annotated photos](01_rl_notes_book_start_18Dec2026/assets/README.md) | [Protocol](01_rl_notes_book_start_18Dec2026/PROTOCOL.md) · [Checks](01_rl_notes_book_start_18Dec2026/results.md) | Active book |
| 20 Dec 2026 | [02 · Anarres reset law](02_anarres_reset_start_20Dec2026/README.md) | [Question and audit prompt](02_anarres_reset_start_20Dec2026/expt_v1/cc.md) · [Checker](02_anarres_reset_start_20Dec2026/expt_v1/audit.py) | [Protocol](02_anarres_reset_start_20Dec2026/PROTOCOL.md) · [Results](02_anarres_reset_start_20Dec2026/results.md) | Open for review |
| 20 Dec 2026 | [03 · Anarres mixed-group signal](03_anarres_mixed_signal_start_20Dec2026/README.md) | [Question and audit prompt](03_anarres_mixed_signal_start_20Dec2026/expt_v1/cc.md) · [Checker](03_anarres_mixed_signal_start_20Dec2026/expt_v1/audit.py) | [Protocol](03_anarres_mixed_signal_start_20Dec2026/PROTOCOL.md) · [Results](03_anarres_mixed_signal_start_20Dec2026/results.md) | Open for review |
| 21 Dec 2026 | [04 · Author’s edition](04_handwritten_author_textbook_start_21Dec2026/README.md) · [Chapter 0 PDF](../book/rl-notes-author-edition.pdf) | [Writing prompt](04_handwritten_author_textbook_start_21Dec2026/expt_v3/cc.md) · [Notebook and transcriptions](04_handwritten_author_textbook_start_21Dec2026/README.md#start-with-the-handwritten-question) · [Sources](04_handwritten_author_textbook_start_21Dec2026/source_map.md) | [Protocol](04_handwritten_author_textbook_start_21Dec2026/PROTOCOL.md) · [Results](04_handwritten_author_textbook_start_21Dec2026/results.md) | Chapter 0 built · ten worked exercises |
| 28 Dec 2026 | [05 · Monograph hardening & readiness](05_monograph_hardening_llm_bridge_and_readiness_start_28Dec2026/README.md) · [Mega report](../paper_latex_and_notes/mega_tech_report/mega_tech_report.pdf) | [Hardening prompt](05_monograph_hardening_llm_bridge_and_readiness_start_28Dec2026/expt_v1/cc.md) · [Checkpoint](05_monograph_hardening_llm_bridge_and_readiness_start_28Dec2026/CKPT_monograph_hardening.md) | [Protocol](05_monograph_hardening_llm_bridge_and_readiness_start_28Dec2026/PROTOCOL.md) · [Results](05_monograph_hardening_llm_bridge_and_readiness_start_28Dec2026/results.md) · [Honest readiness](05_monograph_hardening_llm_bridge_and_readiness_start_28Dec2026/HONEST_MONOGRAPH_READINESS_ASSESSMENT_12-28-2026.md) | Reconciled dual-family QA · 28/28 tests |
| 29 Dec 2026 | [06 · Deriving REINFORCE](06_author_note_start_29Dec2026/README.md) | [Request](06_author_note_start_29Dec2026/expt_v1/prompts/00_author_request.md) · [Prompt](06_author_note_start_29Dec2026/expt_v1/cc.md) · [Source](06_author_note_start_29Dec2026/source_manifest.json) | [Protocol](06_author_note_start_29Dec2026/PROTOCOL.md) · [Checks](06_author_note_start_29Dec2026/results.md) | Original PDF pending · both editions unchanged |

## Add a question

1. Continue an existing folder when the question is the same. For a new line of work, allocate the next free number in `NN_<setup_name>_start_<DDMonYYYY>`. Keep the start date when updating an existing record.
2. Set out the scientific question, scope, evidence and checks in `PROTOCOL.md`. Identify retrospective work. Log amendments with their dates. A material change in the question warrants its own record.
3. Save the task as `expt_v1/cc.md`. Store each original request in the version’s `prompts/` directory or alongside a short self-contained prompt. Preserve a revision before changing its instructions. Link to the exact prompt and input versions in `results.md`.
4. Put original images in `assets/` under descriptive snake_case names. Keep the extension and bytes. Link the original and its same-name Markdown transcription from the request, retaining the supplied filename, author, source page, date when known and uncertain readings. Mark third-party pages. Review public content before staging.
5. Record the outcome and limitations. Update the table, cross-link the PDF and keep archival records intact when paths move.

Use the [archive procedure](archive/README.md) only once the work has a final outcome. [Project layout](../LAYOUT.md) · [Read the book](../book/README.md)
