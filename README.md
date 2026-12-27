# Data Quality Framework

> Portfolio project by Naresh Pooskuri, Data Engineer. Built with sample data to demonstrate production-style data engineering patterns.

## Problem

Bad data — duplicates, null keys, out-of-range amounts, unexpected categories — silently corrupts downstream analytics if pipelines do not validate inputs.

## Solution

A lightweight, Great Expectations-style framework runs declarative expectation suites (row count, not-null, uniqueness, value range, allowed values) against CSV data, reports PASS/FAIL per check, and exits non-zero on failure so CI can gate pipelines. GitHub Actions runs tests and checks on every push.

## Architecture

```mermaid
flowchart LR
    A[CSV data] --> B[Expectation suite JSON]
    B --> C[src/check.py]
    C --> D{PASS/FAIL report}
    D --> E[CI gate]
```

## Tech Stack

Python, Great Expectations concepts, GitHub Actions, pytest

## How to Run

```bash
python src/check.py data/orders.csv suites/orders_suite.json
python src/check.py data/orders_bad.csv suites/orders_suite.json  # expected to fail
pytest
```

## Sample Output

```text
PASS row_count None - row_count=4
PASS not_null order_id - order_id nulls=0
PASS unique order_id - order_id duplicates=[]
PASS value_between amount - amount range check 0..10000
PASS values_in_set region - region unexpected=[]
```

## Author

Naresh Pooskuri — Data Engineer

- GitHub: https://github.com/nareshpooskuri
- LinkedIn: https://linkedin.com/in/naresh-pooskuri-202357200
