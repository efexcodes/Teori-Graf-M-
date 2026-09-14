class DSU:
    def __init__(self, nodes):
        self.parent = {n: n for n in nodes}

    def find(self, x):
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, x, y):
        rx, ry = self.find(x), self.find(y)
        if rx == ry:
            return False
        self.parent[rx] = ry
        return True


def kruskal(nodes, edges):
    dsu = DSU(nodes)
    mst = []
    total = 0
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if dsu.union(u, v):
            mst.append((u, v, w))
            total += w
    return mst, total


if __name__ == "__main__":
    nodes = ["v1", "v2", "v3", "v4", "v5", "v6", "v7"]
    edges = [
        ("v1", "v2", 6), ("v1", "v3", 6), ("v1", "v4", 6),
        ("v2", "v4", 3), ("v2", "v5", 2),
        ("v3", "v4", 7), ("v3", "v6", 8),
        ("v4", "v5", 2), ("v4", "v6", 3), ("v4", "v7", 4),
        ("v5", "v7", 3), ("v6", "v7", 1),
    ]
    mst, total = kruskal(nodes, edges)
    print("Edge MST (Kruskal):", mst)
    print("Total bobot MST  :", total)
