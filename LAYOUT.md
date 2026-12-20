# Project layout · 20 December 2026

**[Doc link](https://github.com/brando90/rl-notes/blob/main/LAYOUT.md)**

**TLDR** [Read PDFs](book/README.md), [edit LaTeX](paper_latex_and_notes/README.md), or [find the request and evidence](experiments/README.md). The root [reading PDF](rl-notes.pdf) keeps its original address.

| Earlier path | Current home |
| --- | --- |
| `book/main.tex` | [Manuscript](paper_latex_and_notes/rl_notes/00_main.tex) and [PDF](paper_latex_and_notes/rl_notes/00_main.pdf) |
| `book/chapters/`, `book/solutions/` | [Chapters](paper_latex_and_notes/rl_notes/chapters/) and [solutions](paper_latex_and_notes/rl_notes/solutions/) |
| `notes/`, `sources/`, `source-editions/` | [Notes, source records and reference status](paper_latex_and_notes/README.md) |
| `scripts/` | [Book tools](paper_latex_and_notes/support/) |
| `examples/` | [Shared examples](src/examples/) |
| `prompts/book.md` | [Current prompt](experiments/01_rl_notes_book_start_18Dec2026/expt_v1/cc.md) and [published versions](experiments/01_rl_notes_book_start_18Dec2026/expt_v1/prompts/history/README.md) |

This project uses [Brando’s research layout](https://github.com/brando90/agents-config/blob/main/skills/expt-folders/references/research-repo-layout.md) with two reading conventions. Keep `book/` as a PDF entry point. Keep all prompts with their numbered experiments, including shared writing prompts. Store shared Python examples in `src/`. No separate dataset is shipped.

Before moving an active path, check the Makefile, CI, tests, relative links, agent rules and open work on the remote. Update them together. The [previous layout](https://github.com/brando90/rl-notes/tree/39aca7e6fa17b1d4360816716d6492bdd6a995eb) remains accessible in history.
