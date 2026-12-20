# Reading notes and source checks

**[Doc link](https://github.com/brando90/rl-notes/blob/main/paper_latex_and_notes/sources/errata.md)**

**TLDR** Step 4.5 makes a valid substitution explicit. The earlier and later Hamid handouts share two issues concerning the action range and the scale of an expectation.

## A teaching clarification on printed page 325

In the [second edition of Sutton and Barto](https://mitpress.mit.edu/9780262039246/reinforcement-learning/), §13.2, the episodic proof on printed p. 325 uses $\gamma=1$. Our labels 4, 4.5, 5 and 6 help read that proof. The algebra is sound. The suggested caption is **unrolling the recurrence for $\nabla v_\pi$**.

Step 4 holds at every decision state. Rename the bound variables to $a',s''$ and evaluate that identity at $s'$. This gives the intervening line.

$$
\nabla v_\pi(s')=\sum_{a'}\left[(\nabla\pi(a'|s'))q_\pi(s',a')+\pi(a'|s')\sum_{s''}P(s''|s',a')\nabla v_\pi(s'')\right].
$$

In step 5, replace only $\nabla v_\pi(s')$ by this entire sum. The outer weights stay in place. Use zero for a terminal successor. Repeated unrolling repeats this substitution at the remaining derivative. [Chapter 7](../rl_notes/chapters/07-recurrence.tex) displays the nested expression and its remainder. [Solution 7.1](../rl_notes/solutions/recurrence.tex) checks the two ways to change the probability of one payment.

**Step 6 in BMG–SB–H unified notation.** Write $\Pr_{E,\theta}(S_k=s,k<T\mid S_0=s_0)$ for the probability of being in decision state $s$ at time $k$ from $s_0$. The shorthand $\Pr(s_0\to s,k,\pi_\theta)$ leaves the fixed environment implicit. At $k=0$ the mass is one at the decision start state. [Solution 7.2](../rl_notes/solutions/recurrence.tex) isolates the effect of the policy when the environment is held fixed.

## Which Hamid numbering is this?

The labels **L5, L6 and T7** come directly from the [66-page *Deep Reinforcement Learning* handout](https://github.com/Jubayer-Ibn-Hamid/jubayer-ibn-hamid.github.io/blob/99f0a2050dad7658118bd27314572768415ac6d9/data/RL_Notes__final_.pdf). The [72-page revision](https://github.com/Jubayer-Ibn-Hamid/jubayer-ibn-hamid.github.io/blob/97436149d661e457041a7da3fb0f99ef0157a70e/data/RL_Notes__final_.pdf) adds one to each number. Dates in the [manifest](manifest.yaml) identify PDF builds. The covers give the title and author without a publication date.

| Concept | 66 pages, May 1, 2026 | 72 pages, October 25, 2026 |
| --- | --- | --- |
| Differentiate the path law | Lemma 5, p. 12 | Lemma 6, p. 13 |
| Sum scores over decisions | Lemma 6, p. 13 | Lemma 7, p. 14 |
| Policy gradient theorem | Theorem 7, p. 13 | Theorem 8, p. 14 |
| Recursive proof and §2.3, REINFORCE | p. 14 | p. 15 |

**Action range.** In each version, the score lemma ends the action sum at $T-1$. The next display runs through $T$. With $T$ transitions we sum real actions through $T-1$. A dummy terminal action can add a zero score if explicitly assigned probability one. Our rewards run from $R_1$ to $R_T$. See Exercise 5.1.

**Scale.** Both Theorem 7 in the earlier version and Theorem 8 in the later version use a sum of discounted visits. When its expectation line means sampling a state from a probability law, write $\eta(s)$ for visit mass, $Z=\sum_s\eta(s)>0$ and $\mu(s)=\eta(s)/Z$. Then $\sum_s\eta(s)f(s)=Z\,\mathbb E_\mu[f(S)]$. Omitting $Z$ changes the scale in general. Exercises 5.6 and 5.12 examine that distinction.

**Short handout.** [Reinforcement Learning, 38 pages](https://jubayer-ibn-hamid.github.io/data/reinforcement_learning_notes.pdf), §1.4, pp. 12–13 distinguishes the two measures. The normalized expression following Theorem 2.1 on pp. 15–16 explicitly includes $Z$. The scale issue above applies only to the two *Deep Reinforcement Learning* revisions reviewed here.
