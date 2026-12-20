# Reader questions behind the book

**[Doc link](https://github.com/brando90/rl-notes/blob/main/sources/user-notes/README.md)**

**TLDR** These edited questions connect the trajectory proof to the state-value proof. The default is BMG–SB–H unified notation. BMG-RL is an earlier local name.

- **Why can a mean reward replace a sample in some expectations?** The score for an earlier decision is known before that payment. Condition on the history just before the payment to average the reward. [Chapter 5](../../book/chapters/05-trajectories.tex) explains the scope of this substitution.
- **Does repeated unrolling mean plugging the recurrence into itself?** Yes. Given $D=B+MD$, substitute into the remaining $D$ to get $B+M(B+MD)$. The next substitution exposes one more decision. [Step 4.5](../../book/chapters/07-recurrence.tex) spells this out at a successor.
- **Why does the action value already include the future if another term remains?** The first term measures a change in today's action probabilities. The continuation term measures a change in later choices conditional on reaching them. [Exercise 7.1 and its solution](../../book/solutions/recurrence.tex) use a single payment whose probability depends on both choices.
- **Whose probability is it?** The shorthand $\Pr(s_0\to s,k,\pi_\theta)$ means $\Pr_{E,\theta}(S_k=s,k<T\mid S_0=s_0)$. The policy weights the actions and the environment supplies the outcome laws. [Exercise 7.2](../../book/chapters/07-recurrence.tex) and its [solution](../../book/solutions/recurrence.tex) show when changing the policy changes the state marginal.
- **Where is $p_E$ when the model generates tokens?** Fix a prefix and force the next token. The append operation, any checker reply and the payment come from the environment. [Chapter 8](../../book/chapters/08-language.tex) repeats the calculation for complete responses and for a tool that can time out. [Exercise 8.5](../../book/solutions/language.tex) asks what changes if only the prompt mixture moves.

These are editorial summaries. Keep raw notes, photographs, correspondence and unpublished source material outside the public tree.
