# One reward, two decisions · preregistration · 12-30-2026

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/09_one_reward_tutorial_start_30Dec2026/PREREG.md)**

**TLDR** As of 12-30-2026 the three source PDFs and earlier results are known. Freeze this plan before building or checking the new combined tutorial. This is an editorial and mathematical verification, with no new observations or inference.

## Fixed inputs and claims

Use [eb5d108](https://github.com/brando90/rl-notes/commit/eb5d108fa3258049bfd3b11f835e0b24abf79310) for Chapter 0 (14 pages), the reading edition (46) and the verifier companion (4). Preserve those editions. Do not replay the Wave 3 source study. Use its committed counts for existing checks.

1. **Navigation.** A single offline PDF can carry all 64 source pages once, an abstract, an ordered route, an explicit scope for Part I, and a final exercise and answer connecting 7.1 to D2. Require all 50 inherited pairs and the new pair to work in both directions, all inherited internal targets to resolve in their own source after reordering, and all solutions to follow the questions. Verify guide links, source content, and the original manifests. A missing page or wrong target fails the build. Test deliberate breakage too.
2. **Mathematics.** Exact exercise prompt for verification: “A policy selects a useful lemma with probability p and, if reached, applies it successfully with probability u. Every reached attempt is recorded. Early failures are recorded with fixed probability c. With a fixed start and unit discount, compare true success with success conditional on a record. Compute each partial derivative with respect to p and u, then tie p = u = t. Can the slopes agree while the two partial derivatives disagree? What counts would expose this?” The typeset version may expand the steps.
3. **Predictions.** With c = 1 the objectives coincide. With c = 0 the recorded rate loses the selection derivative. At c = 0 and t = 1/2 the tied slopes agree despite different partial derivatives. Treat the example as constructed, with no inference about missing grades in the released data.

## Deterministic test and disclosure

Enumerate all 27 combinations of p and u in {1/4, 1/2, 3/4} and c in {0, 1/2, 1}. Require exact agreement on both rates and both components of both gradients between a closed form and a finite path sum using policy scores, centered for conditioning. Require mass one and the stated control identities. Report failures, with zero tolerance. No stopping on a favorable subset. These checks are a finite proof aid, with no random draws, seeds, human eligibility criteria, empirical prompts, model variants, generation, inference or decoding parameters. No statistical hypotheses, significance tests, confidence intervals or multiplicity corrections apply. One separate editorial review contributes no observations. The readiness score is a judgment.

**ICML 2027 form answer for this tutorial — No.** There is no statistical analysis or hypothesis test based on newly collected human, model-generated, synthetic or simulated data. Existing released examples are retrospective. Exact arithmetic and document tests involve no sampling. [Conference guidance](https://blog.icml.cc/2026/12/28/introducing-protections-against-p-hacking-and-llm-based-p-hacking/). No anonymous external registration or submission is claimed. This named Git record predates the new checks. Leave it unchanged.
