# Independent Codex reading A · 71d4ea0

Blocker — None for the standalone companion. Experiment 06 correctly keeps the revised all-pages source and transcription pending.

Major — None found.

Minor — Experiment 13, `advantage_01-02-2027.tex`, lines 284–286. Qualify “exact derivative” with “where differentiable.” For a positive unit weight, old probability 0.5 and clipping radius 0.2, the sampled objective is $\min(2\sigma(\theta),1.2)$. At current probability 0.6 its left and right logit derivatives are 0.48 and 0. The numerical protocol correctly avoids these kinks.

Minor — Experiment 13, `README.md`, line 5. “Uses the other responses” can suggest leave-one-out. Say “compares each reward with the full group, including that response.” The table and PDF correctly distinguish these cases.

The most fragile assumption is independent response–reward pairs conditional on the prompt. Copying one Bernoulli draw with $p=1/4$ into both slots preserves the marginal raw gradient $3/16$ but makes the leave-one-out update identically zero. Independently summing pairwise score and reward differences confirmed the gamble’s standardized mean of $-1/8$ at $n=2$ and approximately $-0.15044$ at $n=3$.

I verified clean HEAD `71d4ea050795cef155e18343a4a64cbfeddc5f12`, all nine numerical tests, Chapter 8’s centering factors, the conditional baseline and variance arguments, the token reductions and both KL derivatives. The eight-page PDF has four working exercise round trips and eight distinct HTTPS sources. Local file references resolved, previous capture hashes and sizes matched, and neither book changed.

Limitations — This was a read-only offline review by Codex based on GPT-6, with reasoning effort unknown. I could not independently verify the external paper, pinned TRL source, private preview or full export. I did not rebuild the PDF or run CI. The separate four-provider gate remains pending.

VERDICT: MERGE
