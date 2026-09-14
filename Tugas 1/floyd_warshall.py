# Algoritma Floyd-Warshall dalam Python
# Menemukan jarak terpendek antara setiap pasangan vertex

V = 4

# Definisikan nilai infiniti (tak terhingga) untuk vertex yang tidak terhubung
INF = 99999


def floyd_warshall(graph):
    # Inisialisasi matriks jarak (dist) sama dengan matriks graf input
    dist = list(map(lambda i: list(map(lambda j: j, i)), graph))

    # Menambahkan setiap vertex satu per satu ke himpunan vertex perantara
    for k in range(V):
        # Pilih semua vertex sebagai sumber satu per satu
        for i in range(V):
            # Pilih semua vertex sebagai tujuan
            for j in range(V):
                # Jika vertex k berada di jalur terpendek dari i ke j,
                # perbarui nilai dist[i][j]
                dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

    print_solution(dist)


def print_solution(dist):
    print("Matriks jarak terpendek antara setiap pasangan vertex:")
    for i in range(V):
        for j in range(V):
            if dist[i][j] == INF:
                print(f"{'INF':>7}", end=" ")
            else:
                print(f"{dist[i][j]:7}", end=" ")
        print()


# Driver Code
if __name__ == "__main__":
    # Contoh graf direpresentasikan dalam adjacency matrix
    # INF berarti tidak ada jalur langsung antar vertex tersebut
    graph = [[0, 5, INF, 10],
             [INF, 0, 3, INF],
             [INF, INF, 0, 1],
             [INF, INF, INF, 0]]

    floyd_warshall(graph)
