def bellmanFord(V, edges, src):
    dist = [100000000] * V
    dist[src] = 0

    for i in range(V):
        for edge in edges:
            u, v, wt = edge
            if dist[u] != 100000000 and dist[u] + wt < dist[v]:
                if i == V - 1:
                    return [-1]
                dist[v] = dist[u] + wt

    return dist


if __name__ == '__main__':
    raw_edges = [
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

    nodes = sorted(
        list({u for u, v, _ in raw_edges} | {v for u, v, _ in raw_edges}),
        key=lambda x: int(x[1:])
    )
    node_to_idx = {node: i for i, node in enumerate(nodes)}
    idx_to_node = {i: node for i, node in enumerate(nodes)}
    V = len(nodes)

    edges = [[node_to_idx[u], node_to_idx[v], wt] for u, v, wt in raw_edges]
    src = node_to_idx[src_str]
    dst = node_to_idx[dst_str]

    ans = bellmanFord(V, edges, src)

    if ans == [-1]:
        print("Graf ada negative weight")
    else:
        print(f"Jarak terpendek dari {src_str} ke {dst_str}: {ans[dst]}")
        print("\nJarak ke semua node:")
        for idx, d in enumerate(ans):
            node_name = idx_to_node[idx]
            print(f"{src_str} -> {node_name}: {d}")
