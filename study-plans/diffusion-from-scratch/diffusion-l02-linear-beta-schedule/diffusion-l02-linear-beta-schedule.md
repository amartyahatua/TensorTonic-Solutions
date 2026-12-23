# Linear Beta Schedule

A diffusion model learns to undo many small additions of noise. A **noise schedule** determines how much of the previous sample survives each step. Small changes make each reverse prediction more local, while larger changes later in the process can remove the remaining structure faster.

## One step and the whole history

At step $t$, the noise variance is $\beta_t$. The fraction of the previous variance carried forward is $\alpha_t=1-\beta_t$. The fraction attributable to the original signal is called $\bar\alpha_t$. Each new step acts on whatever survived the earlier steps.

For three evenly spaced noise levels from $0.1$ to $0.3$, the fractions are

| Step | Noise variance | Fraction kept this step | Original fraction left |
| --- | --- | --- | --- |
| 0 | 0.1 | 0.9 | 0.9 |
| 1 | 0.2 | 0.8 | 0.72 |
| 2 | 0.3 | 0.7 | 0.504 |

At the middle step, 80 percent of the surviving 90 percent remains. Even though the noise levels increase linearly, the original contribution falls along a curve.

## Counting intervals

Three schedule entries have two gaps between them. Both endpoints are included whenever there are at least two entries. With a single entry there is no gap to measure, and this schedule uses the starting value.

## Common mistakes to avoid

- **Counting an extra interval.** The final entry then falls short of the requested endpoint.
- **Starting the cumulative fraction at one.** One describes the clean state before the first step.
- **Adding noise variances across steps.** Later steps also attenuate noise introduced earlier.
- **Confusing a fraction with a multiplier.** Scaling a sample by a factor changes its variance by the square of that factor.