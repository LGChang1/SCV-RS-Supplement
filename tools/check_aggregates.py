#!/usr/bin/env python3
"""Check the arithmetic of the SCV-RS aggregate tables using the standard library."""

import csv
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
STEP = Decimal("0.1")
HUNDRED = Decimal(100)

def read_table(name):
    with (DATA / (name + ".csv")).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))

def by(rows, key):
    return {row[key]: row for row in rows}

def tenth(value):
    return value.quantize(STEP, rounding=ROUND_HALF_UP)

def pct(numerator, denominator):
    return HUNDRED * Decimal(numerator) / Decimal(denominator)

def possible_single_run(score, count):
    estimate = int(Decimal(score) * Decimal(count) / HUNDRED)
    return any(tenth(pct(n, count)) == Decimal(score)
               for n in range(max(0, estimate - 1), min(count, estimate + 2) + 1))

def check():
    problems = []
    precision_notes = []
    checks = 0

    def require(ok, description):
        nonlocal checks
        checks += 1
        if not ok:
            problems.append(description)

    def same(left, right, description):
        require(Decimal(left) == Decimal(right), description)

    counts = by(read_table("condition_counts"), "dataset")
    scores = by(read_table("condition_pcsc"), "dataset")
    standard = by(read_table("segmentation_metrics"), "dataset")
    behavior = by(read_table("prediction_behavior"), "dataset")
    coverage = by(read_table("candidate_ceiling"), "dataset")

    def per_type(row, count, label):
        types = ["object", "position", "relation"]
        total = int(count["total_pairs"])
        weighted_sum = Decimal(0)
        for kind in types:
            n = int(count[kind + "_pairs"])
            value = row[kind + "_pct"]
            weighted_sum += Decimal(value) * n
            if not possible_single_run(value, n):
                precision_notes.append(f"{label}, {kind}: {value}% on {n} pairs")
        # Both the type-wise inputs and the reported overall are rounded to 0.1 pp.
        require(abs(weighted_sum / total - Decimal(row["overall_pct"])) <= STEP,
                f"{label}: weighted type scores inconsistent with overall PCSC")

    for ds, c in counts.items():
        total = int(c["total_pairs"])
        same(sum(int(c[k + "_pairs"]) for k in ["object", "position", "relation"]),
             total, ds + ": type totals")
        per_type(scores[ds], c, ds + " / SCV-RS")
        row = behavior[ds]
        same(row["all_pairs"], total, ds + ": pair count across tables")
        good = int(row["correct_original"])
        same(tenth(pct(good, total)), standard[ds]["Pr50_pct"], ds + ": original hit rate")
        same(sum(int(row[k]) for k in ["rejected", "switched", "retained"]), good, ds + ": edited outcomes")
        for k in ["rejected", "switched", "retained"]:
            same(tenth(pct(row[k], good)), row[k + "_pct_of_correct"], ds + ": " + k + " percentage")
        successful = int(row["rejected"]) + int(row["switched"])
        same(tenth(pct(successful, total)), scores[ds]["overall_pct"], ds + ": count-derived PCSC")
        cv = coverage[ds]
        oracle = Decimal(cv["oracle_recall_pct"])
        end = Decimal(cv["end_to_end_Pr50_pct"])
        same(tenth(oracle * Decimal(cv["conditional_Pr50_pct"]) / HUNDRED), end, ds + ": coverage product")
        same(HUNDRED - oracle, cv["no_valid_candidate_pct"], ds + ": missing-candidate errors")
        same(oracle - end, cv["valid_candidate_selection_failure_pct"], ds + ": covered errors")
        same(end, standard[ds]["Pr50_pct"], ds + ": end-to-end Pr@0.5")
        precision = [Decimal(standard[ds]["Pr" + str(t) + "_pct"]) for t in [50,60,70,80,90]]
        require(all(a >= b for a, b in zip(precision, precision[1:])), ds + ": precision threshold ordering")

    for row in read_table("condition_ablation"):
        per_type(row, counts["RRSIS-D"], "RRSIS-D / " + row["method"])

    for row in read_table("valid_alternatives"):
        name = row["method"]
        fields = ["correct_new", "retained_original", "other_wrong", "rejected"]
        same(sum(int(row[f]) for f in fields), row["queries"], name + ": valid-alternative counts")
        for f in fields:
            same(tenth(pct(row[f], row["queries"])), row[f + "_pct"], name + ": valid alternative " + f)

    for row in read_table("unseen_wording"):
        n = int(row["pairs"])
        a, b = int(row["standard_successes"]), int(row["paraphrase_successes"])
        require(n == 300 and 0 <= a <= n and 0 <= b <= n, row["method"] + ": wording counts")
        same(tenth(pct(a, n)), row["standard_pct"], row["method"] + ": conventional wording score")
        same(tenth(pct(b, n)), row["paraphrase_pct"], row["method"] + ": paraphrase score")
        same(tenth(pct(b - a, n)), row["change_pp"], row["method"] + ": paired wording difference")

    audit = read_table("audit_outcomes")
    total_audit = sum(int(row["pairs"]) for row in audit)
    same(total_audit, 300, "Audit sample total")
    same(tenth(pct(by(audit, "outcome")["Valid single-condition edit"]["pairs"], total_audit)), "97.0", "Audit validity")
    same(sum(int(row["queries"]) for row in read_table("impossible_queries")), 500, "Impossible query total")

    main = by(read_table("paper_main"), "method")
    variants = by(read_table("paper_ablation"), "variant")
    matched = {(r["method"], r["CF_supervision"]): r for r in read_table("matched_supervision")}
    for key in ["GSVA", "RAS", "RSRefSeg2"]:
        for field in ["Pr50_pct", "PCSC_pct", "IQR_pct"]:
            require(matched[key, "No"][field] == main[key][field], key + ": submitted scores")
    full = matched["SCV-RS", "Yes"]
    pcsc = Decimal(full["PCSC_pct"])
    same(pcsc - Decimal(variants["Holistic Verifier"]["PCSC_pct"]), "12.1", "Holistic verifier gap")
    same(pcsc - Decimal(matched["RAS", "Yes"]["PCSC_pct"]), "6.5", "Matched RAS gap")
    same(pcsc - Decimal(main["RAS"]["PCSC_pct"]), "14.7", "Original RAS gap")

    default_tau = by(read_table("threshold_sweep"), "threshold")["0.85"]
    cap = by(read_table("candidate_limit"), "cap")["100"]
    for field in ["PCSC_pct", "Pr50_pct", "IQR_pct"]:
        same(default_tau[field], full[field], "Default threshold " + field)
        same(by(read_table("encoders"), "variant")["SCV-RS"][field], full[field], "Four-encoder model " + field)
    for field in ["Pr50_pct", "PCSC_pct"]:
        same(cap[field], full[field], "Default candidate cap " + field)
    profile = {r["measure"]: r["value"] for r in read_table("efficiency")}
    same(Decimal(profile["Image preprocessing"]) + Decimal(profile["Query verification"]),
         profile["First end-to-end query"], "First-query latency")
    same(cap["cached_seconds_per_query"], profile["Additional cached query"], "Default cached-query time")
    runs = by(read_table("stability"), "variant")
    for variant in ["Holistic Verifier", "SCV-RS"]:
        same(runs[variant]["PCSC_mean_pct"], variants[variant]["PCSC_pct"], variant + ": mean PCSC")
        same(runs[variant]["Rel_PCSC_mean_pct"], variants[variant]["Rel_PCSC_pct"], variant + ": mean relation PCSC")
    print(f"{checks - len(problems)}/{checks} aggregate identities and numerical checks passed.")
    for problem in problems:
        print("MISMATCH  " + problem)
    if precision_notes:
        print("Reported percentages incompatible with a single equally weighted integer tally at the stated size:")
        for note in sorted(set(precision_notes)):
            print("  " + note)
        print("These entries are reported aggregate percentages.")
    return int(bool(problems))

if __name__ == "__main__":
    raise SystemExit(check())

