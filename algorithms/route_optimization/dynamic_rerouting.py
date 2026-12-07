
import heapq

# Traffic cost values
traffic_cost = {
    "LOW": 1,
    "MEDIUM": 1.5,
    "HIGH": 3
}

# Function to calculate the best route
def find_route(graph, start, destination):

    distances = {node: float("inf") for node in graph}
    previous = {}

    distances[start] = 0
    priority_queue = [(0, start)]

    while priority_queue:
        current_cost, current_node = heapq.heappop(priority_queue)

        if current_cost > distances[current_node]:
            continue

        if current_node == destination:
            break

        for neighbor, (distance, traffic) in graph[current_node].items():

            new_cost = current_cost + (
                distance * traffic_cost[traffic]
            )

            if new_cost < distances[neighbor]:
                distances[neighbor] = new_cost
                previous[neighbor] = current_node

                heapq.heappush(
                    priority_queue,
                    (new_cost, neighbor)
                )

    if distances[destination] == float("inf"):
        return None, float("inf")

    # Reconstruct route
    path = []
    node = destination

    while node != start:
        path.append(node)
        node = previous[node]

    path.append(start)
    path.reverse()

    return path, distances[destination]


# Initial traffic conditions
initial_graph = {
    'A': {'B': (4, 'LOW'), 'C': (2, 'LOW')},
    'B': {'A': (4, 'LOW'), 'C': (1, 'MEDIUM'), 'D': (5, 'LOW')},
    'C': {'A': (2, 'LOW'), 'B': (1, 'MEDIUM'), 'D': (8, 'HIGH')},
    'D': {'B': (5, 'LOW'), 'C': (8, 'HIGH'), 'E': (2, 'LOW')},
    'E': {'D': (2, 'LOW')}
}

# Updated traffic conditions

updated_graph = {
    'A': {'B': (4, 'HIGH'), 'C': (2, 'LOW')},
    'B': {'A': (4, 'HIGH'), 'C': (1, 'MEDIUM'), 'D': (5, 'HIGH')},
    'C': {'A': (2, 'LOW'), 'B': (1, 'MEDIUM'), 'D': (8, 'LOW')},
    'D': {'B': (5, 'HIGH'), 'C': (8, 'LOW'), 'E': (2, 'LOW')},
    'E': {'D': (2, 'LOW')}
}


start = 'A'
destination = 'E'

# Calculate initial route
old_route, old_cost = find_route(
    initial_graph, start, destination
)

print("===== INITIAL ROUTE =====")
print("Route:", " -> ".join(old_route))
print("Traffic Cost:", old_cost)

# Calculate route after traffic update
new_route, new_cost = find_route(
    updated_graph, start, destination
)

print("\n===== AFTER TRAFFIC UPDATE =====")
print("New Route:", " -> ".join(new_route))
print("Traffic Cost:", new_cost)

# Compare routes
print("\n===== DYNAMIC REROUTING RESULT =====")

if old_route != new_route:
    print("Traffic changed. New route calculated!")
    print("Updated Route:", " -> ".join(new_route))
else:
    print("Traffic changed, but the best route remains the same.")
