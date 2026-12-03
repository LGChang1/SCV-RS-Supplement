# SCV-RS | Supplementary results

**Structured Candidate Verification for Reliable Referring Remote Sensing Image Segmentation**  
ICASSP 2027 · Paper 11093

We thank the Area Chair and reviewers for their feedback. This supplement gathers the controlled comparisons, follow-up experiments and implementation details discussed in our response.

[Two-page AC reading guide (PDF)](AC-Reading-Guide.pdf) · [Find a reviewer’s question](REVIEW_INDEX.md) · [Metric definitions](METRICS.md) · [CSV index](data/README.md)

## Where to start

| Question | In the submitted paper | What the supplement adds |
| --- | --- | --- |
| **Does structured verification help when training data are held fixed?** | Table 2 on RRSIS-D compares the holistic and structured verifiers under the same CF supervision. PCSC rises from **53.8% to 65.9%**. | We document the shared controls and train three external baselines on the same CF examples. RAS reaches **59.4%**, compared with **65.9%** for SCV-RS. [Comparison and controls](experiments/01-fair-comparisons.md) |
| **When an edited query has a valid answer, does the model find it?** | Eq. (11) requires correct original localization and less than 0.5 IoU with that target after the edit. Correctness of an alternative requires a separate annotation. | On 300 cases with a verified alternative, SCV-RS selects the correct new target **177 times**, compared with **144** for RAS with matched CF. Both reject **66**. [Four possible outcomes](experiments/04-valid-alternatives.md) |
| **Did the last example in Figure 3 change two conditions at once?** | Section 3.1 defines a single-condition edit and reports **291/300** valid pairs in the manual audit. | Figure 3 presents **two independent edits** in one display. We show the object-only and relation-only changes on separate lines, give exact counts by edit type and test 300 human paraphrases. [Figure 3 and construction](experiments/06-data-and-figure-3.md) · [Paraphrases](experiments/05-unseen-wording.md) |

The **13.8–14.7-point** PCSC gain in Table 1 compares complete systems under their original training protocols. The **12.1-point** verifier difference and **6.5-point** matched-RAS difference above each refer to a specific RRSIS-D control. Each addresses a different question.

<img src="figures/matched-supervision.png" alt="RRSIS-D PCSC before and after matched CF training" width="740">

## All experiments

| Open the evidence | Question answered |
| --- | --- |
| [Fair comparisons](experiments/01-fair-comparisons.md) | What do counterfactual training and the verifier each contribute? |
| [Results by edit type](experiments/02-edit-types.md) | How often does the model respond to object, position and relation edits? |
| [Rejecting, switching and retaining](experiments/03-prediction-behavior.md) | After an edit, how often does the model reject or select a different mask? |
| [When a new target exists](experiments/04-valid-alternatives.md) | Does the model select the correct alternative? |
| [Human paraphrases](experiments/05-unseen-wording.md) | How sensitive are the results to the wording of a contradiction? |
| [Data construction and Figure 3](experiments/06-data-and-figure-3.md) | What changed in each pair, and how were the edits checked? |
| [Mask quality and candidate coverage](experiments/07-mask-quality.md) | How much error comes from mask proposals and how much from selection? |
| [Thresholds and impossible queries](experiments/08-thresholds.md) | How were rejection thresholds selected, and how do the scores vary? |
| [Visual encoder ablations](experiments/09-visual-encoders.md) | Which encoders run at inference and what changes when one is removed? |
| [Parser accuracy and fallback](experiments/10-parser.md) | How accurately does the rule-based parser recover the query structure? |
| [Compute and latency](experiments/11-efficiency.md) | What does the first query cost, and what can be reused? |
| [Training and implementation](experiments/12-implementation.md) | How are candidates, losses, features and reference pairs handled? |
| [Stability across runs](experiments/13-stability.md) | How large is the controlled verifier gap relative to the reported variation? |

## Data and checks

The CSV files contain the experimental scores and counts shown in the tables. Each experiment gives the evaluation set, metrics and relevant paper references. The accompanying script checks counts, percentages and results that appear in more than one table.

Run from the repository root with Python 3:

~~~sh
python3 tools/check_aggregates.py
~~~

[Data tables and units](data/README.md) · [How the checks work](tools/README.md)
