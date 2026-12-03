[Reading guide](../README.md) · [Reviewer index](../REVIEW_INDEX.md) · [Metric definitions](../METRICS.md)

# Thresholds and impossible queries

**How were rejection thresholds selected, and how do the scores vary?**

Reviewers 1C89 · 1306 · 56A7.

## Threshold selection

For SCV-RS and baselines evaluated with rejection, select the threshold that maximizes **validation PCSC** subject to retaining at least **98% of that method’s maximum validation Pr@0.5**. Fix the selected setting for the test set. The SCV-RS operating point is 0.85. A common rule can select different thresholds for different methods.

Figure 2 shows SCV-RS sensitivity on the **test set**. The figure below places the threshold values on a linear numerical axis. The test sweep describes the trade-off after threshold selection.

![RRSIS-D Pr@0.5, PCSC and IQR plotted at their true numerical threshold positions. The vertical marker is 0.85.](../figures/threshold-sweep.png)

| Threshold | Pr@0.5 (%) | PCSC (%) | IQR (%) |
| ---: | ---: | ---: | ---: |
| 0.70 | 81.2 | 58.6 | 54.9 |
| 0.80 | 80.3 | 64.7 | 70.8 |
| 0.85 | 79.6 | 65.9 | 78.2 |
| 0.90 | 78.8 | 66.1 | 84.6 |
| 0.95 | 77.5 | 64.0 | 90.3 |

[Download the CSV](../data/threshold_sweep.csv)

Raising the threshold from 0.70 to 0.95 increases IQR by 35.4 points and reduces Pr@0.5 by 3.7. The highest test PCSC among these five points is 66.1% at 0.90. The selected threshold comes from validation. At 0.85 the test PCSC is 65.9%.

## Rejection-capable baselines

The operating-point plot pairs Pr@0.5 on original queries with IQR on impossible queries. The five SCV-RS points come from the same threshold sweep. GSVA and RAS appear at their reported settings before and after matched counterfactual training. Only SCV-RS has a multi-threshold series in these data.

![Pr@0.5 against IQR for five SCV-RS thresholds and the original and matched-training operating points of GSVA and RAS.](../figures/pr-iqr-tradeoff.png)

| Method | Mean IQR (%) | Reported spread (pp) | Runs |
| --- | ---: | ---: | ---: |
| RIS-DMMI | 48.3 | 0.7 | 3 |
| GSVA | 61.5 | 0.7 | 3 |
| RAS | 59.6 | 0.6 | 3 |
| SCV-RS | 78.2 | 0.6 | 3 |

[Download the CSV](../data/iqr_runs.csv)

Each IQR evaluation uses the same 500 impossible queries on RRSIS-D. The table summarizes three runs for each method.

[Composition of the 500 queries](06-data-and-figure-3.md) · [Other three-run metrics](13-stability.md)

[Back to the reading guide](../README.md)
