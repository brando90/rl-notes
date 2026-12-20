# Working on Reinforcement Learning Notes

**[Doc link](https://github.com/brando90/rl-notes/blob/main/AGENTS.md)**

**TLDR** Answer the reader’s mathematical question first. Preserve the intermediate step in the book, give it an exercise when useful, and put the complete solution at the end.

## Default notation

Use Brando’s unified **BMG–SB–H** notation by default for every RL explanation, derivation, exercise, and solution. Start from the joint trajectory law $P_{E,\theta}(\tau)$. Keep the environment $E$ and policy parameter $\theta$ visible in derived probabilities and values. Pair $A_t$ in $S_t$ with $(R_{t+1},S_{t+1})$. When a source suppresses a dependency, translate its symbols into this notation before explaining the step. Define any shorthand before using it. Apply this without waiting for a reminder.

BMG-RL is an earlier local name. Use the [notation guide](book/notation.tex) as the dictionary. The names describe the project’s convention.

- In discrete models $p_{E,\theta}(\tau)$ is the path mass. Use the joint outcome kernel $p_E(r_{t+1},s_{t+1}\mid a_t,s_t)$ and policy $\pi_\theta(a_t\mid s_t)$. Keep the sampled reward distinct from its conditional mean $R_E(s_t,a_t)$.
- Write $V_{E,\theta},Q_{E,\theta}$. When reading Sutton and Barto, state the correspondence $v_\pi=V_{E,\theta}$ and $q_\pi=Q_{E,\theta}$. Use uppercase random variables, lowercase realizations, calligraphic spaces, and natural logarithms.
- Translate the step-6 probability to $\Pr_{E,\theta}(S_k=s,k<T\mid S_0=s_0)=[K_{E,\theta}^k]_{s_0s}$. Keep the start law explicit whenever it is averaged. Holding $E$ fixed in a derivative leaves its role in the probability intact.
- Distinguish expected visits $\eta_{E,\theta}$, total mass $Z_{E,\theta}$ and the normalized distribution $\mu_{E,\theta}$. Use the exact normalization for the chosen objective.

## Author-led topics

Brando will lead **PPO and GRPO** through his handwritten notes, questions and prompts. Keep both on the roadmap. Let him choose the scope and sequence. Answer the specific question he brings and wait for his direction before drafting book material, exercises or code for these topics. Work on the other chapters can continue independently.

## Writing and verification

1. Read the relevant chapter and the [public writing prompt](prompts/book.md). When discussing a particular line, identify the expression being replaced, state why the replacement holds, and show which factors remain fixed. Keep the direct trajectory proof independent of the recursive proof.
2. Incorporate new reader questions as original explanations. Track sources in [coverage](sources/coverage.md) and distinguish source versions, pedagogical omissions and mathematical errors. Keep raw references and personal material outside this public repo.
3. Pair each exercise with a complete answer using the same semantic key. Keep the statement by its chapter and the answer in the last part. Verify rendered links in both directions. Treat a numerical check as evidence alongside a proof.
4. Run `make check` and inspect changed PDF pages. Commit the updated reading PDF with the sources. Use [shared agent guidance](https://github.com/brando90/agents-config/blob/main/INDEX_RULES.md) for Brando’s workflow when available.
5. Keep independent writing and verification parallel when requested, with distinct file ownership.

## Git and experiments

Land verified work on `main`. Fetch `origin/main` first and preserve concurrent work. Prefer experiments over branches: put each new research experiment in a numbered folder under `experiments/` on `main`. Routine book examples belong under `examples`. Never force-push. Create no leftover branch or pull request unless Brando asks or the harness can only push a session branch; then land the work on `main`.
