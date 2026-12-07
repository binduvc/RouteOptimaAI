
# Traffic Signal Optimization

# Sample traffic information
roads = {
    "Road A": {
        "vehicle_count": 25,
        "waiting_time": 30,
        "emergency": False
    },
    "Road B": {
        "vehicle_count": 50,
        "waiting_time": 45,
        "emergency": False
    },
    "Road C": {
        "vehicle_count": 15,
        "waiting_time": 20,
        "emergency": True
    },
    "Road D": {
        "vehicle_count": 35,
        "waiting_time": 40,
        "emergency": False
    }
}

# Function to select the next green signal
def optimize_signal(roads):

    selected_road = None
    highest_priority = -1

    for road, data in roads.items():

        # Emergency vehicles receive highest priority
        if data["emergency"]:
            priority = 10000

        else:
            # Calculate priority using traffic and waiting time
            priority = (
                data["vehicle_count"] * 2
                + data["waiting_time"]
            )

        if priority > highest_priority:
            highest_priority = priority
            selected_road = road

    return selected_road


# Display traffic information
print("===== TRAFFIC SIGNAL OPTIMIZATION =====")

for road, data in roads.items():
    print("\n", road)
    print("Vehicle Count:", data["vehicle_count"])
    print("Waiting Time:", data["waiting_time"], "seconds")
    print("Emergency Vehicle:", data["emergency"])

# Optimize signal
green_road = optimize_signal(roads)

print("\n===== SIGNAL DECISION =====")
print("Selected Green Signal:", green_road)
print("Reason: Emergency vehicle priority")
