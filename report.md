# A/B test of a campus event registration page

## Setup
Version A is the current long form and version B a shorter one. Completion means the registration was submitted and confirmed. Each group has 200 independent eligible visitors. The data is synthetic. The test plan is in `analysis_plan.md`.

## Results
| Version | Visitors | Completions | Rate |
|---|---|---|---|
| A | 200 | 60 | 30.0% |
| B | 200 | 78 | 39.0% |

- **Absolute improvement:** +9.0 percentage points (39.0% - 30.0%).
- **Relative improvement:** +30.0% (9.0 / 30.0).
- **Statistical evidence:** z = 1.893, p = 0.0583, 95% CI -0.3 to +18.3 points.

## Interpretation
B did better in this sample, but p is above 0.05 and the interval includes zero, so the difference is not statistically significant. This does not show that the forms perform equally: the data is compatible with anything from a very slight loss to a large gain.

## Recommendation
Do not claim that B is better yet. Run a new test with about 437 visitors per group, fixed in advance. That estimate assumes true rates of 30% and 39%; a smaller true effect would need more visitors. Do not simply add visitors to this test until p drops below 0.05.
