"""
Singly Linked List
==================

A linked list stores elements in **nodes**. Each node holds a value and a
reference to the next node. Unlike Python's built-in `list` (which is a
dynamic array), linked lists do not store elements in contiguous memory.

Why use a linked list?
- O(1) insertion/deletion at a **known position** (if you already have the node)
- No need to shift elements when inserting in the middle
- Easy to grow without pre-allocating capacity

Trade-offs:
- O(n) random access — you must walk from the head to reach index i
- Extra memory per node for the `next` pointer

Time complexity (this implementation):
- prepend:  O(1)
- append:   O(n) — we walk to the tail each time
- delete:   O(n) — search + unlink
- search:   O(n)
- space:    O(n)
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, Iterator, TypeVar

T = TypeVar("T")


@dataclass
class Node(Generic[T]):
    """One element in the chain."""

    value: T
    next: Node[T] | None = None


class LinkedList(Generic[T]):
    """
    A singly linked list: each node points only to the next node.

    Think of it like a treasure hunt — each clue points to the next location.
    You cannot jump directly to clue #5; you follow the chain from the start.
    """

    def __init__(self) -> None:
        self._head: Node[T] | None = None
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        current = self._head
        while current is not None:
            yield current.value
            current = current.next

    def prepend(self, value: T) -> None:
        """Insert at the front — the fastest insertion point."""
        self._head = Node(value, next=self._head)
        self._size += 1

    def append(self, value: T) -> None:
        """Insert at the back. We traverse the whole list to find the tail."""
        new_node = Node(value)
        if self._head is None:
            self._head = new_node
        else:
            current = self._head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self._size += 1

    def delete(self, value: T) -> bool:
        """
        Remove the first node whose value matches.

        We keep a `previous` pointer so we can bypass the deleted node:
            previous.next = current.next
        """
        if self._head is None:
            return False

        if self._head.value == value:
            self._head = self._head.next
            self._size -= 1
            return True

        previous = self._head
        current = self._head.next
        while current is not None:
            if current.value == value:
                previous.next = current.next
                self._size -= 1
                return True
            previous = current
            current = current.next

        return False

    def contains(self, value: T) -> bool:
        return any(item == value for item in self)

    def to_list(self) -> list[T]:
        return list(self)


if __name__ == "__main__":
    ll: LinkedList[int] = LinkedList()
    ll.append(10)
    ll.append(20)
    ll.prepend(5)
    print("List:", ll.to_list())  # [5, 10, 20]
    ll.delete(10)
    print("After deleting 10:", ll.to_list())  # [5, 20]
