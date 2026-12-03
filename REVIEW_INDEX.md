# Reviewer questions and evidence

[Repository home](README.md) · [Two-page AC reading guide](AC-Reading-Guide.pdf)

Each entry points to the experiment or paper location that answers the question. “Submitted” identifies evidence already in the paper. “Additional” identifies results, counts or implementation details provided here. The last column states the extent of the available evidence.


## Reviewer 1C89

| Question | Submitted or additional evidence | Scope |
| --- | --- | --- |
| Fairness of candidate pools and training | Submitted Table 2 and additional [matched-supervision results](experiments/01-fair-comparisons.md) | The holistic comparison holds masks, backbone and supervision fixed. External baselines share CF examples under matched training and retain their own prediction mechanisms. |
| IQR eligibility and standard accuracy of RSRefSeg2 | [Rejection and calibration](experiments/08-thresholds.md) · [mask quality](experiments/07-mask-quality.md) | IQR covers methods evaluated with rejection. RSRefSeg2 has 80.2% Pr@0.5 and 41.3% PCSC on RRSIS-D under the submitted protocol. |
| Efficiency and candidate count | [A100 profile](experiments/11-efficiency.md) · [candidate cap sweep](experiments/07-mask-quality.md) | Parameters, FLOPs, memory, first and cached latency, and caps of 25–150. Other methods lack matched hardware timings here. |
| Sampling, loss weight, seeds and other possible negatives | [Training configuration](experiments/12-implementation.md) · [three-run results](experiments/13-stability.md) | The counterfactual loss penalizes a known-invalid target. Other candidates need additional labels to be used as negatives. |
| Splits, edit rules, audit and wording bias | Submitted Sec. 3.1 and [construction](experiments/06-data-and-figure-3.md) · [human paraphrases](experiments/05-unseen-wording.md) | The splits have separate source examples. The wording experiment covers familiar transformation families. |
| Proposal ceiling and selection failures | Submitted Sec. 3.3 and [error decomposition](experiments/07-mask-quality.md) | Coverage and conditional selection explain the end-to-end rate. Failure modes are quantified at dataset level. |
| Dataset citations and recent publication metadata | [Data sources by benchmark](data/README.md#benchmarks) | Benchmark names are mapped to the evaluations. Bibliographic metadata require a separate manuscript reference check. |

## Reviewer 0054

| Question | Submitted or additional evidence | Scope |
| --- | --- | --- |
| Finding a valid new target | [Full-set outcomes](experiments/03-prediction-behavior.md) · [300 valid alternatives](experiments/04-valid-alternatives.md) | Correct new target, retained original, other wrong target and rejection are counted separately on the annotated subset. |
| What is fixed in the holistic comparison? | Submitted Table 2 and [shared controls](experiments/01-fair-comparisons.md) | Same masks, encoders, backbone, pairs, schedule, loss weight and threshold-selection rule. |
| Are the last two lines of Figure 3 a pair? | [Two separate edits and a relation-only example](experiments/06-data-and-figure-3.md) | The display grouped two independent edits. The section spells out the changed words and the unchanged reference. |

## Reviewer 5D03

| Question | Submitted or additional evidence | Scope |
| --- | --- | --- |
| Rejecting an edit or selecting a valid alternative | Submitted Eqs. (1), (10), (11) and [alternative-target outcomes](experiments/04-valid-alternatives.md) | SCV-RS selects a valid new target on 177/300. Matched RAS does so on 144/300. Both reject 66. |
| Four visual encoders at inference and their contributions | [Individual encoder removals](experiments/09-visual-encoders.md) · [feature fusion](experiments/12-implementation.md) | All four contribute to the full configuration. The largest observed PCSC difference follows DINOv2 removal (3.8 points). |

## Reviewer 1306

| Question | Submitted or additional evidence | Scope |
| --- | --- | --- |
| CF training fairness and generalization | [Matched external baselines](experiments/01-fair-comparisons.md) · [human paraphrases](experiments/05-unseen-wording.md) | Both requested directions are examined. The generalization test changes wording within the same edit families. |
| Figure 3, single edits, rules and possible circularity | Submitted Sec. 3.1 and [examples and audit](experiments/06-data-and-figure-3.md) | Split-specific deterministic rules, geometry checks and a manual audit are described. The 97% audit is a sample estimate. |
| Does any change score? How often does the model select a new target? | [Eq. (11) and its denominator](METRICS.md) · [switch counts](experiments/03-prediction-behavior.md) · [target identity](experiments/04-valid-alternatives.md) | Both the original hit and an edited prediction below 0.5 IoU with the original target are required. An incorrect alternative can still pass the second condition. |
| IQR thresholds, operating curves and linear Figure 2 axis | [Threshold rule and SCV-RS sweep](experiments/08-thresholds.md) | All methods evaluated with rejection use the same validation criterion. Five numeric test thresholds are plotted for SCV-RS. Full baseline sweeps are unavailable. |
| Vicuna’s role and efficiency | [Features and output](experiments/12-implementation.md) · [resource profile](experiments/11-efficiency.md) | First and cached queries are distinguished. The reported hardware profile covers SCV-RS. |
| Boundary quality and stricter precision thresholds | [Standard segmentation](experiments/07-mask-quality.md) | SCV-RS mIoU, oIoU and Pr@0.5–0.9 are reported for all three benchmarks. |
| Lower relation accuracy without reference grounding | [Edit-specific ablations](experiments/02-edit-types.md) | 38.6%, 42.5% and 55.4% for no grounding, holistic and full verifiers. The ablation is on RRSIS-D. |
| Failed parses, impossible queries and Figure 1 | [Coverage and slot scores](experiments/10-parser.md) · [impossible queries](experiments/06-data-and-figure-3.md) · [four-step inference description](experiments/12-implementation.md) | Parser-only scores, 500 impossible-query categories, and a text walkthrough are provided. Failed-parse segmentation scores are unavailable. |

## Reviewer 56A7

| Question | Submitted or additional evidence | Scope |
| --- | --- | --- |
| Separating supervision gains from architectural gains | Submitted Table 2 and [controlled and matched comparisons](experiments/01-fair-comparisons.md) | 12.1 points at matched candidates/backbone/training. Matching the CF data for RAS leaves a 6.5-point gap. |
| Definition of reliability and difficulty by edit type | [PCSC and relation PCSC](METRICS.md) · [counts and scores](experiments/02-edit-types.md) · [alternative targets](experiments/04-valid-alternatives.md) | Exact type counts for each benchmark and an independently evaluated 300-query valid-alternative subset. |
| Final masks and coverage upper bound | Submitted Secs. 2.1 and 3.3 and [mask and coverage measures](experiments/07-mask-quality.md) | Direct candidate output, coverage, conditional selection and additional overlap metrics. |
| Test construction, vocabulary, split and impossible queries | [Generation and audit](experiments/06-data-and-figure-3.md) · [exact denominators](experiments/02-edit-types.md) | Rule examples, split provenance and impossible-query composition. A sample-ID manifest or complete rule vocabulary is outside these aggregate tables. |
| Parser inputs, LoRA, feature fusion, positives and self pairs | [Parser results](experiments/10-parser.md) · [implementation](experiments/12-implementation.md) | The six extracted slots plus the full query, supervision rules, fusion and training settings are specified. |
| Figure 2 split and threshold objective | [Calibration and test sweep](experiments/08-thresholds.md) | Validation determines the threshold. Figure 2 describes test-set sensitivity. |
| Figure 3, Pre. Rank and failure cases | [Two separately displayed edits](experiments/06-data-and-figure-3.md) · [initial ranking](experiments/12-implementation.md) · [failure decomposition](experiments/07-mask-quality.md) | Wording and ordering clarified. Missing proposals and selection failures are quantified; annotated predictions for individual failure images are unavailable. |

[Back to repository home](README.md)
