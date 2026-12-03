[Reading guide](../README.md) · [Reviewer index](../REVIEW_INDEX.md) · [Metric definitions](../METRICS.md)

# Training and implementation

**How are candidates, losses, features and reference pairs handled?**

Reviewers 1C89 · 0054 · 1306 · 56A7.

## From an image and query to an output

1. Compute image-only SAM 3 candidate masks and frozen visual features. The original and edited query share the same stored mask pool. The image-level stage passes candidate masks to the verifier.
2. Obtain each candidate’s visual features by mask-weighted pooling. Project the features into a common 512-dimensional space, normalize them and fuse them with a two-layer MLP.
3. Vicuna-13B with LoRA supplies text-condition representations and global multimodal context. For relational queries the verifier reasons over candidate–reference pairs. The implementation excludes a candidate paired with itself (i = j).
4. Score the candidates for the current query. Select the highest-scoring mask if its score reaches the chosen threshold, otherwise reject. A selected candidate is returned with its original SAM 3 boundary.

“Pre. Rank” denotes the ordering before structured verification, using candidate quality and holistic semantic similarity.

## Training choices that affect supervision

For the verification loss, use the IoU of each candidate against the annotated target. Candidates at or above 0.5 are eligible positives. Sample negatives below 0.3 and ignore the interval from 0.3 up to 0.5. The sampling ratio is 1:1. All candidates meeting the positive IoU rule are treated as positives for verification. For the counterfactual loss, take the highest-IoU positive as the original target.

The edit establishes that this target violates the edited expression. Other candidates have no target label from that edit alone and some may be correct alternatives. Eq. (10) therefore penalizes the known-invalid original target. The reported 1:1 ratio concerns candidate sampling. It does not specify how frequently edited queries were mixed into training batches.

## Configuration

| Setting | Value |
| --- | --- |
| Default maximum candidates | 100 |
| Positive candidate | IoU >= 0.5 |
| Negative candidate | IoU < 0.3 |
| Ignored interval | 0.3 <= IoU < 0.5 |
| Sampled positive to negative ratio | 1:1 |
| Counterfactual loss weight | 1.0 |
| Optimizer | AdamW |
| LoRA learning rate | 0.00002 |
| New-module learning rate | 0.0001 |
| Weight decay | 0.01 |
| Scheduler | Cosine decay |
| Warm-up | 5% |
| Global batch size | 16 |
| Epochs | 12 |
| Precision | BF16 |
| Gradient clipping | 1.0 |
| LoRA rank | 16 |
| LoRA alpha | 32 |
| LoRA dropout | 0.05 |
| LoRA target projections | q, k, v, o |
| Random seeds | 42, 123, 2027 |
| Visual projection width | 512 |
| Fusion | Normalize projected features and fuse using a two-layer MLP |
| Multiple positives for verification | All positive candidates |
| Positive candidate for counterfactual loss | Highest-IoU positive |
| Self pairs in relation aggregation | Exclude i = j |
| Threshold selection | Maximize validation PCSC subject to retaining at least 98% of maximum validation Pr@0.5 |
| Default SCV-RS threshold | 0.85 |

[Download the CSV](../data/training_settings.csv)

[Verifier controls](01-fair-comparisons.md) · [Rule-based parsing](10-parser.md) · [Threshold selection](08-thresholds.md)

[Back to the reading guide](../README.md)
