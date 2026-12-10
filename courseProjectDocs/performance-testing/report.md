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