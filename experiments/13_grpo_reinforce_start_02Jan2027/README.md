# 13 · What does advantage measure?

**[REINFORCE and GRPO · 8-page PDF](advantage_01-02-2027.pdf)** · [LaTeX](advantage_01-02-2027.tex) · [Four exercises](advantage_01-02-2027.pdf#page=6) · [Solutions](advantage_01-02-2027.pdf#page=7)

Under the joint trajectory law $P_{E,\theta}(\tau)$, $A_{E,\theta}(s,a)=Q_{E,\theta}(s,a)-V_{E,\theta}(s)$ compares fixing one action with letting the policy choose. REINFORCE can use raw return. Subtracting a pre-action baseline can reduce variance while preserving the mean score update. Outcome-supervised GRPO uses the other responses to the same prompt as a comparison group, avoiding a separate critic.

| Question | Worked example |
| --- | --- |
| [Why subtract a baseline?](advantage_01-02-2027.pdf#page=2) | A value baseline can raise variance from 0.0009 to 0.0576. |
| [Does the group mean work like a baseline?](advantage_01-02-2027.pdf#page=3) | In an unfiltered group of $n$ independent on-policy draws for a fixed prompt, including your own reward multiplies the expected full-sequence score update by $(n-1)/n$. Leaving it out recovers the expected reward gradient. |
| [What changes after division by group SD?](advantage_01-02-2027.pdf#page=4) | With two answers and population SD, the standardized update can average $-1/8$ when the expected reward gradient is $+1/4$. |
| [Why check the actual loss?](advantage_01-02-2027.pdf#page=5) | Scores, token counts, clipping and the reference penalty each play a different role. |

Brando recalled this question while revising [the December 28 note](../06_author_note_start_29Dec2026/expt_v3/diff.md). Its original export is pending. This standalone answer supplements [Chapter 8](../../paper_latex_and_notes/rl_notes/chapters/08-language.pdf). Neither textbook edition changed.

[Request](expt_v1/prompts/00_request.md) · [Runnable prompt](expt_v1/cc.md) · [Protocol and sources](PROTOCOL.md) · [Results and review status](results.md) · [Tests](expt_v1/verify.py)
