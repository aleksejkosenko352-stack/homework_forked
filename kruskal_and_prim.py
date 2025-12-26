from typing import List, Tuple
import heapq


# ---------- Utility ----------
def validate_graph(V: int, edges: List[Tuple[int, int, int]]):
    if V <= 0:
        raise ValueError("Number of vertices must be positive")

    for u, v, w in edges:
        if not (0 <= u < V and 0 <= v < V):
            raise ValueError("Vertex index out of range")
        if w <= 0:
            raise ValueError("Edge weight must be positive")


# ---------- Prim Algorithm ----------
def prim_algorithm(V: int, edges: List[Tuple[int, int, int]]):
    validate_graph(V, edges)

    adj = [[] for _ in range(V)]
    for u, v, w in edges:
        adj[u].append((w, v))
        adj[v].append((w, u))

    visited = set()
    mst = []
    min_heap = [(0, 0, -1)]  # (weight, vertex, parent)

    while min_heap and len(visited) < V:
        weight, vertex, parent = heapq.heappop(min_heap)

        if vertex in visited:
            continue

        visited.add(vertex)
        if parent != -1:
            mst.append((parent, vertex, weight))

        for w, next_v in adj[vertex]:
            if next_v not in visited:
                heapq.heappush(min_heap, (w, next_v, vertex))

    if len(mst) != V - 1:
        raise ValueError("Graph is not connected")

    return mst


# ---------- Kruskal Algorithm ----------
class Graph:
    def __init__(self, vertices: int):
        self.V = vertices
        self.edges: List[Tuple[int, int, int]] = []

    def add_edge(self, u: int, v: int, w: int):
        self.edges.append((u, v, w))

    def find(self, parent, i):
        if parent[i] != i:
            parent[i] = self.find(parent, parent[i])
        return parent[i]

    def union(self, parent, rank, x, y):
        x_root = self.find(parent, x)
        y_root = self.find(parent, y)

        if x_root == y_root:
            return

        if rank[x_root] < rank[y_root]:
            parent[x_root] = y_root
        elif rank[x_root] > rank[y_root]:
            parent[y_root] = x_root
        else:
            parent[y_root] = x_root
            rank[x_root] += 1

    def kruskal_algorithm(self):
        validate_graph(self.V, self.edges)

        result = []
        self.edges.sort(key=lambda x: x[2])

        parent = [i for i in range(self.V)]
        rank = [0] * self.V

        for u, v, w in self.edges:
            x = self.find(parent, u)
            y = self.find(parent, v)

            if x != y:
                result.append((u, v, w))
                self.union(parent, rank, x, y)

            if len(result) == self.V - 1:
                break

        if len(result) != self.V - 1:
            raise ValueError("Graph is not connected")

        return result


# ---------- Test Data ----------
graph_data = [
    (0, 1, 8),
    (0, 3, 8),
    (0, 4, 7),
    (1, 2, 2),
    (1, 5, 1),
    (2, 5, 9),
    (2, 7, 1),
    (3, 4, 9),
    (3, 6, 6),
    (4, 6, 7),
    (4, 7, 10),
    (5, 7, 6),
    (6, 7, 2),
]

print("Prim's Minimum Spanning Tree:")
print(prim_algorithm(8, graph_data))

g = Graph(8)
for edge in graph_data:
    g.add_edge(*edge)

print("\nKruskal's Minimum Spanning Tree:")
print(g.kruskal_algorithm())
