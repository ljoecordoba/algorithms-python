"""
Binary Search
=============

Find a target in a **sorted** array by repeatedly halving the search range.

At each step, compare the target with the middle element:
- equal  → found
- smaller → search the left half
- larger  → search the right half

This works because sorting guarantees that everything left of mid is smaller
and everything right is larger.

Complexity:
- Time:  O(log n) — halve the search space each iteration
- Space: O(1) iterative; O(log n) recursive

Requirement: the input must be sorted.
"""

from __future__ import annotations


def binary_search(sorted_values: list[int], target: int) -> int:
    """Return index of target in sorted_values, or -1 if absent."""
    left, right = 0, len(sorted_values) - 1

    while left <= right:
        mid = (left + right) // 2
        if sorted_values[mid] == target:
            return mid
        if target < sorted_values[mid]:
            right = mid - 1
        else:
            left = mid + 1

    return -1


if __name__ == "__main__":
    data = [1, 3, 5, 7, 9, 11, 13]
    for target in (7, 6):
        index = binary_search(data, target)
        print(f"{target} at index {index}" if index >= 0 else f"{target} not found")
