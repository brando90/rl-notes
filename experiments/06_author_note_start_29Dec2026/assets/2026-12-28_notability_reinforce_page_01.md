# Note Dec 28, 2026 · Screenshot page 1

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/06_author_note_start_29Dec2026/assets/2026-12-28_notability_reinforce_page_01.md>

**TLDR:** Faithful transcription of screenshot page 1, Notability page 1 of the 12-28-2026 note.

As of 12-29-2026.

[Page image](2026-12-28_notability_reinforce_page_01.png) · [Complete transcription](2026-12-28_notability_reinforce.md) · [Request](../expt_v2/prompts/00_capture_request.md)

Brando Miranda. Original filename `page_01.png`. Supplied 12-29-2026. 1920×1072. Notability title *Note Dec 28, 2026*. The private share link stays in the restricted provenance record `2026-12-28_notability_provenance.json`. The last update continues onto screenshot page 2.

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

