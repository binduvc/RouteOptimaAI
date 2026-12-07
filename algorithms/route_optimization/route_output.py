
import json
import heapq

# Traffic cost values
traffic_cost = {
    "LOW": 1,
    "MEDIUM": 1.5,
    "HIGH": 3
}

# Sample road network
graph = {
    'A': {'B': (4, 'HIGH'), 'C': (2, 'LOW')},
    'B': {'A': (4, 'HIGH'), 'C': (1, 'MEDIUM'), 'D': (5, 'LOW')},
    'C': {'A': (2, 'LOW'), 'B': (1, 'MEDIUM'), 'D': (8, 'HIGH')},
    'D': {'B': (5, 'LOW'), 'C': (8, 'HIGH'), 'E': (2, 'LOW')},
    'E': {'D': (2, 'LOW')}
}

def find_route(graph, start, destination):

    distances = {node: float("inf") for node in graph}
    previous = {}

    distances[start] = 0
    queue = [(0, start)]

    while queue:
        current_cost, current_node = heapq.heappop(queue)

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
                heapq.heappush(queue, (new_cost, neighbor))

    if distances[destination] == float("inf"):
        return None, float("inf")

    path = []
    node = destination

    while node != start:
        path.append(node)
        node = previous[node]

    path.append(start)
    path.reverse()

    return path, distances[destination]


# Route calculation
start = "A"
destination = "E"

route, total_cost = find_route(graph, start, destination)

# Prepare structured output
route_data = {
    "start": start,
    "destination": destination,
    "route": route,
    "total_cost": total_cost,
    "algorithm": "Dijkstra",
    "status": "Route Calculated"
}

# Display JSON output
print("===== ROUTE OPTIMA OUTPUT =====")
print(json.dumps(route_data, indent=4))

# Save output into a JSON file
with open("route_output.json", "w") as file:
    json.dump(route_data, file, indent=4)

print("\nRoute output saved successfully!")
