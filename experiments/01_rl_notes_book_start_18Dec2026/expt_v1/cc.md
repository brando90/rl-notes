# Writing the next edition of the RL notes

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/01_rl_notes_book_start_18Dec2026/expt_v1/cc.md)**

**TLDR** Continue Brando Miranda’s original LaTeX book. Turn the exact point where a reader got stuck into an explanation, a testable exercise and a complete end solution.

## Start here

Read [the shared instructions](../../../AGENTS.md) first. Use their BMG–SB–H convention and the [notation guide](../../../paper_latex_and_notes/rl_notes/notation.tex). Start from the existing public repository and preserve the work on main. Open the relevant source chapter and answer the reader’s question in plain language before expanding the algebra. For parallel work assign independent files to contributors, integrate their changes and check the finished PDF.

Write for readers who know probability and calculus and are learning RL. Show the expression before and after each difficult transformation. Track free and bound variables, the distribution behind every expectation, stopping, parameter dependence, regularity assumptions and terminal conditions. Keep samples, conditional means and estimators distinct.

## Two routes to the policy gradient theorem

1. Retain [the direct proof](../../../paper_latex_and_notes/rl_notes/chapters/05-trajectories.tex) without an intermediate Bellman recursion. Derive the product law with the two dummy boundaries and use the gradient of its natural log. Define the pre-action and post-action histories. Show that already observed rewards cancel in expectation, give the reward-by-score table, and derive the outer time discount. Condition on the live state and action to obtain the action value. Regroup time into expected visits, including time zero, before normalizing with the exact total mass.
2. Keep the [recursive proof](../../../paper_latex_and_notes/rl_notes/chapters/07-recurrence.tex) independently readable. On the boxed proof in Sutton and Barto §13.2, printed page 325, the reader already understands the product rule. Explain the jump from our line 4 to line 5. Label it **unrolling the recurrence for $\nabla v_\pi$**. The line numbers are local reading aids. The suggested wording is a teaching clarification.
3. Preserve the explicit step 4.5. Rename the bound variables first, set the free state to the successor, and show the entire new right side. Color only the replaced derivative and its replacement. The outer action and transition weights stay fixed. Repeated unrolling is successive substitution. Prove the finite expansion and retain its remainder until a convergence argument removes it.
4. Translate the step-6 probability to the marginal of the joint path law. Explain why a fixed environment still affects that probability. Show the one-step action mixture and derive the matrix power for longer paths. Contrast presence at time $k$ with a first hit. Note the unit contribution at the fixed start at time zero.
5. Reconcile the two proofs term by term. An immediate reward appears when the value recurrence is expanded. Its gradient recurrence introduces the contribution from changing an action probability weighted by the full action value. Show why a single reward can respond to several decisions, using [the one-payment exercise](../../../paper_latex_and_notes/rl_notes/solutions/recurrence.tex). Explain which effect disappears with an immediate-reward-only weight.

## From Sutton and Barto to language models

Maintain the [Chapter 8 working draft](../../../paper_latex_and_notes/rl_notes/chapters/08-language.tex) and [worked example](../../../paper_latex_and_notes/notes/language-environment.md). Start with the reader's question, “When the model writes text, what exactly is the environment kernel $p_E$?” Keep one problem fixed. Compare one token, one complete response and one interaction with a tool as three choices of action. For each, specify the initial law, state, observation, policy, joint reward and successor kernel, and stopping rule. Write the probability of a concrete path under $P_{E,\theta}$ and identify who sampled each random variable.

Show where a verifier, a tool response and a hidden test enter. Derive when token probabilities equal the probability of a complete response. Explain why an environment with deterministic text updates still matters. Carry the example into a gradient calculation, with a matching exercise and end solution. Keep the separate author-led topics on the roadmap.

## Develop the foundation and extend it

- Leave PPO and GRPO on the [author-led roadmap](../../../AGENTS.md#author-led-topics). Brando will set the direction through his handwritten notes and prompts.
- Start with finite laws. Use dependent reward and successor examples, an expectation that weights mass twice, a forced first action, a linear system, and independent rollouts. Derive Bellman from the return and say which assumptions justify time homogeneity and conditioning.
- Explain horizon effects, sampling versus truncation, finite-horizon time augmentation, and the conditions for interchanging limits and differentiation. For continuing tasks start with finite prefixes and a discounted tail bound.
- Preserve the mean-reward proof with the original joint law. Check the exact counterexample where dropping past terms increases variance. Give both empirical and expected visit counts and explain why uniformly choosing an episode then a time can misrepresent occupancy.
- Extend the planning, control, function approximation, actor-critic and offline material through concrete questions. Check primary sources before adding source attributions or stronger claims. A small example supports a proof and cannot establish a general theorem by itself.

## Preserve the experiment record

Read the [prompt history](prompts/README.md) and [protocol](../PROTOCOL.md). Save each new prompt with its matching experiment. Put supplied images and same-name transcriptions in its assets folder and link them from the request. Keep historical prompts immutable. Update [the experiment index](../../README.md) and the result record. Use the [archive protocol](../../archive/README.md) when the work closes.

Before interpreting an environment switch, identify the reset law, the true state, what the agent observes and the fixed-state transition law. Use the [Anarres comparison](../../02_anarres_reset_start_20Dec2026/README.md) to justify each claim from a particular configuration and code version. Exercise 8.6 asks for an intervention that changes each factor separately.

## Exercises and review

Keep each exercise beside the relevant argument and supply a stable semantic key, objective and difficulty. The matching answer belongs in the final **Solutions to All Exercises** part, after references. Derive each answer and name the intended misconception. Keep links working in both directions. Exercise 7.1 reconstructs the missing line and tests the two-choice payment. Exercise 7.2 differentiates a state marginal with unequal and identical transition laws.

Update the [coverage map](../../../paper_latex_and_notes/sources/coverage.md), [version-specific observations](../../../paper_latex_and_notes/sources/errata.md) and [bibliography](../../../paper_latex_and_notes/rl_notes/references.bib). Use the 66-page *Deep Reinforcement Learning* numbering L5, L6 and T7. The 72-page revision numbers these L6, L7 and T8. The separate 38-page *Reinforcement Learning* handout has Theorem 2.1. Use original examples, figures and writing. Follow [source permissions](../../../paper_latex_and_notes/sources/permissions.md) for any separate reference edition.

Run **make check** and **make examples**. Inspect rendered pages with dense math and all new exercises. Verify first derivatives against exact enumeration on the acyclic model, with a finite difference as a separate check. Rebuild and commit the reading PDF. Review the staged file list for personal data and downloaded sources. On publication, confirm the main commit and the PDF before reporting the result.

**TLDR** Commit the full PDF and every chapter with the LaTeX sources. Check the [reading index](../../../book/README.md), end solutions and linked experiment records on GitHub.
