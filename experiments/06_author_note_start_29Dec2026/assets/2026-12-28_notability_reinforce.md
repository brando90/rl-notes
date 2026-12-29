# Note Dec 28, 2026 · Deriving REINFORCE

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/06_author_note_start_29Dec2026/assets/2026-12-28_notability_reinforce.md>

**TLDR:** Faithful transcription of Brando Miranda’s 12-28-2026 Notability note on the policy-gradient update, bars versus samples, and trajectory expectations. The official all-pages PDF is still pending; this reading uses the complete screenshots.

As of 12-29-2026.

[Complete reading transcription](2026-12-28_notability_reinforce.md) · [Screenshot PDF](2026-12-28_notability_reinforce_from_screenshots.pdf) · [Print PDF](2026-12-28_notability_reinforce_print.pdf) · [Page images](README.md) · [Request](../expt_v2/prompts/00_capture_request.md) · [Manifest](../source_manifest.json)

Brando Miranda, *Note Dec 28, 2026*. Note date 12-28-2026. Shared 12-29-2026. The private Notability share link is held in the restricted provenance record `2026-12-28_notability_provenance.json` and is omitted here. Original supplied files: `note.pdf` (Notability print-to-PDF, 3 US Letter pages, cropped at the left, right and bottom edges), `note_from_screenshots.pdf` (2-page PDF assembled from screenshots, uncropped), and `page_01.png` through `page_06.png` (overlapping 1920×1072 screenshots). The screenshots are the primary reading source. Handwriting occupies Notability pages 1–3. Screenshot page 4 repeats the green box at the top of Notability page 3. Screenshot pages 5 and 6 are blank. The planned official all-pages export remains `assets/2026-12-28_notability_reinforce.pdf` and is pending: Notability’s PDF URL redirects to sign-in, and the supplied print PDF and screenshot PDF are labeled supporting captures, not that export. Grok 4.7 read the pages. Colors, arrows and layout are in brackets. Uncertain readings stay in `[?]`. Editorial translation is in the separate section at the end. The handwritten title is spelled “RENFORCE”.

## N28:P1 · Fixed-start gradient and the missing state sample

[Black. Title underlined. Arrow from the proportionality to the words “enough to GA.” The action-set glyph looks like a capital $A$, possibly calligraphic [?].]

> “Deriving RENFORCE”
>
> we have

$$
\nabla_\theta J(\theta)
=\nabla_\theta V_{\pi_\theta}(\tilde s_t)
\propto
\sum_{\bar a_t\in A(\tilde s_t)}
q_{\pi_\theta}(\tilde s_t,\bar a_t)\,
\nabla_\theta\pi_\theta(\bar a_t\mid\tilde s_t)
$$

[Right margin.]

$$
\nabla_\theta\log\pi_\theta(\bar a_t\mid\tilde s_t)
$$

[Black. Step size reads as $\gamma$. Iterate superscripts read as $\theta^{\langle t\rangle}$ and $\theta^{\langle t+1\rangle}$.]

$$
\begin{aligned}
\theta^{\langle t+1\rangle}
&=\theta^{\langle t\rangle}
+\gamma
\sum_{\bar a_t\in A(\tilde s_t)}
\pi_\theta(\bar a_t\mid\tilde s_t)\,
q_{\pi_\theta}(\tilde s_t,\bar a_t)\,
\frac{\nabla_\theta\pi_\theta(\bar a_t\mid\tilde s_t)}{\pi_\theta(\bar a_t\mid\tilde s_t)}\\
&=\cdots
+\gamma\,
\mathbb E_{\bar A_t\mid\tilde s_t}
\Bigl[
q_{\pi_\theta}
\frac{\nabla_\theta\pi_\theta}{\pi_\theta}
\Bigr]
\end{aligned}
$$

$$
\theta^{\langle t+1\rangle}
=\theta^{\langle t\rangle}
+\gamma\,
q_{\pi_\theta}(S_t,A_t)
\cdot
\frac{\nabla_\theta\pi_\theta(\bar A_t\mid S_t)}{\pi_\theta(\bar A_t\mid S_t)}
$$

[The $q$ arguments are unbarred $S_t,A_t$. The score ratio uses $\bar A_t\mid S_t$.]

[Purple.]

> Q: it’s clear that $A_t$ “should” have a bar in my BMG-SB-H notation, but, due to expectation (trick)— but does $S_t$ need it too?

[Red. Arrow from the purple question down to the policy-gradient theorem. The hyphenated spelling “def-ing” is on the page.]

> Oops, my derivation missed an expectation… but def-ing $\tilde s_t$ is fine I think.

[Black, with a red brace.]

> PGT (eq 13.5 pg 326 SB book) has

$$
\nabla_\theta J(\theta)
\propto
\sum_s\mu(s)
\sum_a q_\pi(s,a)\,
\nabla_\theta\pi_\theta(a\mid s)
$$

[Purple, beside the theorem.]

> Q I think

[Red.]

> $\to$ So yes there is sampling wrt $S$. Since, since he

[Purple. The sum index in the first displayed sum is $x\in S$. The later sums use $s$ and $a$. A purple curve labels the weighted sum.]

> Step $5\to 6$ in the proof has a step $\sum_{x\in S}$ “so” to all states, the/whatever specific state $J(\theta)=V_\theta(\tilde s_t)=V(\theta)$, had, is included in the $\sum_s\mu(s)\sum_a\ldots$ $\to$ “expectation”/sum weighted (at least).

[Black, underlined. This line and the next update cross onto Notability page 2. The print PDF cuts the denominator.]

> So yes both are “samples”.

$$
\theta^{\langle t+1\rangle}
=\theta^{\langle t\rangle}
+\gamma\,
q_{\pi_\theta}(\bar S_t,\bar A_t)\,
\frac{\nabla_\theta\pi_\theta(\bar A_t\mid\bar S_t)}{\pi_\theta(\bar A_t\mid\bar S_t)}
$$

[Wavy arrow to the unbarred log form.]

$$
\nabla_\theta\log\pi_\theta(A_t\mid S_t)
$$

## N28:P2 · Return notation and trajectory expectations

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

## N28:P4–P6 · Repeats and blank canvases

Screenshot page 4 shows the same green box and side notes as the top of Notability page 3. Screenshot pages 5 and 6 show blank dotted canvases and the Notability title bar only.

## Translation into BMG–SB–H

This section is editorial. It does not replace the wording above.

Start from the joint trajectory law $P_{E,\theta}(\tau)$. Write $V_{E,\theta}$ and $Q_{E,\theta}$ for the values he calls $V_{\pi_\theta}$ and $q_{\pi_\theta}$. When reading Sutton and Barto, $v_\pi=V_{E,\theta}$ and $q_\pi=Q_{E,\theta}$. Pair $A_t$ in $S_t$ with $(R_{t+1},S_{t+1})$. Keep the environment kernel $p_E(r_{t+1},s_{t+1}\mid a_t,s_t)$ and the policy $\pi_\theta(a_t\mid s_t)$ visible.

His tilde marks an observed realization, as in $\tilde s_t$ and $\tilde a_t$. His bar marks a dummy variable inside a sum or expectation, as in $\bar a_t$, $\bar A_t$ and $\bar S_t$. Uppercase $S_t,A_t$ without a bar are the random variables of the rollout. In BMG–SB–H the same distinction is uppercase random variable versus lowercase realization, with the conditioning state written as a realization when it has already been observed: $\pi_\theta(a_t\mid s_t)$ and $\mathbb E_{A_t\mid S_t=s}$.

The opening display is the local action average at one observed state:

$$
\nabla_\theta V_{E,\theta}(\tilde s_t)
\propto
\sum_{a\in\mathcal A(\tilde s_t)}
Q_{E,\theta}(\tilde s_t,a)\,
\nabla_\theta\pi_\theta(a\mid\tilde s_t).
$$

The score identity turns $\nabla_\theta\pi_\theta/\pi_\theta$ into $\nabla_\theta\log\pi_\theta$. After that rewrite, a sampled action can be written $A_t$ or $\bar A_t$ according to whether the line is a rollout or an expectation. His purple question is whether the state needs the same mark. The later lines answer that a fixed observed start $\tilde s_t$ does not remove the later states: the theorem he cites averages over $s$ with weight $\mu(s)$. In BMG–SB–H that weight is $\mu_{E,\theta}$, with expected visits $\eta_{E,\theta}$ and total mass $Z_{E,\theta}$ kept distinct, and with the start law written when it is averaged. Holding $E$ fixed in the derivative leaves $E$ inside those probabilities.

His rewritten sample update, with both variables barred, corresponds to

$$
\theta^{\langle t+1\rangle}
=\theta^{\langle t\rangle}
+\gamma\,
Q_{E,\theta}(\bar S_t,\bar A_t)\,
\nabla_\theta\log\pi_\theta(\bar A_t\mid\bar S_t).
$$

The unbarred log form $\nabla_\theta\log\pi_\theta(A_t\mid S_t)$ is the same score on the rollout random variables.

For the return, BMG–SB–H writes

$$
G_t=\sum_{k=t}^{T-1} R_{k+1},
\qquad
Q_{E,\theta}(s,a)=\mathbb E_{E,\theta}[G_t\mid S_t=s,A_t=a],
\qquad
V_{E,\theta}(s)=\mathbb E_{E,\theta}[G_t\mid S_t=s].
$$

The named random variables replace $\mathbb E_{\pi,E}$ and $\mathbb E_{\pi_t}$. A one-step expansion is

$$
Q_{E,\theta}(\tilde s_t,\tilde a_t)
=\mathbb E_{E}\bigl[R_{t+1}+V_{E,\theta}(S_{t+1})\mid S_t=\tilde s_t,A_t=\tilde a_t\bigr],
$$

and the inner action average is $\mathbb E[Q_{E,\theta}(S_{t+1},A_{t+1})\mid S_{t+1}]$. His green remark is that $G_t$ and $Q_{E,\theta}$ share the time index of the decision, while the reward that arrives with the next state is $R_{t+1}$. The boxed identity is the return as a function of the remaining trajectory.

## Questions the note seems to ask

1. In the sampled score, $A_t$ “should” carry a bar. Does $S_t$ need a bar as well, or is an observed $\tilde s_t$ enough?
2. The first derivation missed an expectation. Does the policy-gradient theorem’s $\sum_s\mu(s)$ supply the missing state sample, so that both $S_t$ and $A_t$ are samples?
3. Sutton and Barto’s $\mathbb E_{\pi}$ or $\mathbb E_{\pi_t}$, even with an added $E$, does not say which variables are averaged. Can every expectation be written from the trajectory, naming those variables?
4. How should $G_t(s_t,a_t)$ be written so that its index matches $Q_{E,\theta}$ and $V_{E,\theta}$, while $R_{t+1}$ keeps the next-step index?
5. Is a global sampling notation needed, or a separate mark for an expectation nested inside another expectation?
6. Can the long trajectory-expectation remark be compressed to the part that teaches BMG–SB–H?

This capture does not edit either book edition. PPO and GRPO are not the subject of the note.
