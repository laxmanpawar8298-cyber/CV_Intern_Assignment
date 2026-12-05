
"""
Live Vehicle Detection, Tracking and Analytics
Elansol Technologies - Computer Vision Assignment
"""

import cv2
from ultralytics import YOLO

from src.tracker import VehicleTracker
from src.analytics import VehicleAnalytics
from src.config import CONFIDENCE_THRESHOLD


# 1. Load YOLOv8 model
print("Loading YOLOv8 model...")

model = YOLO("yolov8n.pt")

print("YOLOv8 model loaded successfully!")


# 2. Initialize tracker and analytics
tracker = VehicleTracker()
analytics = VehicleAnalytics()

vehicle_class_ids = [2, 3, 5, 7]

class_mapping = {
    2: "Car",
    3: "Motorcycle",
    5: "Bus",
    7: "Truck"
}


# 3. Start camera
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Camera could not be opened!")
    raise SystemExit

print("Camera started successfully!")
print("Vehicle Detection and Tracking Started!")
print("Press Q to close camera.")


try:
    while True:

        ret, frame = cap.read()

        if not ret:
            print("Unable to read camera frame.")
            break

        # 4. YOLO vehicle detection
        results = model.predict(
            source=frame,
            classes=vehicle_class_ids,
            conf=CONFIDENCE_THRESHOLD,
            device="cpu",
            verbose=False
        )

        detections = []

        for box in results[0].boxes:

            x1, y1, x2, y2 = box.xyxy[0].tolist()

            class_id = int(box.cls[0])
            confidence = float(box.conf[0])

            vehicle_name = class_mapping.get(class_id)

            if vehicle_name is None:
                continue

            detections.append({
                "class_name": vehicle_name,
                "confidence": confidence,
                "bbox": [x1, y1, x2, y2]
            })

        # 5. Vehicle tracking
        tracks = tracker.update_tracks(detections)

        # 6. Update analytics
        analytics.update_counts(tracks)

        # 7. Draw bounding boxes and IDs
        for track in tracks:

            x1, y1, x2, y2 = map(int, track["bbox"])

            track_id = track["track_id"]
            vehicle_name = track["class_name"]
            confidence = track["confidence"]

            label = (
                f"{vehicle_name} "
                f"ID:{track_id} "
                f"{confidence:.2f}"
            )

            cv2.rectangle(
                frame,
                (x1, y1),
                (x2, y2),
                (0, 255, 0),
                2
            )

            cv2.putText(
                frame,
                label,
                (x1, max(y1 - 10, 20)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 255, 0),
                2
            )

        # 8. Display analytics on camera
        stats = analytics.get_statistics()

        cv2.putText(
            frame,
            f"Total Vehicles: {stats['total_vehicles']}",
            (20, 35),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            2
        )

        # 9. Display vehicle counts
        y_position = 70

        for vehicle, count in stats["vehicle_counts"].items():

            cv2.putText(
                frame,
                f"{vehicle}: {count}",
                (20, y_position),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (255, 255, 0),
                2
            )

            y_position += 30

        cv2.imshow(
            "Elansol - Vehicle Detection and Tracking",
            frame
        )

        # 10. Exit with Q
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break


except KeyboardInterrupt:
    print("Camera interrupted by user.")

finally:

    cap.release()
    cv2.destroyAllWindows()

    # 11. Save analytics JSON
    analytics.save_statistics()

    print("\nFinal Vehicle Statistics:")
    print(analytics.get_statistics())

    print("\nVehicle Tracking Stopped.")
    print("Analytics saved successfully.")
