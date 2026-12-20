# What does “repeated unrolling” mean on page 325?

**[Doc link](https://github.com/brando90/rl-notes/blob/main/paper_latex_and_notes/notes/unrolling.md)**

**TLDR** Yes. Plug the recurrence into itself, then do it again. Each time, expand only the remaining state-value gradient. The phrase **“unrolling the recurrence for $\nabla v_\pi$”** tells you exactly what to replace.

## The missing line

Open [Chapter 7, PDF page 21](../../rl-notes.pdf#page=21) alongside the boxed proof in Sutton and Barto, second edition, §13.2. The step numbers here are reading aids. Start with the book’s undiscounted episodic case.

In BMG–SB–H notation use $\pi=\pi_\theta$, $v_\pi=V_{E,\theta}$ and $q_\pi=Q_{E,\theta}$. Write $D(s)=\nabla_\theta v_\pi(s)$ and let $P_\pi(s,x)$ be the probability of moving from $s$ to decision state $x$ under the policy. Terminal gradients are zero. Abbreviate the contribution from changing the current choice probabilities as

$$
B(s)=\sum_a \bigl(\nabla_\theta\pi(a\mid s)\bigr)q_\pi(s,a).
$$

**Step 4.** Locate the one factor to replace.

$$
D(s)=B(s)+\sum_{s'}P_\pi(s,s')\underbrace{D(s')}_{\text{replace this}}.
$$

**Step 4.5.** The identity holds at every decision state. Copy it at $s'$ and give the next summation variable a fresh name, $s''$.

$$
D(s')=B(s')+\sum_{s''}P_\pi(s',s'')D(s'').
$$

**Step 5.** Insert the whole right side into step 4.

$$
D(s)=B(s)+\sum_{s'}P_\pi(s,s')
\left[B(s')+\sum_{s''}P_\pi(s',s'')D(s'')\right].
$$

The unresolved derivative has moved one step farther away. The sums still cover every successor. A rollout would sample a particular path.

## Repeat until step 6

Restore the discount and write $M=\gamma P_\pi$. Follow the rightmost $D$ through two substitutions.

$$
\begin{aligned}
D &= B+MD \\
  &= B+M(B+MD) \\
  &= B+MB+M^2(B+MD).
\end{aligned}
$$

After exposing $n$ local contributions, the remainder is $M^nD$. For bounded $D$ it vanishes under discount below one, or in a finite episodic model with eventual absorption from every state. Step 6 collects the remaining terms by state. Each $B(x)$ gets weighted by the expected discounted visits to $x$, including the start at time zero.

## Does the step-6 probability depend on the environment or the policy?

**Both, in general.** For decision states $s_0,s$, Sutton and Barto’s $\Pr(s_0\to s,k,\pi_\theta)$ suppresses the environment $E$. In our joint notation, take the trajectory law $P_{E,\theta}(\tau)$ with mass $p_{E,\theta}(\tau)$ with the start fixed at $s_0$. Marginalize over all paths still active at time $k$ that occupy $s$ then.

$$
\begin{aligned}
d^{s_0}_{E,\theta,k}(s)
&=\Pr_{E,\theta}(S_k=s,\,k<T\mid S_0=s_0)\\
&=\sum_{\tau:\,k<T(\tau),\,s_k=s}p_{E,\theta}(\tau\mid S_0=s_0)\\
&=(K_{E,\theta}^{\,k})_{s_0s}.
\end{aligned}
$$

For a continuing task, use finite path prefixes through $S_k$. The one-step matrix on decision states is

$$
K_{E,\theta}(x,s)=\sum_a\pi_\theta(a\mid x)\sum_r p_E(r,s\mid a,x).
$$

If two actions lead to $s$ with probabilities $0.8$ and $0.2$ and the policy chooses the first with probability $\theta$, then $d^{(1)}=0.2+0.6\theta$. At $\theta=0.5$ this gives $0.5$. Holding $E$ fixed leaves a function of $\theta$ with slope $0.6$. If both actions have identical transition laws, or the policy is independent of $\theta$, the slope is zero.

Even a deterministic policy can depend on $\theta$ if changing the parameter changes the selected action. In that case the action sum reduces to the transition law for that choice.

At $k=0$, $K^0=I$ gives $\mathbf 1\{s=s_0\}$. Later visits count even if the agent was there earlier. A first-hit probability would additionally exclude all earlier visits. Summing $\gamma^k d^{(k)}$ over $k$ gives expected discounted visits.

For a worked example with a logit parameter, see [Exercise 7.2](../../rl-notes.pdf#page=24).

## Why does the reward appear to count twice?

Expanding the **value** introduces an immediate expected reward. Expanding its **gradient** introduces $B$. A choice can pay zero now and still determine whether a later reward is possible. That is why $B$ uses the full action value.

Imagine a single payment for a successful proof. Better lemma selection can raise the chance of success. Better use of the selected lemma can also raise it. Those are two ways to change the probability of **one payment**. The continuation term measures the second effect.

Try [Exercise 7.1](../../rl-notes.pdf#page=23), then see the [worked solutions to both questions](../../rl-notes.pdf#page=42).
