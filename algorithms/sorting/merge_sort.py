"""
Merge Sort
==========

A divide-and-conquer algorithm:

1. **Divide** the array into two halves.
2. **Conquer** by recursively sorting each half.
3. **Merge** the two sorted halves into one sorted array.

The merge step is the key insight: combining two sorted lists takes O(n) time
by comparing their front elements and picking the smaller one repeatedly.

Complexity:
- Time:  O(n log n) in all cases — consistent and predictable
- Space: O(n) — needs temporary arrays during merge
- Stable: yes

Used when stable O(n log n) sorting is required and extra memory is acceptable.
"""

from __future__ import annotations


def merge_sort(values: list[int]) -> list[int]:
    if len(values) <= 1:
        return values.copy()

    mid = len(values) // 2
    left = merge_sort(values[:mid])
    right = merge_sort(values[mid:])
    return _merge(left, right)


def _merge(left: list[int], right: list[int]) -> list[int]:
    """Merge two sorted lists into one sorted list."""
    result: list[int] = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


if __name__ == "__main__":
    data = [38, 27, 43, 3, 9, 82, 10]
    print("Original:", data)
    print("Sorted:  ", merge_sort(data))
