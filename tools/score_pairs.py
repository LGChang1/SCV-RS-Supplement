#!/usr/bin/env python3
"""Score query pairs from precomputed overlaps with the original annotation."""
import argparse
import csv
import sys
from collections import Counter
from decimal import Decimal, InvalidOperation
from pathlib import Path

REQUIRED = {"dataset", "pair_id", "edit_type", "original_iou", "edited_iou", "edited_rejected"}
THRESHOLD = Decimal("0.5")

def overlap(value):
    value = Decimal(value)
    if not value.is_finite() or not 0 <= value <= 1:
        raise ValueError("IoUs must be finite numbers in [0, 1]")
    return value

def score(path):
    seen = set()
    groups = {}
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        missing = REQUIRED.difference(reader.fieldnames or [])
        if missing:
            raise ValueError("Missing input columns: " + ", ".join(sorted(missing)))
        for line, row in enumerate(reader, start=2):
            try:
                dataset, pid, kind = (row[f].strip() for f in ("dataset", "pair_id", "edit_type"))
                if not dataset or not pid or kind not in {"object", "position", "relation"}:
                    raise ValueError("A dataset, pair ID and valid edit type are required")
                if (dataset, pid) in seen:
                    raise ValueError("Repeated pair ID in this dataset")
                seen.add((dataset, pid))
                original = overlap(row["original_iou"])
                edited = overlap(row["edited_iou"])
                flag = row["edited_rejected"].strip()
                if flag not in {"0", "1"}:
                    raise ValueError("edited_rejected must be 0 or 1")
                if flag == "1" and edited != 0:
                    raise ValueError("A rejected output must have zero IoU with the original target")
            except (ValueError, InvalidOperation, TypeError, AttributeError) as exc:
                raise ValueError(f"Input row {line}: {exc}") from exc

            for key in [(dataset, "all"), (dataset, kind)]:
                c = groups.setdefault(key, Counter())
                c["pairs"] += 1
                if original >= THRESHOLD:
                    c["correct_original"] += 1
                    if edited >= THRESHOLD:
                        c["retained"] += 1
                    elif flag == "1":
                        c["rejected"] += 1
                    else:
                        c["switched"] += 1
    if not seen:
        raise ValueError("No query pairs in input")
    return groups

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pairs", type=Path, help="CSV with one query pair per row")
    query = parser.parse_args()
    try:
        groups = score(query.pairs)
    except (OSError, ValueError) as exc:
        parser.exit(2, str(exc) + "\n")
    writer = csv.writer(sys.stdout, lineterminator="\n")
    keys = ["pairs", "correct_original", "rejected", "switched", "retained"]
    writer.writerow(["dataset", "edit_type", *keys, "pcsc_pct"])
    for (dataset, kind), c in sorted(groups.items()):
        rate = 100 * Decimal(c["rejected"] + c["switched"]) / c["pairs"]
        writer.writerow([dataset, kind, *(c[k] for k in keys), f"{rate:.6f}"])

if __name__ == "__main__":
    main()

