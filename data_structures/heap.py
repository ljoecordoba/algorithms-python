"""
Min-Heap (Binary Heap)
======================

A min-heap is a complete binary tree stored in an array where every parent is
**less than or equal to** its children. The smallest element always sits at
index 0 (the root).

Array indexing trick (for node at index i):
- parent:      (i - 1) // 2
- left child:  2 * i + 1
- right child: 2 * i + 2

Why heaps matter:
- Priority queues: always fetch the highest/lowest priority item in O(log n)
- Heap sort
- Graph algorithms (Dijkstra, Prim) use heaps for efficient "extract minimum"

Operations:
- push (insert): O(log n) — bubble up
- pop  (extract min): O(log n) — swap root with last leaf, bubble down
- peek (view min): O(1)
"""

from __future__ import annotations

from typing import Generic, TypeVar

T = TypeVar("T")


class MinHeap(Generic[T]):
    """Array-backed binary min-heap."""

    def __init__(self) -> None:
        self._data: list[T] = []

    def __len__(self) -> int:
        return len(self._data)

    def peek(self) -> T:
        if not self._data:
            raise IndexError("peek from empty heap")
        return self._data[0]

    def push(self, value: T) -> None:
        """Insert at the end, then swap upward until the heap property holds."""
        self._data.append(value)
        self._bubble_up(len(self._data) - 1)

    def pop(self) -> T:
        """Remove and return the minimum element."""
        if not self._data:
            raise IndexError("pop from empty heap")
        if len(self._data) == 1:
            return self._data.pop()

        minimum = self._data[0]
        self._data[0] = self._data.pop()
        self._bubble_down(0)
        return minimum

    def _bubble_up(self, index: int) -> None:
        while index > 0:
            parent = (index - 1) // 2
            if self._data[index] >= self._data[parent]:
                break
            self._data[index], self._data[parent] = self._data[parent], self._data[index]
            index = parent

    def _bubble_down(self, index: int) -> None:
        length = len(self._data)
        while True:
            left = 2 * index + 1
            right = 2 * index + 2
            smallest = index

            if left < length and self._data[left] < self._data[smallest]:
                smallest = left
            if right < length and self._data[right] < self._data[smallest]:
                smallest = right

            if smallest == index:
                break

            self._data[index], self._data[smallest] = self._data[smallest], self._data[index]
            index = smallest


if __name__ == "__main__":
    heap: MinHeap[int] = MinHeap()
    for value in (20, 5, 15, 3, 8):
        heap.push(value)
    print("Min:", heap.peek())  # 3
    while len(heap):
        print("Pop:", heap.pop())  # 3, 5, 8, 15, 20
