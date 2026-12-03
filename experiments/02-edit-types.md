[Reading guide](../README.md) · [Reviewer index](../REVIEW_INDEX.md) · [Metric definitions](../METRICS.md)

# Results by edit type

**How often does the model respond to object, position and relation edits?**

Reviewers 1306 · 56A7.

## Test pairs

| Dataset | Object | Position | Relation | All pairs |
| --- | ---: | ---: | ---: | ---: |
| RRSIS-D | 1567 | 1044 | 870 | 3481 |
| RefSegRS | 818 | 545 | 454 | 1817 |
| RISBench | 7272 | 4848 | 4039 | 16159 |

[Download the CSV](../data/condition_counts.csv)

Across the three datasets there are 21,457 retained pairs. Object edits account for 9,657, position edits for 6,437 and relation edits for 5,363. Each percentage below uses the pairs of its own type. The overall score weights types by their pair counts.

## SCV-RS on each benchmark

| Dataset | Object PCSC (%) | Position PCSC (%) | Relation PCSC (%) | Overall PCSC (%) |
| --- | ---: | ---: | ---: | ---: |
| RRSIS-D | 71.0 | 67.0 | 55.4 | 65.9 |
| RefSegRS | 73.8 | 69.7 | 56.6 | 68.3 |
| RISBench | 68.8 | 64.3 | 53.0 | 63.5 |

[Download the CSV](../data/condition_pcsc.csv)

## RRSIS-D baselines and ablations

| Method | Object PCSC (%) | Position PCSC (%) | Relation PCSC (%) | Overall PCSC (%) |
| --- | ---: | ---: | ---: | ---: |
| GSVA | 49.6 | 46.0 | 34.8 | 44.8 |
| Holistic Verifier | 59.3 | 55.0 | 42.5 | 53.8 |
| Without reference grounding | 70.8 | 67.7 | 38.6 | 61.8 |
| Uniform fusion | 65.3 | 62.7 | 50.7 | 60.9 |
| Without CF learning | 51.2 | 47.5 | 29.8 | 44.7 |
| **SCV-RS** | **71.0** | **67.0** | **55.4** | **65.9** |

[Download the CSV](../data/condition_ablation.csv)

Relation edits give the lowest SCV-RS PCSC on all three datasets. On RRSIS-D, removing reference grounding reduces relation PCSC from 55.4% to 38.6%, a 16.8-point drop. Object and position scores change by −0.2 and +0.7 points, respectively. This explains how the overall score can remain at 61.8% with a much larger drop on relations. The holistic model reaches 42.5% on relations. It directly scores the full expression, while the structured variant without reference grounding has lost its explicit comparison with a reference. The ordering of these two variants alone does not establish a causal mechanism.

For each edit type, PCSC uses the number of pairs in that subset. Overall PCSC uses all test pairs. RefSegRS contributes 257 successful relation pairs out of 454. The original and matched-supervision RAS overall scores are shown in the [system comparison](01-fair-comparisons.md).

[Back to the reading guide](../README.md)
