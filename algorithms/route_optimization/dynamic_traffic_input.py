
import json

# Read traffic information from JSON file
with open("algorithms/route_optimization/traffic_input.json", "r") as file:
    traffic_data = json.load(file)

print("===== ROUTE OPTIMA TRAFFIC INPUT =====")

for road in traffic_data["roads"]:

    road_id = road["road_id"]
    vehicle_count = road["vehicle_count"]
    density = road["density"]

    print("\nRoad:", road_id)
    print("Vehicle Count:", vehicle_count)
    print("Traffic Density:", density)

print("\nTraffic data received successfully!")
