
import cv2
import json
import time
from pathlib import Path
from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolo26n.pt")

# Vehicle classes: car, motorcycle, bus, truck
VEHICLE_CLASSES = [2, 3, 5, 7]


# Classify traffic density
def classify_density(vehicle_count):
    if vehicle_count <= 5:
        return "LOW"
    elif vehicle_count <= 10:
        return "MEDIUM"
    else:
        return "HIGH"


# Project output path
PROJECT_ROOT = Path(__file__).resolve().parents[2]

OUTPUT_FILE = (
    PROJECT_ROOT
    / "algorithms"
    / "route_optimization"
    / "integration"
    / "camera_traffic_live.json"
)


# Save detected traffic data
def save_traffic_data(road_counts):

    camera_regions = []

    for road_name, count in road_counts.items():

        camera_regions.append({
            "region_id": road_name,
            "vehicle_count": count,
            "density": classify_density(count)
        })

    data = {
        "camera_regions": camera_regions,
        "timestamp": time.time()
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    # Atomic JSON update
    temp_file = OUTPUT_FILE.with_suffix(".tmp")

    with open(temp_file, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    temp_file.replace(OUTPUT_FILE)


# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Camera could not be opened.")
    raise SystemExit

print("===== ROUTE OPTIMA AI =====")
print("Four Road Live Traffic Monitoring")
print("Press Q to stop camera monitoring.")

last_save_time = 0
last_waiting_message = 0

try:

    while True:

        success, frame = cap.read()

        if not success:
            print("Error: Could not read camera frame.")
            break

        height, width = frame.shape[:2]

        # Divide camera into four regions
        mid_x = width // 2
        mid_y = height // 2

        regions = {
            "ROAD 1": (0, 0, mid_x, mid_y),
            "ROAD 2": (mid_x, 0, width, mid_y),
            "ROAD 3": (0, mid_y, mid_x, height),
            "ROAD 4": (mid_x, mid_y, width, height)
        }

        road_counts = {
            "ROAD 1": 0,
            "ROAD 2": 0,
            "ROAD 3": 0,
            "ROAD 4": 0
        }

        # YOLO vehicle detection
        results = model.track(
            frame,
            persist=True,
            tracker="bytetrack.yaml",
            imgsz=416,
            conf=0.15,
            device="cpu",
            verbose=False
        )

        result = results[0]

        # Count detected vehicles
        if result.boxes is not None:

            for box in result.boxes:

                class_id = int(box.cls[0])

                if class_id not in VEHICLE_CLASSES:
                    continue

                x1, y1, x2, y2 = map(
                    int,
                    box.xyxy[0].tolist()
                )

                center_x = (x1 + x2) // 2
                center_y = (y1 + y2) // 2

                for road_name, (rx1, ry1, rx2, ry2) in regions.items():

                    if (
                        rx1 <= center_x < rx2
                        and ry1 <= center_y < ry2
                    ):
                        road_counts[road_name] += 1
                        break

        # Draw detection boxes
        annotated_frame = result.plot()

        # Draw road regions and counts
        for road_name, (x1, y1, x2, y2) in regions.items():

            count = road_counts[road_name]
            density = classify_density(count)

            cv2.rectangle(
                annotated_frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.putText(
                annotated_frame,
                f"{road_name}: {count} | {density}",
                (x1 + 10, y1 + 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (0, 255, 255),
                2
            )

        # Check vehicle detection
        total_vehicles = sum(road_counts.values())

        current_time = time.time()

        if total_vehicles == 0:

            if current_time - last_waiting_message >= 2:

                print("Waiting for vehicle detection...")

                last_waiting_message = current_time

        else:

            # Save traffic data once per second
            if current_time - last_save_time >= 1:

                save_traffic_data(road_counts)

                last_save_time = current_time

                print("\n===== LIVE TRAFFIC DATA =====")

                for road_name, count in road_counts.items():

                    print(
                        road_name,
                        "| Vehicles:", count,
                        "| Density:", classify_density(count)
                    )

                print("Traffic data saved successfully!\n")

        # Display camera
        cv2.imshow(
            "Route Optima AI - Four Road Monitoring",
            annotated_frame
        )

        # Press Q to stop
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

finally:

    cap.release()
    cv2.destroyAllWindows()

    print("\nCamera monitoring stopped.")
