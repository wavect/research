# How many distinct AI evaluation cases do 300 calls really cover?

**With exactly five consistently failing cases in a bank of 1,000, testing 300 distinct cases at random misses all five 16.735% of the time. Repeating 30 randomly chosen cases ten times raises that miss probability to 85.847% for the same 300 calls.**

[Wavect GmbH](https://wavect.io/) · 29 December 2026 · Study version 1.0 · Exact probabilities

[Run in Google Colab](https://colab.research.google.com/drive/1_9jnPDTfsGm1jRg7lyYqAs2NaRLEZL5-) · [Notebook](eval-coverage.ipynb) · [Results CSV](results.csv)

## What question can a zero-failure run answer?

A QA lead has a finite regression bank. Five cases always fail on the build under test. Which test plan has at least a 95% chance of catching one? Sampling uniformly without replacement requires **450 distinct inputs**. This is a detection probability conditional on exactly five failures. Zero observed failures does not prove that the bank contains fewer than five.

There are C(N, k) equally likely samples of k distinct cases from N. If B cases are bad, C(N − B, k) samples contain only good cases. Dividing the two gives the exact miss probability. This differs from a [binomial interval](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm) for independent draws from an ongoing population.

## Should a team oversample rare workflows?

Now divide the bank into 950 common and 50 rare cases. Choose 300 tests, sampling uniformly without replacement within each group. We checked every allocation of the 300 draws and every split of the five failing cases. That makes 306 combinations. The worst case is the largest miss probability over the six possible locations of the defects for each allocation.

| Rare cases selected | Miss if all five are common | Miss if all five are rare | Worst miss across all splits |
| ---: | ---: | ---: | ---: |
| 0 | 14.922% | 100% | 100% |
| 15 | 16.731% | 15.322% | 16.761% |
| 30 | 18.711% | 0.732% | 18.711% |
| 50 | 21.639% | 0% | 21.639% |

Fifteen rare cases minimizes the worst miss probability in this grid. If rare failures have much greater consequences, a team may reasonably select all 50. That solves a different decision problem.

## Adapt the design before running a model

Count distinct cases and repeated generations separately. Set common and rare bank sizes, an assumed defect count no larger than the smaller bank, and a draw budget in the allocation cell. The final demonstration retains the original 1,000-case baseline. Keep the release decision independent of tuning runs.

The model assumes perfect detection when a bad input is sampled. Repeated trials can be essential for stochastic failures. Correlated prompts, a fallible judge, changing builds and missing scenarios break this model. Use separate checks for those risks. These numbers say nothing about how many real production requests fail.

## Reproduce and cite

Open the notebook and run the cells in order. The default run writes [results.csv](results.csv). To check the saved output locally, run `python3 verify.py eval-coverage` from the repository root.

Wavect GmbH (2026). [*How many distinct AI evaluation cases do 300 calls really cover?*](https://github.com/wavect/research/blob/v1.1.0/studies/eval-coverage/README.md) Version 1.0. Include the input assumptions with the result.

[LLM evaluation budgets](https://wavect.io/blog/llm-evaluation-cost-roi-production/) · [All studies](../../README.md)
