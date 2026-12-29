# Note Dec 28, 2026 · Screenshot page 3

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/06_author_note_start_29Dec2026/assets/2026-12-28_notability_reinforce_page_03.md>

**TLDR:** Faithful transcription of screenshot page 3, covering the nested expectation and the green return.

As of 12-29-2026.

[Page image](2026-12-28_notability_reinforce_page_03.png) · [Complete transcription](2026-12-28_notability_reinforce.md) · [Request](../expt_v2/prompts/00_capture_request.md)

Brando Miranda. Original filename `page_03.png`. Supplied 12-29-2026. 1920×1072. Notability title *Note Dec 28, 2026*. The private share link stays in the restricted provenance record `2026-12-28_notability_provenance.json`. This screenshot overlaps the previous page.

The top of this screenshot repeats the trajectory expectation. The nested rewrite and the green block are N28:P2–P3.



[Purple. The expectation and the $q$ both use unbarred $A_t$.]

$$
V_\pi(\tilde s_t)
=\mathbb E_{A_t\mid\tilde s_t}
\bigl[q_{\pi_\theta}(\tilde s_t,A_t)\bigr]
$$

[Black.]

> Recall $G_t=R_{t+1}+R_{t+2}+\cdots+R_T=\sum_{t=1}^{|\tau|}R_{t+1}(s_t,a_t)$
>
> $G_t(s_t,a_t)=$ let’s figure out this notation for SB, based on $\bigl(q_{\pi_\theta}(\tilde s_t,\tilde a_t)\bigr)$

[Purple, with an arrow up to the value equation.]

> $G_t(\tilde s_t,\tilde a_t)$ or $\bar a$ from

[Black, in square brackets.]

> [usually inspired from $q_{\pi_\theta}$, action-value function, $G_t(\tilde s_t,\tilde a_t)$, or $g$.

$$
q_{\pi_\theta}(\tilde s_t,\tilde a_t)
=\mathbb E_{\pi,E}
\bigl[R_{t+1}(\tilde s_t,\tilde a_t)+\cdots\bigr]
$$

[Red circles on $\mathbb E_{\pi,E}$ and on the ellipsis. Red arrow to $?\,\tilde a$.]

[Red.]

> honestly, I think this notation is horrible from SB, they actually have $\mathbb E_{\pi_t}$. I tried adding $E$ to make the environment explicit. But even like that it’s annoying/confusing what he … should be. What expectations etc.

[Black. “all” is underlined. He writes “SB-BMG-H”.]

> lets fix it.: Think of the SB-BMG-H notation for trajectory. Then that is how we will write all expectations. e.g.

[Trajectory. Vertical bars here stand for dotted dividers. Braces mark $E$ under each state and $A$ under each action. A gray circle and arrow mark the first pair. The first pair uses tildes. Later pairs are lowercase. $a_T$ is present at the end.]

$$
\tau_{t:T}
=\bigl\{
\tilde s_t\,\tilde a_t
;\;
r_{t+1}\,s_{t+1}\,a_{t+1}
;\;
\ldots
;\;
r_T\,s_T\,a_T
\bigr\}
$$

[The expectation subscript is a cramped list of barred letters. A small “or” is written under that subscript. The condition is readable.]

$$
\mathbb E_{\bar R_{t+1}\,\bar A_{t+1}\,\bar R_{t+2}\,\ldots\,[?]}
\Bigl[
\cdots
\Bigm|
\bar S_t=\tilde s_t,\,
\bar A_t=\tilde a_t
\Bigr]
$$

[First rewritten action value. The reward inside the brackets has a bar. The next state in $V$ has a bar.]

$$
q_{\pi_\theta}(\tilde s_t,\tilde a_t)
=\mathbb E_{\bar R_{t+1},\bar S_{t+1}\mid\tilde s_t,\tilde a_t}
\Bigl[
\bar R_{t+1}(\tilde s_t,\tilde a_t)
+V_{\pi_\theta}(\bar S_{t+1})
\Bigr]
$$

[Nested rewrite. The inner reward looks unbarred $R_{t+1}$, unlike the line above.]

$$
q_{\pi_\theta}(\tilde s_t,\tilde a_t)
=\mathbb E_{\bar R_{t+1},\bar S_{t+1}\mid\tilde s_t,\tilde a_t}
\Bigl[
R_{t+1}(\tilde s_t,\tilde a_t)
+\mathbb E_{\bar A_{t+1}\mid\bar S_{t+1}}
\bigl[
q_{\pi_\theta}(\bar S_{t+1},\bar A_{t+1})
\bigr]
\Bigr]
$$

[Black.]

> Ooh, such a long footnote/note/Remark. Hopefully we compress it & put the (pedagogy wrt BMG-SB-H notation) essential.

## N28:P3 · Indexed return and the boxed trajectory sum

[Green. The last action $A_{T-1}$ shows no visible bar.]

$$
G_t(\tilde s_t,\tilde a_t)
=\bar R_{t+1}(\tilde s_t,\tilde a_t)
+\bar R_{t+2}(\bar S_{t+1},\bar A_{t+1})
+\cdots
+\bar R_T(\bar S_{T-1},A_{T-1})
$$

> (pretty sure this is $+$ because it “mimics” $q_{\pi_\theta}$, $V_{\pi_\theta}$, which (sadly) aren’t always explicit with $t$, but due to $V_{\pi_\theta}(\tilde s_t)$,
>
> $V_\pi(\bar S_{t+1})$ uses the same index as its inputs — unlike $R_{t+1}$
>
> ie $G_t\Leftrightarrow G_t(\tilde s_t,\tilde a_t)\Leftrightarrow$ “$q^{(t)}_{\pi_\theta}(\tilde s_t,\tilde a_t)$” vs $R_{t+1}\Leftrightarrow R_{t+1}(s_t,a_t)$

[Green box. The first trajectory pair uses tildes. The sum upper limit is $T$.]

$$
\begin{aligned}
G_t(\tau_{t:T})
&=G_t\bigl(
\tilde s_t\,\tilde a_t
;\;
r_{t+1}\,s_{t+1}\,a_{t+1}
;\;
\ldots
;\;
r_T\,s_T\,a_T
\bigr)\\
&=\sum_{t'=t}^{T} R_{t'+1}(s_{t'},a_{t'})
\end{aligned}
$$

[Green, at the right of the box. “PL” may be “I’ll” [?]. “d sampling” may be “sampling” [?].]

> $\to$ PL global d sampling notation
>
> $\to$ or Expectation, when trapped in another expectation

