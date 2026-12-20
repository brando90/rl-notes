# 03 · Joint notation and language-model environments

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/01_rl_notes_book_start_18Dec2026/expt_v1/prompts/03_notation_and_language.md)**

**TLDR** Keep both $E$ and $\theta$ visible. State precisely who generates an action, an observation, a successor and a reward.

## State probabilities

> So Pr[s_0 —> s, k, pi_theta], is this a function of E, theta or just theta or just E?

> Recall my totally joint notation ala Hamid P_E,theta(tau) (PS: did I need to remind you of that?)

> You do remember I prefer my BMG SB H unified notation, right?

> Should we add that as agents Claude cursor rules?

[The standing rule](../../../../AGENTS.md#default-notation) gives the translation. In [Chapter 7](../../../../paper_latex_and_notes/rl_notes/chapters/07-recurrence.pdf), Exercise 7.2 checks when changing the policy changes a state marginal.

## The LLM transition

> I want a clear transition with all this actions, states, envs pE etc from SB to LLM era (especially cuz for example, it’s not clear to me what pE Envs are in LLm stuff), this type of stuff needs to be clear, very clear ala Brando notation.

> Can you start a draft too?

[Chapter 8](../../../../paper_latex_and_notes/rl_notes/chapters/08-language.pdf) compares an action defined as a token, a response and a tool turn. [Experiment 02](../../../02_anarres_reset_start_20Dec2026/expt_v1/cc.md) tests the distinction between a start law and a transition law in Anarres.

## Author-led roadmap

> Ps: GRPO and PPO is todo, I will lead this with my hand written notes and prompts etc

Keep both topics on the roadmap for understanding RL environments. Preserve future handwritten inputs with their experiment before drafting the corresponding sections.
