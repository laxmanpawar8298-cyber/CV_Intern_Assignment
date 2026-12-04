
"""
Vehicle Detection Module
Detects and classifies vehicles using a YOLO model.
"""

from pathlib import Path


class VehicleDetector:
    """Vehicle detection and classification using YOLO."""

    VEHICLE_CLASSES = {
        2: "Car",
        3: "Motorcycle",
        5: "Bus",
        7: "Truck"
    }

    def __init__(self, model_path):
        """Initialize the detection model."""

        self.model_path = Path(model_path)
        self.model = None

    def load_model(self):
        """Load the locally available YOLO model."""

        if not self.model_path.exists():
            raise FileNotFoundError(
                f"Model file not found: {self.model_path}"
            )

        try:
            from ultralytics import YOLO
        except ImportError as error:
            raise ImportError(
                "Ultralytics is not installed. "
                "Install it to enable vehicle detection."
            ) from error

        self.model = YOLO(str(self.model_path))
        print("Vehicle detection model loaded successfully.")

    def detect_vehicles(self, frame):
        """Detect vehicles in a video frame."""

        if self.model is None:
            raise RuntimeError(
                "Model is not loaded. Call load_model() first."
            )

        results = self.model.predict(
            source=frame,
            conf=0.5,
            verbose=False
        )

        detections = []

        for result in results:
            for box in result.boxes:
                class_id = int(box.cls[0].item())

                if class_id not in self.VEHICLE_CLASSES:
                    continue

                x1, y1, x2, y2 = (
                    int(value) for value in box.xyxy[0].tolist()
                )

                detections.append({
                    "class_name": self.VEHICLE_CLASSES[class_id],
                    "confidence": float(box.conf[0].item()),
                    "bbox": [x1, y1, x2, y2]
                })

        return detections
