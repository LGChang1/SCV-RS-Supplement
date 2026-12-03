[Reading guide](../README.md) · [Reviewer index](../REVIEW_INDEX.md) · [Metric definitions](../METRICS.md)

# Rejecting, switching and retaining

**After an edit, how often does the model reject or select a different mask?**

Reviewers 0054 · 5D03 · 1306 · 56A7.

Section 3.1 and Eq. (11) score a pair only when the original query localizes its target and the edited output falls below 0.5 IoU with that original target. Changing the mask ID can leave the overlap above 0.5. A rejection and a switch to an incorrect object can both pass the edited-query condition. The separate experiment on valid alternatives checks the identity of the new target.

## SCV-RS behavior after the original target was found

| Dataset | All pairs | Original correct | Rejected | Switched away | Retained original |
| --- | ---: | ---: | ---: | ---: | ---: |
| RRSIS-D | 3,481 | 2,771 | 1,247 (45.0%) | 1,047 (37.8%) | 477 (17.2%) |
| RefSegRS | 1,817 | 1,575 | 599 (38.0%) | 642 (40.8%) | 334 (21.2%) |
| RISBench | 16,159 | 12,830 | 5,645 (44.0%) | 4,616 (36.0%) | 2,569 (20.0%) |

[Download the counts and percentages](../data/prediction_behavior.csv)

The percentages in the last three columns divide by **original correct**. “Switched away” is a nonempty prediction below 0.5 IoU with the original ground truth in the PCSC decomposition. “Retained original” includes an output that still meets that overlap threshold. Rejection returns an empty output.

## Reconstructing PCSC

| Dataset | Rejected + switched | All pairs | Reconstructed PCSC |
| --- | ---: | ---: | ---: |
| RRSIS-D | 2,294 | 3,481 | 65.9% |
| RefSegRS | 1,241 | 1,817 | 68.3% |
| RISBench | 10,261 | 16,159 | 63.5% |

On RRSIS-D, 1,047 of 2,294 successful pairs ended with a different nonempty mask. Whether that mask answers the edited query requires an identified alternative target.

[Outcomes on the 300 queries with valid alternatives](04-valid-alternatives.md) · [Metric definitions and denominators](../METRICS.md)

[Back to the reading guide](../README.md)
