[Reading guide](../README.md) · [Reviewer index](../REVIEW_INDEX.md) · [Metric definitions](../METRICS.md)

# Compute and latency

**What does the first query cost, and what can be reused?**

Reviewers 1C89 · 1306.

## Runtime on an NVIDIA A100 80 GB

| Measure | Value | Unit or scope |
| --- | --- | --- |
| Total parameters | 15.0 | billion, approximate |
| Frozen parameters | 14.95 | billion, approximate |
| Trainable parameters | 50 | million, approximate |
| Trainable share | 0.33 | percent, approximate |
| Default candidate cap | 100 | masks per image |
| Mean effective candidate count | 84 | masks per image |
| First image-query FLOPs | 1.42 | trillion FLOPs, approximate |
| Cached additional-query FLOPs | 0.41 | trillion FLOPs, approximate |
| Inference peak memory | 41 | GB, approximate |
| LoRA training peak memory | 67 | GB, approximate |
| Test GPU | NVIDIA A100 80 GB | device |
| Image preprocessing | 0.63 | seconds per image |
| Query verification | 0.40 | seconds per query |
| First end-to-end query | 1.03 | seconds |
| Additional cached query | 0.40 | seconds |

[Download the CSV](../data/efficiency.csv)

For the first query on an image, candidate generation and frozen visual features take 0.63 s and query-specific verification takes 0.40 s, totaling 1.03 s. Further queries on the same cached image take about 0.40 s each. These measurements characterize SCV-RS on an NVIDIA A100 80 GB.

Only about 50 million parameters are trainable, approximately 0.33% of the 15.0 billion parameters in the full system. The frozen components still contribute to memory use and first-query computation. Peak memory is about 41 GB for inference and 67 GB for LoRA training.

[Candidate counts and latency at four caps](07-mask-quality.md) · [Training settings](12-implementation.md)

[Back to the reading guide](../README.md)
