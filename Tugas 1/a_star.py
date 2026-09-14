import heapq
import math


# Define the Cell class
class Cell:
    def __init__(self):
        self.parent = None       # Parent node
        self.f = float('inf')    # Total cost of the cell (g + h)
        self.g = float('inf')    # Cost from start to this cell
        self.h = 0                # Heuristic cost from this cell to destination


# Check if a cell is valid (exists in the graph)
def is_valid(node, graph):
    return node in graph


# Check if a cell is unblocked
def is_unblocked(graph, node):
    return node in graph


# Check if a cell is the destination
def is_destination(node, dest):
    return node == dest


# Calculate the heuristic value of a cell
def calculate_h_value(node, dest):
    # Bernilai 0 jika tidak ada estimasi heuristik/koordinat spesifik
    return 0


# Trace the path from source to destination
def trace_path(cell_details, dest):
    print("The Path is ")
    path = []
    curr = dest

    # Trace the path from destination to source using parent cells
    while not (cell_details[curr].parent == curr):
        path.append(curr)
        temp = cell_details[curr].parent
        curr = temp

    # Add the source cell to the path
    path.append(curr)
    # Reverse the path to get the path from source to destination
    path.reverse()

    # Print the path
    for i in path:
        print("->", i, end=" ")
    print()


# Implement the A* search algorithm
def a_star_search(graph, src, dest):
    # Check if the source and destination are valid
    if not is_valid(src, graph) or not is_valid(dest, graph):
        print("Source or destination is invalid")
        return

    # Check if the source and destination are unblocked
    if not is_unblocked(graph, src) or not is_unblocked(graph, dest):
        print("Source or the destination is blocked")
        return

    # Check if we are already at the destination
    if is_destination(src, dest):
        print("We are already at the destination")
        return

    # Initialize the closed list (visited cells)
    closed_list = {node: False for node in graph}
    # Initialize the details of each cell
    cell_details = {node: Cell() for node in graph}

    # Initialize the start cell details
    i = src
    cell_details[i].f = 0
    cell_details[i].g = 0
    cell_details[i].h = 0
    cell_details[i].parent = i

    # Initialize the open list (cells to be visited) with the start cell
    open_list = []
    heapq.heappush(open_list, (0.0, i))

    # Initialize the flag for whether destination is found
    found_dest = False

    # Main loop of A* search algorithm
    while len(open_list) > 0:
        # Pop the cell with the smallest f value from the open list
        p = heapq.heappop(open_list)

        # Mark the cell as visited
        i = p[1]
        closed_list[i] = True

        # For each neighbor, check the successors
        for new_i, weight in graph.get(i, []):
            # If the successor is valid, unblocked, and not visited
            if is_valid(new_i, graph) and is_unblocked(graph, new_i) and not closed_list[new_i]:
                # If the successor is the destination
                if is_destination(new_i, dest):
                    # Set the parent of the destination cell
                    cell_details[new_i].parent = i
                    cell_details[new_i].g = cell_details[i].g + weight
                    print("The destination cell is found")
                    # Trace and print the path from source to destination
                    trace_path(cell_details, dest)
                    found_dest = True
                    return
                else:
                    # Calculate the new f, g, and h values
                    g_new = cell_details[i].g + weight
                    h_new = calculate_h_value(new_i, dest)
                    f_new = g_new + h_new

                    # If the cell is not in the open list or the new f value is smaller
                    if cell_details[new_i].f == float('inf') or cell_details[new_i].f > f_new:
                        # Add the cell to the open list
                        heapq.heappush(open_list, (f_new, new_i))
                        # Update the cell details
                        cell_details[new_i].f = f_new
                        cell_details[new_i].g = g_new
                        cell_details[new_i].h = h_new
                        cell_details[new_i].parent = i

    # If the destination is not found after visiting all cells
    if not found_dest:
        print("Failed to find the destination cell")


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

    # Build graph adjacency list from raw_edges
    graph = {}
    for u, v, w in raw_edges:
        if u not in graph:
            graph[u] = []
        if v not in graph:
            graph[v] = []
        graph[u].append((v, w))
        # Jika graf berupa undirected (dua arah), aktifkan baris berikut:
        # graph[v].append((u, w))

    # Run the A* search algorithm
    a_star_search(graph, src_str, dst_str)
