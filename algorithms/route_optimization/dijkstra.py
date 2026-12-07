
import heapq

# Road network (Graph)
graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 1, 'D': 5},
    'C': {'A': 2, 'B': 1, 'D': 8},
    'D': {'B': 5, 'C': 8, 'E': 2},
    'E': {'D': 2}
}

def dijkstra(graph, start, destination):

    distances = {node: float('inf') for node in graph}
    previous = {node: None for node in graph}

    distances[start] = 0

    priority_queue = [(0, start)]

    while priority_queue:

        current_distance, current_node = heapq.heappop(priority_queue)

        if current_distance > distances[current_node]:
            continue

        if current_node == destination:
            break

        for neighbour, weight in graph[current_node].items():

            distance = current_distance + weight

            if distance < distances[neighbour]:

                distances[neighbour] = distance
                previous[neighbour] = current_node

                heapq.heappush(priority_queue, (distance, neighbour))

    # Reconstruct the shortest path
    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    if distances[destination] == float('inf'):
        print("No route found!")
    else:
        print("Starting Point:", start)
        print("Destination:", destination)
        print("Shortest Distance:", distances[destination])
        print("Shortest Route:", " -> ".join(path))


# Run the algorithm
dijkstra(graph, 'A', 'E')
