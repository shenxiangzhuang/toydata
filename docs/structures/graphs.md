# Graphs

`Graph(directed=False)` stores adjacency maps and uses identity-based vertex objects. Labels may repeat. Use `insert_vertex` to obtain vertices, then `insert_edge` to connect them.

```python
from toydata import Graph

graph = Graph(directed=True)
a, b, c = [graph.insert_vertex(label) for label in "abc"]
graph.insert_edge(a, b)
graph.insert_edge(b, c)
assert graph.construct_path(a, c, dfs=False) == [a, b, c]
assert graph.edge_count() == 2
```

DFS and BFS return dictionaries mapping discovered vertices to discovery edges; the starting vertex maps to `None`. They take O(V + E) over the reachable subgraph. `construct_path(..., dfs=False)` returns a shortest path by **number of edges**, without interpreting edge labels as weights. An unreachable destination returns an empty list. `dfs_complete` returns a forest covering all vertices.

`floyd_warshall()` computes **transitive closure**, not weighted all-pairs distances. It returns a deep-copied graph with O(V³) running time. Its vertices are copied too: find them through the returned graph's `vertices()` rather than using original vertex identities. The original graph is unchanged.

Removing a vertex also removes all its incident edges. Self-loops are supported and counted once by `edge_count`. Re-inserting an edge between the same endpoints replaces the previous edge; removing the stale edge is rejected. `edges()` and `edge_count()` take O(V + E).
