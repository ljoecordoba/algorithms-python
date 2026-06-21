"""
Linear Search
=============

Check each element one by one until you find the target or exhaust the list.

Works on any list — sorted or unsorted. Simple but slow for large datasets.

Complexity:
- Time:  O(n) worst case — must scan every element
- Space: O(1)
"""

from __future__ import annotations

from typing import TypeVar

T = TypeVar("T")


def linear_search(items: list[T], target: T) -> int:
    """
    Return the index of `target`, or -1 if not found.

    Example: linear_search([4, 2, 7, 1], 7) → 2
    """
    for index, value in enumerate(items):
        if value == target:
            return index
    return -1


if __name__ == "__main__":
    numbers = [4, 2, 7, 1, 9]
    for target in (7, 5):
        index = linear_search(numbers, target)
        print(f"{target} found at index {index}" if index >= 0 else f"{target} not found")
