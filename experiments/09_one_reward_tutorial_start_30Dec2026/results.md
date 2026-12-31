# One reward, two decisions · results · 12-30-2026

**[Doc link](https://github.com/brando90/rl-notes/blob/main/experiments/09_one_reward_tutorial_start_30Dec2026/results.md)**

**TLDR** As of 12-30-2026 both slopes are 1 at the chosen point. Only the full success probability gives the first decision any credit. Assembly and link checks are pending.

[Request](expt_v1/prompts/00_wave4.md) · [Reproduction prompt](expt_v1/cc.md) · [Protocol](PROTOCOL.md)

## Exact comparison

The [plan at 43a7a85](https://github.com/brando90/rl-notes/commit/43a7a850a23fb33c9c5f9327040f8576e0e5120a) predates the new checks. The [path sum](expt_v1/verify_numbers.py) and quotient rule agree on the two rates and four partial derivatives in **27/27** fixed cases. Each uses the same four possible paths, including two ways to record an early failure. All 9/9 complete-record controls match the full objective and 9/9 solver-only controls give zero selection derivative. No discrepancy, sampling, statistical test or multiplicity adjustment. Confidence intervals and p-values do not apply.

Let the policy probabilities of selection and successful application be $p$ and $u$. All solver attempts receive a grade. An early failure receives a grade with probability $c$. At $p=u=1/2$, full success is $1/4$ with partial derivatives $(1/2,1/2)$. Set $p=u=t$ before taking the total derivative and the two partials add to 1.

| Early failure recording probability | Recorded rate | Selection partial | Application partial | Slope along the tied policy |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 1/2 | 0 | 1 | 1 |
| 1/2 | 1/3 | 4/9 | 2/3 | 10/9 |
| 1 | 1/4 | 1/2 | 1/2 | 1 |

The first row shows why checking one derivative can miss a mistake in credit assignment. Compare the two partials separately. The example specifies how grades disappear. The Anarres records do not establish this mechanism.
