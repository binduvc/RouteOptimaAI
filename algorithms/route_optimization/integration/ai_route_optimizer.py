import json
import networkx as nx
from pathlib import Path

folder = Path(__file__).parent

# Load AI traffic output
with open(folder / "ai_traffic_output.json", "r") as file:
    traffic_data = json.load(file)

# Road distances (prototype values)
road_distances = {
    "A-B": 4,
    "A-C": 2,
    "B-D": 5,
    "C-D": 8
}

# Traffic multipliers
traffic_weights = {
    "LOW": 1,
    "MEDIUM": 1.5,
    "HIGH": 3
}

# Create road network
G = nx.Graph()

for road in traffic_data:

    road_id = road["road_id"]
    density = road["density"]

    distance = road_distances[road_id]
    traffic_cost = traffic_weights[density]

    total_cost = distance * traffic_cost

    start, end = road_id.split("-")

    G.add_edge(
        start,
        end,
        weight=total_cost
    )

# Calculate best route
start_point = "A"
destination = "D"

try:
    route = nx.dijkstra_path(
        G,
        start_point,
        destination,
        weight="weight"
    )

    cost = nx.dijkstra_path_length(
        G,
        start_point,
        destination,
        weight="weight"
    )

    print("===== AI-BASED ROUTE OPTIMIZATION =====")
    print("Starting Point:", start_point)
    print("Destination:", destination)
    print("AI Traffic Data Received:", len(traffic_data), "roads")
    print("Optimized Route:", " -> ".join(route))
    print("Total Route Cost:", cost)

except nx.NetworkXNoPath:
    print("No available route!")

except nx.NodeNotFound:
    print("Starting point or destination not found!")