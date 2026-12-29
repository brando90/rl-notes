# Protocol · Experiment 05 · Monograph Hardening, LLM Bridge, and Readiness Audit (12-28-2026)

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/05_monograph_hardening_llm_bridge_and_readiness_start_28Dec2026/PROTOCOL.md>

**TLDR:** Harden mathematical notation, cross-solution self-containment, the classical-to-Large-Language-Model (`LLM`) environment bridge, and offline deterministic checks across both editions of `rl-notes`, then audit true publication readiness without encroaching on author-led Proximal Policy Optimization (`PPO`) or Group Relative Policy Optimization (`GRPO`) chapters.

Date: 12-28-2026.

## Questions and Scope

1. **Notation and self-containment (`BMG–SB–H` invariant):** Can every residual bare expectation or shorthand probability identified during the commit `60b2678` Light Quality Assurance (`QA`) pass be brought into strict `BMG–SB–H` compliance (`\Pr_{E_c,\theta}(\text{mixed})`, `\E_{E,\theta}[c(S_0)]`, explicit $C=\{S_t=s,A_t=a\}$ in Solution 0.2, non-redundant $J_{E_1,\theta}=1/2$ and explicit binary pass/fail logit parameterization in Chapter 8.9 and Solution 8.7) while preserving exact page geometry (`46` pages Reading Edition, `6` pages Anarres excerpt, `14` pages Author's Edition) and `0` LaTeX warnings?
2. **Classical-RL-to-LLM bridge (*"environments are data"* and Anarres diagnostics):** Under what exact condition on $P_{E_c,\theta}(\tau)$ does dataset curation equal environment selection in verifiable LLM Reinforcement Learning (`RL`), where does that slogan fail, and what concrete experimental diagnostics follow from the released 4-scale (`1.7B`, `4B`, `8B`, `14B`) Anarres OpenR1-Math tables?
3. **Deterministic test coverage:** Can Author's Edition Chapter 0's exact rational calculations (`check_values`, `check_scores`), POSIX manifest generation (`as_posix()`), PDF `/A` link guards, `.pdf` asset sidecar checks, and Exercise 8.6's reset-versus-grader factorization all be enforced automatically in `make test` without requiring untracked LaTeX build logs?
4. **Triage and honest readiness:** How do all `9` chapters (`Ch. 0` + `Chs. 1–8`), `48` worked exercises, and `5` numbered experiments rank by pedagogical and scientific leverage, and what is the honest readiness of `rl-notes` across its true target venues?

## Binding Guardrails

- **Author-led boundary (`AGENTS.md`):** Do **not** draft book chapters, exercises, or code for `PPO` or `GRPO`; preserve them strictly on the author-led roadmap awaiting Brando Miranda's handwritten notes.
- **Public repository hygiene (`AGENTS.md`):** Exclude private links, credentials, correspondence, and full third-party reference PDFs from all public Git commits.
- **Deterministic gates:** `make check`, `make check-readers`, `make check-author-readers`, `python3 paper_latex_and_notes/support/check_notation.py --check-math`, `make examples`, `build_mega_report.py --check`, and `git diff --check` must all exit `0` with `0` LaTeX warnings, `0` overfull boxes, and `0` broken links.
