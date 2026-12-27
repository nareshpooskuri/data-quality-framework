"""Lightweight data quality framework (Great Expectations-style suites)."""
import csv
import json
import sys
from collections import Counter


def run_checks(rows, expectations):
    results = []
    for exp in expectations:
        kind = exp["type"]
        column = exp.get("column")
        values = [r[column] for r in rows] if column else []
        if kind == "row_count":
            passed = exp["min"] <= len(rows) <= exp.get("max", len(rows))
            detail = f"row_count={len(rows)}"
        elif kind == "not_null":
            bad = sum(1 for v in values if v in ("", None))
            passed, detail = bad == 0, f"{column} nulls={bad}"
        elif kind == "unique":
            dupes = [v for v, c in Counter(values).items() if c > 1]
            passed, detail = not dupes, f"{column} duplicates={dupes}"
        elif kind == "value_between":
            nums = [float(v) for v in values if v not in ("", None)]
            passed = all(exp["min"] <= n <= exp["max"] for n in nums)
            detail = f"{column} range check {exp['min']}..{exp['max']}"
        elif kind == "values_in_set":
            bad = sorted(set(values) - set(exp["allowed"]))
            passed, detail = not bad, f"{column} unexpected={bad}"
        else:
            raise ValueError(f"Unknown expectation: {kind}")
        results.append({"expectation": kind, "column": column, "passed": passed, "detail": detail})
    return results


if __name__ == "__main__":
    data_path = sys.argv[1] if len(sys.argv) > 1 else "data/orders.csv"
    suite_path = sys.argv[2] if len(sys.argv) > 2 else "suites/orders_suite.json"
    with open(data_path, newline="") as fh:
        rows = list(csv.DictReader(fh))
    with open(suite_path) as fh:
        suite = json.load(fh)
    results = run_checks(rows, suite["expectations"])
    for r in results:
        print(("PASS" if r["passed"] else "FAIL"), r["expectation"], r["column"], "-", r["detail"])
    raise SystemExit(0 if all(r["passed"] for r in results) else 1)
