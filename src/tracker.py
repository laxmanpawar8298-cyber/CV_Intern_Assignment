
"""
Vehicle Tracking Module.
Uses Intersection over Union (IoU) to associate
vehicle detections across consecutive frames.
"""


class VehicleTracker:
    """Basic IoU-based vehicle tracker."""

    def __init__(self, iou_threshold=0.3, max_age=10):
        self.next_track_id = 1
        self.tracked_vehicles = {}
        self.iou_threshold = iou_threshold
        self.max_age = max_age

    @staticmethod
    def calculate_iou(box_a, box_b):
        """Calculate Intersection over Union of two boxes."""

        x1 = max(box_a[0], box_b[0])
        y1 = max(box_a[1], box_b[1])
        x2 = min(box_a[2], box_b[2])
        y2 = min(box_a[3], box_b[3])

        intersection = max(0, x2 - x1) * max(0, y2 - y1)

        area_a = max(0, box_a[2] - box_a[0]) * max(
            0, box_a[3] - box_a[1]
        )
        area_b = max(0, box_b[2] - box_b[0]) * max(
            0, box_b[3] - box_b[1]
        )

        union = area_a + area_b - intersection

        return intersection / union if union > 0 else 0.0

    def update_tracks(self, detections):
        """Associate detections with existing tracks."""

        for track in self.tracked_vehicles.values():
            track["age"] += 1

        updated_detections = []
        matched_ids = set()

        for detection in detections:
            best_id = None
            best_iou = 0.0

            for track_id, track in self.tracked_vehicles.items():
                if track_id in matched_ids:
                    continue

                if track["class_name"] != detection["class_name"]:
                    continue

                iou = self.calculate_iou(
                    detection["bbox"], track["bbox"]
                )

                if iou > best_iou:
                    best_iou = iou
                    best_id = track_id

            if best_id is not None and best_iou >= self.iou_threshold:
                track_id = best_id
            else:
                track_id = self.next_track_id
                self.next_track_id += 1

                self.tracked_vehicles[track_id] = {
                    "bbox": detection["bbox"],
                    "class_name": detection["class_name"],
                    "age": 0
                }

            self.tracked_vehicles[track_id].update({
                "bbox": detection["bbox"],
                "class_name": detection["class_name"],
                "age": 0
            })

            matched_ids.add(track_id)

            tracked_detection = detection.copy()
            tracked_detection["track_id"] = track_id
            updated_detections.append(tracked_detection)

        # Remove tracks not seen for too many frames
        self.tracked_vehicles = {
            track_id: track
            for track_id, track in self.tracked_vehicles.items()
            if track["age"] <= self.max_age
        }

        return updated_detections

    def reset(self):
        """Reset all tracking information."""

        self.next_track_id = 1
        self.tracked_vehicles.clear()
