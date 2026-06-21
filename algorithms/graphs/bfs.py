"""
Breadth-First Search (BFS)
==========================

Explore a graph **level by level**, visiting all neighbors of the current
node before going deeper. Uses a **queue** (FIFO).

Typical uses:
- Shortest path in unweighted graphs
- Level-order tree traversal
- Finding all nodes within k hops

Algorithm:
1. Start from a source node; mark it visited; enqueue it.
2. Dequeue a node, process it, enqueue all unvisited neighbors.
3. Repeat until the queue is empty.

Complexity:
- Time:  O(V + E) — visit every vertex and edge once
- Space: O(V) — queue and visited set
"""

from __future__ import annotations

from collections import deque


Graph = dict[str, list[str]]


def bfs(graph: Graph, start: str) -> list[str]:
    """
    Return visit order starting from `start`.

    `graph` maps each node to a list of its neighbors.
    """
    visited: set[str] = set()
    order: list[str] = []
    queue: deque[str] = deque([start])

    while queue:
        node = queue.popleft()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                queue.append(neighbor)

    return order


def shortest_path(graph: Graph, start: str, goal: str) -> list[str] | None:
    """Return the shortest path from start to goal, or None if unreachable."""
    if start == goal:
        return [start]

    visited: set[str] = {start}
    queue: deque[tuple[str, list[str]]] = deque([(start, [start])])

    while queue:
        node, path = queue.popleft()
        for neighbor in graph.get(node, []):
            if neighbor in visited:
                continue
            new_path = path + [neighbor]
            if neighbor == goal:
                return new_path
            visited.add(neighbor)
            queue.append((neighbor, new_path))

    return None


if __name__ == "__main__":
    city_map: Graph = {
        "A": ["B", "C"],
        "B": ["A", "D", "E"],
        "C": ["A", "F"],
        "D": ["B"],
        "E": ["B", "F"],
        "F": ["C", "E"],
    }
    print("BFS order from A:", bfs(city_map, "A"))
    print("Shortest A → F:", shortest_path(city_map, "A", "F"))
