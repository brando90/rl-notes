# 06 · A fixed start still leaves a state average

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/06_author_note_start_29Dec2026/results.md)**

**TLDR** The first run located a cropped preview and verified the sampling
distinction in an existing exercise. The original Notability PDF is pending.
Neither edition changed.

**Status** Blocked on full source, 12-29-2026 UTC.
[Request](expt_v1/prompts/00_author_request.md) · [Executed prompt](expt_v1/cc.md) ·
[Protocol](PROTOCOL.md) · [Manifest](source_manifest.json)

## What was accessible

The share opened as *Note Dec 28, 2026*. It showed a preview and sign-in choices.
No all-pages download was available in that session. The connected project files
and saved files did not yield a matching full export. The preview ends during an
equation. Its bytes, partial transcription and private source locator were saved
separately and verified by reading them back. The digest in the preview record
applies only to that image.

The raw PDF, page count, PDF checksum, page comparison, complete transcription
and edition updates remain pending. Resume at step 2 with the unmodified
all-pages export. Preserve the public [intake rule](../../AGENTS.md#notability-intake)
and add the PDF and transcription links to the request.

## One reward, two decisions

This is an editorial check of the preview question using
[Exercise 7.1](../../paper_latex_and_notes/rl_notes/chapters/07-recurrence.tex)
and its [solution](../../paper_latex_and_notes/rl_notes/solutions/recurrence.tex).
It does not supply missing handwriting.

Fix $S_0=s$ and let $0<\theta<1$. At $s$ the policy chooses a useful lemma
with probability $\theta$. Only then does it reach the solver state $x$, where
the probability of a valid proof is also $\theta$. The joint trajectory law
$P_{E,\theta}(\tau)$ gives the three paths masses $1-\theta$,
$\theta(1-\theta)$ and $\theta^2$. Only the last path earns one at time two.
Thus $J(\theta)=V_{E,\theta}(s)=\gamma\theta^2$ and
$\nabla_\theta J(\theta)=2\gamma\theta$.

At a specified state $y$, let
$B(y)=\sum_a Q_{E,\theta}(y,a)\nabla_\theta\pi_\theta(a\mid y)$.
The local terms are $B(s)=\gamma\theta$ and $B(x)=1$.
The discounted expected visits $\eta_{E,\theta}$ are $1$ and $\gamma\theta$.
Hence the gradient is $B(s)+\gamma\theta B(x)$. Keeping only $B(s)$ misses
the effect of changing how the solver acts. With
$Z_{E,\theta}=1+\gamma\theta$ and $\mu_{E,\theta}=\eta_{E,\theta}/Z_{E,\theta}$,
the normalized state average must be multiplied by $Z_{E,\theta}$.

A tilde can mark the state already observed in a conditional action average.
The outer sum uses a bound state index. In a rollout, $S_t,A_t$ denote random
variables before observation. A state at one fixed time need not have law
$\mu_{E,\theta}$. Check the author's bar convention against the full export.

Run `python3 experiments/06_author_note_start_29Dec2026/expt_v1/check_sampling.py`.
The [exact check](expt_v1/check_sampling.py) compares the derivative with a
three-path REINFORCE sum and the scaled visit average. All six pairs in
$\{1/4,1/2,3/4\}\times\{1/2,1\}$ agree. At $\theta=1/2,\gamma=1$, the start
term is $1/2$, the normalized average is $2/3$ and the gradient is $1$.

## Book checks

Baseline [85c39cc](https://github.com/brando90/rl-notes/commit/85c39cc8dc7c5c9ea9b5a59298e7fe95a9070726).
Codex GPT-6.3 Astra at Ultra wrote the initial prompt and checked the existing
sources, both reader manifests and the sampling example. Both PDFs opened
from the [book index](../../book/README.md). The named internal destinations
resolved for all 28 links in the author’s edition and 138 in the reading edition.

An isolated build with `make check examples check-author-readers` passed 28 tests
and the examples. The author’s edition had 14 pages, 10 solutions and 20
exercise links. The reading edition had 46 pages, 38 solutions and 76 exercise
links. These checks cover the current books only.
