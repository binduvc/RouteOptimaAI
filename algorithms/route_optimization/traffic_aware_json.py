
import json
import networkx as nx

# Step 1: Read traffic data from JSON
with open("traffic_input.json", "r") as file:
    traffic_data = json.load(file)

# Step 2: Create road network
G = nx.Graph()

# Step 3: Convert traffic density into route cost
traffic_weights = {
    "LOW": 1,
    "MEDIUM": 1.5,
    "HIGH": 3
}

# Step 4: Add roads with traffic-based weights
for road in traffic_data["roads"]:

    road_id = road["road_id"]
    density = road["density"]

    start, end = road_id.split("-")

    weight = traffic_weights[density]

    G.add_edge(start, end, weight=weight)

# Step 5: Calculate best route
source = "A"
destination = "D"

route = nx.dijkstra_path(
    G, source, destination, weight="weight"
)

total_cost = nx.dijkstra_path_length(
    G, source, destination, weight="weight"
)

# Step 6: Display result
print("===== ROUTE OPTIMA AI =====")
print("Traffic-Based Route Calculation")

print("\nStarting Point:", source)
print("Destination:", destination)
print("Best Route:", " -> ".join(route))
print("Total Route Cost:", total_cost)

print("\nRoute calculated successfully!")
