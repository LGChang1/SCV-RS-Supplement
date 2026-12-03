[Reading guide](../README.md) · [Reviewer index](../REVIEW_INDEX.md) · [Metric definitions](../METRICS.md)

# When a new target exists

**Does the model select the correct alternative?**

Reviewers 0054 · 5D03 · 1306 · 56A7.

We manually identified 300 edited queries for which a valid alternative target exists, with 100 object, 100 position and 100 relation edits. Each method was evaluated on the same 300 cases. The four outcomes below account for every query.

| Method | Correct new target | Retained original | Other wrong target | Rejected |
| --- | ---: | ---: | ---: | ---: |
| Holistic Verifier | 126 (42.0%) | 69 (23.0%) | 36 (12.0%) | 69 (23.0%) |
| RAS + CF | 144 (48.0%) | 57 (19.0%) | 33 (11.0%) | 66 (22.0%) |
| SCV-RS | 177 (59.0%) | 36 (12.0%) | 21 (7.0%) | 66 (22.0%) |

[Download counts and percentages](../data/valid_alternatives.csv)

![Prediction outcomes for 300 edited queries with a valid alternative for all three methods.](../figures/alternative-outcomes.png)

SCV-RS selected the correct new target 177 times, compared with 144 for RAS given the same CF supervision. Both rejected 66 queries. The 33 additional correct selections correspond to an 11.0 percentage-point difference on this subset. The two methods each returned a mask on 234/300 queries (78.0%). Equal rejection counts do not identify whether the same queries were rejected.

Eq. (1) scores all candidate masks against the edited query and allows rejection below the validation-selected threshold. The counterfactual loss in Eq. (10) penalizes the original target, which is known to violate the edit. Other candidates can remain eligible. On these 300 cases a correct new target is measured directly. The experiment does not estimate how often a valid alternative exists among all edited test queries.

[Back to the reading guide](../README.md)
