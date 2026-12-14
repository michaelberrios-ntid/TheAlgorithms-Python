# How to Run Performance Tests

From the repository root, add `tabulate` with uv before running the tests.

```bash
uv add tabulate
```

## How to run search algorithm comparison tests
1. Open `searches/tests/compare_searches.py`
2. From the repository root, run `uv run --group test python -m searches.tests.compare_searches`.

## How to run sorting algorithm comparison tests
1. Open `sorts/tests/compare_sorts.py`
2. From the repository root, run `uv run --group test python -m sorts.tests.compare_sorts`.
