# Reinforcement Learning · Notes, Derivations, and Exercises

**[One reward, two decisions · Part I tutorial (PDF)](book/one-reward.pdf)** · **[Reading edition (PDF)](rl-notes.pdf)** · **[Chapter PDFs](book/README.md)** · **[Reading edition solutions (PDF)](paper_latex_and_notes/rl_notes/solutions/solutions.pdf)**

Brando Miranda · Part I tutorial · 12-30-2026 · 68 pages · Chapters 0–8 · 51 solved exercises

**TLDR** One proof checker pays once. Both choosing the right lemma and applying it correctly can change the probability of that payment. The two derivatives explain why the policy gradient can have two terms for one reward.

[Step 4.5 on Sutton and Barto p. 325](paper_latex_and_notes/rl_notes/chapters/07-recurrence.pdf) · [What changes in Anarres?](book/anarres.pdf) · [Questions and photos](experiments/01_rl_notes_book_start_18Dec2026/expt_v1/prompts/README.md)

**[Why isn’t the pass rate 269 out of 378?](book/verifier-denominators.pdf)** In this four-page Chapter 8 companion, trace six missing Lean grades and work two problems about denominators. [All 12 source comparisons](experiments/08_anarres_verifier_denominators_start_30Dec2026/results.md)

**[Start with the reading guide](book/one-reward.pdf#page=2)** and follow the same proof from the first action to the reported pass rate in one offline volume. In [Exercise T1](book/one-reward.pdf#page=48), the log omits every early failure ($c=0$). When both decision probabilities equal $t=1/2$ and change together, the two pass rates have the same slope. [The solution](book/one-reward.pdf#page=68) shows why improving selection alone changes just one rate.

**[Why the inverse Fisher?](experiments/12_fisher_trust_region_start_02Jan2027/fisher-step_01-02-2027.pdf)** Work through a natural policy gradient step and a two-state case where the return falls even inside the trust region. [Four exercises, solutions and checks](experiments/12_fisher_trust_region_start_02Jan2027/README.md)

**[What does advantage measure?](experiments/13_grpo_reinforce_start_02Jan2027/advantage_01-02-2027.pdf)** Compare REINFORCE with group-relative rewards and see when standardization reverses the expected update. [Four exercises and checks](experiments/13_grpo_reinforce_start_02Jan2027/README.md)

## Author’s edition · Chapter 0

**[Notation · 14-page PDF with ten worked exercises](book/rl-notes-author-edition.pdf)** · [Handwritten pages and transcriptions](experiments/04_handwritten_author_textbook_start_21Dec2026/README.md) · [Source map](experiments/04_handwritten_author_textbook_start_21Dec2026/source_map.md)

Which state did I actually see, and which action am I summing over? Reconstruct the trajectory from memory on page 8, then check the complete answers on pages 9–14. This edition starts with Brando’s handwriting and has its own page numbers.

## Start with a question

Each chapter PDF ends with its references and worked solutions. The table uses the separate [46-page reading edition](rl-notes.pdf), counting from its cover.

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

[Notation](rl-notes.pdf#page=4) · [Step 4.5 walkthrough](paper_latex_and_notes/notes/unrolling.md) · [Language model example](paper_latex_and_notes/notes/language-environment.md) · [Exercise map](paper_latex_and_notes/sources/coverage.md) · [Chronological technical report (PDF)](paper_latex_and_notes/mega_tech_report/mega_tech_report.pdf) · [Honest monograph readiness (12-30-2026)](experiments/09_one_reward_tutorial_start_30Dec2026/HONEST_MONOGRAPH_READINESS_12-30-2026.md)

## Ranked Chapter, Exercise, and Experiment Impact Guide (12-30-2026)

As of 12-30-2026 the reading edition has 38 exercises, the author’s edition has 10 and the standalone companion has 2. The tutorial includes these 50 exercises and adds T1. Chapter page numbers below use the original editions. The rankings reflect editorial judgment about usefulness for teaching and research. They do not measure learning outcomes.

### Part A · Ranked Chapters and Exercises (Ranks 1–9)

| Rank | Impact | Chapter & PDF | Worked Exercises | Placement Recommendation | 1–2 Sentence Pedagogical & Research Rationale |
| ---: | ---: | --- | --- | --- | --- |
| 1 | `10.0/10` | [Ch. 8 · Where is the LLM environment?](paper_latex_and_notes/rl_notes/chapters/08-language.pdf) & [Anarres case study](book/anarres.pdf) | `8.1–8.7` (`token-kernel`, `response-clock`, `tool-reply`, `hidden-test`, `environment-mixture`, `anarres-reset`, `mixed-signal`) | Core Large Language Model (`LLM`) bridge & flagship case study (pp. 25–34, 45–46; port next to Author’s Edition) | Maps classical transition kernels $p_E(r_{t+1},s_{t+1}\mid a_t,s_t)$ onto token-append loops, whole-response contextual bandits, and stateful tool/checker replies, and defines when *"environments are data"* holds ($d_c(z)=p_{E_c}(0,s_0)$ under fixed conditional reward/observation laws) versus breaks. Pairs an exact binary teaching example ($J_{E_c,\theta}=1/2$ yet mixed-pair rate $1/2$ vs. $9/50$ and centered update $1/8$ vs. $9/200$) with the empirical `1.7B`–`14B` released Anarres probe tables. |
| 2 | `9.6/10` | [Author’s Edition Ch. 0 · Notation](book/rl-notes-author-edition.pdf) | `0.1–0.10` (`slice`, `two-means`, `arguments`, `both-values`, `one-update`, `coupling`, `indices`, `replacement`, `greedy`, `recall`) | Primary active-recall entry chapter (standalone 14-page PDF; opens the combined tutorial after its guide) | Built directly from Brando Miranda’s handwritten Notability pages and notebook photos to separate observed state $\tilde s_t$ from bound action index $a_t$ and unnormalized column mass ($3/8$) from conditional expectation ($1$). Tests joint-outcome simulator coupling ($1/4$ vs. $3/16$) and mean-reward substitution in `L5`/`L6` ($\gamma=1\to 7/8$, $\gamma=1/2\to 11/16$) with a 4-step blank-page recall drill. |
| 3 | `9.4/10` | [Ch. 7 · What exactly is being unrolled?](paper_latex_and_notes/rl_notes/chapters/07-recurrence.pdf) | `7.1–7.2` (`step-45`, `whose-law`) | Signature derivation walkthrough in Part I (pp. 21–24, 44; keep side-by-side with Ch. 5) | Supplies the missing intermediate substitution (**step 4.5**, *"unrolling the recurrence for $\nabla v_\pi$"*) on printed page 325 of Sutton and Barto (2018) and proves via the two-decision single-payment model ($J=\gamma pu$) why immediate-reward weights drop the selector term $\gamma u\nabla_\theta p$ (losing half the gradient in the symmetric $p=u=\theta$ case). Makes environment dependence explicit in $\Pr_{E,\theta}(S_k=s,k<T\mid S_0=s_0)=[K_{E,\theta}^k]_{s_0s}$. |
| 4 | `9.1/10` | [Ch. 5 · Policy gradients from trajectories](paper_latex_and_notes/rl_notes/chapters/05-trajectories.pdf) | `5.1–5.12` (`boundary`, `score`, `triangle`, `direct`, `mean-score`, `normalization`, `start`, `counts`, `clock`, `variance`, `tail`, `sampler`) | Primary self-contained policy-gradient proof in Part I (pp. 13–18, 40–42) | Derives `L5`, `L6`, reward-to-go causality, conditional action-value weighting, and `T7` directly from finite path probabilities $P_{E,\theta}(\tau)$ without Bellman recursion. Resolves the visit-mass ($\eta_{E,\theta}$) versus normalized-occupancy ($\mu_{E,\theta}=\eta_{E,\theta}/Z_{E,\theta}$) scale factor omitted in Hamid’s *Deep Reinforcement Learning* handouts and proves an exact case where dropping past rewards raises variance ($0\to 1/4$). |
| 5 | `8.5/10` | [Ch. 6 · Critics and policy changes](paper_latex_and_notes/rl_notes/chapters/06-critics.pdf) | `6.1–6.2` (`critic`, `ratio`) | Part I bridge from exact policy gradients to actor-critic and trust-region surrogates (pp. 19–20, 43; direct precursor to author-led `PPO`/`GRPO`) | Separates unbiased state-baseline subtraction ($-e(s)$ cancels against zero-mean policy scores) from biased one-step critic bootstrapping ($\gamma\sum_x P(x\mid s,a)e(x)$). Shows why reweighting only downstream actions fails when policy shifts alter earlier state visitation ($1/4$ vs. $3/4$) and motivates local surrogate objectives $L(\theta)$. |
| 6 | `8.2/10` | [Ch. 1 · What is random in one step?](paper_latex_and_notes/rl_notes/chapters/01-laws.pdf) | `1.1–1.3` (`joint`, `test-function`, `extra-weight`) | Opening foundation chapter of Reading Edition Part I (pp. 5–6, 36; align with Ch. 0 table section on merge) | Defines expectations as deterministic sums against the joint transition kernel $p_E(r,x\mid a,s)$ before any Monte Carlo sampling. Demonstrates how independent marginal draws fabricate impossible reward-state pairs ($3/16$ false-positive payoff) and quantifies double-weighting errors when marginalizing ($z^2+(1-z)^2$, worst error $1/2$ at $z=1/2$). |
| 7 | `8.0/10` | [Ch. 2 · From a return to a value](paper_latex_and_notes/rl_notes/chapters/02-values.pdf) | `2.1–2.4` (`bellman`, `separate`, `dependence`, `first-action`) | Part I value-equation foundation chapter (pp. 7–8, 37) | Derives the Bellman expectation equation from $G_t=R_{t+1}+\gamma G_{t+1}$ using the Markov property and tower rule, including unseen forced actions with $\pi_\theta(a\mid s)=0$. Clarifies why replacing $R_{t+1}$ by $R_E(s,a)$ preserves linear value expectations while changing nonlinear statistics and why bounded rewards with $\mathbb{E}_{E,\theta}[T]<\infty$ suffice for integrability at $\gamma=1$. |
| 8 | `7.6/10` | [Ch. 4 · Learning from transitions](paper_latex_and_notes/rl_notes/chapters/04-learning.pdf) | `4.1–4.3` (`targets`, `features`, `improve`) | Part I sample-based value and control chapter (pp. 11–12, 39; keep concise for LLM-focused readers) | Contrasts Monte Carlo, temporal-difference (`TD`), State–Action–Reward–State–Action (`SARSA`), Expected SARSA, and Q-learning targets on one observed transition. Derives linear feature interference via $\phi(z)^\top\phi(s)$, explains why TD is a semi-gradient rather than full sample-residual descent, and exhibits a horizon-2 task where one greedy step remains suboptimal. |
| 9 | `7.4/10` | [Ch. 3 · Evaluation and improvement](paper_latex_and_notes/rl_notes/chapters/03-planning.pdf) | `3.1–3.5` (`linear`, `mc`, `truncation`, `horizon`, `index`) | Part I exact planning & rollout error-bound chapter (pp. 9–10, 38) | Proves $\gamma$-contraction of $\mathcal{T}_\pi$ and $\mathcal{T}_*$ in $\|\cdot\|_\infty$ and checks a $2\times 2$ linear evaluation system with residual bound $\|w-v_\pi\|_\infty\le\epsilon/(1-\gamma)$. Splits finite-horizon rollout error into $O(1/\sqrt{m})$ sampling noise plus $M\gamma^H/(1-\gamma)$ truncation bias that additional episodes never remove. |

### Part B · Ranked experiments

Rank reflects teaching value for this tutorial. The links identify the experiment folders and evidence commits. Confidence intervals (CI) and p-values are inapplicable to exact calculations and artifact checks. The one quoted interval describes the task mean in the original release.

| Rank | Experiment Folder & Commit | Reviewer Objection Tested | Measured Result (n, CI/p) | Section/Appendix Placement |
| ---: | --- | --- | --- | --- |
| 1 | [09 · One reward, two decisions](experiments/09_one_reward_tutorial_start_30Dec2026/) · [`ccb2bcd`](https://github.com/brando90/rl-notes/commit/ccb2bcd2dd998f0f6fbc7bcf7bf9a833f55fad0b) | Can matching slopes hide a missing contribution? | 27/27 exact cases agree with the formulas. At $c=0$, $p=u=1/2$ the tied slopes equal 1 while selection derivatives are ½ and 0. | [Tutorial](book/one-reward.pdf), pp. 1–2, 48, 68 |
| 2 | [01 · Reading edition](experiments/01_rl_notes_book_start_18Dec2026/) · [`2da6db3`](https://github.com/brando90/rl-notes/commit/2da6db36e87683ebfb182007455557f2881dcf39) | Do the two proofs give the same gradient? | Six paths give (0.2156953860, 0.2319364241) by both proofs and finite differences to numerical tolerance. | Chapters 5 and 7, Exercise 7.1 |
| 3 | [08 · Verifier denominators](experiments/08_anarres_verifier_denominators_start_30Dec2026/) · [`eb5d108`](https://github.com/brando90/rl-notes/commit/eb5d108fa3258049bfd3b11f835e0b24abf79310) | Does pooling give every task the same weight? | 12/12 groups reconciled. One 48-task group gives 269/378 = 71.16% pooled vs. 70.80% by task (released 95% task bootstrap interval 59.30%–81.96%). | After Chapter 8, D1–D2 |
| 4 | [03 · Mixed groups](experiments/03_anarres_mixed_signal_start_20Dec2026/) · [`fb2b34e`](https://github.com/brando90/rl-notes/commit/fb2b34ee5943c7821465ba421221e3bb339dc8c9) | Does equal expected reward fix the chance of a mixed pair? | Two exact reset laws both give ½ mean reward. Mixed-pair probabilities are ½ and 9/50. | Chapter 8, Exercise 8.7 |
| 5 | [04 · Notation](experiments/04_handwritten_author_textbook_start_21Dec2026/) · [`60b2678`](https://github.com/brando90/rl-notes/commit/60b2678b29c27fb3f9f9ba903c1898e57c55b3fe) | Can a reader track the reward index from the handwritten example to its solution? | 10/10 exercises have answers and 20/20 links resolve. Reader comprehension is unmeasured. | Chapter 0 |
| 6 | [02 · Task distribution](experiments/02_anarres_reset_start_20Dec2026/) · [`2da6db3`](https://github.com/brando90/rl-notes/commit/2da6db36e87683ebfb182007455557f2881dcf39) | Did the declared grader change with the problem file? | 32 configurations in 8/8 matched blocks keep the same grader. Runtime overrides were outside scope. | Chapter 8, Exercise 8.6 |
| 7 | [06 · Fixed start](experiments/06_author_note_start_29Dec2026/) · [`a1741cb`](https://github.com/brando90/rl-notes/commit/a1741cb0840934c02ca89917be5f8d3bf7b3b943) | Can a fixed initial state replace the later state average? | 6/6 exact checks agree after scaling. At the worked point the start term is ½ and the gradient is 1. Original export pending. | Reading note beside Exercise 7.1 |
| 8 | [05 · Publication checks](experiments/05_monograph_hardening_llm_bridge_and_readiness_start_28Dec2026/) · [`85c39cc`](https://github.com/brando90/rl-notes/commit/85c39cc8dc7c5c9ea9b5a59298e7fe95a9070726) | Can a stale report or broken page reference pass unnoticed? | 28/28 tests passed at that revision, including a stale-report control. | Build appendix and source checks |
| 9 | [07 · Handwritten sources](experiments/07_handwritten_notes_model_rule_start_29Dec2026/) · [`3ccd00f`](https://github.com/brando90/rl-notes/commit/3ccd00f0b58ab22766d0af4db63b70422cbc4eb0) | Can a preview stand in for the original? | Two requests recorded. The intake rule requires the original export. No empirical sample. | Contributor guide |

**[Readiness as of 12-30-2026](experiments/09_one_reward_tutorial_start_30Dec2026/HONEST_MONOGRAPH_READINESS_12-30-2026.md)** · **8/10 for a Part I tutorial preprint** on arXiv or in the Stanford Digital Repository. Ready for guided use. The score is editorial. Chapter 8 retains its draft label, and deposit rights await the author's decision. **International Conference on Machine Learning (ICML) 2027 research submission — NO. Award — NO.** The examples teach established methods. Independent learning outcomes remain unmeasured.

**#1 blocker experiment for the next wave** · Can new readers apply the argument to a different recording rule? The proposed test requires at least 4/5 first-time readers to derive the new denominator and justify the effect of selection without hints. No reader study has run.

The [recording-rule transfer experiment](experiments/10_recording_rule_transfer_start_31Dec2026/PROTOCOL.md) tests whether readers can apply the tutorial’s denominator and credit-assignment reasoning to a different verifier log, a skill they need to interpret Anarres results.

The [joint policy-change experiment](experiments/11_joint_policy_recording_start_01Jan2027/PROTOCOL.md) uses exact synthetic trajectories to show Anarres researchers when passes per start and passes per recorded grade can move in opposite directions as two policy decisions change.

## Work on the book

- [Author-led edition from Brando's handwriting](experiments/04_handwritten_author_textbook_start_21Dec2026/README.md) · [Current writing prompt](experiments/04_handwritten_author_textbook_start_21Dec2026/expt_v3/cc.md) · [Full note](experiments/04_handwritten_author_textbook_start_21Dec2026/assets/2026-12-21_notability_rl_notation.pdf)
- [Manuscript and sources](paper_latex_and_notes/README.md) · [Main LaTeX file](paper_latex_and_notes/rl_notes/00_main.tex) · [PDF beside it](paper_latex_and_notes/rl_notes/00_main.pdf)
- [Experiment index](experiments/README.md) · [Book prompt](experiments/01_rl_notes_book_start_18Dec2026/expt_v1/cc.md) · [Prompt archive](experiments/01_rl_notes_book_start_18Dec2026/expt_v1/prompts/README.md) · [Anarres audit](experiments/02_anarres_reset_start_20Dec2026/results.md) · [Mixed-signal audit](experiments/03_anarres_mixed_signal_start_20Dec2026/results.md)
- [Agent instructions](AGENTS.md) · [Folder map](LAYOUT.md) · [Archive procedure](experiments/archive/README.md)
- [ ] **PPO and GRPO** remain author-led. Brando will set the scope and sequence with handwritten notes and prompts.

## Reproduce the PDF and checks

Run `make check-tutorial` to verify the [combined PDF](book/one-reward.pdf) and the [27 exact cases](experiments/09_one_reward_tutorial_start_30Dec2026/results.md). After editing the sources, rebuild the affected edition first, then run `make tutorial` before the full check.

Run `make check-companion` to check the [standalone verifier example](book/verifier-denominators.pdf) and its saved counts. Use `make companion` after editing its LaTeX. [Replay the source comparison](experiments/08_anarres_verifier_denominators_start_30Dec2026/README.md#reproduce-from-the-repository-root) against the pinned Anarres checkout.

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
