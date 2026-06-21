"""
Hash Table (Dictionary)
=======================

A hash table maps keys to values using a **hash function** that converts a key
into an array index. Ideal average-case lookup is O(1).

How it works:
1. hash(key) → index in an underlying bucket array
2. Store (key, value) at that bucket
3. On lookup, re-hash the key and jump directly to the bucket

Collisions:
Two different keys can hash to the same index. We handle this with **chaining**:
each bucket holds a list of (key, value) pairs. On lookup, scan the chain
and compare keys with `==`.

Load factor:
When the table gets crowded, we resize (double capacity) and re-hash all
entries. Amortized insert remains O(1) average.

This is a simplified teaching implementation. Python's built-in `dict` is
highly optimized C code — use it in production.
"""

from __future__ import annotations

from typing import Generic, Iterator, TypeVar

K = TypeVar("K")
V = TypeVar("V")


class HashTable(Generic[K, V]):
    """Separate-chaining hash table with dynamic resizing."""

    def __init__(self, capacity: int = 8) -> None:
        self._capacity = max(8, capacity)
        self._buckets: list[list[tuple[K, V]]] = [[] for _ in range(self._capacity)]
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def __contains__(self, key: K) -> bool:
        return self.get(key) is not None

    def __iter__(self) -> Iterator[tuple[K, V]]:
        for bucket in self._buckets:
            for item in bucket:
                yield item

    def _index(self, key: K) -> int:
        return hash(key) % self._capacity

    def _resize(self) -> None:
        """Double capacity and re-insert all entries into fresh buckets."""
        old_items = list(self)
        self._capacity *= 2
        self._buckets = [[] for _ in range(self._capacity)]
        self._size = 0
        for key, value in old_items:
            self.put(key, value)

    def put(self, key: K, value: V) -> None:
        index = self._index(key)
        bucket = self._buckets[index]

        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)
                return

        bucket.append((key, value))
        self._size += 1

        # Resize when load factor exceeds 0.75
        if self._size / self._capacity > 0.75:
            self._resize()

    def get(self, key: K) -> V | None:
        bucket = self._buckets[self._index(key)]
        for existing_key, value in bucket:
            if existing_key == key:
                return value
        return None

    def delete(self, key: K) -> bool:
        index = self._index(key)
        bucket = self._buckets[index]
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                del bucket[i]
                self._size -= 1
                return True
        return False


if __name__ == "__main__":
    table: HashTable[str, int] = HashTable()
    table.put("alice", 30)
    table.put("bob", 25)
    table.put("alice", 31)  # update existing key
    print("alice ->", table.get("alice"))
    print("All entries:", list(table))
