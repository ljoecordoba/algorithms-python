"""
Insertion Sort
==============

Build a sorted prefix one element at a time. For each new element, shift
larger elements in the prefix to the right and insert the newcomer in its
correct spot.

Think of sorting a hand of playing cards: pick up one card at a time and
slide it into the right position among the cards already in your hand.

Complexity:
- Time:  O(n²) worst/average; O(n) best (nearly sorted input)
- Space: O(1)
- Stable: yes

Good for small arrays or nearly sorted data.
"""

from __future__ import annotations


def insertion_sort(values: list[int]) -> list[int]:
    arr = values.copy()

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        # Shift elements greater than `key` one position to the right.
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key

    return arr


if __name__ == "__main__":
    data = [5, 2, 4, 6, 1, 3]
    print("Original:", data)
    print("Sorted:  ", insertion_sort(data))
