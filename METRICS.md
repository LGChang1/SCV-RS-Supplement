# Metrics and denominators

[Repository home](README.md) · [Reviewer index](REVIEW_INDEX.md)

## How a pair earns PCSC credit

Let $G_i$ be the original target mask for image $i$. Let $P_i^+$ and $P_i^-$ be the predictions under the original and edited queries on the same image and candidate pool. Treat rejection as an empty mask with zero IoU against the nonempty original target. For $K$ evaluated pairs, Eq. (11) gives

$$
\mathrm{PCSC}=\frac{100}{K}\sum_{i=1}^K
\mathbf{1}[\mathrm{IoU}(P_i^+,G_i)\geq 0.5]\,
\mathbf{1}[\mathrm{IoU}(P_i^-,G_i)<0.5].
$$

Both conditions must hold. A change from 0.82 to 0.64 IoU with the original target does not earn credit. A change from 0.82 to 0.23 does. If the edited mask belongs to a wrong object, it can still satisfy the second condition. A separate annotation is needed to judge its identity. **Relation PCSC** applies the identical formula only to the relation-edit pairs, with their own count as the denominator.

## Which population does each reported value describe?

| Quantity | Numerator or calculation | Denominator or population |
| --- | --- | --- |
| Pr@t | Outputs with IoU ≥ t against the annotated target | All original test queries of the benchmark |
| mIoU | Sum of the per-query IoUs | Number of original test queries |
| oIoU | Sum of intersection pixels over original queries | Sum of union pixels over those queries |
| PCSC | Number of pairs satisfying both terms above | All retained counterfactual pairs in the stated set |
| Object / position / relation PCSC | Successful pairs of the indicated edit type | Retained pairs of that type |
| Rejected / switched / retained after an edit | Count of each edited-query outcome | Pairs where the original query was localized correctly |
| Correct new target rate | Edited outputs judged to select a valid new target | 300 manually verified cases with a valid alternative |
| Non-rejection on the valid-alternative subset | Nonempty answers, including wrong ones | Same 300 valid-alternative cases |
| IQR | Globally impossible queries receiving a rejection | 500 verified impossible queries in RRSIS-D |
| OracleRecall@0.5 | Queries with at least one proposal at IoU ≥ 0.5 | All original queries of the benchmark |
| Conditional Pr@0.5 | Correct final selections | Original queries with at least one suitable proposal |

**A concrete denominator check.** On RRSIS-D, 1,247 rejections plus 1,047 nonempty switches yield 2,294 successful pairs, or 65.9% of 3,481 pairs. Among the 2,771 originally correct queries, the same 1,247 rejections correspond to 45.0%. Both percentages use the same observations for different questions.

## Reading the tables

- Percentages use a 0–100 scale. A difference between percentage scores is given in percentage points (pp).
- A missing IQR is marked “Not reported” in the reading tables and “NR” in CSV. An unreported score has no numerical value.
- The original-pair audit, valid-alternative study and paraphrase study each contain 300 cases. Each has its own selection criterion. The 500-query parser study and 500 impossible queries also have different purposes. No cross-study overlap or disjointness is assumed.
- Three-run means and reported ± spreads are explicitly identified where supplied. A rounded percentage by itself does not identify an integer hit count or a dispersion estimator.

[Counts and behavior](experiments/03-prediction-behavior.md) · [Valid alternative outcomes](experiments/04-valid-alternatives.md)
