"""
Vehicle Analytics Module.
Tracks unique vehicles and saves statistics.
"""

import json
from src.config import ANALYTICS_FILE


class VehicleAnalytics:
    """Calculate and save unique vehicle analytics."""

    def __init__(self):
        self.vehicle_counts = {
            "Car": 0,
            "Bus": 0,
            "Truck": 0,
            "Motorcycle": 0
        }
        self.counted_track_ids = set()

    def update_counts(self, detections):
        """Count each tracked vehicle only once."""

        for detection in detections:
            track_id = detection.get("track_id")
            vehicle_type = detection.get("class_name")

            if track_id is None:
                continue

            if vehicle_type not in self.vehicle_counts:
                continue

            if track_id not in self.counted_track_ids:
                self.counted_track_ids.add(track_id)
                self.vehicle_counts[vehicle_type] += 1

    def get_statistics(self):
        """Return current vehicle statistics."""

        return {
            "total_vehicles": sum(self.vehicle_counts.values()),
            "vehicle_counts": self.vehicle_counts.copy()
        }

    def save_statistics(self):
        """Save analytics to a JSON file."""

        ANALYTICS_FILE.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(ANALYTICS_FILE, "w", encoding="utf-8") as file:
            json.dump(self.get_statistics(), file, indent=4)

    def reset_counts(self):
        """Reset all analytics."""

        for vehicle in self.vehicle_counts:
            self.vehicle_counts[vehicle] = 0

        self.counted_track_ids.clear()