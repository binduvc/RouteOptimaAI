
import json
import networkx as nx
from pathlib import Path

# Step 1: Read traffic data
json_file = Path(__file__).with_name("traffic_input.json")

with open(json_file, "r") as file:
    traffic_data = json.load(file)

# Step 2: Create road network
G = nx.Graph()

# Step 3: Road distances
road_distances = {
    "A-B": 4,
    "A-C": 2,
    "B-D": 5,
    "C-D": 8
}

# Step 4: Traffic density weights
traffic_weights = {
    "LOW": 1,
    "MEDIUM": 1.5,
    "HIGH": 3
}

# Step 5: Accident severity weights
accident_weights = {
    "NONE": 1,
    "LOW": 1.5,
    "MEDIUM": 2,
    "HIGH": 3
}

# Step 6: Add available roads to graph
for road in traffic_data["roads"]:

    road_id = road["road_id"]
    start, end = road_id.split("-")

    status = road.get("status", "OPEN").upper()
    density = road["density"].upper()
    accident = road.get("accident_severity", "NONE").upper()

    if status == "CLOSED":
        print("Skipping closed road:", road_id)
        continue

    if status != "OPEN":
        raise ValueError(f"Invalid road status: {status}")

    if density not in traffic_weights:
        raise ValueError(f"Invalid traffic density: {density}")

    if accident not in accident_weights:
        raise ValueError(f"Invalid accident severity: {accident}")

    if road_id not in road_distances:
        raise ValueError(f"Distance not defined for road: {road_id}")

    # Calculate total road cost
    distance = road_distances[road_id]

    weight = (
        distance
        * traffic_weights[density]
        * accident_weights[accident]
    )

    G.add_edge(start, end, weight=weight)

# Step 7: Calculate best route
source = "A"
destination = "D"

print("\n===== ROUTE OPTIMA AI =====")
print("Traffic, Accident and Distance-Based Route Calculation")

try:
    route = nx.dijkstra_path(
        G, source, destination, weight="weight"
    )

    total_cost = nx.dijkstra_path_length(
        G, source, destination, weight="weight"
    )

    print("\nStarting Point:", source)
    print("Destination:", destination)
    print("Best Route:", " -> ".join(route))
    print("Total Route Cost:", total_cost)
    print("\nRoute calculated successfully!")

except nx.NetworkXNoPath:
    print("\nNo available route! All possible roads are blocked.")

except nx.NodeNotFound:
    print("\nStarting point or destination not found!")
