[Reading guide](../README.md) · [Reviewer index](../REVIEW_INDEX.md) · [Metric definitions](../METRICS.md)

# Data construction and Figure 3

**What changed in each pair, and how were the edits checked?**

Reviewers 1C89 · 0054 · 1306 · 56A7.

## Source splits and edit rules

Counterfactuals are generated separately within each official split. Training queries come from training images and annotations, validation queries from validation data, and test queries from test data. Images and queries are disjoint across splits. The same transformation families are used across splits. This tests generalization to new examples within those families. The separate paraphrase experiment changes the wording.

The generator uses deterministic rules and a vocabulary. Each evaluated edit is designed to replace one decisive condition and make the original target fail it. The image, original target annotation and candidate pool stay fixed. Spatial edits are checked against mask geometry. The noun being replaced identifies an object edit. Category identity also requires semantic information.

| Edit | What changes | What stays fixed |
| --- | --- | --- |
| Object | Replace the subject category noun, e.g. baseball field → tennis court. | Image position, relation and reference description. |
| Position | Swap a position term, e.g. left/right, upper/lower or center/boundary. | Subject identity and relational description. |
| Relation | Swap a relation, e.g. left/right, above/below, inside/outside or near/far. | Subject category and reference description. |

The test sets contain 3,481, 1,817 and 16,159 retained pairs on RRSIS-D, RefSegRS and RISBench, respectively. The counts by dataset and edit type are available in [the pair-count table](../data/condition_counts.csv).

## How to read the last examples in Figure 3

Figure 3 put two independent edits together to save space. Read each edit against its own original wording. Reading the two displayed lines as a single before-and-after pair makes both the object and the relation appear to change. The quantitative tests evaluated each edit separately. The two edits were never counted as a single combined edit.

| Edit shown separately | Subject | Relation | Reference |
| --- | --- | --- | --- |
| Object only | **baseball field → tennis court** | on the right of | the baseball field on the left |
| Relation only | baseball field | **on the right of → on the left of** | the baseball field on the left |

For example, in the relation-only edit, “a baseball field on the **right** of the baseball field on the left” becomes “a baseball field on the **left** of the baseball field on the left.” The noun and the reference phrase stay the same.

## Manual audit reported in Section 3.1

| Audit outcome | Pairs |
| --- | ---: |
| Valid single-condition edit | 291 |
| Ambiguous reference object | 4 |
| Unclear geometric boundary | 3 |
| Unnatural expression | 2 |

[Download the CSV](../data/audit_outcomes.csv)

291 of 300 audited pairs passed (97.0%). The other nine had the issues listed above. The sampled audit estimates edit validity. It cannot establish that every generated edit is unambiguous.

## Impossible queries for IQR

| Why the query has no valid answer | Queries |
| --- | ---: |
| Absent object condition | 200 |
| Impossible position condition | 150 |
| Impossible relation condition | 150 |

[Download the CSV](../data/impossible_queries.csv)

The RRSIS-D subset contains 500 queries for which no object in the image satisfies all stated conditions. An edit that invalidates the original target can still have a valid alternative. Only globally unanswerable queries belong in the IQR denominator.

[Human paraphrases](05-unseen-wording.md) · [How PCSC and IQR use different annotations](../METRICS.md)

[Back to the reading guide](../README.md)
