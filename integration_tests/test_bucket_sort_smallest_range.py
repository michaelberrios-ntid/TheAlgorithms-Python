import copy

import pytest

from sorts.bucket_sort import bucket_sort
from greedy_methods.smallest_range import smallest_range

"""
    Tests bucket_sort.py and smallest_range.py on various collections
"""
CASE_1 = [[2,9,4], [5,1,19,67],[6,100,9,8]]
SORTED_CASE_1 = [sorted(c) for c in CASE_1]
CASE_2 = [[i] for i in range(100,0,-1)]
CASE_3 = [[],[],[],[],[]]
CASE_4 = [[1341,99,92,1,23,54],[1,99,2342,454],[1,99],[99,1,304,66,78],[493,9,4,6,1,99]]
SORTED_CASE_4 = [sorted(c) for c in CASE_4]


def test_bucket_sort_smallest_range():
    """
    Tests bucket_sort.py and smallest_range.py on a normal collection of numbers
    """
    collection = copy.deepcopy(CASE_1)
    for i in range(len(collection)):
        collection[i] = bucket_sort(collection[i])
    assert collection == SORTED_CASE_1

    solution = smallest_range(collection)

    assert solution == [4,6]

def test_single_lists():
    """
    Tests bucket_sort and smallest_range interaction with a list of lists size 1

    """
    collection = copy.deepcopy(CASE_2)
    for i in range(len(collection)):
        collection[i] = bucket_sort(collection[i])
    assert collection == CASE_2

    solution = smallest_range(collection)
    assert solution == [1,100]

def test_empty_lists():
    """
    Tests bucket_sort and smallest_range interaction with empty lists

    """
    collection = copy.deepcopy(CASE_3)
    for i in range(len(collection)):
        collection[i] = bucket_sort(collection[i])
    assert collection == CASE_3

    with pytest.raises(IndexError):
        smallest_range(collection)

def test_greediness():
    """
    Tests if smallest_range prioritizes the first smallest range when there are multiple
    """
    collection = copy.deepcopy(CASE_4)
    for i in range(len(collection)):
        collection[i] = bucket_sort(collection[i])
    assert collection == SORTED_CASE_4

    solution = smallest_range(collection)
    assert solution == [1,1]