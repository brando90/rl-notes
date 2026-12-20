# Sutton and Barto · overview of p. 325

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/01_rl_notes_book_start_18Dec2026/assets/sutton_barto_325_overview.md)**

**TLDR** The first photo places the word “unrolling” next to the whole proof and shows the reward marginalization above it.

[Original photo](sutton_barto_325_overview.webp) · [Reader prompt and paired view](../expt_v1/prompts/02_unrolling.md)

**Provenance** · Brando Miranda supplied the annotated photograph on 20 December 2026. The printed material is third-party work by Richard S. Sutton and Andrew G. Barto, *Reinforcement Learning: An Introduction*, second edition, §13.2, printed p. 325. Original sideways orientation preserved.

**Original filename** · `IMG_650B370F-CB1A-4DEC-A6BA-B45E81D7B017.webp`

**SHA-256** · `c18dfeb3016ecfcf2ac3970750950fa8bd9267506e4652e0c3c4173d7efb5fdf`

## Selected transcription and reading notes

The top margin distinguishes the value of a state from the value of a state-action pair. A blue annotation rewrites the first line as an action expectation. An annotation beside the Bellman expression asks about writing $q$ using $v$. The note over the reward sum marks $\nabla_\theta r=0$ and marginalization from the joint reward and successor law to $p(s'\mid s,a)$. Several words at the edge and under the ink are unclear.

The printed “unrolling” marker sits after that marginalization. The [numbered view](sutton_barto_325_numbered.md) identifies the precise successor derivative. These notes distinguish the annotated question from the proposed explanation in [Chapter 7](../../../paper_latex_and_notes/rl_notes/chapters/07-recurrence.pdf).

![Sutton and Barto · overview of p. 325](sutton_barto_325_overview.webp)
