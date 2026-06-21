"""
Quick Sort
==========

Another divide-and-conquer sort, but in-place:

1. Pick a **pivot** element (here: the last element).
2. **Partition** the array so everything left of the pivot is ≤ pivot,
   and everything right is ≥ pivot.
3. Recursively sort the left and right partitions.

Average case is very fast in practice because it sorts in place with good
cache behavior. Worst case occurs when partitions are extremely unbalanced
(e.g. already sorted array with last-element pivot) → O(n²).

Complexity:
- Time:  O(n log n) average; O(n²) worst
- Space: O(log n) average for recursion stack
- Stable: no (this in-place version)

Production systems often use hybrid sorts (e.g. Timsort in Python) that
combine merge sort and insertion sort.
"""

from __future__ import annotations


def quick_sort(values: list[int]) -> list[int]:
    arr = values.copy()
    _quick_sort_inplace(arr, 0, len(arr) - 1)
    return arr


def _quick_sort_inplace(arr: list[int], low: int, high: int) -> None:
    if low >= high:
        return

    pivot_index = _partition(arr, low, high)
    _quick_sort_inplace(arr, low, pivot_index - 1)
    _quick_sort_inplace(arr, pivot_index + 1, high)


def _partition(arr: list[int], low: int, high: int) -> int:
    """
    Rearrange arr[low..high] around the pivot (arr[high]).

    Returns the final index of the pivot.
    """
    pivot = arr[high]
    i = low  # boundary of "≤ pivot" region

    for j in range(low, high):
        if arr[j] <= pivot:
            arr[i], arr[j] = arr[j], arr[i]
            i += 1

    arr[i], arr[high] = arr[high], arr[i]
    return i


if __name__ == "__main__":
    data = [10, 7, 8, 9, 1, 5]
    print("Original:", data)
    print("Sorted:  ", quick_sort(data))
