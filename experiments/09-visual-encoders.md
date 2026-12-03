[Reading guide](../README.md) · [Reviewer index](../REVIEW_INDEX.md) · [Metric definitions](../METRICS.md)

# Visual encoder ablations

**Which encoders run at inference and what changes when one is removed?**

Reviewers 1C89 · 5D03 · 1306.

The full model uses CLIP, SigLIP, ConvNeXt-CLIP and DINOv2 at inference. Their weights are frozen. Query-independent visual features can be computed once per image and reused across queries. We evaluated four variants, each omitting one encoder.

| RRSIS-D variant | Pr@0.5 (%) | PCSC (%) | Relation PCSC (%) | IQR (%) |
| --- | ---: | ---: | ---: | ---: |
| Without CLIP | 78.6 | 62.8 | 52.5 | 75.4 |
| Without SigLIP | 79.0 | 64.2 | 54.0 | 76.8 |
| Without ConvNeXt-CLIP | 79.1 | 64.6 | 54.4 | 77.0 |
| Without DINOv2 | 78.3 | 62.1 | 51.7 | 74.9 |
| **SCV-RS** | **79.6** | **65.9** | **55.4** | **78.2** |

[Download the CSV](../data/encoders.csv)

The PCSC differences from the full model are 3.1 points for CLIP, 1.7 for SigLIP, 1.3 for ConvNeXt-CLIP and 3.8 for DINOv2. The largest observed difference follows DINOv2 removal, which also changes relation PCSC from 55.4% to 51.7%. Each number measures one removal in the presence of the other three encoders. The table reports the overall result of each variant. Summing these gaps would not estimate a four-encoder contribution.

[Feature fusion and Vicuna’s role](12-implementation.md) · [First and cached inference times](11-efficiency.md)

[Back to the reading guide](../README.md)
