
import heapq

# Road network
graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 1, 'D': 5},
    'C': {'A': 2, 'B': 1, 'D': 8},
    'D': {'B': 5, 'C': 8, 'E': 2},
    'E': {'D': 2}
}

# Estimated cost from each node to destination E
heuristic = {
    'A': 8,
    'B': 6,
    'C': 8,
    'D': 2,
    'E': 0
}


def astar(graph, start, destination):

    # Check whether start and destination exist
    if start not in graph or destination not in graph:
        print("Invalid starting point or destination!")
        return

    g_score = {node: float('inf') for node in graph}
    previous = {node: None for node in graph}

    g_score[start] = 0

    priority_queue = [(heuristic[start], start)]

    while priority_queue:

        f_score, current = heapq.heappop(priority_queue)

        if current == destination:
            break

        for neighbour, weight in graph[current].items():

            new_cost = g_score[current] + weight

            if new_cost < g_score[neighbour]:

                g_score[neighbour] = new_cost
                previous[neighbour] = current

                estimated_total = (
                    new_cost + heuristic[neighbour]
                )

                heapq.heappush(
                    priority_queue,
                    (estimated_total, neighbour)
                )

    # Check whether a route exists
    if g_score[destination] == float('inf'):
        print("No route found!")
        return

    # Reconstruct path
    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    # Display result
    print("Starting Point:", start)
    print("Destination:", destination)
    print("A* Optimized Route:", " -> ".join(path))
    print("Total Distance:", g_score[destination])


# Execute A* algorithm
astar(graph, 'A', 'E')
