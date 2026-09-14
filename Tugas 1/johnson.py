# Algoritma Johnson dalam Python
import heapq

INF = float('inf')


def dijkstra(graph, modified_graph, src):
    num_vertices = len(graph)
    spt_set = [False] * num_vertices
    dist = [INF] * num_vertices
    dist[src] = 0

    # Priority queue untuk menyimpan (jarak, vertex)
    pq = [(0, src)]

    while pq:
        d, u = heapq.heappop(pq)
        if spt_set[u]:
            continue
        spt_set[u] = True

        for v in range(num_vertices):
            # Cek koneksi di adjacency matrix
            if graph[u][v] != 0:
                weight = modified_graph[u][v]
                if not spt_set[v] and dist[v] > dist[u] + weight:
                    dist[v] = dist[u] + weight
                    heapq.heappush(pq, (dist[v], v))

    # Cetak jarak terpendek (disesuaikan kembali tanpa bobot modifikasi)
    for vertex in range(num_vertices):
        print(f"Ke Vertex {vertex}: {dist[vertex] if dist[vertex] != INF else 'INF'}")


def bellman_ford(edges, num_vertices):
    # Inisialisasi jarak dummy node (num_vertices) ke titik lainnya
    dist = [INF] * (num_vertices + 1)
    dist[num_vertices] = 0

    # Tambahkan edge berbobot 0 dari dummy vertex ke semua titik lainnya
    for i in range(num_vertices):
        edges.append((num_vertices, i, 0))

    # Relaksasi semua edges sebanyak V kali
    for _ in range(num_vertices):
        for src, des, weight in edges:
            if dist[src] != INF and dist[src] + weight < dist[des]:
                dist[des] = dist[src] + weight

    # Bersihkan edge dummy yang ditambahkan tadi agar tidak mengganggu list utama
    edges.pop()

    # Kembalikan jarak hasil Bellman-Ford untuk modifikasi bobot
    return dist[:num_vertices]


def johnson_algorithm(graph):
    edges = []
    num_vertices = len(graph)

    # 1. Ekstrak daftar sisi (edges) dari Adjacency Matrix
    for i in range(num_vertices):
        for j in range(num_vertices):
            if graph[i][j] != 0:
                edges.append((i, j, graph[i][j]))

    # 2. Dapatkan array h (kompensasi jarak) via Bellman-Ford
    modify_weights = bellman_ford(edges, num_vertices)

    modified_graph = [[0] * num_vertices for _ in range(num_vertices)]

    # 3. Modifikasi bobot agar graf tidak memiliki bobot negatif
    for i in range(num_vertices):
        for j in range(num_vertices):
            if graph[i][j] != 0:
                # Rumus reweight: W' = W + h[u] - h[v]
                modified_graph[i][j] = graph[i][j] + modify_weights[i] - modify_weights[j]

    print("Graf Modifikasi (Semua bobot >= 0):")
    for row in modified_graph:
        print(" ".join(f"{val:3}" if val != 0 else "  0" for val in row))

    # 4. Jalankan Dijkstra dari setiap vertex menggunakan graf yang sudah dimodifikasi
    for src in range(num_vertices):
        print(f"\nJarak dari titik sumber {src}:")
        dijkstra(graph, modified_graph, src)


# Driver Code
if __name__ == "__main__":
    # Representasi graf berarah dengan kemungkinan sisi negatif.
    # Angka 0 berarti ketiadaan sisi (kecuali jarak dari titik ke titiknya sendiri)
    graph = [[0, -5, 2, 3],
             [0, 0, 4, 0],
             [0, 0, 0, 1],
             [0, 0, 0, 0]]

    johnson_algorithm(graph)
