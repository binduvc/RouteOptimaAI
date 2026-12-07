
import heapq

# Traffic cost values
traffic_cost = {
    "LOW": 1,
    "MEDIUM": 1.5,
    "HIGH": 3
}

# Road network with distance and traffic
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


def emergency_route(graph, start, destination):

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

    # Reconstruct emergency route
    if distances[destination] == float('inf'):
        print("No emergency route available!")
        return

    path = []
    current = destination

    while current is not None:
        path.append(current)
        current = previous[current]

    path.reverse()

    print("\n===== EMERGENCY RESPONSE =====")
    print("Vehicle Type: Ambulance")
    print("Priority: HIGH")
    print("Starting Location:", start)
    print("Destination:", destination)
    print("Optimized Emergency Route:", " -> ".join(path))
    print("Traffic-Adjusted Cost:", distances[destination])
    print("Emergency Signal Priority: REQUESTED")


# Execute emergency route
emergency_route(graph, 'A', 'E')
