# Hamid · numbered reading of p. 14

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/01_rl_notes_book_start_18Dec2026/assets/hamid_14_numbered.md)**

**TLDR** Line 5.1 expands the value gradient at the successor, with a discount on each transition.

[Original photo](hamid_14_numbered.webp) · [Reader prompt and paired view](../expt_v1/prompts/02_unrolling.md)

**Provenance** · Brando Miranda supplied the annotated photograph on 20 December 2026. The printed material is third-party work by Jubayer Ibn Hamid, *Deep Reinforcement Learning*, 66-page Stanford handout, p. 14, proof preceding §2.3.

**Original filename** · `IMG_ED03C253-BB86-426F-ADE1-33D912302D85.webp`

**SHA-256** · `926421d0a2cdc75042a0dca9017186225c7a0a479b81cfa62576d926a60ffc66`

## Selected transcription and reading notes

The margin labels read 1, 2, 3, 4, 5, 5.1, 6 and 7. Near line 2 the handwritten annotation refers to the product rule. Near line 3 it links the Bellman equations for $q_\pi$ and $V_\pi$. Line 4 marks that the fixed environment probability and reward have zero direct derivative with respect to $\theta$.

The left margin below the proof records the discounted visit weights, transcribed with uniform symbols,

$$
p^{\pi_\theta}(s)=\sum_{k=0}^{\infty}\gamma^k\Pr(s_0\to s,k,\pi_\theta).
$$

A second expression multiplies a discounted sum by $1-\gamma$. This normalizes an infinite continuing discounted law of unit state mass at every time. With variable stopping and live states, use the actual total mass $Z_{E,\theta}$. The shaded markings over the top box make some symbols unclear.

![Hamid · numbered reading of p. 14](hamid_14_numbered.webp)
