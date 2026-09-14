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


def boruvka(nodes, edges):
    dsu = DSU(nodes)
    mst = []
    total = 0
    num_components = len(nodes)

    while num_components > 1:
        cheapest = {}
        for u, v, w in edges:
            ru, rv = dsu.find(u), dsu.find(v)
            if ru == rv:
                continue
            if ru not in cheapest or cheapest[ru][2] > w:
                cheapest[ru] = (u, v, w)
            if rv not in cheapest or cheapest[rv][2] > w:
                cheapest[rv] = (u, v, w)

        added_this_round = set()
        for comp, (u, v, w) in cheapest.items():
            if dsu.union(u, v):
                key = tuple(sorted((u, v)))
                if key not in added_this_round:
                    added_this_round.add(key)
                    mst.append((u, v, w))
                    total += w
                    num_components -= 1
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
    mst, total = boruvka(nodes, edges)
    print("Edge MST (Boruvka):", mst)
    print("Total bobot MST   :", total)
