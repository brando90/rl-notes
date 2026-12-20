# Sutton and Barto · numbered reading of p. 325

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/01_rl_notes_book_start_18Dec2026/assets/sutton_barto_325_numbered.md)**

**TLDR** The handwritten 4 and 5 bracket the substitution. The continuation is marked 5.1.

[Original photo](sutton_barto_325_numbered.webp) · [Reader prompt and paired view](../expt_v1/prompts/02_unrolling.md)

**Provenance** · Brando Miranda supplied the annotated photograph on 20 December 2026. The printed material is third-party work by Richard S. Sutton and Andrew G. Barto, *Reinforcement Learning: An Introduction*, second edition, §13.2, printed p. 325. The 2018 reader puts this on PDF p. 347.

**Original filename** · `IMG_DCBD86A9-A902-4427-927B-06D394A34D3E.webp`

**SHA-256** · `c15ebc1140774c8dba02a9f7ab844b09aaf149c04367ad079b2aaf449c254808`

## Selected transcription and reading notes

The handwritten labels down the left read 1, 2, 3, 4, 5, 5.1 and 6. A blue note above the first sum expresses the action average as $\mathbb E_{A_t\mid S_t}[q_\pi(S_t,A_t)\mid S_t=s]$. The notes mark the reward marginalization near line 4. Small overlapping annotations there are partly obscured.

The key expression at the end of line 4 is $\nabla v_\pi(s')$. The next line keeps the weight $\pi(a\mid s)p(s'\mid s,a)$. Line 5.1 contains the new sum over $a'$ and, inside that sum, a remaining $\nabla v_\pi(s'')$. Line 6 has $\Pr(s\to x,k,\pi)$.

The [inserted step](../../../paper_latex_and_notes/notes/unrolling.md) uses 4.5 as a local reading label. It does not occur as a printed equation number.

![Sutton and Barto · numbered reading of p. 325](sutton_barto_325_numbered.webp)
