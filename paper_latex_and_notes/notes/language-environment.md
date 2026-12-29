# When an LLM writes text, where is the environment?

**[Doc link](https://github.com/brando90/rl-notes/blob/main/paper_latex_and_notes/notes/language-environment.md)**

**TLDR** Supply the action yourself. Whatever the program returns next is a sample from $p_E(r,s'\mid a,s)$. A fixed append operation is already a valid environment transition. A proof checker can be another part of the same environment.

[Read the working draft on PDF pages 25–34](../../rl-notes.pdf#page=25) · [LaTeX](../rl_notes/chapters/08-language.tex) · [Enumerate every path](../../src/examples/language_environment.py) · [End solutions](../rl_notes/solutions/solutions.pdf#page=10)

## Who chose the next word?

The prompt $x$ asks for a proof of $P$ given $h:P$. Suppose the model has just written **exact**. The teaching vocabulary treats a word as one token. Let $s_1=(x,\mathtt{exact})$ and $s_2=(x,\mathtt{exact\ h})$.

| Experiment | Probability | Reason |
| --- | --- | --- |
| The model chooses **h** at $s_1$ | $\pi_\theta(\mathtt h\mid s_1)=0.75$ | The decoder samples from the policy. |
| The loop appends **h** after it was chosen | $p_E(0,s_2\mid \mathtt h,s_1)=1$ | The update is deterministic. |
| The model reaches $s_2$ in one step from $s_1$ | $K_{E,\theta}(s_1,s_2)=0.75$ | Average the environment response over the possible actions. |
| The model reaches $s_2$ from reset | $\Pr_{E,\theta}(S_2=s_2\mid S_0=s_0)=0.45$ | Reaching $s_1$ first costs a factor of $0.60$. |

This is the same marginal that appears in the [recurrence proof](unrolling.md). The model draws a token once. Multiplying by $0.75$ again for appending it would count the same random draw twice.

## What code corresponds to each symbol?

~~~python
# The episode reset draws a task. The empty prefix and zero reward are implicit.
x = task_source.sample()
s = (x, ())
while True:
    a = decoder.sample(model, s)       # pi_theta(a | s)
    r, next_s = environment.step(s, a) # p_E(r, next_s | a, s)
    if next_s is None:
        break
    s = next_s
~~~

The [executable version](../../src/examples/language_environment.py) enumerates outcomes instead of drawing one, so the small probabilities can be checked exactly. The token loop appends a symbol with zero immediate reward. When the stop symbol arrives, it checks the accumulated proof, returns a grade and terminates. In the one-response formulation, sampling the whole completion is one action and grading it is one transition. A per-token discount needs an explicit adjustment when collapsing steps.

## What if the model can try a proof, inspect an error and revise?

The policy sends a check request. The checker replies. The policy reads that reply before submitting an answer. For a particular successful path,

$$
p_{E,\theta}(\tau)=
\underbrace{0.4}_{\text{ask}}\,
\underbrace{0.8}_{\text{diagnostic}}\,
\underbrace{0.75}_{\text{correct submission given diagnostic}}\,
\underbrace{1}_{\text{grade}}=0.24 .
$$

The diagnostic affects the next policy distribution. Its probability is present in the path law even though its own log derivative with respect to the model parameters is zero for a fixed checker. Tokens containing the diagnostic condition the next action. They carry no direct policy score. Compare with a model that merely *writes* a diagnostic in its own answer. Those tokens were actually sampled by the policy, even if the printed characters are identical.

## A question for an environment comparison

For each candidate in [Anarres](https://github.com/brando90/anarres), record one reset and one transition. Holding the model and decoder fixed, what differs?

- A different prompt mixture changes the initial law $p_E(0,s_0)$.
- A different verifier can change the reward law for exactly the same answer.
- Retry limits, tool access and timeouts can change the states reached before termination.
- A hidden test suite may belong to the simulator state even though the model sees only a transcript.

The numbers above are teaching examples. Exercise 8.5 shows how an apparent gain can reverse when both models are evaluated on the same prompt mixture.

### What the Anarres code changes

[Read the six-page case study](../../book/anarres.pdf) or [inspect the comparison](../../experiments/02_anarres_reset_start_20Dec2026/results.md). Across the released OpenR1-Math quadrants, hold the initial policy, model size and seed fixed. A task is $z=(x,y^\star)$ with a hidden reference answer. The model sees $x$. For an ordinary completed response $a$ and grade $r$,

$$
p_{E_c,\theta}(z,a,r)=d_c(z)\,\Pi_\theta(a\mid x)\,\mathbf{1}\{r=b(a,y^\star)\}.
$$

Changing the training file changes $d_c(z)=p_{E_c}(0,(x,y^\star,\varnothing))$. Replaying a fixed row and response calls the same checker $b$ in every quadrant. In single-turn verifiable reinforcement learning with a fixed checker $b$ (or any fixed conditional reward law), curating the training dataset ("environments are data") therefore means choosing the reset law $d_c(z)$ while keeping $p_{E_c}(r,\perp\mid a,(x,y^\star))$ invariant. That equivalence breaks when an intervention alters the checker or partial-credit rule, varies a stochastic judge, adds stateful multi-turn tool replies, or hides diagnostics from the policy's observation. Changing the prompt distribution alone can still change the expected gradient and therefore the learned policy.

A later comparison asks whether two reset laws can share $J_{E_c,\theta}$ and still induce different mixed-group signal. After group-mean centering, an all-correct or all-incorrect group has zero advantage on every response. The [finite example](../../src/examples/mixed_signal.py) keeps $J_{E_1,\theta}=J_{E_2,\theta}=1/2$ while the mixed-group probability $\Pr_{E_c,\theta}(\text{mixed})$ moves from $1/2$ to $9/50$. The [all-scale audit](../../experiments/03_anarres_mixed_signal_start_20Dec2026/results.md) records the released probe at 1.7B, 4B, 8B and 14B, showing that two-seed mean held-out pass@1 on the shared 1,000-prompt evaluation law $d_{\mathrm{eval}}$ is highest in the high-mixed, low-admission (`HL`) cell at every scale (with the 8B mixed-effect confidence interval including zero) rather than tracking mixed-group count alone.

## Where to read more

| Reading | What to look for |
| --- | --- |
| [Nathan Lambert, *From Classical RL to Frontier LLMs*, slide 16](https://rlhfbook.com/teach/rl-systems-2026/) | A compact mapping from MDPs to token generation and whole responses. |
| [*Hands-on Modern RL*, Multi-Turn RL Formulation](https://cdiddy77.github.io/hands-on-modern-rl/en/chapter22_agentic/formulation) | The move from prefix states to hidden tool state and observations. |
| [Ouyang et al., *Training Language Models to Follow Instructions with Human Feedback*, §3.5](https://arxiv.org/abs/2203.02155) | A prompt and a complete response modeled as a bandit. |
| [Yao et al., *ReAct*, §2](https://arxiv.org/abs/2210.03629) | Actions and observations from external systems. |
| [Jin et al., *Search-R1*, §3.1](https://arxiv.org/abs/2503.09516) | Why retrieved tokens are masked from the policy update. |
