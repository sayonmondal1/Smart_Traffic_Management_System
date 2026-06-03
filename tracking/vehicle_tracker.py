# tracking/vehicle_tracker.py

import cv2
from ultralytics import YOLO

MODEL_PATH = "models/vehicle_detection.pt"

class VehicleTracker:
    def __init__(self):
        self.model = YOLO(MODEL_PATH)

    def track_video(self, source=0):
        cap = cv2.VideoCapture(source)

        while True:
            ret, frame = cap.read()

            if not ret:
                break

            # Track vehicles
            results = self.model.track(
                frame,
                persist=True,
                conf=0.4
            )

            annotated_frame = results[0].plot()

            cv2.imshow("Vehicle Tracking", annotated_frame)

            key = cv2.waitKey(1) & 0xFF

            if key == ord("q"):
                break

        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    tracker = VehicleTracker()
    tracker.track_video()