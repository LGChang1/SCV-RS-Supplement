[Reading guide](../README.md) · [Reviewer index](../REVIEW_INDEX.md) · [Metric definitions](../METRICS.md)

# Parser accuracy and fallback

**How accurately does the rule-based parser recover the query structure?**

Reviewers 1306 · 56A7.

The rule-based parser extracts the subject object (OBJ), attributes (ATTR), position (POS), reference (REF), relation (REL) and comparison (COMP). The seventh input is the complete query context (CTX). Section 2.2 already describes the full-query path. It remains available to the verifier when a slot cannot be reliably extracted. A failed slot is disabled.

| Measure on 500 manually annotated queries | Score (%) |
| --- | ---: |
| Coverage | 98.6 |
| Active-slot macro-F1 | 97.1 |
| Exact structure accuracy | 93.8 |
| OBJ accuracy | 99.0 |
| ATTR accuracy | 96.8 |
| POS accuracy | 98.2 |
| REF accuracy | 94.6 |
| REL accuracy | 97.8 |
| COMP accuracy | 95.4 |

[Download the CSV](../data/parser.csv)

Coverage is 98.6% and exact structure accuracy is 93.8%. Exact accuracy requires the complete structure to match the annotation. Active-slot macro-F1 is 97.1%. Of the six reported extraction accuracies, the reference slot is lowest at 94.6%. CTX copies the original expression, so the six extraction scores and the retained context account for the seven inputs. The 500-query annotation experiment measures parsing. Downstream segmentation accuracy on just the failed parses would require a separate outcome breakdown.

[Back to the reading guide](../README.md)
