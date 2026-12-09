
import cv2
from ultralytics import YOLO

# Load the YOLO model
model = YOLO("yolo26n.pt")

# Vehicle classes
VEHICLE_CLASSES = ["car", "motorcycle", "bus", "truck"]

# Open webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Error: Camera not detected!")
    exit()

print("RouteOptima Vehicle Detection Started!")
print("Press Q to close.")

while True:
    success, frame = camera.read()

    if not success:
        break

    # Detect vehicles
    results = model.predict(
        frame,
        imgsz=416,
        conf=0.35,
        device="cpu",
        verbose=False
    )

    counts = {name: 0 for name in VEHICLE_CLASSES}

    for box in results[0].boxes:
        class_id = int(box.cls[0])
        name = model.names[class_id]

        if name in VEHICLE_CLASSES:
            counts[name] += 1

            x1, y1, x2, y2 = map(
                int, box.xyxy[0].tolist()
            )

            cv2.rectangle(
                frame, (x1, y1), (x2, y2),
                (0, 255, 0), 2
            )

            cv2.putText(
                frame, name, (x1, max(20, y1 - 8)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6, (0, 255, 0), 2
            )

    total = sum(counts.values())

    cv2.putText(
        frame, f"Vehicles: {total}",
        (20, 35), cv2.FONT_HERSHEY_SIMPLEX,
        0.8, (0, 0, 255), 2
    )

    cv2.imshow("RouteOptima - Vehicle Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()
