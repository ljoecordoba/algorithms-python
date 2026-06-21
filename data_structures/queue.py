"""
Queue (FIFO — First In, First Out)
==================================

A queue is like a line at a coffee shop: the first person in line is served
first. New customers join at the **back**; service happens at the **front**.

Real-world uses:
- Task schedulers and job queues
- Breadth-first search (BFS)
- Buffering streams (print jobs, message queues)

Operations:
- enqueue: add to back   — O(1)
- dequeue: remove front  — O(1) with collections.deque

We use `collections.deque` because removing from the front of a plain Python
list is O(n) — every remaining element must shift left.
"""

from __future__ import annotations

from collections import deque
from typing import Generic, TypeVar

T = TypeVar("T")


class Queue(Generic[T]):
    """First-in, first-out container backed by a double-ended queue."""

    def __init__(self) -> None:
        self._items: deque[T] = deque()

    def __len__(self) -> int:
        return len(self._items)

    def __repr__(self) -> str:
        return f"Queue({list(self._items)})"

    def enqueue(self, value: T) -> None:
        """Add an item to the back of the queue."""
        self._items.append(value)

    def dequeue(self) -> T:
        """Remove and return the front item."""
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def front(self) -> T:
        """View the front item without removing it."""
        if self.is_empty():
            raise IndexError("front of empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        return len(self._items) == 0


if __name__ == "__main__":
    queue: Queue[int] = Queue()
    for ticket in (101, 102, 103):
        queue.enqueue(ticket)
    print("Serving:", queue.dequeue())  # 101 — first in, first out
    print("Next up:", queue.front())    # 102
