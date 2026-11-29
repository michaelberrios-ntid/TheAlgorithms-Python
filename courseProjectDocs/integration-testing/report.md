# Integration Testing
**author**: Michael berrios

## Rationale
Merge Sort and Binary Search were selected for integration testing because of their complementary functionalities. Binary Search requires a collection sorted in ascending order as a precondition for succesful execution. Merge Sort fulfills this precondition by producing a sorted collection. 

Although these modules operate independently, their integration demonstrates how the output of one module can satisfy the input requirements of another.

TheAlgorithms-Python is a collection of algorithms implemented in Python. The project includes various sorting and searching algorithms, including Merge Sort and Binary Search. So there's no "real" integration between the modules.

## Test Design Summary
The following two modules were integrated:
- sorts/merge_sort.py
- searches/binary_search.py

## Integration Test
- integration_tests/test_merge_sort_binary_search.py

## Running Integration Tests
```bash
uv run --group test python -m pytest \
 integration_tests/test_merge_sort_binary_search.py -v 
```

Four Integration Tests:

| Test Case | Expected Result | Actual Result | Status |
|-----------|-----------------|---------------|--------|
| IT-01 | Index 3 | Index 3 | Passed |
| IT-02 | -1 | -1 | Passed |
| IT-03 | Empty collection and -1 | Empty collection and -1 | Passed |
| IT-04 | ValueError before sorting and index 3 after sorting | ValueError before sorting and index 3 after sorting | Passed |


**author**: Daniel Arcega
...