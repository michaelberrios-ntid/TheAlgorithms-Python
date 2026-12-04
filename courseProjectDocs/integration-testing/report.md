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


Four Integration Tests:

| Test Case | Expected Result | Actual Result | Status |
|-----------|-----------------|---------------|--------|
| IT-01 | Index 3 | Index 3 | Passed |
| IT-02 | -1 | -1 | Passed |
| IT-03 | Empty collection and -1 | Empty collection and -1 | Passed |
| IT-04 | ValueError before sorting and index 3 after sorting | ValueError before sorting and index 3 after sorting | Passed |


**author**: Daniel Arcega

## Rationale
As stated earlier, there is no integration between modules.

`bucket_sort` and `smallest_range` have complimentary functionality.
`smallest_range` takes in multiple **sorted** lists of numbers, and returns the smallest number range
that contains at least one value from each list. Notably, it requires the lists be sorted.
Therefore, `bucket_sort` is used to sort the lists beforehand

## Data Collection
The arrays used for testing were manually created in order to target specific test cases.
1. A list of standard lists
2. A list of single-length lists
3. A list of empty lists
4. A lists with multiple smallest ranges

### Test Cases
| Test Case | Expected Result   | Actual Result     | Status |
|-----------|-------------------|-------------------|--------|
| IT-05     | [4,6]             | [4,6]             | Passed |
| IT-06     | [1,100]           | [1,100]           | Passed |
| IT-07     | Raises IndexError | Raises IndexError | Passed |
| IT-08     | [1,1]             | [1,1]             | Passed |