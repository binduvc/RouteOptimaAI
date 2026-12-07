
def classify_density(vehicle_count):
    """
    Classify traffic density based on vehicle count.
    Initial thresholds are for prototype testing.
    """

    if vehicle_count <= 5:
        return "LOW"

    elif vehicle_count <= 10:
        return "MEDIUM"

    else:
        return "HIGH"


# Test the classifier
if __name__ == "__main__":
    test_counts = [3, 8, 15]

    for count in test_counts:
        density = classify_density(count)

        print(
            f"Vehicles: {count} | Traffic Density: {density}"
        )
