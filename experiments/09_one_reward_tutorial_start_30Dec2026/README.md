# 09 · One reward, two decisions · 12-30-2026

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/09_one_reward_tutorial_start_30Dec2026/README.md)**

**TLDR** As of 12-30-2026 this record maintains the reading path through Chapter 0, Chapters 1–8 and the verifier companion. The combined reader depends on all three publications and stays active as they change.

[Request](expt_v1/prompts/00_wave4.md) · [Reproduction prompt](expt_v1/cc.md) · [Preregistration](PREREG.md) · [Protocol](PROTOCOL.md) · [Results](results.md) · [Checkpoint](CKPT_tutorial.md)

## Read or reproduce

[One reward, two decisions](../../book/one-reward.pdf) · [Exercise T1](../../book/one-reward.pdf#page=48) · [Solution](../../book/one-reward.pdf#page=68) · [Readiness](HONEST_MONOGRAPH_READINESS_12-30-2026.md)

From the repository root, run `make check-readers check-author-readers check-tutorial` to check the committed files and exact arithmetic. Use `make tutorial` to typeset the [four new pages](../../paper_latex_and_notes/notes/one-reward.tex) and [assemble](../../paper_latex_and_notes/support/tutorial.py) them with the three published PDFs. The assembler preserves the editions and places the solutions last. Run `make check` for the full build, including the tests for broken links.

The fixed page ranges in the assembler match this edition. After repagination update the ranges, the guide and its targets together. The [manifest](../../book/one-reward.json) binds the tutorial to the PDFs, shared preamble, editorial pages and assembly code.

To repeat the independent rendering comparison, install PyMuPDF (verified with 1.27.1) and run `python3 experiments/09_one_reward_tutorial_start_30Dec2026/expt_v1/compare_pages.py`. It compares each inherited page with its source at 110 dots per inch, including link positions and destinations. This additional check is optional for a normal build.
