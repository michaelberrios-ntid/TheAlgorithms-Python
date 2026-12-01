import pytest

from searches.binary_search import binary_search
from sorts.merge_sort import merge_sort

COLLECTION = [9, 3, 7, 1, 5]
TARGET = 7

SORTED_COLLECTION = [1, 3, 5, 7, 9]


def test_merge_sort_binary_search_found():
    """
    Verify that Binary Search successfully locates a target in a
    collection sorted by Merge Sort.

    The search should return the correct index, and the element
    at that index should match the target.
    """
    collection = COLLECTION.copy()
    target = TARGET

    sorted_collection = merge_sort(collection)
    result = binary_search(sorted_collection, target)

    assert sorted_collection == SORTED_COLLECTION
    assert result == 3
    assert sorted_collection[result] == target


def test_merge_sort_binary_search_not_found():
    """
    Verify that Binary Search returns -1 when the target does not
    exist in the collection sorted by Merge Sort.
    """
    collection = COLLECTION.copy()
    target = 8

    sorted_collection = merge_sort(collection)
    result = binary_search(sorted_collection, target)

    assert sorted_collection == SORTED_COLLECTION
    assert result == -1


def test_merge_sort_binary_search_empty():
    """
    Verify that Merge Sort and Binary Search correctly handle
    an empty collection.

    Merge Sort should return an empty list, and Binary Search
    should return -1 without raising an exception.
    """
    collection = []
    target = TARGET

    sorted_collection = merge_sort(collection)
    result = binary_search(sorted_collection, target)

    assert sorted_collection == []
    assert result == -1


def test_merge_sort_binary_search_precondition():
    """
    Verify that Merge Sort satisfies the input precondition
    required by Binary Search.

    Binary Search requires a collection sorted in ascending order.

    This test demonstrates that the output of Merge Sort is
    compatible with the input requirements of Binary Search.
    """
    collection = COLLECTION.copy()
    target = TARGET

    with pytest.raises(ValueError):
        binary_search(collection, target)

    sorted_collection = merge_sort(collection)
    result = binary_search(sorted_collection, target)

    assert sorted_collection == SORTED_COLLECTION
    assert result == 3
    assert sorted_collection[result] == target
