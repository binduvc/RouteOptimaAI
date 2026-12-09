
import cv2
from ultralytics import YOLO

# Load YOLO model
model = YOLO("yolo26n.pt")

VEHICLE_CLASSES = ["car", "motorcycle", "bus", "truck"]


# Traffic density classification
def classify_density(count):
    if count <= 5:
        return "LOW"
    elif count <= 10:
        return "MEDIUM"
    else:
        return "HIGH"


# Open webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    raise RuntimeError("Webcam not detected!")

print("RouteOptima - Four Road Traffic Monitoring Started")
print("Press Q to close.")

while True:
    success, frame = camera.read()

    if not success:
        print("Unable to capture frame.")
        break

    height, width = frame.shape[:2]

    # Initial four-region layout.
    # We will calibrate these regions for the actual junction view.
    roads = {
        "ROAD 1": (0, 0, width // 2, height // 2),
        "ROAD 2": (width // 2, 0, width, height // 2),
        "ROAD 3": (0, height // 2, width // 2, height),
        "ROAD 4": (width // 2, height // 2, width, height)
    }

    # Reset counts for every frame
    road_counts = {road: 0 for road in roads}

    # YOLO + ByteTrack
    results = model.track(
        frame,
        persist=True,
        tracker="bytetrack.yaml",
        imgsz=416,
        conf=0.15,
        device="cpu",
        verbose=False
    )

    # Draw road regions
    for road, (rx1, ry1, rx2, ry2) in roads.items():
        cv2.rectangle(
            frame, (rx1, ry1), (rx2, ry2),
            (255, 0, 0), 2
        )

    # Process tracked vehicles
    for box in results[0].boxes:

        class_id = int(box.cls[0])
        vehicle_name = model.names[class_id]

        if vehicle_name not in VEHICLE_CLASSES:
            continue

        x1, y1, x2, y2 = map(
            int, box.xyxy[0].tolist()
        )

        # Vehicle centre point
        center_x = (x1 + x2) // 2
        center_y = (y1 + y2) // 2

        track_id = (
            int(box.id[0])
            if box.id is not None
            else None
        )

        # Assign vehicle to one road region
        for road, (rx1, ry1, rx2, ry2) in roads.items():

            if (rx1 <= center_x < rx2 and
                    ry1 <= center_y < ry2):

                road_counts[road] += 1
                break

        # Draw vehicle box and tracking ID
        label = vehicle_name

        if track_id is not None:
            label += f" ID:{track_id}"

        cv2.rectangle(
            frame, (x1, y1), (x2, y2),
            (0, 255, 0), 2
        )

        cv2.putText(
            frame, label,
            (x1, max(20, y1 - 8)),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5, (0, 255, 0), 2
        )

    # Display road-wise traffic information
    for index, (road, count) in enumerate(road_counts.items()):

        density = classify_density(count)

        text = f"{road}: {count} | {density}"

        cv2.putText(
            frame,
            text,
            (15, 30 + index * 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 0, 255),
            2
        )

    cv2.imshow(
        "RouteOptima - Four Road Traffic Monitoring",
        frame
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
