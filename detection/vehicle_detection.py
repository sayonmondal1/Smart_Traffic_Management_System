import cv2
import time
from ultralytics import YOLO

# Load Custom Trained Model
model = YOLO("models/vehicle_detection.pt")

# Open Webcam
cap = cv2.VideoCapture(0)

prev_time = 0

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # Run Detection
    results = model(
        frame,
        conf=0.30,
        imgsz=640,
        verbose=False
    )

    vehicle_count = 0

    for result in results:

        for box in result.boxes:

            confidence = float(box.conf[0])

            if confidence < 0.30:
                continue

            vehicle_count += 1

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            # Bounding Box
            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            # Vehicle Label
            cv2.putText(
                frame,
                f"Vehicle {confidence:.2f}",
                (x1, y1 - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

    # Vehicle Count
    cv2.putText(
        frame,
        f"Vehicle Count: {vehicle_count}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 0, 255),
        2
    )

    # FPS Counter
    current_time = time.time()
    fps = 1 / (current_time - prev_time) if prev_time != 0 else 0
    prev_time = current_time

    cv2.putText(
        frame,
        f"FPS: {int(fps)}",
        (20, 80),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 0, 0),
        2
    )

    cv2.imshow("Smart Traffic Management - Vehicle Detection", frame)

    key = cv2.waitKey(1)

    if key == 27:  # ESC Key
        break

cap.release()
cv2.destroyAllWindows()