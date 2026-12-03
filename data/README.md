# Data tables

[Repository home](../README.md) · [Metric definitions](../METRICS.md)

CSV files are UTF-8 with a header and one observation per row. Each linked experiment describes its evaluation set, controls and units.

| CSV file | Contents | Interpretation |
| --- | --- | --- |
| [paper_main.csv](paper_main.csv) | System comparison from submitted Table 1 (RRSIS-D excerpt) | [Read experiment](../experiments/01-fair-comparisons.md) |
| [paper_ablation.csv](paper_ablation.csv) | Submitted component ablations | [Read experiment](../experiments/01-fair-comparisons.md) |
| [matched_supervision.csv](matched_supervision.csv) | External baselines with matched counterfactual training | [Read experiment](../experiments/01-fair-comparisons.md) |
| [condition_counts.csv](condition_counts.csv) | Number of test pairs by edit | [Read experiment](../experiments/02-edit-types.md) |
| [condition_pcsc.csv](condition_pcsc.csv) | SCV-RS paired consistency by edit type | [Read experiment](../experiments/02-edit-types.md) |
| [condition_ablation.csv](condition_ablation.csv) | RRSIS-D component and baseline results by edit type | [Read experiment](../experiments/02-edit-types.md) |
| [prediction_behavior.csv](prediction_behavior.csv) | Outputs after an edit when the original prediction is correct | [Read experiment](../experiments/03-prediction-behavior.md) |
| [valid_alternatives.csv](valid_alternatives.csv) | Prediction outcomes on 300 queries with valid alternatives | [Read experiment](../experiments/04-valid-alternatives.md) |
| [unseen_wording.csv](unseen_wording.csv) | Paired evaluation on 300 human paraphrases | [Read experiment](../experiments/05-unseen-wording.md) |
| [audit_outcomes.csv](audit_outcomes.csv) | Manual audit of counterfactual pair construction | [Read experiment](../experiments/06-data-and-figure-3.md) |
| [impossible_queries.csv](impossible_queries.csv) | Composition of the RRSIS-D impossible-query set | [Read experiment](../experiments/06-data-and-figure-3.md) |
| [segmentation_metrics.csv](segmentation_metrics.csv) | Standard segmentation on original queries | [Read experiment](../experiments/07-mask-quality.md) |
| [candidate_ceiling.csv](candidate_ceiling.csv) | Coverage, selection and end-to-end outcomes | [Read experiment](../experiments/07-mask-quality.md) |
| [candidate_limit.csv](candidate_limit.csv) | Candidate-cap sensitivity | [Read experiment](../experiments/07-mask-quality.md) |
| [threshold_sweep.csv](threshold_sweep.csv) | SCV-RS operating points | [Read experiment](../experiments/08-thresholds.md) |
| [iqr_runs.csv](iqr_runs.csv) | IQR across three runs | [Read experiment](../experiments/08-thresholds.md) |
| [encoders.csv](encoders.csv) | Individual visual-encoder removal | [Read experiment](../experiments/09-visual-encoders.md) |
| [parser.csv](parser.csv) | Parser performance on manually annotated queries | [Read experiment](../experiments/10-parser.md) |
| [efficiency.csv](efficiency.csv) | Computational profile of SCV-RS | [Read experiment](../experiments/11-efficiency.md) |
| [training_settings.csv](training_settings.csv) | Training and inference settings | [Read experiment](../experiments/12-implementation.md) |
| [stability.csv](stability.csv) | Three-run stability on RRSIS-D | [Read experiment](../experiments/13-stability.md) |

## Benchmarks

| Dataset | Evaluations in this supplement |
| --- | --- |
| RRSIS-D | Standard masks, paired reliability, impossible queries, matched baselines, primary ablations and threshold sensitivity. |
| RefSegRS | Standard masks, paired reliability, prediction behavior and candidate coverage. |
| RISBench | Standard masks, paired reliability, prediction behavior and candidate coverage. |

## Fields and units

| Field or suffix | Meaning |
| --- | --- |
| pct | Percentage on the 0–100 scale. |
| pp / spread / dispersion | Differences or reported ± spreads in percentage points. |
| Pr50 to Pr90 | Pr@0.5 through Pr@0.9. Column names use integer threshold labels. |
| CF_supervision | Whether the reported setting uses the SCV-RS counterfactual training examples. |
| origin | Source of that row in the controlled comparison. |
| rejected / switched / retained | Counts conditional on a correct original prediction in prediction_behavior.csv. |
| correct_new / retained_original / other_wrong / rejected | Four outcomes across all selected queries in valid_alternatives.csv. |
| aggregation_note | Counting or reporting detail for the corresponding condition score. |
| seconds_per_query | Elapsed seconds for each additional query with cached image data. |
| NR | A score was not reported for this model or setting. |

The aggregate checker uses only the included CSV files. [Run and interpret the checks](../tools/README.md)
