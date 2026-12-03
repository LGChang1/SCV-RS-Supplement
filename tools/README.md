# Working with the data

[Repository home](../README.md) · [CSV index](../data/README.md)

## Check the reported aggregate data

From the repository root:

~~~sh
python3 tools/check_aggregates.py
~~~

The checker uses the Python standard library. It verifies denominators, conditional percentages, reconstructed PCSC, candidate coverage, counts on the valid-alternative subset, operating-point values, all three headline differences and other cross-table identities. It also identifies rates whose displayed precision cannot be obtained from one unweighted integer tally of the stated size. A rounding-granularity note leaves the original reported number intact. A failed numerical identity returns a nonzero exit status.

## Rebuild the figures

With Matplotlib installed, run:

~~~sh
python3 tools/plot_results.py
~~~

This reads the CSV files and regenerates the PNG figures for matched supervision, valid alternatives, threshold sensitivity and the Pr@0.5–IQR trade-off. Graphs are rendered without a display server.

## Compute PCSC on paired outputs

For users with their own pair-level predictions, the scoring script consumes the following CSV fields. A single input file represents one model and one run.

| Field | Required content |
| --- | --- |
| dataset | Benchmark name. |
| pair_id | Unique pair ID within that benchmark. |
| edit_type | object, position or relation. |
| original_iou | IoU of the original-query output with the original target, on [0, 1]. |
| edited_iou | IoU of the edited-query output with that same original target, on [0, 1]. Use zero for a rejection. |
| edited_rejected | 1 for an empty rejected prediction, 0 for a nonempty mask. |

~~~sh
python3 tools/score_pairs.py pairs.csv
~~~

The output gives the pair count, the number of correct original selections, the three edited-query outcome counts and PCSC for each edit type and the full dataset. The PCSC denominator is the number of evaluated pairs.
