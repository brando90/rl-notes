# Author source inventory — 12-21-2026

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/04_handwritten_author_textbook_start_21Dec2026/author_source_inventory.md>

**TLDR** [Read Chapter 0](../../book/rl-notes-author-edition.pdf). The author’s edition draws on four pages of handwriting exported from Notability, two distinct notebook photos and Brando’s earlier questions. See the [source map](source_map.md) for the contribution of each page and the changes made while editing.

As of 12-21-2026. Chapter 0 is the first readable milestone. Subsequent topics below remain a proposed order.

## Source hierarchy

The author's material determines the questions, notation, sequence and emphasis of the new edition. Editorial additions can connect those ideas, explain prerequisites and correct mathematics, but must have their own provenance. A file supplied by the author is not automatically proof that the author personally composed every sentence in it.

Keep four layers distinct: the original image or text; a faithful transcription; a readable editorial interpretation; and a mathematically checked exposition. Preserve the first two when correcting the last two. Where a source is unclear, record the uncertainty rather than silently supplying a missing claim.

## Content sources

The IDs below are stable identifiers for section-level attribution. An ID identifies a source category and its recorded artifact; it does not certify every mathematical claim in that artifact.

| ID | Source and verified local pointer | Provenance and permitted use |
| --- | --- | --- |
| **N1** | [Initial preview](assets/2026-12-21_notability_rl_notation_preview.webp) and [transcription](assets/2026-12-21_notability_rl_notation_preview.md) | The 864 × 1118 preview ends at a cropped edge. It is an earlier view of N1F. |
| **N1F** | [Complete Notability PDF](assets/2026-12-21_notability_rl_notation.pdf) and [four-page transcription](assets/2026-12-21_notability_rl_notation.md) | All four written pages of *Note Dec 21, 2026*. The editor also showed a blank fifth canvas. Brando’s trajectory conventions, tilde, policy comparison and recall exercise. |
| **N2** | [Lined page](assets/handwritten_chapter_zero.jpeg) and [transcription](assets/handwritten_chapter_zero.md) | One photo supplied twice. Conditional expectation, reward arguments and applications to values and learning. |
| **N3** | [Cream page](assets/handwritten_trajectory_score.jpeg) and [transcription](assets/handwritten_trajectory_score.md) | L5, L6, environment loop, reward routine and marginal mean. Background print is separate. |
| **U1** | [User-supplied policy-gradient mathematical text](../01_rl_notes_book_start_18Dec2026/expt_v1/prompts/01_policy_gradients.txt), with its [archive explanation](../01_rl_notes_book_start_18Dec2026/expt_v1/prompts/README.md). | Preserved mathematical input covering the trajectory law, boundary conventions, rewards, direct gradient derivation and occupancy. The archive records recovery of displays from supplied text and retains contested starting claims. Treat this as user-supplied text; sentence-by-sentence composition provenance is not established. Keep its raw claims separate from subsequent corrections. |
| **U2** | [Exact unrolling questions and follow-ups](../01_rl_notes_book_start_18Dec2026/expt_v1/prompts/02_unrolling.md). | The block quotations preserve Brando's questions, including the line 4-to-5 jump, the phrase “unrolling the recurrence for ∇vπ,” the requested step 4.5, and apparent reward double counting. Surrounding summaries and chapter links are editorial context. |
| **U3** | [Exact notation and language-model requests](../01_rl_notes_book_start_18Dec2026/expt_v1/prompts/03_notation_and_language.md). | The block quotations establish Brando's preference for explicit environment and policy dependence, clear language-model environment definitions, and author-led treatment of PPO and GRPO. Surrounding explanations are editorial context. |
| **R1** | [Index of four annotated reference images and paired sidecars](../01_rl_notes_book_start_18Dec2026/assets/README.md). | The printed pages are by Richard S. Sutton and Andrew G. Barto, or Jubayer Ibn Hamid. Brando supplied the annotations and reading aids. Attribute the annotations separately; do not describe the printed prose or equations as Brando's own writing. The sidecars are selected editorial transcriptions, not complete page transcriptions. |
| **E1** | [Edited reader-question summaries](../../paper_latex_and_notes/sources/user-notes/README.md). | The file explicitly labels its contents editorial summaries. Use it to find questions and related chapters, not as a verbatim author source. Trace any substantive attribution back to U1–U3 or an original image. |
| **E2** | [Existing manuscript source](../../paper_latex_and_notes/rl_notes/00_main.tex), [notation dictionary](../../paper_latex_and_notes/rl_notes/notation.tex), and [coverage map](../../paper_latex_and_notes/sources/coverage.md). | Existing developed exposition and project infrastructure. These are useful for comparison, definitions, examples and build reuse. Their presence in the author's repository does not establish that every paragraph was personally written by Brando. Record reused exposition as editorial material unless a more specific author source supports it. |
| **E3** | Earlier standalone Chapter 0 exercise packet, associated with the [lined-page request](expt_v2/prompts/00_chapter_zero.md). | The earlier edited packet supplied the four-cell example, two-step extension and five exercise keys. The current chapter includes reworked statements and solutions. The numerical choices are editorial. |

### R1 image-level pointers

| Image | Printed source | Paired reading record |
| --- | --- | --- |
| [Sutton and Barto overview](../01_rl_notes_book_start_18Dec2026/assets/sutton_barto_325_overview.webp) | *Reinforcement Learning: An Introduction*, second edition, §13.2, printed p. 325. | [Selected transcription and provenance](../01_rl_notes_book_start_18Dec2026/assets/sutton_barto_325_overview.md) |
| [Sutton and Barto numbered view](../01_rl_notes_book_start_18Dec2026/assets/sutton_barto_325_numbered.webp) | The same printed proof; the handwritten numbers are reading aids. | [Selected transcription and provenance](../01_rl_notes_book_start_18Dec2026/assets/sutton_barto_325_numbered.md) |
| [Hamid overview](../01_rl_notes_book_start_18Dec2026/assets/hamid_14_overview.webp) | *Deep Reinforcement Learning*, 66-page handout, p. 14. | [Selected transcription and provenance](../01_rl_notes_book_start_18Dec2026/assets/hamid_14_overview.md) |
| [Hamid numbered view](../01_rl_notes_book_start_18Dec2026/assets/hamid_14_numbered.webp) | The same handout page; the handwritten numbers are reading aids. | [Selected transcription and provenance](../01_rl_notes_book_start_18Dec2026/assets/hamid_14_numbered.md) |

## Requirement sources

These sources establish what to build and deliver. They are separate from the mathematical content sources above.

| Record | Requirement supported |
| --- | --- |
| [Original book commission](../01_rl_notes_book_start_18Dec2026/expt_v1/prompts/00_book.md) | Original explanations and exercises, with complete worked solutions together at the end. Keep the new textbook separate from reference-reader editions. |
| [Publication and archive requests](../01_rl_notes_book_start_18Dec2026/expt_v1/prompts/04_publication.md) | Readable PDFs in GitHub, the existing root manuscript organization, prompts under their experiments, original image preservation and archive records. |
| [Current project instructions](../../AGENTS.md) and [workflow](../../CLAUDE.md) | The BMG–SB–H project notation, source and exercise checks, reading PDFs, and author-led scope for proximal policy optimization (PPO) and group relative policy optimization (GRPO). |
| [Earlier consolidated writing prompt](../01_rl_notes_book_start_18Dec2026/expt_v1/cc.md) and [its historical versions](../01_rl_notes_book_start_18Dec2026/expt_v1/prompts/history/README.md) | Previous editorial assignments and workflow context. They are not themselves verbatim author prose and do not determine the new edition's chapter order. |

## Reading order

Start with the completed notation chapter. The remaining order follows Brando’s questions and can change with later notes.

| Order | Focus | Author-source anchor | Boundary |
| --- | --- | --- | --- |
| **0** | [Notation, timing and the trajectory law](../../book/rl-notes-author-edition.pdf). | N1F, N2, N3, U1 and U3. | The [ledger](source_map.md) separates the handwriting, E3 exercises, new examples and proofs. |
| **1** | **Policy gradients from trajectory rollouts.** Develop the score identity, reward-to-go, action values, expected visits and exact occupancy normalization. | U1. | Preserve the supplied derivation separately from a corrected exposition. State assumptions for conditioning, differentiation, stopping and normalization. |
| **2** | **What unrolling actually substitutes.** Show the missing intermediate line, repeated substitution with its remainder, and how one reward can depend on multiple decisions. | U2 and Brando's annotations within R1. | Credit the printed proofs to their authors. Keep the local step 4.5 and handwritten line numbers distinct from printed equation numbering. |
| **Later** | **The environment when a language model acts.** Define token, complete-response and tool-interaction choices of action; distinguish the initial law from fixed-state transitions. | U3. | Expand in response to the stated author questions and subsequent notes. Keep PPO and GRPO on the author-led roadmap until Brando supplies their direction. |

The current book's broader planning, control, approximation and critic chapters can supply editorial reference material when necessary. Their existence alone is not a reason to import their full outline into this edition.

## Attribution and correction record for future writing

For each proposed section, record its source ID and exact page, image region or quoted passage; the author's original claim or question; the editorial paraphrase; added definitions or examples; corrections and their reasons; and external references. Use source comments or a companion table so the final prose remains readable.

“Mostly based on the author's writing” means that his questions, mathematical choices and order of explanation drive the manuscript. Do not manufacture a percentage of author-written words without a defined method and sufficient provenance. In particular, E1 and E2 do not become primary author sources through copying.

The [existing archive note](../01_rl_notes_book_start_18Dec2026/expt_v1/prompts/README.md) already separates starting claims from checked statements. Preserve that distinction when revisiting sampled rewards versus conditional means. Record the conditions behind any occupancy normalization or variance claim, rather than silently strengthening a source statement. Use the [reference manifest](../../paper_latex_and_notes/sources/manifest.yaml) and [version-specific observations](../../paper_latex_and_notes/sources/errata.md) to distinguish the Hamid editions and their numbering.

## Current limitations

- Use N1F for the full note. Small superscripts, crossed-out text and marginal annotations remain tentative where marked.
- U1 is preserved user-supplied text with recorded reconstruction of some displays; it is not a clean transcription of N1 and must not be presented as one.
- R1 mixes third-party printed material with author annotations. Existing sidecars cover selected visible material and flag uncertain handwriting.
- E1 and E2 are editorial resources. This inventory does not establish personal authorship of their prose or report a fresh mathematical verification of their contents.
- The [execution record](results.md) covers the first chapter only. Later chapter outlines are editorial proposals.
