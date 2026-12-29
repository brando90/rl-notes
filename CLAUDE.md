# Work on rl-notes

**[Doc link](https://github.com/brando90/rl-notes/blob/main/CLAUDE.md)**

**TLDR** Answer the question in BMG–SB–H notation, keep prompts and original attachments with their experiments, then publish the checked PDFs with the sources.

## Start here

Refresh Brando’s shared rules at the start of a task. If the checkout is missing, run `git clone https://github.com/brando90/agents-config.git ~/agents-config`. Otherwise run `git -C ~/agents-config pull --ff-only`. Offline, use the local copy. Read `~/agents-config/INDEX_RULES.md` and the matching rules. With connector-only access use the [shared index](https://github.com/brando90/agents-config/blob/main/INDEX_RULES.md) and the referenced files directly.

Follow the [instruction authoring guide](https://github.com/brando90/agents-config/blob/main/docs/instruction-audit/README.md#write-agent-instructions) when writing agent instructions.

@AGENTS.md

## Project workflow

For each Notability note, follow [Notability intake](AGENTS.md#notability-intake)
before editing. Commit the full, untouched PDF with its prompt, provenance, SHA-256
and transcription in its own numbered experiment. If only a preview is available,
record the missing PDF and preserve both editions.

For handwritten notes, follow [Handwritten notes](AGENTS.md#handwritten-notes).
Have a strong model read, transcribe and interpret them. Commit each original
Notability PDF, plus captured page images, with that transcription.

Use [the notation and teaching rules](AGENTS.md#default-notation) for every explanation. Keep PPO and GRPO author-led. For a reader question, start from the exact line at which the reader got stuck. Give an original example, matching problem and complete solution at the end.

- Read [the current prompt](experiments/01_rl_notes_book_start_18Dec2026/expt_v1/cc.md) and [manuscript](paper_latex_and_notes/rl_notes/00_main.tex). Every chapter and every solution file must be included in source order. The semantic exercise and solution keys must match.
- Publish the [complete PDF](rl-notes.pdf), [reading index](book/README.md) and
  [chapter PDFs](paper_latex_and_notes/rl_notes/chapters/) with the LaTeX. Share the PDF
  first. Keep each edition’s `00_main.pdf` beside its `00_main.tex`.
- Use `make check`, `make examples` and a visual check of changed pages. Run `make check-readers` before a rebuild to check an existing commit. After rebuilding include `readers.json`. Override `PYTHON` and `LATEXMK` for other local installations. No API key is needed.
- Shared examples live in `src/examples/` and their tests in `tests/`. The [Anarres audit](experiments/02_anarres_reset_start_20Dec2026/README.md) reads released YAML and CSV files from a separate checkout. It needs PyYAML. The [mixed-signal audit](experiments/03_anarres_mixed_signal_start_20Dec2026/README.md) reads released CSV files from the same kind of checkout. Keep that checkout and third-party PDFs outside Git here.
- [Track versions and source status](paper_latex_and_notes/sources/manifest.yaml). Use [the folder map](LAYOUT.md) before moving files.

## Git and experiments

Commit and push directly to `main`, following the owner's standing instruction. Inspect changes and preserve concurrent work. Run `git pull --rebase` before pushing, never force-push, and never clobber in-flight edits. Each piece of work lives in `experiments/<name>/` on `main`. Use `experiments/NN_<setup_name>_start_<DDMonYYYY>/` as the canonical record. Do not create branches or pull requests for that work. Shared files such as `README.md`, `AGENTS.md`, `CLAUDE.md` and the manuscript stay where they belong. With GitHub tools, read the current tip, integrate any changes and use a nonforced update with the expected parent.

All prompts in this project belong to their [experiment](experiments/README.md), including book prompts. Store the runnable version in `expt_vN/cc.md`, the original requests in `expt_vN/prompts/`, and supplied prompt images in `assets/`. Save the original image bytes under a descriptive name with a same-name Markdown transcription, attribution, original filename and a link to the requesting prompt. Link both from the request. Preserve old versions. Exclude private links, credentials, correspondence and full reference downloads. Record the question in `PROTOCOL.md`, the findings in `results.md` and the status in the [index](experiments/README.md). Follow the [archive protocol](experiments/archive/README.md) when work closes.
