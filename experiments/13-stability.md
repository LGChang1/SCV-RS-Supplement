[Reading guide](../README.md) · [Reviewer index](../REVIEW_INDEX.md) · [Metric definitions](../METRICS.md)

# Stability across runs

**How large is the controlled verifier gap relative to the reported variation?**

Reviewers 1C89 · 56A7.

Both verifier variants use the same three seeds (42, 123 and 2027). The table reports mean percentages and the ± values in percentage points on RRSIS-D.

| Variant | Pr@0.5 | PCSC | Relation PCSC | IQR |
| --- | ---: | ---: | ---: | ---: |
| Holistic Verifier | 78.9 ± 0.4 | 53.8 ± 0.6 | 42.5 ± 0.8 | 66.0 ± 0.9 |
| SCV-RS | 79.6 ± 0.3 | 65.9 ± 0.5 | 55.4 ± 0.7 | 78.2 ± 0.6 |

[Download means and spreads](../data/stability.csv)

The difference in mean PCSC is 12.1 percentage points. Across the three seeds, the PCSC gap exceeds 11 percentage points in each run.

[Matched controls](01-fair-comparisons.md) · [IQR across three runs for rejection-capable methods](08-thresholds.md)

[Back to the reading guide](../README.md)
