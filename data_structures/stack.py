"""
Stack (LIFO — Last In, First Out)
=================================

A stack is like a stack of plates: you add and remove from the **top** only.

Real-world uses:
- Undo/redo in editors
- Function call stack in programs
- Parsing expressions (matching parentheses)
- Depth-first search (when implemented iteratively)

Operations:
- push: add to top     — O(1)
- pop:  remove from top — O(1)
- peek: view top        — O(1)

We implement a stack with a Python list, appending and popping from the end
because list append/pop are amortized O(1).
"""

from __future__ import annotations

from typing import Generic, TypeVar

T = TypeVar("T")


class Stack(Generic[T]):
    """Last-in, first-out container."""

    def __init__(self) -> None:
        self._items: list[T] = []

    def __len__(self) -> int:
        return len(self._items)

    def __repr__(self) -> str:
        return f"Stack({self._items})"

    def push(self, value: T) -> None:
        """Place an item on top of the stack."""
        self._items.append(value)

    def pop(self) -> T:
        """Remove and return the top item. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self) -> T:
        """Return the top item without removing it."""
        if self.is_empty():
            raise IndexError("peek at empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return len(self._items) == 0


if __name__ == "__main__":
    stack: Stack[str] = Stack()
    stack.push("first")
    stack.push("second")
    print("Top:", stack.peek())  # second
    print("Pop:", stack.pop())   # second — last in, first out
    print("Pop:", stack.pop())   # first
