# Reading notes and source checks

**[Doc link](https://github.com/brando90/rl-notes/blob/main/sources/errata.md)**

**TLDR** Step 4.5 makes a valid substitution explicit. Two separate issues in the longer Hamid handout concern the action range and the scale of an expectation.

## A teaching clarification on printed page 325

In the [second edition of Sutton and Barto](https://mitpress.mit.edu/9780262039246/reinforcement-learning/), §13.2, the episodic proof on printed p. 325 uses $\gamma=1$. Our labels 4, 4.5, 5 and 6 help read that proof. The algebra is sound. The suggested caption is **unrolling the recurrence for $\nabla v_\pi$**.

Step 4 holds at every decision state. Rename the bound variables to $a',s''$ and evaluate that identity at $s'$. This gives the intervening line.

$$
\nabla v_\pi(s')=\sum_{a'}\left[(\nabla\pi(a'|s'))q_\pi(s',a')+\pi(a'|s')\sum_{s''}P(s''|s',a')\nabla v_\pi(s'')\right].
$$

In step 5, replace only $\nabla v_\pi(s')$ by this entire sum. The outer weights stay in place. Use zero for a terminal successor. Repeated unrolling repeats this substitution at the remaining derivative. [Chapter 7](../book/chapters/07-recurrence.tex) displays the nested expression and its remainder. [Solution 7.1](../book/solutions/recurrence.tex) checks the two ways to change the probability of one payment.

**Step 6 in BMG–SB–H unified notation.** Write $\Pr_{E,\theta}(S_k=s,k<T\mid S_0=s_0)$ for the probability of being in decision state $s$ at time $k$ from $s_0$. The shorthand $\Pr(s_0\to s,k,\pi_\theta)$ leaves the fixed environment implicit. At $k=0$ the mass is one at the decision start state. [Solution 7.2](../book/solutions/recurrence.tex) isolates the effect of the policy when the environment is held fixed.

## Two Hamid handouts

The December 19, 2026 reading log supplied this crosswalk. On December 20 the linked PDFs were checked again through the [author's index](https://jubayer-ibn-hamid.github.io/). The page counts and locations describe those views. The underlying files have no recorded digest here.

| Local label | [Deep Reinforcement Learning, 72 pages](https://jubayer-ibn-hamid.github.io/data/RL_Notes__final_.pdf) | Local treatment |
| --- | --- | --- |
| L5 | Lemma 6, p. 13 | Differentiate the path law. |
| L6 | Lemma 7, p. 14 | Sum scores over real decisions. |
| T7 | Theorem 8, p. 14, with proof on p. 15 | Separate expected visits from a normalized distribution. |

**Action range.** In the longer handout Lemma 7 ends the action sum at $T-1$. The next display runs through $T$. With $T$ transitions we sum real actions through $T-1$. A dummy terminal action can add a zero score if explicitly assigned probability one. Our rewards run from $R_1$ to $R_T$. See Exercise 5.1.

**Scale.** The proof of Theorem 8 uses a sum of discounted visits. When its expectation line means sampling a state from a probability law, write $\eta(s)$ for visit mass, $Z=\sum_s\eta(s)>0$ and $\mu(s)=\eta(s)/Z$. Then $\sum_s\eta(s)f(s)=Z\,\mathbb E_\mu[f(S)]$. Omitting $Z$ changes the scale in general. Exercises 5.6 and 5.12 examine that distinction.

**Short handout.** [Reinforcement Learning, 38 pages](https://jubayer-ibn-hamid.github.io/data/reinforcement_learning_notes.pdf), §1.4, pp. 12–13 distinguishes the two measures. The normalized expression following Theorem 2.1 on pp. 15–16 explicitly includes $Z$. The scale issue above applies only to the longer version reviewed here.
