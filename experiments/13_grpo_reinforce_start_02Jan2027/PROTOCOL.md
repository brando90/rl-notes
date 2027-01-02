# Does group-relative advantage estimate the reward gradient?

**Scope.** Answer Brando’s [recalled question](expt_v1/prompts/00_request.md). Compare sampled score weights before adding the token surrogate. Use [the notation guide](../../paper_latex_and_notes/rl_notes/notation.tex) and [Chapter 8’s finite example](../../paper_latex_and_notes/rl_notes/chapters/08-language.tex). The full revision of the [handwritten note](../06_author_note_start_29Dec2026/source_manifest.json) is pending.

1. Under the fixed environment and differentiable path law, condition first on the pre-action history and then on the state and action. Test the missing cross-term on an enumerated two-decision process.
2. For independent answers and grades conditional on one prompt, compare raw return, a detached pre-action baseline, leave-one-out, centering and standardization. Sum token scores per answer and average answers. Keep tied groups. Require exact probability mass, means and the centering identity for all binary groups of sizes 2–6 at each $p=k/12$ for $1\le k\le11$.
3. Try to falsify variance reduction and gradient alignment with a Bernoulli action and a stochastic grader. Repeat under translation, positive rescaling, two SD conventions and an additive constant. Separate fixed-batch differentiation from changing the distribution of samples.
4. Check symmetric finite differences in the logit away from clipping kinks. Inspect the PDF and exercise links in both directions. Run the project suite in an isolated copy. Review the same public commit with the [fixed question](expt_v1/prompts/01_review.md). Keep missing providers explicit.

## Source map

| Material | Source and use |
| --- | --- |
| PDF pp. 1–2, G1 | [Williams, 1992](https://link.springer.com/article/10.1007/BF00992696) on score updates and [Greensmith et al., 2004](https://www.jmlr.org/papers/v5/greensmith04a.html) on baselines. The local minimum-trace calculation here concerns one decision. |
| PDF pp. 3–4, G2–G3 | [Ahmadian et al., §2.3](https://arxiv.org/pdf/2402.14740#page=6) for RLOO and [Shao et al., §4.1.2](https://arxiv.org/pdf/2402.03300#page=14) for outcome supervision. The pair examples and their tie convention are editorial. |
| PDF p. 5, G4 | [PPO §3](https://arxiv.org/pdf/1707.06347) and [DeepSeekMath §4.1, Eqs. 3–4](https://arxiv.org/pdf/2402.03300#page=13) for the clipped surrogate and reference penalty. |
| Implementation | TRL v0.16.1 [group weights](https://github.com/huggingface/trl/blob/2bc182c4fb8180a3cb815c61ca6c528a86559d14/trl/trainer/grpo_trainer.py#L824-L832) and [loss](https://github.com/huggingface/trl/blob/2bc182c4fb8180a3cb815c61ca6c528a86559d14/trl/trainer/grpo_trainer.py#L916-L932). [PyTorch SD](https://docs.pytorch.org/docs/stable/generated/torch.std.html) defaults to correction 1. These choices are version-specific. |
