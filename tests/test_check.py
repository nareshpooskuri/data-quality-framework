import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from check import run_checks

SUITE = [
    {"type": "row_count", "min": 1, "max": 10},
    {"type": "not_null", "column": "customer_id"},
    {"type": "unique", "column": "order_id"},
    {"type": "value_between", "column": "amount", "min": 0, "max": 10000},
    {"type": "values_in_set", "column": "region", "allowed": ["West", "East"]},
]


def test_good_data_passes():
    rows = [{"order_id": "1", "customer_id": "101", "region": "West", "amount": "10"}]
    assert all(r["passed"] for r in run_checks(rows, SUITE))


def test_bad_data_fails():
    rows = [
        {"order_id": "1", "customer_id": "", "region": "Atlantis", "amount": "-5"},
        {"order_id": "1", "customer_id": "102", "region": "East", "amount": "10"},
    ]
    results = run_checks(rows, SUITE)
    assert not all(r["passed"] for r in results)
