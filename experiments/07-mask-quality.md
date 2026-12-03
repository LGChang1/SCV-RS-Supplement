[Reading guide](../README.md) · [Reviewer index](../REVIEW_INDEX.md) · [Metric definitions](../METRICS.md)

# Mask quality and candidate coverage

**How much error comes from mask proposals and how much from selection?**

Reviewers 1C89 · 1306 · 56A7.

## Standard segmentation

For a non-rejected query the model returns the selected SAM 3 mask directly (Sec. 2.1, Eq. 1). Its boundary receives no further refinement. Table 1 used Pr@0.5 for standard segmentation. We add mIoU, oIoU and four stricter thresholds on the original test queries.

| Dataset | mIoU | oIoU | Pr@0.5 | Pr@0.6 | Pr@0.7 | Pr@0.8 | Pr@0.9 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| RRSIS-D | 69.0 | 79.1 | 79.6 | 74.8 | 67.0 | 53.2 | 28.5 |
| RefSegRS | 75.6 | 82.8 | 86.7 | 82.6 | 75.8 | 62.1 | 36.2 |
| RISBench | 69.4 | 78.7 | 79.4 | 75.0 | 67.5 | 54.3 | 30.6 |

[Download the CSV](../data/segmentation_metrics.csv)

All entries are percentages. Pr@0.5 counts how many outputs cross one IoU threshold. mIoU averages the actual IoUs. oIoU pools pixel intersections and unions. For RRSIS-D, 79.6% reach 0.5 and 28.5% reach 0.9.

## How much error comes from missing a candidate?

| Dataset | Oracle recall (%) | Correct given coverage (%) | End-to-end Pr@0.5 (%) | Missing candidate (%) | Covered but unsuccessful (%) |
| --- | ---: | ---: | ---: | ---: | ---: |
| RRSIS-D | 92.4 | 86.1 | 79.6 | 7.6 | 12.8 |
| RefSegRS | 95.1 | 91.2 | 86.7 | 4.9 | 8.4 |
| RISBench | 92.0 | 86.3 | 79.4 | 8.0 | 12.6 |

[Download the CSV](../data/candidate_ceiling.csv)

Section 3.3 already reports coverage and accuracy conditional on coverage. A covered query has at least one candidate with IoU ≥ 0.5. On RRSIS-D, 92.4% of queries are covered and 86.1% of these receive a correct prediction, giving roughly 79.6% end-to-end. Of all queries, 7.6% lack a suitable candidate and 12.8% are covered but end unsuccessfully, including a possible rejection. This gives two distinct failure modes. It also explains why the observed 86.1% is a selection accuracy on covered queries, while the 92.4% coverage caps end-to-end Pr@0.5 with this pool.

RSRefSeg2 has 80.2% Pr@0.5 and 41.3% PCSC in the submitted RRSIS-D comparison. Good overlap on original queries can coexist with lower responsiveness to edits. These two scores alone do not establish why a particular baseline fails an edited example.

## Candidate-count sensitivity

| Maximum candidates | Oracle recall (%) | Pr@0.5 (%) | PCSC (%) | Cached time (s/query) |
| ---: | ---: | ---: | ---: | ---: |
| 25 | 82.1 | 71.2 | 59.1 | 0.30 |
| 50 | 89.0 | 77.0 | 63.8 | 0.34 |
| 100 | 92.4 | 79.6 | 65.9 | 0.40 |
| 150 | 93.0 | 79.8 | 66.1 | 0.48 |

[Download the CSV](../data/candidate_limit.csv)

Increasing the cap from 100 to 150 raises PCSC by 0.2 points and cached latency from 0.40 to 0.48 seconds per query. The default cap is 100. The measured average number of retained candidates is 84.

[Full computational profile](11-efficiency.md) · [Metric definitions](../METRICS.md)

[Back to the reading guide](../README.md)
