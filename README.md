# algorithms-python

A learning-oriented collection of classic **data structures** and **algorithms** in Python. Every module includes explanations of how it works, when to use it, and its time/space complexity.

## Structure

```
algorithms-python/
├── data_structures/     # Core building blocks (lists, trees, heaps, hash tables)
├── algorithms/
│   ├── sorting/         # Comparison and divide-and-conquer sorts
│   ├── searching/       # Linear and binary search
│   └── graphs/          # BFS and DFS traversals
└── utils/               # Shared helpers (timing, pretty printing)
```

## Quick start

Each file is self-contained and runnable:

```bash
python data_structures/linked_list.py
python algorithms/sorting/merge_sort.py
python algorithms/graphs/bfs.py
```

## Complexity cheat sheet

| Topic | Typical time | Typical space |
|-------|--------------|---------------|
| Stack / Queue | O(1) push/pop | O(n) |
| Hash table lookup | O(1) average | O(n) |
| Binary search | O(log n) | O(1) |
| Merge sort | O(n log n) | O(n) |
| Quick sort | O(n log n) average | O(log n) |
| BFS / DFS | O(V + E) | O(V) |

Read the docstrings in each module for detailed walkthroughs.
