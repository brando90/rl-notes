# Runnable Prompt · Experiment 05 · Monograph Hardening, LLM Bridge, and Readiness Audit

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/05_monograph_hardening_llm_bridge_and_readiness_start_28Dec2026/expt_v1/cc.md>

**TLDR:** Harden residual `BMG–SB–H` notation and `check_notation.py` checks across both `rl-notes` PDF editions, formalize the *"environments are data"* validity boundary and Anarres diagnostics in Chapter 8, build the chronological technical report and ranked `README.md` guide, and run independent Quality Assurance (`QA`).

As of 12-28-2026.

## Instructions

1. Read [AGENTS.md](../../../AGENTS.md), [CLAUDE.md](../../../CLAUDE.md), [08-language.tex](../../../paper_latex_and_notes/rl_notes/chapters/08-language.tex), [language.tex](../../../paper_latex_and_notes/rl_notes/solutions/language.tex), [00-notation.tex](../../../paper_latex_and_notes/author_edition/chapters/00-notation.tex), [solutions/00-notation.tex](../../../paper_latex_and_notes/author_edition/solutions/00-notation.tex), and [check_notation.py](../../../paper_latex_and_notes/support/check_notation.py). Keep `PPO` and `GRPO` strictly untouched on the author-led roadmap.
2. Close the residual `BMG–SB–H` and self-containment items:
   - Replace `\Pr_{d_c}(\text{mixed})` with `\Pr_{E_c,\theta}(\text{mixed})` and state the binary pass/fail logit-shift draw explicitly in Chapter 8.9 and Solution 8.7.
   - Remove the unindexed `$J_{E,\theta}=1/2$` / redundant `$J_{E_1,\theta}=1/2$` sentence in Solution 8.7.
   - Write `\E_{E,\theta}[c(S_0)]` in Author's Edition Chapter 0 and restate `$C=\{S_t=s,A_t=a\}$` at the start of Solution 0.2.
3. Strengthen the classical-RL-to-LLM bridge on the final page of Chapter 8 (and in [language-environment.md](../../../paper_latex_and_notes/notes/language-environment.md)):
   - State explicitly when *"environments are data"* holds ($d_c(z)=p_{E_c}(0,(x,y^\star,\varnothing))$ with fixed verifier $b(a,y^\star)$) and where it breaks (grader/partial-credit changes, stochastic judges, stateful multi-turn tools, observation filtering).
   - Add the two experimental diagnostics grounded in the released 4-scale Anarres tables (shared evaluation reset law $d_{\mathrm{eval}}$; non-monotonicity of post-RL `pass@1` in pre-RL mixed-group count alone, illustrated by `HL` leading every scale).
4. Harden [check_notation.py](../../../paper_latex_and_notes/support/check_notation.py) (`p.as_posix()`, `.get("/A", {})`, `--check-math`), check `.pdf` asset sidecars in [test_publication.py](../../../tests/test_publication.py), add Exercise 8.6 factorization functions and unit tests in [language_environment.py](../../../src/examples/language_environment.py) and [test_language_environment.py](../../../tests/test_language_environment.py), and add [test_author_notation.py](../../../tests/test_author_notation.py) so `make test` runs `27/27` deterministic offline checks.
5. Rebuild all committed PDFs and `readers.json` manifests via `make check`, inspect every changed PDF page visually, build [mega_tech_report.pdf](../../../paper_latex_and_notes/mega_tech_report/mega_tech_report.pdf) covering Experiments `01`–`05`, add the sorted Ranked Chapter, Exercise & Experiment Impact Guide to root [README.md](../../../README.md), write [HONEST_MONOGRAPH_READINESS_ASSESSMENT_12-28-2026.md](../HONEST_MONOGRAPH_READINESS_ASSESSMENT_12-28-2026.md), run independent QA, reconcile any verified findings, and verify clean `make check` + `make examples` + `git diff --check`.
