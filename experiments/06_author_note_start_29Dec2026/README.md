# 06 · Deriving REINFORCE from a fixed start

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/06_author_note_start_29Dec2026/README.md)**

**TLDR** Brando’s 12-28-2026 note asks which variables are averaged when the initial state is fixed. The supplied screenshots are transcribed. The original all-pages PDF is pending. Both textbook editions remain unchanged.

[Capture request](expt_v2/prompts/00_capture_request.md) · [Run the capture prompt](expt_v2/cc.md) · [Earlier textbook request](expt_v1/prompts/00_author_request.md) · [Assets](assets/README.md) · [Transcription](assets/2026-12-28_notability_reinforce.md) · [Source status](source_manifest.json) · [Protocol](PROTOCOL.md) · [Results](results.md)

## What the note shows

The handwritten title is “Deriving RENFORCE”. The note starts from a fixed observed state $\tilde s_t$, writes a local action average, and then asks whether $S_t$ needs a bar as well as $A_t$. A red correction says the first derivation missed an expectation. An arrow points to Sutton and Barto’s policy-gradient theorem, equation 13.5, page 326, and to the weighted sum over states. The later pages rewrite $q_{\pi_\theta}$ and $G_t$ from the trajectory and ask for a clearer expectation notation.

The complete reading is the [transcription](assets/2026-12-28_notability_reinforce.md). The [screenshot PDF](assets/2026-12-28_notability_reinforce_from_screenshots.pdf) is the uncropped reading source. The [print PDF](assets/2026-12-28_notability_reinforce_print.pdf) is cropped at the edges.

The [editorial check](results.md#one-reward-two-decisions) uses a problem already in the reading edition. It is separate from the handwriting.

## Reading copies

| Edition | Scope | Build |
| --- | --- | --- |
| [Author’s edition](../../book/rl-notes-author-edition.pdf) | Brando’s Chapter 0, with source mapping and labeled editorial work | [LaTeX](../../paper_latex_and_notes/author_edition/00_main.tex) · `make author-edition` |
| [Reading edition 03](../../book/rl-notes.pdf) | Eight chapters with broader explanations, exercises and solutions | [LaTeX](../../paper_latex_and_notes/rl_notes/00_main.tex) · `make book` |

This experiment started on 12-29-2026. It remains in the [active index](../README.md) until the original [source intake](../../AGENTS.md#notability-intake) and review are complete. The capture request asks for transcription only, so both editions stay unchanged.

## Revision reported 01-02-2027

[New request](expt_v3/prompts/00_revision_request.md) · [Comparison by page](expt_v3/diff.md) · [Answer to the recalled question](../13_grpo_reinforce_start_02Jan2027/advantage_01-02-2027.pdf)

The original export remains pending. The prior screenshot transcript describes the December captures.
