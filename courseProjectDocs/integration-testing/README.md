## Running Integration Tests

```bash
uv run --group test python -m pytest \
 integration_tests/test_merge_sort_binary_search.py \
 integration_tests/test_bucket_sort_smallest_range.py
 -v 
```