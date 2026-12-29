# Note Dec 28, 2026 · Screenshot page 4

**Doc link:** <https://github.com/brando90/rl-notes/blob/main/experiments/06_author_note_start_29Dec2026/assets/2026-12-28_notability_reinforce_page_04.md>

**TLDR:** Faithful transcription of screenshot page 4, which repeats the green box from Notability page 3.

As of 12-29-2026.

[Page image](2026-12-28_notability_reinforce_page_04.png) · [Complete transcription](2026-12-28_notability_reinforce.md) · [Request](../expt_v2/prompts/00_capture_request.md)

Brando Miranda. Original filename `page_04.png`. Supplied 12-29-2026. 1920×1072. Notability title *Note Dec 28, 2026*. The private share link stays in the restricted provenance record `2026-12-28_notability_provenance.json`. No new handwriting appears below the repeated box.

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

