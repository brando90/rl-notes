# From reader questions to worked solutions

**[Doc link](https://github.com/brando90/rl-notes/blob/main/paper_latex_and_notes/sources/coverage.md)**

**TLDR** The [reading edition](../../rl-notes.pdf) has eight chapters and 38 original problems. Chapter 7 reconstructs the missing line on printed page 325 and identifies the law behind the state probabilities.

## Author’s edition · Chapter 0

[Chapter PDF](../../book/rl-notes-author-edition.pdf) · [Statements](../author_edition/chapters/00-notation.tex) · [All ten solutions](../author_edition/solutions/00-notation.tex) · [Source map and corrections](../../experiments/04_handwritten_author_textbook_start_21Dec2026/source_map.md)

| Exercises | Handwritten evidence | Question |
| --- | --- | --- |
| 0.1–0.5 | [Lined notebook](../../experiments/04_handwritten_author_textbook_start_21Dec2026/assets/handwritten_chapter_zero.md) | Which law is averaged, and where does it enter a value or a learning update? |
| 0.6–0.8 | [Cream notebook](../../experiments/04_handwritten_author_textbook_start_21Dec2026/assets/handwritten_trajectory_score.md) | What does the simulator keep, and when can a reward be replaced in a trajectory score? |
| 0.9–0.10 | [Complete Notability note](../../experiments/04_handwritten_author_textbook_start_21Dec2026/assets/2026-12-21_notability_rl_notation.md) | Which variable was observed? Can you redraw the loop and compute the state marginal from memory? |

## Reading map

Each row links the chapter and its complete solutions. The numbers belong to this book. The problem and answer share a key, for example `ex:step-45` and `sol:step-45`.

| Chapter | Question and source connection | Exercises | Solutions |
| --- | --- | --- | --- |
| [1. One step](../rl_notes/chapters/01-laws.tex) | How do we sample a joint outcome and marginalize it exactly once? Sutton and Barto, Ch. 3 | 1.1–1.3 | [Joint probabilities and averaging](../rl_notes/solutions/foundations.tex) |
| [2. Returns](../rl_notes/chapters/02-values.tex) | Why does conditioning on the successor give a value? When are reward and successor dependent? Sutton and Barto, Ch. 3 | 2.1–2.4 | [Bellman and specified actions](../rl_notes/solutions/foundations.tex) |
| [3. Planning](../rl_notes/chapters/03-planning.tex) | How can a linear system check a rollout estimate? Which errors survive more sampling? Sutton and Barto, Chs. 4–5 | 3.1–3.5 | [Evaluation, horizons and indexing](../rl_notes/solutions/foundations.tex) |
| [4. Learning](../rl_notes/chapters/04-learning.tex) | How do control targets differ, and how do shared features spread an update? Sutton and Barto, Chs. 4, 6 and 9 | 4.1–4.3 | [Control and approximation](../rl_notes/solutions/foundations.tex) |
| [5. Trajectory scores](../rl_notes/chapters/05-trajectories.tex) | Can we prove the theorem from a path law? Hamid, *Deep Reinforcement Learning*, pp. 12–14 (66 pages) or 13–15 (72 pages) | 5.1–5.5 | [Boundary terms through mean rewards](../rl_notes/solutions/gradients.tex) |
| [5. Occupancy](../rl_notes/chapters/05-trajectories.tex) | Where did the start go? Why does sampling a visit require reweighting? Hamid, *Reinforcement Learning*, pp. 12–16 | 5.6–5.12 | [Normalization, time, variance and sampling](../rl_notes/solutions/gradients.tex) |
| [6. Critics](../rl_notes/chapters/06-critics.tex) | How can successor error or missing visits bias an update? Sutton and Barto, Ch. 13, and [Schulman et al.](https://proceedings.mlr.press/v37/schulman15.html) | 6.1–6.2 | [Baselines and visitation](../rl_notes/solutions/gradients.tex) |
| [7. Recurrence](../rl_notes/chapters/07-recurrence.tex) | Why does one payment produce two terms? Sutton and Barto, §13.2, printed p. 325 | 7.1 | [Step 4.5 and the single payment](../rl_notes/solutions/recurrence.tex) |
| [7. State probabilities](../rl_notes/chapters/07-recurrence.tex) | How do the policy and the fixed environment jointly determine the chance of reaching a live state at time $k$? Sutton and Barto, §13.2, printed p. 325 | 7.2 | [State marginal and its logit derivative](../rl_notes/solutions/recurrence.tex) |
| [8. Language models, draft](../rl_notes/chapters/08-language.tex) | What is the joint environment law for tokens, whole answers and checker replies? [Readings and walkthrough](../notes/language-environment.md) | 8.1–8.5 | [Conditional probabilities, discount clocks, tools, hidden tests and task mixtures](../rl_notes/solutions/language.tex) |
| [8. Anarres](../../book/anarres.pdf) | Can changing the training tasks change the gradient if the same verifier grades every answer? [Audit](../../experiments/02_anarres_reset_start_20Dec2026/results.md) | 8.6 | [Reset mass and a grading intervention](../rl_notes/solutions/language.tex) |
| [8. Mixed-group signal](../../book/anarres.pdf) | Can two reset laws share $J_{E,\theta}$ and still induce different centered REINFORCE updates? [All-scale audit](../../experiments/03_anarres_mixed_signal_start_20Dec2026/results.md) | 8.7 | [Same grade, different mixed groups](../rl_notes/solutions/language.tex) |

## Chapter 8 companion · 12-30-2026

[Exercises D1 and D2](../../book/verifier-denominators.pdf#page=3) and [solutions](../../book/verifier-denominators.pdf#page=4) share the keys `unit` and `selection` in the [standalone source](../notes/verifier-denominators.tex). The [Anarres audit](../../experiments/08_anarres_verifier_denominators_start_30Dec2026/results.md) links the exact code and records at revision `4a29e757`. The MBPP execution-timeout branch returns zero despite ambiguous docstring wording. The two-action example is original and makes no empirical claim.

## Part I tutorial · 12-30-2026

[Exercise T1](../../book/one-reward.pdf#page=48) and its [solution](../../book/one-reward.pdf#page=68) share the key `credit` in the [editorial pages](../notes/one-reward.tex). They combine the selection and application decisions of Exercise 7.1 with D2's conditioning on a recorded grade. The early failure rule is constructed for T1. The [exact check](../../experiments/09_one_reward_tutorial_start_30Dec2026/expt_v1/verify_numbers.py) compares the two partial derivatives independently. No new handwritten material is attributed to the author.

## Chapter 6 companion · 01-02-2027

[Why the inverse Fisher?](../../experiments/12_fisher_trust_region_start_02Jan2027/fisher-step_01-02-2027.pdf) follows [the page 24 questions](../../experiments/12_fisher_trust_region_start_02Jan2027/assets/2027-01-02_hamid_p24_fisher.md) in Hamid’s 66-page edition. R1 and R2 test units and null directions. R3 and R4 examine new visits and a finite step. The [solutions](../../experiments/12_fisher_trust_region_start_02Jan2027/fisher-step_01-02-2027.pdf#page=6) and [numerical checks](../../experiments/12_fisher_trust_region_start_02Jan2027/expt_v1/verify.py) use an original two-state example.

[REINFORCE and GRPO](../../experiments/13_grpo_reinforce_start_02Jan2027/advantage_01-02-2027.pdf) answers the [recalled question](../../experiments/06_author_note_start_29Dec2026/expt_v3/prompts/00_revision_request.md). The [source map](../../experiments/13_grpo_reinforce_start_02Jan2027/PROTOCOL.md) distinguishes Chapter 8’s centering, RLOO, DeepSeekMath and TRL v0.16.1. The [handwriting comparison](../../experiments/06_author_note_start_29Dec2026/expt_v3/diff.md) remains partial.

## Review status

All listed exercises have worked answers. Run `make check` to test the PDF links and the [numerical identities](../../tests/test_math.py), [language-model examples](../../tests/test_language_environment.py) and [mixed-signal example](../../tests/test_mixed_signal.py). The [source review](errata.md) separates teaching clarifications from version-specific findings. The open work on [source editions](../source-editions/README.md) concerns exact files and reuse permissions. The chapter map tracks selected topics, with no claim of full coverage of either reference.
