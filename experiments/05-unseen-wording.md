[Reading guide](../README.md) · [Reviewer index](../REVIEW_INDEX.md) · [Metric definitions](../METRICS.md)

# Human paraphrases

**How sensitive are the results to the wording of a contradiction?**

Reviewers 1C89 · 1306 · 56A7.

We evaluated conventional expressions and human paraphrases of the same 300 counterfactual cases. Each rewrite preserves the meaning and the single edited condition, using wording outside the training templates. The two columns below therefore compare the wording on the same cases. They use a smaller evaluation set than the full RRSIS-D comparison.

| Method | Conventional PCSC (%) | Human-paraphrased PCSC (%) | Change (pp) |
| --- | ---: | ---: | ---: |
| GSVA + CF | 56.0 (168/300) | 51.0 (153/300) | −5.0 |
| RAS + CF | 60.0 (180/300) | 55.3 (166/300) | −4.7 |
| Holistic Verifier | 54.3 (163/300) | 49.7 (149/300) | −4.7 |
| **SCV-RS** | **66.7 (200/300)** | **62.3 (187/300)** | **−4.3** |

[Download the CSV](../data/unseen_wording.csv)

SCV-RS achieves **62.3% PCSC** with human paraphrases and **66.7%** with conventional wording. The edits and their underlying conditions are the same in both versions.

Each PCSC value is computed over the same 300 cases. The change is computed from the unrounded rates and then rounded to one decimal place. For SCV-RS, the difference of 13 successful pairs is **4.3 percentage points**.

[Back to the reading guide](../README.md)
