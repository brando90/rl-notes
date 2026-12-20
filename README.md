# Reinforcement Learning: Notes, Derivations, and Exercises

**[Doc link](https://github.com/brando90/rl-notes/blob/main/README.md)**

**TLDR** How can one reward produce two gradient terms? This book starts from the joint law of a trajectory and proves the policy gradient theorem two ways. Each proof explains what happens to the initial state, the reward and the policy’s influence on future visits.

**Brando Miranda** · Reading edition 02 · December 2026 · 8 chapters · 36 exercises with worked solutions

[Read the book](rl-notes.pdf) · [The missing step 4.5](notes/unrolling.md) · [Exercise map](sources/coverage.md) · [Source notes](sources/errata.md)

**Chapter 8 draft** · [Where is the environment when an LLM writes?](notes/language-environment.md) Follow a proof from the first token through a tool reply to the final grade.

## Start with a question

| If you are wondering… | Read | PDF page |
| --- | --- | --- |
| Why average a conditional mass rather than a joint mass? | [One-step laws](book/chapters/01-laws.tex) | 5–6 |
| Where does the Bellman recursion come from? | [Returns and values](book/chapters/02-values.tex) | 7–8 |
| Does one greedy update guarantee optimality? | [Planning](book/chapters/03-planning.tex) and [learning](book/chapters/04-learning.tex) | 9–12 |
| Can we get the theorem without Bellman recursion? | [From a path score to expected visits](book/chapters/05-trajectories.tex) | 13–18 |
| Which critic errors bias the actor? | [Critics and policy changes](book/chapters/06-critics.tex) | 19–20 |
| What does “unrolling” mean on p. 325 of Sutton and Barto? | [Step 4.5 and the full substitution](notes/unrolling.md) | 21–23 |
| Does the step-6 probability depend on the environment or policy? | [The joint marginal](book/chapters/07-recurrence.tex) | 24 |
| What are the state, action and environment in a language model? | [One proof, three choices of action](book/chapters/08-language.tex) | 25–30 |
| Where are the answers? | [Complete solutions](book/solutions/) | 32–38 |

Page numbers count from the PDF cover. In the PDF, use the green links to go from a problem to its solution and back. [The notation guide](book/notation.tex) maps the BMG–SB–H symbols to the sources.

## Roadmap

- [ ] **PPO and GRPO for understanding RL environments.** Brando will lead this part with his handwritten notes and prompts. [Authoring guidance](AGENTS.md#author-led-topics)

## Reproduce the book

Use Python 3.10 or later and a LaTeX installation with latexmk, pdfLaTeX, BibTeX, Latin Modern, TikZ and the standard LaTeX extra packages. See the [CI environment](.github/workflows/book.yml) for a Linux setup.

```bash
python3 -m pip install -r requirements-check.txt
make check
```

- `make book` builds [rl-notes.pdf](rl-notes.pdf) from [book/main.tex](book/main.tex).
- `make test` runs the numerical checks with the Python standard library.
- `make examples` prints the exact values, Monte Carlo demonstration, six-path gradients, variance counterexample and [token and tool paths](examples/language_environment.py).
- `make check` builds the PDF, runs the tests and verifies solution ordering, citations and PDF destinations.

At logits $(0.35,-0.4)$ and discount $0.8$, [the six-path example](examples/policy_gradient.py) gives $Z=1.4826764842$ and $\nabla J=(0.2156953860,0.2319364241)$. The gradient from direct differentiation agrees with full returns, reward-to-go, exact action values, mean rewards, both occupancy formulas, the recurrence and finite differences.

## Sources and contributions

These are original study notes written alongside Richard Sutton and Andrew Barto’s *Reinforcement Learning: An Introduction* and Jubayer Ibn Hamid’s *Reinforcement Learning* and two revisions of *Deep Reinforcement Learning*. See [the numbering comparison](sources/errata.md) for L5, L6 and T7. The [source manifest](sources/manifest.yaml) identifies the versions and [permissions](sources/permissions.md) records what remains open. Third-party PDFs and complete transcriptions are outside this edition. No project-wide reuse license has been selected.

To develop a new reader question, use the [authoring prompt](prompts/book.md), [project rules](AGENTS.md) and [reader questions](sources/user-notes/README.md). Keep exercises near their concepts and complete solutions together after the references.
