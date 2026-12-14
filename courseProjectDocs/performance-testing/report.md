# Performance Testing

**author:** daniel arcega

## Test scope

TheAlgorithms-Python has no comprehensive system to test. Instead I decided
to test the performance of different search algorithms implemented in the
`searches` directory. 

## Design
Each algorithm will be tested on their average time to search through arrays of various sizes. 
Furthermore, algorithms are separated on whether they need a sorted 
list of values or not.

### List Sizes

- Thousand
- Ten-Thousand
- Hundred-Thousand
- Million
- Ten-Million

### Unsorted Array Searching Algorithms

- linear_search
- double_linear_search
- double_linear_search_recursion
- sentinel_linear_search 
- quick_select

### Sorted Array Searching Algorithms

- binary_search
- binary_search.exponential_search
- simple_binary_search
- jump_search
- interpolation_search
- exponential_search
- fibonacci_search 
- ternary_search

## Results

-1 means that the designated recursive limit was reached
### Unsorted Search Algorithm Results (ms)

| Method                           | Thousand | Ten-Thousand | Hundred-Thousand | Million | Ten-Million |
|----------------------------------|---------:|-------------:|-----------------:|---------:|------------:|
| `linear_search`                  | 0.00012688 | 0.0248626 | 0.140046 | 4.15766 | 84.3871 |
| `double_linear_search`           | 0.00011719 | 0.0192453 | 0.178809 | 4.49239 | 42.6501 |
| `recursive_double_linear_search` | 0.00011339 | -1 | -1 | -1 | -1 |
| `sentinel_linear_search`         | 9.92201e-05 | 0.0173975 | 0.114773 | 4.38778 | 94.1899 |
| `quick_select`                   | 0.0235048 | 0.11896 | 1.43114 | 40.7402 | 562.816 |

### Sorted Search Algorithm Results (ms)

| Method | Thousand | Ten-Thousand | Hundred-Thousand | Million | Ten-Million |
|--------|---------:|-------------:|-----------------:|---------:|------------:|
| `binary_search` | 0.00474324 | 0.0391673 | 0.309605 | 3.30008 | 32.1291 |
| `exponential_search` | 0.00710471 | 0.0860673 | 1.4797 | 46.3414 | 505.976 |
| `binary_search` | 0.00038968 | 0.00237071 | 0.0285588 | 0.646858 | 7.99985 |
| `jump_search` | 0.00026789 | 0.0005201 | 0.00179218 | 0.00815083 | 0.0556775 |
| `interpolation_search` | 6.12601e-05 | 4.04999e-05 | 6.402e-05 | 0.00063484 | 7.69398e-05 |
| `exponential_search` | 0.00763498 | 0.0881087 | 1.50182 | 49.4946 | 513.128 |
| `fibonacci_search` | 0.00064142 | 0.00081544 | 0.000498 | 0.00095245 | 0.00126403 |
| `ite_ternary_search` | 0.00023932 | 0.00024076 | 0.00020145 | 0.00043237 | 0.00056089 |

## Findings
Interestingly, neither the Unsorted nor Sorted algorithms are always faster than the other
category. It seems that somewhere between ten-thousand and one hundred-thousand elements do Sorted algorithms
become faster on average than Unsorted. This is likely due to the fact that the strategies employed
by the former are not faster than Unsorted methods below a certain element count. A future endeavor
may discover where that threshold is.

# Performance Testing

**author:** Michael Berrios

## Test Scope

I tested six sorting algorithms implemented in the `sorts` directory of
TheAlgorithms/Python to determine which performs the fastest, how input
ordering affects performance, and whether execution time growth aligns
with theoretical time complexity.

## Design

I selected algorithms with different computational complexities to evaluate
their performance as the number of elements increases.

### Sorting Algorithms

- Bubble Sort
- Heap Sort
- Insertion Sort
- Merge Sort
- Quick Sort
- Selection Sort
- Python's built-in `sorted()`

Python's `sorted()` serves as a performance baseline. CPython implements
its [sorting routine in C](https://github.com/python/cpython/blob/3.14/Objects/listobject.c),
providing a significant performance advantage over algorithms implemented
directly in Python. This difference must be considered when interpreting
the results.

### List Sizes

- 625
- 1,250
- 2,500
- 5,000
- 10,000

Each list size doubles to evaluate execution time growth. Smaller datasets
were selected because quadratic sorting algorithms become computationally
expensive as input size increases.

### Input Conditions

- Randomly ordered
- Already sorted
- Reverse sorted

Each algorithm is tested 10 times per input size and condition using
identical datasets generated with a fixed random seed of 777.

Execution time is measured using `time.perf_counter()` and averaged in
milliseconds. Each execution receives a fresh copy of the dataset, and
Python's `sorted()` serves as the test oracle to verify correctness.
Dataset preparation and validation are excluded from execution time.

## Static Analysis

The following table represents the time complexities identified through
source code analysis.

| Algorithm | Best Case | Average Case | Worst Case |
|-----------|-----------|--------------|------------|
| `bubble_sort_iterative` | O(n) | O(n²) | O(n²) |
| `heap_sort` | O(n log n) | O(n log n) | O(n log n) |
| `insertion_sort` | O(n) | O(n²) | O(n²) |
| `merge_sort` | O(n²) | O(n²) | O(n²) |
| `quick_sort` | O(n log n) | O(n log n) | O(n²) |
| `selection_sort` | O(n²) | O(n²) | O(n²) |
| `sorted` | O(n) | O(n log n) | O(n log n) |

One interesting observation is that Merge Sort traditionally has a time
complexity of O(n log n). However, this implementation repeatedly uses
`pop(0)`, which requires shifting the remaining list elements, resulting
in quadratic time complexity.

### Expected Growth

When the input size doubles, the following execution time growth is expected.

| Time Complexity | Expected Growth |
|-----------------|-----------------|
| O(n) | Approximately 2× |
| O(n log n) | Slightly above 2× |
| O(n²) | Approximately 4× |

## Results

### Randomly Ordered Sorting Algorithm Results (ms)

| Method | 625 | 1250 | 2500 | 5000 | 10000 |
|--------|----:|-----:|-----:|-----:|------:|
| `bubble_sort_iterative` | 10.378446 | 45.867193 | 191.203742 | 776.441168 | 3133.467741 |
| `heap_sort` | 0.728598 | 1.682932 | 3.751622 | 8.379182 | 18.328340 |
| `insertion_sort` | 5.389374 | 23.268902 | 99.481469 | 377.622041 | 1473.918714 |
| `merge_sort` | 0.871230 | 1.813109 | 3.879884 | 8.511216 | 19.497650 |
| `quick_sort` | 0.611364 | 1.213119 | 2.404813 | 4.885590 | 10.576561 |
| `selection_sort` | 4.912906 | 19.675102 | 79.683656 | 316.268037 | 1252.232209 |
| `sorted` | 0.027601 | 0.088435 | 0.202878 | 0.455789 | 1.026619 |

### Already Sorted Sorting Algorithm Results (ms)

| Method | 625 | 1250 | 2500 | 5000 | 10000 |
|--------|----:|-----:|-----:|-----:|------:|
| `bubble_sort_iterative` | 0.018831 | 0.038387 | 0.080515 | 0.164717 | 0.318886 |
| `heap_sort` | 0.762224 | 1.729374 | 3.857845 | 8.435705 | 18.352230 |
| `insertion_sort` | 0.029941 | 0.064922 | 0.126705 | 0.254887 | 0.894743 |
| `merge_sort` | 0.834867 | 1.378073 | 2.748922 | 5.878088 | 12.897771 |
| `quick_sort` | 0.449977 | 0.927356 | 2.000571 | 4.298155 | 9.369054 |
| `selection_sort` | 4.558716 | 18.788650 | 77.065005 | 322.439835 | 1264.873871 |
| `sorted` | 0.002948 | 0.007639 | 0.012982 | 0.026146 | 0.051775 |

### Reverse Sorted Sorting Algorithm Results (ms)

| Method | 625 | 1250 | 2500 | 5000 | 10000 |
|--------|----:|-----:|-----:|-----:|------:|
| `bubble_sort_iterative` | 13.186560 | 57.235024 | 256.560972 | 981.060285 | 3986.168165 |
| `heap_sort` | 0.643911 | 1.483865 | 3.370474 | 7.480524 | 16.424933 |
| `insertion_sort` | 9.932631 | 42.800380 | 179.113728 | 729.921321 | 2918.381080 |
| `merge_sort` | 0.641029 | 1.340214 | 2.835670 | 6.050720 | 13.252020 |
| `quick_sort` | 0.878906 | 1.238062 | 2.281837 | 4.360979 | 9.553081 |
| `selection_sort` | 4.920295 | 20.547181 | 83.491448 | 336.256786 | 1358.908434 |
| `sorted` | 0.003361 | 0.008711 | 0.014693 | 0.030319 | 0.064030 |

## Findings

## Findings

As expected, Python's built-in `sorted()` performed the fastest across
all three conditions. This is understandable considering its implementation
is written in C.

Among the algorithms in the project, Quick Sort generally performed the
fastest on randomly ordered and reverse-sorted lists. What I found
interesting was how Bubble Sort went from being the slowest to the
fastest when the list was already sorted. Selection Sort, on the other
hand, took about the same amount of time regardless of the ordering.

When doubling the number of elements in a randomly ordered list, Bubble
Sort, Insertion Sort, and Selection Sort took roughly four times as long,
while Heap Sort and Quick Sort took slightly more than twice as long.
These results are consistent with their expected time complexities.

One exception I found was Merge Sort. Based on the static analysis, I
expected its execution time to eventually quadruple when doubling the
number of elements. However, it behaved similarly to Heap Sort and Quick
Sort. It would be interesting to test larger datasets to determine when
the use of `pop(0)` becomes more noticeable.