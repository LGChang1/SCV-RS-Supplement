[Reading guide](../README.md) · [Reviewer index](../REVIEW_INDEX.md) · [Metric definitions](../METRICS.md)

# Fair comparisons

**What do counterfactual training and the verifier each contribute?**

Reviewers 1C89 · 0054 · 1306 · 56A7.

## Three comparisons with different controls

| RRSIS-D comparison | PCSC | Difference | What the comparison measures |
| --- | --- | --- | --- |
| Original RAS → SCV-RS | 51.2% → 65.9% | +14.7 pp | Complete systems under their submitted training protocols (Table 1). |
| RAS with matched CF data → SCV-RS | 59.4% → 65.9% | +6.5 pp | External systems trained on the same counterfactual examples. Their architectures differ. |
| Holistic Verifier → SCV-RS | 53.8% → 65.9% | +12.1 pp | Verifier design with the candidate masks, backbone, CF data and training settings held fixed (Table 2). |

The manuscript reports a 13.8–14.7 percentage-point PCSC gain across three benchmarks for the complete system. Table 2 already contains the controlled Holistic Verifier comparison on RRSIS-D. We add external baselines trained on the same counterfactual (CF) examples to address the effect of supervision directly.

![RRSIS-D PCSC for external baselines with and without matched counterfactual training, and the holistic and structured verifiers under matched training.](../figures/matched-supervision.png)

## External baselines

| Method | CF training | Pr@0.5 (%) | PCSC (%) | IQR (%) | Source |
| --- | --- | ---: | ---: | ---: | --- |
| GSVA | No | 71.5 | 44.8 | 61.5 | Paper Table 1 |
| GSVA | Yes | 71.3 | 55.6 | 69.8 | Supplement |
| RAS | No | 76.8 | 51.2 | 59.6 | Paper Table 1 |
| RAS | Yes | 76.6 | 59.4 | 70.1 | Supplement |
| RSRefSeg2 | No | 80.2 | 41.3 | Not reported | Paper Table 1 |
| RSRefSeg2 | Yes | 79.9 | 53.0 | Not reported | Supplement |
| Holistic Verifier | Yes | 78.9 | 53.8 | 66.0 | Paper Table 2 |
| **SCV-RS** | **Yes** | **79.6** | **65.9** | **78.2** | **Paper Tables 1 and 2** |

[Download the CSV](../data/matched_supervision.csv)

Using the same CF training examples raises RAS by 8.2 points, GSVA by 10.8, and RSRefSeg2 by 11.7. SCV-RS retains a 6.5-point lead over the strongest of these matched baselines. Each external model uses its own architecture and output mechanism. A common SAM 3 candidate pool is a control in the **internal** Holistic Verifier experiment. IQR is reported for methods evaluated with a rejection decision. RSRefSeg2 has no reported IQR in either setting.

## Internal verifier control

| Component | Held fixed in both variants |
| --- | --- |
| Proposals | Same SAM 3 masks and same candidate count for a given image. |
| Image features | Same four frozen visual encoders. |
| Multimodal backbone | Same Vicuna-13B backbone and LoRA configuration. |
| Training data | Same original examples and counterfactual query pairs. |
| Objective and updates | Same counterfactual loss weight, optimizer, learning rates and training schedule. |
| Decision threshold | Same validation-based selection rule. |

The holistic model assigns each candidate a single query–candidate matching score. SCV-RS decomposes the query into conditions, combines their evidence adaptively and reasons about reference objects. The 12.1-point difference measures this bundle of verifier changes. Disabling CF learning in the full design also changes PCSC from 65.9% to 44.7% and IQR from 78.2% to 50.8%. These two ablations use different starting configurations, so their differences cannot be added to decompose the system gain.

[Submitted system results, selected rows](../data/paper_main.csv) · [Submitted component results, selected metrics](../data/paper_ablation.csv) · [Training settings](12-implementation.md) · [Three-run results](13-stability.md)

[Back to the reading guide](../README.md)
