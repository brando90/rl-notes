# N2 · What happens to the one?

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/04_handwritten_author_textbook_start_21Dec2026/assets/handwritten_chapter_zero.md>

**TLDR:** The lined page links a sum over rewards to conditional expectations and asks for examples in both value functions. Three teaching notes concern random arguments and when to revisit an exercise.

As of 12-21-2026.

[Original JPEG](handwritten_chapter_zero.jpeg) · [First request](../expt_v2/prompts/00_chapter_zero.md) · [Two-photo request](../expt_v2/prompts/01_notation_photos.md) · [Edited readings](../source_map.md)

Brando Miranda supplied this unnumbered notebook page as `IMG_0047(1).jpeg` on 12-21-2026. The earlier `IMG_0047.jpeg` has identical bytes. Writing date unknown. N2:P1 designates this photograph. Dimensions are 1152 × 1536, file size 682,485 bytes. See [manifest](../source_manifest.json) for the digest. Bracketed observations describe the page. Dots in formulas can be handwritten placeholders. Ellipses in uncertain subscripts indicate unreadable material.

## N2:P1:one · Upper box

[Crossed-out writing at upper left. A fragment above the box at right looks like $\mathbb E_{\ldots}[1\mid S_t=s_t,\ldots$ and trails off. A curved arrow, labeled “also”, points back toward the multiplication by one.]

$$
\begin{aligned}
&=\sum_{r_{t+1}}p_E(s_{t+1},r_{t+1}\mid s_t,a_t)\cdot1
=\mathbb E_{R_{t+1}\mid s_{t+1},\,\ldots\,\sim p_E(\cdot)}[1]\\
&=\quad\text{[crossed out]}\quad p_E(s_{t+1}\mid s_t,a_t)
\end{aligned}
$$

[The subscript on the first expectation is hard to read. In particular the state index and the characters before the distribution are uncertain. The equality signs are preserved as written. An arrow under the conditioned arguments points to the right.]

> trying to respect order but
>
> only 1 dot [unclear] so [unclear]
>
> lose hints.
>
> = shows up in $\tau_{0:T}$ [a sequence including $r$, $s$, $a$, $r_{t+1}$, $s_{t+1}$, $a_{t+1}$, with small braces and uncertain subscripts] etc.

## N2:P1:mean · Middle display

$$
\begin{aligned}
R_{t+1}(s_t,a_t)
&=\mathbb E_{R_{t+1}\mid s_t,a_t}
  [R_{t+1}\mid S_t=s_t,\ \text{[overwritten]}\ A_t=a_t]\\
&=\mathbb E_{S_{t+1},R_{t+1}}
  [R_{t+1}\mid S_t=s_t,A_t=a_t].
\end{aligned}
$$

[The subscript under the first R is crowded. The equality involving the state has corrections on both lines. The second line is the clearest support for the reading above. A curved arrow connects the later notes to the conditioning bracket.]

## N2:P1:tasks · Notes below the display

> TODO: [arrow] put it in both $q_\pi$, $v_\pi$ exercise show up.
>
> TODO: Show you don’t need any global, local
> [unclear, possibly “coding”] notation if the expectations are present
> [unclear] $R_{t+1}(s_t,a_t)$.
>
> Different forms of $R_{t+1}(s_t,a_t)$, $R_{t+1}(S_t,a_t)$,
> $R_{t+1}(\tilde s_t,A_t)$, all of them
> which ones actually occur in
> RL and why.
>
> TODO: [bracket?] at the end of exercises so ppl know
> when they need future chapters to appreciate or
> understand some exercise. [overwritten] eg $v_\pi,q_\pi,q_*$, etc or
> TD $V(S)\leftarrow$ Update etc.

[The cases of several s glyphs, the tilde, the star and the first word after the last TODO are tentative. The four-way fixed/random argument table in the chapter is an editorial expansion. No numerical probability table is visible on this sheet.]
