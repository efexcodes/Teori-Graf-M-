import heapq


def prim(nodes, edges, start):
    adj = {n: [] for n in nodes}
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))

    visited = {start}
    pq = [(w, start, v) for v, w in adj[start]]
    heapq.heapify(pq)

    mst = []
    total = 0
    while pq and len(visited) < len(nodes):
        w, u, v = heapq.heappop(pq)
        if v in visited:
            continue
        visited.add(v)
        mst.append((u, v, w))
        total += w
        for nv, nw in adj[v]:
            if nv not in visited:
                heapq.heappush(pq, (nw, v, nv))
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
    mst, total = prim(nodes, edges, "v1")
    print("Edge MST (Prim):", mst)
    print("Total bobot MST:", total)
