# From reader questions to worked solutions

**[Doc link](https://github.com/brando90/rl-notes/blob/main/sources/coverage.md)**

**TLDR** The [reading edition](../rl-notes.pdf) has eight chapters and 36 original problems. Chapter 7 reconstructs the missing line on printed page 325 and identifies the law behind the state probabilities.

## Reading map

Each row links the chapter and its complete solutions. The numbers belong to this book. The problem and answer share a key, for example `ex:step-45` and `sol:step-45`.

| Chapter | Question and source connection | Exercises | Solutions |
| --- | --- | --- | --- |
| [1. One step](../book/chapters/01-laws.tex) | How do we sample a joint outcome and marginalize it exactly once? Sutton and Barto, Ch. 3 | 1.1–1.3 | [Joint probabilities and averaging](../book/solutions/foundations.tex) |
| [2. Returns](../book/chapters/02-values.tex) | Why does conditioning on the successor give a value? When are reward and successor dependent? Sutton and Barto, Ch. 3 | 2.1–2.4 | [Bellman and specified actions](../book/solutions/foundations.tex) |
| [3. Planning](../book/chapters/03-planning.tex) | How can a linear system check a rollout estimate? Which errors survive more sampling? Sutton and Barto, Chs. 4–5 | 3.1–3.5 | [Evaluation, horizons and indexing](../book/solutions/foundations.tex) |
| [4. Learning](../book/chapters/04-learning.tex) | How do control targets differ, and how do shared features spread an update? Sutton and Barto, Chs. 4, 6 and 9 | 4.1–4.3 | [Control and approximation](../book/solutions/foundations.tex) |
| [5. Trajectory scores](../book/chapters/05-trajectories.tex) | Can we prove the theorem from a path law? Hamid, *Deep Reinforcement Learning*, pp. 12–14 (66 pages) or 13–15 (72 pages) | 5.1–5.5 | [Boundary terms through mean rewards](../book/solutions/gradients.tex) |
| [5. Occupancy](../book/chapters/05-trajectories.tex) | Where did the start go? Why does sampling a visit require reweighting? Hamid, *Reinforcement Learning*, pp. 12–16 | 5.6–5.12 | [Normalization, time, variance and sampling](../book/solutions/gradients.tex) |
| [6. Critics](../book/chapters/06-critics.tex) | How can successor error or missing visits bias an update? Sutton and Barto, Ch. 13, and [Schulman et al.](https://proceedings.mlr.press/v37/schulman15.html) | 6.1–6.2 | [Baselines and visitation](../book/solutions/gradients.tex) |
| [7. Recurrence](../book/chapters/07-recurrence.tex) | Why does one payment produce two terms? Sutton and Barto, §13.2, printed p. 325 | 7.1 | [Step 4.5 and the single payment](../book/solutions/recurrence.tex) |
| [7. State probabilities](../book/chapters/07-recurrence.tex) | How do the policy and the fixed environment jointly determine the chance of reaching a live state at time $k$? Sutton and Barto, §13.2, printed p. 325 | 7.2 | [State marginal and its logit derivative](../book/solutions/recurrence.tex) |
| [8. Language models, draft](../book/chapters/08-language.tex) | What is the joint environment law for tokens, whole answers and checker replies? [Readings and walkthrough](../notes/language-environment.md) | 8.1–8.5 | [Conditional probabilities, discount clocks, tools, hidden tests and task mixtures](../book/solutions/language.tex) |

## Review status

All listed exercises have worked answers. Run `make check` to test the PDF links and the [numerical identities](../tests/test_math.py) and [language-model examples](../tests/test_language_environment.py). The [source review](errata.md) separates teaching clarifications from version-specific findings. The open work on [source editions](../source-editions/README.md) concerns exact files and reuse permissions. The chapter map tracks selected topics, with no claim of full coverage of either reference.
