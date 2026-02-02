from typing import Any, Sequence


def binary_search(arr: Sequence[Any], target: Any) -> int:
    """Perform binary search on a sorted sequence and return the index of
    ``target`` if found, otherwise return ``-1``.

    Preconditions:
    - ``arr`` must be sorted in non-decreasing order.

    This implementation is iterative (O(log n) time, O(1) extra space)
    and intentionally simple and explicit for readability and testability.
    """
    lo = 0
    hi = len(arr) - 1

    while lo <= hi:
        mid = (lo + hi) // 2
        mid_val = arr[mid]
        if mid_val == target:
            return mid
        if mid_val < target:
            lo = mid + 1
        else:
            hi = mid - 1

    return -1


def binary_search_leftmost(arr: Sequence[Any], target: Any) -> int:
    """Return the leftmost index of ``target`` in ``arr`` or -1 if missing.

    Useful when the sequence may contain duplicates and the first occurrence
    is desired. Still requires ``arr`` to be sorted.
    """
    lo = 0
    hi = len(arr) - 1
    result = -1

    while lo <= hi:
        mid = (lo + hi) // 2
        if arr[mid] == target:
            result = mid
            hi = mid - 1
        elif arr[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1

    return result
