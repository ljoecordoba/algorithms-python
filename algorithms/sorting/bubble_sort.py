"""
Bubble Sort
===========

Repeatedly walk through the list, comparing adjacent pairs and swapping them
if they are out of order. Larger values "bubble" toward the end each pass.

Best for learning — not for production (too slow on large inputs).

Complexity:
- Time:  O(n²) worst and average; O(n) best if already sorted (with early exit)
- Space: O(1) — sorts in place
- Stable: yes — equal elements keep their relative order
"""

from __future__ import annotations


def bubble_sort(values: list[int]) -> list[int]:
    """Return a new sorted list using bubble sort."""
    arr = values.copy()

    for end in range(len(arr) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if arr[i] > arr[i + 1]:
                arr[i], arr[i + 1] = arr[i + 1], arr[i]
                swapped = True
        # If no swaps occurred, the list is already sorted — stop early.
        if not swapped:
            break

    return arr


if __name__ == "__main__":
    data = [64, 34, 25, 12, 22, 11, 90]
    print("Original:", data)
    print("Sorted:  ", bubble_sort(data))
