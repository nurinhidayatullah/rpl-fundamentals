"""
Graph (Graf)
============
Representasi adjacency list + penelusuran BFS dan DFS.
- BFS (Breadth-First Search) : telusuri per level, pakai Queue. O(V + E).
- DFS (Depth-First Search)   : telusuri sedalam mungkin, pakai rekursi/Stack. O(V + E).
"""
from collections import deque
from typing import Any, Dict, List, Set


class Graph:
    def __init__(self, berarah: bool = False):
        self.berarah = berarah
        self.adj: Dict[Any, List[Any]] = {}

    def tambah_simpul(self, v: Any) -> None:
        self.adj.setdefault(v, [])

    def tambah_sisi(self, u: Any, v: Any) -> None:
        self.tambah_simpul(u)
        self.tambah_simpul(v)
        self.adj[u].append(v)
        if not self.berarah:
            self.adj[v].append(u)

    def bfs(self, mulai: Any) -> List[Any]:
        """Telusuri melebar dari simpul awal."""
        dikunjungi: Set[Any] = {mulai}
        antrian = deque([mulai])
        urutan: List[Any] = []
        while antrian:
            v = antrian.popleft()
            urutan.append(v)
            for tetangga in self.adj[v]:
                if tetangga not in dikunjungi:
                    dikunjungi.add(tetangga)
                    antrian.append(tetangga)
        return urutan

    def dfs(self, mulai: Any) -> List[Any]:
        """Telusuri mendalam dari simpul awal (rekursif)."""
        dikunjungi: Set[Any] = set()
        urutan: List[Any] = []

        def kunjungi(v: Any) -> None:
            dikunjungi.add(v)
            urutan.append(v)
            for tetangga in self.adj[v]:
                if tetangga not in dikunjungi:
                    kunjungi(tetangga)

        kunjungi(mulai)
        return urutan


if __name__ == "__main__":
    g = Graph()
    for u, v in [("A", "B"), ("A", "C"), ("B", "D"), ("C", "D"), ("D", "E")]:
        g.tambah_sisi(u, v)
    print("Adjacency list:", g.adj)
    print("BFS dari A:", g.bfs("A"))
    print("DFS dari A:", g.dfs("A"))
