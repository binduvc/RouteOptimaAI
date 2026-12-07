
import heapq

# Traffic multipliers (sample values)
traffic_cost = {
    "LOW": 1,
    "MEDIUM": 1.5,
    "HIGH": 3
}

# Road network:
# Each road contains distance and traffic condition

graph = {
    'A': {'B': (4, 'HIGH'), 'C': (2, 'LOW')},
    'B': {'A': (4, 'HIGH'), 'C': (1, 'MEDIUM'),
          'D': (5, 'LOW')},
    'C': {'A': (2, 'LOW'), 'B': (1, 'MEDIUM'),
          'D': (8, 'HIGH')},
    'D': {'B': (5, 'LOW'), 'C': (8, 'HIGH'),
          'E': (2, 'LOW')},
    'E': {'D': (2, 'LOW')}
}

def traffic_aware_route(graph, start, destination):

    distances = {node: float('inf') for node in graph}
    previous = {node: None for node in graph}

    distances[start] = 0

    queue = [(0, start)]

    while queue:

        current_cost, current_node = heapq.heappop(queue)

        if current_cost > distances[current_node]:
            continue

        if current_node == destination:
            break

        for neighbour, (distance, traffic) in graph[current_node].items():

            # Calculate traffic-adjusted cost
            cost = distance * traffic_cost[traffic]

            new_cost = current_cost + cost

            if new_cost < distances[neighbour]:

                distances[neighbour] = new_cost
                previous[neighbour] = current_node

                heapq.heappush(queue, (new_cost, neighbour))

    # Reconstruct route
    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    if distances[destination] == float('inf'):
        print("No route available!")
    else:
        print("Starting Point:", start)
        print("Destination:", destination)
        print("Optimized Route:", " -> ".join(path))
        print("Traffic-Adjusted Cost:", distances[destination])


# Execute
traffic_aware_route(graph, 'A', 'E')
