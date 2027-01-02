# Independent Codex reading B · 71d4ea0

Blocker — None for this standalone companion and explicitly partial intake.

Major — None found.

Minor — `experiments/13_grpo_reinforce_start_02Jan2027/advantage_01-02-2027.tex`, lines 284–286. Qualify “exact derivative” with “where differentiable.” At a binary mixed pair with weights (+1, −1), old probability 0.5, clipping radius 0.2, no penalty and current probability 0.6, both terms reach their active clipping boundaries. The sampled objective has left and right logit derivatives 0.48 and 0. I verified these numerically. The protocol correctly excludes kinks from its finite-difference tests.

Minor — `book/README.md`, lines 28–38. The new Chapter 8 companion sits between the Fisher link and its two-state example description under “After Exercise 6.2.” Move the advantage link under “After Exercise 8.7” to keep each description with its subject.

The most fragile assumption is conditional independence of responses and grades given the prompt. If the second answer copies the first at Bernoulli probability 1/4, both marginals are correct yet the leave-one-out update is always zero while the reward gradient is 3/16. The note correctly requires independent sampling and retention of all groups.

I verified clean detached HEAD `71d4ea050795cef155e18343a4a64cbfeddc5f12`, all nine math tests, the publication checks, eight rendered pages, the four exercise round trips, all 362 relative Markdown link paths in affected files, the Chapter 8 numbers, and unchanged earlier assets and book PDFs. Independent enumeration reproduced the standardized update −1/8 for jackpots 2, 4, 8 and 20 while the reward gradients were −1/8, 0, 1/4 and 1. The variance and KL calculations agree with the stated assumptions.

The January record distinguishes recollection from verified handwriting and preserves the missing export as pending. Offline review could not verify the private preview, unseen pages, external paper or implementation contents, remote CI, or provider gate. Reviewer was Codex based on GPT-6. Exact model identifier and effort were unavailable.

VERDICT: MERGE
