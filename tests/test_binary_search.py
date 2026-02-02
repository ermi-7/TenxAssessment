import pytest

from algorithms.binary_search import (
    binary_search,
    binary_search_leftmost,
)


def test_empty():
    assert binary_search([], 1) == -1
    assert binary_search_leftmost([], "x") == -1


def test_single_element():
    assert binary_search([5], 5) == 0
    assert binary_search([5], 3) == -1


def test_found_various_positions():
    arr = [1, 2, 3, 4, 5]
    assert binary_search(arr, 1) == 0
    assert binary_search(arr, 3) == 2
    assert binary_search(arr, 5) == 4


def test_not_found():
    arr = [1, 3, 5, 7]
    assert binary_search(arr, 2) == -1


def test_duplicates():
    arr = [1, 2, 2, 2, 3]
    idx = binary_search(arr, 2)
    assert idx != -1 and arr[idx] == 2
    # leftmost should return index 1
    assert binary_search_leftmost(arr, 2) == 1


def test_strings():
    arr = ["a", "b", "c"]
    assert binary_search(arr, "b") == 1
