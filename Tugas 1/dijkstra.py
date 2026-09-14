import heapq
import sys


def dijkstra(adj, src):
    V = len(adj)
    pq = []
    dist = [sys.maxsize] * V
    dist[src] = 0
    heapq.heappush(pq, (0, src))

    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]:
            continue
        for v, w in adj[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))

    return dist


edges = [
    ("v1", "v2", 2), ("v1", "v3", 8), ("v1", "v4", 1),
    ("v2", "v3", 6), ("v2", "v5", 1),
    ("v3", "v4", 7), ("v3", "v5", 5), ("v3", "v6", 1), ("v3", "v7", 2),
    ("v4", "v7", 9),
    ("v5", "v6", 3), ("v5", "v8", 2), ("v5", "v9", 9),
    ("v6", "v7", 4), ("v6", "v9", 6),
    ("v7", "v9", 3), ("v7", "v10", 1),
    ("v8", "v9", 7), ("v8", "v11", 9),
    ("v9", "v10", 1), ("v9", "v11", 2),
    ("v10", "v11", 4),
]

src_str, dst_str = "v1", "v11"


def to_idx(node_str):
    return int(node_str[1:]) - 1


V = 11
adj_undirected = [[] for _ in range(V)]
adj_directed = [[] for _ in range(V)]

for u, v, w in edges:
    u_idx, v_idx = to_idx(u), to_idx(v)
    adj_directed[u_idx].append((v_idx, w))
    adj_undirected[u_idx].append((v_idx, w))
    adj_undirected[v_idx].append((u_idx, w))

src_idx = to_idx(src_str)
dst_idx = to_idx(dst_str)

dist_undir = dijkstra(adj_undirected, src_idx)
dist_dir = dijkstra(adj_directed, src_idx)

print(f"Jarak {src_str} ke {dst_str} undirect: {dist_undir[dst_idx]}")
print(f"Jarak {src_str} ke {dst_str} directed: {dist_dir[dst_idx]}")
