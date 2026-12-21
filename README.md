# Reinforcement Learning · Notes, Derivations, and Exercises

**[Read the full book (PDF)](rl-notes.pdf)** · **[Chapter PDFs](book/README.md)** · **[All solutions (PDF)](paper_latex_and_notes/rl_notes/solutions/solutions.pdf)**

Brando Miranda · Reading edition 03 · December 2026 · 46 pages · 8 chapters · 38 exercises

**TLDR** One proof checker pays once. Both choosing the right lemma and applying it correctly can change the probability of that payment. The two derivatives explain why the policy gradient can have two terms for one reward.

[Step 4.5 on Sutton and Barto p. 325](paper_latex_and_notes/rl_notes/chapters/07-recurrence.pdf) · [What changes in Anarres?](book/anarres.pdf) · [Questions and photos](experiments/01_rl_notes_book_start_18Dec2026/expt_v1/prompts/README.md)

## Author’s edition · Chapter 0

**[Notation · 14-page PDF with ten worked exercises](book/rl-notes-author-edition.pdf)** · [Handwritten pages and transcriptions](experiments/04_handwritten_author_textbook_start_21Dec2026/README.md) · [Source map](experiments/04_handwritten_author_textbook_start_21Dec2026/source_map.md)

Which state did I actually see, and which action am I summing over? Reconstruct the trajectory from memory on page 8, then check the complete answers on pages 9–14. This edition starts with Brando’s handwriting and has its own page numbers.

## Start with a question

Each chapter PDF ends with its references and worked solutions. Page numbers below count from the cover of the full book.

| Question | Open a PDF | Pages |
| --- | --- | --- |
| What do we sample together in a single transition? | [1 · One-step laws](paper_latex_and_notes/rl_notes/chapters/01-laws.pdf) | 5–6 |
| How do we get the Bellman equation from the return? | [2 · Returns and values](paper_latex_and_notes/rl_notes/chapters/02-values.pdf) | 7–8 |
| What does one greedy update guarantee? | [3 · Planning](paper_latex_and_notes/rl_notes/chapters/03-planning.pdf) | 9–10 |
| What can we learn from one observed transition? | [4 · Learning](paper_latex_and_notes/rl_notes/chapters/04-learning.pdf) | 11–12 |
| Can we prove the policy gradient theorem directly from trajectory probabilities? | [5 · Trajectory scores](paper_latex_and_notes/rl_notes/chapters/05-trajectories.pdf) | 13–18 |
| When does critic error bias the actor? | [6 · Critics and policy changes](paper_latex_and_notes/rl_notes/chapters/06-critics.pdf) | 19–20 |
| Which expression gets replaced between lines 4 and 5? Why does step 6 depend on both $E$ and $\theta$? | [7 · Unrolling the gradient recurrence](paper_latex_and_notes/rl_notes/chapters/07-recurrence.pdf) | 21–24 |
| What are the state, action and environment when a language model writes a proof? | [8 · Tokens, responses and tools](paper_latex_and_notes/rl_notes/chapters/08-language.pdf) | 25–34 |
| Does switching Anarres training tasks change the grading kernel? | [Anarres case study](book/anarres.pdf) | 30–34, 46 |
| Where are the answers? | [Solutions to all exercises](paper_latex_and_notes/rl_notes/solutions/solutions.pdf) | 36–46 |

[Notation](rl-notes.pdf#page=4) · [Step 4.5 walkthrough](paper_latex_and_notes/notes/unrolling.md) · [Language model example](paper_latex_and_notes/notes/language-environment.md) · [Exercise map](paper_latex_and_notes/sources/coverage.md)

## Work on the book

- [Author-led edition from Brando's handwriting](experiments/04_handwritten_author_textbook_start_21Dec2026/README.md) · [Current writing prompt](experiments/04_handwritten_author_textbook_start_21Dec2026/expt_v3/cc.md) · [Full note](experiments/04_handwritten_author_textbook_start_21Dec2026/assets/2026-12-21_notability_rl_notation.pdf)
- [Manuscript and sources](paper_latex_and_notes/README.md) · [Main LaTeX file](paper_latex_and_notes/rl_notes/00_main.tex) · [PDF beside it](paper_latex_and_notes/rl_notes/00_main.pdf)
- [Experiment index](experiments/README.md) · [Book prompt](experiments/01_rl_notes_book_start_18Dec2026/expt_v1/cc.md) · [Prompt archive](experiments/01_rl_notes_book_start_18Dec2026/expt_v1/prompts/README.md) · [Anarres audit](experiments/02_anarres_reset_start_20Dec2026/results.md) · [Mixed-signal audit](experiments/03_anarres_mixed_signal_start_20Dec2026/results.md)
- [Agent instructions](AGENTS.md) · [Folder map](LAYOUT.md) · [Archive procedure](experiments/archive/README.md)
- [ ] **PPO and GRPO** remain author-led. Brando will set the scope and sequence with handwritten notes and prompts.

## Reproduce the PDF and checks

For Chapter 0 alone run `make check-author` followed by `make check-author-readers`. The full check includes both editions.

Use Python 3.10 or later, latexmk, pdfLaTeX, BibTeX, Latin Modern, TikZ and the standard LaTeX extra packages. The [GitHub workflow](.github/workflows/book.yml) lists the Linux packages.

```bash
python3 -m pip install -r requirements-check.txt
make check
make examples
```

`make book` builds the full book and extracts each reading copy from the same run. `make check-readers` verifies the committed source and PDF hashes without recompiling. Continuous integration runs this check before rebuilding. `make check` also runs the numerical tests and checks citations, solution order, named destinations and links in both directions.

At logits $(0.35,-0.4)$ and discount $0.8$, the [six-path example](src/examples/policy_gradient.py) gives $Z=1.4826764842$ and $\nabla J=(0.2156953860,0.2319364241)$. The same values follow from the trajectory scores, reward-to-go, exact action values, conditional mean rewards, both occupancy formulas and the recurrence. Finite differences provide an independent check.

## Sources

These original notes accompany Richard Sutton and Andrew Barto’s *Reinforcement Learning: An Introduction*, Jubayer Ibn Hamid’s *Reinforcement Learning* and two versions of his *Deep Reinforcement Learning*. See [numbering and errata](paper_latex_and_notes/sources/errata.md), [edition identifiers](paper_latex_and_notes/sources/manifest.yaml) and [source editions](paper_latex_and_notes/source-editions/README.md). The four annotated prompt images identify the original passages. Full third-party readers stay outside this project. No project-wide reuse license has been selected.

**[Doc link](https://github.com/brando90/rl-notes/blob/main/README.md)**
