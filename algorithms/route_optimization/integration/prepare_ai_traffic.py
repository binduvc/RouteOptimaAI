import json
from pathlib import Path

# Current folder
folder = Path(__file__).parent

# Read camera traffic data
with open(folder / "camera_traffic_sample.json", "r") as file:
    camera_data = json.load(file)

# Read camera-to-road mapping
with open(folder / "region_mapping.json", "r") as file:
    mapping_data = json.load(file)

region_mapping = mapping_data["region_to_road"]

# Convert camera data into road traffic data
road_traffic = []

for region in camera_data["camera_regions"]:

    region_id = region["region_id"]

    if region_id not in region_mapping:
        print("Mapping not found for:", region_id)
        continue

    road_id = region_mapping[region_id]

    road_traffic.append({
        "road_id": road_id,
        "vehicle_count": region["vehicle_count"],
        "density": region["density"]
    })

# Save converted traffic data
output_file = folder / "ai_traffic_output.json"

with open(output_file, "w") as file:
    json.dump(road_traffic, file, indent=4)

print("===== AI TRAFFIC INTEGRATION =====")

for road in road_traffic:
    print(
        f"Road: {road['road_id']} | "
        f"Vehicles: {road['vehicle_count']} | "
        f"Density: {road['density']}"
    )

print("\nAI traffic data converted successfully!")