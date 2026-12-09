
import json
import heapq
from pathlib import Path

# Traffic cost values
traffic_cost = {
    "LOW": 1,
    "MEDIUM": 1.5,
    "HIGH": 3
}


# Function to read traffic data from JSON
def load_traffic_data(filename):

    with open(filename, "r") as file:
        data = json.load(file)

    return data["roads"]


# Function to create road network
def create_graph(roads):

    graph = {}

    for road in roads:

        road_id = road["road_id"]
        start, end = road_id.split("-")

        distance = road["distance"]
        traffic = road["density"].upper()

        if traffic not in traffic_cost:
            raise ValueError(f"Invalid traffic density: {traffic}")

        graph.setdefault(start, {})
        graph.setdefault(end, {})

        graph[start][end] = (distance, traffic)
        graph[end][start] = (distance, traffic)

    return graph


# Function to calculate best route
def find_route(graph, start, destination):

    if start not in graph or destination not in graph:
        return None, float("inf")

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


# Main program
folder = Path(__file__).parent

initial_file = folder / "traffic_initial.json"
updated_file = folder / "traffic_updated.json"

start = "A"
destination = "E"

# Read initial traffic
initial_roads = load_traffic_data(initial_file)
initial_graph = create_graph(initial_roads)

old_route, old_cost = find_route(
    initial_graph, start, destination
)

print("===== INITIAL ROUTE =====")

if old_route:
    print("Route:", " -> ".join(old_route))
    print("Traffic Cost:", old_cost)
else:
    print("No route available!")


# Read updated traffic
updated_roads = load_traffic_data(updated_file)
updated_graph = create_graph(updated_roads)

new_route, new_cost = find_route(
    updated_graph, start, destination
)

print("\n===== AFTER TRAFFIC UPDATE =====")

if new_route:
    print("New Route:", " -> ".join(new_route))
    print("Traffic Cost:", new_cost)
else:
    print("No route available!")


# Compare routes
print("\n===== DYNAMIC REROUTING RESULT =====")

if old_route != new_route:

    print("Traffic changed. Route recalculated!")

    if new_route:
        print("Updated Route:", " -> ".join(new_route))

else:
    print("Best route remains the same.")
