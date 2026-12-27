# 04 · Chapter 0 writing and verification results

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/04_handwritten_author_textbook_start_21Dec2026/results.md>

**TLDR:** [The 14-page chapter](../../book/rl-notes-author-edition.pdf) grew from four written Notability pages and two notebook photos. The draft follows the author’s questions from a single dot to the trajectory score. It includes ten worked exercises.

As of 12-21-2026.

[Chapter PDF](../../book/rl-notes-author-edition.pdf) · [Source](../../paper_latex_and_notes/author_edition/00_main.tex) · [Answers](../../paper_latex_and_notes/author_edition/solutions/00-notation.tex) · [Source map](source_map.md) · [Checker](../../paper_latex_and_notes/support/check_notation.py)

## What ran on 12-21-2026

| Pass | Inputs and action | Outcome |
| --- | --- | --- |
| [V1](expt_v1/cc.md) | Preserve the cropped [preview](assets/2026-12-21_notability_rl_notation_preview.webp), its [transcription](assets/2026-12-21_notability_rl_notation_preview.md) and the author’s requests. | The initial intake had one 864 × 1118 preview of 145,918 bytes. The original preview and its record remain intact. The brief set the goals for the later passes. |
| [V2](expt_v2/cc.md) | Read both notebook photos. Reconcile the duplicate lined page with the earlier five-exercise draft. Typeset the chapter, redraw the diagrams, expand L5 and L6 and check a two-step example. | A first build with eight exercises included the sample-versus-mean question, its counterexample and the argument in expectation. |
| [V3](expt_v3/cc.md) | Export and transcribe the [complete Notability note](assets/2026-12-21_notability_rl_notation.pdf). Read the cross-page passages as a unit. | Four written pages, 1,785,132 bytes. The trailing fifth editor canvas was blank. The new pass adds the observation convention, policy comparison, table, practice instructions and four-part recall exercise. |
| [Review](expt_v2/verify.md) | Compare against all sources, inspect the rendered pages, check the formulas, anchors and file hashes. | The two published chapter copies have identical bytes. Exercises 0.1–0.10 each have a cue and an answer. The 20 links to and from solutions resolve. |

The writing and review assignments were carried out in the working session. The source material is archived separately from the prose produced by the writing passes. The [inventory](author_source_inventory.md) and [ledger](source_map.md) explain E3 and all subsequent editorial choices.

## Numbers a reader can reproduce

For the four-cell worked example, fix the initial state $s$. Action $a$ uses the table and action $b$ always gives $(0,v)$. Each action has probability one half at the test point.

| Question | Result |
| --- | --- |
| Sum the column for $u$ after $a$, then normalize | Column mass $3/8$. The normalized weights are $1/3$ and $2/3$, so the expectation of one is $1$. An impossible column has mass zero and cannot be normalized by division. |
| Marginalize over the first action | $\Pr_{E,\theta}(S_1=u)=3/16$ and $\Pr_{E,\theta}(S_1=v)=13/16$ given this start. |
| Average the immediate reward after $a$ | $2$ under either the reward marginal or the joint outcome law. Conditioning additionally on $u$ gives $8/3$. |
| Test the simulator at $(s,a)$ | The actual probability of $(4,u)$ is $1/4$. Independent draws from the marginals give $3/16$. |
| Evaluate with discount $1/2$ | The action values are $11/4$ and $0$. Their policy average is $11/8$ and their maximum is $11/4$. |
| Update after observing $(4,u)$ | $9/4$ with the sample and $7/4$ with its pre-transition mean. Both updates average to $23/16$ conditional on $(s,a)$. |
| Replace the first reward in L6 on that path | At logit zero and discount $1/2$ the contributions are $3$ and $2$. The expectation agrees under the stated assumptions, as proved on page 12. |

The checker enumerates the paths, uses exact rational arithmetic and compares both score estimators at three action probabilities. The numerical derivative below uses a centered difference at logit zero with step $10^{-5}$.

| Discount | Exact derivative and score average | Numerical derivative |
| --- | --- | --- |
| $1$ | $7/8$ | 0.87499999999 |
| $1/2$ | $11/16$ | 0.68750000000 |

## Checks and scope

- `make check-author` and `make check-author-readers` passed. The [reader manifest](../../paper_latex_and_notes/author_edition/readers.json) records the LaTeX inputs and the two PDF hashes. The [source manifest](source_manifest.json) covers the preview, both JPEGs and the PDF export.
- Inspected all 14 rendered pages, including labels, the two diagrams, exercise placement and the six pages of answers. The archive retains the private sharing link outside Git.
- `GITHUB_ACTIONS=true make check` and `make examples` passed in an isolated build copy. The repository suite ran 23 tests, including local Markdown links and attachment provenance. The 46-page reading edition remains unchanged in the publication diff.
- Some symbols near the expectation of one, small superscripts and blue annotations remain uncertain. They are marked in the transcriptions. The [ledger](source_map.md) gives the mathematical choices made under that uncertainty. This run covers the notation chapter. Other proposed chapters remain in the inventory.
