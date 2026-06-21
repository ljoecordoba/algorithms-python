"""
Depth-First Search (DFS)
========================

Explore as **deep as possible** along each branch before backtracking.
Uses a **stack** (explicitly or via recursion).

Typical uses:
- Detecting cycles
- Topological sorting
- Maze solving
- Connected components

Two flavors:
- **Recursive DFS** — uses the call stack implicitly
- **Iterative DFS** — uses an explicit stack (shown here)

Complexity:
- Time:  O(V + E)
- Space: O(V) — stack + visited set

Note: DFS does NOT guarantee shortest paths in unweighted graphs — use BFS for that.
"""

from __future__ import annotations

Graph = dict[str, list[str]]


def dfs_iterative(graph: Graph, start: str) -> list[str]:
    """Return visit order using an explicit stack."""
    visited: set[str] = set()
    order: list[str] = []
    stack: list[str] = [start]

    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)

        # Push neighbors in reverse so leftmost neighbor is processed first
        # (matches typical recursive DFS order for this demo graph).
        for neighbor in reversed(graph.get(node, [])):
            if neighbor not in visited:
                stack.append(neighbor)

    return order


def dfs_recursive(graph: Graph, start: str) -> list[str]:
    """Return visit order using recursion."""
    visited: set[str] = set()
    order: list[str] = []

    def _visit(node: str) -> None:
        if node in visited:
            return
        visited.add(node)
        order.append(node)
        for neighbor in graph.get(node, []):
            _visit(neighbor)

    _visit(start)
    return order


if __name__ == "__main__":
    tree_like: Graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": [],
        "F": [],
    }
    print("DFS iterative:", dfs_iterative(tree_like, "A"))
    print("DFS recursive:", dfs_recursive(tree_like, "A"))
