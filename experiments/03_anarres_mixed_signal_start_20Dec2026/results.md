# Mixed-group signal at every released scale

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/03_anarres_mixed_signal_start_20Dec2026/results.md)**

**TLDR** At 1.7B, 4B, 8B and 14B, high-mixed and low-mixed Anarres files keep similar probe accuracy and very different mixed-group counts. Held-out pass@1 after training is not a monotone function of that frequency. Two reset laws can share $J_{E,\theta}=1/2$ and still induce different group-centered REINFORCE updates.

The [checker](expt_v1/audit.py) read the [pinned release](https://github.com/brando90/anarres/tree/0cbb3fd405e26478855eacad821caebd05780381/experiments/mathematics/environment-utility/results). The [finite example](../../src/examples/mixed_signal.py) enumerates every pair. Prompt: [cc.md](expt_v1/cc.md).

## Pre-RL probe

Each cell has 256 groups and eight responses. A mixed group contains both a success and a failure.

| Scale | Cell | Accuracy | Mixed groups | Admission |
| --- | --- | ---: | ---: | ---: |
| 1.7B | HH | 19.24% | 180/256 | 56.79% |
| 1.7B | HL | 15.67% | 173/256 | 27.25% |
| 1.7B | LH | 18.16% | 62/256 | 54.49% |
| 1.7B | LL | 17.04% | 43/256 | 24.85% |
| 4B | HH | 31.01% | 219/256 | 60.99% |
| 4B | HL | 28.37% | 214/256 | 36.57% |
| 4B | LH | 30.71% | 37/256 | 61.82% |
| 4B | LL | 30.08% | 31/256 | 34.03% |
| 8B | HH | 33.59% | 228/256 | 57.52% |
| 8B | HL | 33.06% | 216/256 | 36.57% |
| 8B | LH | 33.25% | 54/256 | 59.57% |
| 8B | LL | 32.62% | 33/256 | 35.30% |
| 14B | HH | 33.06% | 210/256 | 57.96% |
| 14B | HL | 31.64% | 218/256 | 34.96% |
| 14B | LH | 30.91% | 56/256 | 58.15% |
| 14B | LL | 31.64% | 42/256 | 33.84% |

At high admission, HH minus LH mixed-group counts are 118, 182, 174 and 154 groups. The matching accuracy gaps are 1.07, 0.29, 0.34 and 2.15 percentage points. Admission still separates high-admission from low-admission files at every scale. Accuracy alone does not recover the mixed-group split. Each probe is a single released measurement, so no interval is attached.

## Post-RL held-out pass@1

The released `g1` tables score each warm start and each step-128 policy on one shared 1,000-prompt panel. Means below average seeds 9001 and 9002.

| Scale | Warm start | HH | HL | LH | LL |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1.7B | 0.201 | 0.198 | 0.233 | 0.162 | 0.221 |
| 4B | 0.384 | 0.388 | 0.440 | 0.313 | 0.408 |
| 8B | 0.468 | 0.447 | 0.4835 | 0.4315 | 0.4795 |
| 14B | 0.577 | 0.5855 | 0.6335 | 0.557 | 0.5785 |

High-mixed minus low-mixed mean pass@1 is +2.40, +5.35, +0.98 and +4.18 percentage points. The released step-128 `mixed_main` estimates are +0.0240 [0.008, 0.03925], +0.0535 [0.037, 0.06975], +0.00975 [−0.009, 0.0285] and +0.04175 [0.02575, 0.05775]. The 8B interval includes zero. HL is the strongest mean cell at every scale. LH's two-seed mean falls below the warm start at every scale (point estimates; 1.7B seed 9001 is the exception at 0.205 against 0.201). Seed pairs can disagree: 14B HH ends at 0.655 and 0.516. These tables measure learning on a common evaluation law. They do not identify a unique cause.

## Finite identity

Law $d_1$ draws one row with success probability $1/2$. Law $d_2$ draws rows with success probabilities $9/10$ and $1/10$, each with mass $1/2$. Call the environments $E_1$ and $E_2$. Both have $J_{E_c,\theta}=1/2$ and the same binary grader. For groups of size 2, mixed-group probabilities are $1/2$ and $9/50$. Expected group-centered updates are $1/8$ and $9/200$. Homogeneous pairs contribute zero. With one scalar $\theta$ shifting every row's logit, the gradients $\nabla_\theta J_{E_c,\theta}$ are $1/4$ and $9/100$. In expectation the centered update equals $(1-1/G)\nabla_\theta J_{E_c,\theta}$, so centering rescales the difference between the laws and does not create it. Matching expected grade does not match the gradient of that grade, or the centered signal.

## Limits

The audit uses released summaries, not response-level training logs. Two seeds give a limited picture of run-to-run variation. The teaching identity uses a frozen policy and independent binary grades. It does not model truncation masks or later policy change.
