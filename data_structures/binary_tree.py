"""
Binary Search Tree (BST)
========================

A binary tree where each node has at most two children, and the BST property
holds for every node:

    left subtree  < node value
    right subtree > node value

This ordering enables efficient search: at each step, eliminate half the
remaining tree (like binary search on a sorted array).

Average-case complexity (balanced tree):
- search / insert / delete: O(log n)

Worst case (degenerate/skewed tree — e.g. inserting sorted data):
- all operations: O(n) — the tree becomes a linked list

In-order traversal visits nodes in sorted order.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Generic, Iterator, TypeVar

T = TypeVar("T")


@dataclass
class TreeNode(Generic[T]):
    value: T
    left: TreeNode[T] | None = None
    right: TreeNode[T] | None = None


class BinarySearchTree(Generic[T]):
    """Binary search tree with insert, search, and in-order iteration."""

    def __init__(self) -> None:
        self.root: TreeNode[T] | None = None

    def insert(self, value: T) -> None:
        """
        Walk the tree comparing values until we find an empty child slot.

        Smaller values go left; larger values go right. Equal values are
        skipped here (no duplicates) — production trees often allow duplicates
        in the right subtree or store a count.
        """
        if self.root is None:
            self.root = TreeNode(value)
            return

        current = self.root
        while True:
            if value < current.value:
                if current.left is None:
                    current.left = TreeNode(value)
                    return
                current = current.left
            elif value > current.value:
                if current.right is None:
                    current.right = TreeNode(value)
                    return
                current = current.right
            else:
                return  # duplicate

    def search(self, value: T) -> bool:
        """Return True if `value` exists in the tree."""
        current = self.root
        while current is not None:
            if value == current.value:
                return True
            current = current.left if value < current.value else current.right
        return False

    def inorder(self) -> Iterator[T]:
        """Yield values in sorted (ascending) order via recursive in-order walk."""

        def _walk(node: TreeNode[T] | None) -> Iterator[T]:
            if node is None:
                return
            yield from _walk(node.left)
            yield node.value
            yield from _walk(node.right)

        yield from _walk(self.root)


if __name__ == "__main__":
    tree: BinarySearchTree[int] = BinarySearchTree()
    for value in (8, 3, 10, 1, 6, 14, 4):
        tree.insert(value)
    print("Contains 6?", tree.search(6))
    print("In-order:", list(tree.inorder()))
